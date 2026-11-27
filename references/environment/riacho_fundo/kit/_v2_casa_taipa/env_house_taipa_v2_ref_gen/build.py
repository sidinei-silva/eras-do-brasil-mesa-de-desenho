"""Casa de taipa e cal do Riacho Fundo, v2: OBJETO (sprite), não tiles.
Rodar daqui: python3 -I build.py   (escreve em ../ ; lê a paleta B e a _v1 de references/)
Sem dependências e sem Lua. Escreve o .aseprite direto (ase.py), como a v1.

Quadro 120x96. Base da casa 96 px (6 tiles) de largura; parede x=12..107, chão na linha y=88.
Pivô: (60, 88) = centro da linha de chão. Fundo transparente.
"""
from pathlib import Path
from ase import write_ase, write_png
from png import read_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent                                   # .../kit/_v2_casa_taipa/
KIT = OUT.parent
REF = KIT.parents[2]                                # references/
NAME = "env_riacho_fundo_house_taipa_v2_ref"
W, H = 120, 96
PIVOT = (60, 88)

# ---- paleta B (só estas cores) -------------------------------------------------------------
GPL = REF / "palettes" / "eras-sertao_b_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    if line[:1].isdigit() or line[:1] == " ":
        r, g, b = map(int, line.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), line.split("\t", 1)[1] if "\t" in line else ""))
ALLOWED = {h for h, _ in PALETTE}

T0, T1, T2, T3 = "3D261C", "8C5236", "A8703E", "D8B67A"   # telha: fresta, sombra, base, luz
C0, C1, C2, C3 = "7B7880", "B3ACA2", "DADDD6", "F0E2B6"   # cal: sombra fria, meia-sombra, base, luz quente
M0, M1, M2, M3 = "3D261C", "7C5A3A", "9E7D52", "B89976"   # madeira / barro
FERRO = "4B4A55"
CHAO = "9E7D52"                                            # ocre do chão (só no fundo das prévias)
SOMBRA = "7C5A3A"                                          # sombra projetada (1 cor)
for c in (T0, T1, T2, T3, C0, C1, C2, C3, M0, M1, M2, M3, FERRO, CHAO, SOMBRA):
    assert c in ALLOWED, c

L = {"sombra_projetada": {}, "base": {}, "telhado": {}, "detalhe": {}, "guia": {}}


def put(layer, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        L[layer][(x, y)] = c


def rect(layer, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(layer, x, y, c)


# =============================================================== parede (base) ==============
WX0, WX1 = 12, 107            # 96 px = 6 tiles
WY0, WY1 = 47, 87             # o topo fica escondido pelo telhado
rect("base", WX0, WY0, WX1, WY1, C2)
for y in range(WY0, WY1 + 1):
    put("base", WX0, y, C3)                     # quina esquerda pega luz
    put("base", WX1 - 1, y, C1)                 # 2 px da lateral direita, na sombra
    put("base", WX1, y, C1)

# barrado de barro (eco da cheia): borda de cima ondulada, degraus regulares
BAR = {}
wave = [81, 81, 81, 80, 80, 80, 80, 81, 81, 82, 82, 82, 81, 81, 80, 80, 79, 79, 79, 80, 80, 81, 81, 81]
for i, x in enumerate(range(WX0, WX1 + 1)):
    BAR[x] = wave[(i // 4) % len(wave)]
for x in range(WX0, WX1 + 1):
    top = BAR[x]
    put("base", x, top, M3)
    for y in range(top + 1, WY1 + 1):
        put("base", x, y, M2)
    put("base", x, WY1, M1)                      # oclusão no chão
    put("base", x, WY1 - 1, M1 if x > 60 or x % 7 else M2)
for x in (WX1 - 1, WX1):                         # barrado da lateral direita mais escuro
    for y in range(BAR[x], WY1 + 1):
        put("base", x, y, M1)
# 2 escorridos subindo na cal (lama)
for x, h in ((19, 3), (20, 2), (95, 2), (96, 4), (97, 3)):
    for k in range(1, h + 1):
        put("base", x, BAR[x] - k, M3)

# ---- porta: 14 x 33 px (cabe o boneco de 32) -----------------------------------------------
DX0, DX1, DY0 = 30, 43, 55
rect("base", DX0 - 2, 53, DX1 + 2, 53, M3)       # verga: luz em cima
rect("base", DX0 - 2, 54, DX1 + 2, 54, M1)
put("base", DX1 + 2, 53, M1)
put("base", DX1 + 2, 54, M0)
for y in range(DY0, WY1 + 1):                    # batentes
    put("base", DX0 - 1, y, M1)
    put("base", DX1 + 1, y, M0)
PLANKS = [3, 1, 4, 1, 2, 1, 2]                    # tábuas de larguras diferentes, 1 = fresta
x = DX0
for i, w in enumerate(PLANKS):
    for k in range(w):
        for y in range(DY0, WY1 + 1):
            if i % 2:
                c = M0
            else:
                c = M3 if k == 0 and w > 2 else (M1 if k == w - 1 else M2)
            put("base", x + k, y, c)
    x += w
assert x == DX1 + 1
for x in range(DX0, DX1 + 1):
    put("base", x, DY0, M0)                      # sombra da verga
    put("base", x, DY0 + 1, M1)
    for ty in (61, 79):                          # travessas
        put("base", x, ty, M3)
        put("base", x, ty + 1, M1)
for x in range(37, 39):                          # tábua mais curta: fresta embaixo
    for y in (86, 87):
        put("base", x, y, M0)
put("base", 41, 70, FERRO)                       # tramela
put("base", 41, 71, FERRO)
put("base", 40, 70, FERRO)

# ---- janela: abertura 11 x 10, uma folha fechada, outra aberta de lado ----------------------
JX0, JX1, JY0, JY1 = 73, 83, 61, 70
rect("base", JX0 - 1, JY0 - 1, JX1 + 1, JY1 + 1, M1)      # marco
rect("base", JX0, JY0, JX1, JY1, M0)                      # escuro de dentro
rect("base", JX0 - 2, JY1 + 2, JX1 + 2, JY1 + 2, M3)      # peitoril: luz em cima
rect("base", JX0 - 2, JY1 + 3, JX1 + 2, JY1 + 3, M1)
for x in range(JX0, JX0 + 5):                             # folha fechada (esquerda)
    for y in range(JY0, JY1 + 1):
        put("base", x, y, M3 if x == JX0 else (M1 if x == JX0 + 4 else M2))
for y in range(JY0, JY1 + 1):                             # fresta da folha
    put("base", JX0 + 2, y, M1 if y % 5 else M2)
for y in range(JY0 - 1, JY1 + 2):                         # folha aberta, vista de lado
    put("base", JX1 + 2, y, M2)
    put("base", JX1 + 3, y, M1)
    put("base", JX1 + 4, y, C1)                           # sombra da folha na cal
put("base", JX1 + 4, JY0 - 1, C2)
put("base", JX1 + 5, JY0 + 1, C1)
for y in range(JY0 + 1, JY1 + 2):
    put("base", JX1 + 5, y, C1)

# =============================================================== telhado (telha canal) ======
RX0, RX1 = 9, 110                 # beiral passa 3 px da parede de cada lado
RY_BACK, RY_RIDGE, RY_FRONT = 9, 13, 17
# colunas (capa, canal) com larguras tortas; enchem a largura toda entre as empenas
UNITS = [(4, 2), (5, 1), (4, 2), (4, 2), (5, 2), (4, 2), (4, 2), (5, 2), (4, 2), (5, 1),
         (5, 2), (4, 2), (4, 2), (5, 1), (4, 2), (5, 2)]
COLS = []
x = RX0 + 1
for capa, canal in UNITS:
    COLS.append((x, capa, canal))
    x += capa + canal
assert x == RX1, x                # a última coluna (RX1) é a borda da empena
NC = len(COLS)
EAVE = {}
COURSE = 6                        # altura de uma fiada de telhas


def eave_y(x):                    # beiral cede 1 px no meio (madeira velha)
    return 48 + (1 if 40 <= x <= 78 else 0)


for ci, (cx, capa, canal) in enumerate(COLS):
    jit = (0, 2, 1, 0, 3, 1, 2, 0, 1, 3, 0, 2, 1, 0, 2, 1)[ci]   # fiadas quase alinhadas
    ey = eave_y(cx + capa // 2)
    lit = ci < NC * 0.6           # o lado esquerdo do telhado pega mais sol
    for y in range(RY_FRONT, ey + 1):
        r = (y - RY_FRONT - jit) % COURSE    # 0 = logo abaixo da boca da telha de cima
        upper = y < 33
        for k in range(capa):
            edge = k == 0 or k == capa - 1
            if r == 0:
                c = T1 if edge else T2           # boca da telha de cima, arredondada
            elif r == 1:
                c = T1                           # sombra curta da boca
            elif k == 1 and ((r == 2 and (lit or upper)) or (r == 3 and lit and upper)):
                c = T3                           # brilho fino, à esquerda do centro
            elif k == capa - 1:
                c = T1
            else:
                c = T2
            put("telhado", cx + k, y, c)
        for k in range(canal):
            knot = (((y - RY_FRONT - jit) // COURSE) + ci) % 2 == 0
            c = T0 if (r == 1 and k == canal - 1 and knot) else T1
            if canal == 2 and k == 0 and r not in (0, 1):
                c = T2 if lit and upper else T1
            put("telhado", cx + capa + k, y, c)
    # boca no beiral: capa arredondada desce 1 px; canal termina escuro
    for k in range(capa):
        put("telhado", cx + k, ey, T1 if k == capa - 1 else T2)
        if 0 < k < capa - 1:
            put("telhado", cx + k, ey + 1, T1)
        EAVE[cx + k] = ey + (1 if 0 < k < capa - 1 else 0)
    for k in range(canal):
        put("telhado", cx + capa + k, ey, T0)
        EAVE[cx + capa + k] = ey
# empenas: esquerda pega luz, direita na sombra
for y in range(RY_FRONT, eave_y(RX0) + 1):
    put("telhado", RX0, y, T3 if y < 42 else T2)
    put("telhado", RX1, y, T0)
EAVE[RX0] = EAVE[RX1] = eave_y(RX0)

# água de trás: faixa achatada, mais escura que a da frente (vira de costas)
for xx in range(RX0 + 1, RX1):
    for y in range(RY_BACK, RY_RIDGE):
        c = T2 if y == RY_BACK else T1
        if y >= RY_BACK + 2 and (xx - RX0) % 6 == 0:
            c = T0
        put("telhado", xx, y, c)
# cumeeira: capotes de 8 px, luz no meio de cima, emenda escura, sombra embaixo
for xx in range(RX0, RX1 + 1):
    seg = (xx - RX0) % 8
    for y in range(RY_RIDGE, RY_FRONT):
        if y == RY_FRONT - 1:
            c = T0
        elif seg == 7:
            c = T1
        elif y == RY_RIDGE:
            c = T3 if 1 <= seg <= 5 and xx < 90 else T2
        elif y == RY_RIDGE + 1 and seg in (1, 2) and xx < 70:
            c = T3
        else:
            c = T2
        if xx >= RX1 - 1:
            c = T1 if y < RY_FRONT - 1 else T0
        put("telhado", xx, y, c)
for p in ((RX0, RY_RIDGE), (RX1, RY_RIDGE)):
    L["telhado"].pop(p, None)
for p in ((RX0 + 1, RY_BACK), (RX1 - 1, RY_BACK)):
    L["telhado"].pop(p, None)
# borda de trás cede 1 px no meio (silhueta menos régua; a cumeeira fica inteira)
for x in range(46, 74):
    L["telhado"].pop((x, RY_BACK), None)
    put("telhado", x, RY_BACK + 1, T2)

# sombra do beiral na cal: oclusão + sombra fria, mais funda debaixo dos canais
for xx in range(WX0, WX1 + 1):
    e = EAVE.get(xx, 48)
    deep = e == eave_y(xx)
    put("base", xx, e + 1, C0)
    put("base", xx, e + 2, C0 if deep else C1)
    put("base", xx, e + 3, C1)
    if deep:
        put("base", xx, e + 4, C1)

# =============================================================== detalhe (2–3 imperfeições) ==
# 1) reboco caído mostrando a taipa (barro + varas)
HOLE = {62: (56, 59), 63: (54, 60), 64: (52, 61), 65: (52, 62), 66: (53, 62),
        67: (53, 60), 68: (54, 59), 69: (57, 59)}
hole = {(x, y) for y, (a, b) in HOLE.items() for x in range(a, b + 1)}
for (x, y) in hole:
    c = M2
    if x in (55, 59) or y == 66:
        c = M1                                   # varas da trama
    if (x - 1, y) not in hole or (x, y - 1) not in hole:
        c = M1                                   # o reboco faz sombra (cima/esquerda)
    put("detalhe", x, y, c)
for (x, y) in hole:                              # espessura do reboco pega luz (baixo/direita)
    for dx, dy in ((1, 0), (0, 1)):
        q = (x + dx, y + dy)
        if q not in hole:
            put("detalhe", *q, C3)
for p in ((56, 62), (57, 62), (54, 63), (52, 64)):
    put("detalhe", *p, M0)                       # beirada de cima mais funda

# 2) telha torta: a capa de x=41..44 escorregou 2 px para a esquerda e 1 para baixo
for y in range(23, 29):
    for x in range(41, 45):
        put("detalhe", x, y, T0 if x >= 43 else T1)       # vão que ela deixou
for y in range(24, 30):
    for k, c in enumerate((T2, T3 if y < 27 else T2, T2, T1)):
        put("detalhe", 39 + k, y, c)
    put("detalhe", 43, y, T0)                             # sombra dela à direita
for k, c in enumerate((T1, T2, T2, T1)):
    put("detalhe", 39 + k, 30, c)                         # boca arredondada
put("detalhe", 40, 31, T0)
put("detalhe", 41, 31, T0)

# 3) telha faltando: aparece a ripa
for y in range(31, 37):
    for x in range(87, 92):
        put("detalhe", x, y, M0)
for x in range(87, 92):
    put("detalhe", x, 33, M1)                   # ripa
    put("detalhe", x, 34, M1 if x < 90 else M0)
put("detalhe", 87, 30, T1)
put("detalhe", 88, 30, T1)
put("detalhe", 89, 30, T1)

# =============================================================== sombra projetada ===========
sh = L["sombra_projetada"]
# embaixo: 2 linhas, deslocadas para a direita
for x in range(WX0 + 2, WX1 + 6):
    put("sombra_projetada", x, 88, SOMBRA)
for x in range(WX0 + 5, WX1 + 5):
    put("sombra_projetada", x, 89, SOMBRA)
# à direita: a casa projetada, topo inclinado como o telhado
for y in range(44, 89):
    x0 = RX1 + 1 if y <= 49 else WX1 + 1
    xr = min(RX1 + 6, RX1 + 1 + (y - 44))
    if y >= 84:
        xr = RX1 + 6 - (y - 84) // 2
    for x in range(x0, xr + 1):
        put("sombra_projetada", x, y, SOMBRA)
put("sombra_projetada", WX1 + 1, 47, SOMBRA)

# guia: grade de 16 px alinhada ao pivô + linha de chão
for x in range(0, W):
    put("guia", x, PIVOT[1], "C9402E")
for gx in range(PIVOT[0] % 16, W, 16):
    for y in range(0, H, 2):
        put("guia", gx, y, "F2C14E")

# =============================================================== composição e checagens =====
ORDER = ["guia", "sombra_projetada", "base", "telhado", "detalhe"]
COMP = {}
for name in ORDER[1:]:
    COMP.update(L[name])
for name, px in L.items():
    for c in px.values():
        assert c in ALLOWED, (name, c)

used = sorted(set(COMP.values()))
orph = []
for (x, y), c in COMP.items():
    if all(COMP.get((x + dx, y + dy)) != c for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
        orph.append((x, y, c))
print("cores usadas:", len(used), used)
print("órfãos:", len(orph), sorted(orph)[:40])

write_ase(OUT / f"{NAME}.aseprite", W, H, ORDER, [L], PALETTE, hidden=("guia",))
write_png(OUT / f"{NAME}.png", W, H, COMP)
write_png(OUT / f"{NAME}_preview_x8.png", W, H, COMP, scale=8, bg=CHAO)

# =============================================================== testes do módulo 10 ========
def lum(hx):
    r, g, b = bytes.fromhex(hx)
    v = int(0.299 * r + 0.587 * g + 0.114 * b)
    return "%02X%02X%02X" % (v, v, v)


def paste(dst, src, ox, oy):
    for (x, y), c in src.items():
        dst[(x + ox, y + oy)] = c


RECT = {(x, y): ("1A1515" if x in (0, 11) or y in (0, 31) else "4B4A55") for x in range(12) for y in range(32)}

# folha de testes x3: 1:1 | silhueta | cinza | espelho | escala (retângulo de 32 na porta)
GAP = 8
TW = W * 4 + GAP * 5
sheet = {}
silh = {p: "3D261C" for p in COMP}
gray = {p: lum(c) for p, c in COMP.items()}
mirr = {(W - 1 - x, y): c for (x, y), c in COMP.items()}
scale = dict(COMP)
paste(scale, RECT, 34, PIVOT[1] - 32)           # na frente da porta, pés na linha de chão
for i, img in enumerate((silh, gray, mirr, scale)):
    paste(sheet, img, GAP + i * (W + GAP), GAP)
write_png(OUT / f"{NAME}_tests_x3.png", TW, H + GAP * 2, sheet, scale=3, bg=CHAO)

# comparação: v1 | nova | retângulo de 32 px, todos na mesma linha de chão, x3
_, _, v1px = read_png(KIT / "_v1_casa_taipa" / "env_riacho_fundo_house_taipa_ref.png")
v1 = {p: "%02X%02X%02X" % c for p, c in v1px.items()}
v1_ground = max(y for (x, y), c in v1.items() if c not in ("7C5A3A",)) + 1
CW = 80 + W + 12 + GAP * 4
CH = H + GAP * 2
base_y = GAP + PIVOT[1]
cmp_ = {}
paste(cmp_, v1, GAP, base_y - v1_ground)
paste(cmp_, COMP, GAP * 2 + 80, GAP)
paste(cmp_, RECT, GAP * 3 + 80 + W, base_y - 32)
write_png(OUT / f"{NAME}_vs_v1_x3.png", CW, CH, cmp_, scale=3, bg=CHAO)
print("v1 linha de chão:", v1_ground)
