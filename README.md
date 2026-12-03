# BAILÃO

**O FM-1 da M-VAVE virando paredão.** Um firmware livre de groovebox para o M-VAVE FM-1, feito para o funk e os
ritmos brasileiros, **todo em português**. Por dentro é o SLOOP 3 (5 trilhas, 13 motores de som, gravação ao vivo,
camadas, efeitos, editor web); por fora tem a alma do BAILE: as batidas, as cores e a vontade de ligar e já sair
tocando.

**BAILÃO por Heckinho · nascido do BAILE do Mulú**

![A abertura do BAILÃO: no verde, o paredão sobe e o título cai](docs/abertura-paredao.png)

> **⚠ Em construção (versão 0.1, fase 1 de 5).** Ainda não tem release e ainda **não foi testado num FM-1 de
> verdade**: só nos testes de PC e no gêmeo (o FM-1 simulado). Não instale para tocar em show. O andamento está no
> [PLANO](PLANO.md).

## O que é

- **Um SLOOP 3 brasileiro.** Toda a força dele continua aqui: 5 trilhas (4 sintetizadores e a bateria), 8 padrões
  por trilha, até 128 passos, gravação ao vivo com toque livre e por cima, 3 níveis de desfazer, camadas (segure um
  botão e toque), 27 efeitos para tocar ao vivo, música (song), áudio e MIDI pela USB, editor no navegador.
- **Com a cara do BAILE.** Na trilha 5, com os kits TAMBORZÃO, VOLTMIX ou BOLHA, a bateria vira a tela do BAILE,
  com o fundo na cor do kit. A abertura tem a estética do BAILE (verde, título rosa com relevo amarelo) e o paredão.
  Tema BAILÃO nas outras telas (fundo marrom, creme, violeta, ciano, rosa, laranja e a bateria amarela).

![A tela BAILE da bateria com os kits Tamborzão, Voltmix e Bolha](docs/tela-baile.png)
- **Em português.** Tela, menus, mensagens, motores, escalas, acordes: tudo. O código também vai para o português
  (fase 3).
- **Para o funk** (fase 2): as batidas do BAILE (Tamborzão, Voltmix, Beat Bolha) e mais Montagem, Mandelão, Funk
  BH, Funk 150, Bruxaria e Brega Funk, com kits brasileiros e sons de fábrica como o grave do Mandelão e a sirene.
  Depois (fase 4): piseiro, forró, arrocha, pagodão, axé, samba, maracatu, frevo, bossa, tecnobrega.

## Como usar

O FM-1 como uma caixa de LEGO, peça por peça: **[o diagrama de uso](docs/DIAGRAMA-DE-USO.md)**. Tudo, tela por
tela: **[o guia](docs/GUIA.md)**.

![As peças do BAILÃO no FM-1](docs/painel-lego.svg)

## O que já está pronto

| | |
|---|---|
| ✅ | O firmware compila no Mac e é idêntico ao SLOOP 3.4.4 oficial quando sem mudanças (prova de que a base é a certa) |
| ✅ | Tela em português (falta o nome dos sons de fábrica, que mudam na fase 2) |
| ✅ | Fonte com os acentos do português, tema BAILÃO, abertura e visualizador do paredão |
| ✅ | Kits TAMBORZÃO, VOLTMIX e BOLHA (sintetizados) e a tela BAILE da bateria, com o fundo na cor do kit |
| ✅ | Dados próprios na flash (um projeto do SLOOP 3 nunca é lido como se fosse do BAILÃO) |
| ✅ | CI: testes de PC, firmware e o gêmeo a cada push |
| ⏳ | Batidas de fábrica, mais kits brasileiros (Mandelão, Rave, Brega), "liga e toca" (fase 2) |
| ⏳ | Instalador e editor web em português |
| ⏳ | Teste num FM-1 de verdade |

## Instalar

Ainda não há versão para instalar. Quando houver, ela vai pelo mesmo caminho seguro do SLOOP 3: o
[m-bootloader](https://github.com/jvitkauskas/m-bootloader) (ele confere o firmware antes de rodar e, se algo der
errado, abre um menu de recuperação), uma página no navegador (Chrome ou Edge) e **sempre um backup da flash inteira
antes**. Ligando o FM-1 segurando **PLAY** aparece o menu do m-bootloader; segurando **OCT−**, o resgate.

## Compilar e testar (macOS)

Precisa de: Xcode Command Line Tools (o `cc`), Python 3, Node.js e o toolchain
[pi32v2 LLVM](https://github.com/jvitkauskas/pi32v2-llvm) `23.1.5-2` para macOS arm64, descompactado em
`toolchain/` (fica fora do git):

```bash
make test
```

```bash
INSTALLER_E2E=0 sh fw/build.sh
```

O primeiro roda os testes de PC (som, sequenciador, saves, MIDI, telas em `build/shots/`). O segundo gera o
firmware (`build/fw/fw.area`), a página instaladora e a tabela de **folgas** da flash e da RAM: o FM-1 é apertado,
olhe ela a cada mudança. O gêmeo (`make twin`) só roda no Linux, então roda no CI a cada push.

Os textos da tela estão em [`ferramentas/textos_tela.tsv`](ferramentas/textos_tela.tsv); a
[`ferramentas/textos.py`](ferramentas/textos.py) aplica, mede e confere se cabem.

## O repositório

| Pasta | O quê |
|---|---|
| `engine/` | o som: vozes, os 13 motores, bateria, efeitos, master |
| `seq/` | o sequenciador: padrões, passos, travas, condições, a música |
| `app/` | as telas, presets, projetos, saves, MIDI, o editor; **`app/bailao.h`**: as escolhas do BAILÃO sobre o SLOOP 3 |
| `fw/` | a entrada do firmware (`main.c`), o build, o linker |
| `hal/fm1/`, `core/` | o hardware do FM-1 e uma libc pequena |
| `host/` | o gêmeo: o firmware inteiro num FM-1 simulado |
| `web/` | a página instaladora e o editor web |
| `ferramentas/` | as ferramentas do BAILÃO (folgas, textos, dicionário, o desenho do painel) |
| `tools/`, `tests/` | as ferramentas e os testes que vieram do SLOOP 3 |
| `docs/` | o guia (`GUIA.md`), o diagrama de uso, as imagens; `docs/GUIDE.md` é o guia do SLOOP 3 (em inglês) |

Para quem vai mexer no código: o [PLANO](PLANO.md) e a skill [`fm1`](.claude/skills/fm1/SKILL.md) (como trabalhar
no FM-1 sem estragar nada).

## Créditos e licença

GPL-3.0, como o SLOOP 3 ([LICENSE](LICENSE)). Não é oficial: nem feito, nem apoiado pela M-VAVE. Instalar firmware de
terceiros é por sua conta e risco.

- **SLOOP 3** e **SLOOP 2.8**: isod89 ([sloop3-fm1](https://github.com/isod89/sloop3-fm1)) — a base de tudo.
- **BAILE**: arrastão e Mulú ([baile-fm1](https://github.com/arrastao/baile-fm1)) — as batidas, as cores e a ideia.
  Os samples e a arte do BAILE são do Mulú e não estão aqui.
- **Felucca**: Leo Kuroshita (Hügelton Instruments), de onde o SLOOP nasceu.
- **m-bootloader, M-Flasher e o toolchain pi32v2**: Julius Vitkauskas.
- **Samples de fábrica**: gravações CC0 do VCSL e do VSCO-2 (Versilian Studios / Sam Gossner) e do Sonic Pi
  ([assets/CREDITS-SAMPLES.txt](assets/CREDITS-SAMPLES.txt)).
- **Fontes**: [Inter](https://github.com/rsms/inter) (SIL Open Font License 1.1).
