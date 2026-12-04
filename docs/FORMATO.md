# Formato técnico dos `.kom` (V.1.0) e cifras

Documentação de referência do formato `KOG GC TEAM MASSFILE V.1.0.` e do esquema de
proteção dos arquivos. Para uso do extrator, veja o [README](../README.md); para o
inventário de ativos, veja [INVENTARIO.md](INVENTARIO.md).

## Sobre o Themida

O Themida protege o **executável** do jogo (a versão Steam; a versão Epic não tem proteção).
Os `.kom` em si não têm Themida: usam o esquema de cifra abaixo, que é o mesmo nas duas
versões. Não é preciso desempacotar o executável para extrair os arquivos.

## Cabeçalho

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

## Índice

O índice é um XML cifrado com XOR de chave repetida de 12 bytes, diferente em cada `.kom`.
Como o XML sempre começa com `<?xml version="1.0"?><Files>`, a chave sai do XOR dos 12
primeiros bytes cifrados com esse texto. (O jogo deriva a chave de uma tabela de 796 DWORDs
indexada por `xml_size`; a recuperação por texto conhecido torna essa tabela desnecessária.)
Cada entrada tem esta forma:

```xml
<File Name="exemplo.wav" Size="1234" CompressedSize="567" Checksum="89abcdef" FileTime="89abcdef" Algorithm="0" MappedID="AbCd1234" />
```

- `Checksum` é o adler32 dos bytes como estão gravados no `.kom` (comprimidos e, se for o
  caso, cifrados). Vale para todos os algoritmos.
- Os dados de cada arquivo ocupam `CompressedSize` bytes, um depois do outro, começando logo
  após o índice.

## Algoritmos

- **0**: zlib puro.
- **2**: `zlib` comprimido e depois cifrado com **Blowfish-ECB**. Os bytes finais que não
  completam um bloco de 8 (`CompressedSize % 8`) ficam sem cifrar.
- **3**: camada externa **AES-256-CBC** (com padding PKCS#7 ocasional) sobre um stream zlib;
  o conteúdo inflado é o plaintext final (bytecode KL ou texto UTF-16) ou mais uma camada
  Blowfish-ECB idêntica à do algoritmo 2.

## Derivação das chaves

### Blowfish

O jogo tem uma tabela de 13.790 linhas de 5×int64. A chave de cada arquivo é
`SHA256(str(soma_dos_5_valores))` (32 bytes). A tabela embaralhada soma 12.407 valores
distintos (`gc_bf_seeds.py`). O índice da linha viria de um mapa runtime alimentado pelo
`komdatalist.xml` que o servidor entrega; como esse arquivo não é distribuído, o extrator
força bruta o índice conferindo o resultado (zlib válido + tamanho exato para alg 2;
magic KL/LJ ou texto plausível + tamanho para alg 3). Um cache por arquivo (`--key-cache`)
elimina o brute-force em execuções seguintes.

### AES

998 pares (chave de 32 bytes, IV de 16 bytes) em `gc_aes_keys.py` — união dos 106 pares do
AngelsOnlineDev, dos 387 de `algo3_keys.json` e dos pares reconstruídos do corpus bruto
`captured_keys.jsonl` (eventos Frida `cipher_init`/`mode_init` pareados pelo contador `n`,
mais eventos `pair`/`confirmed`), todos do
[rockerudon/grandchase_toolkit](https://github.com/rockerudon/grandchase_toolkit).
As chaves não derivam de nada estático no `.kom` (testado: nome, caminho, campos do
header, hashes) nem estão em claro nos binários Steam (Themida).

## MappedID

Observações empíricas (dez/2026):

- 8 caracteres de um alfabeto de 41: `!*+-0123456789@ACEGIKMOQSUWY^bdfhjlnprtvx`.
- Os IDs formam grupos de 8 anagramas, gerados pela permutação de posições
  `(1, 4, 0, 2, 5, 7, 3, 6)` (a 4ª aplicação inverte a string). Cada grupo corresponde a
  **exatamente uma** chave Blowfish; um ID e seu reverso usam a mesma chave.
- O mesmo ID em `.kom` diferentes usa a mesma chave (por isso o cache global funciona).
- A relação direta entre o valor do ID (base 41) e o índice/seed da tabela não foi encontrada
  (testados: multiplicação/adição mod 41⁸, CRC32, MD5/SHA truncados). Não é necessária para
  a extração.

## Validação contra falsos positivos

A aceitação de uma chave exige evidência forte: para alg 2, zlib íntegro (adler32) com o
tamanho exato do índice; para alg 3, magic KL (`1B 4B 4C 84`), LuaJIT com versão válida, ou
texto UTF-16 com BOM e ≥95% de caracteres em categorias Unicode de texto (letras, números,
pontuação, símbolos — cobre Hangul, CJK e símbolos como ⑥◎☎). Aceitar só o prefixo `FF FE`
(2 bytes) corrompe arquivos: bytes aleatórios produzem esse prefixo com probabilidade 1/65536
por chave, e "UTF-16 plausível" sem BOM/charset é comum em dados aleatórios.

## Atualizando chaves

Se a KOG rotacionar/adicionar chaves (conteúdo novo), os pares AES precisam ser capturados
do jogo em execução via Frida (hooks em `CIPHER_INIT`/`MODE_INIT`/`BULK_DEC`): scripts
`02_find_offsets.py` e `03_capture_keys.py` do
[rockerudon/grandchase_toolkit](https://github.com/rockerudon/grandchase_toolkit) (Windows;
o cliente Epic não tem Themida, o Steam tem). Depois, acrescente os pares a `gc_aes_keys.py`
e rode `retry`. A tabela Blowfish (`gc_bf_seeds.py`, 13.790 linhas) cobre todo o conteúdo
atual; se um dia falhar, o toolkit tem a tabela binária em `keys/algo2_table_full.bin`
(RVA 0x1dd3de0 no `.data` do exe Epic).

### Tentativa de captura em Linux/Proton (dez/2026, build Steam)

Não funcionou. Registro do que foi tentado, para quem quiser continuar:

- `frida.attach` no processo Wine/Proton derruba o bootstrapper (signal 11) e o jogo junto.
- Injeção via **DLL proxy** funciona: um `WebView2Loader.dll` falso com forwarders
  (`WebView2Loader_orig.dll`) carrega no jogo e permite hookar/despejar memória por dentro,
  sem ptrace. (zlib1.dll não serve: o jogo nem o carrega.)
- Porém: as assinaturas de `CIPHER_INIT`/`MODE_INIT` do build Epic de ago/2026 não existem
  no build Steam de dez/2026; a cifra dos `.kom` não passa pelo OpenSSL carregado
  (`libcrypto-3-x64.dll` — hooks em `EVP_*`/`AES_*` não veem nada); e dumps de 316 MB de
  memória (código + dados, pós-login) não contêm nenhuma chave conhecida, seed da tabela
  Blowfish, nem key schedule AES-256 padrão (varredura LE/BE, cifra e decifra). O contexto
  cripto fica em memória virtualizada/protegida pelo Themida.
- Caminho viável: cliente **Epic em Windows** (sem Themida) + scripts do toolkit, ou pedir
  os pares atualizados ao mantenedor do toolkit.
