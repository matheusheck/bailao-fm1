---
name: fm1
description: Como trabalhar no M-VAVE FM-1 e na família de firmwares dele (SLOOP 2.8, SLOOP 3, BAILE e o nosso BAILÃO) — hardware, as três pilhas de build que não se misturam, mapa da flash, instalação segura, gêmeo de PC, níveis de prova e a regra de tudo em pt-BR. Use sempre que for mexer em firmware, tela, kits, batidas, samples, presets, instalador ou editor web do FM-1, ou trazer algo de um fork para outro.
---

# Trabalhando no FM-1 (e nos forks)

Esta skill é o manual de bancada do BAILÃO. Leia inteira antes da primeira mudança na sessão. Os detalhes ficam
em `referencias/`:

- [`referencias/familia.md`](referencias/familia.md) — SLOOP 2.8, SLOOP 3 e BAILE: o que cada um tem de bom e de ruim, e o que trazer de cada um.
- [`referencias/hardware-e-flash.md`](referencias/hardware-e-flash.md) — o aparelho, o painel, o mapa da flash do SLOOP 3, os orçamentos.
- [`referencias/batidas-do-baile.md`](referencias/batidas-do-baile.md) — as 3 batidas do BAILE decodificadas passo a passo, as cores dele em hex.
- [`referencias/glossario.md`](referencias/glossario.md) — o dicionário inglês → português (código e tela) e o jargão que fica.

O plano do fork está em [`PLANO.md`](../../../PLANO.md) e o diagrama de uso em
[`docs/DIAGRAMA-DE-USO.md`](../../../docs/DIAGRAMA-DE-USO.md).

## Regra número 1: tudo em português do Brasil

Aqui é o Brasil. Vale para **tudo** que o BAILÃO escreve:

| O quê | Regra |
|---|---|
| Documentação (`.md`), comentários, mensagens de commit, issues | pt-BR |
| Texto da tela, do instalador e do editor web | pt-BR, maiúsculas, com acento (a fonte tem os glifos) |
| Funções, variáveis, tipos, arquivos, pastas | pt-BR em `snake_case`, **sem acento e sem ç** (`cor_trilha`, `tocar_passo`, `acao`) |
| Constantes e enums | pt-BR em `MAIUSCULAS` (`TRILHA_BATERIA`, `PASSOS_MAX`) |

Exceções (ficam como estão): nomes de registradores de hardware (`CLK_CON0`, `SPI1_CON` — são do chip), nomes de
protocolos e formatos (MIDI, USB, SysEx, WAV, LZ4), funções da libc, nomes próprios (SLOOP, Felucca, m-bootloader)
e o jargão que o produtor brasileiro usa no dia a dia (BPM, kit, sample, pad, swing, delay, reverb, FX, LFO, ARP —
lista completa no glossário). Na dúvida, traduza.

Código herdado do SLOOP 3 é traduzido **pelo dicionário** (`ferramentas/dicionario.tsv` + `ferramentas/traduzir.py`,
ver `PLANO.md`, decisão D2), nunca na mão nome por nome: assim o mesmo dicionário traduz os patches que vierem do
upstream. Nome novo? Acrescente ao dicionário antes de usar.

## As três pilhas: nunca misture código entre elas

O FM-1 tem três jeitos de fazer firmware. Cada fork nasceu em um, e o código de um **não compila** no outro.

| Pilha | Quem usa | Toolchain | Pacote | Como instala |
|---|---|---|---|---|
| **Do zero, bare metal** | **SLOOP 3 → BAILÃO** | pi32v2 LLVM (jvitkauskas), `pi32v2-23.1.5-2`, tem build para macOS arm64 | `fw.area` dentro de uma página `installer-*.html` | m-bootloader, modo MIDI, pelo navegador (Web MIDI) |
| Felucca + SDK AC79 | SLOOP 2.8 | JieLi clang 4.0.1 (Linux x86-64; no Mac via Docker) | `.fwsc` com loader OTA | instalador web próprio ou M-UPGRADE |
| FM1 Open (SDK oficial da M-VAVE) | BAILE | JieLi 2.5.3 (Windows) ou JieLi Linux via Blink no Mac; `libfm1_engine.a` binária | `.fwsc` | M-UPGRADE |

Consequência prática: do BAILE a gente traz **dados e ideias** (batidas, cores, nomes, comportamento), não código C.
Do SLOOP 2.8 vêm só os valores de fábrica (que o SLOOP 3 já herdou). O BAILÃO é SLOOP 3 por dentro.

## O ciclo de trabalho

1. **Ler antes.** O SLOOP 3 é grande (`fw/main.c` tem ~5 mil linhas). Ache onde mexer com `grep`, leia o comentário
   do topo do arquivo: o autor documenta o porquê de quase tudo.
2. **Testar no PC** — rápido, sem aparelho:
   ```bash
   make test
   ```
   Som, sequenciador, saves, harmonia, arpejador, níveis, MIDI e as telas (`build/shots/`: **olhe as telas** depois
   de mexer em texto ou cor).
3. **Gerar o firmware** — toolchain em `toolchain/` (fora do git), Node instalado:
   ```bash
   INSTALLER_E2E=0 sh fw/build.sh
   ```
   Sai `build/fw/fw.area`, a página instaladora, o editor e a tabela de **folgas** (`ferramentas/folgas.py`).
   Olhe as folgas em todo build: o SLOOP 3 chegou com 440 bytes livres no firmware e 168–1.016 bytes nas RAMs.
4. **Rodar no gêmeo** — o `fw/main.c` inteiro num FM-1 simulado (tela, painel, 2 núcleos, flash, queda de energia
   no meio do save), com sanitizers: `make twin`. **Só roda no Linux** (símbolos de seção ELF, `objcopy` do GNU,
   `ucontext`): no Mac ele roda pelo CI (`.github/workflows/testes.yml`).

No Mac, `make test` e `fw/build.sh` só passam por causa de duas correções nossas (`SEQ_COLD` em `seq/seq.c` e
`SECAO_STUB` em `fw/unpack.c`: o compilador da Apple recusa nomes de seção ELF). Elas não mudam o firmware: com elas,
o `fw.area` do 3.4.4 saiu idêntico byte a byte ao do release oficial. Para repetir essa prova depois de um sync com
o upstream, compare `build/fw/fw.area` com o `sloop3-X.Y.Z.area` do release (`gh release download`).
5. **Instalar no aparelho: só quem instala é a pessoa.** Prepare o arquivo, explique o passo a passo, espere o
   relato. Nunca diga que "funciona no FM-1" sem esse relato.

### Níveis de prova (seja honesto sobre qual você atingiu)

`compila` < `make test` passa < `make twin` passa < instalou no FM-1 < **a pessoa tocou e aprovou no FM-1**.

Ao relatar, diga o nível alcançado e o que **não** foi verificado. O BAILE faz isso muito bem (`STATUS.md` dele):
copie o hábito. Emulador e gêmeo não provam que o M-UPGRADE, a flash real ou o alto-falante se comportam igual.

## Regras do áudio (tempo real)

- Bloco de **64 amostras a 44,1 kHz = 1,45 ms**. Tudo que roda no caminho do som termina dentro disso, nos dois núcleos.
- Nada de `malloc`, `printf`, escrita na flash ou laço longo no caminho do som. Trabalho demorado (salvar, ler
  projeto, desenhar tela) **devolve a vez ao som** no meio — veja como o 3.4.3/3.4.4 resolveu os estalos.
- Som novo ou kit novo: passe pelo nível casado (`make levels` / `build/level_tool check`) e pela caça a denormais
  (`make denorm`). Na tela do aparelho, HOME mostra CPU, PEAK e LATE: LATE > 0 é estalo.
- O alto-falante não toca grave abaixo de ~100 Hz: julgue bumbo e grave 808 no fone, e lembre do
  `SPEAKER LOWCUT` no menu.

## Flash: o espaço é o recurso mais escasso

- 1 MB no total. **Firmware e banco de samples vivem no limite**: o SLOOP 3.4.4 chegou com 440 bytes livres antes
  do `BANK_AT`; desligar a importação do SLOOP 2.8 (`app/bailao.h`) abriu 9.124. O banco (`assets/samples.bin`,
  191.190 bytes) tem 298 até o `AREA_END`. Rode `python3 ferramentas/folgas.py` (o build já roda) antes e depois de
  qualquer mudança, e diga no relato quanto a folga mudou.
- Para tirar código do upstream, prefira **cortar a chamada** com uma chave em `app/bailao.h` (`#if`) a apagar o
  arquivo: com `-ffunction-sections` e `--gc-sections`, o linker descarta o que ficou sem uso, e o arquivo do
  upstream segue intacto para o sync. Confirme com `llvm-nm build/fw/ram.elf` que as funções sumiram.
- Textos, kits, batidas e presets são constantes e moram na janela da flash, que faz **parte do firmware**: todo
  byte novo sai dos 440. Antes de crescer, abra espaço (decisão D10 do `PLANO.md`).
- **Sample novo de fábrica só tirando outro**. Kit novo de funk sai na síntese (`gb_dsnd`, ~21 bytes por som)
  ou nos slots do usuário (USR1–4, carregados pelo editor web).
- Os endereços (`BANK_AT`, `AREA_END`, área de projetos, área do SLOOP 2.8) estão em
  [`referencias/hardware-e-flash.md`](referencias/hardware-e-flash.md). Mexeu num, atualize `tools/mkfw.py`,
  `fw/main.c` e o teste juntos.
- O BAILÃO guarda seus dados com **assinatura própria**: não lê nem escreve projeto do SLOOP 3 como se fosse seu.

## Segurança do aparelho

- Sempre via **m-bootloader** (checa o firmware antes de rodar; instalação interrompida cai num menu de recuperação).
- **Backup da flash inteira (1 MB) antes** de qualquer instalação. O instalador faz; não pule.
- Atalhos ao ligar: **PLAY** = menu do m-bootloader (BOOT APP, DOWNLOAD MODE, MIDI MODE) · **OCT−** = RESGATE
  (projeto vazio; REC põe em modo download USB) · **OCT− + OCT+** = calibração.
- Duas flashes existem no mercado (Puya P25Q80 `0x856014` e UC25HQ80 `0xB36014`). Código que fala com a flash
  precisa aceitar as duas e recusar o resto.
- Você não grava firmware em aparelho, não roda M-Flasher e não aperta "Instalar" por ninguém. Prepara, explica,
  espera.

## Direitos e licença

- SLOOP 3 é GPL-3.0; o BAILÃO também. Créditos ao isod89 (SLOOP), Leo Kuroshita (Felucca), Julius Vitkauskas
  (m-bootloader, toolchain) e arrastão/Mulú (BAILE).
- Código do BAILE: GPL-3.0 com exceção de linking — pode inspirar e ser portado com crédito.
- **Samples e artes do BAILE não são GPL**: são do Mulú, cedidos só para o BAILE (`assets/README.md` deles). Não
  copie WAV, `.fm1s` nem a arte de abertura sem autorização escrita. Batidas (quais passos tocam), nomes e cores
  podem vir.

## As chaves do BAILÃO e as ferramentas de tela

- `app/bailao.h` guarda as escolhas do fork sobre o SLOOP 3, cada uma uma chave com a decisão do PLANO:
  `BAILAO_IMPORTA_SLOOP28` (D10), `BAILAO_DADOS_PROPRIOS` (D5), `BAILAO_PAREDAO`, `BAILAO_ASSINATURA` (D11).
  Mudança nova no código herdado? Uma chave nova lá, com comentário em português.
- **Ver as telas no Mac:** `make test` grava `build/shots/*.ppm` no tema BAILÃO (inclusive a abertura,
  `splash-*.ppm`, e o visualizador, `vis-*.ppm`). Converta com `sips -s format png X.ppm --out X.png` e **olhe**
  antes de dizer que uma tela está boa. O `ui_shots` também confere que cada azulejo bate com o desenho inteiro:
  desenho que guarda estado entre azulejos reprova.
- **Fontes** (`app/fonts.c` é gerado): Pillow num venv e a Inter Bold 4.0 do `rsms/inter`, depois
  `INTER_BOLD=/caminho/Inter-Bold.otf python tools/mkfont.py app/fonts.c`. Caractere novo entra no fim de `CHARS`
  e no `glyph_of` de `app/gfx.c`; os 3 tamanhos custam ~330 bytes por letra acentuada.

## Kits do BAILÃO e a tela BAILE

- Os kits do BAILE (TAMBORZÃO, VOLTMIX, BOLHA) são receitas sintetizadas em `ferramentas/kits_bailao.json`, nas
  unidades do `docs/sloop/facts.json` (Hz, semitons, ms, dB); cada kit parte de um kit do SLOOP (`base`) e troca só
  as pistas dadas. Para mudar um som: edite o JSON e rode
  `python3 tools/mkdrumkits.py engine/drumkits.c && python3 tools/mkpresets.py app/preset_data.c && python3 ferramentas/textos.py aplicar`.
- Eles moram **depois de todos os kits** (`GB_KIT_BAILAO`, kits 46–48) e os presets deles no fim da lista: nenhum
  número de kit ou de som antigo muda (projetos, editor web, gêmeo dependem disso). Kit novo: sempre no fim.
- O volume dos kits: `KITS=1 ./build/sound_test` lista cada kit em dB (K-weighted); fique no meio da faixa dos outros.
- A tela BAILE é uma variante de desenho da grade da bateria (`app/baile.c`, `v->baile_kit`): a cor, as 4 partes,
  os nomes curtos dos pads e o desenho estão lá; os controles continuam os da grade em `fw/main.c`.

## Textos da tela

- Texto de tela muda **na tabela** `ferramentas/textos_tela.tsv` (inglês → português, o texto inteiro entre
  aspas), e o `python3 ferramentas/textos.py aplicar` troca no código, nunca em comentário. A mesma tabela passa
  no `host/twin.c` e no `tests/ui_shots.c`, para o que eles esperam ver bater. Os espaços das pontas vêm sempre do
  inglês (editores apagam espaço no fim da linha).
- **Sentido duplo não vai na tabela**: troque à mão no lugar, com comentário (já houve "OPEN", "LOW/MID/HIGH" das
  luzes, "BARS" do órgão). Antes de pôr uma palavra curta na tabela, procure todos os usos dela.
- `python3 ferramentas/textos.py checar` (roda no CI) reprova o que estoura título (11 bytes), status (15),
  subtítulo (39), nome de página (31), ladrilho (10), valor de knob (9). Acento ocupa 2 bytes. O `put_s` copia
  **sem limite**: em buffer local (`char b[24]`) a checagem não chega, revise à mão quando um texto crescer.
- `python3 ferramentas/textos.py mostrar` mede o que sobra em inglês. Palavra nova de jargão ou de português que
  ele não conhece: acrescente em `JARGAO` no próprio script.
- Arquivos gerados (`app/engdesc.c`, `app/preset_data.c`, `engine/drumkits.c`): depois de rodar o gerador, rode o
  `aplicar` de novo.
- O gêmeo espera mensagens por **pedaço** (`wait_msg(m, "FM6 BANK SAVED")`, `said_since`): ao traduzir uma frase,
  ponha na tabela também o pedaço que ele procura. Para achar os que faltam, procure em `host/twin.c` os textos em
  maiúsculas passados a `wait_msg`/`said_since`/`said` que não estão no lado português da tabela.
- A página instaladora (`web/installer.tmpl.html`) é só português: o dicionário `pt` dentro dela. A versão que ela
  mostra vem de `BAILAO_VERSAO` (`app/bailao.h`), lida pelo `fw/build.sh`. Para olhar: `.claude/launch.json` tem o
  servidor `instalador` (o navegador interno do app não abre `file://`).

## Pegadinhas conhecidas

- Os comentários do SLOOP 3 citam "4.0", "4.0.1"…: é uma numeração interna antiga das 3.4.x, não uma versão futura.
- A tela é 240×240 RGB565; os ladrilhos têm 10 caracteres, os nomes de pad 6. Português é ~25% mais comprido que
  inglês: abrevie pelo glossário, não deixe o texto cortar.
- Os botões físicos têm nome em inglês impresso (FX, SEL, SAVE…). Na tela e nos documentos use o nome impresso +
  o significado em português na primeira vez: "SAVE (salvar)".
- Projeto salvo por uma versão nova pode não abrir numa velha (o 3.4.0 quebrou o 3.3.x). Mudou formato de projeto?
  Suba a versão do formato e escreva a migração.
- O SLOOP 3 é **beta**: bug estranho pode ser herdado. Confira nas issues do `isod89/sloop3-fm1` antes de caçar.
