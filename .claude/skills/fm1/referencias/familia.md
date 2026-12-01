# A família de firmwares do FM-1

Levantamento feito em 02/12/2026 a partir dos repositórios públicos. Confira o commit mais novo antes de confiar em
número de versão.

## Árvore

```
Felucca (Leo Kuroshita / Hügelton)      FM1 Open (SDK oficial M-VAVE)
        │                                         │
   SLOOP 1.x → 2.8.5  (isod89/sloop-fm1)      BAILE 0.8  (arrastao/baile-fm1)
        │  valores de fábrica                     │  batidas, cores, ideia
        ▼                                         ▼
   SLOOP 3.4.4  (isod89/sloop3-fm1) ─────────► BAILÃO  (este fork)
     reescrito do zero                     UI e motor do SLOOP 3,
                                           alma do BAILE, tudo em pt-BR
```

Primos do mesmo autor do SLOOP (não usamos, mas servem de referência): `clipper-fm1` (sintetizador experimental),
`siren-fm1` (rave generativa), `critical-fm1`, `sloop-pro` / `clipper-pro` (no M-VAVE SMK-37).

## SLOOP 2.8.5 — o "v2", estável

- Repositório: `isod89/sloop-fm1`. Base: Felucca + SDK JieLi AC79 (Apache-2.0). GPL-3.0.
- 4 trilhas (3 sintes + bateria), 12 motores, 153 sons, 37 kits, 64 passos, locks, condições, música de 4 seções,
  27 efeitos punch-in, áudio USB, MIDI, editor web, 2 núcleos (desde 2.7).
- **Bom:** testado na estrada, fluxo de camadas maduro, documentação enorme (GUIDE, SLOOP.md, guia rápido em francês
  `DEMARRAGE-RAPIDE-FR.md` — **modelo para o nosso guia rápido em pt-BR**).
- **Ruim para nós:** pilha antiga (clang 4 da JieLi, Docker no Mac), ponto fixo, 4 trilhas. Não é base do BAILÃO.
- Serve para: ver como um comportamento era antes ("como o 2.8.5 fazia") — o SLOOP 3 copia o fluxo dele desde o 3.4.0.

## SLOOP 3.4.4 — a base do BAILÃO

- Repositório: `isod89/sloop3-fm1`. Reescrito do zero, sem código de outro firmware. GPL-3.0. **Beta público.**
- Motor em float de 32 bits, blocos de 64 amostras (1,45 ms), 32 vozes nos 2 núcleos (+8 para releases).
- 5 trilhas (4 sintes + bateria na 5), 8 padrões por trilha, até 128 passos, 13 motores (ANALOG, DIGITAL, PHASE,
  LOFI, TRIO, WHEEL, VOICE, NOISE, SAMPLE, GRAIN, FM6, PHYS, SLICE), 153 sons, 46 kits.
- Gravação ao vivo a 1/96 de passo, QUANT antes ou depois, take livre (o andamento segue você), overdub,
  3 níveis de desfazer. **Isso é o "record" que o BAILÃO precisa — já vem pronto.**
- Camadas: segurar FX, SEL, EDIT, GLO, ARP, SEQ, SAVE, HOME abre uma camada; FX + HOME trava a camada.
  **Isso é o "layers" — já vem pronto.**
- Gêmeo de PC (`host/`), testes (`make test`, `make twin`, `make fuzz`, `make denorm`), instalador via m-bootloader,
  editor web completo (LIVE, sons, sequenciador, mixer, música, samples, kits, FM6, projetos, tema).
- Lê os dados do SLOOP 2.8 na primeira partida (só lê).
- **Ruim para nós:** tela só em inglês (o instalador tem EN/FR), nenhuma batida de fábrica ("tudo que você ouve, você
  toca"), kits pensados para gêneros gringos (tem DEMBOW, LATIN, AFRO; não tem nada de funk), banco de samples cheio.

Mapa do código:

| Pasta | O quê |
|---|---|
| `engine/` | o som: vozes, os 13 motores, bateria (`drum.c`, `drumkits.c`), efeitos, master |
| `seq/` | o sequenciador: padrões, passos, locks, condições, música |
| `app/` | telas (`ui.c`, `gfx.c`, `fonts.c`, `vis.c`), presets, projetos, saves, MIDI, protocolo do editor |
| `fw/` | entrada (`main.c` — a cola de tudo, ~5 mil linhas), linker, build, descompactador LZ4 |
| `hal/fm1/`, `core/` | camada de hardware (tela, painel, áudio, USB, flash, 2º núcleo) e libc mínima |
| `host/` | o gêmeo de PC |
| `web/` | página instaladora, formato do pacote, editor web |
| `tools/` | geradores: presets, kits, fontes, banco de samples, área do app |
| `tests/` | testes de PC |

Arquivos gerados — edite o gerador, não o `.c`: `engine/drumkits.c` (← `tools/mkdrumkits.py`),
`app/preset_data.c` (← `tools/mkpresets.py`), `app/fonts.c` (← `tools/mkfont*.py`), `assets/samples.bin`
(← `tools/mksamples.py`).

## BAILE 0.8 — a batida boa, mas muito limitado

- Repositório: `arrastao/baile-fm1`. Feito sobre o FM1 Open (SDK oficial, `libfm1_engine.a` fechada) fixado no
  commit `4c7496d`. GPL-3.0 com exceção de linking. Status estável (relato do usuário no aparelho em 13/11/2026).
- 3 kits: **Tamborzão**, **Voltmix**, **Beat Bolha**. 4 partes por kit, **1 compasso de 16 passos**, 130 BPM.
- Controles: PRESETS troca o kit (na virada do compasso), ALGORITHM escolhe a parte, teclas brancas ligam/desligam
  passos, SELECT = volume da parte, K1 saturação, K2 delay 1/4 sincronizado ao BPM, K3 BPM, K4 swing. Toca sozinho
  depois da abertura de 3 s; LEDs das teclas mostram os passos e o cursor.
- **Bom:** a batida (samples de verdade de funk, níveis casados), a cara (cores, arte, textos em pt-BR), a
  simplicidade de ligar e já sair tocando, o simulador web bonito, a honestidade do `STATUS.md`.
- **Limitado:** sem gravação, sem salvar (perde tudo ao desligar), sem sintetizador, 1 compasso só, OCT e botões de
  cima sem função, troca de kit não é precisa na amostra, Mandelão ficou de fora.
- **Direitos:** samples, WAVs, manifestos de nota e artes são do Mulú, cedidos só para o BAILE. Não são GPL.

## O que o BAILÃO pega de cada um

| De onde | O quê | Como |
|---|---|---|
| SLOOP 3 | tudo de motor, sequenciador, gravação, camadas, telas, instalador, editor, testes | é o fork |
| SLOOP 2.8 | o guia rápido em francês como modelo de texto | reescrever em pt-BR |
| BAILE | as 3 batidas (passos), nomes das partes, cores, "liga e toca", saturação + delay 1/4 no master, textos pt-BR | dados e ideias; código reescrito na pilha do SLOOP 3 |
| BAILE | samples e arte | **só com autorização escrita do Mulú** — sem ela, kits sintetizados e arte nova |
