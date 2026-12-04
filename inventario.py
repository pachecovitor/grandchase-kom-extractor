#!/usr/bin/env python3
"""Gera o inventario de ativos do Grand Chase a partir dos indices .kom.

Uso:
  python inventario.py <pasta_do_jogo> [<pasta_extraida>] [--out docs]

Saida:
  docs/inventario.csv.gz  - lista completa (kom, arquivo, extensao, tamanhos,
                            algoritmo, extraido, mapped_id, checksum)
  docs/INVENTARIO.md      - resumo estruturado (versao/build, cobertura,
                            tabelas por algoritmo/tipo/pasta, lista por kom,
                            pendencias)

Se <pasta_extraida> for informada e contiver _falhas.txt, as entradas listadas
la sao marcadas como extraido=NAO. So usa a biblioteca padrao.
"""
import argparse
import collections
import csv
import glob
import gzip
import os
import re
import struct
import sys

from kom_extract import FAILS_NAME, WHOLE_KOM, find_koms, parse_fail, read_index

EXT_DESC = {
    '.dds': 'Texturas (DirectDraw Surface)',
    '.p3m': 'Modelos 3D (formato KOG)',
    '.frm': 'Animacoes (formato KOG)',
    '.wav': 'Audio PCM',
    '.lua': 'Scripts (bytecode KL / LuaJIT)',
    '.stg': 'Textos/strings (UTF-16)',
    '.kstg': 'Strings (formato KOG)',
    '.tga': 'Imagens Targa',
    '.mp3': 'Audio MP3',
    '.ini': 'Configuracao',
    '.bin': 'Binario',
}


def human(n):
    for unit in ('B', 'KB', 'MB', 'GB', 'TB'):
        if n < 1024 or unit == 'TB':
            return '%.1f %s' % (n, unit) if unit != 'B' else '%d B' % n
        n /= 1024


def build_info(game):
    info = {'buildid': '?', 'exe_version': '?', 'size_on_disk': 0}
    base = os.path.basename(os.path.normpath(game))
    steamapps = os.path.dirname(os.path.dirname(os.path.normpath(game)))
    for acf in glob.glob(os.path.join(steamapps, 'appmanifest_*.acf')):
        try:
            with open(acf, encoding='utf-8', errors='replace') as fh:
                txt = fh.read()
        except OSError:
            continue
        if re.search(r'"installdir"\s+"%s"' % re.escape(base), txt):
            m = re.search(r'"buildid"\s+"(\d+)"', txt)
            if m:
                info['buildid'] = m.group(1)
            m = re.search(r'"SizeOnDisk"\s+"(\d+)"', txt)
            if m:
                info['size_on_disk'] = int(m.group(1))
            info['appid'] = re.search(r'appmanifest_(\d+)\.acf', acf).group(1)
            break
    if sys.platform.startswith('win'):
        info['plataforma'] = 'Steam (Windows)'
    elif 'compatdata' in game or os.path.isdir(os.path.join(steamapps, 'compatdata')):
        info['plataforma'] = 'Steam (Linux/Proton)'
    else:
        info['plataforma'] = sys.platform
    exe = os.path.join(game, 'GrandChase.exe')
    try:
        with open(exe, 'rb') as fh:
            d = fh.read()
        pe =struct.unpack_from('<I', d, 0x3c)[0]
        nsec = struct.unpack_from('<H', d, pe + 6)[0]
        optsz = struct.unpack_from('<H', d, pe + 20)[0]
        opt = pe + 24
        magic = struct.unpack_from('<H', d, opt)[0]
        dd = opt + (112 if magic == 0x20b else 96)
        rva, sz = struct.unpack_from('<II', d, dd + 16)
        secs = []
        for i in range(nsec):
            o = opt + optsz + i * 40
            secs.append((struct.unpack_from('<I', d, o + 12)[0],
                         struct.unpack_from('<I', d, o + 8)[0],
                         struct.unpack_from('<I', d, o + 20)[0]))
        ro = None
        for va, vs, raw in secs:
            if va <= rva < va + vs:
                ro = raw + (rva - va)
        if ro is not None:
            blob = d[ro:ro + sz]
            i = blob.find(b'V\x00S\x00_\x00V\x00E\x00R\x00S\x00I\x00O\x00N\x00_\x00I\x00N\x00F\x00O\x00')
            if i >= 0:
                j = blob.find(b'\xbd\x04\xef\xfe', i, i + 80)
                if j >= 0 and j + 52 <= len(blob):
                    fv1, fv2 = struct.unpack_from('<II', blob, j + 8)
                    info['exe_version'] = '%d.%d.%d.%d' % (fv1 >> 16, fv1 & 0xffff, fv2 >> 16, fv2 & 0xffff)
    except (OSError, struct.error):
        pass
    return info


def main():
    ap = argparse.ArgumentParser(description='Inventario de ativos .kom do Grand Chase')
    ap.add_argument('jogo')
    ap.add_argument('extraida', nargs='?', help='pasta com _falhas.txt (opcional)')
    ap.add_argument('--out', default='docs')
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    missing = set()        # (kom, nome) que nao decifraram
    missing_koms = set()   # .kom inteiros que nao puderam ser lidos
    if args.extraida:
        fp = os.path.join(args.extraida, FAILS_NAME)
        if os.path.exists(fp):
            with open(fp, encoding='utf-8') as fh:
                for line in fh:
                    parsed = parse_fail(line)
                    if not parsed:
                        continue
                    if parsed[1] == WHOLE_KOM:
                        missing_koms.add(parsed[0])
                    else:
                        missing.add(parsed)

    rows = []
    by_alg = collections.defaultdict(lambda: [0, 0, 0])
    by_ext = collections.defaultdict(lambda: [0, 0, 0])
    by_dir = collections.defaultdict(lambda: [0, 0, 0])
    by_kom = {}
    unreadable = []
    for full, rel in find_koms(args.jogo):
        try:
            with open(full, 'rb') as f:
                entries = read_index(f)
        except (OSError, ValueError) as ex:
            unreadable.append((rel, str(ex)))
            continue
        k = by_kom.setdefault(rel, {'n': 0, 'size': 0, 'alg': collections.Counter(),
                                    'miss': 0, 'disk': os.path.getsize(full)})
        top = rel.split('/')[0] if '/' in rel else '(raiz)'
        for e in entries:
            ext = os.path.splitext(e.name)[1].lower() or '(sem ext)'
            ok = rel not in missing_koms and (rel, e.name) not in missing
            rows.append((rel, e.name, ext, e.size, e.csize, e.alg,
                         'sim' if ok else 'NAO', e.mapped, '%08x' % e.checksum))
            for agg, key in ((by_alg, e.alg), (by_ext, ext), (by_dir, top)):
                agg[key][0] += 1
                agg[key][1] += e.size
                agg[key][2] += (0 if ok else 1)
            k['n'] += 1
            k['size'] += e.size
            k['alg'][e.alg] += 1
            if not ok:
                k['miss'] += 1

    csv_path = os.path.join(args.out, 'inventario.csv.gz')
    with gzip.open(csv_path, 'wt', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['kom', 'arquivo', 'extensao', 'tamanho', 'comprimido',
                    'algoritmo', 'extraido', 'mapped_id', 'checksum'])
        w.writerows(rows)

    info = build_info(args.jogo)
    total = len(rows)
    pendentes = sorted((r[0], r[1]) for r in rows if r[6] != 'sim')
    n_miss = len(pendentes)
    n_ok = total - n_miss
    tot_size = sum(r[3] for r in rows)
    pct = 100.0 * n_ok / total if total else 0

    L = []
    L.append('# Inventario de ativos — Grand Chase Classic')
    L.append('')
    L.append('Gerado por `inventario.py` a partir dos indices de todos os `.kom`.')
    L.append('Lista completa arquivo a arquivo: [`inventario.csv.gz`](inventario.csv.gz)')
    L.append('(colunas: kom, arquivo, extensao, tamanho, comprimido, algoritmo, extraido, mapped_id, checksum).')
    L.append('')
    L.append('## Versao / build')
    L.append('')
    L.append('| Campo | Valor |')
    L.append('|---|---|')
    L.append('| Steam AppID | %s |' % info.get('appid', '?'))
    L.append('| Steam BuildID | %s |' % info['buildid'])
    L.append('| GrandChase.exe (FileVersion) | %s |' % info['exe_version'])
    L.append('| Tamanho instalado | %s (%d bytes) |' % (human(info['size_on_disk']), info['size_on_disk']))
    L.append('| Plataforma da coleta | %s |' % info['plataforma'])
    L.append('')
    L.append('## Numeros gerais')
    L.append('')
    L.append('| Metrica | Valor |')
    L.append('|---|---|')
    L.append('| Arquivos `.kom` | %d |' % len(by_kom))
    L.append('| Ativos (entradas) | %s |' % f'{total:,}')
    L.append('| Conteudo descomprimido | %s |' % human(tot_size))
    L.append('| **Extraidos** | **%s (%.3f%%)** |' % (f'{n_ok:,}', pct))
    L.append('| Pendentes (chave AES ausente) | %d |' % n_miss)
    L.append('')
    L.append('## Por algoritmo')
    L.append('')
    L.append('| Algoritmo | Cifra | Arquivos | Tamanho | Pendentes |')
    L.append('|---|---|---|---|---|')
    cipher = {0: 'zlib', 2: 'Blowfish-ECB + zlib', 3: 'AES-256-CBC + zlib + Blowfish'}
    for alg in sorted(by_alg):
        n, size, miss = by_alg[alg]
        L.append('| %d | %s | %s | %s | %d |' % (alg, cipher.get(alg, '?'), f'{n:,}', human(size), miss))
    L.append('')
    L.append('## Por tipo de ativo')
    L.append('')
    L.append('| Extensao | Descricao | Arquivos | Tamanho | Pendentes |')
    L.append('|---|---|---|---|---|')
    for ext, (n, size, miss) in sorted(by_ext.items(), key=lambda x: -x[1][0]):
        L.append('| `%s` | %s | %s | %s | %d |' % (ext, EXT_DESC.get(ext, 'Formato proprio KOG'), f'{n:,}', human(size), miss))
    L.append('')
    L.append('## Por pasta')
    L.append('')
    L.append('| Pasta | Arquivos | Tamanho | Pendentes |')
    L.append('|---|---|---|---|')
    for d, (n, size, miss) in sorted(by_dir.items(), key=lambda x: -x[1][0]):
        L.append('| %s | %s | %s | %d |' % (d, f'{n:,}', human(size), miss))
    L.append('')
    L.append('## Por arquivo .kom')
    L.append('')
    L.append('<details><summary>%d arquivos .kom (clique para expandir)</summary>' % len(by_kom))
    L.append('')
    L.append('| kom | ativos | tamanho | alg0 | alg2 | alg3 | pendentes |')
    L.append('|---|---|---|---|---|---|---|')
    for rel in sorted(by_kom):
        k = by_kom[rel]
        L.append('| %s | %d | %s | %d | %d | %d | %d |' % (
            rel, k['n'], human(k['size']), k['alg'][0], k['alg'][2], k['alg'][3], k['miss']))
    L.append('')
    L.append('</details>')
    L.append('')
    if n_miss:
        L.append('## Pendencias (%d)' % n_miss)
        L.append('')
        L.append('Entradas `.lua` (algoritmo 3) cujo par AES-256 nao esta no corpus publico.')
        L.append('Conteudo recente; exigem captura runtime (veja README, secao Atualizando chaves).')
        L.append('')
        L.append('<details><summary>Lista completa (clique para expandir)</summary>')
        L.append('')
        L.append('| kom | arquivo |')
        L.append('|---|---|')
        for rel, nome in pendentes:
            L.append('| %s | %s |' % (rel, nome))
        L.append('')
        L.append('</details>')
        L.append('')
    if unreadable:
        L.append('## .kom ilegiveis (%d)' % len(unreadable))
        L.append('')
        L.append('Fora das contagens acima: o indice nao pode ser lido.')
        L.append('')
        L.append('| kom | erro |')
        L.append('|---|---|')
        for rel, erro in unreadable:
            L.append('| %s | %s |' % (rel, erro))
        L.append('')
    L.append('## Regenerar')
    L.append('')
    L.append('```')
    L.append('python inventario.py "<pasta_do_jogo>" "<pasta_extraida>" --out docs')
    L.append('```')
    L.append('')

    md_path = os.path.join(args.out, 'INVENTARIO.md')
    with open(md_path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(L))
    print('gerados: %s (%s) e %s' % (csv_path, human(os.path.getsize(csv_path)), md_path))
    print('ativos=%d extraidos=%d (%.3f%%) pendentes=%d' % (total, n_ok, pct, n_miss))


if __name__ == '__main__':
    sys.exit(main())
