#!/usr/bin/env python3
"""Extrator para arquivos .kom do Grand Chase ("KOG GC TEAM MASSFILE V.1.0.").

Uso:
  python kom_extract.py list    <pasta_ou_kom> [--csv indice.csv]
  python kom_extract.py verify  <pasta_ou_kom>
  python kom_extract.py extract <pasta_ou_kom> <saida> [--raw] [--filtro .wav]

O que funciona:
  - Indice de todos os .kom (XML cifrado com XOR de 12 bytes, chave recuperada
    por texto conhecido).
  - Algorithm 0: zlib puro. Extraido e conferido (adler32 + tamanho).

O que NAO funciona:
  - Algorithm 2 e 3: zlib + cifra de bloco de 8 bytes com chave por MappedID.
    A derivacao da chave nao e conhecida. Com --raw o bloco cifrado e gravado
    como <nome>.enc para uso futuro.

So usa a biblioteca padrao do Python.
"""
import argparse
import csv
import os
import re
import struct
import sys
import zlib

MAGIC = b'KOG GC TEAM MASSFILE V.1.0.'
HEADER_SIZE = 0x4C
PROLOG = b'<?xml version="1.0"?><Files>'
ENTRY_RE = re.compile(
    rb'<File Name="([^"]*)" Size="(\d+)" CompressedSize="(\d+)" '
    rb'Checksum="([0-9a-fA-F]+)" FileTime="([0-9a-fA-F]+)" Algorithm="(\d+)"'
    rb'(?: MappedID="([^"]*)")? ?/>')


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


def unpack(e, blob):
    """Devolve os bytes originais de uma entrada Algorithm 0, conferindo tudo."""
    if zlib.adler32(blob) != e.checksum:
        raise ValueError('checksum nao confere')
    data = zlib.decompress(blob)
    if len(data) != e.size:
        raise ValueError('tamanho nao confere')
    return data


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
        estado = 'extraivel' if alg == 0 else 'cifrado'
        print('Algorithm %d: %7d arquivos, %9.1f MB (%s)' % (alg, n, size / 1048576, estado))


def cmd_verify(args):
    ok = bad = skipped = 0
    for full, rel in find_koms(args.origem):
        with open(full, 'rb') as f:
            for e in read_index(f):
                if e.alg != 0:
                    skipped += 1
                    continue
                f.seek(e.offset)
                try:
                    unpack(e, f.read(e.csize))
                    ok += 1
                except Exception as ex:
                    bad += 1
                    print('FALHA %s :: %s (%s)' % (rel, e.name, ex))
    print('conferidos: %d ok, %d com falha, %d cifrados ignorados' % (ok, bad, skipped))
    return 1 if bad else 0


def cmd_extract(args):
    done = bad = skipped = raw = 0
    filtro = args.filtro.lower() if args.filtro else None
    for full, rel in find_koms(args.origem):
        dest = long_path(os.path.join(args.saida, os.path.splitext(rel)[0]))
        with open(full, 'rb') as f:
            for e in read_index(f):
                if filtro and not e.name.lower().endswith(filtro):
                    continue
                if e.alg == 0:
                    f.seek(e.offset)
                    try:
                        data = unpack(e, f.read(e.csize))
                    except Exception as ex:
                        bad += 1
                        print('FALHA %s :: %s (%s)' % (rel, e.name, ex))
                        continue
                    os.makedirs(dest, exist_ok=True)
                    with open(os.path.join(dest, safe_name(e.name)), 'wb') as out:
                        out.write(data)
                    done += 1
                elif args.raw:
                    f.seek(e.offset)
                    os.makedirs(dest, exist_ok=True)
                    nome = '%s.alg%d.%s.enc' % (safe_name(e.name), e.alg, re.sub(r'[^0-9A-Za-z]', '_', e.mapped))
                    with open(os.path.join(dest, nome), 'wb') as out:
                        out.write(f.read(e.csize))
                    raw += 1
                else:
                    skipped += 1
    print('extraidos: %d | falhas: %d | cifrados ignorados: %d | cifrados gravados (.enc): %d'
          % (done, bad, skipped, raw))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description='Extrator de .kom do Grand Chase (V.1.0)')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('list', help='lista o conteudo')
    p.add_argument('origem')
    p.add_argument('--csv', help='grava o indice completo em CSV')
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser('verify', help='confere os arquivos extraiveis sem gravar nada')
    p.add_argument('origem')
    p.set_defaults(fn=cmd_verify)
    p = sub.add_parser('extract', help='extrai para uma pasta')
    p.add_argument('origem')
    p.add_argument('saida')
    p.add_argument('--raw', action='store_true', help='grava tambem os arquivos cifrados como .enc')
    p.add_argument('--filtro', help='so nomes que terminam com este texto, ex.: .wav')
    p.set_defaults(fn=cmd_extract)
    args = ap.parse_args()
    sys.exit(args.fn(args) or 0)


if __name__ == '__main__':
    main()
