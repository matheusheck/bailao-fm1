/* SPDX-License-Identifier: GPL-3.0-only
 * BAILÃO: a tela BAILE da bateria (baile.h). Escrito para este projeto, na estética do BAILE (arrastao/baile-fm1,
 * app/screen.c: as cores, o lugar das coisas), sem nada da arte dele. */
#include "baile.h"
#include "gfx.h"
#include "../engine/drum.h"

typedef struct {
    const char *nome;               /* o título */
    uint16_t cor, relevo;           /* o fundo da tela; o relevo do título */
    uint8_t parte[4];               /* os pads das 4 linhas, de cima para baixo */
    const char *rotulo[4];          /* o nome de cada linha */
    const char *curto[4];           /* o mesmo, até 6 letras (a grade, o knob SOM) */
} kit_baile;

/* as cores do BAILE (app/screen.c dele: 0xFF00, 0x601F, 0x07FF) e os pads de cada parte (o papel fixo dos pads:
 * 0 bumbo, 2 caixa, 4 chimbal, 7 aro, 8 caixa 2, 9 tom grave) */
static const kit_baile KITS[BAILE_NKITS] = {
    { "TAMBORZÃO", 0xFF00, RGB(150, 40, 80), { 0, 2, 7, 9 },
      { "BUMBO", "ATAQUE", "CONGA SLAP", "CONGA GRAVE" }, { "BUMBO", "ATAQUE", "SLAP", "CONGA" } },
    { "VOLTMIX", 0x601F, RGB(255, 210, 78), { 0, 2, 4, 7 },
      { "BUMBO", "CAIXA", "CHIMBAL", "ARO" }, { "BUMBO", "CAIXA", "CHIMB", "ARO" } },
    { "BOLHA", 0x07FF, RGB(40, 60, 140), { 0, 2, 8, 4 },
      { "BUMBO", "CAIXA", "BRILHANTE", "RITMADA" }, { "BUMBO", "CAIXA", "BRILHO", "RITMO" } },
};

int baile_kit_de(int kit) { return kit >= GB_KIT_BAILAO && kit < GB_KIT_BAILAO + BAILE_NKITS ? kit - GB_KIT_BAILAO + 1 : 0; }

const char *baile_nome_pad(int b, int pad)
{
    if (b < 1 || b > BAILE_NKITS) return 0;
    for (int r = 0; r < 4; r++) if (KITS[b - 1].parte[r] == pad) return KITS[b - 1].curto[r];
    return 0;
}

/* ---------------------------------------------------------------- o desenho */
#define PRETO RGB(0, 0, 0)
#define BRANCO RGB(255, 255, 255)
#define CIANO 0x07FF                                  /* o destaque do BAILE */
#define CREME RGB(255, 247, 230)                      /* 0xFFBC do BAILE: o passo ligado das outras linhas */
#define APAGADO RGB(33, 36, 33)                       /* 0x2124 do BAILE: o passo vazio */
#define ESCURO RGB(40, 18, 28)
#define ROSA RGB(242, 98, 152)

static void linha_grossa(int x0, int y0, int x1, int y1, int g, uint16_t c)   /* (gfx_line: as pontas em 1/16 px) */
{
    for (int d = -g; d <= g; d++) { gfx_line(x0 * 16 + d * 8, y0 * 16, x1 * 16 + d * 8, y1 * 16, c); gfx_line(x0 * 16, y0 * 16 + d * 8, x1 * 16, y1 * 16 + d * 8, c); }
}
/* o ícone de cada kit, num quadrado de 36 px a partir de (x, y) */
static void icone(int b, int x, int y)
{
    if (!gfx_visible(x - 2, y - 2, 42, 42)) return;
    if (b == 1) {                                     /* o tambor: o corpo, o couro, as baquetas */
        linha_grossa(x + 8, y + 2, x + 20, y + 14, 2, ESCURO); linha_grossa(x + 30, y + 1, x + 22, y + 14, 2, ESCURO);
        gfx_rfill(x + 2, y + 14, 32, 22, 6, ESCURO);
        gfx_rfill(x + 4, y + 16, 28, 18, 5, RGB(232, 88, 96));
        gfx_rfill(x + 2, y + 11, 32, 10, 5, ESCURO);
        gfx_rfill(x + 4, y + 12, 28, 7, 4, CREME);
        for (int i = 0; i < 4; i++) gfx_fill(x + 7 + i * 7, y + 22, 2, 10, ESCURO);
    } else if (b == 2) {                              /* o raio */
        static const int8_t P[5][2] = { { 26, 0 }, { 10, 20 }, { 20, 20 }, { 8, 36 }, { 30, 13 } };
        for (int i = 0; i < 3; i++) linha_grossa(x + P[i][0] + 1, y + P[i][1] + 1, x + P[i + 1][0] + 1, y + P[i + 1][1] + 1, 3, ESCURO);
        for (int i = 0; i < 3; i++) linha_grossa(x + P[i][0], y + P[i][1], x + P[i + 1][0], y + P[i + 1][1], 2, RGB(255, 226, 60));
    } else {                                          /* as bolhas */
        static const int8_t B[3][3] = { { 15, 22, 12 }, { 31, 9, 7 }, { 33, 29, 4 } };
        for (int i = 0; i < 3; i++) {
            gfx_disc(x + B[i][0], y + B[i][1], B[i][2] + 2, ESCURO);
            gfx_disc(x + B[i][0], y + B[i][1], B[i][2], RGB(150, 205, 255));
            gfx_disc(x + B[i][0] - B[i][2] / 3, y + B[i][1] - B[i][2] / 3, B[i][2] / 3 + 1, BRANCO);
        }
        gfx_disc(x + 19, y + 26, 3, ROSA);
    }
}
/* o título: o rosto rosa, o contorno escuro e o relevo, cabendo em w px (as letras se apertam) */
static void titulo(const kit_baile *k, int x, int y, int w)
{
    if (!gfx_visible(0, y - 4, GFX_W, 40)) return;
    int c = 100;
    for (; c > 60; c -= 5) { gfx_condense(c); if (gfx_text_w(&font_l, k->nome) <= w - 6) break; }
    gfx_condense(c);
    for (int d = 3; d >= 0; d--)
        for (int i = 0; i < 4; i++) gfx_text(&font_l, x + d + (i == 0) - (i == 1), y + d + (i == 2) - (i == 3), k->nome, ESCURO);
    for (int d = 3; d >= 1; d--) gfx_text(&font_l, x + d, y + d, k->nome, k->relevo);
    gfx_text(&font_l, x, y, k->nome, ROSA);
    gfx_condense(100);
}
static void texto_apertado(const gfx_font *f, int x, int y, int w, const char *s, uint16_t c, int centro)
{
    int p = 100;
    for (; p > 60; p -= 5) { gfx_condense(p); if (gfx_text_w(f, s) <= w) break; }
    gfx_condense(p);
    if (centro) gfx_text_c(f, x + w / 2, y, s, c); else gfx_text(f, x, y, s, c);
    gfx_condense(100);
}
static void numero(char *b, const char *antes, int n, const char *depois)
{
    while (*antes) *b++ = *antes++;
    char d[6]; int k = 0; if (n < 0) n = 0; do { d[k++] = (char)('0' + n % 10); n /= 10; } while (n && k < 5);
    while (k) *b++ = d[--k];
    while (*depois) *b++ = *depois++;
    *b = 0;
}

void baile_desenhar(const ui_view *v)
{
    if (v->baile_kit < 1 || v->baile_kit > BAILE_NKITS) return;
    const kit_baile *k = &KITS[v->baile_kit - 1];
    gfx_fill(0, 0, GFX_W, GFX_H, k->cor);
    icone(v->baile_kit, 6, 8);
    titulo(k, 48, 13, 188);
    for (int r = 0; r < 4; r++) {                     /* as 4 partes: a escolhida numa faixa preta */
        int y = 60 + r * 24, pad = k->parte[r], sel = pad == (v->drum_sel & 15);
        if (!gfx_visible(0, y - 5, GFX_W, 24)) continue;
        if (sel) { gfx_fill(3, y - 4, 234, 22, PRETO); gfx_text(&font_s, 6, y, ">", CIANO); }
        texto_apertado(&font_s, 16, y, 84, k->rotulo[r], sel ? BRANCO : PRETO, 0);
        for (int i = 0; i < 16; i++) {
            int x = 104 + i * 8, on = (v->drum_row[pad] >> i) & 1;
            gfx_fill(x, y, 6, 12, on ? (sel ? CIANO : CREME) : APAGADO);
            if (sel && i == v->drum_cur) gfx_rframe(x - 1, y - 1, 8, 14, 1, 1, BRANCO);
            if (i == v->drum_at) gfx_fill(x, y + 14, 6, 2, sel ? BRANCO : PRETO);   /* o cursor que toca */
        }
    }
    char b[24];
    if (gfx_visible(0, 156, GFX_W, 18)) {             /* PASSOS · TOCANDO · BPM */
        numero(b, "", v->baile_passos ? v->baile_passos : 16, " PASSOS"); texto_apertado(&font_s, 4, 158, 74, b, PRETO, 0);
        texto_apertado(&font_s, 84, 158, 72, v->playing ? "TOCANDO" : "PARADO", PRETO, 1);
        numero(b, "", v->bpm, " BPM");
        { int p = 100; for (; p > 60; p -= 5) { gfx_condense(p); if (gfx_text_w(&font_s, b) <= 72) break; } gfx_condense(p); gfx_text_r(&font_s, 236, 158, b, PRETO); gfx_condense(100); }
    }
    if (gfx_visible(0, 178, GFX_W, 38))               /* os 4 knobs, em caixas pretas: o nome em ciano, o valor em branco */
        for (int i = 0; i < 4; i++) {
            const ui_knob *kn = &v->knob[i];
            int x = 3 + i * 59;
            gfx_fill(x, 178, 56, 36, PRETO);
            if (!kn->label) continue;
            texto_apertado(&font_s, x + 3, 181, 50, kn->label, CIANO, 1);
            texto_apertado(&font_s, x + 3, 197, 50, kn->value, kn->hot ? CIANO : BRANCO, 1);
        }
    if (gfx_visible(0, 218, GFX_W, 22)) {             /* a legenda das teclas, como a do BAILE */
        static const char *const L[4] = { "PRETAS", "SOM", "BRANCAS", "PASSOS" };
        for (int i = 0; i < 4; i++) {
            int x = 3 + i * 59, claro = !(i & 1);
            gfx_fill(x, 219, 56, 19, claro ? CIANO : PRETO);
            texto_apertado(&font_s, x + 2, 222, 52, L[i], claro ? PRETO : BRANCO, 1);
        }
    }
}
