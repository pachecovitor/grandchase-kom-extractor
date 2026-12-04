# grandchase-kom-extractor

Extrator em Python para os arquivos `.kom` do **Grand Chase Classic** (Steam/Epic), formato
`KOG GC TEAM MASSFILE V.1.0.` — suporta os três algoritmos de armazenamento (zlib,
Blowfish-ECB + zlib e AES-256-CBC + zlib + Blowfish-ECB).

*Python extractor for Grand Chase Classic `.kom` archives. Supports all three storage
algorithms and extracts ~99.9% of the game's assets.*

## Status

| Algoritmo | Cifra | Conteúdo | Situação |
|---|---|---|---|
| Índice XML | XOR 12 bytes (texto conhecido) | lista de arquivos | ✅ todos os `.kom` |
| `0` | zlib | `.wav`, `.kstg`, etc. | ✅ suportado |
| `2` | Blowfish-ECB + zlib | `.dds`, `.p3m`, `.frm`, `.ktp` | ✅ suportado |
| `3` | AES-256-CBC + zlib + Blowfish | `.lua`, `.stg` | ✅ suportado* |

**Cobertura na instalação de dez/2026 (Steam, BuildID 27111110):**
**306.920 de 307.092 ativos extraídos (99,944%)** — 37,4 GB de conteúdo, de 731 `.kom`
(13,9 GB), em ~8 min com 8 processos. Cada arquivo gravado é verificado (adler32 do blob,
zlib, tamanho exato do índice e magic bytes).

\* 172 arquivos `.lua` de conteúdo recente ficam pendentes por falta do par AES-256
(corpus público tem 998 pares). Veja [Limitações](#limitações).

📦 **Inventário completo de ativos:** [`docs/INVENTARIO.md`](docs/INVENTARIO.md)
(resumo por tipo/pasta/kom) e [`docs/inventario.csv.gz`](docs/inventario.csv.gz)
(lista arquivo a arquivo, 307.092 linhas).

## Requisitos

- Python 3.8+
- [pycryptodome](https://pypi.org/project/pycryptodome/)

```
pip install pycryptodome        # ou: uv pip install pycryptodome
```

## Uso rápido

```
python kom_extract.py extract "<pasta_do_jogo>" ./extraido --jobs 8 --key-cache ./extraido/_chaves.json
```

Exemplo (Steam no Linux):

```
python kom_extract.py extract "$HOME/.local/share/Steam/steamapps/common/GrandChase" ./extraido
```

O extrator **só lê** a pasta do jogo; nada é alterado nela.

## Comandos

```
python kom_extract.py list    <pasta_ou_kom> [--csv indice.csv]
python kom_extract.py verify  <pasta_ou_kom> [--jobs N] [--key-cache chaves.json]
python kom_extract.py extract <pasta_ou_kom> <saida> [--raw] [--filtro .wav] [--jobs N] [--key-cache chaves.json]
python kom_extract.py retry   <pasta_ou_kom> <saida> [--jobs N] [--key-cache chaves.json]
python inventario.py          <pasta_do_jogo> [<pasta_extraida>] [--out docs]
```

| Comando | Função |
|---|---|
| `list` | Mostra o conteúdo; `--csv` grava o índice completo |
| `verify` | Decifra e confere **tudo** sem gravar nada |
| `extract` | Grava os arquivos em `<saida>/<caminho do kom>/` |
| `retry` | Reprocessa só os `.kom` listados em `<saida>/_falhas.txt` |
| `inventario.py` | Gera `docs/inventario.csv.gz` + `docs/INVENTARIO.md` |

Flags comuns:

- `--jobs N` — processos paralelos (padrão `min(8, cpus)`).
- `--key-cache chaves.json` — cache persistente `MappedID` → chave Blowfish; acelera
  execuções repetidas e sobrevive a atualizações do jogo.
- `--raw` — grava também as entradas que falharem, sem decifrar, como `<nome>.alg<N>.<MappedID>.enc`.
- `--filtro .wav` — só nomes que terminam com o texto dado.

## Saída

```
extraido/
  <pasta>/<nome_do_kom>/     arquivos decifrados (espelha a pasta do jogo)
  _falhas.txt                entradas que não decifraram (motivo por linha)
  _chaves.json               cache de chaves (se --key-cache apontar para cá)
```

Os `.lua` saem como bytecode **KL** (LuaJIT com opcodes remapeados). Para convertê-los em
Lua legível, use `decompile_kl.py` do
[AngelsOnlineDev/grandchase-kom-extractor](https://github.com/AngelsOnlineDev/grandchase-kom-extractor)
(decompilador LJD). Os `.stg` são texto UTF-16.

## Limitações

- **172 arquivos `.lua` pendentes (0,056%)**: conteúdo recente (AI_AwakenUnleashed,
  DungeonDrama137, Herestia, Azit, CharacterActionTable de Lupus/Lire/Rin) cujo par AES-256
  não está em nenhum corpus público. Exigem captura runtime do jogo. Ficam em
  `_falhas.txt`; rode `retry` depois de adicionar os pares a `gc_aes_keys.py`.
- **Themida**: protege o executável Steam. A extração dos `.kom` não depende dele, mas a
  captura de chaves novas em Linux/Proton não funcionou (detalhes em
  [`docs/FORMATO.md`](docs/FORMATO.md#tentativa-de-captura-em-linuxproton-dez2026-build-steam)).
  Caminho viável: cliente Epic em Windows + scripts do toolkit.
- **Rotação de chaves**: após atualizações do jogo, novos pares AES podem ser necessários.
- **Bytecode KL**: os scripts não saem como Lua fonte; é preciso o decompilador (acima).

## Documentação

- [`docs/INVENTARIO.md`](docs/INVENTARIO.md) — inventário de ativos, versão/build, cobertura.
- [`docs/FORMATO.md`](docs/FORMATO.md) — formato V.1.0, cifras, derivação de chaves,
  MappedID, validação e como atualizar chaves.

## Créditos e licenças

- Tabelas de chaves e pipeline de cifra:
  [rockerudon/grandchase_toolkit](https://github.com/rockerudon/grandchase_toolkit) (Rockmizx)
  e [AngelsOnlineDev/grandchase-kom-extractor](https://github.com/AngelsOnlineDev/grandchase-kom-extractor)
  (MIT) — veja [`LICENSE-THIRD-PARTY`](LICENSE-THIRD-PARTY). O reversing do formato foi feito
  pela comunidade sobre a versão Epic (sem Themida).
- Decompilador KL → Lua: [LJD](https://gitlab.com/znixian/luajit-decompiler) (Andrian Nord, MIT).

## Aviso

Projeto não oficial, sem vínculo com a KOG. Este repositório **não contém arquivos do jogo**
(apenas o extrator, as tabelas de chaves MIT e o inventário de metadados). Use apenas com a
sua própria instalação e respeite os termos de uso do jogo.
