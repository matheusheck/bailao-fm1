#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# BAILÃO: os textos da tela em português, pela tabela ferramentas/textos_tela.tsv.
#
#   python3 ferramentas/textos.py mostrar [ARQUIVOS]   o que ainda está em inglês (palavras fora do vocabulário)
#   python3 ferramentas/textos.py aplicar [ARQUIVOS]   troca cada texto entre aspas que está na tabela (só no código)
#   python3 ferramentas/textos.py checar  [ARQUIVOS]   reprova (saída 1) texto que não cabe no campo para onde vai
#
# A tabela troca o texto INTEIRO entre aspas, nunca um pedaço, e nunca dentro de comentário. Aplicada aos arquivos do
# SLOOP 3 dá os do BAILÃO; aplicada a um patch do upstream, traduz o patch (fase 3, junto do traduzir.py). O gêmeo
# (host/twin.c) e o ui_shots (tests/ui_shots.c) passam pela mesma tabela, para o que eles esperam ver na tela bater.
import collections, re, sys

TABELA = "ferramentas/textos_tela.tsv"
ARQUIVOS_PADRAO = ["fw/main.c", "app/ui.c", "app/vis.c", "app/engdesc.c", "app/harmony.c", "app/preset_data.c",
                   "engine/drumkits.c", "host/twin.c", "tests/ui_shots.c"]
# o jargão que o produtor brasileiro usa (fica igual) e os nomes impressos nos botões do FM-1
JARGAO = set("""
FX LFO ENV ARP MIDI USB BPM KIT KITS PAD SAMPLE SWING DELAY DLY REV REVERB CHO CHORUS SOLO PAN QUANT LOOP STAB ROLL
FM FM6 DX7 SYN USR CPU CC CCS DB HZ GM TRS PLL LCD VU OK DJ MASTER MONO LEG UNI LP BP HP LPF FUZZ CRUSH PHASR FLANG
CHOR GATE STUT DRIVE BITS DEC SUS REL TRIM FADE AMP SYNC GLIDE GLMOD MIX FILT ALIAS WOBBL TAKE CAT FAV FAVS LEARN
INSERT SEL GLO HOME SAVE PLAY REC EDIT SEQ OCT SELECT ALGORITHM PRESETS KNOB MENU AUTO DIV SWG PROB ORD QNT TRANS
VLEAD BEND CLOCK EXT TAP ZOOM CRT CDP BI POL NORM DIST SLOOP FLASH IN OUT TOM DÓ DUCK TRI ST TRANSP MIN
BAILÃO PAREDÃO VERDE ÂMBAR CIANO VERMELHO PEDAL CONGA
HOUSE TRAP JAZZ DRILL LO FI PHONK TECHNO MINIMAL ELECTRO DISCO GARAGE AMAPIANO AFRO TRIBAL ARCADE GLITCH VINTAGE
BOOMBAP JUNGLE DUBSTEP DEMBOW SYNTHWV SYNTHWAVE INDUSTR INDUSTRIAL HYPER HYPERPOP CHIP CHIPTUNE BIT FUNK ACID HIP
HOP POP UK REGGAETON AFROBEAT D
PWM DSIN SPLS RSAW RTRI RTRP OSC OPS ALG FB CRSH DENS INT POS MDEC DCW SUB MELLO GOSPL ROCK TOPS CLARI ANLG LFSR
META SAW3 PLS3 PPT SST TRI3 SYNC3 SYNCP RING RING3 PIANO PERC BREAK SCRCH MODAL WRAM FREQ PATCH MLVL MRAT MEG VMOD
EXC MOD BLUES DIMHW DIMWH SUS4 ND RD SOFT SLOW CZ NZ BAIXA MÉDIA ALTA BARRAS DIGITAL TRIO PLS SP TRK PW
""".split())
# textos que não são tela (ou são de código desligado em app/bailao.h): ficam como estão
IGNORAR = {"0123456789ABCDEF", "TWIN_NOYIELD", "ONE PROJECT NOW: YOUR PROJECT ", "SLOOP 2.8 IMPORTED",
           "FM-1 SLOOP 3",                       # (o nome USB: o instalador e o editor acham o FM-1 por ele)
           "RESTART IN MIX/FX · ECHO · 3 MIN"}


def carregar_tabela():
    tabela = {}
    for numero, linha in enumerate(open(TABELA, encoding="utf-8"), 1):
        linha = linha.rstrip("\n")
        if not linha or linha.startswith("#"):
            continue
        partes = linha.split("\t")
        if len(partes) != 2 or not partes[0] or not partes[1]:
            sys.exit("%s:%d: esperado 'ingles<TAB>portugues'" % (TABELA, numero))
        if partes[0] in tabela:
            sys.exit("%s:%d: '%s' repetido" % (TABELA, numero, partes[0]))
        # os espaços das pontas vêm do inglês (editores apagam espaço no fim da linha: " BAR" vira " COMP", "KEY "
        # vira "TOM ", sempre)
        en = partes[0]
        tabela[en] = " " * (len(en) - len(en.lstrip(" "))) + partes[1].strip(" ") + " " * (len(en) - len(en.rstrip(" ")))
    return tabela


def textos_do_codigo(fonte):
    """Os textos entre aspas do código C (fora de comentário): (início, fim, conteúdo) — início/fim sem as aspas."""
    i, n, achados = 0, len(fonte), []
    while i < n:
        c = fonte[i]
        if fonte.startswith("//", i):
            fim = fonte.find("\n", i)
            i = n if fim < 0 else fim
        elif fonte.startswith("/*", i):
            fim = fonte.find("*/", i + 2)
            i = n if fim < 0 else fim + 2
        elif c == "'":
            i += 1
            while i < n and fonte[i] != "'":
                i += 2 if fonte[i] == "\\" else 1
            i += 1
        elif c == '"':
            j = i + 1
            while j < n and fonte[j] != '"':
                j += 2 if fonte[j] == "\\" else 1
            achados.append((i + 1, j, fonte[i + 1:j]))
            i = j + 1
        else:
            i += 1
    return achados


def e_texto_de_tela(s):
    return re.search(r"[A-ZÀ-Ú]{2,}", s) and not re.search(r"[a-z]{3,}", s) and "%" not in s


def aplicar(arquivos, tabela):
    total = 0
    for caminho in arquivos:
        fonte = open(caminho, encoding="utf-8").read()
        partes, ultimo, trocas = [], 0, 0
        for ini, fim, s in textos_do_codigo(fonte):
            if s in tabela:
                partes.append(fonte[ultimo:ini]); partes.append(tabela[s]); ultimo = fim; trocas += 1
        partes.append(fonte[ultimo:])
        if trocas:
            open(caminho, "w", encoding="utf-8").write("".join(partes))
        print("  %-22s %4d textos trocados" % (caminho, trocas))
        total += trocas
    print("aplicar: %d no total" % total)


def mostrar(arquivos, tabela):
    vocabulario = set(JARGAO)
    for pt in tabela.values():
        vocabulario.update(re.findall(r"[A-ZÀ-Ú]{2,}", pt))
    faltam, quantos, por_arquivo = collections.Counter(), 0, collections.Counter()
    for caminho in arquivos:
        if caminho in ("host/twin.c", "tests/ui_shots.c"):
            continue                                   # (o que eles esperam segue a tela; não contam como tela)
        for _, _, s in textos_do_codigo(open(caminho, encoding="utf-8").read()):
            if not e_texto_de_tela(s) or s in IGNORAR:
                continue
            quantos += 1
            for palavra in re.findall(r"[A-ZÀ-Ú][A-ZÀ-Ú']+", s):
                if palavra not in vocabulario:
                    faltam[palavra] += 1; por_arquivo[caminho] += 1
    print("TEXTOS DA TELA: %d textos; %d palavras fora do vocabulário (%d vezes)" % (
        quantos, len(faltam), sum(faltam.values())))
    print("  por arquivo: " + ", ".join("%s %d" % (a, n) for a, n in por_arquivo.most_common()))
    print("  " + " ".join("%s:%d" % (p, v) for p, v in faltam.most_common(80)))


# (campo, limite em bytes, o texto pode ter coisa colada depois?) — put_s copia sem limite: estouro é bug de memória
CAMPOS = {"title": 11, "status": 15, "sub": 39, "page_name": 31}


def argumentos(fonte, abre):
    """O texto entre o '(' em abre e o ')' que fecha."""
    nivel, j = 0, abre
    while j < len(fonte):
        if fonte[j] == "(":
            nivel += 1
        elif fonte[j] == ")":
            nivel -= 1
            if not nivel:
                return fonte[abre + 1:j]
        j += 1
    return ""


def checar(arquivos):
    erros = []
    for caminho in arquivos:
        if caminho in ("host/twin.c", "tests/ui_shots.c"):
            continue
        fonte = open(caminho, encoding="utf-8").read()
        linha_de = lambda pos: fonte.count("\n", 0, pos) + 1
        for m in re.finditer(r"\bput_s\(\s*v->(\w+)\s*,", fonte):
            campo = m.group(1)
            if campo not in CAMPOS:
                continue
            args = argumentos(fonte, m.start() + len("put_s"))
            for s in re.findall(r'"((?:\\.|[^"\\])*)"', args):
                limite = CAMPOS[campo] - (4 if s.endswith(" ") else 0)    # (algo colado depois: um número)
                if len(s.encode("utf-8")) > limite:
                    erros.append("%s:%d: v->%s ← \"%s\" tem %d bytes (máx. %d)" % (
                        caminho, linha_de(m.start()), campo, s, len(s.encode("utf-8")), limite))
        for m in re.finditer(r"\btile\(\s*v\s*,[^,]+,", fonte):
            args = argumentos(fonte, m.start() + len("tile"))
            primeiro = args.split(",", 2)[2] if args.count(",") >= 2 else ""
            for s in re.findall(r'"((?:\\.|[^"\\])*)"', primeiro.split(", T_")[0]):
                if len(s.encode("utf-8")) > 10:
                    erros.append("%s:%d: ladrilho \"%s\" tem %d bytes (máx. 10)" % (caminho, linha_de(m.start()), s, len(s.encode("utf-8"))))
        for m in re.finditer(r"\bknob\(\s*v\s*,[^,]+,\s*\"((?:\\.|[^\"\\])*)\"\s*,\s*\"((?:\\.|[^\"\\])*)\"", fonte):
            rotulo, valor = m.group(1), m.group(2)
            if len(rotulo) > 16:                       # (num knob a tela espreme ~8; as linhas do menu têm mais espaço)
                erros.append("%s:%d: rótulo de knob \"%s\" tem %d letras (máx. 16)" % (caminho, linha_de(m.start()), rotulo, len(rotulo)))
            if len(valor.encode("utf-8")) > 9:
                erros.append("%s:%d: valor de knob \"%s\" tem %d bytes (máx. 9)" % (caminho, linha_de(m.start()), valor, len(valor.encode("utf-8"))))
    for e in erros:
        print("  " + e)
    print("checar: %d problema(s)" % len(erros))
    return 1 if erros else 0


def principal():
    if len(sys.argv) < 2 or sys.argv[1] not in ("mostrar", "aplicar", "checar"):
        sys.exit("uso: python3 ferramentas/textos.py mostrar|aplicar|checar [ARQUIVOS]")
    arquivos = sys.argv[2:] or ARQUIVOS_PADRAO
    if sys.argv[1] == "checar":
        sys.exit(checar(arquivos))
    tabela = carregar_tabela()
    (aplicar if sys.argv[1] == "aplicar" else mostrar)(arquivos, tabela)


if __name__ == "__main__":
    principal()
