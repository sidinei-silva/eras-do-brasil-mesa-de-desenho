"""Casa de taipa e cal do Riacho Fundo, peça única para o TileMap (80x80 = 5x5 tiles de 16 px).
Rodar daqui: python3 build.py   (escreve em ../ ; lê a paleta B e o boneco base de references/)
Sem dependências. Escreve .aseprite direto (ase.py), como a v0.
"""
import math
from pathlib import Path
from ase import write_ase, write_png
from png import read_png

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
REF = KIT.parents[2]                      # references/
NAME = "env_riacho_fundo_house_taipa_ref"
W, H = 80, 80

# ---- paleta B (só estas cores) --------------------------------------------------------------
GPL = REF / "palettes" / "eras-sertao_b_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    if line[:1].isdigit() or line[:1] == " ":
        r, g, b = map(int, line.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), line.split("\t", 1)[1] if "\t" in line else ""))
ALLOWED = {h for h, _ in PALETTE}

# rampas (escura -> clara). Sombra puxa p/ frio (cal: cinza-lilás), luz p/ quente (palha).
T0, T1, T2, T3 = "3D261C", "8C5236", "A8703E", "D8B67A"      # telha: fresta, sombra, base, luz
C0, C1, C2, C3 = "7B7880", "B3ACA2", "DADDD6", "F0E2B6"      # cal
M0, M1, M2, M3 = "3D261C", "7C5A3A", "9E7D52", "B89976"      # madeira / taipa (barro)
CHAO = "9E7D52"                                               # ocre do chão (só no fundo das prévias)
SOMBRA_CHAO = "7C5A3A"
for c in (T0, T1, T2, T3, C0, C1, C2, C3, M0, M1, M2, M3, CHAO, SOMBRA_CHAO):
    assert c in ALLOWED, c

F = {}      # cor final
MAT = {}    # cor chapada do material (camada base)
DET = set() # pixels de detalhe (camada detalhe)
LIGHTS = {T3, C3, M3}
SHADES = {T0, T1, C0, C1, M0}


def put(x, y, c, mat=None, det=False):
    if not (0 <= x < 96 and 0 <= y < 90):                      # área de desenho; depois alinha na grade
        return
    F[(x, y)] = c
    if mat:
        MAT[(x, y)] = mat
    if det:
        DET.add((x, y))
    elif (x, y) in DET:
        DET.discard((x, y))


# =============================================================== telhado (telha canal) ======
RX0, RX1 = 8, 83
WIDTHS = [5, 5, 4, 5, 5, 5, 4, 5, 5, 5, 5, 4, 5, 5, 5, 4]       # colunas de telha, larguras tortas
OFF = [0, 3, 5, 1, 4, 6, 2, 5, 0, 3, 6, 1, 4, 2, 5, 3]          # emenda de cada coluna (desencontrada)
EV = [0, 0, 1, 1, 1, 2, 1, 2, 2, 1, 2, 1, 1, -1, 1, 0]          # beiral empenado (cede no meio)
assert sum(WIDTHS) == RX1 - RX0 + 1
COLS = []
x = RX0
for w in WIDTHS:
    COLS.append((x, w)); x += w


def ridge_y(x):
    if 66 <= x <= 72:
        return 7                       # capote levantado
    if 34 <= x <= 49:
        return 10                      # cumeeira cedida no meio
    if 24 <= x <= 65:
        return 9
    return 8


def lit(c, t, n):
    """brilho só no começo de algumas capas, mais forte à esquerda, some à direita"""
    if (c * 2 + n) % 3 == 0:
        return False
    if c <= 4:
        return t in (1, 2) or (t == 3 and c % 2 == 0)
    if c <= 9:
        return t in (1, 2) and c != 7
    if c <= 12:
        return t in (1, 2) and c % 2 == 0
    return False


TILE = 8
CAPA_X = set()
for c, (x0, w) in enumerate(COLS):
    ye = 44 + EV[c]
    capa_w = 3
    for i in range(w):
        x = x0 + i
        capa = i < capa_w
        if capa:
            CAPA_X.add(x)
        for y in range(ridge_y(x) + 4, ye + 1):
            t = (y - 16 + OFF[c]) % TILE
            if y == ye - 1:                                     # boca da telha no beiral
                col = (T2 if i == 0 else T0) if capa else T1
            elif y == ye:
                col = (T1 if i < 2 else None) if capa else T0
            elif capa:
                if t == 0:
                    col = T0 if i == 2 else T1                  # a capa de cima cobre a de baixo
                elif i == 0:
                    col = T3 if lit(c, t, (y - 16 + OFF[c]) // TILE) else T2
                elif i == 1:
                    col = T1 if (c >= 14 and t in (3, 4, 5)) else T2
                else:
                    col = T1
            else:
                j = i - capa_w
                col = T0 if j == 0 else T1                                  # canal, na sombra da capa
            if col is None:
                continue
            if x == RX0 and t == 0:
                continue                                        # ponta esquerda dentada
            if x == RX1:
                col = T0                                        # borda direita: a cor mais escura da rampa
            put(x, y, col, T2)
for y in range(29, 35):
    put(RX1 + 1, y, T0, T2)                                       # telha da ponta saindo 1 px

# cumeeira: capotes deitados, comprimentos diferentes
STARTS = [8, 15, 24, 32, 39, 48, 55, 63, 66, 73, 80]
for x in range(RX0, RX1 + 1):
    s = max(v for v in STARTS if v <= x)
    nxt = min([v for v in STARTS if v > x] + [RX1 + 1])
    y0 = ridge_y(x)
    if x == s:
        rows = [T1, T1, T0]
    else:
        rows = [T3 if (x - s) < (nxt - s) - 2 and x < 74 else T2, T2, T1]
    if x == RX1:
        rows = [T1, T0, T0]
    for k, col in enumerate(rows):
        put(x, y0 + k, col, T2)
    put(x, y0 + 3, T0 if x != s + 1 else T1, T2)                  # sombra do capote na água do telhado
# capote levantado mostra fresta embaixo
for x in range(66, 73):
    put(x, 10, T0, T2)

# telha torta (coluna 5, deslocada 1 px p/ direita)
x0, w = COLS[5]
blk = {(x, y): F[(x, y)] for x in range(x0, x0 + w) for y in range(22, 29)}
for (x, y), col in sorted(blk.items(), reverse=True):
    put(x + 1, y, col, T2, det=True)
for y in range(22, 29):
    put(x0, y, T0, T2, det=True)
# telha nova, mais clara (coluna 3)
x0, w = COLS[3]
for y in range(30, 35):
    put(x0, y, T3, T2, det=True)
    put(x0 + 1, y, T3 if y < 33 else T2, T2, det=True)
# telha faltando (coluna 10): buraco escuro, ripa de madeira atravessada
x0, w = COLS[10]
for y in range(26, 32):
    for x in range(x0, x0 + w - 1):
        if (y == 26 and x == x0 + w - 2) or (y == 31 and x == x0):
            continue
        put(x, y, T0, T2, det=True)
for x in range(x0, x0 + w - 1):
    put(x, 28, M1 if x > x0 else M2, T2, det=True)
# caco quebrado na ponta do beiral (coluna 13)
x0, w = COLS[13]
put(x0 + 2, 42, T1, T2, det=True); put(x0 + 3, 42, T0, T2, det=True)

ROOF = set(F)

# ======================================================================= parede de cal ======
WX0, WX1, WY1 = 12, 79, 71
for x in range(WX0, WX1 + 1):
    ytop = next(y for y in range(30, 60) if (x, y) not in ROOF and y > 40)
    for y in range(ytop, WY1 + 1):
        put(x, y, C2, C2)
    put(x, ytop, C0, C2)                                         # sombra funda do beiral (fria)
    put(x, ytop + 1, C1, C2)
    if x in CAPA_X:
        put(x, ytop + 2, C1, C2)                                 # sombra mais funda sob a boca da capa
    put(WX1, max(ytop + 2, 48), C1, C2)
for y in range(48, 66):
    put(WX1, y, C1, C2)                                          # quina direita, de costas p/ luz
for y in list(range(49, 55)) + list(range(57, 65)):
    put(WX0, y, C3, C2)                                          # quina esquerda, de frente p/ luz

# manchas da cal (cachos, nunca pixel solto)
for (x, y) in [(42, 52), (43, 52), (43, 53), (70, 50), (71, 50), (20, 62), (21, 62), (21, 63), (48, 49), (49, 49)]:
    put(x, y, C1, C2, det=True)
for (x, y) in [(15, 58), (16, 58), (15, 59), (46, 60), (47, 60), (40, 52), (41, 52)]:
    put(x, y, C3, C2, det=True)

# barrado de barro (eco da cheia: lama até onde não choveu)
def yb(x):
    return 66 + round(1.2 * math.sin(x / 5.3) + 0.7 * math.sin(x / 2.3 + 1.0))
DRIPS = {17: 2, 18: 2, 45: 2, 46: 1, 71: 2, 72: 2, 59: 1, 60: 1}
for x in range(WX0, WX1 + 1):
    top = yb(x) - DRIPS.get(x, 0)
    for y in range(top, WY1):
        put(x, y, M1 if y == top else M2, M2)
    put(x, WY1, M1, M2)
for (x, y) in [(22, 68), (23, 68), (23, 69), (50, 69), (51, 69), (64, 68), (65, 68), (76, 69), (77, 69)]:
    put(x, y, M3, M2, det=True)

# reboco caído mostrando a taipa (varas + barro)
def patch(ox, oy, rows, sticks):
    P = {(ox + i, oy + j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch == "#"}
    for (x, y) in P:
        lip = (x, y - 1) not in P or (x - 1, y) not in P
        col = M1 if lip else (M1 if (x, y) in sticks else M2)
        put(x, y, col, M2, det=True)
    for (x, y) in P:
        for (nx, ny) in ((x + 1, y), (x, y + 1)):
            if (nx, ny) not in P and F.get((nx, ny)) in (C2, C1):
                put(nx, ny, C3, C2, det=True)                  # beirada do reboco pega luz
    return P

patch(14, 51, ["..###...",
               ".######.",
               "#######.",
               "########",
               ".#######",
               "..####..",
               "....##.."],
      {(17, 53), (17, 54), (17, 55), (17, 56), (18, 54), (19, 54), (20, 54), (16, 54)})
patch(69, 57, [".####..",
               "######.",
               "#######",
               ".#####.",
               "..##..."],
      {(72, 58), (72, 59), (72, 60), (73, 59), (74, 59), (71, 59)})
patch(44, 64, [".##.",
               "####",
               "..##"], set())

# rachadura descendo da janela (degraus 1-1-2-2)
for (x, y) in [(54, 64), (53, 65), (52, 66), (52, 67), (51, 68)]:
    put(x, y, C0, C2, det=True)

# ================================================================================ porta ======
DX0, DX1, DY0 = 26, 37, 49
for x in range(DX0 - 2, DX1 + 4):                                 # verga de madeira, ponta esquerda maior
    put(x, DY0 - 2, M3 if x < DX1 + 2 else M2, M1)
    put(x, DY0 - 1, M1, M1)
put(DX0 - 2, DY0 - 1, M0, M1)
PLANK = {DX0 + 1: M2, DX0 + 2: M1, DX0 + 3: M1, DX0 + 4: M0,
         DX0 + 5: M2, DX0 + 6: M1, DX0 + 7: M1, DX0 + 8: M0,
         DX0 + 9: M2, DX0 + 10: M1, DX0 + 11: M1}
for y in range(DY0, WY1 + 1):
    for x in range(DX0, DX1 + 1):
        col = M0 if (x == DX0 or y == DY0) else PLANK[x]
        if y in (54, 65) and DX0 < x:                           # travessas
            col = M2
        if y in (55, 66) and DX0 < x and col != M0:
            col = M0 if x < DX0 + 3 else M1
        if x in (DX0 + 5, DX0 + 6, DX0 + 7) and y >= 69:        # tábua do meio mais curta
            col = M0
        put(x, y, col, M1)
    put(DX1 + 1, y, C3, C2)                                       # batente da direita pega luz
put(DX1 - 1, 60, M3, M1, det=True); put(DX1, 60, M3, M1, det=True); put(DX1 - 1, 61, M0, M1, det=True)  # tramela

# soleira de pedra na frente da porta
for x in range(DX0 - 1, DX1 + 2):
    put(x, WY1 + 1, C1, C1)
for x in range(DX0, DX1 + 3):
    put(x, WY1 + 2, C0, C1)

# =============================================================================== janela ======
JX0, JX1, JY0, JY1 = 54, 64, 52, 61
for x in range(JX0 - 1, JX1 + 2):
    put(x, JY0 - 2, M3, M1); put(x, JY0 - 1, M1, M1)
for y in range(JY0, JY1 + 1):
    for x in range(JX0, JX1 + 1):
        if x <= 59:                                                # folha esquerda fechada
            col = M2 if x == JX0 + 1 else (M0 if x in (JX0, 59) or y == JY0 else M1)
            if y in (56,) and JX0 < x < 59:
                col = M0
        else:                                                      # folha direita aberta: vão escuro
            col = M0
            if y == JY1 and x > 60:
                col = M1                                           # peitoril de dentro pega luz
        put(x, y, col, M1)
for y in range(JY0, JY1 + 1):                                      # folha aberta, vista de lado
    put(65, y, M3, M1); put(66, y, M1, M1); put(67, y, M2 if y < JY1 else M1, M1)
    put(68, y, C1, C2)                                            # sombra da folha na cal
for x in range(JX0 - 1, JX1 + 2):
    put(x, JY1 + 1, M3, M1)                                        # peitoril
for x in range(JX0, JX1 + 3):
    put(x, JY1 + 2, C1, C2)                                        # sombra do peitoril

HOUSE = set(F)

# ======================================================================= sombra projetada ======
SHADOW = {}
for y in range(37, WY1 + 3):
    xl = WX1 + 1 if y >= 45 else RX1 + 1
    xr = min(RX1 + 5, RX1 + 1 + (y - 37)) if y < 44 else RX1 + 5 - (1 if y in (54, 55, 56, 57) else 0)
    if y >= WY1 + 1:
        xr = RX1 + 4 - (y - WY1 - 1)
    for x in range(xl, xr + 1):
        SHADOW[(x, y)] = SOMBRA_CHAO
for y in (WY1 + 1, WY1 + 2):
    for x in range(WX0 + 2 + (y - WY1) * 2, WX1 + 1):
        SHADOW[(x, y)] = SOMBRA_CHAO
SHADOW = {p: c for p, c in SHADOW.items() if p not in HOUSE}

# alinha na grade: telhado começa no x=0 e o capote mais alto no y=0 (menos tile vazio no TileMap)
SX, SY = -RX0, -7


def shift(d):
    return {(x + SX, y + SY): v for (x, y), v in d.items()}


F, MAT, SHADOW = shift(F), shift(MAT), shift(SHADOW)
SHADOW = {(x, y): c for (x, y), c in SHADOW.items() if 0 <= x < W and 0 <= y < H}
DET = {(x + SX, y + SY) for (x, y) in DET}
HOUSE = set(F)
# ============================================================================== camadas ======
for p, c in F.items():
    assert c in ALLOWED, (p, c)
layer = {"guia": {}, "sombra_chao": dict(SHADOW), "silhueta": {}, "base": {}, "sombra": {}, "luz": {}, "detalhe": {}}
for p, c in F.items():
    layer["silhueta"][p] = T0
    layer["base"][p] = MAT.get(p, c)
    if p in DET:
        layer["detalhe"][p] = c
    elif c != MAT.get(p, c):
        layer["luz" if c in LIGHTS else "sombra"][p] = c
for x in range(W):
    for y in range(H):
        if x % 16 == 0 or y % 16 == 0:
            layer["guia"][(x, y)] = "F04CA8"
NAMES = ["guia", "sombra_chao", "silhueta", "base", "sombra", "luz", "detalhe"]
write_ase(KIT / f"{NAME}.aseprite", W, H, NAMES, [layer], PALETTE, hidden=("guia", "silhueta"))

COMP = dict(SHADOW); COMP.update(F)
write_png(KIT / f"{NAME}.png", W, H, COMP)
write_png(KIT / f"{NAME}_preview_x8.png", W, H, COMP, scale=8, bg=CHAO)

# tiles separados (grade de 16 px) em x4, para ver como quebra no TileMap
G = 2
TW, TH = W + (W // 16 - 1) * G, H + (H // 16 - 1) * G
tp = {}
for (x, y), c in COMP.items():
    tp[(x + (x // 16) * G, y + (y // 16) * G)] = c
for x in range(TW):
    for y in range(TH):
        if (x % (16 + G)) >= 16 or (y % (16 + G)) >= 16:
            tp[(x, y)] = "26262F"
write_png(KIT / f"{NAME}_tiles_x4.png", TW, TH, tp, scale=4, bg=CHAO)

# ===================================================================== escala com o boneco ======
_, _, bpx = read_png(REF / "characters" / "base_body_32" / "char_base_body_32_v3_ref_sheet.png")
BODY = {(x, y): "%02X%02X%02X" % c for (x, y), c in bpx.items() if x < 64 and y < 64}


def stamp(dst, src, dx, dy):
    for (x, y), c in src.items():
        dst[(x + dx, y + dy)] = c


SW, SH = 136, 84
sc = {}
stamp(sc, COMP, 2 - SX, 2 - SY)
stamp(sc, BODY, 112 - 32, 2 + 73 - 56)           # pés na mesma linha de chão da casa
write_png(KIT / f"{NAME}_scale_x3.png", SW, SH, sc, scale=3, bg=CHAO)

# lado a lado com a casa da v0 (mesma escala x3, recorte da cena B)
_, _, vpx = read_png(KIT.parent / "_v0_pintada" / "env_riacho_fundo_b_ref.png")
VX0, VY0, VW, VH = 54, 86, 176, 112
v0 = {(x - VX0, y - VY0): "%02X%02X%02X" % c for (x, y), c in vpx.items()
      if VX0 <= x < VX0 + VW and VY0 <= y < VY0 + VH}
CW, CH = VW + 6 + SW, VH
cmp_ = dict(v0)
stamp(cmp_, BODY, 214 - VX0 - 32, 189 - VY0 - 56)  # boneco ao lado da casa da v0, pés na base da parede (y≈189)
cmp_ = {k: v for k, v in cmp_.items() if k[0] < VW}
for y in range(CH):
    for x in range(VW, VW + 6):
        cmp_[(x, y)] = "1A1515"
stamp(cmp_, sc, VW + 6, VH - SH - 14)
write_png(KIT / f"{NAME}_vs_v0_x3.png", CW, CH, cmp_, scale=3, bg=CHAO)

used = sorted(set(F.values()) | set(SHADOW.values()))
print("cores:", len(used), used)
print("bbox casa:", min(x for x, _ in HOUSE), min(y for _, y in HOUSE), max(x for x, _ in HOUSE), max(y for _, y in HOUSE))
