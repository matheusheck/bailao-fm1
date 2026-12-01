#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# BAILÃO: traduz os identificadores do código herdado do SLOOP 3 pelo dicionário (ferramentas/dicionario.tsv).
#
#   python3 ferramentas/traduzir.py mostrar [ARQUIVOS_OU_PASTAS...]
#
# Fase 0: só MOSTRA o que faria (nenhum arquivo é alterado): cobertura do dicionário, colisões, nomes que viram
# palavra reservada do C, os pedaços que ainda faltam traduzir e exemplos. "aplicar" (nos arquivos) e "patch" (num
# patch do upstream, antes do git am) chegam na fase 3, usando a mesma função traduzir().
# Só C (.c, .h) por enquanto; Python e JS (camelCase) também na fase 3. Comentários e textos entre aspas nunca são
# tocados: eles são traduzidos à mão.
import collections, os, re, sys

PASTAS_PADRAO = ["app", "engine", "seq", "core", "fw", "hal", "host", "tests"]

# o que é do C, da libc, do compilador ou do pré-processador: nunca se traduz
EXTERNOS = set("""
auto break case char const continue default do double else enum extern float for goto if inline int long register
restrict return short signed sizeof static struct switch typedef union unsigned void volatile while _Bool
_Static_assert bool true false NULL define include ifdef ifndef endif elif pragma once defined undef error warning
line uint8_t int8_t uint16_t int16_t uint32_t int32_t uint64_t int64_t uintptr_t intptr_t size_t ptrdiff_t
memset memcpy memmove memcmp strlen strcmp strncmp strcpy strncpy strcat strchr strrchr strstr printf fprintf
sprintf snprintf vsnprintf puts putchar fputs fopen fclose fread fwrite fseek ftell fflush malloc calloc realloc
free exit abort atoi atof strtol strtoul qsort sinf cosf tanf expf logf log10f powf sqrtf fabsf floorf ceilf roundf
fmodf tanhf atan2f atanf exp2f log2f lrintf truncf sin cos tan exp log log10 pow sqrt fabs floor ceil round fmod tanh
atan2 rand srand clock getenv stdin stdout stderr FILE va_list va_start va_end va_arg assert offsetof INT_MAX
INT_MIN UINT32_MAX INT32_MAX INT16_MAX INT16_MIN UINT16_MAX UINT8_MAX FLT_MAX M_PI attribute section used aligned
always_inline minsize weak noinline packed unused noreturn format fallthrough asm main argc argv
""".split())
PREFIXOS_EXTERNOS = ("__", "pthread_", "ASAN_", "UBSAN_", "SIG", "PROT_", "MAP_", "REG_")
RESERVADAS_C = {p for p in EXTERNOS if p.islower() and len(p) > 1} - {"main", "argc", "argv"}


def carregar_dicionario(caminho):
    pedacos, inteiros, manter = {}, {}, set()
    for numero, linha in enumerate(open(caminho, encoding="utf-8"), 1):
        linha = linha.rstrip("\n")
        if not linha.strip() or linha.lstrip().startswith("#"):
            continue
        if linha.startswith("!"):
            manter.add(linha[1:].strip().lower())
            continue
        partes = linha.split("\t")
        if len(partes) != 2 or not partes[0] or not partes[1]:
            sys.exit("%s:%d: esperado 'ingles<TAB>portugues'" % (caminho, numero))
        ingles, portugues = partes[0].strip(), partes[1].strip()
        if not re.fullmatch(r"[a-z0-9_]+", portugues):
            sys.exit("%s:%d: '%s' — português sem acento, sem ç, minúsculo" % (caminho, numero, portugues))
        if ingles.startswith("="):
            inteiros[ingles[1:]] = portugues
        else:
            pedacos[ingles.lower()] = portugues
    return pedacos, inteiros, manter


def registradores(pastas):
    """Macros que são registradores do chip (#define NOME REG32(...)): ficam como estão, são nomes do hardware."""
    nomes = set()
    for caminho in arquivos(pastas):
        for nome in re.findall(r"^\s*#\s*define\s+(\w+)\s+(?:REG(?:8|16|32)\b|\(\*\s*\(\s*volatile)",
                               open(caminho, encoding="utf-8", errors="replace").read(), re.M):
            nomes.add(nome)
    return nomes


def arquivos(alvos):
    for alvo in alvos:
        if os.path.isfile(alvo):
            yield alvo
        for raiz, _, nomes in os.walk(alvo):
            for nome in sorted(nomes):
                if nome.endswith((".c", ".h")):
                    yield os.path.join(raiz, nome)


def codigo_sem_comentarios(texto):
    """O código C sem comentários nem textos entre aspas (onde nada é traduzido)."""
    return re.sub(r"//[^\n]*|/\*.*?\*/|\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'", " ", texto, flags=re.S)


def traduzir_pedaco(pedaco, pedacos, manter):
    achado = re.fullmatch(r"([A-Za-z]+)(\d*)", pedaco)
    if not achado:
        return pedaco
    letras, digitos = achado.groups()
    chave = letras.lower()
    if chave in manter or chave not in pedacos:
        return pedaco
    novo = pedacos[chave]
    if letras.isupper() and len(letras) > 1:
        novo = novo.upper()
    elif letras[0].isupper():
        novo = novo[0].upper() + novo[1:]
    return novo + digitos


def externo(identificador, regs):
    return identificador in EXTERNOS or identificador in regs or identificador.startswith(PREFIXOS_EXTERNOS)


def traduzir(identificador, dicionario, regs):
    pedacos, inteiros, manter = dicionario
    if identificador in inteiros:
        return inteiros[identificador]
    if externo(identificador, regs):
        return identificador
    return "".join(p if p.startswith("_") else traduzir_pedaco(p, pedacos, manter)
                   for p in re.split(r"(_+)", identificador) if p)


def mostrar(alvos):
    dicionario = carregar_dicionario("ferramentas/dicionario.tsv")
    pedacos, _, manter = dicionario
    lista = list(arquivos(alvos))
    regs = registradores(lista)
    usos = collections.Counter()
    for caminho in lista:
        usos.update(re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*\b",
                               codigo_sem_comentarios(open(caminho, encoding="utf-8", errors="replace").read())))
    nossos = {i: n for i, n in usos.items() if not externo(i, regs)}
    final = {i: traduzir(i, dicionario, regs) for i in usos}
    mudam = {i: n for i, n in nossos.items() if final[i] != i}

    faltam = collections.Counter()
    total_pedacos = set()
    for identificador, vezes in nossos.items():
        for pedaco in re.split(r"_+", identificador):
            achado = re.fullmatch(r"([A-Za-z]+)\d*", pedaco)
            if not achado or len(achado.group(1)) < 3:
                continue                                    # i, n, x, k…: variáveis de uma letra ficam
            chave = achado.group(1).lower()
            total_pedacos.add(chave)
            if chave not in pedacos and chave not in manter:
                faltam[chave] += vezes
    cobertos = len(total_pedacos) - len(faltam)

    destinos = collections.defaultdict(set)
    for origem, destino in final.items():
        destinos[destino].add(origem)
    colisoes = {d: o for d, o in destinos.items() if len(o) > 1}
    reservadas = sorted(i for i, d in final.items() if d != i and d in RESERVADAS_C)

    print("TRADUZIR (só mostra; nada foi alterado)")
    print("  arquivos C lidos: %d · identificadores nossos: %d (externos e registradores ficam)" % (len(lista), len(nossos)))
    print("  mudariam de nome: %d (%.0f %%) · pedaços cobertos pelo dicionário: %d de %d (%.0f %%)" % (
        len(mudam), 100.0 * len(mudam) / max(1, len(nossos)), cobertos, len(total_pedacos),
        100.0 * cobertos / max(1, len(total_pedacos))))
    print("\n  COLISÕES (dois nomes viram um só — resolver com =identificador no dicionário): %d" % len(colisoes))
    for destino, origens in sorted(colisoes.items())[:25]:
        print("    %-28s ← %s" % (destino, ", ".join(sorted(origens))))
    print("\n  VIRARIAM PALAVRA RESERVADA DO C: %d %s" % (len(reservadas), ", ".join(reservadas[:20])))
    print("\n  PEDAÇOS QUE MAIS FALTAM (vezes no código):")
    for chave, vezes in faltam.most_common(40):
        print("    %-14s %6d" % (chave, vezes))
    print("\n  EXEMPLOS:")
    for identificador, _ in collections.Counter(mudam).most_common(15):
        print("    %-30s → %s" % (identificador, final[identificador]))
    return 1 if reservadas else 0


def principal():
    if len(sys.argv) < 2 or sys.argv[1] != "mostrar":
        sys.exit(__doc__ or "uso: python3 ferramentas/traduzir.py mostrar [ARQUIVOS_OU_PASTAS...]")
    sys.exit(mostrar(sys.argv[2:] or PASTAS_PADRAO))


if __name__ == "__main__":
    principal()
