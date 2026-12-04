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

Conferido nos 731 `.kom` de dez/2026: o adler32 em `0x44` bate em todos e o arquivo termina
exatamente no fim do último dado (sem sobra). O extrator usa as duas coisas para recusar um
`.kom` corrompido ou truncado antes de ler as entradas.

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
- **3**: camada externa **AES-256-CBC** sobre um stream zlib com padding PKCS#7 (presente
  nas 5.544 entradas que decifram; `CompressedSize` é sempre múltiplo de 16); o conteúdo
  inflado é o plaintext final (bytecode KL ou texto UTF-16) ou mais uma camada Blowfish-ECB
  idêntica à do algoritmo 2.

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

O que os dados mostram (instalação de dez/2026 cruzada com o corpus bruto do toolkit):

- **Um par por `.kom`.** Os 66 `.kom` com entradas alg 3 usam, cada um, um único par para
  todas as suas entradas; nenhum par se repete entre `.kom`. 60 têm par no corpus, 6 não.
- **O par não muda quando o `.kom` é atualizado.** As chaves dos 60 `.kom` aparecem nas
  capturas de abr/2026 em diante e continuam valendo em dez/2026, inclusive para
  `Stage/script.kom`, `Stage/UI/ui.kom` e `Stage/string.kom`, regravados pelos patches de
  1 e 2 de dezembro. O par está ligado à identidade do `.kom`, não à versão do conteúdo.
- **O corpus tem menos pares reais do que parece.** Os 998 pares listados combinam só 446
  chaves e 446 IVs distintos (parte veio do pareamento de eventos por contador). Só 60
  chaves abrem algum `.kom` atual; as outras surgem em lotes de ~55 a cada sessão de
  captura, o que sugere chaves de sessão de outra parte do jogo (hipótese, não conferida).
- Por causa do pareamento por contador, o extrator testa todas as combinações chave × IV
  do corpus, não só os pares listados. É barato: `P0 = D(C0) xor IV` precisa começar com o
  magic zlib, então basta uma decifragem de bloco por chave e uma busca por prefixo de IV.
- **Teste de chave sem IV.** No CBC o IV só afeta o primeiro bloco. Decifrando o último
  bloco com o penúltimo como IV, a chave certa mostra o padding PKCS#7 em todas as
  entradas do `.kom`; uma chave errada acerta ~1 em 255. Serve para saber se uma chave
  candidata é de um `.kom` mesmo sem o IV.

## Pendências: o que já foi tentado offline

Os 172 arquivos pendentes são as entradas alg 3 de 6 `.kom` sem par:
`Resource/C948517F170C866F6E5EF805A4AAA341.kom` (70), `Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom`
(90), `Stage/Fan_Map/azit.kom` (9), `Character/Lire.kom`, `Character/Lupus.kom` e
`Character/Rin.kom` (1 cada). Tentativas de dez/2026, todas sem resultado:

- Repositórios de origem das chaves: sem pares novos desde ago/2026.
- Todas as combinações das 446 chaves com os 446 IVs do corpus.
- Teste de chave sem IV (padding) com as 446 chaves, para o caso de a chave existir no
  corpus com outro IV.
- Derivação por hash (MD5, SHA-1, SHA-2, SHA-3, BLAKE2; simples, dupla e sobre o hex) do
  nome e do caminho do `.kom` (ASCII e UTF-16, com variações de caixa) e dos campos do
  cabeçalho, isolados e combinados, contra a chave e o IV dos 60 `.kom` conhecidos.
- Campos do cabeçalho combinados com os seeds da tabela Blowfish (`SHA256(str(n))`, como
  no alg 2) e combinações das cinco colunas de cada linha da tabela completa.
- Cópia do mesmo arquivo em outro `.kom` já extraível: nenhum dos 172 nomes se repete.
- Arquivos locais do jogo fora dos `.kom`: nenhum guarda lista de chaves.

Resta a captura com o jogo aberto carregando esse conteúdo (as duas masmorras, o Azit e os
três personagens), descrita abaixo.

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

Quando a KOG adiciona `.kom` com alg 3 (conteúdo novo), os pares AES precisam ser capturados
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
