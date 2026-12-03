# BAILÃO: o guia

> **Versão 0.1, em construção.** O BAILÃO ainda não foi testado num FM-1 de verdade, só nos testes de PC e no gêmeo
> (o FM-1 simulado). Este guia descreve o que o firmware faz hoje; o que ainda vem está no [PLANO](../PLANO.md).
> Para começar rápido, veja o [diagrama de uso](DIAGRAMA-DE-USO.md), peça por peça.

O BAILÃO é o SLOOP 3 com a alma do BAILE: tudo o que o SLOOP 3 faz continua aqui, em português, com a cara e as
batidas do baile. Se você já usou o SLOOP, os botões e gestos são os mesmos.

## Instalar

O BAILÃO se instala pelo [m-bootloader](https://github.com/jvitkauskas/m-bootloader), uma página no navegador
(Chrome ou Edge) e um cabo USB de dados. A página instaladora guia passo a passo:

1. **Antes de começar**: o que você precisa (o FM-1, um cabo USB de dados, Chrome ou Edge).
2. **A rede de segurança, uma vez só**: o m-bootloader. Para ver se já está aí, ligue o FM-1 segurando **PLAY**:
   um menu com BOOT APP, DOWNLOAD MODE e MIDI MODE quer dizer que sim. Se não, a página ensina a instalar com o
   M-Flasher (e a fazer o backup da flash inteira antes).
3. **Conectar**: ligue segurando **PLAY**, escolha **MIDI MODE**, conecte a USB, clique em **Conectar**.
4. **Backup**: a flash inteira (1 MB) vira um arquivo nos seus downloads. Nada é gravado.
5. **Instalar**: cerca de um minuto. O FM-1 confere o pacote inteiro antes de apagar qualquer coisa.

**Dados próprios.** O BAILÃO guarda o projeto e os sons do usuário com uma assinatura dele: instalado por cima do
SLOOP 3, ele começa vazio e não lê os projetos do SLOOP 3; também não importa os dados do SLOOP 2.8. Os samples do
usuário (USR1–4), o banco FM6 e os kits SYN continuam valendo. Para voltar ao que você tinha, restaure o backup com
o M-Flasher.

## A abertura

Ao ligar, o paredão sobe caixa por caixa num fundo verde, os cones batem o bumbo do Tamborzão, o título **BAILÃO**
cai do alto e a assinatura aparece. Qualquer botão, tecla ou knob pula a abertura. A versão está no menu (HOME
segurado → SISTEMA).

## O painel

| Peça | O que faz |
|---|---|
| **MASTER** | volume geral |
| **SELECT** | a página seguinte ou anterior do botão que você tocou por último |
| **PRESETS** | o som da trilha (abre a tela SONS) |
| **ALGORITHM** | a trilha: 1 a 4 são sintetizadores, a **5 é a bateria** |
| **KNOB 1–4** | o que os 4 quadros coloridos embaixo da tela mostram |
| **OCT− / OCT+** | a oitava; na grade da bateria e nas notas, a página de passos |
| **FX SEL ENV LFO EDIT GLO ARP SEQ** | **toque**: abre as páginas do botão · **segure**: abre a camada (veja Camadas) |
| **HOME** | toque: a tela inicial (TRILHAS); de novo: o visualizador · segure: o menu |
| **SAVE** | toque na tela inicial: MÚSICA e PROJETO · segure: os padrões |
| **PLAY / REC** | toca e para / grava |
| **teclas** | 16 brancas e 11 pretas: notas, sons da bateria ou passos, conforme a página |

Os nomes impressos no FM-1 continuam em inglês; a tela diz tudo em português.

## A tela inicial: TRILHAS

As 5 trilhas, cada uma com seu som, seus passos e seu nível. No alto, o BPM, onde a música está (compasso.tempo) e
o número do padrão que toca. Embaixo: **KNOB 1 SWING**, **KNOB 2 NÍVEL** da trilha, **KNOB 3 PASSOS** do padrão,
**KNOB 4 PAN**.

No tema BAILÃO (o padrão) cada trilha tem uma cor: **1** violeta, **2** ciano, **3** rosa, **4** laranja e **5**
amarela, a bateria. Os temas do SLOOP 3 continuam no menu (TELA → COR): MONO, VERDE, ÂMBAR, CIANO, VERMELHO, SUAVE.

## Os sons: SONS

Todos os sons por categoria, 16 por página, **cada som numa tecla branca**. Categorias: **FAVS** (seus 16
favoritos), GRAVE, TECLAS, ÓRGÃO, PAD, MELODIA, DEDILH., STAB, VOZ, FX, **SEUS** (os 32 lugares dos seus sons) e
**DX7** (o banco FM6, quando você carregou um). Na bateria: **KIT** e **SEUS KITS**.

- **Gire PRESETS**: o som troca e a tela SONS mostra onde você está; ela fecha sozinha 4 segundos depois.
- **Ou toque EDIT até SONS** (a última página): ali uma tecla branca escolhe o som do ladrilho e toca.

| Em SONS | |
|---|---|
| KNOB 1 (CAT) | a categoria |
| KNOB 2 (PÁG) ou SELECT | a página |
| KNOB 3 (MOVER) | em FAVS: muda o favorito de lugar |
| KNOB 4 (FAV) | à direita: vira favorito · à esquerda: deixa de ser |

Os nomes dos sons de fábrica ainda estão em inglês (ROUND BASS, SOFT PAD…): eles mudam junto com os sons
brasileiros, na fase 2.

## A bateria (trilha 5)

### Os kits

Na trilha 5, **PRESETS** escolhe o kit. Os kits do BAILE estão no fim da categoria KIT:

| Kit | As 4 partes |
|---|---|
| **TAMBORZÃO** | BUMBO · ATAQUE · CONGA SLAP · CONGA GRAVE |
| **VOLTMIX** | BUMBO · CAIXA · CHIMBAL · ARO |
| **BOLHA** | BUMBO · CAIXA · BRILHANTE · RITMADA |

Eles são sintetizados (os samples do BAILE são do Mulú e não estão aqui). Os outros kits continuam: 808, 909, TRAP,
DEMBOW, LATINO, ACÚSTICO e mais trinta.

Com a bateria, **as teclas brancas tocam os 16 sons** do kit, sempre no mesmo papel: **1** bumbo, **3** caixa,
**4** palma, **5** chimbal, **6** aberto, **8** aro, **10** tom grave, **15** conga, **16** agogô…

### A tela BAILE

Com um kit do BAILE, **toque SEQ**: a grade da bateria aparece como a tela do BAILE, com **o fundo na cor do kit**
(amarelo no Tamborzão, violeta no Voltmix, ciano na Bolha), o nome do kit no alto e as 4 partes com os 16 passos.

- **Teclas pretas**: escolhem o som (a parte escolhida fica na faixa preta).
- **Teclas brancas**: ligam e desligam os 16 passos desse som. Passo aceso: ciano na parte escolhida, creme nas
  outras. O tracinho embaixo é o que está tocando.
- **OCT− / OCT+**: os passos 17–32 e os seguintes, se o padrão for maior.
- **KNOB 1 SOM · KNOB 2 PASSO · KNOB 3 GOLPE · KNOB 4 NÍVEL** (nas caixas pretas).
- **OCT+ segurado**: a ficha do golpe: RAJADA, EMPURRA, VIRADA, MOVER, COPIAR, APAGAR.

Com os outros kits, SEQ mostra a **grade de 16 sons** (BATERIA), com os mesmos controles. Tocando SEQ de novo:
**KIT** (o kit, o nível, o reverb, o pan) e **SOM** (AFINA, DEC e NÍVEL de cada pad).

## Gravar

- **Parado, aperte REC**: a tela diz **REC PRONTO**. Num projeto vazio é o **TOQUE LIVRE**: a gravação começa na sua
  primeira nota; aperte **REC** no "1" depois do último compasso e o BAILÃO fecha um loop de 1, 2 ou 4 compassos no
  andamento que você tocou.
- **Com o loop tocando, REC**: grava **por cima** (as notas novas somam; uma nota tocada de novo no mesmo lugar
  toma o lugar dela).
- No REC PRONTO: **KNOB 1 MODO** (TEMPO ou LIVRE), **KNOB 2 COMP**, **KNOB 3 INÍCIO** (NOTA ou CONTAGEM),
  **KNOB 4 QUANT** (LIG: nos passos · DESL: como você tocou).
- **REC segurado 2 s**: apaga a trilha (EDIT + OCT− traz de volta).
- **Desfazer**: EDIT segurado + **OCT−** (até 3 vezes) · **OCT+** refaz.

## Camadas: segure um botão e toque

| Segure | + | Acontece |
|---|---|---|
| **FX** | uma tecla (branca ou preta) | um dos 27 efeitos, enquanto segura; KNOBs: FILTRO, POEIRA, DUCK, FILT TRL |
| **FX** | **HOME** | trava a camada (pode soltar as mãos) |
| **GLO** | teclas 1–5 / 6–10 | **MIXER**: mudo / solo de cada trilha; VIRADA, COMP, TAP 16; KNOBs VOL, PAN, DLY, REV |
| **ARP** | uma tecla | ROLL: repete o som (KNOB TAXA) |
| **SEL** | uma tecla | o TOM da música; páginas ACORDE, ESCALA, TECLAS, TRANSPOR |
| **EDIT** | uma tecla | apaga as notas dela (na bateria: aquele som); KNOBs DESLOCA, TAMANHO, TRANSPOR |
| **EDIT** | uma tecla preta (bateria) | modo MUDO: as brancas calam e soltam cada som |
| **SEQ** | um passo | aquele passo: o SOM ou a NOTA, a DIV, o SWING, o TAMANHO |
| **SAVE** | teclas 1–8 | os padrões (veja abaixo) |
| **HOME** | teclas 1 / 3 / 5 | ABRIR / NOVO / SALVAR o projeto |

## Padrões, projeto e salvar

Cada trilha tem **8 padrões** de até 128 passos, cada um com o seu som.

- **SAVE segurado + tecla 1–8 (toque)**: aquele padrão, do jeito que foi salvo, na virada do compasso (parado: na
  hora). Vários seguidos sem soltar o SAVE: uma **CORRENTE**.
- **SAVE segurado + tecla 1–8 segurada 1,5 s**: o que está tocando é salvo naquele padrão, e o projeto junto
  (**✓ SALVO**). Um padrão já usado pede de novo (DE NOVO: SALVAR NO n).
- **SAVE segurado + 13** LOOP/MÚSICA · **14** GRAVA MÚS · **15** esta TRILHA / TODAS · **16** a tela MÚSICA.
- **Na tela inicial, toque SAVE**: MÚSICA 1/3 (os padrões nas teclas), MÚSICA 2/3 (a música linha por linha),
  PROJETO 3/3 (**KNOB 1 SAVE**, **KNOB 2 NOVO**, **KNOB 3 ABRIR**).
- O que toca é guardado sozinho (PROJETO SALVO (AUTO)) e volta ao ligar; os 8 padrões só mudam quando **você** salva.
- Tocando, salvar não corta o som. Se a flash precisar ser apagada antes, aparece **SALVA QUANDO PARAR**.

## A música (song)

Grave a música ao vivo (SAVE segurado + 14: GRAVA MÚS, trocando os padrões com SAVE + 1–8) ou escreva linha por
linha em MÚSICA 2/3 (cada linha: um padrão por trilha e quantos compassos). SAVE segurado + 13 alterna entre o loop
e a música.

## Efeitos

- **FX tocado**: as páginas FX (DIST, CHO, DLY, REV), FILTRO, FATIADOR, INSERT, INSERT 2, DLY, REV/CHO.
- **FX segurado + tecla**: os 27 efeitos para tocar ao vivo (1/4, 1/8, STUT, REV, PARA, METADE, LP, HP, FONE, CRUSH,
  ECO, WOBBL, -GRAVE, -MÉDIO, -AGUDO, REBOB, CONGEL…).
- No master: DJ filter, POEIRA (ruído de vinil) e DUCK.

## O menu (HOME segurado)

Seções **TELA**, **LUZES**, **ÁUDIO**, **SEQ** e **SISTEMA**; SELECT passa de uma para outra, os KNOBs ajustam as
linhas, HOME fecha.

- **TELA → COR**: o tema (BAILÃO é o padrão).
- **ÁUDIO → CORTE GRAVE**: **ligue no alto-falante do FM-1**. Ele não toca o grave de um bumbo 808 (perto de 50 Hz);
  com o corte, a bateria soa bem mais forte nele. No fone ou numa caixa de som, deixe DESL (a USB sempre leva o
  grave inteiro).
- **SISTEMA**: a linha **BAILÃO · SLOOP 3.4.4** mostra a versão (0.1); também a calibração e o NÚCLEO 2.

## O visualizador

Na tela inicial, **toque HOME**: o visualizador em tela cheia. **SELECT** troca o estilo: OSCILOSCÓPIO,
**PAREDÃO** (o paredão vivo: cada coluna de caixas é uma trilha, os cones empurram com o volume dela), CORDAS,
MEDIDORES VU, ESPECTRO e LCD. HOME de novo fecha.

## Mensagens

- **O que acabou de mudar** (um modo, um valor, o nome de um som) aparece na linha do título por 1,5 s.
- **O que importa** (um save pedido, uma confirmação como DE NOVO P/ APAGAR) aparece numa janela com borda verde;
  **um erro**, com borda vermelha (ERRO AO SALVAR, CPU NO LIMITE: VOZES CORTADAS, NÚCLEO 2: FALHOU…).

## Socorro

| Ligue o FM-1 segurando | Acontece |
|---|---|
| **OCT−** | **RESGATE**: PLAY abre com um projeto vazio (o seu salvo fica intacto; HOME segurado, ABRIR, traz de volta); REC põe o FM-1 em modo download USB (M-Flasher) |
| **PLAY** | o menu do m-bootloader: BOOT APP, DOWNLOAD MODE, MIDI MODE (para instalar de novo) |
| **OCT− + OCT+** | a calibração dos botões e knobs |

## O editor web

Por enquanto o BAILÃO usa o [editor web do SLOOP 3](https://isod89.github.io/sloop3-fm1/editor.html), em inglês e
francês (ele fala o mesmo protocolo). Ele mostra os textos do BAILÃO em português onde vêm do firmware, e as
mensagens longas podem chegar cortadas. O editor em português é da fase 4 do plano.

## Créditos

BAILÃO por Heckinho · nascido do BAILE do Mulú · feito sobre o SLOOP 3 do isod89. Créditos completos e licença no
[README](../README.md).
