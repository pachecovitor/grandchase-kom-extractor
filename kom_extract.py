#!/usr/bin/env python3
"""Extrator para arquivos .kom do Grand Chase ("KOG GC TEAM MASSFILE V.1.0.").

Uso:
  python kom_extract.py list    <pasta_ou_kom> [--csv indice.csv]
  python kom_extract.py verify  <pasta_ou_kom> [--jobs N] [--key-cache chaves.json]
  python kom_extract.py extract <pasta_ou_kom> <saida> [--raw] [--filtro .wav]
                                [--jobs N] [--key-cache chaves.json]
  python kom_extract.py retry   <pasta_ou_kom> <saida> [--jobs N] [--key-cache chaves.json]

Algoritmos suportados:
  0: zlib puro.
  2: Blowfish-ECB + zlib. Chave = SHA256(str(seed)), seed de gc_bf_seeds.py.
  3: AES-256-CBC + zlib + Blowfish-ECB. Pares AES de gc_aes_keys.py.

Requer pycryptodome. Tabelas de chaves MIT (AngelsOnlineDev / Rockmizx),
veja LICENSE-THIRD-PARTY.
"""
import argparse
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


class Entry:
    __slots__ = ('name', 'size', 'csize', 'checksum', 'alg', 'mapped', 'offset')


def read_index(f):
    head = f.read(HEADER_SIZE)
    if not head.startswith(MAGIC):
        raise ValueError('assinatura desconhecida: %r' % head[:27])
    count, _flag, _seed, _unk, _xml_adler, xml_size = struct.unpack('<6I', head[0x34:])
    enc = f.read(xml_size)
    key = bytes(a ^ b for a, b in zip(enc[:12], PROLOG))
    xml = bytes(b ^ key[i % 12] for i, b in enumerate(enc))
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
    if os.path.isfile(path):
        return [(path, os.path.basename(path))]
    out = []
    for dp, _dn, fns in os.walk(path):
        for fn in fns:
            if fn.lower().endswith('.kom'):
                full = os.path.join(dp, fn)
                out.append((full, os.path.relpath(full, path)))
    return sorted(out)


def safe_name(name):
    """Nome de arquivo interno -> nome seguro (sem subir de pasta)."""
    name = name.replace('\\', '/').split('/')[-1]
    name = re.sub(r'[<>:"|?*\x00-\x1f]', '_', name).strip(' .')
    return name or '_sem_nome'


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
        if c in '\t\n\r\ufeff':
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


def aes_decrypt(blob, hot_pair):
    """Camada AES-256-CBC do alg 3. Devolve (stream_zlib, par) ou (None, None)."""
    if len(blob) < 16:
        return None, None
    pairs = [hot_pair] if hot_pair else AES_PAIRS
    aligned = len(blob) - len(blob) % 16
    for key, iv in pairs:
        first = AES.new(key, AES.MODE_ECB).decrypt(blob[:16])
        p0 = bytes(a ^ b for a, b in zip(first, iv))
        if p0[:2] not in ZLIB_MAGICS:
            continue
        dec = AES.new(key, AES.MODE_CBC, iv).decrypt(blob[:aligned])
        if inflate(dec) is not None:
            return dec, (key, iv)
        pad = dec[-1]
        if 1 <= pad <= 16 and all(b == pad for b in dec[-pad:]):
            if inflate(dec[:-pad]) is not None:
                return dec[:-pad], (key, iv)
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
        dec, pair = aes_decrypt(blob, aes_hot[0] if aes_hot else None)
        if dec is None:
            raise ValueError('par AES nao encontrado')
        if not aes_hot or aes_hot[0] != pair:
            aes_hot.insert(0, pair)
        inner = inflate(dec)
        if inner is None:
            raise ValueError('zlib interno invalido')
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


def process_kom(task):
    full, rel, saida, raw, filtro, key_cache = task
    t0 = time.time()
    ok = {0: 0, 2: 0, 3: 0}
    fails = []
    n_raw = 0
    discovered = {}
    bf_hot = set()
    aes_hot = []
    dest = None
    if saida:
        dest = long_path(os.path.join(saida, os.path.splitext(rel)[0]))
    with open(full, 'rb') as f:
        entries = read_index(f)
        for e in entries:
            if filtro and not e.name.lower().endswith(filtro):
                continue
            f.seek(e.offset)
            blob = f.read(e.csize)
            try:
                data, idx = unpack(e, blob, bf_hot, aes_hot, key_cache)
            except Exception as ex:
                fails.append('%s :: %s (alg %d: %s)' % (rel, e.name, e.alg, ex))
                if raw and saida:
                    os.makedirs(dest, exist_ok=True)
                    nome = '%s.alg%d.%s.enc' % (
                        safe_name(e.name), e.alg, re.sub(r'[^0-9A-Za-z]', '_', e.mapped))
                    with open(os.path.join(dest, nome), 'wb') as out:
                        out.write(blob)
                    n_raw += 1
                continue
            if idx is not None and e.mapped:
                discovered[e.mapped] = idx
            ok[e.alg] += 1
            if saida:
                os.makedirs(dest, exist_ok=True)
                with open(os.path.join(dest, safe_name(e.name)), 'wb') as out:
                    out.write(data)
    return {'rel': rel, 'ok': ok, 'fails': fails, 'raw': n_raw,
            'discovered': discovered, 'secs': time.time() - t0}


def load_cache(path):
    if path and os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_cache(path, cache):
    if path:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(cache, f, indent=0, sort_keys=True)


def run_jobs(args, saida, only=None):
    koms = find_koms(args.origem)
    if only is not None:
        koms = [(full, rel) for full, rel in koms if rel in only]
    if not koms:
        print('nenhum .kom encontrado em %s' % args.origem)
        return 1
    cache = load_cache(args.key_cache)
    jobs = args.jobs or min(8, os.cpu_count() or 1)
    raw = getattr(args, 'raw', False)
    filtro = getattr(args, 'filtro', None)
    filtro = filtro.lower() if filtro else None
    tasks = [(full, rel, saida, raw, filtro, cache) for full, rel in koms]
    tot_ok = {0: 0, 2: 0, 3: 0}
    tot_fail = tot_raw = 0
    all_fails = []
    t0 = time.time()
    done = 0
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(process_kom, t): t[1] for t in tasks}
        for fut in as_completed(futs):
            r = fut.result()
            done += 1
            for a in tot_ok:
                tot_ok[a] += r['ok'][a]
            tot_fail += len(r['fails'])
            tot_raw += r['raw']
            all_fails.extend(r['fails'])
            cache.update(r['discovered'])
            n = sum(r['ok'].values())
            print('[%d/%d] %s: ok=%d (a0=%d a2=%d a3=%d) falhas=%d raw=%d %.1fs'
                  % (done, len(koms), r['rel'], n, r['ok'][0], r['ok'][2], r['ok'][3],
                     len(r['fails']), r['raw'], r['secs']), flush=True)
            if args.key_cache and done % 100 == 0:
                save_cache(args.key_cache, cache)
    save_cache(args.key_cache, cache)
    total = sum(tot_ok.values())
    print('\nTOTAL: %d arquivos ok (a0=%d a2=%d a3=%d), %d falhas, %d .enc gravados, '
          '%d chaves no cache, %.1f min'
          % (total, tot_ok[0], tot_ok[2], tot_ok[3], tot_fail, tot_raw,
             len(cache), (time.time() - t0) / 60))
    if all_fails:
        for line in all_fails[:50]:
            print('FALHA ' + line)
        if saida:
            with open(os.path.join(saida, '_falhas.txt'), 'w', encoding='utf-8') as f:
                f.write('\n'.join(all_fails) + '\n')
            print('relatorio completo: %s' % os.path.join(saida, '_falhas.txt'))
    return 1 if tot_fail else 0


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
    """Reprocessa apenas os .kom listados em <saida>/_falhas.txt."""
    fails_path = os.path.join(args.saida, '_falhas.txt')
    if not os.path.exists(fails_path):
        print('nada a repetir: %s nao existe' % fails_path)
        return 0
    with open(fails_path, encoding='utf-8') as f:
        only = {line.split(' :: ')[0] for line in f if line.strip()}
    if not only:
        print('nada a repetir: _falhas.txt vazio')
        return 0
    return run_jobs(args, args.saida, only)


def main():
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
    p.add_argument('--jobs', type=int, help='processos paralelos (padrao: min(8, cpus))')
    p.add_argument('--key-cache', help='JSON de MappedID -> chave (acelera e persiste)')
    p.set_defaults(fn=cmd_extract)
    p = sub.add_parser('retry', help='reprocessa so os koms de <saida>/_falhas.txt')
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
