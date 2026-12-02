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

/* D5 (dados próprios): o projeto e os sons do usuário do BAILÃO têm assinatura própria na flash (app/store.c):
 * "BLA1" no lugar do "GBP3" do projeto e "BLS1" no lugar do "GBP2" dos sons. Assim um projeto ou um banco de sons
 * do SLOOP 3 nunca é lido como se fosse do BAILÃO (os presets e kits de fábrica mudam), e a leitura única dos
 * projetos das betas 3.0–3.3.4 do SLOOP 3 sai (fw/main.c). Os endereços são os mesmos: instalar o BAILÃO por cima
 * do SLOOP 3 faz ele começar vazio, e o primeiro save escreve por cima do projeto do SLOOP 3 (o backup do
 * instalador guarda). O banco FM6, os kits SYN e os samples do usuário (USR1–4) continuam compartilhados. */
#ifndef BAILAO_DADOS_PROPRIOS
#define BAILAO_DADOS_PROPRIOS 1
#endif

/* A abertura e o estilo PAREDÃO do visualizador (app/vis.c): um paredão de som no lugar do barco do SLOOP. O código
 * do barco fica no arquivo, desligado. */
#ifndef BAILAO_PAREDAO
#define BAILAO_PAREDAO 1
#endif

/* A versão do BAILÃO (fw/main.c VERSION: o menu SISTEMA, o instalador, o editor) e a do SLOOP 3 de onde ele veio */
#define BAILAO_VERSAO "0.1"
#define BAILAO_BASE "3.4.4"

/* D11: a assinatura, embaixo do letreiro. "POR MULÚ E HECKINHO" (e a segunda linha vazia) só quando o Mulú topar;
 * até lá, a reserva, que dá o crédito sem falar por ele. */
#ifndef BAILAO_ASSINATURA
#define BAILAO_ASSINATURA "POR HECKINHO"
#define BAILAO_ASSINATURA_2 "DO BAILE DO MULÚ"           /* (a tela cabe ~22 letras nessa fonte) */
#endif
