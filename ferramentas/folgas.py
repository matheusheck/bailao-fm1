#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# BAILÃO: quanto sobra em cada pedaço da flash e da RAM, depois de fw/build.sh.
#   python3 ferramentas/folgas.py [PASTA_DO_TOOLCHAIN_BIN]
# Lê build/fw/ram.elf (seções), fw/ram.ld (regiões da RAM e da janela), tools/mkfw.py (BANK_AT, AREA_END),
# build/fw/app.bin (o firmware antes do banco) e assets/samples.bin (o banco de samples de fábrica).
# Sai com 1 se alguma folga for negativa (o build já teria falhado antes, mas fica a checagem).
import os, re, subprocess, sys

CABECALHO_AREA = 0x120          # tools/mkfw.py: os registros da área antes do app.bin


def ler_constante(caminho, nome):
    texto = open(caminho, encoding="utf-8").read()
    achado = re.search(r"^%s\s*=\s*(0x[0-9A-Fa-f]+|\d+)" % nome, texto, re.M)
    if not achado:
        sys.exit("folgas: %s não achado em %s" % (nome, caminho))
    return int(achado.group(1), 0)


def regioes_do_linker(caminho):
    regioes = {}
    for nome, origem, tamanho in re.findall(r"^\s*(\w+)\s*\([rwx]+\)\s*:\s*ORIGIN\s*=\s*(0x[0-9A-Fa-f]+),\s*LENGTH\s*=\s*(0x[0-9A-Fa-f]+)",
                                            open(caminho, encoding="utf-8").read(), re.M):
        regioes[nome] = (int(origem, 16), int(tamanho, 16))
    return regioes


def secoes_do_elf(readelf, elf):
    saida = subprocess.run([readelf, "-S", "--wide", elf], capture_output=True, text=True, check=True).stdout
    secoes = []
    for linha in saida.splitlines():
        achado = re.match(r"\s*\[\s*\d+\]\s+(\S+)\s+\S+\s+([0-9a-f]+)\s+[0-9a-f]+\s+([0-9a-f]+)\s+\S+\s+(\S*)", linha)
        if achado and "A" in achado.group(4):
            secoes.append((achado.group(1), int(achado.group(2), 16), int(achado.group(3), 16)))
    return secoes


def linha(rotulo, usado, total):
    folga = total - usado
    print("  %-38s %9s de %9s bytes   folga %8s  (%5.1f %%)" % (
        rotulo, f"{usado:,}".replace(",", "."), f"{total:,}".replace(",", "."),
        f"{folga:,}".replace(",", "."), 100.0 * folga / total if total else 0))
    return folga


def main():
    pasta_bin = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("PI32V2_LLVM", "toolchain/bin")
    readelf = os.path.join(pasta_bin, "llvm-readelf")
    banco_em = ler_constante("tools/mkfw.py", "BANK_AT")
    area_fim = ler_constante("tools/mkfw.py", "AREA_END")
    regioes = regioes_do_linker("fw/ram.ld")
    secoes = secoes_do_elf(readelf, "build/fw/ram.elf")
    firmware = CABECALHO_AREA + os.path.getsize("build/fw/app.bin")
    banco = os.path.getsize("assets/samples.bin")

    print("FOLGAS DO BAILÃO (build/fw)")
    folgas = [
        linha("firmware até o banco de samples", firmware, banco_em),
        linha("banco de samples de fábrica", banco, area_fim - banco_em),
    ]
    nomes = {"xip": "janela de código (dentro do firmware)", "boot": "RAM boot", "low": "RAM low (+ pilhas)",
             "slot": "RAM slot (código e dados)"}
    for regiao in ("xip", "boot", "low", "slot"):
        if regiao not in regioes:
            continue
        origem, tamanho = regioes[regiao]
        fins = [inicio + tam for _, inicio, tam in secoes if origem <= inicio < origem + tamanho]
        folgas.append(linha(nomes[regiao], (max(fins) - origem) if fins else 0, tamanho))
    if min(folgas) < 0:
        sys.exit("folgas: alguma área estourou")


if __name__ == "__main__":
    main()
