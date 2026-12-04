# Inventario de ativos — Grand Chase Classic

Gerado por `inventario.py` a partir dos indices de todos os `.kom`.
Lista completa arquivo a arquivo: [`inventario.csv.gz`](inventario.csv.gz)
(colunas: kom, arquivo, extensao, tamanho, comprimido, algoritmo, extraido, mapped_id, checksum).

## Versao / build

| Campo | Valor |
|---|---|
| Steam AppID | 985810 |
| Steam BuildID | 27111110 |
| GrandChase.exe (FileVersion) | 1.0.0.1 |
| Tamanho instalado | 13.9 GB (14874374219 bytes) |
| Plataforma da coleta | Steam (Linux/Proton) |

## Numeros gerais

| Metrica | Valor |
|---|---|
| Arquivos `.kom` | 731 |
| Ativos (entradas) | 307,092 |
| Conteudo descomprimido | 37.4 GB |
| **Extraidos** | **306,920 (99.944%)** |
| Pendentes (chave AES ausente) | 172 |

## Por algoritmo

| Algoritmo | Cifra | Arquivos | Tamanho | Pendentes |
|---|---|---|---|---|
| 0 | zlib | 17,982 | 3.6 GB | 0 |
| 2 | Blowfish-ECB + zlib | 283,394 | 33.5 GB | 0 |
| 3 | AES-256-CBC + zlib + Blowfish | 5,716 | 346.7 MB | 172 |

## Por tipo de ativo

| Extensao | Descricao | Arquivos | Tamanho | Pendentes |
|---|---|---|---|---|
| `.dds` | Texturas (DirectDraw Surface) | 185,469 | 16.4 GB | 0 |
| `.p3m` | Modelos 3D (formato KOG) | 79,637 | 12.5 GB | 0 |
| `.wav` | Audio PCM | 17,874 | 3.6 GB | 0 |
| `.frm` | Animacoes (formato KOG) | 17,540 | 4.6 GB | 0 |
| `.lua` | Scripts (bytecode KL / LuaJIT) | 5,665 | 157.7 MB | 172 |
| `.ktp` | Formato proprio KOG | 418 | 30.0 MB | 0 |
| `.dd0` | Formato proprio KOG | 225 | 7.9 MB | 0 |
| `.kstg` | Strings (formato KOG) | 103 | 389.2 KB | 0 |
| `.dd1` | Formato proprio KOG | 93 | 3.3 MB | 0 |
| `.stg` | Textos/strings (UTF-16) | 51 | 189.0 MB | 0 |
| `.tga` | Imagens Targa | 12 | 2.7 MB | 0 |
| `.ini` | Configuracao | 2 | 1.7 KB | 0 |
| `.mp3` | Audio MP3 | 2 | 5.0 MB | 0 |
| `.bin` | Binario | 1 | 5.4 MB | 0 |

## Por pasta

| Pasta | Arquivos | Tamanho | Pendentes |
|---|---|---|---|
| Texture | 113,705 | 11.4 GB | 0 |
| Item | 71,295 | 8.2 GB | 0 |
| Model | 45,508 | 2.1 GB | 0 |
| Resource | 34,941 | 8.4 GB | 160 |
| ResSet | 17,999 | 2.6 GB | 0 |
| Character | 9,082 | 1.7 GB | 3 |
| Stage | 4,553 | 380.5 MB | 9 |
| Sound | 3,996 | 1.1 GB | 0 |
| Motion | 3,804 | 460.6 MB | 0 |
| Dungeon | 2,209 | 1.3 GB | 0 |

## Por arquivo .kom

<details><summary>731 arquivos .kom (clique para expandir)</summary>

| kom | ativos | tamanho | alg0 | alg2 | alg3 | pendentes |
|---|---|---|---|---|---|---|
| Character/AI.kom | 589 | 99.0 MB | 466 | 122 | 1 | 0 |
| Character/Amy.kom | 491 | 77.0 MB | 467 | 23 | 1 | 0 |
| Character/Arme.kom | 329 | 52.5 MB | 318 | 11 | 0 | 0 |
| Character/Asin.kom | 300 | 55.1 MB | 264 | 36 | 0 | 0 |
| Character/Beigas.kom | 208 | 36.5 MB | 195 | 12 | 1 | 0 |
| Character/Decanee.kom | 580 | 136.6 MB | 409 | 171 | 0 | 0 |
| Character/Dio.kom | 250 | 42.1 MB | 229 | 20 | 1 | 0 |
| Character/Edel.kom | 143 | 22.2 MB | 134 | 8 | 1 | 0 |
| Character/Elesis.kom | 253 | 49.5 MB | 226 | 27 | 0 | 0 |
| Character/Jin.kom | 427 | 74.0 MB | 376 | 50 | 1 | 0 |
| Character/Kallia.kom | 1007 | 216.2 MB | 679 | 327 | 1 | 0 |
| Character/Las.kom | 233 | 37.7 MB | 211 | 22 | 0 | 0 |
| Character/Ley.kom | 287 | 40.8 MB | 266 | 20 | 1 | 0 |
| Character/Lime.kom | 205 | 32.8 MB | 186 | 18 | 1 | 0 |
| Character/Lire.kom | 321 | 63.4 MB | 291 | 29 | 1 | 1 |
| Character/Lupus.kom | 260 | 39.2 MB | 207 | 52 | 1 | 1 |
| Character/Mari.kom | 273 | 37.7 MB | 262 | 10 | 1 | 0 |
| Character/Rin.kom | 270 | 45.3 MB | 230 | 39 | 1 | 1 |
| Character/Ronan.kom | 391 | 59.2 MB | 371 | 20 | 0 | 0 |
| Character/Ryan.kom | 432 | 68.1 MB | 407 | 25 | 0 | 0 |
| Character/Sieg.kom | 340 | 53.9 MB | 308 | 32 | 0 | 0 |
| Character/Uno.kom | 1207 | 325.7 MB | 1078 | 128 | 1 | 0 |
| Character/Zero.kom | 286 | 40.4 MB | 241 | 45 | 0 | 0 |
| Dungeon/Dun_AbyssalPath.kom | 337 | 77.2 MB | 0 | 138 | 199 | 0 |
| Dungeon/Dun_ChaserOfDimension.kom | 72 | 11.5 MB | 0 | 38 | 34 | 0 |
| Dungeon/Dun_CownatNewClear.kom | 147 | 115.7 MB | 0 | 101 | 46 | 0 |
| Dungeon/Dun_IllusionOfMemory.kom | 68 | 18.5 MB | 0 | 39 | 29 | 0 |
| Dungeon/Dun_InfinityCloister.kom | 175 | 127.0 MB | 0 | 95 | 80 | 0 |
| Dungeon/Dun_InfinityCloister_4.kom | 143 | 64.3 MB | 0 | 103 | 40 | 0 |
| Dungeon/Dun_TempleOfTime.kom | 322 | 89.4 MB | 0 | 278 | 44 | 0 |
| Dungeon/Dun_TerokaSiege.kom | 295 | 73.0 MB | 0 | 255 | 40 | 0 |
| Dungeon/Dun_ThroneOfGoddess.kom | 128 | 20.4 MB | 0 | 96 | 32 | 0 |
| Dungeon/Dun_Void.kom | 196 | 219.2 MB | 62 | 115 | 19 | 0 |
| Dungeon/Dun_Void2.kom | 211 | 103.2 MB | 0 | 187 | 24 | 0 |
| Dungeon/Dun_Void3.kom | 115 | 419.6 MB | 0 | 77 | 38 | 0 |
| Item/2DIcon_01.kom | 1827 | 150.5 MB | 0 | 1827 | 0 | 0 |
| Item/2DIcon_02.kom | 1022 | 357.7 MB | 0 | 1022 | 0 | 0 |
| Item/Cd_2023BlackRabbit.kom | 171 | 8.7 MB | 0 | 171 | 0 | 0 |
| Item/Cd_AcolyteofDawn.kom | 1105 | 191.8 MB | 0 | 1105 | 0 | 0 |
| Item/Cd_AnimalPolice.kom | 930 | 72.7 MB | 0 | 930 | 0 | 0 |
| Item/Cd_ArbiterOfForest.kom | 1004 | 213.7 MB | 0 | 1004 | 0 | 0 |
| Item/Cd_AuroraOphidia.kom | 1143 | 128.9 MB | 0 | 1143 | 0 | 0 |
| Item/Cd_Awaken.kom | 1157 | 169.8 MB | 0 | 1157 | 0 | 0 |
| Item/Cd_BelleEpoque.kom | 1106 | 170.3 MB | 0 | 1106 | 0 | 0 |
| Item/Cd_BlackHound.kom | 1004 | 159.4 MB | 0 | 1004 | 0 | 0 |
| Item/Cd_Blackswan.kom | 1015 | 165.6 MB | 0 | 1015 | 0 | 0 |
| Item/Cd_BlueOcean.kom | 1130 | 129.7 MB | 0 | 1130 | 0 | 0 |
| Item/Cd_BoxBox.kom | 249 | 16.7 MB | 0 | 249 | 0 | 0 |
| Item/Cd_BubbleFesta.kom | 1448 | 257.4 MB | 0 | 1448 | 0 | 0 |
| Item/Cd_Checkmate.kom | 184 | 7.7 MB | 0 | 184 | 0 | 0 |
| Item/Cd_ChocoStickSuit.kom | 69 | 3.8 MB | 0 | 69 | 0 | 0 |
| Item/Cd_Cordelia.kom | 112 | 6.3 MB | 0 | 112 | 0 | 0 |
| Item/Cd_CrystalGarden.kom | 1132 | 243.5 MB | 0 | 1132 | 0 | 0 |
| Item/Cd_DecaneeHorn.kom | 60 | 3.0 MB | 0 | 60 | 0 | 0 |
| Item/Cd_DemonicKnight.kom | 980 | 87.2 MB | 0 | 980 | 0 | 0 |
| Item/Cd_DesertOfSun.kom | 941 | 79.4 MB | 0 | 941 | 0 | 0 |
| Item/Cd_DivineExecutor.kom | 1004 | 93.3 MB | 0 | 1004 | 0 | 0 |
| Item/Cd_Eggfighter.kom | 96 | 1.9 MB | 0 | 96 | 0 | 0 |
| Item/Cd_EternalGuardian.kom | 1054 | 48.7 MB | 0 | 1054 | 0 | 0 |
| Item/Cd_Fallen Angel.kom | 1031 | 88.8 MB | 0 | 1031 | 0 | 0 |
| Item/Cd_Fluffy.kom | 322 | 43.3 MB | 0 | 322 | 0 | 0 |
| Item/Cd_GCBand.kom | 1005 | 86.3 MB | 1 | 1004 | 0 | 0 |
| Item/Cd_GrandSchoolLook.kom | 976 | 78.9 MB | 0 | 976 | 0 | 0 |
| Item/Cd_HalloweenDay.kom | 376 | 13.3 MB | 0 | 376 | 0 | 0 |
| Item/Cd_HappyChristmas.kom | 180 | 8.0 MB | 0 | 180 | 0 | 0 |
| Item/Cd_HeirToThePale.kom | 1042 | 146.7 MB | 0 | 1042 | 0 | 0 |
| Item/Cd_Hypnotic.kom | 13 | 210.0 KB | 0 | 13 | 0 | 0 |
| Item/Cd_Justice.kom | 112 | 6.8 MB | 0 | 112 | 0 | 0 |
| Item/Cd_KerrieBeachVacation.kom | 1139 | 120.4 MB | 0 | 1139 | 0 | 0 |
| Item/Cd_Keter.kom | 112 | 8.0 MB | 0 | 112 | 0 | 0 |
| Item/Cd_LordOfTheOcean.kom | 1004 | 87.8 MB | 0 | 1004 | 0 | 0 |
| Item/Cd_LunarNightHunter.kom | 1285 | 141.5 MB | 0 | 1285 | 0 | 0 |
| Item/Cd_MadTeaParty.kom | 112 | 5.4 MB | 0 | 112 | 0 | 0 |
| Item/Cd_MemoriesOfFirstSnow.kom | 1028 | 122.0 MB | 0 | 1028 | 0 | 0 |
| Item/Cd_MoonChilds.kom | 108 | 3.7 MB | 0 | 108 | 0 | 0 |
| Item/Cd_MousyArmor.kom | 69 | 7.3 MB | 0 | 69 | 0 | 0 |
| Item/Cd_ObsidianCloud.kom | 1114 | 119.6 MB | 0 | 1114 | 0 | 0 |
| Item/Cd_PetitPicnic.kom | 1117 | 177.2 MB | 0 | 1117 | 0 | 0 |
| Item/Cd_PirateQueenKingOfGreed.kom | 932 | 105.0 MB | 0 | 932 | 0 | 0 |
| Item/Cd_ProjectRequiemSeiren.kom | 933 | 55.5 MB | 0 | 933 | 0 | 0 |
| Item/Cd_Romantasy.kom | 1057 | 109.9 MB | 0 | 1057 | 0 | 0 |
| Item/Cd_RoyalKnightOrder.kom | 968 | 78.5 MB | 0 | 968 | 0 | 0 |
| Item/Cd_RoyalMaid_RoyalButler.kom | 1011 | 101.8 MB | 0 | 1011 | 0 | 0 |
| Item/Cd_SeaDragonKing.kom | 1275 | 233.3 MB | 0 | 1275 | 0 | 0 |
| Item/Cd_ShadowAssassin.kom | 1086 | 105.6 MB | 0 | 1086 | 0 | 0 |
| Item/Cd_SnowCantabile.kom | 1007 | 127.3 MB | 0 | 1007 | 0 | 0 |
| Item/Cd_SpiritGuide.kom | 1102 | 180.3 MB | 0 | 1102 | 0 | 0 |
| Item/Cd_SpringMessengerFairy.kom | 932 | 101.4 MB | 0 | 932 | 0 | 0 |
| Item/Cd_StarChaserGuardian.kom | 929 | 64.8 MB | 0 | 929 | 0 | 0 |
| Item/Cd_SweetGcCafe.kom | 979 | 151.6 MB | 0 | 979 | 0 | 0 |
| Item/Cd_Tenebris.kom | 1124 | 103.1 MB | 0 | 1124 | 0 | 0 |
| Item/Cd_ThousandYearFox.kom | 979 | 96.7 MB | 0 | 979 | 0 | 0 |
| Item/Cd_TimePatrol.kom | 1256 | 185.1 MB | 0 | 1256 | 0 | 0 |
| Item/Cd_Troublemaker.kom | 1004 | 104.5 MB | 0 | 1004 | 0 | 0 |
| Item/Cd_TwilightPhantom.kom | 1027 | 119.0 MB | 0 | 1027 | 0 | 0 |
| Item/Cd_WhisperOfStar.kom | 1030 | 116.2 MB | 0 | 1030 | 0 | 0 |
| Item/Cd_WhiteCat_PhantomThief.kom | 933 | 65.1 MB | 0 | 933 | 0 | 0 |
| Item/Cd_WhiteRomance.kom | 1000 | 75.2 MB | 0 | 1000 | 0 | 0 |
| Item/Cd_WindChase.kom | 1025 | 96.3 MB | 0 | 1025 | 0 | 0 |
| Item/Cd_WonderLand.kom | 1004 | 118.6 MB | 0 | 1004 | 0 | 0 |
| Item/Cd_dinosaurArmor.kom | 69 | 8.1 MB | 0 | 69 | 0 | 0 |
| Item/Eq_DimensionGuardians.kom | 663 | 35.0 MB | 0 | 663 | 0 | 0 |
| Item/Eq_Void.kom | 960 | 136.6 MB | 0 | 960 | 0 | 0 |
| Item/Event.kom | 1895 | 231.2 MB | 0 | 1895 | 0 | 0 |
| Item/Motion_Icon.kom | 294 | 24.5 MB | 0 | 294 | 0 | 0 |
| Item/PC_Ai.kom | 2532 | 136.4 MB | 0 | 2532 | 0 | 0 |
| Item/PC_Decanee.kom | 2721 | 159.9 MB | 0 | 2721 | 0 | 0 |
| Item/PC_Kallia.kom | 2348 | 183.5 MB | 0 | 2348 | 0 | 0 |
| Item/PC_Uno.kom | 123 | 5.9 MB | 0 | 123 | 0 | 0 |
| Item/Pet_Agatha.kom | 23 | 6.8 MB | 3 | 20 | 0 | 0 |
| Item/Pet_Alpy.kom | 19 | 6.2 MB | 2 | 17 | 0 | 0 |
| Item/Pet_AwakenElesis.kom | 22 | 5.8 MB | 0 | 22 | 0 | 0 |
| Item/Pet_Bastien.kom | 18 | 6.7 MB | 1 | 17 | 0 | 0 |
| Item/Pet_Belia.kom | 21 | 6.5 MB | 1 | 20 | 0 | 0 |
| Item/Pet_Berry.kom | 22 | 6.6 MB | 1 | 21 | 0 | 0 |
| Item/Pet_Canapy.kom | 22 | 5.1 MB | 2 | 20 | 0 | 0 |
| Item/Pet_Carvin.kom | 26 | 14.1 MB | 3 | 23 | 0 | 0 |
| Item/Pet_Chaku.kom | 25 | 12.0 MB | 3 | 22 | 0 | 0 |
| Item/Pet_Clonel.kom | 22 | 4.0 MB | 2 | 20 | 0 | 0 |
| Item/Pet_Doryung.kom | 24 | 8.0 MB | 2 | 22 | 0 | 0 |
| Item/Pet_Eris.kom | 25 | 13.0 MB | 2 | 23 | 0 | 0 |
| Item/Pet_FoamWaWa.kom | 21 | 13.3 MB | 2 | 19 | 0 | 0 |
| Item/Pet_Gale.kom | 22 | 7.0 MB | 2 | 20 | 0 | 0 |
| Item/Pet_Glen.kom | 18 | 4.1 MB | 1 | 17 | 0 | 0 |
| Item/Pet_Haerang.kom | 21 | 16.2 MB | 1 | 20 | 0 | 0 |
| Item/Pet_Hide.kom | 19 | 14.2 MB | 0 | 19 | 0 | 0 |
| Item/Pet_Jakey.kom | 20 | 6.0 MB | 2 | 18 | 0 | 0 |
| Item/Pet_Karen.kom | 21 | 6.7 MB | 1 | 20 | 0 | 0 |
| Item/Pet_Kiki.kom | 25 | 12.4 MB | 3 | 22 | 0 | 0 |
| Item/Pet_Lisian.kom | 23 | 23.3 MB | 1 | 22 | 0 | 0 |
| Item/Pet_Luluca.kom | 17 | 8.3 MB | 0 | 17 | 0 | 0 |
| Item/Pet_MadHatty.kom | 17 | 9.3 MB | 0 | 17 | 0 | 0 |
| Item/Pet_Mati.kom | 19 | 11.0 MB | 2 | 17 | 0 | 0 |
| Item/Pet_Max.kom | 21 | 4.4 MB | 1 | 20 | 0 | 0 |
| Item/Pet_Meidi.kom | 17 | 15.6 MB | 0 | 17 | 0 | 0 |
| Item/Pet_Minue.kom | 22 | 9.0 MB | 1 | 21 | 0 | 0 |
| Item/Pet_Miu.kom | 22 | 6.2 MB | 2 | 20 | 0 | 0 |
| Item/Pet_Monggu.kom | 24 | 7.7 MB | 2 | 22 | 0 | 0 |
| Item/Pet_Mori.kom | 20 | 6.4 MB | 2 | 18 | 0 | 0 |
| Item/Pet_Nox.kom | 19 | 5.3 MB | 2 | 17 | 0 | 0 |
| Item/Pet_Polu.kom | 22 | 3.8 MB | 2 | 20 | 0 | 0 |
| Item/Pet_Pompom.kom | 22 | 4.5 MB | 2 | 20 | 0 | 0 |
| Item/Pet_Ramsey.kom | 33 | 6.1 MB | 3 | 30 | 0 | 0 |
| Item/Pet_Regulus.kom | 18 | 5.8 MB | 1 | 17 | 0 | 0 |
| Item/Pet_Roid.kom | 22 | 7.0 MB | 2 | 20 | 0 | 0 |
| Item/Pet_Rosie.kom | 18 | 5.0 MB | 1 | 17 | 0 | 0 |
| Item/Pet_Scar.kom | 20 | 5.1 MB | 2 | 18 | 0 | 0 |
| Item/Pet_Sherbet.kom | 22 | 8.4 MB | 1 | 21 | 0 | 0 |
| Item/Pet_Snappy.kom | 19 | 5.0 MB | 2 | 17 | 0 | 0 |
| Item/Pet_Solaen.kom | 21 | 8.2 MB | 2 | 19 | 0 | 0 |
| Item/Pet_Timi.kom | 20 | 4.8 MB | 3 | 17 | 0 | 0 |
| Item/Pet_Tuby.kom | 21 | 7.7 MB | 2 | 19 | 0 | 0 |
| Item/Pet_Veil.kom | 20 | 15.7 MB | 3 | 17 | 0 | 0 |
| Item/Pet_Zet.kom | 21 | 21.4 MB | 4 | 17 | 0 | 0 |
| Item/SeasonPass.kom | 4053 | 509.2 MB | 0 | 4053 | 0 | 0 |
| Model/etc.kom | 44 | 5.8 MB | 0 | 44 | 0 | 0 |
| Model/model_abta0.kom | 476 | 12.8 MB | 0 | 476 | 0 | 0 |
| Model/model_abta1.kom | 551 | 12.4 MB | 0 | 551 | 0 | 0 |
| Model/model_abta10.kom | 3284 | 150.6 MB | 0 | 3284 | 0 | 0 |
| Model/model_abta11.kom | 3832 | 185.4 MB | 0 | 3832 | 0 | 0 |
| Model/model_abta12.kom | 1842 | 103.7 MB | 0 | 1842 | 0 | 0 |
| Model/model_abta13.kom | 2346 | 112.8 MB | 0 | 2346 | 0 | 0 |
| Model/model_abta14.kom | 2966 | 134.5 MB | 0 | 2966 | 0 | 0 |
| Model/model_abta15.kom | 1800 | 92.8 MB | 0 | 1800 | 0 | 0 |
| Model/model_abta16.kom | 2077 | 110.8 MB | 0 | 2077 | 0 | 0 |
| Model/model_abta17.kom | 2109 | 114.6 MB | 0 | 2109 | 0 | 0 |
| Model/model_abta18.kom | 1505 | 97.7 MB | 0 | 1505 | 0 | 0 |
| Model/model_abta19.kom | 2181 | 106.7 MB | 0 | 2181 | 0 | 0 |
| Model/model_abta2.kom | 602 | 12.7 MB | 0 | 602 | 0 | 0 |
| Model/model_abta20.kom | 2143 | 113.6 MB | 0 | 2143 | 0 | 0 |
| Model/model_abta21.kom | 517 | 36.2 MB | 0 | 517 | 0 | 0 |
| Model/model_abta22.kom | 2881 | 136.9 MB | 0 | 2881 | 0 | 0 |
| Model/model_abta23.kom | 2950 | 139.3 MB | 0 | 2950 | 0 | 0 |
| Model/model_abta24.kom | 881 | 43.8 MB | 0 | 881 | 0 | 0 |
| Model/model_abta3.kom | 664 | 15.5 MB | 0 | 664 | 0 | 0 |
| Model/model_abta4.kom | 910 | 27.2 MB | 0 | 910 | 0 | 0 |
| Model/model_abta5.kom | 354 | 11.1 MB | 0 | 354 | 0 | 0 |
| Model/model_abta6.kom | 844 | 27.0 MB | 0 | 844 | 0 | 0 |
| Model/model_abta7.kom | 454 | 16.7 MB | 0 | 454 | 0 | 0 |
| Model/model_abta8.kom | 1550 | 49.2 MB | 0 | 1550 | 0 | 0 |
| Model/model_abta9.kom | 5087 | 222.4 MB | 0 | 5087 | 0 | 0 |
| Model/model_face.kom | 486 | 4.5 MB | 0 | 486 | 0 | 0 |
| Model/model_monster.kom | 120 | 8.1 MB | 0 | 120 | 0 | 0 |
| Model/model_npc.kom | 18 | 1.1 MB | 0 | 18 | 0 | 0 |
| Model/model_pet.kom | 34 | 3.4 MB | 0 | 34 | 0 | 0 |
| Motion/motion_char0.kom | 137 | 7.8 MB | 0 | 137 | 0 | 0 |
| Motion/motion_char1.kom | 198 | 12.7 MB | 0 | 198 | 0 | 0 |
| Motion/motion_char2.kom | 144 | 8.7 MB | 0 | 144 | 0 | 0 |
| Motion/motion_char3.kom | 167 | 9.6 MB | 0 | 167 | 0 | 0 |
| Motion/motion_char4.kom | 326 | 23.8 MB | 0 | 326 | 0 | 0 |
| Motion/motion_char5.kom | 281 | 17.7 MB | 0 | 281 | 0 | 0 |
| Motion/motion_char6.kom | 218 | 19.9 MB | 0 | 218 | 0 | 0 |
| Motion/motion_char7.kom | 118 | 6.9 MB | 0 | 118 | 0 | 0 |
| Motion/motion_couple.kom | 32 | 3.8 MB | 0 | 32 | 0 | 0 |
| Motion/motion_damage0.kom | 57 | 7.2 MB | 0 | 57 | 0 | 0 |
| Motion/motion_egoitem.kom | 179 | 67.2 MB | 0 | 179 | 0 | 0 |
| Motion/motion_emotion.kom | 134 | 55.1 MB | 0 | 134 | 0 | 0 |
| Motion/motion_monster0.kom | 232 | 28.1 MB | 0 | 232 | 0 | 0 |
| Motion/motion_monster1.kom | 221 | 27.2 MB | 0 | 221 | 0 | 0 |
| Motion/motion_monster2.kom | 177 | 25.2 MB | 0 | 177 | 0 | 0 |
| Motion/motion_monster3.kom | 222 | 19.9 MB | 0 | 222 | 0 | 0 |
| Motion/motion_monster4.kom | 365 | 42.5 MB | 0 | 365 | 0 | 0 |
| Motion/motion_npc.kom | 53 | 12.7 MB | 0 | 53 | 0 | 0 |
| Motion/motion_pet0.kom | 127 | 15.4 MB | 0 | 127 | 0 | 0 |
| Motion/motion_pet1.kom | 133 | 15.4 MB | 0 | 133 | 0 | 0 |
| Motion/motion_pet2.kom | 217 | 32.6 MB | 0 | 217 | 0 | 0 |
| Motion/motion_pet_egg.kom | 66 | 1.3 MB | 0 | 66 | 0 | 0 |
| ResSet/AzitCommonData.kom | 66 | 14.1 MB | 0 | 66 | 0 | 0 |
| ResSet/Caxias.kom | 26 | 9.5 MB | 8 | 18 | 0 | 0 |
| ResSet/ChaosLand1.kom | 163 | 26.0 MB | 29 | 134 | 0 | 0 |
| ResSet/ChaosLand2.kom | 152 | 26.7 MB | 35 | 117 | 0 | 0 |
| ResSet/ChaosLand3.kom | 140 | 21.9 MB | 28 | 112 | 0 | 0 |
| ResSet/ChaosLand4.kom | 139 | 28.9 MB | 25 | 114 | 0 | 0 |
| ResSet/Char_Amy4.kom | 276 | 38.2 MB | 101 | 175 | 0 | 0 |
| ResSet/Char_Asin1.kom | 229 | 30.6 MB | 93 | 136 | 0 | 0 |
| ResSet/Char_Asin2.kom | 99 | 8.6 MB | 24 | 75 | 0 | 0 |
| ResSet/Char_Beigas1.kom | 246 | 20.5 MB | 99 | 147 | 0 | 0 |
| ResSet/Char_Common.kom | 27 | 1.6 MB | 0 | 27 | 0 | 0 |
| ResSet/Char_Dio1.kom | 243 | 21.1 MB | 86 | 157 | 0 | 0 |
| ResSet/Char_Dio2.kom | 156 | 10.8 MB | 38 | 118 | 0 | 0 |
| ResSet/Char_Dio3.kom | 149 | 11.9 MB | 27 | 122 | 0 | 0 |
| ResSet/Char_Dio4.kom | 143 | 15.4 MB | 24 | 119 | 0 | 0 |
| ResSet/Char_Edel.kom | 178 | 14.7 MB | 57 | 121 | 0 | 0 |
| ResSet/Char_Edel2.kom | 67 | 4.8 MB | 9 | 58 | 0 | 0 |
| ResSet/Char_Jin2.kom | 141 | 14.2 MB | 71 | 70 | 0 | 0 |
| ResSet/Char_Jin4.kom | 146 | 14.6 MB | 67 | 79 | 0 | 0 |
| ResSet/Char_JinRenew.kom | 7 | 211.0 KB | 0 | 7 | 0 | 0 |
| ResSet/Char_Ley1.kom | 182 | 18.5 MB | 66 | 116 | 0 | 0 |
| ResSet/Char_Ley2.kom | 166 | 15.7 MB | 45 | 121 | 0 | 0 |
| ResSet/Char_Ley3.kom | 94 | 9.2 MB | 27 | 67 | 0 | 0 |
| ResSet/Char_Ley4.kom | 118 | 12.8 MB | 42 | 76 | 0 | 0 |
| ResSet/Char_Lime1.kom | 192 | 27.7 MB | 87 | 105 | 0 | 0 |
| ResSet/Char_Lime2.kom | 97 | 9.5 MB | 30 | 67 | 0 | 0 |
| ResSet/Char_Lupus.kom | 329 | 23.1 MB | 116 | 213 | 0 | 0 |
| ResSet/Char_Mari.kom | 219 | 18.5 MB | 120 | 99 | 0 | 0 |
| ResSet/Char_Mari1.kom | 199 | 15.9 MB | 57 | 142 | 0 | 0 |
| ResSet/Char_Mari2.kom | 158 | 17.6 MB | 54 | 104 | 0 | 0 |
| ResSet/Char_Mari3.kom | 136 | 14.6 MB | 21 | 115 | 0 | 0 |
| ResSet/Char_MariSkilltree.kom | 111 | 8.4 MB | 21 | 90 | 0 | 0 |
| ResSet/Char_Rin1.kom | 156 | 13.7 MB | 51 | 105 | 0 | 0 |
| ResSet/Char_Rin2.kom | 100 | 11.8 MB | 27 | 73 | 0 | 0 |
| ResSet/Char_Rin3.kom | 64 | 6.3 MB | 6 | 58 | 0 | 0 |
| ResSet/Char_Rin4.kom | 150 | 17.9 MB | 36 | 114 | 0 | 0 |
| ResSet/Char_RonanRenew.kom | 90 | 6.3 MB | 21 | 69 | 0 | 0 |
| ResSet/Char_SP4.kom | 294 | 41.3 MB | 138 | 156 | 0 | 0 |
| ResSet/Char_Sieg2.kom | 142 | 15.2 MB | 67 | 75 | 0 | 0 |
| ResSet/Char_Sieg3.kom | 136 | 14.4 MB | 58 | 78 | 0 | 0 |
| ResSet/Char_Sieg4.kom | 155 | 17.9 MB | 50 | 105 | 0 | 0 |
| ResSet/Char_Special4_Type2.kom | 94 | 10.3 MB | 51 | 43 | 0 | 0 |
| ResSet/Char_Uno1.kom | 84 | 8.3 MB | 73 | 11 | 0 | 0 |
| ResSet/Char_Zero1.kom | 255 | 20.8 MB | 70 | 185 | 0 | 0 |
| ResSet/Char_Zero2.kom | 146 | 12.7 MB | 30 | 116 | 0 | 0 |
| ResSet/Char_Zero3.kom | 99 | 9.6 MB | 15 | 84 | 0 | 0 |
| ResSet/Char_Zero4.kom | 102 | 9.8 MB | 27 | 75 | 0 | 0 |
| ResSet/CoordiCommon.kom | 1 | 376.5 KB | 0 | 1 | 0 | 0 |
| ResSet/Desert1.kom | 177 | 26.0 MB | 21 | 156 | 0 | 0 |
| ResSet/Desert2.kom | 157 | 21.2 MB | 22 | 135 | 0 | 0 |
| ResSet/Desert3.kom | 128 | 12.6 MB | 19 | 109 | 0 | 0 |
| ResSet/Desert4.kom | 168 | 25.4 MB | 26 | 142 | 0 | 0 |
| ResSet/Dota.kom | 20 | 3.4 MB | 3 | 17 | 0 | 0 |
| ResSet/DropBox.kom | 39 | 2.4 MB | 0 | 39 | 0 | 0 |
| ResSet/DunArachnesCobweb.kom | 59 | 15.1 MB | 9 | 50 | 0 | 0 |
| ResSet/DunAtelier.kom | 91 | 18.8 MB | 3 | 88 | 0 | 0 |
| ResSet/DunCarnival.kom | 126 | 20.0 MB | 36 | 90 | 0 | 0 |
| ResSet/DunCombat.kom | 134 | 11.6 MB | 0 | 134 | 0 | 0 |
| ResSet/DunCownatSlippedLand.kom | 169 | 35.5 MB | 11 | 158 | 0 | 0 |
| ResSet/DunCursedGarden.kom | 99 | 18.4 MB | 6 | 93 | 0 | 0 |
| ResSet/DunDemensionFrontier.kom | 24 | 6.9 MB | 0 | 24 | 0 | 0 |
| ResSet/DunDesert.kom | 151 | 18.6 MB | 12 | 139 | 0 | 0 |
| ResSet/DunExtinction.kom | 76 | 26.4 MB | 9 | 67 | 0 | 0 |
| ResSet/DunGiganticGorgos.kom | 40 | 23.3 MB | 1 | 25 | 14 | 0 |
| ResSet/DunGolemGrave.kom | 11 | 2.9 MB | 0 | 11 | 0 | 0 |
| ResSet/DunGoliathHabitat.kom | 48 | 6.0 MB | 0 | 48 | 0 | 0 |
| ResSet/DunGroundOfDespair.kom | 98 | 19.2 MB | 0 | 98 | 0 | 0 |
| ResSet/DunHuntingField.kom | 17 | 6.9 MB | 0 | 17 | 0 | 0 |
| ResSet/DunKaruel.kom | 130 | 17.1 MB | 2 | 128 | 0 | 0 |
| ResSet/DunKaruelBorder.kom | 116 | 18.7 MB | 0 | 116 | 0 | 0 |
| ResSet/DunLandOfGoldenSlimeKing.kom | 4 | 237.0 KB | 0 | 4 | 0 | 0 |
| ResSet/DunLandOfJudgment.kom | 63 | 43.8 MB | 21 | 42 | 0 | 0 |
| ResSet/DunLibrary.kom | 113 | 22.8 MB | 5 | 108 | 0 | 0 |
| ResSet/DunNightMarket.kom | 238 | 50.2 MB | 35 | 203 | 0 | 0 |
| ResSet/DunPyramid.kom | 162 | 22.0 MB | 34 | 128 | 0 | 0 |
| ResSet/DunRaCanyon.kom | 152 | 27.1 MB | 23 | 129 | 0 | 0 |
| ResSet/DunRaid_BerkasLair.kom | 167 | 45.6 MB | 0 | 167 | 0 | 0 |
| ResSet/DunRefectoring.kom | 313 | 36.4 MB | 33 | 280 | 0 | 0 |
| ResSet/DunRevolt.kom | 126 | 13.7 MB | 2 | 124 | 0 | 0 |
| ResSet/DunSeason5.kom | 52 | 14.4 MB | 0 | 52 | 0 | 0 |
| ResSet/DunShadowForest.kom | 145 | 19.9 MB | 0 | 145 | 0 | 0 |
| ResSet/DunSoiledBasement.kom | 126 | 19.0 MB | 9 | 117 | 0 | 0 |
| ResSet/DunSpirit.kom | 82 | 18.3 MB | 0 | 82 | 0 | 0 |
| ResSet/DunTrain.kom | 210 | 38.6 MB | 51 | 159 | 0 | 0 |
| ResSet/Dun_Harrier_01.kom | 244 | 49.2 MB | 0 | 174 | 70 | 0 |
| ResSet/Dun_Harrier_02.kom | 265 | 40.5 MB | 0 | 193 | 72 | 0 |
| ResSet/Dun_Harrier_03.kom | 297 | 68.2 MB | 0 | 212 | 85 | 0 |
| ResSet/Dun_Harrier_Common.kom | 97 | 28.3 MB | 0 | 90 | 7 | 0 |
| ResSet/DungeonZig.kom | 96 | 12.5 MB | 0 | 96 | 0 | 0 |
| ResSet/EventRes.kom | 22 | 1.2 MB | 0 | 22 | 0 | 0 |
| ResSet/Hero1.kom | 140 | 60.9 MB | 49 | 91 | 0 | 0 |
| ResSet/Hero2.kom | 162 | 32.1 MB | 49 | 113 | 0 | 0 |
| ResSet/LazyGenius.kom | 90 | 8.6 MB | 12 | 78 | 0 | 0 |
| ResSet/Loading_CharMotion.kom | 81 | 236.1 KB | 0 | 81 | 0 | 0 |
| ResSet/Map_Fight.kom | 21 | 9.8 MB | 0 | 21 | 0 | 0 |
| ResSet/Mission_npc.kom | 59 | 11.8 MB | 0 | 59 | 0 | 0 |
| ResSet/NewDun2022.kom | 23 | 622.8 KB | 0 | 22 | 1 | 0 |
| ResSet/NightSwamp.kom | 106 | 15.5 MB | 21 | 85 | 0 | 0 |
| ResSet/Pepero_desperado.kom | 3 | 472.6 KB | 0 | 3 | 0 | 0 |
| ResSet/PetAlice.kom | 30 | 6.0 MB | 4 | 26 | 0 | 0 |
| ResSet/PetAlt.kom | 23 | 1.6 MB | 2 | 21 | 0 | 0 |
| ResSet/PetAnyMomo.kom | 24 | 4.3 MB | 0 | 24 | 0 | 0 |
| ResSet/PetAriel.kom | 21 | 2.7 MB | 1 | 20 | 0 | 0 |
| ResSet/PetAron.kom | 22 | 2.9 MB | 0 | 22 | 0 | 0 |
| ResSet/PetArsen.kom | 22 | 4.2 MB | 2 | 20 | 0 | 0 |
| ResSet/PetAslan.kom | 22 | 4.5 MB | 0 | 22 | 0 | 0 |
| ResSet/PetAstarot.kom | 22 | 3.6 MB | 0 | 22 | 0 | 0 |
| ResSet/PetBakunawa.kom | 22 | 5.4 MB | 0 | 22 | 0 | 0 |
| ResSet/PetBlackDragon.kom | 27 | 5.8 MB | 5 | 22 | 0 | 0 |
| ResSet/PetBlackSlime.kom | 22 | 1.5 MB | 0 | 22 | 0 | 0 |
| ResSet/PetBlitzchen.kom | 118 | 35.7 MB | 3 | 115 | 0 | 0 |
| ResSet/PetBurubis.kom | 26 | 3.8 MB | 3 | 23 | 0 | 0 |
| ResSet/PetBuzzy.kom | 43 | 6.2 MB | 2 | 41 | 0 | 0 |
| ResSet/PetCasanova.kom | 27 | 2.8 MB | 2 | 25 | 0 | 0 |
| ResSet/PetCatbot.kom | 21 | 4.4 MB | 0 | 21 | 0 | 0 |
| ResSet/PetChoucring.kom | 26 | 5.0 MB | 4 | 22 | 0 | 0 |
| ResSet/PetChristmasPengPeng.kom | 20 | 2.5 MB | 0 | 20 | 0 | 0 |
| ResSet/PetClara.kom | 22 | 5.2 MB | 2 | 20 | 0 | 0 |
| ResSet/PetCommender.kom | 23 | 2.8 MB | 3 | 20 | 0 | 0 |
| ResSet/PetCordelia.kom | 20 | 2.1 MB | 1 | 19 | 0 | 0 |
| ResSet/PetCrako.kom | 20 | 3.2 MB | 0 | 20 | 0 | 0 |
| ResSet/PetDKMark3.kom | 22 | 3.7 MB | 2 | 20 | 0 | 0 |
| ResSet/PetDarkAmon.kom | 23 | 4.0 MB | 1 | 22 | 0 | 0 |
| ResSet/PetDarkNightmare.kom | 24 | 4.4 MB | 2 | 22 | 0 | 0 |
| ResSet/PetDarkSpirit.kom | 21 | 1.8 MB | 0 | 21 | 0 | 0 |
| ResSet/PetDuel.kom | 24 | 5.9 MB | 0 | 24 | 0 | 0 |
| ResSet/PetEmily.kom | 23 | 2.5 MB | 3 | 20 | 0 | 0 |
| ResSet/PetFlareBeast.kom | 25 | 4.2 MB | 1 | 24 | 0 | 0 |
| ResSet/PetFoxNineTails.kom | 20 | 4.1 MB | 0 | 20 | 0 | 0 |
| ResSet/PetFrancoise.kom | 28 | 4.3 MB | 0 | 28 | 0 | 0 |
| ResSet/PetGaikoz.kom | 22 | 2.3 MB | 2 | 20 | 0 | 0 |
| ResSet/PetGhost.kom | 25 | 8.0 MB | 3 | 22 | 0 | 0 |
| ResSet/PetGriffith.kom | 19 | 3.2 MB | 0 | 19 | 0 | 0 |
| ResSet/PetGwen.kom | 27 | 4.5 MB | 3 | 24 | 0 | 0 |
| ResSet/PetHaetae.kom | 22 | 3.6 MB | 0 | 22 | 0 | 0 |
| ResSet/PetHound.kom | 25 | 2.9 MB | 0 | 25 | 0 | 0 |
| ResSet/PetHulagirl.kom | 22 | 6.4 MB | 1 | 21 | 0 | 0 |
| ResSet/PetIceDragon.kom | 22 | 4.2 MB | 0 | 22 | 0 | 0 |
| ResSet/PetJrDarkpriest.kom | 25 | 3.4 MB | 0 | 25 | 0 | 0 |
| ResSet/PetJrJack.kom | 28 | 4.9 MB | 5 | 23 | 0 | 0 |
| ResSet/PetKazeaze.kom | 22 | 2.5 MB | 2 | 20 | 0 | 0 |
| ResSet/PetKelly.kom | 26 | 3.5 MB | 4 | 22 | 0 | 0 |
| ResSet/PetKeroro.kom | 22 | 5.0 MB | 0 | 22 | 0 | 0 |
| ResSet/PetKeter.kom | 22 | 4.4 MB | 0 | 22 | 0 | 0 |
| ResSet/PetKitty.kom | 27 | 4.8 MB | 2 | 25 | 0 | 0 |
| ResSet/PetKkambu.kom | 25 | 5.4 MB | 1 | 24 | 0 | 0 |
| ResSet/PetKogB.kom | 26 | 5.4 MB | 0 | 26 | 0 | 0 |
| ResSet/PetKogMark1.kom | 20 | 411.8 KB | 0 | 20 | 0 | 0 |
| ResSet/PetKogMark2.kom | 20 | 452.8 KB | 0 | 20 | 0 | 0 |
| ResSet/PetKogMark3.kom | 20 | 657.7 KB | 0 | 20 | 0 | 0 |
| ResSet/PetKumi.kom | 22 | 4.5 MB | 2 | 20 | 0 | 0 |
| ResSet/PetKungji.kom | 24 | 2.2 MB | 0 | 24 | 0 | 0 |
| ResSet/PetKungjiElder.kom | 22 | 2.3 MB | 0 | 22 | 0 | 0 |
| ResSet/PetLeona.kom | 66 | 18.8 MB | 0 | 66 | 0 | 0 |
| ResSet/PetLesley.kom | 33 | 5.8 MB | 3 | 30 | 0 | 0 |
| ResSet/PetLittleFoxNineTails.kom | 20 | 4.1 MB | 0 | 20 | 0 | 0 |
| ResSet/PetLucy.kom | 23 | 2.7 MB | 1 | 22 | 0 | 0 |
| ResSet/PetMashimaro.kom | 25 | 4.5 MB | 0 | 25 | 0 | 0 |
| ResSet/PetMedusa.kom | 21 | 6.1 MB | 0 | 21 | 0 | 0 |
| ResSet/PetMermairing.kom | 22 | 3.8 MB | 0 | 22 | 0 | 0 |
| ResSet/PetMiniElesis.kom | 24 | 3.1 MB | 1 | 23 | 0 | 0 |
| ResSet/PetMiracleMermairing.kom | 23 | 3.5 MB | 0 | 23 | 0 | 0 |
| ResSet/PetMoonBunny.kom | 24 | 5.0 MB | 0 | 24 | 0 | 0 |
| ResSet/PetMuring.kom | 20 | 941.8 KB | 0 | 20 | 0 | 0 |
| ResSet/PetPiero.kom | 19 | 1.9 MB | 0 | 19 | 0 | 0 |
| ResSet/PetPiro.kom | 21 | 3.9 MB | 0 | 21 | 0 | 0 |
| ResSet/PetPlubell.kom | 24 | 6.5 MB | 1 | 23 | 0 | 0 |
| ResSet/PetQuMing.kom | 23 | 3.6 MB | 3 | 20 | 0 | 0 |
| ResSet/PetRamiel.kom | 26 | 5.7 MB | 0 | 26 | 0 | 0 |
| ResSet/PetRencia.kom | 26 | 4.2 MB | 1 | 25 | 0 | 0 |
| ResSet/PetRica.kom | 33 | 4.7 MB | 10 | 23 | 0 | 0 |
| ResSet/PetRickoon.kom | 22 | 2.6 MB | 1 | 21 | 0 | 0 |
| ResSet/PetRuru.kom | 131 | 26.5 MB | 4 | 127 | 0 | 0 |
| ResSet/PetSaku.kom | 20 | 3.4 MB | 0 | 20 | 0 | 0 |
| ResSet/PetSeamus.kom | 21 | 4.2 MB | 1 | 20 | 0 | 0 |
| ResSet/PetSelion.kom | 24 | 4.3 MB | 2 | 22 | 0 | 0 |
| ResSet/PetThanatos.kom | 20 | 4.1 MB | 0 | 20 | 0 | 0 |
| ResSet/PetTomo.kom | 23 | 4.6 MB | 0 | 23 | 0 | 0 |
| ResSet/PetToonyDog.kom | 20 | 2.4 MB | 0 | 20 | 0 | 0 |
| ResSet/PetTricky.kom | 20 | 2.9 MB | 0 | 20 | 0 | 0 |
| ResSet/PetVictor.kom | 22 | 2.7 MB | 0 | 22 | 0 | 0 |
| ResSet/PetWorldcupTomo.kom | 28 | 4.2 MB | 0 | 28 | 0 | 0 |
| ResSet/PetZidler.kom | 24 | 6.2 MB | 0 | 24 | 0 | 0 |
| ResSet/Pet_BlackBear.kom | 24 | 4.5 MB | 4 | 20 | 0 | 0 |
| ResSet/Pet_ChristmasAlice.kom | 26 | 5.7 MB | 0 | 26 | 0 | 0 |
| ResSet/Pet_ChristmasLesley.kom | 24 | 5.6 MB | 0 | 24 | 0 | 0 |
| ResSet/Pet_ChristmasMaryJain.kom | 22 | 4.7 MB | 0 | 22 | 0 | 0 |
| ResSet/Pet_ChunRang.kom | 26 | 6.6 MB | 4 | 22 | 0 | 0 |
| ResSet/Pet_ChunRyeongA.kom | 23 | 3.5 MB | 0 | 23 | 0 | 0 |
| ResSet/Pet_Devilion.kom | 22 | 4.7 MB | 0 | 22 | 0 | 0 |
| ResSet/Pet_Edna.kom | 22 | 4.2 MB | 0 | 22 | 0 | 0 |
| ResSet/Pet_Gwishinee.kom | 24 | 2.7 MB | 0 | 24 | 0 | 0 |
| ResSet/Pet_Lui.kom | 26 | 4.1 MB | 1 | 25 | 0 | 0 |
| ResSet/Pet_Ordo.kom | 20 | 5.7 MB | 0 | 20 | 0 | 0 |
| ResSet/Pet_Periot.kom | 21 | 2.9 MB | 0 | 21 | 0 | 0 |
| ResSet/Pet_Zoro.kom | 22 | 3.9 MB | 0 | 22 | 0 | 0 |
| ResSet/Renew_Arme.kom | 43 | 6.1 MB | 3 | 40 | 0 | 0 |
| ResSet/Renew_Char.kom | 49 | 4.0 MB | 0 | 49 | 0 | 0 |
| ResSet/Renew_Elesis.kom | 102 | 7.9 MB | 1 | 101 | 0 | 0 |
| ResSet/Renew_Lire2.kom | 90 | 9.3 MB | 0 | 90 | 0 | 0 |
| ResSet/SavingSystem.kom | 103 | 4.3 MB | 0 | 103 | 0 | 0 |
| ResSet/ShortMenuUI.kom | 24 | 8.9 MB | 0 | 24 | 0 | 0 |
| ResSet/Silverland5.kom | 107 | 15.5 MB | 29 | 78 | 0 | 0 |
| ResSet/Silverland6.kom | 58 | 10.3 MB | 20 | 38 | 0 | 0 |
| ResSet/Silverland7.kom | 146 | 16.9 MB | 21 | 125 | 0 | 0 |
| ResSet/Skill_Amy1.kom | 283 | 33.2 MB | 129 | 154 | 0 | 0 |
| ResSet/Skill_Jin1.kom | 151 | 11.3 MB | 57 | 94 | 0 | 0 |
| ResSet/Skill_Ronan1.kom | 405 | 39.2 MB | 270 | 135 | 0 | 0 |
| ResSet/Skill_Ryan0.kom | 266 | 28.6 MB | 198 | 68 | 0 | 0 |
| ResSet/Skill_Sieg1.kom | 230 | 28.3 MB | 114 | 116 | 0 | 0 |
| ResSet/WaterDungeon.kom | 61 | 7.8 MB | 0 | 61 | 0 | 0 |
| ResSet/Xenia5.kom | 140 | 23.7 MB | 46 | 94 | 0 | 0 |
| ResSet/Xenia6.kom | 150 | 29.4 MB | 32 | 118 | 0 | 0 |
| ResSet/Xenia7.kom | 122 | 23.7 MB | 31 | 91 | 0 | 0 |
| ResSet/Xenia8.kom | 179 | 40.9 MB | 41 | 138 | 0 | 0 |
| ResSet/pet_Dokkaebi.kom | 24 | 4.0 MB | 1 | 23 | 0 | 0 |
| ResSet/pet_elena.kom | 22 | 3.0 MB | 1 | 21 | 0 | 0 |
| ResSet/pet_monkey.kom | 23 | 4.0 MB | 1 | 22 | 0 | 0 |
| ResSet/petmaid.kom | 27 | 4.9 MB | 5 | 22 | 0 | 0 |
| ResSet/petsarimanok.kom | 22 | 2.5 MB | 2 | 20 | 0 | 0 |
| ResSet/petsmallmaid.kom | 27 | 3.8 MB | 3 | 24 | 0 | 0 |
| ResSet/pettlek.kom | 20 | 3.9 MB | 0 | 20 | 0 | 0 |
| ResSet/rockpaperscissors.kom | 8 | 5.8 MB | 1 | 7 | 0 | 0 |
| Resource/061298C3C04B109827ED39939BCADE71.kom | 1004 | 194.1 MB | 0 | 1004 | 0 | 0 |
| Resource/068CC2D99C05E89CCFA47B47B0BF44D8.kom | 101 | 76.4 MB | 101 | 0 | 0 | 0 |
| Resource/10965284E7E2A2BBC387840C52033CB5.kom | 36 | 21.1 MB | 13 | 23 | 0 | 0 |
| Resource/173EC722F9329EBD0C6C3E9327B86230.kom | 1180 | 249.4 MB | 0 | 1180 | 0 | 0 |
| Resource/17A3806F30227F972C598A8C97C17621.kom | 1033 | 136.0 MB | 0 | 1033 | 0 | 0 |
| Resource/190C7F3E05761A4695D212E745721A20.kom | 243 | 135.9 MB | 0 | 177 | 66 | 0 |
| Resource/1B36BB17DC7829E1A90881E55ACB5033.kom | 960 | 236.2 MB | 0 | 960 | 0 | 0 |
| Resource/1E83EF8C9D5EB8B48BFBFBC36099EF2F.kom | 981 | 166.7 MB | 0 | 981 | 0 | 0 |
| Resource/1EDFC4F635CCF1093709F0BCB94B6200.kom | 74 | 4.9 MB | 0 | 74 | 0 | 0 |
| Resource/2069FECE8D10F6C15F80222651C86C1C.kom | 1057 | 211.2 MB | 0 | 1057 | 0 | 0 |
| Resource/2573A0B108F6957810A559E61EB3DE8A.kom | 1054 | 138.6 MB | 0 | 1054 | 0 | 0 |
| Resource/2F42E33A25DD578003C8283CAD0FCE00.kom | 22 | 11.1 MB | 3 | 19 | 0 | 0 |
| Resource/3064CACC2E74082CF0390A511124C9FF.kom | 1526 | 93.8 MB | 0 | 1526 | 0 | 0 |
| Resource/31A834AC5C4DDF3B8220A6039581CF57.kom | 21 | 7.7 MB | 2 | 19 | 0 | 0 |
| Resource/36ACA022F2AF073416B43AEF5F9D8E65.kom | 26 | 14.8 MB | 0 | 26 | 0 | 0 |
| Resource/3947711398A0151AF0A6893D2312965B.kom | 32 | 684.6 KB | 0 | 0 | 32 | 0 |
| Resource/3A3B5B59F6E6F6E71D7D1ABB0DE2DCBB.kom | 74 | 4.3 MB | 0 | 74 | 0 | 0 |
| Resource/3CDB802FA1217CCBE946C0B05C8FD4C1.kom | 32 | 684.9 KB | 0 | 0 | 32 | 0 |
| Resource/4046E6A2D0514DDDB9B37120B8531C6F.kom | 25 | 17.9 MB | 3 | 22 | 0 | 0 |
| Resource/428814AEE19A131CF5D060DE4C534C8C.kom | 42 | 29.3 MB | 42 | 0 | 0 | 0 |
| Resource/469CC4EE8D1D13F54DF35C2685428FC0.kom | 187 | 180.7 MB | 0 | 113 | 74 | 0 |
| Resource/4C53D2F7F252163F595CCB7C66F3B3C8.kom | 21 | 11.4 MB | 2 | 19 | 0 | 0 |
| Resource/51A3E2004537A0573EDD9F7D606C79B6.kom | 1584 | 108.2 MB | 0 | 1584 | 0 | 0 |
| Resource/51D2132BE7762E948F39C143CFCB6453.kom | 149 | 7.8 MB | 0 | 149 | 0 | 0 |
| Resource/5286BFC03AA7E9A7C2E89830CF7E21B2.kom | 74 | 4.3 MB | 0 | 74 | 0 | 0 |
| Resource/52B2C73264618BFC67E99E1897D6BF15.kom | 19 | 10.9 MB | 0 | 19 | 0 | 0 |
| Resource/56188D82A19D141C80EF5BE7A48C6A49.kom | 214 | 260.3 MB | 0 | 141 | 73 | 0 |
| Resource/57A73825254D7E4AF9B84CF967754AB9.kom | 140 | 49.8 MB | 0 | 140 | 0 | 0 |
| Resource/5B0CD2337DFB38CBF7E029DF524B290C.kom | 32 | 838.8 KB | 0 | 0 | 32 | 0 |
| Resource/5E1D54F70AB690A53E7C81C0EF62E4EB.kom | 74 | 3.6 MB | 0 | 74 | 0 | 0 |
| Resource/620BE60318DCFE487D418232EC7737F6.kom | 13 | 239.2 KB | 0 | 0 | 13 | 0 |
| Resource/62BD536EA51CAB7F5452E5DF56C7E754.kom | 1126 | 269.0 MB | 0 | 1126 | 0 | 0 |
| Resource/63553B10F4EAC92B4A66A956C999F562.kom | 1005 | 182.5 MB | 0 | 1005 | 0 | 0 |
| Resource/681C6ABBA8B8EF2AAF33E7315427CEA8.kom | 74 | 4.1 MB | 0 | 74 | 0 | 0 |
| Resource/681D0FE4C25ED05DCC1610FF27ED595B.kom | 19 | 6.7 MB | 2 | 17 | 0 | 0 |
| Resource/690F0FFB8BBCAEC2800961AAFB7235C4.kom | 19 | 22.7 MB | 0 | 19 | 0 | 0 |
| Resource/6CDD6C802B2196E5CA5B4E7323F46055.kom | 1058 | 255.6 MB | 0 | 1058 | 0 | 0 |
| Resource/70BFE3723C1C4B017A81A6DAA6B5FF7B.kom | 307 | 76.4 MB | 0 | 307 | 0 | 0 |
| Resource/71F433FB9A88B8FF8CB58C7F50B49EDD.kom | 144 | 4.0 MB | 0 | 144 | 0 | 0 |
| Resource/76C960E3C1067E33FA5980F02044E98C.kom | 1 | 774.7 KB | 1 | 0 | 0 | 0 |
| Resource/795E8562AB7F358BDF1A7A6F2065C193.kom | 17 | 12.6 MB | 0 | 17 | 0 | 0 |
| Resource/7E706A002BA51184EA1EF12DC11AEC54.kom | 1419 | 292.0 MB | 1173 | 245 | 1 | 0 |
| Resource/82DA0069EF7911582950D0AEDB4DC49B.kom | 72 | 3.8 MB | 0 | 72 | 0 | 0 |
| Resource/83870DDE9FA7E208425054A76055F5D0.kom | 1254 | 294.8 MB | 0 | 1254 | 0 | 0 |
| Resource/853A83EE7B80D61A74CB16074A7C7AEF.kom | 23 | 510.1 KB | 0 | 0 | 23 | 0 |
| Resource/85F03936BEEFC7E0EAD76A11328D7786.kom | 250 | 166.0 MB | 0 | 173 | 77 | 0 |
| Resource/8640BC5E1A2C329750D69BCDBA56780E.kom | 13 | 1.9 MB | 13 | 0 | 0 | 0 |
| Resource/879D0344C87E4088DF23F952AEAE60F5.kom | 22 | 10.2 MB | 2 | 20 | 0 | 0 |
| Resource/8A8486CB6ED67375016465D65E2AE3A9.kom | 173 | 11.1 MB | 0 | 173 | 0 | 0 |
| Resource/94E6C2E2A2C61996357D6708393DE13F.kom | 120 | 4.6 MB | 0 | 120 | 0 | 0 |
| Resource/98A0389B3CE16AFF43634B788B7B33A2.kom | 1057 | 247.3 MB | 0 | 1057 | 0 | 0 |
| Resource/9D1977D318464AB0A12FBA0DF0E10B9F.kom | 19 | 8.1 MB | 2 | 17 | 0 | 0 |
| Resource/9ED540E23671DD0362C7DE36E8267BE1.kom | 22 | 13.5 MB | 3 | 19 | 0 | 0 |
| Resource/9F37DE80DAC1E454D8041EF1C531D0AD.kom | 16 | 452.6 KB | 0 | 0 | 16 | 0 |
| Resource/A224AFAE850502A966389501B15B24B7.kom | 22 | 16.0 MB | 5 | 17 | 0 | 0 |
| Resource/A504F33BB98B279141D3934504BCDCB8.kom | 19 | 13.3 MB | 2 | 17 | 0 | 0 |
| Resource/A6E63441845ACF196EE2B61864EA6EEC.kom | 17 | 10.5 MB | 0 | 17 | 0 | 0 |
| Resource/AAEEC1304A20B4F065BCEA249F765725.kom | 1 | 404.3 KB | 1 | 0 | 0 | 0 |
| Resource/AF2DB551035310F58696388381FB2E1C.kom | 24 | 13.4 MB | 2 | 22 | 0 | 0 |
| Resource/B0E9AB63DD6B107E8CD9B5DB942CA4EA.kom | 907 | 219.6 MB | 667 | 234 | 6 | 0 |
| Resource/B6B9371FD0A01DF3CD5DB8E6682AB93F.kom | 1057 | 403.7 MB | 0 | 1057 | 0 | 0 |
| Resource/B8AC324E41A780F55CEC0BC4F6DF5B05.kom | 21 | 13.5 MB | 2 | 19 | 0 | 0 |
| Resource/B97B21C21C005E378A75C5D1840F659A.kom | 1004 | 189.5 MB | 0 | 1004 | 0 | 0 |
| Resource/B99E79CA9F469EA2111972E592FFB46C.kom | 1108 | 270.4 MB | 0 | 1108 | 0 | 0 |
| Resource/BC2AE01F6A6078A00B5E0FE51FA44451.kom | 38 | 1.5 MB | 0 | 38 | 0 | 0 |
| Resource/BC60A8C2D09CB8C3F61DC7AC8C8A7269.kom | 1006 | 178.3 MB | 0 | 1006 | 0 | 0 |
| Resource/BE2BCEF0B3907D85FEA1106FCE216972.kom | 135 | 202.0 MB | 0 | 90 | 45 | 0 |
| Resource/BF489751E66E51141154F26B4E90BE4B.kom | 74 | 3.6 MB | 0 | 74 | 0 | 0 |
| Resource/C05D0D22C35015C9E74962B2FBA57F57.kom | 76 | 4.9 MB | 0 | 76 | 0 | 0 |
| Resource/C3F1D8F36B8C50C619FCFE176D998C82.kom | 74 | 3.4 MB | 0 | 74 | 0 | 0 |
| Resource/C5734661C0D8861A49A642A306AAC38A.kom | 449 | 630.3 MB | 0 | 449 | 0 | 0 |
| Resource/C61460C4FED4692D03112F15F5D18BDB.kom | 19 | 17.6 MB | 2 | 17 | 0 | 0 |
| Resource/C83648B4B078A1F244973274BA2CD717.kom | 878 | 312.8 MB | 0 | 878 | 0 | 0 |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | 110 | 63.5 MB | 0 | 40 | 70 | 70 |
| Resource/CC0556726510A6DFB65E7A96D4EB85DF.kom | 525 | 15.2 MB | 0 | 525 | 0 | 0 |
| Resource/CC129555B97AE9D235E6F61C2D6A724E.kom | 962 | 228.8 MB | 0 | 962 | 0 | 0 |
| Resource/D1A1618322B9B98C7AC62C109E99D9C5.kom | 1118 | 273.8 MB | 0 | 1118 | 0 | 0 |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | 228 | 147.3 MB | 0 | 138 | 90 | 90 |
| Resource/D59D9E4D4F5CA23716F496E133DDF021.kom | 1004 | 119.2 MB | 0 | 1004 | 0 | 0 |
| Resource/D91A9C2696C29A85AD528318B4AA4259.kom | 3 | 279.7 KB | 0 | 3 | 0 | 0 |
| Resource/DCE17D7304E4AC549F324A13EF079609.kom | 25 | 12.5 MB | 6 | 19 | 0 | 0 |
| Resource/DD1688D447C7C4A8AE98D1B196406E0E.kom | 24 | 18.0 MB | 4 | 20 | 0 | 0 |
| Resource/DD3BBB624E1B58C14F741161A049A4C7.kom | 958 | 217.4 MB | 0 | 958 | 0 | 0 |
| Resource/E02192D0716613D2B574CBE2067E9987.kom | 24 | 6.5 MB | 4 | 20 | 0 | 0 |
| Resource/E07487D150D77B5562E573B2C379AF06.kom | 1181 | 309.6 MB | 0 | 1181 | 0 | 0 |
| Resource/E337C546ADC1F8345007A3A63561F797.kom | 950 | 241.1 MB | 0 | 950 | 0 | 0 |
| Resource/E5224E1E46C98CD8A4EE6C207BF86ADB.kom | 74 | 3.8 MB | 0 | 74 | 0 | 0 |
| Resource/E6210E7BF23BB092E82F077D8D02DFAD.kom | 74 | 3.2 MB | 0 | 74 | 0 | 0 |
| Resource/E7C3F1FF6E8E1A252358492B6B4B2723.kom | 18 | 506.6 KB | 0 | 0 | 18 | 0 |
| Resource/F1D82BE0636921E00FA7370BC53CC85C.kom | 308 | 147.5 MB | 0 | 244 | 64 | 0 |
| Resource/F35AE62A2C9B8EBFCAD82D57934B20CE.kom | 22 | 21.1 MB | 2 | 20 | 0 | 0 |
| Resource/F387921E8B7C362FE7DB81240659FB63.kom | 74 | 3.7 MB | 0 | 74 | 0 | 0 |
| Resource/F4DF2E840FBDA0AA9C6F0FC80CD7A0C3.kom | 32 | 769.9 KB | 0 | 0 | 32 | 0 |
| Resource/F8473781292F1CED98A64DED19692992.kom | 20 | 10.5 MB | 0 | 20 | 0 | 0 |
| Resource/FC6ADEB456C9F186E460FADC2272B1AF.kom | 18 | 8.0 MB | 0 | 18 | 0 | 0 |
| Sound/Sound_Common.kom | 1232 | 718.5 MB | 1232 | 0 | 0 | 0 |
| Sound/sound.kom | 223 | 59.4 MB | 223 | 0 | 0 | 0 |
| Sound/sound2.kom | 136 | 10.3 MB | 136 | 0 | 0 | 0 |
| Sound/sound3.kom | 137 | 13.8 MB | 137 | 0 | 0 | 0 |
| Sound/sound4.kom | 217 | 25.6 MB | 217 | 0 | 0 | 0 |
| Sound/sound5.kom | 234 | 27.8 MB | 234 | 0 | 0 | 0 |
| Sound/sound6.kom | 169 | 28.5 MB | 169 | 0 | 0 | 0 |
| Sound/sound_brazil.kom | 120 | 17.6 MB | 120 | 0 | 0 | 0 |
| Sound/sound_brazil2.kom | 54 | 9.1 MB | 54 | 0 | 0 | 0 |
| Sound/sound_brazil3.kom | 185 | 28.7 MB | 185 | 0 | 0 | 0 |
| Sound/sound_brazil4.kom | 177 | 25.3 MB | 177 | 0 | 0 | 0 |
| Sound/sound_korea.kom | 121 | 13.3 MB | 121 | 0 | 0 | 0 |
| Sound/sound_korea2.kom | 54 | 6.5 MB | 54 | 0 | 0 | 0 |
| Sound/sound_korea3.kom | 182 | 12.5 MB | 182 | 0 | 0 | 0 |
| Sound/sound_korea4.kom | 149 | 9.1 MB | 149 | 0 | 0 | 0 |
| Sound/sound_minigame.kom | 18 | 3.6 MB | 18 | 0 | 0 | 0 |
| Sound/sound_pet.kom | 56 | 5.8 MB | 56 | 0 | 0 | 0 |
| Sound/sound_us.kom | 121 | 26.1 MB | 121 | 0 | 0 | 0 |
| Sound/sound_us2.kom | 54 | 5.7 MB | 54 | 0 | 0 | 0 |
| Sound/sound_us3.kom | 182 | 23.8 MB | 182 | 0 | 0 | 0 |
| Sound/sound_us4.kom | 175 | 20.6 MB | 175 | 0 | 0 | 0 |
| Stage/AI/ai.kom | 799 | 11.1 MB | 0 | 0 | 799 | 0 |
| Stage/Aprilfool.kom | 24 | 31.7 MB | 0 | 24 | 0 | 0 |
| Stage/Char_Script.kom | 312 | 18.7 MB | 0 | 0 | 312 | 0 |
| Stage/DramaScript.kom | 359 | 126.4 KB | 0 | 0 | 359 | 0 |
| Stage/EmbarkAction.kom | 6 | 76.0 KB | 0 | 0 | 6 | 0 |
| Stage/Fan_Map/azit.kom | 9 | 76.5 KB | 0 | 0 | 9 | 9 |
| Stage/Fan_Map/fan_map.kom | 887 | 16.7 MB | 0 | 0 | 887 | 0 |
| Stage/SkillTree.kom | 285 | 1.1 MB | 0 | 0 | 285 | 0 |
| Stage/SubjectAction.kom | 147 | 171.7 KB | 0 | 0 | 147 | 0 |
| Stage/UI/ui.kom | 402 | 21.1 MB | 0 | 0 | 402 | 0 |
| Stage/aipet.kom | 182 | 233.9 KB | 0 | 0 | 182 | 0 |
| Stage/dungeon_drop_info.kom | 12 | 40.8 KB | 0 | 0 | 12 | 0 |
| Stage/map.kom | 103 | 389.2 KB | 103 | 0 | 0 | 0 |
| Stage/particle_script.kom | 362 | 21.7 MB | 0 | 361 | 1 | 0 |
| Stage/pettemplate.kom | 210 | 738.3 KB | 0 | 0 | 210 | 0 |
| Stage/playertemplate.kom | 117 | 2.2 MB | 0 | 0 | 117 | 0 |
| Stage/script.kom | 286 | 65.4 MB | 1 | 0 | 285 | 0 |
| Stage/string.kom | 51 | 189.0 MB | 0 | 0 | 51 | 0 |
| Texture/AgitMap.kom | 20 | 16.1 MB | 0 | 20 | 0 | 0 |
| Texture/AgitObject.kom | 155 | 8.2 MB | 0 | 155 | 0 | 0 |
| Texture/Catalog.kom | 9 | 13.5 MB | 0 | 9 | 0 | 0 |
| Texture/CharPortrait.kom | 49 | 1.0 MB | 0 | 49 | 0 | 0 |
| Texture/Dun_Achemedia_1-4.kom | 19 | 19.0 MB | 0 | 19 | 0 | 0 |
| Texture/Dun_Achemedia_5.kom | 4 | 4.0 MB | 0 | 4 | 0 | 0 |
| Texture/Dun_Achemedia_6.kom | 3 | 3.0 MB | 0 | 3 | 0 | 0 |
| Texture/Dun_Achemedia_7.kom | 5 | 5.0 MB | 0 | 5 | 0 | 0 |
| Texture/Dun_Achemedia_BG.kom | 11 | 44.0 MB | 0 | 11 | 0 | 0 |
| Texture/Dun_Atum_1-4.kom | 36 | 36.0 MB | 0 | 36 | 0 | 0 |
| Texture/Dun_Atum_BG.kom | 7 | 28.0 MB | 0 | 7 | 0 | 0 |
| Texture/Dun_Bermesiah_1-7.kom | 41 | 42.3 MB | 0 | 41 | 0 | 0 |
| Texture/Dun_Bermesiah_8-12.kom | 46 | 46.0 MB | 0 | 46 | 0 | 0 |
| Texture/Dun_Bermesiah_BG.kom | 20 | 56.0 MB | 0 | 20 | 0 | 0 |
| Texture/Dun_DiableAisle.kom | 38 | 56.0 MB | 0 | 38 | 0 | 0 |
| Texture/Dun_Dota_1.kom | 29 | 12.8 MB | 0 | 29 | 0 | 0 |
| Texture/Dun_Elia_1-4.kom | 11 | 11.0 MB | 0 | 11 | 0 | 0 |
| Texture/Dun_Elia_5-8.kom | 25 | 23.5 MB | 0 | 25 | 0 | 0 |
| Texture/Dun_Elia_BG.kom | 12 | 45.0 MB | 0 | 12 | 0 | 0 |
| Texture/Dun_Event.kom | 113 | 125.0 MB | 0 | 113 | 0 | 0 |
| Texture/Dun_Extinction.kom | 5 | 11.0 MB | 0 | 5 | 0 | 0 |
| Texture/Dun_FrostTerritory.kom | 36 | 51.0 MB | 0 | 36 | 0 | 0 |
| Texture/Dun_Hungrypet.kom | 11 | 14.0 MB | 0 | 11 | 0 | 0 |
| Texture/Dun_Judgment.kom | 16 | 20.5 MB | 0 | 16 | 0 | 0 |
| Texture/Dun_Raid.kom | 8 | 11.0 MB | 0 | 8 | 0 | 0 |
| Texture/Dun_Silver_1-4.kom | 14 | 14.0 MB | 0 | 14 | 0 | 0 |
| Texture/Dun_Silver_5-7.kom | 11 | 11.0 MB | 0 | 11 | 0 | 0 |
| Texture/Dun_Silver_BG.kom | 7 | 28.0 MB | 0 | 7 | 0 | 0 |
| Texture/Dun_Xenia_1-4.kom | 12 | 12.0 MB | 0 | 12 | 0 | 0 |
| Texture/Dun_Xenia_5-8.kom | 15 | 15.0 MB | 0 | 15 | 0 | 0 |
| Texture/Dun_Xenia_BG.kom | 11 | 44.0 MB | 0 | 11 | 0 | 0 |
| Texture/EventBannerImages.kom | 154 | 4.2 MB | 0 | 154 | 0 | 0 |
| Texture/SpecialFaceImage.kom | 303 | 385.4 MB | 0 | 303 | 0 | 0 |
| Texture/anim/itemanim0.kom | 87 | 7.8 MB | 0 | 87 | 0 | 0 |
| Texture/anim/itemanim1.kom | 91 | 8.1 MB | 0 | 91 | 0 | 0 |
| Texture/anim/itemanim2.kom | 569 | 35.3 MB | 0 | 569 | 0 | 0 |
| Texture/anim/itemanim3.kom | 40 | 2.3 MB | 0 | 40 | 0 | 0 |
| Texture/anim/mapanim0.kom | 38 | 9.9 MB | 0 | 38 | 0 | 0 |
| Texture/anim/mapanim1.kom | 107 | 26.6 MB | 0 | 107 | 0 | 0 |
| Texture/anim/mapanim2.kom | 102 | 14.0 MB | 0 | 102 | 0 | 0 |
| Texture/anim/mapanim3.kom | 57 | 4.1 MB | 0 | 57 | 0 | 0 |
| Texture/anim/petanim0.kom | 341 | 29.6 MB | 0 | 341 | 0 | 0 |
| Texture/anim/skillanim0.kom | 35 | 1.4 MB | 0 | 35 | 0 | 0 |
| Texture/anim/uianim0.kom | 5 | 788.6 KB | 0 | 5 | 0 | 0 |
| Texture/emoticon0.kom | 83 | 5.2 MB | 0 | 83 | 0 | 0 |
| Texture/fight0.kom | 19 | 19.0 MB | 0 | 19 | 0 | 0 |
| Texture/fight1.kom | 18 | 18.0 MB | 0 | 18 | 0 | 0 |
| Texture/fight2.kom | 39 | 39.0 MB | 0 | 39 | 0 | 0 |
| Texture/fight3.kom | 25 | 23.3 MB | 0 | 25 | 0 | 0 |
| Texture/loading.kom | 37 | 52.2 MB | 0 | 37 | 0 | 0 |
| Texture/minigamemap.kom | 5 | 5.0 MB | 0 | 5 | 0 | 0 |
| Texture/minigameobj.kom | 13 | 833.6 KB | 0 | 13 | 0 | 0 |
| Texture/neonsign0.kom | 40 | 10.3 MB | 0 | 40 | 0 | 0 |
| Texture/particle/Event_Resource/event_emblem.kom | 114 | 34.4 MB | 0 | 114 | 0 | 0 |
| Texture/particle/Event_Resource/event_particle.kom | 10 | 2.3 MB | 0 | 10 | 0 | 0 |
| Texture/particle/particle.kom | 303 | 24.4 MB | 0 | 303 | 0 | 0 |
| Texture/particle/particle2.kom | 217 | 24.0 MB | 0 | 217 | 0 | 0 |
| Texture/particle/particle3.kom | 506 | 36.4 MB | 0 | 506 | 0 | 0 |
| Texture/particle/particle4.kom | 495 | 80.8 MB | 0 | 495 | 0 | 0 |
| Texture/particle/particle5.kom | 376 | 211.8 MB | 0 | 376 | 0 | 0 |
| Texture/particle/particle6.kom | 243 | 28.0 MB | 0 | 243 | 0 | 0 |
| Texture/particle/particle7.kom | 290 | 62.9 MB | 0 | 290 | 0 | 0 |
| Texture/particle/particle8.kom | 338 | 103.9 MB | 0 | 338 | 0 | 0 |
| Texture/particle/particleEnchant.kom | 188 | 28.1 MB | 0 | 188 | 0 | 0 |
| Texture/sbta0.kom | 565 | 35.2 MB | 0 | 565 | 0 | 0 |
| Texture/sbta1.kom | 471 | 27.0 MB | 0 | 471 | 0 | 0 |
| Texture/sbta10.kom | 391 | 24.1 MB | 0 | 391 | 0 | 0 |
| Texture/sbta11.kom | 458 | 28.5 MB | 0 | 458 | 0 | 0 |
| Texture/sbta12.kom | 316 | 19.8 MB | 0 | 316 | 0 | 0 |
| Texture/sbta13.kom | 456 | 28.6 MB | 0 | 456 | 0 | 0 |
| Texture/sbta14.kom | 448 | 28.1 MB | 0 | 448 | 0 | 0 |
| Texture/sbta15.kom | 373 | 22.8 MB | 0 | 373 | 0 | 0 |
| Texture/sbta16.kom | 366 | 22.9 MB | 0 | 366 | 0 | 0 |
| Texture/sbta17.kom | 300 | 18.8 MB | 0 | 300 | 0 | 0 |
| Texture/sbta18.kom | 263 | 16.5 MB | 0 | 263 | 0 | 0 |
| Texture/sbta19.kom | 315 | 19.7 MB | 0 | 315 | 0 | 0 |
| Texture/sbta2.kom | 464 | 28.5 MB | 0 | 464 | 0 | 0 |
| Texture/sbta20.kom | 725 | 45.4 MB | 0 | 725 | 0 | 0 |
| Texture/sbta21.kom | 822 | 51.5 MB | 0 | 822 | 0 | 0 |
| Texture/sbta22.kom | 1605 | 102.0 MB | 0 | 1605 | 0 | 0 |
| Texture/sbta23.kom | 2414 | 151.0 MB | 0 | 2414 | 0 | 0 |
| Texture/sbta24.kom | 2921 | 182.5 MB | 0 | 2921 | 0 | 0 |
| Texture/sbta25.kom | 3318 | 371.0 MB | 0 | 3318 | 0 | 0 |
| Texture/sbta26.kom | 4184 | 303.1 MB | 0 | 4184 | 0 | 0 |
| Texture/sbta27.kom | 2166 | 135.7 MB | 0 | 2166 | 0 | 0 |
| Texture/sbta28.kom | 3372 | 217.3 MB | 0 | 3372 | 0 | 0 |
| Texture/sbta29.kom | 3066 | 184.4 MB | 0 | 3066 | 0 | 0 |
| Texture/sbta3.kom | 462 | 28.6 MB | 0 | 462 | 0 | 0 |
| Texture/sbta30.kom | 2020 | 144.4 MB | 0 | 2020 | 0 | 0 |
| Texture/sbta31.kom | 2320 | 263.9 MB | 0 | 2320 | 0 | 0 |
| Texture/sbta32.kom | 2543 | 166.1 MB | 0 | 2543 | 0 | 0 |
| Texture/sbta33.kom | 1840 | 150.8 MB | 0 | 1840 | 0 | 0 |
| Texture/sbta34.kom | 2290 | 154.7 MB | 0 | 2290 | 0 | 0 |
| Texture/sbta35.kom | 2489 | 225.2 MB | 0 | 2489 | 0 | 0 |
| Texture/sbta36.kom | 655 | 34.0 MB | 0 | 655 | 0 | 0 |
| Texture/sbta37.kom | 3261 | 189.9 MB | 0 | 3261 | 0 | 0 |
| Texture/sbta38.kom | 3219 | 198.8 MB | 0 | 3219 | 0 | 0 |
| Texture/sbta39.kom | 1502 | 173.7 MB | 0 | 1502 | 0 | 0 |
| Texture/sbta4.kom | 469 | 29.2 MB | 0 | 469 | 0 | 0 |
| Texture/sbta5.kom | 484 | 30.9 MB | 0 | 484 | 0 | 0 |
| Texture/sbta6.kom | 448 | 39.4 MB | 0 | 448 | 0 | 0 |
| Texture/sbta7.kom | 429 | 26.9 MB | 0 | 429 | 0 | 0 |
| Texture/sbta8.kom | 429 | 26.6 MB | 0 | 429 | 0 | 0 |
| Texture/sbta9.kom | 431 | 26.8 MB | 0 | 431 | 0 | 0 |
| Texture/setitem0.kom | 100 | 22.4 MB | 0 | 100 | 0 | 0 |
| Texture/setitem1.kom | 100 | 25.0 MB | 0 | 100 | 0 | 0 |
| Texture/setitem2.kom | 556 | 140.2 MB | 0 | 556 | 0 | 0 |
| Texture/setitem3.kom | 790 | 198.2 MB | 0 | 790 | 0 | 0 |
| Texture/setitem4.kom | 286 | 78.9 MB | 0 | 286 | 0 | 0 |
| Texture/skillicon.kom | 243 | 4.0 MB | 0 | 243 | 0 | 0 |
| Texture/skillicon_00.kom | 564 | 11.7 MB | 0 | 564 | 0 | 0 |
| Texture/skillimage.kom | 264 | 4.3 MB | 0 | 264 | 0 | 0 |
| Texture/spark0.kom | 56 | 2.6 MB | 0 | 56 | 0 | 0 |
| Texture/special0.kom | 51 | 6.4 MB | 0 | 51 | 0 | 0 |
| Texture/special1.kom | 69 | 7.2 MB | 0 | 69 | 0 | 0 |
| Texture/special2.kom | 153 | 13.9 MB | 0 | 153 | 0 | 0 |
| Texture/square0.kom | 15 | 15.0 MB | 0 | 15 | 0 | 0 |
| Texture/square1.kom | 12 | 11.3 MB | 0 | 12 | 0 | 0 |
| Texture/square_destroy.kom | 27 | 26.3 MB | 0 | 27 | 0 | 0 |
| Texture/square_festival.kom | 17 | 17.0 MB | 0 | 17 | 0 | 0 |
| Texture/square_gwc.kom | 24 | 24.0 MB | 0 | 24 | 0 | 0 |
| Texture/square_nighit.kom | 53 | 51.5 MB | 0 | 53 | 0 | 0 |
| Texture/square_object.kom | 44 | 9.3 MB | 0 | 44 | 0 | 0 |
| Texture/square_soccer.kom | 21 | 20.3 MB | 0 | 21 | 0 | 0 |
| Texture/square_winter.kom | 27 | 26.3 MB | 0 | 27 | 0 | 0 |
| Texture/tex_ReturnGuide.kom | 16 | 16.0 MB | 0 | 16 | 0 | 0 |
| Texture/tex_abta0.kom | 1238 | 10.9 MB | 0 | 1238 | 0 | 0 |
| Texture/tex_abta1.kom | 1058 | 8.5 MB | 0 | 1058 | 0 | 0 |
| Texture/tex_abta10.kom | 2821 | 23.3 MB | 0 | 2821 | 0 | 0 |
| Texture/tex_abta11.kom | 1766 | 15.5 MB | 0 | 1766 | 0 | 0 |
| Texture/tex_abta12.kom | 2027 | 17.2 MB | 0 | 2027 | 0 | 0 |
| Texture/tex_abta13.kom | 2033 | 17.6 MB | 0 | 2033 | 0 | 0 |
| Texture/tex_abta14.kom | 1599 | 13.7 MB | 0 | 1599 | 0 | 0 |
| Texture/tex_abta15.kom | 2155 | 19.4 MB | 0 | 2155 | 0 | 0 |
| Texture/tex_abta16.kom | 2143 | 18.6 MB | 0 | 2143 | 0 | 0 |
| Texture/tex_abta17.kom | 517 | 4.3 MB | 0 | 517 | 0 | 0 |
| Texture/tex_abta18.kom | 2865 | 24.0 MB | 0 | 2865 | 0 | 0 |
| Texture/tex_abta19.kom | 2952 | 28.4 MB | 0 | 2952 | 0 | 0 |
| Texture/tex_abta2.kom | 739 | 6.5 MB | 0 | 739 | 0 | 0 |
| Texture/tex_abta20.kom | 850 | 13.8 MB | 0 | 850 | 0 | 0 |
| Texture/tex_abta3.kom | 759 | 6.2 MB | 0 | 759 | 0 | 0 |
| Texture/tex_abta4.kom | 1083 | 9.7 MB | 0 | 1083 | 0 | 0 |
| Texture/tex_abta5.kom | 1802 | 15.5 MB | 0 | 1802 | 0 | 0 |
| Texture/tex_abta6.kom | 7808 | 64.8 MB | 0 | 7808 | 0 | 0 |
| Texture/tex_abta7.kom | 4169 | 34.4 MB | 0 | 4169 | 0 | 0 |
| Texture/tex_abta8.kom | 1824 | 15.4 MB | 0 | 1824 | 0 | 0 |
| Texture/tex_abta9.kom | 2492 | 20.3 MB | 0 | 2492 | 0 | 0 |
| Texture/tex_dungeon_infoimage.kom | 339 | 382.2 MB | 0 | 339 | 0 | 0 |
| Texture/tex_dungeon_monster.kom | 70 | 70.0 MB | 0 | 70 | 0 | 0 |
| Texture/tex_mission_npc.kom | 4 | 4.0 MB | 0 | 4 | 0 | 0 |
| Texture/tex_monster.kom | 126 | 5.5 MB | 0 | 126 | 0 | 0 |
| Texture/tex_monstercrusader.kom | 6 | 6.0 MB | 0 | 6 | 0 | 0 |
| Texture/tex_oldbooks.kom | 21 | 6.0 MB | 0 | 21 | 0 | 0 |
| Texture/tex_pet.kom | 40 | 1.5 MB | 0 | 40 | 0 | 0 |
| Texture/tex_tutorial_loading.kom | 871 | 1.0 GB | 0 | 871 | 0 | 0 |
| Texture/texnpc.kom | 18 | 634.2 KB | 0 | 18 | 0 | 0 |
| Texture/texture00.kom | 375 | 72.6 MB | 0 | 375 | 0 | 0 |
| Texture/ui1.kom | 139 | 152.6 MB | 0 | 139 | 0 | 0 |
| Texture/ui2.kom | 133 | 140.3 MB | 0 | 133 | 0 | 0 |
| Texture/ui3.kom | 622 | 679.7 MB | 0 | 622 | 0 | 0 |
| Texture/ui4.kom | 431 | 487.3 MB | 0 | 431 | 0 | 0 |
| Texture/ui5.kom | 927 | 1.0 GB | 0 | 927 | 0 | 0 |
| Texture/ui_eventbanner.kom | 62 | 72.7 MB | 0 | 62 | 0 | 0 |
| Texture/ui_guidebook.kom | 40 | 40.0 MB | 0 | 40 | 0 | 0 |
| Texture/ui_news.kom | 14 | 14.0 MB | 0 | 14 | 0 | 0 |
| Texture/ui_seasson2.kom | 119 | 120.1 MB | 0 | 119 | 0 | 0 |
| Texture/ui_worldmap_icon.kom | 3 | 3.7 MB | 0 | 3 | 0 | 0 |

</details>

## Pendencias (172)

Entradas `.lua` (algoritmo 3) cujo par AES-256 nao esta no corpus publico.
Conteudo recente; exigem captura runtime (veja README, secao Atualizando chaves).

<details><summary>Lista completa (clique para expandir)</summary>

| kom | arquivo |
|---|---|
| Character/Lire.kom | CharacterActionTableLire.lua |
| Character/Lupus.kom | CharacterActionTableLupus.lua |
| Character/Rin.kom | CharacterActionTableRin.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_Boss.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_DramaActor_01.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_DramaActor_02.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_DramaActor_03.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_DramaActor_04.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_DramaActor_Boss.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_Elesis.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_Jin.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_Lire.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_AwakenUnleashed_Ronan.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_Awaken_Unleashed_DramaActor_Illusion_01.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_Awaken_Unleashed_DramaActor_Illusion_02.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_Awaken_Unleashed_DramaActor_Illusion_03.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | AI_Awaken_Unleashed_DramaActor_Illusion_04.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | Category_AwakenUnleashed.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | Damage_AwakenUnleashed.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_0.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_1.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_10.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_100.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_101.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_102.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_103.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_104.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_105.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_106.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_107.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_109.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_11.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_110.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_111.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_112.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_113.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_114.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_115.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_116.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_117.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_119.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_12.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_120.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_121.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_123.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_127.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_129.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_13.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_132.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_133.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_134.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_135.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_136.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_137.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_138.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_139.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_14.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_15.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_16.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_17.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_18.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_2.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_3.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_4.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_5.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_6.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_7.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_8.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | DungeonDrama137_9.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | Map_AwakenUnleashed_Stage_00.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | Map_AwakenUnleashed_Stage_01.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | Map_AwakenUnleashed_Stage_02.lua |
| Resource/C948517F170C866F6E5EF805A4AAA341.kom | Quest_AwakenUnleashed.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_Boss.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Alesia.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Amy.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Boss.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Elesis.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Jin.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Lire.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_MidBoss01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Normal01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_DramaActor_Ronan.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_Manager.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_MidBoss01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_MidBoss02.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_MidBoss02B.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_Normal01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_Normal02.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_Normal03.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | AI_Herestia01_Object01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Category_Herestia01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Damage_Herestia01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Damage_Herestia01_FX.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_1.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_10.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_100.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_101.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_102.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_11.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_12.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_120.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_121.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_122.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_123.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_124.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_13.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_14.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_15.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_16.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_17.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_18.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_19.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_2.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_20.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_200.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_201.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_202.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_21.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_22.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_23.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_24.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_26.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_27.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_28.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_29.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_3.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_30.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_300.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_301.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_302.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_303.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_304.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_305.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_31.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_32.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_33.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_34.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_35.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_36.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_37.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_38.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_39.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_4.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_40.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_41.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_42.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_43.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_44.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_5.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_6.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_7.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_8.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | DungeonDrama138_9.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | EMAction_Herestia01_Boss_Wheel.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Map_Herestia01_Stage_00.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Map_Herestia01_Stage_01.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Map_Herestia01_Stage_02A.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Map_Herestia01_Stage_02B.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Map_Herestia01_Stage_03.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Map_Herestia01_Stage_04.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Map_Herestia01_Stage_05.lua |
| Resource/D295D304EEDA5D3ED99CE80CDEA2B4DF.kom | Quest_Herestia01_Easy.lua |
| Stage/Fan_Map/azit.kom | Azit201_90by60.lua |
| Stage/Fan_Map/azit.kom | Azit301_90by60.lua |
| Stage/Fan_Map/azit.kom | Azit302_90by60.lua |
| Stage/Fan_Map/azit.kom | AzitShop_120by60.lua |
| Stage/Fan_Map/azit.kom | Category_Azit101_60by60.lua |
| Stage/Fan_Map/azit.kom | Category_Azit201_90by60.lua |
| Stage/Fan_Map/azit.kom | Category_Azit301_90by60.lua |
| Stage/Fan_Map/azit.kom | Category_Azit302_90by60.lua |
| Stage/Fan_Map/azit.kom | MyFirstAzit.lua |

</details>

## Regenerar

```
python inventario.py "<pasta_do_jogo>" "<pasta_extraida>" --out docs
```
