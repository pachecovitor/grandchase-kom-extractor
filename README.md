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

\* 172 arquivos `.lua` ficam pendentes: são todas as entradas alg 3 de 6 `.kom` cujo par
AES-256 não está no corpus público. Veja [Limitações](#limitações).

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

Exemplo (Steam no Windows, PowerShell):

```
py kom_extract.py extract "C:\Program Files (x86)\Steam\steamapps\common\GrandChase" D:\gc-extraido --jobs 8 --key-cache D:\gc-extraido\_chaves.json
```

No Windows, prefira uma pasta de saída com caminho curto: o extrator grava caminhos longos
sem problema, mas o Explorer e muitos programas não abrem arquivos acima de 260 caracteres.

O extrator **só lê** a pasta do jogo; nada é alterado nela.

## Comandos

```
python kom_extract.py list    <pasta_ou_kom> [--csv indice.csv]
python kom_extract.py verify  <pasta_ou_kom> [--jobs N] [--key-cache chaves.json]
python kom_extract.py extract <pasta_ou_kom> <saida> [--raw] [--filtro .wav] [--pular-existentes] [--jobs N] [--key-cache chaves.json]
python kom_extract.py retry   <pasta_ou_kom> <saida> [--raw] [--jobs N] [--key-cache chaves.json]
python inventario.py          <pasta_do_jogo> [<pasta_extraida>] [--out docs]
python -m unittest discover -s tests
```

| Comando | Função |
|---|---|
| `list` | Mostra o conteúdo; `--csv` grava o índice completo |
| `verify` | Decifra e confere **tudo** sem gravar nada |
| `extract` | Grava os arquivos em `<saida>/<caminho do kom>/` |
| `retry` | Reprocessa só as entradas listadas em `<saida>/_falhas.txt` |
| `inventario.py` | Gera `docs/inventario.csv.gz` + `docs/INVENTARIO.md` |
| `unittest` | Testes com `.kom` sintéticos (não precisam do jogo) |

Flags comuns:

- `--jobs N` — processos paralelos (padrão `min(8, cpus)`).
- `--key-cache chaves.json` — cache persistente `MappedID` → chave Blowfish; acelera
  execuções repetidas e sobrevive a atualizações do jogo.
- `--raw` — grava também as entradas que falharem, sem decifrar, como `<nome>.alg<N>.<MappedID>.enc`.
- `--filtro .wav` — só nomes que terminam com o texto dado.
- `--pular-existentes` — não regrava arquivos que já existem com o tamanho do índice;
  retoma uma extração interrompida.

Um `.kom` ilegível (índice corrompido, arquivo truncado) não interrompe a execução: vira
uma linha `<kom> :: * (...)` em `_falhas.txt` e os demais seguem.

## Saída

```
extraido/
  <pasta>/<nome_do_kom>/     arquivos decifrados (espelha a pasta do jogo)
  _falhas.txt                entradas que não decifraram (motivo por linha)
  _chaves.json               cache de chaves (se --key-cache apontar para cá)
```

`_falhas.txt` é mantido a cada execução: saem as entradas que passaram a decifrar, ficam as
que a execução não cobriu (por causa de `--filtro`, por exemplo) e o arquivo é removido
quando não resta pendência. Os caminhos de `.kom` usam sempre `/`, no Windows e no Linux.

Se duas entradas do mesmo `.kom` tiverem nomes que colidem no sistema de arquivos (iguais
ou diferentes só por maiúsculas/minúsculas), a segunda sai como `nome~2.ext` e a execução
avisa com uma linha `RENOMEADO`. Na instalação de dez/2026 isso não acontece.

Os `.lua` saem como bytecode **KL** (LuaJIT com opcodes remapeados). Para convertê-los em
Lua legível, use `decompile_kl.py` do
[AngelsOnlineDev/grandchase-kom-extractor](https://github.com/AngelsOnlineDev/grandchase-kom-extractor)
(decompilador LJD). Os `.stg` são texto UTF-16.

## Limitações

- **172 arquivos `.lua` pendentes (0,056%)**: são todas as entradas alg 3 de 6 `.kom`
  (`Resource/C948517F…` AwakenUnleashed/DungeonDrama137, `Resource/D295D304…` Herestia,
  `Stage/Fan_Map/azit.kom` e os `CharacterActionTable` de `Character/Lire`, `Lupus` e
  `Rin`). Cada `.kom` tem um par AES-256 próprio e os desses 6 não estão em nenhum corpus
  público; faltam, portanto, 6 pares. Exigem captura runtime do jogo carregando esse
  conteúdo. Ficam em `_falhas.txt`; rode `retry` depois de adicionar os pares a
  `gc_aes_keys.py`. O que já foi tentado sem o jogo aberto está em
  [`docs/FORMATO.md`](docs/FORMATO.md#pendências-o-que-já-foi-tentado-offline).
- **Themida**: protege o executável Steam. A extração dos `.kom` não depende dele, mas a
  captura de chaves novas em Linux/Proton não funcionou (detalhes em
  [`docs/FORMATO.md`](docs/FORMATO.md#tentativa-de-captura-em-linuxproton-dez2026-build-steam)).
  Caminho viável: cliente Epic em Windows + scripts do toolkit.
- **Chaves novas**: o par AES de um `.kom` não muda quando ele é atualizado (pares
  capturados em abr/2026 ainda abrem `.kom` regravados em dez/2026). Pares novos só são
  necessários para `.kom` novos ou que ninguém carregou durante uma captura.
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
