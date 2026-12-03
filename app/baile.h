/* SPDX-License-Identifier: GPL-3.0-only
 * BAILÃO: a tela BAILE da bateria (PLANO, D12). Com um kit do BAILE na trilha 5 (TAMBORZÃO, VOLTMIX, BOLHA:
 * ferramentas/kits_bailao.json), a grade da bateria é desenhada como a tela do BAILE: o fundo inteiro na cor do kit,
 * o nome dele no alto com um ícone, as 4 partes com os 16 passos, PASSOS · TOCANDO · BPM, os 4 knobs em caixas e a
 * legenda das teclas. Os controles são os da grade do SLOOP 3 (fw/main.c): nada muda no que as teclas fazem.
 * Os ícones e títulos são desenhados aqui, em código: nada da arte do BAILE (que é do Mulú). */
#pragma once
#include <stdint.h>
#include "ui.h"

#define BAILE_NKITS 3
/* o kit da trilha (o número do motor de bateria) na tela BAILE: 1..BAILE_NKITS, ou 0 se não é um kit do BAILE */
int baile_kit_de(int kit);
/* o nome curto (até 6 letras) do pad neste kit do BAILE (b: 1..BAILE_NKITS), ou 0 para o nome de sempre */
const char *baile_nome_pad(int b, int pad);
/* a tela BAILE, no azulejo (gfx.h), com a vista da grade (UI_DRUMS) e v->baile_kit */
void baile_desenhar(const ui_view *v);
