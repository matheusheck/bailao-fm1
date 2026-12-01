# O aparelho, o painel e a flash

## O M-VAVE FM-1

| | |
|---|---|
| Processador | JieLi (núcleo pi32v2), **2 núcleos**, relógio do sistema a 360 MHz |
| Flash | **1 MB** SPI: Puya P25Q80 (JEDEC `0x856014`) ou UC25HQ80 (`0xB36014`, vendido desde o fim de 2026) |
| Tela | 240 × 240, RGB565, enviada por DMA em faixas |
| Áudio | 44,1 kHz; saída P2 (fone), alto-falante pequeno (não toca grave), áudio USB classe padrão (44,1 ou 48 kHz) |
| MIDI | USB (entrada e saída) e entrada TRS P2 (adaptador tipo A ou B) |
| Energia | bateria interna, carrega pela USB |

## O painel (de cima para baixo, da esquerda para a direita)

```
 ┌──────────────────────────────────────────────────────────────────────────────┐
 │ (MASTER) (SELECT)   ┌───────────┐     (KNOB 1) (KNOB 2) (KNOB 3) (KNOB 4)      │
 │                     │           │                                            │
 │ (PRESETS)(ALGORITHM)│   TELA    │     [FX ] [SEL] [ENV] [LFO] [EDIT] [GLO]   │
 │                     │  240×240  │                                            │
 │ [OCT−] [OCT+]       └───────────┘     [HOME][SAVE][ARP] [SEQ] [PLAY] [REC]   │
 │                                                                              │
 │   ▌▌ ▌▌ ▌▌   ▌▌ ▌▌   ▌▌ ▌▌ ▌▌   ▌▌ ▌▌   ▌▌        ← 11 teclas pretas           │
 │  ▌1 ▌2 ▌3 ▌4 ▌5 ▌6 ▌7 ▌8 ▌9 ▌10▌11▌12▌13▌14▌15▌16  ← 16 teclas brancas          │
 └──────────────────────────────────────────────────────────────────────────────┘
```

- **Giratórios sem fim** (encoders): SELECT, PRESETS, ALGORITHM. **Potenciômetros**: MASTER, KNOB 1–4.
- **12 botões**: FX · SEL · ENV · LFO · EDIT · GLO / HOME · SAVE · ARP · SEQ · PLAY · REC. Mais OCT− e OCT+.
  Atenção: **SEL** (botão, 2º da fila de cima) ≠ **SELECT** (giratório ao lado do MASTER).
- **27 teclas**: 16 brancas + 11 pretas, como um piano de C a D duas oitavas acima. As teclas têm LED.
- Geometria precisa (em % da largura/altura do aparelho) no simulador do BAILE: `docs/baile.js` dele,
  `knobSpecs` e `place(...)`. O diagrama `docs/painel-lego.svg` usa essas medidas.

## O mapa da flash no SLOOP 3 (e no BAILÃO)

A flash é lida in-place por uma janela: o endereço de flash `X` aparece em `0x02000000 + X − 0x4000`
(`hal/fm1/flash.c`). O mapa oficial está no comentário do topo de `app/store.h`:

| Flash | O quê | Onde está no código |
|---|---|---|
| `0x00000`–`0x03FFF` | boot (m-bootloader) | **não mexer, nunca** |
| `0x04000`… | área do aplicativo: cabeçalho + imagem do app (LZ4, descompactada para a RAM na partida); tem que acabar antes do banco (`STORE_APP_MAX`) | `tools/mkfw.py`, `fw/xip.ld`, `app/store.h` |
| `0x49400` | **banco de samples de fábrica** (área `+0x45400`, `BANK_AT`) | `tools/mkfw.py`, `fw/main.c` (`smp_bank_set`), `engine/sample.h` |
| `0x78000` | banco FM6 e kits SYN do SLOOP 3 (área `0x74000`, `AREA_END`) | `tools/mkfw.py` |
| `0x7A000`–`0x94FFF` | **projetos** (`STORE_BASE`), com assinatura `GBP3` | `app/store.c`, `app/store.h` |
| `0x95000`, `0x96000` | sons do usuário (duas cópias de 4 KB) | `app/store.c` |
| `0x97000`–`0xFFFFF` | dados do SLOOP 2.8 (projetos, samples `FSMP` em `0xA0000`…, presets, ajustes): **nunca escritos**, só lidos na importação | `app/store.h`, `fw/main.c` |

Antes de mexer em qualquer endereço, leia o comentário de `BANK_AT` em `tools/mkfw.py` e de `STORE_APP_MAX` em
`app/store.h`: eles listam onde cada coisa morou em cada versão. O BAILÃO troca a assinatura `GBP3` por uma
própria (ver `PLANO.md`, decisão D5) para não confundir projeto do SLOOP 3 com projeto seu.

## Orçamentos

Medido com `ferramentas/folgas.py` no SLOOP 3.4.4 sem mudanças:

| Recurso | Situação no SLOOP 3.4.4 | O que significa para o BAILÃO |
|---|---|---|
| Firmware até o banco | 283.208 de 283.648 bytes (folga 440) | lotado: abrir espaço antes (PLANO, D10) |
| Banco de samples | 191.190 de 191.488 bytes (folga 298) | cheio: kits de funk por síntese ou USR1–4 |
| Kit sintetizado | ~21 bytes por som × 16 sons | barato, mas sai da folga do firmware |
| Janela de código in-place | 167.368 de 241.664 bytes | mora dentro do firmware: o limite real é a linha de cima |
| RAM boot / low / slot | folgas de 184 / 168 / 1.016 bytes | sem `malloc`; estado novo só o mínimo; tabelas `const` vão para a janela |
| CPU | HOME mostra CPU, PEAK, LATE | kit novo não pode custar mais que os kits atuais |
| Tela | ladrilho 10 caracteres, nome de pad 6, fonte 8×16 (≈ 30 caracteres por linha) | abreviar pelo glossário |

## Atalhos ao ligar

| Segure ao ligar | Acontece |
|---|---|
| PLAY | menu do m-bootloader: BOOT APP, DOWNLOAD MODE, MIDI MODE (instalar de novo) |
| OCT− | RESGATE: abre com projeto vazio (o salvo fica intacto); REC põe a flash em modo download USB (M-Flasher) |
| OCT− + OCT+ | calibração dos botões e knobs |
