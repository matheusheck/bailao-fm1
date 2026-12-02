/* SPDX-License-Identifier: GPL-3.0-only
 * BAILÃO: as escolhas do fork sobre o SLOOP 3, num lugar só (PLANO.md, seção 3). Cada chave diz a decisão e onde
 * ela age; o código do upstream fica intacto onde der, para o sync com o SLOOP 3 continuar fácil. */
#pragma once

/* D10 (abrir espaço): o BAILÃO não lê os dados do SLOOP 2.8 na partida — projeto, sons do usuário, favoritos, tema,
 * kits SYN, MIDI LEARN, banco FM6, menu e calibração (fw/main.c, mem_init). Sem as chamadas, o linker
 * (--gc-sections) descarta o que só elas usavam em app/sloopimport.c e app/usersnd.c; as tabelas do arpejador
 * (sloop_amode, sloop_arate) continuam, pois os presets usam. Num aparelho sem SLOOP 2.8 nada muda: as funções de
 * importação, sem dados, já deixavam tudo vazio. Os samples do usuário (USR1–4, na área do SLOOP 2.8) continuam. */
#ifndef BAILAO_IMPORTA_SLOOP28
#define BAILAO_IMPORTA_SLOOP28 0
#endif
