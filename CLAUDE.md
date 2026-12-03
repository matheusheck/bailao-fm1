# BAILÃO

**BAILÃO por Mulú e Heckinho** (assinatura desejada; só em público com o ok do Mulú — PLANO, D11). Heckinho é quem
toca este fork.

Fork do SLOOP 3 (`isod89/sloop3-fm1`) para o M-VAVE FM-1, com as batidas e as cores do BAILE
(`arrastao/baile-fm1`), feito para o funk e os ritmos brasileiros.

- O plano: [`PLANO.md`](PLANO.md).
- Como usar o aparelho: [`docs/DIAGRAMA-DE-USO.md`](docs/DIAGRAMA-DE-USO.md).
- Como trabalhar no FM-1 e nos forks: skill **`fm1`** ([`.claude/skills/fm1/SKILL.md`](.claude/skills/fm1/SKILL.md)).
  Carregue antes de mexer em firmware, tela, kits, batidas, instalador ou editor.

## Regras

- **Tudo em português do Brasil**: docs, tela, instalador, editor, commits, funções, variáveis, arquivos. Exceções
  e glossário na skill `fm1`.
- Você nunca instala firmware no FM-1: prepara o arquivo, explica o passo a passo e espera o relato.
- Samples e arte do BAILE são do Mulú: não copie sem autorização escrita. Batidas, nomes e cores podem vir.
- Ao relatar, diga o nível de prova alcançado (`make test`, gêmeo, aparelho, aprovado) e o que não foi verificado.

## Estado

Fase 0 pronta (PLANO, seção 6): fork `matheusheck/bailao-fm1` (`origin`), `upstream` no SLOOP 3, toolchain em
`toolchain/`, testes e firmware no Mac, firmware 3.4.4 idêntico ao oficial, gêmeo verde no CI. Fase 1 no branch
`fase-1`: importação do SLOOP 2.8 desligada, fonte com acentos, tema BAILÃO, dados próprios (D5) e a abertura do
paredão; textos da tela em português pela tabela `ferramentas/textos_tela.tsv` (menos nomes de preset e estilos
dos kits, que vão na fase 2). Falta: o guia completo (`docs/GUIA.md`). As escolhas do fork
sobre o código do SLOOP 3 ficam como chaves em `app/bailao.h`. Instalador e README já em português. Adiantado da
fase 2: os kits TAMBORZÃO, VOLTMIX e BOLHA (`ferramentas/kits_bailao.json`), a tela BAILE da bateria
(`app/baile.c`) e a abertura na estética do BAILE. Folga do firmware: ~4,8 KB. Quem faz o push é o Heckinho; o
`main` do fork acompanha o `fase-1` quando o CI passa.

Comandos do dia a dia:

```bash
make test
INSTALLER_E2E=0 sh fw/build.sh
python3 ferramentas/traduzir.py mostrar
```
