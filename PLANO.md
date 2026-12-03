# BAILÃO — plano do fork

> Rascunho v0 · 02/12/2026 · base: SLOOP 3.4.4 (`isod89/sloop3-fm1@c49c4b9`) · inspiração: BAILE 0.8
> (`arrastao/baile-fm1@c23cd1f`)

**Assinatura:** **BAILÃO por Mulú e Heckinho** — assim como o BAILE é "by MULÚ". Vai para a tela e para os
releases quando o Mulú topar (D11); até lá, "BAILÃO por Heckinho · nascido do BAILE do Mulú" (na tela, que é
estreita: "POR HECKINHO / DO BAILE DO MULÚ").

**Em uma frase:** o BAILÃO é o SLOOP 3 com alma de baile — a interface, o motor, a gravação e as camadas do SLOOP 3,
as batidas e as cores do BAILE, feito para o funk e os ritmos brasileiros, para o M-VAVE FM-1, **tudo em português**.

Como trabalhar no código: skill [`fm1`](.claude/skills/fm1/SKILL.md). Como usar o aparelho:
[`docs/DIAGRAMA-DE-USO.md`](docs/DIAGRAMA-DE-USO.md).

---

## 1. De onde vem cada coisa

| | SLOOP 3 | BAILE | Novo no BAILÃO |
|---|---|---|---|
| Interface (telas, páginas, camadas, gestos) | ✅ a base | | traduzida, tema BAILÃO |
| Motor de som (13 motores, float, 2 núcleos) | ✅ | | sons brasileiros de fábrica |
| Sequenciador (5 trilhas, 8 padrões, 128 passos) | ✅ | | categoria BATIDAS |
| Gravação ao vivo, take livre, overdub, desfazer | ✅ | | |
| Camadas (botão segurado), 27 efeitos punch-in | ✅ | | |
| Bateria | 46 kits gringos | 3 kits de funk (samples) | kits brasileiros sintetizados |
| Batidas de fábrica | nenhuma | Tamborzão, Voltmix, Beat Bolha | + funk e ritmos BR |
| Cores | 6 temas | amarelo, violeta, ciano, creme, laranja | tema BAILÃO (padrão) |
| Liga e já toca | não | sim | sim (só com projeto vazio) |
| Saturação no master | não | K1 | sim |
| Idioma | inglês (instalador EN/FR) | pt-BR na tela | **pt-BR em tudo: tela, docs, código** |
| Instalador | m-bootloader + navegador | M-UPGRADE | m-bootloader + navegador, em pt-BR |
| Editor web | completo | simulador | editor em pt-BR |

O BAILE é limitado de propósito (1 compasso, 4 partes, sem salvar, sem gravar, sem sintetizador). O BAILÃO **não**
é um BAILE melhorado: é um SLOOP 3 brasileiro que começa tão fácil quanto o BAILE.

## 2. Princípios

1. **Tudo em pt-BR.** Tela, docs, instalador, editor, commits, funções e variáveis. Regras e exceções na skill `fm1`.
2. **Fácil como o BAILE para começar, fundo como o SLOOP para criar.** Liga, toca Tamborzão; trocou a batida com um
   giro; gravou por cima com um botão. O resto do SLOOP 3 continua lá para quem quiser ir longe.
3. **Não quebrar o que o SLOOP 3 já faz bem.** Gravação, camadas, salvar, 5 trilhas, desempenho: tudo herdado,
   tudo testado. Mudança de comportamento só com motivo escrito.
4. **Só o que cabe.** Flash, RAM e CPU têm orçamento (seção 7). Kit novo é síntese, não sample.
5. **Honestidade sobre o que foi provado.** `make test` ≠ gêmeo ≠ aparelho ≠ aprovado pelo músico. O `STATUS.md`
   do BAILE é o modelo.

## 3. Decisões

| # | Decisão | Por quê | Custo / risco |
|---|---|---|---|
| **D1** | Base = **SLOOP 3.4.4**, não SLOOP 2.8.5 nem BAILE | pilha moderna (toolchain com build para macOS arm64), 5 trilhas, motor float, gêmeo de PC; gravação e camadas prontas | o SLOOP 3 é beta: herdamos bugs; acompanhar o upstream |
| **D2** | Código herdado traduzido **por dicionário reprodutível**: `ferramentas/dicionario.tsv` (inglês → pt) + `ferramentas/traduzir.py`, aplicado de uma vez nos arquivos e, depois, em todo patch que vier do upstream | cumpre o "tudo em português" sem perder as correções do SLOOP 3 | `git merge` do upstream vira "traduz o patch e aplica"; nome novo sem entrada no dicionário quebra o patch (o script avisa) |
| **D3** | Kits de funk **sintetizados** (receitas `gb_dsnd`, ~21 bytes por som) inspirados nos do BAILE; samples só pelos slots do usuário (USR1–4, editor web) | o banco de samples de fábrica está cheio (191.190 de 191.488 bytes) e os samples do BAILE **não são livres** (são do Mulú) | o timbre sintetizado precisa da aprovação de ouvido; se o Mulú autorizar por escrito, dá para trocar sets do banco (piano, vibrafone, metais…) pelos samples dele |
| **D4** | Arte nova (logo e abertura do BAILÃO); cores do BAILE sim | a arte do BAILE também é do Mulú; cor é valor no código GPL | desenhar a abertura |
| **D5** | Dados com **assinatura própria** (`BLA1` no lugar de `GBP3`, mesmos endereços); a área do SLOOP 2.8 continua intocada | instalar o BAILÃO por cima do SLOOP 3 não pode ler projeto de outro formato como se fosse seu | projetos do SLOOP 3 somem da vista (o backup do instalador guarda); importar `GBP3` fica para a fase 4 |
| **D6** | Instala pelo **m-bootloader**, página instaladora só em pt-BR (`instalador-bailao-*.html`) | o caminho mais seguro que existe hoje (checa antes de rodar, menu de recuperação) | quem nunca instalou m-bootloader passa pelo M-Flasher uma vez |
| **D7** | Nome **BAILÃO**, versão começa em **0.1**; SOBRE diz "baseado no SLOOP 3.4.4" | identidade própria, crédito claro | precisa do glifo Ã na fonte |
| **D8** | Botões físicos mantêm o nome impresso (FX, SAVE, REC…); tela e docs dizem a função em português | o que está escrito no aparelho não muda | o diagrama faz a ponte |
| **D11** | Assinatura **"BAILÃO por Mulú e Heckinho"** na abertura, no SOBRE, no instalador e nos releases; reserva até o ok do Mulú: "BAILÃO por Heckinho · nascido do BAILE do Mulú" | o BAILÃO nasce do BAILE do Mulú; o Heckinho faz o fork | botar o nome de alguém como coautor só com o "sim" dele: pedir junto com a autorização dos samples e da arte |
| **D12** | **Tela BAILE na trilha 5**: com um kit do BAILE (TAMBORZÃO, VOLTMIX, BOLHA), a grade da bateria (SEQ) é desenhada como a tela do BAILE: o fundo inteiro na cor do kit (amarelo `#FFE300`, violeta `#6300FF`, ciano `#00FFFF`), o nome do kit no alto, as 4 partes do kit com os 16 passos, PASSOS · TOCANDO · BPM, e a legenda das teclas. Os controles são os da grade do SLOOP 3 (pretas escolhem o som, brancas ligam os passos); outros kits mostram a grade de 16 sons | pedido do Heckinho (02/12): "a mesma tela do BAILE", fundo mudando com a bateria | os ícones e títulos desenhados do BAILE são do Mulú: os nossos são feitos em código, na mesma estética |
| **D13** | **Abertura na estética do BAILE**: fundo verde, BAILÃO em rosa com relevo amarelo e contorno escuro, a assinatura em amarelo embaixo ("POR …", como o "BY MULÚ"), e o paredão no lugar do retrato | pedido do Heckinho (02/12): "gosto muito da estética" | o retrato e o logotipo do BAILE são do Mulú: nada deles é copiado, só a ideia de cor e forma |
| **D10** | **Abrir espaço antes de crescer**: tirar a importação do SLOOP 2.8 e a música demo; se faltar, sets de samples (detalhes na seção 7) | medido na fase 0: o firmware tem só 440 bytes livres | o BAILÃO deixa de ler dados do SLOOP 2.8 |
| **D9** | Repositório: fork no GitHub de `isod89/sloop3-fm1` → `bailao-fm1`, com `upstream` apontando para o original | histórico e crédito preservados, sync com o upstream | criar o fork é ação sua no GitHub |

## 4. O que o BAILÃO faz

### 4.1 Herdado do SLOOP 3 (não mexe, só traduz)

- **5 trilhas**: 4 sintetizadores (1–4) + bateria (5). 8 padrões por trilha, até 128 passos, cada um com seu som.
- **Gravação (REC)**: ao vivo a 1/96 de passo, QUANT antes ou depois, contagem, **toque livre** (o andamento segue
  você), **por cima** (overdub), 3 níveis de desfazer. Gravar no aparelho, sem computador.
- **Camadas**: segurar FX (efeitos punch-in), SEL (acorde, escala), EDIT (apagar, mudo, desfazer), GLO (mixer:
  mudo, solo, virada, tap), ARP (roll), SEQ (o passo), SAVE (padrões, corrente, salvar), HOME (abrir, novo,
  salvar). FX + HOME trava a camada.
- Grade de bateria (teclas pretas escolhem o som, brancas ligam os 16 passos — **o jeito BAILE de editar**), piano
  roll (NOTAS), locks por passo, condições, rajadas, música (song), 27 efeitos punch-in, delay, reverb, chorus,
  DJ filter, áudio USB, MIDI, 6 visualizadores, editor web, gêmeo de PC.

### 4.2 Trazido do BAILE

- **As 3 batidas** (Tamborzão, Voltmix, Beat Bolha) como batidas de fábrica, passo a passo como no BAILE
  (decodificadas em [`batidas-do-baile.md`](.claude/skills/fm1/referencias/batidas-do-baile.md)).
- **Nomes das partes** em português (BUMBO, ATAQUE, CONGA SLAP, CONGA GRAVE, CAIXA, CHIMBAL, ARO, BRILHANTE,
  RITMADA) como nomes de pad dos kits correspondentes.
- **Liga e toca**: depois da abertura, se o projeto estiver vazio (primeira vez, ou NOVO), toca o Tamborzão.
  Com projeto salvo, espera o PLAY. Ajustável em MENU > SEQ > AO LIGAR: TOCA / ESPERA.
- **Saturação no master** (o K1 do BAILE) ao lado de DJ FILTER, DUST e DUCK.
- **Delay de 1/4 sincronizado ao BPM**: o SLOOP 3 já tem delay no tempo; o preset de fábrica das batidas usa 1/4,
  realimentação 50 %, faixa 250 Hz–4 kHz, como no BAILE.
- **As cores** (tema BAILÃO, seção 5).

### 4.3 Novo no BAILÃO

**Batidas de fábrica** — na trilha 5, PRESETS abre SONS na categoria **BATIDAS**: uma tecla branca carrega kit +
padrão + BPM + swing no padrão atual (se ele já tiver notas, pede DE NOVO P/ TROCAR). BPM inicial sugerido, a
validar com músico:

| Batida | BPM | Kit | Origem | Fase |
|---|---|---|---|---|
| TAMBORZÃO | 130 | TAMBORZÃO | BAILE | 2 |
| VOLTMIX | 130 | VOLTMIX | BAILE | 2 |
| BEAT BOLHA | 130 | BOLHA | BAILE | 2 |
| MONTAGEM | 130 | TAMBORZÃO | nova | 2 |
| MANDELÃO | 130 | MANDELÃO | nova (o BAILE deixou de fora) | 2 |
| FUNK BH | 130 | VOLTMIX | nova | 2 |
| FUNK 150 | 150 | RAVE | nova | 2 |
| BRUXARIA | 135 | RAVE | nova | 2 |
| BREGA FUNK | 170 | BREGA | nova | 2 |
| PISEIRO | 155 | FORRÓ | nova | 4 |
| BAIÃO / FORRÓ | 120 | FORRÓ | nova | 4 |
| XOTE | 90 | FORRÓ | nova | 4 |
| ARROCHA | 75 | BREGA | nova | 4 |
| PAGODÃO | 140 | PERCUSSÃO | nova | 4 |
| AXÉ | 125 | PERCUSSÃO | nova | 4 |
| SAMBA-REGGAE | 100 | PERCUSSÃO | nova | 4 |
| IJEXÁ | 100 | PERCUSSÃO | nova | 4 |
| SAMBA | 100 | SAMBA | nova | 4 |
| PAGODE | 95 | SAMBA | nova | 4 |
| MARACATU | 95 | MARACATU | nova | 4 |
| FREVO | 150 | MARACATU | nova | 4 |
| BOSSA NOVA | 130 | BOSSA | nova | 4 |
| TECNOBREGA | 145 | BREGA | nova | 4 |

Cada batida é um padrão de 16 ou 32 passos com virada (condição FILL) no último compasso, gerado por
`ferramentas/mkbatidas.py` a partir de um arquivo de texto legível (o mesmo formato de grade `x . . x` da
referência), nunca escrito à mão no `.c`.

**Kits brasileiros** — 16 pads cada, sintetizados (`tools/mkdrumkits.py`), primeiro na lista, categoria **BRASIL**
(os kits do SLOOP 3 ficam em **MUNDO**). **O papel de cada pad é fixo entre kits** (1 bumbo, 3 caixa, 5 chimbal,
8 aro…, como no SLOOP 3) para uma batida trocar de kit sem virar bagunça; o **nome** do pad muda por kit (novo:
hoje o SLOOP 3 tem um nome fixo por pad).

| Kit | Fase | Sons que importam |
|---|---|---|
| TAMBORZÃO | 2 | bumbo seco R-8, ataque, conga slap, conga grave |
| VOLTMIX | 2 | bumbo 808 curto, caixa, chimbal 808, aro |
| BOLHA | 2 | bumbo, caixa, brilhante, ritmada |
| MANDELÃO | 2 | 808 longo e distorcido, palma, chimbal seco |
| RAVE | 2 | bumbo duro, sirene curta, chimbal metálico (funk 150, bruxaria) |
| BREGA | 2 | bumbo, caixa de brega, palma, chimbal aberto |
| FORRÓ | 4 | zabumba (grave e bacalhau), triângulo aberto/fechado, agogô |
| SAMBA | 4 | surdo 1 e 2, tamborim, pandeiro, repique, cuíca, agogô, ganzá, reco-reco |
| PERCUSSÃO | 4 | timbal, surdo, repique, caixa (pagodão, axé, samba-reggae, ijexá) |
| MARACATU | 4 | alfaia, gonguê, caixa, mineiro |
| BOSSA | 4 | aro, escovinha, bumbo leve, prato de condução |

**Sons brasileiros de fábrica** (trilhas 1–4), feitos com os motores que já existem, categorias em português
(GRAVE, TECLADO, ÓRGÃO, PAD, MELODIA, DEDILH., STAB, EFEITO, SEUS, FAVS):

- GRAVE: GRAVE MANDELÃO (808 com glide e saturação), GRAVE 150, SUB BAILE, GRAVE BREGA.
- MELODIA: SIRENE, FLAUTINHA, APITO, SANFONA, TECLADO BREGA, VOZ "ÔÔ" (motor VOICE).
- DEDILH.: CAVAQUINHO, VIOLA CAIPIRA, BERIMBAU (motor PHYS).
- EFEITO: LASER, BUZINA, CUÍCA (com envelope de altura).

**Efeitos punch-in**: os 27 do SLOOP 3 com nome em português; trocar 2 ou 3 por efeitos de baile (SIRENE,
PUXADA de fita) depois de ouvir com o músico.

## 5. A cara

**Tema BAILÃO** (padrão; os 6 temas do SLOOP 3 continuam no MENU > TELA > COR):

| Papel | Cor | De onde vem |
|---|---|---|
| fundo | `#171410` | fundo do site do BAILE |
| texto | `#FFF7E6` | creme dos passos do BAILE |
| trilha 1 · KNOB 1 | `#8A4DFF` | violeta do Voltmix (`#6300FF`), clareado para ler no fundo escuro |
| trilha 2 · KNOB 2 | `#00FFFF` | ciano do Bolha |
| trilha 3 · KNOB 3 | `#FF4E89` | rosa da sombra do título |
| trilha 4 · KNOB 4 | `#EF7A3C` | laranja do corpo do FM-1 |
| trilha 5 (bateria) | `#FFE300` | amarelo do Tamborzão |
| gravando · tocando · espera/trava | `#FF3B30` · `#98D46D` · `#FFB65A` | REC, PLAY e tecla acesa do BAILE |

As cores de trilha precisam passar no teste de contraste do `make test` (as telas em `build/shots/`) e no olho, no
aparelho, com a tela no brilho baixo.

**Fonte**: a Terminus Bold do SLOOP 3 já tem É È À Ç Ê; entram **Ã Õ Á Í Ó Ú Â Ô** (`tools/mkfont285.py`,
lista `CHARS`).

**Abertura: o paredão.** No lugar do barco do SLOOP (`app/vis.c`), um **paredão de som** se monta na tela
(~2,5 s; qualquer botão, tecla ou knob pula):

1. as caixas sobem empilhadas de baixo para cima — subwoofers grandes embaixo, médios no meio, cornetas em cima —
   em 5 colunas, cada uma com a borda na cor de uma trilha;
2. os cones dão a pancada de um compasso de Tamborzão (bumbo nos passos 1, 7 e 11), sem som, só o desenho;
3. por último acende o letreiro **BAILÃO** no topo, amarelo `#FFD24E` com sombra rosa `#FF4E89` (como o título do
   BAILE), com os LEDs correndo em volta, e embaixo dele, menor, em creme: **POR MULÚ E HECKINHO** (D11).

Desenho nosso, feito em código com retângulos e círculos, como o barco é hoje — nada da arte do BAILE.

**Visualizador PAREDÃO**: o estilo "SLOOP" (o logo vivo, as velas são as trilhas) vira o paredão vivo: cada coluna
de caixas é uma trilha, os cones empurram com o nível dela, as cornetas piscam a cada nota e os LEDs do letreiro
correm na batida.

**Textos**: ~1.300 literais de tela (`fw/main.c` ~730, `app/engdesc.c` ~300, `app/preset_data.c` ~190,
`app/ui.c` ~60) traduzidos pelo [glossário](.claude/skills/fm1/referencias/glossario.md), com um teste que
**reprova** texto que não cabe no campo (ladrilho 10 caracteres, pad 6, linha ~30) e texto com palavra inglesa fora
do jargão permitido.

## 6. Fases

Tamanho relativo: P (pequeno), M (médio), G (grande). Cada fase termina com um critério de "pronto" verificável.
**Código novo nasce em pt-BR desde a fase 0**; a fase 3 traduz o código herdado. Se você quiser a tradução do
código antes das batidas, a fase 3 pode vir logo depois da 0: o custo é o mesmo.

### Fase 0 — Fundação (P)

Estado em 02/12/2026:

- [x] Fork no GitHub: `matheusheck/bailao-fm1`, `origin` apontando para ele, branch `fase-0` enviado.
- [x] Código do SLOOP 3.4.4 nesta pasta, `upstream` → `isod89/sloop3-fm1`.
- [x] Toolchain pi32v2 LLVM `23.1.5-2` para macOS arm64 em `toolchain/` (SHA256 conferido; fora do git).
- [x] `make test` passa no Mac (9 suítes, 0 falhas). Precisou de 2 correções de portabilidade, só para macOS: os
      nomes de seção ELF em `seq/seq.c` e `fw/unpack.c`, que o compilador da Apple recusa.
- [x] `fw/build.sh` passa no Mac (Node instalado pelo Homebrew). O teste do instalador no Chromium
      (`INSTALLER_E2E`, Playwright) ainda não roda: falta instalar o Playwright.
- [x] `make twin`: **só roda no Linux** (usa símbolos de seção ELF, `objcopy` do GNU e `ucontext`); passou no CI,
      todos os cenários `ok`.
- [x] **Build reproduzível**: o `fw.area` gerado no Mac é idêntico byte a byte ao `sloop3-3.4.4.area` do release
      oficial (SHA256 `8c6e4344…f828`), com as 2 correções aplicadas.
- [x] Folgas medidas e impressas a cada build (`ferramentas/folgas.py`; resultado na seção 7).
- [x] `CLAUDE.md`, a skill `fm1` e este plano na pasta.
- [x] `ferramentas/dicionario.tsv` + `ferramentas/traduzir.py mostrar`: 111 arquivos C, 4.881 identificadores,
      140 de 1.694 pedaços cobertos (8 %), 2 colisões já achadas (`knob`/`pot`, `snd`/`sound`).
- [x] CI (`.github/workflows/testes.yml`: testes, firmware, dicionário, gêmeo): **verde** no fork (~7 min). O CI
      antigo do SLOOP 3 (`test.yml`, só `make test`) continua lá e também passa.

**Pronto quando:** testes e firmware passam no Mac e no CI, o gêmeo passa no CI, e o firmware sem mudanças é
idêntico ao do upstream. **✅ Fase 0 pronta.**

### Fase 1 — Cara de BAILÃO, tela em português (M)

- [ ] **Abrir espaço primeiro (D10)**: sem isso, nada do resto cabe.
  - [x] Passo 1, importação do SLOOP 2.8 desligada (`app/bailao.h`, `BAILAO_IMPORTA_SLOOP28 0`): folga do firmware
        de 440 para **9.124 bytes**; `make test` e firmware passam no Mac; gêmeo verde no CI (branch `fase-1`, 0 falhas).
  - [ ] Passo 2, música demo: fica até a fase 2 (ela também ajusta os efeitos na partida; sai quando as batidas
        entrarem).
  - [ ] Passo 3, sets de samples: só se faltar espaço.
- [x] Fonte com os 12 acentos do português (Á Â Ã À Ç É Ê Í Ó Ô Õ Ú) nos três tamanhos (`tools/mkfont.py`,
      `app/gfx.c`). A Inter 4.0 refaz os glifos do SLOOP 3 iguais (só 3 avanços mudam 1 px). Custo: +4 KB.
- [x] Textos de tela em pt-BR pela tabela `ferramentas/textos_tela.tsv` + `ferramentas/textos.py` (aplicar,
      checar, mostrar): 1.033 textos trocados em `fw/main.c`, `app/ui.c`, `app/vis.c`, `app/engdesc.c`,
      `app/harmony.c`, `app/preset_data.c` (categorias), `engine/drumkits.c` (nomes de kit) e, iguais, no que o
      gêmeo e o `ui_shots` esperam. `checar` (no CI) reprova texto que estoura título, status, subtítulo, nome de
      página, ladrilho ou knob; os `put_s` em buffer local foram revisados à mão (um estouro achado e corrigido).
      Sentidos duplos trocados à mão: "OPEN" (abrir projeto), "LOW/MID/HIGH" (brilho das luzes), "BARS" (barras
      do órgão). **Falta**: os nomes dos 153 presets e os estilos dos kits (vão junto com os sons e kits
      brasileiros na fase 2); `mostrar` mede o que sobra.
- [x] Tema BAILÃO como padrão (`app/ui.c`: fundo `#171410`, degradê creme, trilhas e knobs nas cores do BAILE; os 6
      temas do SLOOP 3 continuam, agora VERDE, ÂMBAR, CIANO, VERMELHO, SUAVE). As capturas do `make test` saem nele.
- [x] Abertura do paredão e visualizador PAREDÃO (`app/vis.c`, `BAILAO_PAREDAO`); o código do barco ficou desligado
      no arquivo. Assinatura na tela: a reserva "POR HECKINHO / DO BAILE DO MULÚ" (`BAILAO_ASSINATURA`, D11).
- [x] Versão e SOBRE: `BAILAO_VERSAO "0.1"` e `BAILAO_BASE "3.4.4"` em `app/bailao.h`; o `VERSION` do firmware é a
      do BAILÃO (menu, instalador, editor). HOME segurado → SISTEMA: "BAILÃO · SLOOP 3.4.4" / 0.1. A assinatura fica
      na abertura do paredão.
- [x] Assinatura de dados própria (D5): projeto `BLA1`, sons do usuário `BLS1` (`app/store.c`); leitura das betas
      3.0–3.3.4 do SLOOP 3 desligada.

Estado em 02/12/2026, branch `fase-1` (`39cd8fb`): `make test` e firmware passam no Mac, folga do firmware
**7.688 bytes**; **CI verde**, gêmeo com 94 linhas `ok` e 0 falhas. Não testado no FM-1.

Tradução (`95c03ed`): `make test`, firmware e `textos.py checar` passam no Mac; folga do firmware **7.376 bytes**
(o português custou ~310 bytes). No CI o gêmeo achou **1** expectativa para trás (o cenário `sounds` esperava
"FM6 BANK SAVED"): corrigida na tabela, falta rodar o CI de novo.
- [x] Página instaladora só em português (`web/installer.tmpl.html`: dicionário `pt`, sem os botões EN/FR, títulos,
      links para o fork, texto adaptado: em construção, dados próprios, sem importar o SLOOP 2.8); o simulador do
      build (`tests/install_sim.js`) espera a frase em português. Conferida no navegador: nenhum texto em inglês além
      de nomes de botão de outros programas (DOWNLOAD MODE, BACK UP EVERYTHING). O teste no Chromium
      (`tests/installer_e2e.js`, Playwright) ainda clica pelos textos em inglês e francês: fica para depois.
- [x] `README.md` em português, sobre o BAILÃO (a página do repositório no GitHub).
- [x] `docs/GUIA.md`: o guia completo em português (tela por tela, com a tela BAILE e os kits do BAILE), feito a
      partir do `docs/GUIDE.md` do SLOOP 3 e conferido contra os textos do firmware. O diagrama de uso ganhou as notas
      da tela BAILE e dos kits; as fotos das telas no diagrama ficam para quando houver FM-1 de verdade.

**Pronto quando:** as capturas de `build/shots/` estão todas em pt-BR e revisadas por você, os testes passam, e
você instalou no FM-1, ligou e navegou pelas páginas.

### Fase 2 — Batida brasileira (G)

- [ ] `ferramentas/mkbatidas.py` + as 9 batidas de funk; categoria BATIDAS.
- [~] Os 6 kits de funk; categorias BRASIL / MUNDO; nome de pad por kit. **Feito (03/12, adiantado pelo pedido do
      Heckinho):** TAMBORZÃO, VOLTMIX e BOLHA sintetizados (`ferramentas/kits_bailao.json` → `tools/mkdrumkits.py` e
      `tools/mkpresets.py`), kits 46–48 e presets no fim (nenhum número antigo muda), nomes de pad por kit (ATAQUE,
      SLAP, CONGA…). Volume no meio da faixa dos outros kits (−3,1 / −3,2 / −3,4 dB, K-weighted); o acerto por pad e
      o timbre esperam o ouvido. **Falta:** MANDELÃO, RAVE, BREGA; as categorias BRASIL / MUNDO.
- [x] **Tela BAILE (D12)**: com um kit do BAILE, a grade da bateria vira a tela do BAILE (`app/baile.c`): fundo na cor
      do kit, ícone e título desenhados em código, as 4 partes com os 16 passos, PASSOS · TOCANDO · BPM, os 4 knobs
      em caixas, a legenda PRETAS → SOM, BRANCAS → PASSOS. Capturas: `build/shots/31b..31d-baile-*`.
- [x] **Abertura na estética do BAILE (D13)**: fundo verde, BAILÃO rosa com relevo amarelo e contorno escuro, a
      assinatura em amarelo, o paredão embaixo; o visualizador PAREDÃO igual.
- [ ] Liga e toca (só com projeto vazio) + ajuste AO LIGAR.
- [ ] Saturação no master.
- [ ] Sons brasileiros de fábrica (GRAVE MANDELÃO, SIRENE…), com nível casado (`make levels`).
- [ ] `make batidas`: renderiza cada batida em WAV no PC, para ouvir e comparar com o BAILE.
- [ ] Gêmeo com projeto cheio + kits novos: LATE = 0.

**Pronto quando:** as 9 batidas tocam no gêmeo sem LATE e com nível casado, e **você aprova o timbre no FM-1**, no
fone e no alto-falante.

### Fase 3 — Código em português (G)

- [ ] `dicionario.tsv` completo (todos os identificadores: C, Python, JS), revisado.
- [ ] Pastas: `engine/` → `motor/`, `tools/` → `ferramentas/`, `tests/` → `testes/`, `host/` → `gemeo/`,
      `assets/` → `recursos/` (`app/`, `seq/`, `fw/`, `hal/`, `web/`, `docs/` ficam).
- [ ] `traduzir.py` aplicado em tudo, num commit só de renomeação.
- [ ] Comentários traduzidos nos arquivos que o BAILÃO já tocou; o resto aos poucos.
- [ ] Procedimento de sync com o upstream: `git format-patch` → `traduzir.py` → `git am`, testado com um patch real.

**Pronto quando:** testes passam, o `fw.area` antes e depois da renomeação é idêntico (ou cada diferença está
explicada), e um patch real do SLOOP 3 entrou pelo procedimento.

### Fase 4 — Mais Brasil (G)

- [ ] As outras 14 batidas e os 5 kits (FORRÓ, SAMBA, PERCUSSÃO, MARACATU, BOSSA).
- [ ] Efeitos punch-in de baile.
- [ ] Editor web em pt-BR.
- [ ] Importar projeto do SLOOP 3 (`GBP3`), opcional.
- [ ] Simulador no navegador (como o do BAILE), opcional.

### Fase 5 — Beta público (M)

- [ ] Release com instalador, `STATUS.md` no modelo do BAILE, guia rápido e diagrama impresso (PDF de 1 página).
- [ ] Testadores com as duas flashes (P25Q80 e UC25HQ80).

## 7. Orçamento

Medido na fase 0 (`ferramentas/folgas.py`, SLOOP 3.4.4 sem mudanças). **O SLOOP 3 está lotado:**

| Área | Usado | Folga |
|---|---|---|
| firmware até o banco de samples | 283.208 de 283.648 bytes | **440 bytes** |
| banco de samples de fábrica | 191.190 de 191.488 bytes | **298 bytes** |
| janela de código (parte do firmware) | 167.368 de 241.664 bytes | 74.296 bytes (não é o limite: ela mora dentro do firmware) |
| RAM boot | 36.680 de 36.864 bytes | **184 bytes** |
| RAM low (+ pilhas) | 151.384 de 151.552 bytes | **168 bytes** |
| RAM slot (código e dados) | 326.024 de 327.040 bytes | **1.016 bytes** |

Os textos da tela, os kits, as batidas e os presets são constantes e moram na janela da flash (não gastam RAM),
mas a janela faz parte do firmware: **todo byte novo come os 440 bytes**. O que o BAILÃO precisa:

| Recurso | Precisa |
|---|---|
| Kits novos | 11 kits × 16 sons × ~21 B ≈ 3,7 KB |
| Batidas | 23 × (16–32 passos × 16 pads): poucos KB, medir na fase 2 |
| Textos | pt-BR ~25 % maior que o inglês: alguns KB |
| Fonte | + 8 glifos em 2 tamanhos: ~1 KB |
| Abertura e visualizador PAREDÃO | no lugar do barco: perto de zero, se reaproveitar o espaço |
| CPU | kit novo ≤ custo dos kits atuais (HOME: CPU / PEAK / LATE) |

**D10 — Abrir espaço antes de crescer**, nesta ordem, medindo a cada passo:

1. Tirar a importação do SLOOP 2.8 (`app/sloopimport.c` + `app/sloop_kinds.c`, ~7 KB): o BAILÃO tem dados
   próprios (D5) e ninguém migra do SLOOP 2.8 para ele. Antes, conferir se samples do usuário (USR1–4) ou o banco
   FM6 dependem desse código.
2. Trocar a música demo (`app/demo_song.c`, ~1,5 KB) pelas batidas de fábrica.
3. Se ainda faltar: tirar do banco de samples os sets que não servem ao baile (medir VIBES, STRGS, HORNS…) e mover
   o `BANK_AT` para frente (`tools/mkfw.py`, `fw/main.c`, `engine/sample.h` e `app/store.h` juntos).

A partir do primeiro passo o firmware deixa de ser idêntico ao do upstream: a prova de "nada quebrou" passa a ser
`make test` + gêmeo + folgas.

**Depois do passo 1** (branch `fase-1`): firmware 274.524 de 283.648 bytes, **folga 9.124**; RAM slot com folga de
1.080 bytes; o resto igual. O passo 2 ficou para a fase 2.

**Depois dos kits do BAILE, da tela BAILE e da abertura nova (03/12):** firmware 278.840 de 283.648 bytes, **folga
4.808**; RAM slot 872. As batidas de fábrica e o resto da fase 2 vão precisar do passo 3 (tirar sets de samples).

**Depois de fonte, tema, D5 e paredão:** firmware 275.960 de 283.648 bytes, **folga 7.688** (a fonte custou ~4 KB;
o paredão no lugar do barco devolveu ~2,4 KB; a D5 tirou a leitura das betas). RAM slot com folga de 1.064 bytes.

## 8. Riscos

| Risco | Efeito | O que fazer |
|---|---|---|
| Firmware e RAM lotados (440 bytes de folga) | nada novo cabe | D10 antes de qualquer recurso; `folgas.py` em todo build |
| Samples e arte do BAILE não são livres | não dá para copiar o som exato do BAILE | síntese + USR1–4; pedir autorização escrita ao Mulú |
| SLOOP 3 é beta | bugs herdados | sync frequente com o upstream (D2), checar as issues antes de caçar bug |
| Tradução do código quebra o sync | correções do upstream param de entrar | dicionário + script + teste com patch real |
| Português não cabe na tela | texto cortado | glossário com abreviações + teste que reprova |
| Projeto do SLOOP 3 lido como BAILÃO | projeto corrompido | assinatura própria (D5) + backup do instalador |
| Instalar firmware | aparelho travado | só via m-bootloader, backup de 1 MB sempre, RESGATE documentado |
| Kit sintetizado soa "de plástico" | não convence o funkeiro | aprovação de ouvido na fase 2; plano B: samples autorizados |

## 9. Como saber que deu certo

- Ligou o FM-1 com projeto vazio: em **≤ 5 s** está tocando Tamborzão.
- Uma pessoa que nunca viu o FM-1, só com o diagrama, grava uma batida com grave em **≤ 10 min**.
- **Zero** palavra em inglês na tela fora do jargão permitido.
- LATE = 0 com o projeto cheio e o kit mais pesado.

## 10. Licença e créditos

GPL-3.0, como o SLOOP 3. **BAILÃO por Mulú e Heckinho** (D11). Créditos: SLOOP 3 e SLOOP 2.8 (isod89), Felucca (Leo Kuroshita / Hügelton Instruments),
m-bootloader, M-Flasher e toolchain pi32v2 (Julius Vitkauskas), BAILE (arrastão / Mulú — batidas, cores e ideias;
samples e arte só com autorização), samples CC0 do SLOOP (VCSL, VSCO-2, Sonic Pi), fonte Terminus (OFL).

## 11. Próximos passos

1. Criar o fork `bailao-fm1` no GitHub (D9), commitar a fase 0 e fazer o push: o CI roda o gêmeo.
2. Fase 1 começando pela D10 (abrir espaço).
3. Conversar com o Mulú (via arrastão): topa assinar **"BAILÃO por Mulú e Heckinho"** (D11)? E autoriza por
   escrito os samples e a arte? Mesmo que a gente comece com síntese, ter o "sim" abre o plano B.
4. Achar um músico de funk para validar as batidas e os BPMs da tabela 4.3.
