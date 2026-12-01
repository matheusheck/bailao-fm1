#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Uso: python3 ferramentas/gerar_painel_lego.py docs/painel-lego.svg
# Gera docs/painel-lego.svg: o painel do FM-1 como peças de LEGO, medidas do simulador do BAILE (docs/baile.js)
import sys
OY = 70                      # topo do aparelho
def Y(p): return OY + p * 5.65
def X(p): return p * 10
C = {  # cor, contorno, pino
 'master': ('#2B2B2B', '#111111', '#4A4A4A'),
 'select': ('#FAFAFA', '#9A9A9A', '#FFFFFF'),
 'presets': ('#FFD21F', '#B8930A', '#FFE57A'),
 'algo': ('#2F7BFF', '#1A4FB0', '#7FB0FF'),
 'knob': ('#FF8A1F', '#B85A08', '#FFB874'),
 'oct': ('#4FC3F7', '#1F8AB8', '#A6E3FF'),
 'camada': ('#9B4DFF', '#6324B8', '#C49BFF'),
 'home': ('#8D5A3B', '#5A3520', '#B88565'),
 'save': ('#FFE14D', '#B89A10', '#FFF0A0'),
 'play': ('#3CC15A', '#23803A', '#8BE09E'),
 'rec': ('#E53935', '#9A1F1C', '#FF8A87'),
}
out = []
w = out.append
w('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 930" font-family="Arial, Helvetica, sans-serif" font-weight="bold">')
w('<title>BAILÃO no FM-1: as peças</title>')
w('<rect width="1000" height="930" fill="#FFFFFF"/>')
w('<text x="500" y="44" text-anchor="middle" font-size="34" fill="#171410">AS PEÇAS DO <tspan fill="#E8A800">BAILÃO</tspan> NO FM-1</text>')
# corpo
w(f'<rect x="4" y="{OY}" width="992" height="565" rx="30" fill="#F6E1D3" stroke="#C9A992" stroke-width="4"/>')
def badge(x, y, n):
    w(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="#171410"/><text x="{x:.1f}" y="{y+5.5:.1f}" text-anchor="middle" font-size="16" fill="#FFFFFF">{n}</text>')
def knob(cx, cy, label, k, n=None, r=32):
    f, s, p = C[k]
    w(f'<text x="{cx:.1f}" y="{cy-r-10:.1f}" text-anchor="middle" font-size="15" fill="#4A2A15">{label}</text>')
    w(f'<circle cx="{cx:.1f}" cy="{cy+4:.1f}" r="{r}" fill="{s}"/>')
    w(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{f}" stroke="{s}" stroke-width="3"/>')
    w(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.42:.1f}" fill="{p}" stroke="{s}" stroke-width="2"/>')
    if n: badge(cx - r - 2, cy + r - 6, n)
def brick(x, y, bw, bh, label, k, n=None, fs=13, txt=None):
    f, s, p = C[k]
    txt = txt or ('#FFFFFF' if k in ('master', 'algo', 'camada', 'home', 'rec', 'play') else '#2A1A0A')
    w(f'<rect x="{x:.1f}" y="{y+4:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="6" fill="{s}"/>')
    w(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="6" fill="{f}" stroke="{s}" stroke-width="2.5"/>')
    for sx in (x + bw * 0.3, x + bw * 0.7):
        w(f'<circle cx="{sx:.1f}" cy="{y+13:.1f}" r="7" fill="{p}" stroke="{s}" stroke-width="2"/>')
    w(f'<text x="{x+bw/2:.1f}" y="{y+bh-9:.1f}" text-anchor="middle" font-size="{fs}" fill="{txt}">{label}</text>')
    if n: badge(x + 2, y + 2, n)
# giratórios da esquerda
knob(X(7.2), Y(15), 'MASTER', 'master', 1)
knob(X(18.1), Y(15), 'SELECT', 'select', 2)
knob(X(7.2), Y(33), 'PRESETS', 'presets', 3)
knob(X(18.1), Y(33), 'ALGORITHM', 'algo', 4)
# KNOB 1..4
for i in range(4):
    knob(X(58 + i * 11.4), Y(15), f'KNOB {i+1}', 'knob', 5 if i == 0 else None)
# OCT
for i, lab in enumerate(('OCT−', 'OCT+')):
    brick(X(4.1 + i * 8.5), Y(43.3) - 6, 77, 48, lab, 'oct', 6 if i == 0 else None)
# botões 6 x 2
labs = ['FX', 'SEL', 'ENV', 'LFO', 'EDIT', 'GLO', 'HOME', 'SAVE', 'ARP', 'SEQ', 'PLAY', 'REC']
kind = ['camada'] * 6 + ['home', 'save', 'camada', 'camada', 'play', 'rec']
num = {0: 7, 6: 8, 7: 9, 10: 10, 11: 11}
for i, lab in enumerate(labs):
    c, r = i % 6, i // 6
    brick(X(54.7 + c * 6.75), Y(28.6 + r * 10.9), 58, 50, lab, kind[i], num.get(i))
# tela
lx, ly, ls = X(25.75), Y(4.6), 245
w(f'<rect x="{lx-8:.1f}" y="{ly-8:.1f}" width="{ls+16}" height="{ls+16}" rx="16" fill="#242626"/>')
w(f'<rect x="{lx:.1f}" y="{ly:.1f}" width="{ls}" height="{ls}" rx="4" fill="#171410"/>')
w(f'<text x="{lx+12:.1f}" y="{ly+30:.1f}" font-size="20" fill="#FFF7E6">TRILHAS</text>')
w(f'<text x="{lx+ls-12:.1f}" y="{ly+30:.1f}" text-anchor="end" font-size="20" fill="#FFE300">130</text>')
w(f'<text x="{lx+ls-12:.1f}" y="{ly+46:.1f}" text-anchor="end" font-size="11" fill="#FFF7E6">BPM</text>')
tracks = [('1', 'GRAVE', '#8A4DFF'), ('2', 'SIRENE', '#00FFFF'), ('3', 'TECLADO', '#FF4E89'), ('4', 'SANFONA', '#EF7A3C'), ('5', 'TAMBORZÃO', '#FFE300')]
for i, (n, nome, cor) in enumerate(tracks):
    yy = ly + 64 + i * 30
    w(f'<rect x="{lx+12:.1f}" y="{yy:.1f}" width="8" height="22" fill="{cor}"/>')
    w(f'<text x="{lx+28:.1f}" y="{yy+16:.1f}" font-size="13" fill="{cor}">{n} {nome}</text>')
    for s in range(8):
        on = (s * 3 + i) % 4 == 0 if i < 4 else s in (0, 3, 5)
        w(f'<rect x="{lx+142+s*12:.1f}" y="{yy+6:.1f}" width="9" height="10" fill="{cor if on else "#3A3530"}"/>')
for i, cor in enumerate(('#8A4DFF', '#00FFFF', '#FF4E89', '#EF7A3C')):
    w(f'<rect x="{lx+8+i*58.5:.1f}" y="{ly+ls-30:.1f}" width="52" height="20" rx="3" fill="none" stroke="{cor}" stroke-width="2"/>')
    w(f'<text x="{lx+34+i*58.5:.1f}" y="{ly+ls-15:.1f}" text-anchor="middle" font-size="11" fill="{cor}">{["SWING","VOL","PASSOS","PAN"][i]}</text>')
badge(lx - 2, ly - 2, 14)
# teclado
w(f'<rect x="20" y="{Y(59):.1f}" width="960" height="{(97-59)*5.65:.1f}" rx="18" fill="#E9CBB6" stroke="#C9A992" stroke-width="2"/>')
white = [0, 2, 4, 6, 7, 9, 11, 12, 14, 16, 18, 19, 21, 23, 24, 26]
after = [0, 1, 2, 4, 5, 7, 8, 9, 11, 12, 14]
for i in range(16):
    x = X(2.8 + i * 5.86) + 4
    y = Y(79.2)
    w(f'<rect x="{x:.1f}" y="{y+4:.1f}" width="50" height="{16.2*5.65-6:.1f}" rx="14" fill="#B9B2AA"/>')
    w(f'<rect x="{x:.1f}" y="{y:.1f}" width="50" height="{16.2*5.65-6:.1f}" rx="14" fill="#FFFFFF" stroke="#9A938B" stroke-width="2"/>')
    w(f'<text x="{x+25:.1f}" y="{y+16.2*5.65-18:.1f}" text-anchor="middle" font-size="16" fill="#4A4A4A">{i+1}</text>')
for j, a in enumerate(after):
    x = X(2.8 + (a + 0.5) * 5.86) + 4
    y = Y(61.5)
    w(f'<rect x="{x:.1f}" y="{y+4:.1f}" width="50" height="{15.4*5.65-6:.1f}" rx="14" fill="#000000"/>')
    w(f'<rect x="{x:.1f}" y="{y:.1f}" width="50" height="{15.4*5.65-6:.1f}" rx="14" fill="#2B2B2B" stroke="#000000" stroke-width="2"/>')
badge(X(2.8) - 2, Y(79.2) + 2, 12)
badge(X(2.8 + 0.5 * 5.86), Y(61.5) + 2, 13)
# legenda
leg = [
 (1, 'knob', 'master', 'MASTER', 'volume geral'),
 (2, 'knob', 'select', 'SELECT', 'muda de página'),
 (3, 'knob', 'presets', 'PRESETS', 'troca o som ou a batida'),
 (4, 'knob', 'algo', 'ALGORITHM', 'escolhe a trilha (1 a 5)'),
 (5, 'knob', 'knob', 'KNOB 1–4', 'ajustam o que a tela mostra embaixo'),
 (6, 'brick', 'oct', 'OCT− OCT+', 'oitava · página de passos'),
 (7, 'brick', 'camada', 'FX SEL ENV LFO EDIT GLO ARP SEQ', 'segure = camada'),
 (8, 'brick', 'home', 'HOME', 'toque: tela inicial · segure: menu'),
 (9, 'brick', 'save', 'SAVE', 'salvar, padrões e música'),
 (10, 'brick', 'play', 'PLAY', 'toca e para'),
 (11, 'brick', 'rec', 'REC', 'grava'),
 (12, 'white', None, 'TECLAS BRANCAS', '16 passos ou notas'),
 (13, 'black', None, 'TECLAS PRETAS', 'som da bateria ou notas'),
 (14, 'tela', None, 'TELA', 'embaixo, o que cada KNOB faz'),
]
w('<text x="30" y="672" font-size="20" fill="#171410">GIRA = peça redonda · APERTA = peça quadrada · SEGURA + OUTRA PEÇA = encaixe</text>')
for idx, (n, shape, k, nome, faz) in enumerate(leg):
    col, row = idx // 7, idx % 7
    x0, y0 = 30 + col * 490, 700 + row * 32
    badge(x0 + 14, y0 + 12, n)
    sx = x0 + 46
    if shape == 'knob':
        f, s, p = C[k]; w(f'<circle cx="{sx+11}" cy="{y0+12}" r="11" fill="{f}" stroke="{s}" stroke-width="2"/>')
    elif shape == 'brick':
        f, s, p = C[k]; w(f'<rect x="{sx}" y="{y0+2}" width="22" height="20" rx="3" fill="{f}" stroke="{s}" stroke-width="2"/>')
    elif shape == 'white':
        w(f'<rect x="{sx+3}" y="{y0}" width="16" height="24" rx="7" fill="#FFFFFF" stroke="#9A938B" stroke-width="2"/>')
    elif shape == 'black':
        w(f'<rect x="{sx+3}" y="{y0}" width="16" height="24" rx="7" fill="#2B2B2B"/>')
    else:
        w(f'<rect x="{sx}" y="{y0+1}" width="22" height="22" rx="3" fill="#171410" stroke="#242626" stroke-width="3"/>')
    fs = 13 if len(nome) > 20 else 15
    w(f'<text x="{sx+32}" y="{y0+18}" font-size="{fs}" fill="#171410">{nome}<tspan font-weight="normal" fill="#5A4A3A"> — {faz}</tspan></text>')
w('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
