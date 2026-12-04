# grandchase-kom-extractor

Extrator em Python para os arquivos `.kom` do Grand Chase Classic (Steam), no formato
`KOG GC TEAM MASSFILE V.1.0.`

*Python extractor for Grand Chase Classic `.kom` archives (format V.1.0). It reads the index of
every archive and extracts the files stored without encryption. Encrypted entries (textures,
models, animations, scripts) are **not** supported.*

## O que funciona

| Parte | Situação |
|---|---|
| Índice de arquivos (XML cifrado) | Funciona em todos os `.kom` |
| `Algorithm="0"` (zlib puro: quase todos os `.wav`, `.kstg`) | Extrai e confere checksum e tamanho |
| `Algorithm="2"` (`.dds`, `.p3m`, `.frm`, `.ktp`) | **Não suportado** (cifrado) |
| `Algorithm="3"` (`.lua`, `.stg`) | **Não suportado** (cifrado) |

Numa instalação de dezembro de 2026, isso significa cerca de 18 mil arquivos extraíveis
(3,7 GB) de um total de 307 mil. O grosso do jogo (texturas, modelos e animações) fica de fora.

## Requisitos

Python 3.8 ou mais novo. Só usa a biblioteca padrão.

## Uso

```
python kom_extract.py list    <pasta_ou_kom> [--csv indice.csv]
python kom_extract.py verify  <pasta_ou_kom>
python kom_extract.py extract <pasta_ou_kom> <saida> [--raw] [--filtro .wav]
```

- `list` mostra o conteúdo; com `--csv` grava o índice completo (nome, tamanhos, algoritmo,
  `MappedID`, checksum).
- `verify` descomprime e confere tudo o que é extraível, sem gravar nada.
- `extract` grava os arquivos em `<saida>/<caminho do kom>/`. Com `--raw`, os arquivos cifrados
  também são gravados, sem decifrar, como `<nome>.alg<N>.<MappedID>.enc`.

Exemplo:

```
python kom_extract.py extract "C:\Program Files (x86)\Steam\steamapps\common\GrandChase" C:\gc_extraido --filtro .wav
```

O extrator só lê a pasta do jogo; nada é alterado nela.

## Formato V.1.0

Todos os inteiros são de 32 bits, little-endian.

| Offset | Conteúdo |
|---|---|
| `0x00` | Assinatura `KOG GC TEAM MASSFILE V.1.0.`, preenchida com zeros até `0x34` |
| `0x34` | Quantidade de arquivos |
| `0x38` | Sempre `1` |
| `0x3C` | Desconhecido (varia por `.kom`) |
| `0x40` | Desconhecido (fica perto da metade da quantidade de arquivos) |
| `0x44` | adler32 do índice **cifrado** |
| `0x48` | Tamanho do índice em bytes |
| `0x4C` | Índice, seguido dos dados dos arquivos na ordem do índice |

### Índice

O índice é um XML cifrado com XOR de chave repetida de 12 bytes, diferente em cada `.kom`.
Como o XML sempre começa com `<?xml version="1.0"?><Files>`, a chave sai do XOR dos 12
primeiros bytes cifrados com esse texto. Cada entrada tem esta forma:

```xml
<File Name="exemplo.wav" Size="1234" CompressedSize="567" Checksum="89abcdef" FileTime="89abcdef" Algorithm="0" MappedID="AbCd1234" />
```

- `Checksum` é o adler32 dos bytes como estão gravados no `.kom` (comprimidos e, se for o caso,
  cifrados).
- Os dados de cada arquivo ocupam `CompressedSize` bytes, um depois do outro, começando logo
  após o índice.

### Algoritmos

- **0**: zlib.
- **2 e 3**: zlib e, por cima, uma cifra de bloco de 8 bytes. Os bytes finais que não completam
  um bloco (`CompressedSize % 8`) ficam sem cifrar.

### Notas sobre a cifra (não resolvida)

Observações feitas só a partir dos dados, para quem quiser continuar:

- A chave depende do `MappedID` e é global: o mesmo ID em `.kom` diferentes produz o mesmo
  bloco cifrado para o mesmo conteúdo.
- O `MappedID` tem 8 caracteres de um alfabeto de 41:
  `!*+-0123456789@ACEGIKMOQSUWY^bdfhjlnprtvx`.
- Havia 2.392 IDs distintos, em 299 grupos de 8 anagramas. Dentro de um grupo, os IDs são
  gerados aplicando repetidamente a permutação de posições `(1, 4, 0, 2, 5, 7, 3, 6)`; a
  quarta aplicação é a inversão da string.
- Um ID e o seu reverso usam a mesma chave, o que dá 1.196 chaves.
- Blocos iguais de texto claro geram blocos cifrados iguais (comportamento de ECB).
- Um arquivo vazio (zlib de 8 bytes) fornece um par texto claro/cifrado conhecido.
- Testados sem sucesso: DES, Blowfish, CAST5 e RC2, com o ID usado direto como chave e com
  derivações simples (reverso, dobra por XOR/soma, MD5).

## Aviso

Projeto não oficial, sem vínculo com a KOG. Este repositório não contém arquivos do jogo nem
chaves. Use apenas com a sua própria instalação e respeite os termos de uso do jogo.
