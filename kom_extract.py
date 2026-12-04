#!/usr/bin/env python3
"""Extrator para arquivos .kom do Grand Chase ("KOG GC TEAM MASSFILE V.1.0.").

Uso:
  python kom_extract.py list    <pasta_ou_kom> [--csv indice.csv]
  python kom_extract.py verify  <pasta_ou_kom> [--jobs N] [--key-cache chaves.json]
  python kom_extract.py extract <pasta_ou_kom> <saida> [--raw] [--filtro .wav]
                                [--pular-existentes] [--jobs N] [--key-cache chaves.json]
  python kom_extract.py retry   <pasta_ou_kom> <saida> [--raw] [--jobs N] [--key-cache chaves.json]

Algoritmos suportados:
  0: zlib puro.
  2: Blowfish-ECB + zlib. Chave = SHA256(str(seed)), seed de gc_bf_seeds.py.
  3: AES-256-CBC + zlib + Blowfish-ECB. Pares AES de gc_aes_keys.py.

Requer pycryptodome. Tabelas de chaves MIT (AngelsOnlineDev / Rockmizx),
veja LICENSE-THIRD-PARTY.
"""
import argparse
import collections
import csv
import hashlib
import json
import os
import re
import struct
import sys
import time
import unicodedata
import zlib
from concurrent.futures import ProcessPoolExecutor, as_completed

from Crypto.Cipher import AES, Blowfish

from gc_aes_keys import AES_PAIRS
from gc_bf_seeds import SEED_TABLE

MAGIC = b'KOG GC TEAM MASSFILE V.1.0.'
HEADER_SIZE = 0x4C
PROLOG = b'<?xml version="1.0"?><Files>'
ENTRY_RE = re.compile(
    rb'<File Name="([^"]*)" Size="(\d+)" CompressedSize="(\d+)" '
    rb'Checksum="([0-9a-fA-F]+)" FileTime="([0-9a-fA-F]+)" Algorithm="(\d+)"'
    rb'(?: MappedID="([^"]*)")? ?/>')

KL_MAGIC = b'\x1bKL\x84'
LJ_MAGIC = b'\x1bLJ'
STG_BOM = b'\xff\xfe'
ZLIB_MAGICS = (b'\x78\x01', b'\x78\x5e', b'\x78\x9c', b'\x78\xda')

FAILS_NAME = '_falhas.txt'
WHOLE_KOM = '*'  # nome usado em _falhas.txt quando o .kom inteiro nao pode ser lido


class Entry:
    __slots__ = ('name', 'size', 'csize', 'checksum', 'alg', 'mapped', 'offset')


def xor_cycle(data, key):
    """XOR com chave repetida, feito com inteiros (muito mais rapido que byte a byte)."""
    n = len(data)
    if not n:
        return b''
    pad = (key * (n // len(key) + 1))[:n]
    return (int.from_bytes(data, 'little') ^ int.from_bytes(pad, 'little')).to_bytes(n, 'little')


def read_index(f):
    head = f.read(HEADER_SIZE)
    if not head.startswith(MAGIC):
        raise ValueError('assinatura desconhecida: %r' % head[:27])
    if len(head) != HEADER_SIZE:
        raise ValueError('cabecalho truncado')
    count, _flag, _seed, _unk, xml_adler, xml_size = struct.unpack('<6I', head[0x34:])
    enc = f.read(xml_size)
    if len(enc) != xml_size:
        raise ValueError('indice truncado: %d de %d bytes' % (len(enc), xml_size))
    if zlib.adler32(enc) != xml_adler:
        raise ValueError('indice corrompido (adler32 do cabecalho nao confere)')
    key = bytes(a ^ b for a, b in zip(enc[:12], PROLOG))
    xml = xor_cycle(enc, key)
    if not xml.startswith(PROLOG) or not xml.rstrip().endswith(b'</Files>'):
        raise ValueError('nao foi possivel decifrar o indice')
    entries = []
    offset = HEADER_SIZE + xml_size
    for m in ENTRY_RE.finditer(xml):
        e = Entry()
        e.name = m.group(1).decode('cp949', 'replace')
        e.size = int(m.group(2))
        e.csize = int(m.group(3))
        e.checksum = int(m.group(4), 16)
        e.alg = int(m.group(6))
        e.mapped = (m.group(7) or b'').decode('ascii', 'replace')
        e.offset = offset
        offset += e.csize
        entries.append(e)
    if len(entries) != count:
        raise ValueError('indice incompleto: %d de %d entradas' % (len(entries), count))
    return entries


def find_koms(path):
    """[(caminho_completo, caminho_relativo)]. O relativo sempre usa '/', em qualquer SO,
    para que _falhas.txt e o inventario sejam identicos no Windows e no Linux."""
    if os.path.isfile(path):
        return [(path, os.path.basename(path))]
    out = []
    for dp, _dn, fns in os.walk(path):
        for fn in fns:
            if fn.lower().endswith('.kom'):
                full = os.path.join(dp, fn)
                out.append((full, os.path.relpath(full, path).replace(os.sep, '/')))
    return sorted(out, key=lambda k: k[1])


def safe_name(name):
    """Nome de arquivo interno -> nome seguro (sem subir de pasta)."""
    name = name.replace('\\', '/').split('/')[-1]
    name = re.sub(r'[<>:"|?*\x00-\x1f]', '_', name).strip(' .')
    return name or '_sem_nome'


def out_names(entries):
    """Nome de saida de cada entrada, na ordem do indice.

    Duas entradas do mesmo .kom que cairiam no mesmo arquivo (nomes iguais ou que
    so diferem por maiusculas/minusculas, o que colide no Windows e no macOS)
    ganham o sufixo ~2, ~3... em vez de uma sobrescrever a outra em silencio.
    """
    used = set()
    names = []
    for e in entries:
        base = safe_name(e.name)
        nome = base
        n = 1
        while nome.lower() in used:
            n += 1
            stem, ext = os.path.splitext(base)
            nome = '%s~%d%s' % (stem, n, ext)
        used.add(nome.lower())
        names.append(nome)
    return names


def long_path(path):
    """Caminho absoluto sem o limite de 260 caracteres do Windows."""
    path = os.path.abspath(path)
    if os.name == 'nt' and not path.startswith('\\\\'):
        path = '\\\\?\\' + path
    return path


def inflate(b):
    try:
        return zlib.decompress(b)
    except zlib.error:
        return None


_BF_KEYS = None
_BF_CIPHERS = None


def bf_ciphers():
    """Cifradores Blowfish-ECB pre-computados, um por seed distinto."""
    global _BF_KEYS, _BF_CIPHERS
    if _BF_CIPHERS is None:
        uniq = list(dict.fromkeys(SEED_TABLE))
        _BF_KEYS = [hashlib.sha256(str(s).encode('ascii')).digest() for s in uniq]
        _BF_CIPHERS = [Blowfish.new(k, Blowfish.MODE_ECB) for k in _BF_KEYS]
    return _BF_CIPHERS


def ascii_plausible(buf):
    return len(buf) >= 8 and all(32 <= c < 127 or c in (9, 10, 13) for c in buf[:64])


def utf16_plausible(buf):
    """Texto UTF-16LE de verdade: BOM + >=95% letras/numeros/pontuacao/simbolos."""
    if buf[:2] != STG_BOM:
        return False
    n = min(len(buf), 256)
    if n < 8 or n % 2:
        return False
    try:
        t = buf[:n].decode('utf-16-le')
    except UnicodeDecodeError:
        return False
    good = 0
    for c in t:
        if c in '\t\n\r﻿':
            good += 1
            continue
        cat = unicodedata.category(c)
        if cat[0] in 'LNPSM' or cat == 'Zs':
            good += 1
    return good >= len(t) * 0.95


def bf_decrypt(blob, hot, expect_size, text_mode):
    """Forca bruta da chave Blowfish contra a tabela de seeds.

    text_mode=False (alg 2): so aceita se o resultado descomprime (zlib)
    para exatamente expect_size bytes.
    text_mode=True (alg 3 interno): aceita bytecode KL/LJ, zlib valido,
    texto UTF-16 ou ASCII plausivel; o tamanho final deve bater.
    Devolve (bytes_finais, idx) ou (None, -1).
    """
    ciphers = bf_ciphers()
    full = len(blob) - len(blob) % 8
    if full < 8:
        return None, -1
    head, tail = blob[:8], blob[full:]
    order = [i for i in hot if 0 <= i < len(ciphers)]
    seen = set(order)
    order.extend(i for i in range(len(ciphers)) if i not in seen)
    for idx in order:
        bf = ciphers[idx]
        first = bf.decrypt(head)
        if text_mode:
            magic = (first[:4] == KL_MAGIC
                     or (first[:3] == LJ_MAGIC and first[3:4] in (b'\x01', b'\x02')))
            zlibish = first[:2] in ZLIB_MAGICS
            textual = first[:2] == STG_BOM or ascii_plausible(first)
            if not (magic or zlibish or textual):
                continue
        elif first[:2] not in ZLIB_MAGICS:
            continue
        out = bf.decrypt(blob[:full]) + tail
        if text_mode:
            if expect_size is not None and len(out) != expect_size:
                continue
            if magic or utf16_plausible(out) or ascii_plausible(out):
                return out, idx
            if zlibish:
                plain = inflate(out)
                if plain is not None and (expect_size is None or len(plain) == expect_size):
                    return plain, idx
        else:
            plain = inflate(out)
            if plain is not None and (expect_size is None or len(plain) == expect_size):
                return plain, idx
    return None, -1


_AES_TABLE = None


def aes_table():
    """([(chave, cifrador ECB)] por chave distinta, {2 primeiros bytes do IV: [IVs]})."""
    global _AES_TABLE
    if _AES_TABLE is None:
        keys = list(dict.fromkeys(key for key, _iv in AES_PAIRS))
        by_prefix = {}
        for iv in dict.fromkeys(iv for _key, iv in AES_PAIRS):
            by_prefix.setdefault(iv[:2], []).append(iv)
        _AES_TABLE = ([(key, AES.new(key, AES.MODE_ECB)) for key in keys], by_prefix)
    return _AES_TABLE


def aes_open(blob, key, iv):
    """Decifra com um par e devolve o conteudo inflado, ou None se nao for zlib valido.

    O stream zlib vem seguido de padding PKCS#7; zlib.decompress ignora o que
    sobra depois do fim do stream, entao nao e preciso remove-lo antes.
    """
    aligned = len(blob) - len(blob) % 16
    return inflate(AES.new(key, AES.MODE_CBC, iv).decrypt(blob[:aligned]))


def aes_decrypt(blob, hot):
    """Camada AES-256-CBC do alg 3. Devolve (conteudo_inflado, par) ou (None, None).

    Tenta primeiro os pares que ja serviram neste .kom (hot) e depois todas as
    combinacoes chave x IV do corpus: parte dos pares de gc_aes_keys.py foi
    reconstruida pareando eventos por contador, entao chave e IV corretos podem
    estar listados em pares diferentes. O teste barato e o magic zlib no 1o
    bloco (P0 = D(C0) xor IV); so entao o blob inteiro e decifrado e inflado.
    """
    if len(blob) < 16:
        return None, None
    c0 = blob[:16]
    for key, iv in hot:
        first = AES.new(key, AES.MODE_ECB).decrypt(c0)
        if bytes((first[0] ^ iv[0], first[1] ^ iv[1])) in ZLIB_MAGICS:
            out = aes_open(blob, key, iv)
            if out is not None:
                return out, (key, iv)
    table, by_prefix = aes_table()
    for key, ecb in table:
        first = ecb.decrypt(c0)
        for magic in ZLIB_MAGICS:
            for iv in by_prefix.get(bytes((first[0] ^ magic[0], first[1] ^ magic[1])), ()):
                out = aes_open(blob, key, iv)
                if out is not None:
                    return out, (key, iv)
    return None, None


def unpack(e, blob, bf_hot, aes_hot, key_cache):
    """Bytes originais de uma entrada, conferindo checksum, cifra e tamanho."""
    if zlib.adler32(blob) != e.checksum:
        raise ValueError('checksum nao confere')
    if e.alg == 0:
        data = inflate(blob)
        if data is None or len(data) != e.size:
            raise ValueError('zlib/tamanho nao confere')
        return data, None
    if e.alg == 2:
        hot = set(bf_hot)
        if e.mapped in key_cache:
            hot.add(key_cache[e.mapped])
        data, idx = bf_decrypt(blob, hot, e.size, text_mode=False)
        if data is None:
            raise ValueError('chave blowfish nao encontrada')
        bf_hot.add(idx)
        return data, idx
    if e.alg == 3:
        inner, pair = aes_decrypt(blob, aes_hot)
        if inner is None:
            raise ValueError('par AES nao encontrado')
        if not aes_hot or aes_hot[0] != pair:
            if pair in aes_hot:
                aes_hot.remove(pair)
            aes_hot.insert(0, pair)
        if len(inner) != e.size:
            raise ValueError('tamanho interno nao confere')
        if (inner[:4] == KL_MAGIC
                or (inner[:3] == LJ_MAGIC and inner[3:4] in (b'\x01', b'\x02'))
                or utf16_plausible(inner)):
            return inner, None
        hot = set(bf_hot)
        if e.mapped in key_cache:
            hot.add(key_cache[e.mapped])
        data, idx = bf_decrypt(inner, hot, e.size, text_mode=True)
        if data is None:
            raise ValueError('chave blowfish interna nao encontrada')
        bf_hot.add(idx)
        return data, idx
    raise ValueError('algoritmo desconhecido: %d' % e.alg)


def fail_line(rel, name, alg, reason):
    return '%s :: %s (alg %s: %s)' % (rel, name, alg, reason)


def parse_fail(line):
    """Linha de _falhas.txt -> (kom, nome) ou None. Aceita '\\' gravado por versoes antigas."""
    line = line.strip()
    if ' :: ' not in line:
        return None
    rel, resto = line.split(' :: ', 1)
    return rel.replace('\\', '/'), resto.rsplit(' (alg ', 1)[0]


def same_size(path, size):
    try:
        return os.path.getsize(path) == size
    except OSError:
        return False


def process_kom(task):
    """Processa um .kom. Nunca levanta excecao: um .kom ilegivel vira uma falha no relatorio."""
    rel = task[1]
    t0 = time.time()
    try:
        return _process_kom(task, t0)
    except Exception as ex:  # indice corrompido, arquivo sumiu, disco cheio...
        return {'rel': rel, 'ok': {0: 0, 2: 0, 3: 0}, 'raw': 0, 'skipped': 0, 'renamed': [],
                'fails': [fail_line(rel, WHOLE_KOM, '?', '%s: %s' % (type(ex).__name__, ex))],
                'discovered': {}, 'secs': time.time() - t0}


def _process_kom(task, t0):
    full, rel, saida, raw, filtro, key_cache, only, skip_existing = task
    ok = {0: 0, 2: 0, 3: 0}
    fails = []
    renamed = []
    n_raw = skipped = 0
    discovered = {}
    bf_hot = set()
    aes_hot = []
    dest = None
    dest_ready = False
    if saida:
        dest = long_path(os.path.join(saida, os.path.splitext(rel)[0]))

    def target(nome):
        nonlocal dest_ready
        if not dest_ready:
            os.makedirs(dest, exist_ok=True)
            dest_ready = True
        return os.path.join(dest, nome)

    def enc_name(e, nome):
        return '%s.alg%d.%s.enc' % (nome, e.alg, re.sub(r'[^0-9A-Za-z]', '_', e.mapped))

    with open(full, 'rb') as f:
        entries = read_index(f)
        if entries:
            last = entries[-1]
            if os.fstat(f.fileno()).st_size < last.offset + last.csize:
                raise ValueError('arquivo truncado (menor que o indice declara)')
        for e, nome in zip(entries, out_names(entries)):
            if filtro and not e.name.lower().endswith(filtro):
                continue
            if only is not None and e.name not in only:
                continue
            if nome != safe_name(e.name):
                renamed.append('%s :: %s -> %s' % (rel, e.name, nome))
            if skip_existing and dest and same_size(os.path.join(dest, nome), e.size):
                skipped += 1
                continue
            f.seek(e.offset)
            blob = f.read(e.csize)
            try:
                data, idx = unpack(e, blob, bf_hot, aes_hot, key_cache)
            except Exception as ex:  # unpack nao faz E/S: qualquer erro aqui e da entrada, nao do .kom
                fails.append(fail_line(rel, e.name, e.alg, ex))
                if raw and saida:
                    with open(target(enc_name(e, nome)), 'wb') as out:
                        out.write(blob)
                    n_raw += 1
                continue
            if idx is not None and e.mapped:
                discovered[e.mapped] = idx
            ok[e.alg] += 1
            if saida:
                with open(target(nome), 'wb') as out:
                    out.write(data)
                if only is not None:  # retry: a entrada era pendente; o .enc dela ficou obsoleto
                    try:
                        os.remove(os.path.join(dest, enc_name(e, nome)))
                    except OSError:
                        pass
    return {'rel': rel, 'ok': ok, 'fails': fails, 'raw': n_raw, 'skipped': skipped,
            'renamed': renamed, 'discovered': discovered, 'secs': time.time() - t0}


def load_cache(path):
    if path and os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_cache(path, cache):
    if path:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(cache, f, indent=0, sort_keys=True)
        os.replace(tmp, path)


def update_fail_report(saida, processed, filtro, only, new_fails):
    """Reescreve <saida>/_falhas.txt e devolve todas as linhas pendentes.

    Saem as linhas das entradas reprocessadas nesta execucao (entram as falhas
    novas no lugar); ficam as de .kom ou entradas que esta execucao nao cobriu
    (por causa de --filtro, do retry ou de uma origem parcial). Sem pendencias
    o arquivo e removido, para que retry e inventario nao usem dados velhos.
    """
    path = os.path.join(saida, FAILS_NAME)
    kept = []
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            for line in f:
                parsed = parse_fail(line)
                if not parsed:
                    continue
                rel, name = parsed
                covered = rel in processed
                if covered and name != WHOLE_KOM:
                    if filtro and not name.lower().endswith(filtro):
                        covered = False
                    elif only is not None and only.get(rel) is not None and name not in only[rel]:
                        covered = False
                if not covered:
                    kept.append(line.strip())
    lines = kept + list(new_fails)
    if lines:
        with open(path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
    elif os.path.exists(path):
        os.remove(path)
    return lines


def run_jobs(args, saida, only=None):
    """only: None (tudo) ou {kom_relativo: conjunto de nomes | None para o kom inteiro}."""
    koms = find_koms(args.origem)
    if only is not None:
        koms = [(full, rel) for full, rel in koms if rel in only]
    if not koms:
        print('nenhum .kom encontrado em %s' % args.origem)
        return 1
    cache = load_cache(args.key_cache)
    jobs = args.jobs or min(8, os.cpu_count() or 1)
    raw = getattr(args, 'raw', False)
    skip_existing = getattr(args, 'pular_existentes', False)
    filtro = getattr(args, 'filtro', None)
    filtro = filtro.lower() if filtro else None
    # maiores primeiro: os .kom gigantes nao ficam para o fim com os outros processos ociosos
    koms.sort(key=lambda k: -os.path.getsize(k[0]))
    tasks = [(full, rel, saida, raw, filtro, cache, only.get(rel) if only else None, skip_existing)
             for full, rel in koms]
    tot_ok = {0: 0, 2: 0, 3: 0}
    tot_raw = tot_skip = 0
    all_fails = []
    all_renamed = []
    t0 = time.time()
    done = 0
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(process_kom, t): t[1] for t in tasks}
        for fut in as_completed(futs):
            r = fut.result()
            done += 1
            for a in tot_ok:
                tot_ok[a] += r['ok'][a]
            tot_raw += r['raw']
            tot_skip += r['skipped']
            all_fails.extend(r['fails'])
            all_renamed.extend(r['renamed'])
            cache.update(r['discovered'])
            n = sum(r['ok'].values())
            print('[%d/%d] %s: ok=%d (a0=%d a2=%d a3=%d) falhas=%d raw=%d pulados=%d %.1fs'
                  % (done, len(koms), r['rel'], n, r['ok'][0], r['ok'][2], r['ok'][3],
                     len(r['fails']), r['raw'], r['skipped'], r['secs']), flush=True)
            if args.key_cache and done % 100 == 0:
                save_cache(args.key_cache, cache)
    save_cache(args.key_cache, cache)
    total = sum(tot_ok.values())
    print('\nTOTAL: %d arquivos ok (a0=%d a2=%d a3=%d), %d falhas, %d pulados, %d .enc gravados, '
          '%d chaves no cache, %.1f min'
          % (total, tot_ok[0], tot_ok[2], tot_ok[3], len(all_fails), tot_skip, tot_raw,
             len(cache), (time.time() - t0) / 60))
    for line in all_renamed:
        print('RENOMEADO (nome repetido no .kom) ' + line)
    if all_fails:
        grupos = collections.Counter()
        for line in all_fails:
            rel, resto = line.split(' :: ', 1)
            grupos[(rel, resto.rsplit(' (alg ', 1)[-1].rstrip(')'))] += 1
        print('\nfalhas por .kom:')
        for (rel, motivo), n in sorted(grupos.items()):
            print('  %5d  %s  (alg %s)' % (n, rel, motivo))
        for line in sorted(all_fails)[:50]:
            print('FALHA ' + line)
        if len(all_fails) > 50:
            print('... e mais %d' % (len(all_fails) - 50))
    if saida:
        pend = update_fail_report(saida, {rel for _full, rel in koms}, filtro, only, sorted(all_fails))
        if pend:
            print('pendencias registradas (%d): %s' % (len(pend), os.path.join(saida, FAILS_NAME)))
    return 1 if all_fails else 0


def cmd_list(args):
    writer = None
    fh = None
    if args.csv:
        fh = open(args.csv, 'w', newline='', encoding='utf-8-sig')
        writer = csv.writer(fh)
        writer.writerow(['kom', 'arquivo', 'tamanho', 'comprimido', 'algoritmo', 'mapped_id', 'checksum'])
    totals = {}
    for full, rel in find_koms(args.origem):
        with open(full, 'rb') as f:
            entries = read_index(f)
        for e in entries:
            t = totals.setdefault(e.alg, [0, 0])
            t[0] += 1
            t[1] += e.size
            if writer:
                writer.writerow([rel, e.name, e.size, e.csize, e.alg, e.mapped, '%08x' % e.checksum])
            elif os.path.isfile(args.origem):
                print('%10d  alg=%d  %s' % (e.size, e.alg, e.name))
    if fh:
        fh.close()
    for alg in sorted(totals):
        n, size = totals[alg]
        print('Algorithm %d: %7d arquivos, %9.1f MB' % (alg, n, size / 1048576))


def cmd_verify(args):
    return run_jobs(args, None)


def cmd_extract(args):
    os.makedirs(args.saida, exist_ok=True)
    return run_jobs(args, args.saida)


def cmd_retry(args):
    """Reprocessa apenas as entradas listadas em <saida>/_falhas.txt."""
    fails_path = os.path.join(args.saida, FAILS_NAME)
    if not os.path.exists(fails_path):
        print('nada a repetir: %s nao existe' % fails_path)
        return 0
    only = {}
    with open(fails_path, encoding='utf-8') as f:
        for line in f:
            parsed = parse_fail(line)
            if not parsed:
                continue
            rel, name = parsed
            if name == WHOLE_KOM:
                only[rel] = None
            elif only.get(rel, set()) is not None:
                only.setdefault(rel, set()).add(name)
    if not only:
        print('nada a repetir: %s vazio' % FAILS_NAME)
        return 0
    return run_jobs(args, args.saida, only)


def main():
    for stream in (sys.stdout, sys.stderr):
        try:  # nomes fora do codepage do console (ex.: Hangul no cmd.exe) nao derrubam a execucao
            stream.reconfigure(errors='replace')
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description='Extrator de .kom do Grand Chase (V.1.0)')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('list', help='lista o conteudo')
    p.add_argument('origem')
    p.add_argument('--csv', help='grava o indice completo em CSV')
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser('verify', help='confere todos os arquivos sem gravar nada')
    p.add_argument('origem')
    p.add_argument('--jobs', type=int, help='processos paralelos (padrao: min(8, cpus))')
    p.add_argument('--key-cache', help='JSON de MappedID -> chave (acelera e persiste)')
    p.set_defaults(fn=cmd_verify)
    p = sub.add_parser('extract', help='extrai para uma pasta')
    p.add_argument('origem')
    p.add_argument('saida')
    p.add_argument('--raw', action='store_true', help='grava tambem os falhos como .enc')
    p.add_argument('--filtro', help='so nomes que terminam com este texto, ex.: .wav')
    p.add_argument('--pular-existentes', action='store_true',
                   help='nao regrava arquivos que ja existem com o tamanho certo (retoma extracao interrompida)')
    p.add_argument('--jobs', type=int, help='processos paralelos (padrao: min(8, cpus))')
    p.add_argument('--key-cache', help='JSON de MappedID -> chave (acelera e persiste)')
    p.set_defaults(fn=cmd_extract)
    p = sub.add_parser('retry', help='reprocessa so as entradas de <saida>/_falhas.txt')
    p.add_argument('origem')
    p.add_argument('saida')
    p.add_argument('--raw', action='store_true', help='grava tambem os falhos como .enc')
    p.add_argument('--jobs', type=int, help='processos paralelos (padrao: min(8, cpus))')
    p.add_argument('--key-cache', help='JSON de MappedID -> chave (acelera e persiste)')
    p.set_defaults(fn=cmd_retry)
    args = ap.parse_args()
    sys.exit(args.fn(args) or 0)


if __name__ == '__main__':
    main()
