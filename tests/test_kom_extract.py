"""Testes do extrator com .kom sinteticos (nenhum arquivo do jogo e necessario).

Uso (na raiz do repositorio):
  python -m unittest discover -s tests -v

Cada teste monta um .kom V.1.0 em memoria, cifrando com as mesmas tabelas que o
extrator usa para decifrar, e confere o caminho inteiro: indice, algoritmos
0/2/3, relatorio de falhas, retry e nomes de saida.
"""
import argparse
import contextlib
import hashlib
import io
import os
import struct
import sys
import tempfile
import unittest
import zlib

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Crypto.Cipher import AES, Blowfish  # noqa: E402

import kom_extract as ke  # noqa: E402
from gc_aes_keys import AES_PAIRS  # noqa: E402
from gc_bf_seeds import SEED_TABLE  # noqa: E402

SEEDS = list(dict.fromkeys(SEED_TABLE))
KL = ke.KL_MAGIC + bytes(range(256)) * 5 + b'fim'
WAV = b'RIFF' + bytes(1000)
DDS = b'DDS ' + bytes(range(200)) * 7
STG = '﻿1\tGrand Chase\r\n2\t그랜드체이스\r\n'.encode('utf-16-le') * 4


def bf_encrypt(data, idx):
    key = hashlib.sha256(str(SEEDS[idx]).encode('ascii')).digest()
    full = len(data) - len(data) % 8
    return Blowfish.new(key, Blowfish.MODE_ECB).encrypt(data[:full]) + data[full:]


def aes_encrypt(data, key, iv):
    pad = 16 - len(data) % 16
    return AES.new(key, AES.MODE_CBC, iv).encrypt(data + bytes([pad]) * pad)


def alg0(plain):
    return zlib.compress(plain)


def alg2(plain, idx):
    return bf_encrypt(zlib.compress(plain), idx)


def alg3(plain, pair, bf_idx=None):
    inner = plain if bf_idx is None else bf_encrypt(plain, bf_idx)
    return aes_encrypt(zlib.compress(inner), pair[0], pair[1])


def build_kom(path, files, xor_key=b'k0m-x0r-k3y!'):
    """files: [(nome, alg, conteudo, blob, mapped_id)]."""
    xml = ke.PROLOG
    for name, alg, plain, blob, mapped in files:
        xml += ('<File Name="%s" Size="%d" CompressedSize="%d" Checksum="%08x" FileTime="%08x" '
                'Algorithm="%d" MappedID="%s" />'
                % (name, len(plain), len(blob), zlib.adler32(blob), 0x5f000000, alg, mapped)).encode('cp949')
    xml += b'</Files>'
    enc = ke.xor_cycle(xml, xor_key)
    head = ke.MAGIC.ljust(0x34, b'\x00') + struct.pack(
        '<6I', len(files), 1, 0x12345678, len(files) // 2, zlib.adler32(enc), len(enc))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(head + enc + b''.join(blob for _n, _a, _p, blob, _m in files))


def cross_pair():
    """Chave e IV que existem no corpus, mas nao listados juntos."""
    known = set(AES_PAIRS)
    key = AES_PAIRS[0][0]
    for _k, iv in AES_PAIRS:
        if (key, iv) not in known:
            return key, iv
    raise unittest.SkipTest('corpus sem IV livre para o teste')


def run(cmd_args):
    """Roda o extrator em um processo so, sem poluir a saida dos testes."""
    args = argparse.Namespace(jobs=1, key_cache=None, raw=False, filtro=None, pular_existentes=False)
    args.__dict__.update(cmd_args)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        if cmd_args.get('retry'):
            code = ke.cmd_retry(args)
        elif 'saida' in cmd_args:
            code = ke.cmd_extract(args)
        else:
            code = ke.cmd_verify(args)
    return code, buf.getvalue()


class KomTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.game = os.path.join(self._tmp.name, 'jogo')
        self.out = os.path.join(self._tmp.name, 'saida')

    def read(self, *parts):
        with open(os.path.join(self.out, *parts), 'rb') as f:
            return f.read()

    def fails(self):
        path = os.path.join(self.out, ke.FAILS_NAME)
        if not os.path.exists(path):
            return []
        with open(path, encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]

    def test_xor_cycle_igual_ao_byte_a_byte(self):
        data = bytes(range(256)) * 3 + b'resto'
        key = b'chave-12byte'
        naive = bytes(b ^ key[i % len(key)] for i, b in enumerate(data))
        self.assertEqual(ke.xor_cycle(data, key), naive)
        self.assertEqual(ke.xor_cycle(b'', key), b'')

    def test_tres_algoritmos(self):
        pair = AES_PAIRS[3]
        build_kom(os.path.join(self.game, 'Stage', 'tudo.kom'), [
            ('som.wav', 0, WAV, alg0(WAV), 'AAAAAAAA'),
            ('tex.dds', 2, DDS, alg2(DDS, 5), 'bbbbbbbb'),
            ('direto.lua', 3, KL, alg3(KL, pair), 'cccccccc'),
            ('com_bf.lua', 3, KL, alg3(KL, pair, bf_idx=77), 'dddddddd'),
            ('texto.stg', 3, STG, alg3(STG, pair), 'eeeeeeee'),
        ])
        code, log = run({'origem': self.game, 'saida': self.out})
        self.assertEqual(code, 0, log)
        self.assertEqual(self.read('Stage', 'tudo', 'som.wav'), WAV)
        self.assertEqual(self.read('Stage', 'tudo', 'tex.dds'), DDS)
        self.assertEqual(self.read('Stage', 'tudo', 'direto.lua'), KL)
        self.assertEqual(self.read('Stage', 'tudo', 'com_bf.lua'), KL)
        self.assertEqual(self.read('Stage', 'tudo', 'texto.stg'), STG)
        self.assertEqual(self.fails(), [])

    def test_caminho_relativo_usa_barra_normal(self):
        build_kom(os.path.join(self.game, 'Stage', 'Fan_Map', 'a.kom'), [('s.wav', 0, WAV, alg0(WAV), 'AAAAAAAA')])
        self.assertEqual([rel for _full, rel in ke.find_koms(self.game)], ['Stage/Fan_Map/a.kom'])

    def test_dois_pares_aes_no_mesmo_kom(self):
        # antes, depois do primeiro acerto so o par "quente" era tentado
        build_kom(os.path.join(self.game, 'dois.kom'), [
            ('a.lua', 3, KL, alg3(KL, AES_PAIRS[1]), 'AAAAAAAA'),
            ('b.lua', 3, KL, alg3(KL, AES_PAIRS[-1]), 'bbbbbbbb'),
            ('c.lua', 3, KL, alg3(KL, AES_PAIRS[1]), 'cccccccc'),
        ])
        code, log = run({'origem': self.game, 'saida': self.out})
        self.assertEqual(code, 0, log)
        for nome in ('a.lua', 'b.lua', 'c.lua'):
            self.assertEqual(self.read('dois', nome), KL)

    def test_chave_e_iv_de_pares_diferentes(self):
        build_kom(os.path.join(self.game, 'cruzado.kom'), [('x.lua', 3, KL, alg3(KL, cross_pair()), 'AAAAAAAA')])
        code, log = run({'origem': self.game, 'saida': self.out})
        self.assertEqual(code, 0, log)
        self.assertEqual(self.read('cruzado', 'x.lua'), KL)

    def test_par_desconhecido_vira_pendencia_e_retry_so_refaz_a_entrada(self):
        fora = (bytes(range(32)), bytes(range(16)))
        blob = alg3(KL, fora)
        kom = os.path.join(self.game, 'Resource', 'novo.kom')
        build_kom(kom, [('ok.wav', 0, WAV, alg0(WAV), 'AAAAAAAA'), ('sem_par.lua', 3, KL, blob, 'b+b+b+b+')])
        code, log = run({'origem': self.game, 'saida': self.out, 'raw': True})
        self.assertEqual(code, 1, log)
        self.assertEqual(self.fails(), ['Resource/novo.kom :: sem_par.lua (alg 3: par AES nao encontrado)'])
        self.assertEqual(self.read('Resource', 'novo', 'sem_par.lua.alg3.b_b_b_b_.enc'), blob)
        self.assertFalse(os.path.exists(os.path.join(self.out, 'Resource', 'novo', 'sem_par.lua')))

        # o jogo "atualiza": a entrada passa a usar um par conhecido; retry so toca nela
        os.remove(os.path.join(self.out, 'Resource', 'novo', 'ok.wav'))
        build_kom(kom, [('ok.wav', 0, WAV, alg0(WAV), 'AAAAAAAA'),
                        ('sem_par.lua', 3, KL, alg3(KL, AES_PAIRS[0]), 'b+b+b+b+')])
        code, log = run({'origem': self.game, 'saida': self.out, 'retry': True})
        self.assertEqual(code, 0, log)
        self.assertEqual(self.read('Resource', 'novo', 'sem_par.lua'), KL)
        self.assertFalse(os.path.exists(os.path.join(self.out, 'Resource', 'novo', 'ok.wav')))
        self.assertFalse(os.path.exists(os.path.join(self.out, 'Resource', 'novo', 'sem_par.lua.alg3.b_b_b_b_.enc')),
                         'o .enc antigo deveria sair quando a entrada passa a decifrar')
        self.assertEqual(self.fails(), [], '_falhas.txt deveria sumir quando nao ha pendencias')

    def test_nomes_que_so_diferem_por_maiusculas(self):
        a, b, c = WAV + b'a', WAV + b'bb', WAV + b'ccc'
        build_kom(os.path.join(self.game, 'caso.kom'), [
            ('Foo.wav', 0, a, alg0(a), 'AAAAAAAA'),
            ('foo.wav', 0, b, alg0(b), 'bbbbbbbb'),
            ('FOO.wav', 0, c, alg0(c), 'cccccccc'),
        ])
        code, log = run({'origem': self.game, 'saida': self.out})
        self.assertEqual(code, 0, log)
        self.assertEqual(self.read('caso', 'Foo.wav'), a)
        self.assertEqual(self.read('caso', 'foo~2.wav'), b)
        self.assertEqual(self.read('caso', 'FOO~3.wav'), c)
        self.assertIn('RENOMEADO', log)

    def test_kom_corrompido_nao_derruba_a_execucao(self):
        bom = os.path.join(self.game, 'bom.kom')
        ruim = os.path.join(self.game, 'ruim.kom')
        cortado = os.path.join(self.game, 'cortado.kom')
        for path in (bom, ruim, cortado):
            build_kom(path, [('s.wav', 0, WAV, alg0(WAV), 'AAAAAAAA')])
        with open(ruim, 'r+b') as f:  # um byte do indice trocado
            f.seek(ke.HEADER_SIZE + 40)
            byte = f.read(1)
            f.seek(ke.HEADER_SIZE + 40)
            f.write(bytes([byte[0] ^ 0xff]))
        with open(cortado, 'r+b') as f:
            f.truncate(os.path.getsize(cortado) - 5)
        code, log = run({'origem': self.game, 'saida': self.out})
        self.assertEqual(code, 1, log)
        self.assertEqual(self.read('bom', 's.wav'), WAV)
        falhas = self.fails()
        self.assertEqual(len(falhas), 2, falhas)
        self.assertTrue(falhas[0].startswith('cortado.kom :: * (alg ?: ValueError: arquivo truncado'), falhas)
        self.assertTrue(falhas[1].startswith('ruim.kom :: * (alg ?: ValueError: indice corrompido'), falhas)

    def test_pular_existentes(self):
        build_kom(os.path.join(self.game, 'p.kom'), [
            ('a.wav', 0, WAV, alg0(WAV), 'AAAAAAAA'),
            ('b.dds', 2, DDS, alg2(DDS, 9), 'bbbbbbbb'),
        ])
        run({'origem': self.game, 'saida': self.out})
        with open(os.path.join(self.out, 'p', 'b.dds'), 'wb') as f:
            f.write(b'incompleto')  # como se a extracao tivesse sido interrompida
        code, log = run({'origem': self.game, 'saida': self.out, 'pular_existentes': True})
        self.assertEqual(code, 0, log)
        self.assertIn('ok=1 (a0=0 a2=1 a3=0) falhas=0 raw=0 pulados=1', log)
        self.assertEqual(self.read('p', 'b.dds'), DDS)

    def test_relatorio_de_falhas_preserva_o_que_nao_foi_reprocessado(self):
        os.makedirs(self.out)
        antigo = ['a.kom :: x.lua (alg 3: par AES nao encontrado)',
                  'a.kom :: y.wav (alg 0: checksum nao confere)',
                  'Stage\\b.kom :: z.lua (alg 3: par AES nao encontrado)']
        with open(os.path.join(self.out, ke.FAILS_NAME), 'w', encoding='utf-8') as f:
            f.write('\n'.join(antigo) + '\n')
        # execucao com --filtro .wav sobre a.kom: so y.wav foi reavaliado (e passou)
        pend = ke.update_fail_report(self.out, {'a.kom'}, '.wav', None, [])
        self.assertEqual(pend, [antigo[0], antigo[2]])
        self.assertEqual(ke.parse_fail(antigo[2]), ('Stage/b.kom', 'z.lua'))
        # retry cobrindo tudo o que restou, sem novas falhas: o arquivo some
        ke.update_fail_report(self.out, {'a.kom', 'Stage/b.kom'}, None, {'a.kom': {'x.lua'}, 'Stage/b.kom': {'z.lua'}}, [])
        self.assertFalse(os.path.exists(os.path.join(self.out, ke.FAILS_NAME)))


if __name__ == '__main__':
    unittest.main()
