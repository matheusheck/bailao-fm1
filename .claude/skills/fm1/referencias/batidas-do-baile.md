# As batidas e as cores do BAILE, decodificadas

Fonte: `arrastao/baile-fm1`, `app/baile_assets.inc` (`factory_steps`), `app/baile.c` (nomes das partes),
`app/screen.c` e `docs/baile.css` (cores). As batidas abaixo são **dados** (quais passos tocam): podem vir para o
BAILÃO com crédito. Os samples que tocam esses passos **não** podem sem autorização do Mulú.

## Como ler

`factory_steps[kit][parte]` é uma máscara de 16 bits: o bit `n` ligado = passo `n+1` toca. Um compasso, 16
semicolcheias, **130 BPM**, velocidade 100 em todos os golpes. `x` = toca, `.` = silêncio.

## Tamborzão (`{0x441, 0x1111, 0x48, 0x5000}`)

```
passo         1 . . . 5 . . . 9 . . . 13. . .
BUMBO         x . . . . . x . . . x . . . . .     0x441   → 1, 7, 11
ATAQUE        x . . . x . . . x . . . x . . .     0x1111  → 1, 5, 9, 13
CONGA SLAP    . . . x . . x . . . . . . . . .     0x48    → 4, 7
CONGA GRAVE   . . . . . . . . . . . . x . x .     0x5000  → 13, 15
```

Origem dos sons (só para guiar a síntese): bumbo e "atak" de uma Roland R-8, conga slap e conga grave da R-8
(Factory-54/55). No mapa GM do BAILE: bumbo 36, slap 37, ataque 38, grave 41.

## Voltmix (`{0x449, 0x1010, 0x5555, 0xc007}`)

```
passo         1 . . . 5 . . . 9 . . . 13. . .
BUMBO         x . . x . . x . . . x . . . . .     0x449   → 1, 4, 7, 11
CAIXA         . . . . x . . . . . . . x . . .     0x1010  → 5, 13
CHIMBAL       x . x . x . x . x . x . x . x .     0x5555  → colcheias
ARO           x x x . . . . . . . . . . . x x     0xc007  → 1, 2, 3, 15, 16
```

Origem: recortes de um loop "voltloop" (bumbo, caixa, kick usado como aro) e o chimbal fechado da TR-808.

## Beat Bolha (`{0x8101, 0x3448, 0x1448, 0x1111}`)

```
passo         1 . . . 5 . . . 9 . . . 13. . .
BUMBO         x . . . . . . . x . . . . . . x     0x8101  → 1, 9, 16
CAIXA         . . . x . . x . . . x . x x . .     0x3448  → 4, 7, 11, 13, 14
BRILHANTE     . . . x . . x . . . x . x . . .     0x1448  → 4, 7, 11, 13 (edição aprovada pelo autor)
RITMADA       x . . . x . . . x . . . x . . .     0x1111  → 1, 5, 9, 13
```

## Como encaixar nos 16 pads do SLOOP 3

O SLOOP 3 tem 16 pads com papel fixo (`PAD[]` em `fw/main.c`): 1 KICK, 2 KICK2, 3 SNARE, 4 CLAP, 5 HAT, 6 OPEN,
7 PEDAL, 8 RIM, 9 SNR 2, 10 TOM L, 11 TOM H, 12 CRASH, 13 RIDE, 14 SHAKE, 15 CONGA, 16 BELL. **Mantenha o papel
fixo entre kits** (pad 1 é sempre o bumbo, pad 3 sempre a caixa…): assim uma batida troca de kit sem virar bagunça.

| Kit | Parte do BAILE | Pad no BAILÃO |
|---|---|---|
| Tamborzão | BUMBO | 1 (BUMBO) |
| Tamborzão | ATAQUE | 3 (CAIXA — no kit Tamborzão o nome do pad vira ATAQUE) |
| Tamborzão | CONGA SLAP | 8 (ARO — nome no kit: SLAP) |
| Tamborzão | CONGA GRAVE | 10 (TOM GRAVE — nome no kit: CONGA) |
| Voltmix | BUMBO, CAIXA, CHIMBAL, ARO | 1, 3, 5, 8 |
| Beat Bolha | BUMBO, CAIXA, BRILHANTE, RITMADA | 1, 3, 9 (CAIXA 2), 5 (CHIMBAL) |

## As cores

Cores da tela do BAILE (RGB565 → hex):

| RGB565 | Hex | Uso no BAILE |
|---|---|---|
| `0xFF00` | `#FFE300` | faixa do Tamborzão (amarelo) |
| `0x601F` | `#6300FF` | faixa do Voltmix (violeta) |
| `0x07FF` | `#00FFFF` | faixa do Bolha, cursor `>`, passo da parte escolhida, SAT/DLY (ciano) |
| `0xFFBC` | `#FFF7E6` | passo ligado das outras partes (creme) |
| `0x2124` | `#212421` | passo vazio |
| `0x0000` / `0xFFFF` | preto / branco | texto |

Cores do site/simulador (`docs/baile.css`):

| Hex | Uso |
|---|---|
| `#171410` | fundo (marrom quase preto) |
| `#EF7A3C`, `#FFAD32` → `#E86910` | corpo laranja do FM-1 |
| `#F6E1D3` | creme do texto |
| `#FFB65A` | botão/tecla acesa |
| `#98D46D` | PLAY aceso |
| `#FF3B30` | REC |
| `#FFD24E` com sombra `#FF4E89` | título "BAILE" (amarelo com sombra rosa) |
| `#00EDF0` | foco |

O tema BAILÃO proposto (fundo, trilhas e knobs) está em `PLANO.md`, seção "Cara".
