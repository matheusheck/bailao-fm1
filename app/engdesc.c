/* SPDX-License-Identifier: GPL-3.0-only
 * The engines as the player sees them (engdesc.h), written by tools/mkengdesc.py from SLOOP 2.8.5's facts
 * (docs/sloop/facts.json): its labels and choices. */
#include "engdesc.h"

static const char *const L0[5] = { "SERRA", "QUAD", "TRI", "SEN", "PWM" };
static const char *const L1[46] = { "ACÚSTICO", "FUNDO", "SECO", "BRILHANTE", "POEIRA", "808", "909", "606", "80S", "VINTAGE", "TRAP", "DRILL", "BOOMBAP", "LO-FI", "PHONK", "HOUSE", "D.HOUSE", "TECHNO", "MINIMAL", "ELECTRO", "DISCO", "GARAGE", "JUNGLE", "DUBSTEP", "DEMBOW", "AMAPIANO", "AFRO", "LATINO", "TRIBAL", "SYNTHWV", "CHIP", "ARCADE", "GLITCH", "INDUSTR", "HYPER", "AMBIENTE", "JAZZ", "USR1", "USR2", "USR3", "USR4", "USR3+4", "SYN1", "SYN2", "SYN3", "SYN4" };
static const char *const L2[8] = { "1", "2", "3", "4", "5", "6", "7", "8" };
static const char *const L3[15] = { ".5", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "14", "16" };
static const char *const L4[5] = { "4BIT", "4B/2", "8BIT", "1BIT", "PASSO" };
static const char *const L5[5] = { "PULSO", "TRI", "SERRA", "RUÍDO", "WRAM" };
static const char *const L6[4] = { "DESL", "OCT", "MAIOR", "MENOR" };
static const char *const L7[8] = { "SERRA", "QUAD", "PULSO", "DSIN", "SPLS", "RSAW", "RTRI", "RTRP" };
static const char *const L8[9] = { "-", "SERRA", "QUAD", "PULSO", "DSIN", "SPLS", "RSAW", "RTRI", "RTRP" };
static const char *const L9[2] = { "MIX", "RING" };
static const char *const L10[16] = { "FLAUTA", "MELLO", "OCO", "MACIO", "3BAR", "BLUES", "GOSPL", "ROCK", "TOPS", "CLARI", "PALHETA", "CORDAS", "CAPELA", "BRILHO", "GRAVE", "CHEIO" };
static const char *const L11[7] = { "DESL", "2ND", "3RD", "2SOFT", "3SOFT", "2SLOW", "3SLOW" };
static const char *const L12[3] = { "DESL", "LENTO", "RÁPIDO" };
static const char *const L13[4] = { "ANLG", "POEIRA", "LFSR", "META" };
static const char *const L14[16] = { "SAW3", "PLS3", "PPT", "SST", "TRI3", "S&T", "P&S", "P+N", "RUÍDO", "SYNC", "SYNCP", "SYNC3", "RING", "RING3", "R+S", "R+SP" };
static const char *const L15[4] = { "LP", "BP", "HP", "REJ" };
static const char *const L16[4] = { "MODAL", "CORDAS", "MEMBR", "SIMP" };
static const char *const L17[33] = { "PADR", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32" };
static const char *const L18[35] = { "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B12", "B13", "B14", "B15", "B16", "B17", "B18", "B19", "B20", "B21", "B22", "B23", "B24", "B25", "B26", "B27" };
static const char *const L19[12] = { "PIANO", "GRAVE", "VIBRA", "METAIS", "CORDAS", "FLAUTA", "SCRCH", "PERC", "USR1", "USR2", "USR3", "USR4" };
static const char *const L20[2] = { "DESL", "LIG" };
static const char *const L21[5] = { "BREAK", "USR1", "USR2", "USR3", "USR4" };
static const char *const L22[5] = { "4", "8", "16", "32", "AUTO" };
static const char *const L23[3] = { "UMA", "GATE", "LOOP" };
const edesc gb_edesc[ENG_N] = {
    [ENG_VA] = { "ANALÓG", { "OSC", "FILT" }, { { "ONDA", PF_LIST, 5, L0 }, { "DESAF", PF_CENT, 0, 0 }, { "MIX", PF_PCT, 0, 0 }, { "RUÍDO", PF_PCT, 0, 0 }, { "CORTE", PF_CUT, 0, 0 }, { "RESS", PF_PCT, 0, 0 }, { "SAT", PF_PCT, 0, 0 }, { "SEGUE", PF_PCT, 0, 0 } }, 4, 5 },
    [ENG_DRUM] = { "BATERIA", { "KIT", "SONS" }, { { "KIT", PF_LIST, 46, L1 }, { "AFINA", PF_SEMI, 0, 0 }, { "DEC", PF_NUM, 0, 0 }, { "DRIVE", PF_PCT, 0, 0 }, { "", PF_NUM, 0, 0 }, { "", PF_NUM, 0, 0 }, { "", PF_NUM, 0, 0 }, { "", PF_NUM, 0, 0 } }, -1, -1 },
    [ENG_FM] = { "DIGITAL", { "OPS", "MOD" }, { { "ALG", PF_LIST, 8, L2 }, { "R2", PF_LIST, 15, L3 }, { "R3", PF_LIST, 15, L3 }, { "R4", PF_LIST, 15, L3 }, { "ÍND", PF_PCT, 0, 0 }, { "MDEC", PF_TIME, 0, 0 }, { "FB", PF_PCT, 0, 0 }, { "", PF_NUM, 0, 0 } }, -1, -1 },
    [ENG_LOFI] = { "LOFI", { "CHIP", "MOV" }, { { "CHIP", PF_LIST, 5, L4 }, { "ONDA", PF_LIST, 5, L5 }, { "CICLO", PF_NUM, 0, 0 }, { "CRSH", PF_PCT, 0, 0 }, { "VARR", PF_PCT, 0, 0 }, { "VIBR", PF_PCT, 0, 0 }, { "ARP", PF_LIST, 4, L6 }, { "TIMBRE", PF_PCT, 0, 0 } }, 7, -1 },
    [ENG_PD] = { "FASE", { "FASE", "LINHA" }, { { "ONDA", PF_LIST, 8, L7 }, { "ONDA2", PF_LIST, 9, L8 }, { "DCW", PF_PCT, 0, 0 }, { "ENV", PF_PCT, 0, 0 }, { "DESAF", PF_CENT, 0, 0 }, { "LINHA", PF_LIST, 2, L9 }, { "SUB", PF_PCT, 0, 0 }, { "", PF_NUM, 0, 0 } }, -1, -1 },
    [ENG_WHEEL] = { "RODA", { "BARRAS", "TIMBRE" }, { { "REGIST", PF_LIST, 16, L10 }, { "SUB", PF_NUM, 0, 0 }, { "CORPO", PF_NUM, 0, 0 }, { "TOPO", PF_NUM, 0, 0 }, { "PERC", PF_LIST, 7, L11 }, { "CLIQUE", PF_PCT, 0, 0 }, { "SAT", PF_PCT, 0, 0 }, { "ROTOR", PF_LIST, 3, L12 } }, -1, -1 },
    [ENG_NOISE] = { "RUÍDO", { "FONTE", "MOVER" }, { { "MODO", PF_LIST, 4, L13 }, { "COR", PF_PCT, 0, 0 }, { "FREQ", PF_CUT, 0, 0 }, { "RESS", PF_PCT, 0, 0 }, { "TRK", PF_PCT, 0, 0 }, { "DENS", PF_PCT, 0, 0 }, { "DERIVA", PF_PCT, 0, 0 }, { "CRSH", PF_PCT, 0, 0 } }, 2, 3 },
    [ENG_VOICE] = { "VOZ", { "VOGAL", "TIMBRE" }, { { "VOGAL", PF_NUM, 0, 0 }, { "VOGAL2", PF_NUM, 0, 0 }, { "FALA", PF_TIME, 0, 0 }, { "DESLOCA", PF_SEMI, 0, 0 }, { "ZUMB", PF_PCT, 0, 0 }, { "SOPRO", PF_PCT, 0, 0 }, { "Q", PF_PCT, 0, 0 }, { "ALEAT", PF_PCT, 0, 0 } }, -1, 6 },
    [ENG_TRIO] = { "TRIO", { "OSC", "TIMBRE" }, { { "ONDA", PF_LIST, 16, L14 }, { "INT2", PF_SEMI, 0, 0 }, { "INT3", PF_SEMI, 0, 0 }, { "DESAF", PF_CENT, 0, 0 }, { "MODO", PF_LIST, 4, L15 }, { "CORTE", PF_CUT, 0, 0 }, { "RESS", PF_PCT, 0, 0 }, { "PW", PF_PCT, 0, 0 } }, 5, 6 },
    [ENG_PHYS] = { "FÍSICO", { "CORPO", "EXCIT" }, { { "MODELO", PF_LIST, 4, L16 }, { "ESTRUT", PF_PCT, 0, 0 }, { "BRILHO", PF_PCT, 0, 0 }, { "AMORT", PF_PCT, 0, 0 }, { "POS", PF_PCT, 0, 0 }, { "ACENTO", PF_PCT, 0, 0 }, { "ARCO", PF_PCT, 0, 0 }, { "EXC", PF_PCT, 0, 0 } }, 2, -1 },
    [ENG_FM6] = { "FM6", { "OPS", "PATCH" }, { { "ALG", PF_LIST, 33, L17 }, { "FB", PF_NUM, 0, 0 }, { "MLVL", PF_BI, 0, 0 }, { "MRAT", PF_NUM, 0, 0 }, { "MEG", PF_BI, 0, 0 }, { "VMOD", PF_NUM, 0, 0 }, { "DESAF", PF_PCT, 0, 0 }, { "ALT", PF_LIST, 35, L18 } }, -1, -1 },
    [ENG_SAMPLE] = { "SAMPLE", { "CONJ", "TIMBRE" }, { { "CONJ", PF_LIST, 12, L19 }, { "AFINA", PF_SEMI, 0, 0 }, { "BITS", PF_NUM, 0, 0 }, { "LOOP", PF_LIST, 2, L20 }, { "CORTE", PF_NUM, 0, 0 }, { "", PF_NUM, 0, 0 }, { "SAT", PF_PCT, 0, 0 }, { "", PF_NUM, 0, 0 } }, 4, -1 },
    [ENG_GRAIN] = { "GRÃO", { "GRÃOS", "ESPAL" }, { { "FONTE", PF_LIST, 12, L19 }, { "POS", PF_PCT, 0, 0 }, { "TAM", PF_PCT, 0, 0 }, { "DENS", PF_PCT, 0, 0 }, { "ALT", PF_SEMI, 0, 0 }, { "ABERT", PF_PCT, 0, 0 }, { "ALEAT", PF_PCT, 0, 0 }, { "TIMBRE", PF_PCT, 0, 0 } }, 7, -1 },
    [ENG_SLICE] = { "FATIA", { "CORTE", "PLAY" }, { { "FONTE", PF_LIST, 5, L21 }, { "DIV", PF_LIST, 5, L22 }, { "INÍC", PF_NUM, 0, 0 }, { "ALT", PF_SEMI, 0, 0 }, { "MODO", PF_LIST, 3, L23 }, { "REV", PF_LIST, 2, L20 }, { "QUEDA", PF_NUM, 0, 0 }, { "TIMBRE", PF_NUM, 0, 0 } }, 7, -1 },
};
