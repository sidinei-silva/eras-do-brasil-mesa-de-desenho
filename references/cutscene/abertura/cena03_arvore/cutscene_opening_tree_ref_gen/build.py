"""Cena 03 da abertura: "E no meio disso tudo / uma Árvore se erguia". Quadro de cutscene 320x180 (×6 = 1920x1080).
v2: noite de céu estrelado. Duas luzes: a lua, fria, de cima à esquerda (desenha a paisagem, a copa e o lado esquerdo
do tronco) e a fenda dourada no tronco (o destaque; o magenta fica para a ferida da cena 07).
Entre as raízes, três lendas em silhueta: o Saci sentado na raiz com o cachimbo, o Curupira (cabelo de fogo) e a Iara
de costas, sentada na pedra da poça.
Loop de 8 quadros a 8 fps: a fenda pulsa, folhas balançam, faíscas sobem, fumaça, cabelo, poça e estrelas piscam.
Rodar daqui: python3 -B build.py   (escreve em ../ ; lê a paleta B2 de references/palettes/)

Calculado: a queda da luz da fenda, o lado de cada volume que pega a lua, o pincel das raízes e dos cachos.
Bordas tortas vêm de tabelas escritas à mão (JIT, MOTTLE, TRUNK_J, SKY_J, GROUND_J). Céu, estrelas, serra,
caatinga, mandacaru, fenda, veios, lendas, poça, faíscas, fumaça e folhas são postos à mão (ASCII ou listas).
"""
import math
from pathlib import Path
from ase import write_ase, write_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REF = OUT.parents[2]
NAME = "cutscene_opening_tree_ref"
W, H = 320, 180
NF = 8
DUR = 125

GPL = REF / "palettes" / "eras-sertao_b2_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    if line[:1].isdigit() or line[:1] == " ":
        r, g, b = map(int, line.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), line.split("\t", 1)[1] if "\t" in line else ""))
ALLOWED = {h for h, _ in PALETTE}

INK = "1A1515"
WARM_BARK = ["D8B67A", "A8703E", "7C5A3A", "5C3F35"]      # luz da fenda na madeira
WARM_GROUND = ["B89976", "9E7D52", "7C5A3A", "5C3F35"]
WARM_LEAF = ["A3A585", "D8B67A", "A8703E", "7C5A3A"]      # folha por baixo, virada para a fenda
MOON_BARK = ["8E8388", "5E5664", "45383E", "392A31", "221A25"]   # da borda esquerda (lua) à direita (sombra)
MOON_LEAF = ["69705A", "3B4238", "221A25", "1A1515"]
RIM = ["F0E2B6", "D8B67A", "A8703E", "7E3C28", "4A2226", "2E1519", INK]
VEIN = ["F2C14E", "D8B67A", "A8703E", "7E3C28", None, None, None]
DARKER = {"D8B67A": "A8703E", "A8703E": "7C5A3A", "7C5A3A": "5C3F35", "5C3F35": "392A31", "8E8388": "5E5664",
          "5E5664": "45383E", "45383E": "392A31", "392A31": "221A25", "221A25": INK, INK: INK,
          "B89976": "9E7D52", "9E7D52": "7C5A3A"}
LIGHTER = {"A8703E": "D8B67A", "7C5A3A": "A8703E", "5C3F35": "7C5A3A", "45383E": "5E5664", "392A31": "45383E",
           "221A25": "392A31", "5E5664": "8E8388"}
LAST = 6

# ---- luz da fenda ---------------------------------------------------------------------------
SEG = ((106, 96), (106, 120))
R = [9, 18, 29, 42, 57, 74]
JIT = [1, -2, 0, 3, -1, 2, 0, -2, 2, 1, -1, 3, 0, -2, 1, -1]
PULSE = [0, 1.0, 2.0, 2.4, 1.6, 0.6, -0.5, -0.9]
MOTTLE = [
    "343253423342",
    "425334253423",
    "352423342534",
    "234352425323",
    "453234332452",
    "324425243334",
    "433342334243",
    "342433452334",
    "334343343433",
    "343334343343",
    "433343334334",
    "343433343343",
]


def mottle(x, y):
    gx, gy = x / 28.0, y / 16.0
    i, j = int(gx), int(gy)
    tx, ty = gx - i, gy - j
    def v(a, b):
        return int(MOTTLE[min(b, 11)][min(a, 11)]) - 3
    top = v(i, j) * (1 - tx) + v(i + 1, j) * tx
    bot = v(i, j + 1) * (1 - tx) + v(i + 1, j + 1) * tx
    return top * (1 - ty) + bot * ty


def jit(dx, dy):
    a = (math.atan2(dy, dx) / (2 * math.pi)) % 1.0 * 16
    i = int(a); t = a - i
    return JIT[i % 16] * (1 - t) + JIT[(i + 1) % 16] * t


def seg_dist(x, y):
    (x0, y0), (x1, y1) = SEG
    yy = min(max(y, y0), y1)
    return math.hypot(x - x0, y - yy), x - x0, y - yy


def band_d(d, f, j):
    for i, r in enumerate(R):
        k = 0.3 + i * 0.17
        if d < r + j * (0.4 + i * 0.12) + PULSE[f] * k:
            return i
    return LAST


def band(x, y, f, scale=1.0):
    d, dx, dy = seg_dist(x, y)
    return band_d(d * scale + mottle(x, y) * 1.6, f, jit(dx, dy))


def ground_band(x, y, f):
    dx, dy = x - 106, (y - 146) * 2.8      # chão plano: aqui os anéis valem (superfície plana)
    d = math.hypot(math.hypot(dx, dy), 16) - 2 + mottle(x * 1.4, y * 2.5) * 1.4
    return band_d(d, f, jit(dx, dy))


def clamp(b):
    return max(0, min(LAST, b))


def line(p, q):
    (x0, y0), (x1, y1) = p, q
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    out = []
    while True:
        out.append((x0, y0))
        if (x0, y0) == (x1, y1):
            return out
        e2 = 2 * err
        if e2 >= dy:
            err += dy; x0 += sx
        if e2 <= dx:
            err += dx; y0 += sy


def polyline(pts):
    out = []
    for a, b in zip(pts, pts[1:]):
        for p in line(a, b):
            if not out or out[-1] != p:
                out.append(p)
    return out


def ascii_px(rows, ox, oy):
    return {(ox + i, oy + j): ch for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != "."}


# ---- céu de noite ---------------------------------------------------------------------------
# 3 faixas (alto, meio, perto da serra) com a borda torta por coluna de 8 px, escolhida à mão
SKY = ["1F1C3E", "0E2236", "2E3A72"]
SKY_Y = [97, 97]
SKY_J = [0, 2, 3, 1, -1, -2, 0, 3, 4, 2, 0, -1, 1, 3, 2, -1, -3, -1, 1, 2, 0, 1]   # a cada 16 px, à mão


def wave(tab, x, step=16):
    i = x // step; t = (x % step) / step
    return round(tab[i % len(tab)] * (1 - t) + tab[(i + 1) % len(tab)] * t)
SKY_SPECK = [  # cachos pequenos que quebram a borda das faixas (dither à mão, irregular)
    (14, 90, 1), (15, 90, 1), (61, 89, 1), (62, 89, 1), (171, 91, 1), (233, 90, 1), (234, 90, 1),
    (279, 92, 1), (280, 92, 1), (35, 101, 2), (36, 101, 2), (128, 103, 2), (129, 103, 2),
    (214, 101, 2), (215, 101, 2), (262, 104, 1), (263, 104, 1), (300, 103, 2), (301, 103, 2),
]
STARS = [  # (x, y, cor) postas à mão; mais fracas na área da legenda
    (214, 8, "B3ACA2"), (231, 22, "7B7880"), (247, 11, "6E92BE"), (262, 30, "7B7880"), (276, 6, "F0E2B6"),
    (291, 19, "7B7880"), (305, 9, "6E92BE"), (316, 33, "7B7880"), (224, 44, "4B4A55"), (252, 52, "7B7880"),
    (270, 47, "4B4A55"), (298, 41, "7B7880"), (240, 70, "4B4A55"), (285, 64, "4B4A55"), (310, 78, "7B7880"),
    (219, 86, "4B4A55"), (258, 88, "7B7880"), (302, 104, "4B4A55"), (206, 58, "B3ACA2"), (201, 26, "7B7880"),
    (196, 72, "4B4A55"), (188, 88, "7B7880"), (12, 58, "7B7880"), (4, 74, "B3ACA2"), (22, 82, "4B4A55"),
    (38, 66, "7B7880"), (54, 78, "4B4A55"), (64, 56, "7B7880"), (8, 96, "4B4A55"), (150, 62, "7B7880"),
    (166, 76, "4B4A55"), (144, 86, "4B4A55"), (178, 54, "6E92BE"), (244, 100, "4B4A55"),
]
BIG_STARS = [(276, 6), (206, 58), (4, 74)]   # ganham braço em cruz de 1 px num tom mais escuro
TWINKLE = {  # estrela -> cor por quadro
    (247, 11): ["6E92BE", "6E92BE", "7B7880", "4B4A55", "7B7880", "6E92BE", "6E92BE", "6E92BE"],
    (178, 54): ["6E92BE", "7B7880", "4B4A55", "4B4A55", "7B7880", "6E92BE", "6E92BE", "6E92BE"],
    (305, 9): ["6E92BE", "6E92BE", "6E92BE", "6E92BE", "7B7880", "4B4A55", "7B7880", "6E92BE"],
    (64, 56): ["7B7880", "4B4A55", "7B7880", "B3ACA2", "7B7880", "7B7880", "4B4A55", "7B7880"],
}

# ---- serra no horizonte, caatinga e mandacaru ------------------------------------------------
HZ = 126                                   # linha onde começa o chão
HILLS = [(0, 117), (14, 114), (30, 116), (44, 119), (60, 120), (78, 118), (96, 117), (116, 119), (136, 115),
         (152, 110), (168, 106), (182, 103), (196, 106), (212, 110), (228, 113), (246, 111), (262, 108),
         (276, 110), (292, 114), (306, 112), (319, 115)]
HILL_BODY, HILL_LIT = "1F1C3E", "2E3A72"   # encosta virada para a lua: 1 px mais clara
BUSH_A = [
    "....ll.ll.....",
    "..llmlmmlm....",
    ".lmmmmmmmmd...",
    "lmmmmmmmmmmd..",
    ".mmmdmmmmmdd..",
    "..d.dd.dd.....",
]
BUSH_B = [
    "..ll.l...",
    ".lmmlmm..",
    "lmmmmmmd.",
    ".mmdmmdd.",
    "..dd.d...",
]
BUSHES = [  # (forma, x, y, perto?) perto = cores mais claras
    (BUSH_A, 2, 121, True), (BUSH_B, 40, 122, True), (BUSH_A, 160, 121, True), (BUSH_B, 226, 122, False),
    (BUSH_A, 262, 121, False), (BUSH_B, 300, 122, False),
]
MANDACARU_O = (194, 107)
MANDACARU = [
    ".....lm.....",
    "....llmd....",
    "....lmmd....",
    ".l..lmmd....",
    "lmd.lmmd....",
    "lmd.lmmd..l.",
    "lmd.lmmd.lmd",
    "lmd.lmmd.lmd",
    "lmd.lmmd.lmd",
    "lmmmlmmd.lmd",
    ".lmmlmmd.lmd",
    "....lmmdlmmd",
    "....lmmmmmd.",
    "....lmmd....",
    "....lmmd....",
    "....lmmd....",
    "....lmmd....",
    "....lmmd....",
    "...llmmdd...",
]

# ---- chão de noite --------------------------------------------------------------------------
GROUND_NIGHT = ["221A25", "392A31", "45383E"]   # longe -> perto
GROUND_Y = [132, 141]
GROUND_J = [0, 1, -1, 2, 0, -1, 1, 2, -2, 0, 1, -1, 2, 0, -1, 1, 0, 2, -1, 1, 0, -2, 1, 0, 2, -1, 0, 1, -1, 0,
            2, 1, -1, 0, 1, -2, 0, 1, 2, 0]
MOON_PATCH = [  # terra que pega a lua (x0, y, comprimento), à mão
    (6, 168, 5), (7, 169, 3), (58, 172, 6), (60, 173, 3), (150, 170, 4), (176, 166, 7), (178, 167, 4),
    (214, 160, 5), (240, 170, 6), (241, 171, 3), (270, 152, 4), (296, 164, 5), (226, 146, 4), (252, 138, 3),
    (288, 141, 4), (196, 176, 5), (120, 176, 4), (30, 178, 6),
]
GROUND_CRACK = [  # rachaduras e pedrinhas escuras, à mão
    [(220, 166), (223, 167), (225, 167), (226, 169)], [(258, 158), (260, 159), (263, 159)],
    [(186, 172), (188, 171), (191, 172)], [(16, 174), (18, 175), (21, 175)], [(300, 172), (302, 173)],
    [(280, 148), (282, 149)], [(68, 176), (70, 176), (71, 177)],
]
# sombra que a lua faz a Árvore jogar no chão, para a direita e para baixo (y, x0, x1), à mão
MOON_SHADOW = [(146, 128, 152), (147, 129, 162), (148, 131, 172), (149, 133, 181), (150, 135, 189),
               (151, 138, 195), (152, 141, 199), (153, 145, 202), (154, 150, 204), (155, 156, 204),
               (156, 162, 202), (157, 169, 198), (158, 177, 192), (159, 186, 189)]

# ---- tronco ---------------------------------------------------------------------------------
TRUNK_L = [(0, 86), (16, 84), (30, 83), (46, 84), (60, 82), (76, 81), (92, 80), (106, 79), (118, 77), (128, 75),
           (136, 72), (142, 68), (147, 64)]
TRUNK_R = [(0, 126), (16, 127), (30, 129), (46, 128), (60, 130), (76, 131), (92, 132), (106, 133), (118, 135),
           (128, 137), (136, 140), (142, 144), (147, 148)]
TRUNK_J = [0, 1, 1, -1, 0, 2, 1, -1, -2, 0, 1, 0, -1, 2, 0, -1, 1, -2, 0, 1]   # borda torta por 3 linhas, à mão


def edge_at(tab, y):
    for (ya, xa), (yb, xb) in zip(tab, tab[1:]):
        if ya <= y <= yb:
            return round(xa + (xb - xa) * (y - ya) / (yb - ya))
    return None


BOUGHS = [
    ([(94, 50), (86, 42), (76, 35), (64, 29), (50, 24), (34, 20)], [16, 13, 11, 9, 7, 5]),
    ([(118, 48), (128, 40), (140, 33), (154, 28), (168, 24), (182, 21)], [16, 13, 11, 9, 7, 5]),
]
# raízes: tamanhos, ângulos e espessuras diferentes, de trás para a frente
ROOTS = [
    ([(86, 116), (78, 112), (70, 112), (63, 116), (59, 121)], [9, 7, 5, 4, 2]),                 # corcova atrás
    ([(84, 122), (74, 121), (64, 124), (54, 130), (44, 136), (34, 140), (24, 146), (16, 154)],
     [20, 17, 15, 12, 10, 8, 5, 2]),                                                            # longa, à esquerda
    ([(128, 126), (140, 128), (150, 134), (156, 142), (166, 146), (176, 147)], [18, 15, 12, 8, 5, 2]),  # direita, dobra
    ([(94, 138), (92, 147), (86, 153), (84, 160)], [14, 11, 7, 3]),                             # frente, curta e funda
    ([(120, 140), (124, 150), (132, 156), (144, 160), (156, 163)], [9, 7, 5, 3, 2]),            # frente, fina e longa
    ([(108, 146), (110, 152)], [6, 2]),
]

# copa: cachos de folhagem, cada um feito de 3 ou 4 lóbulos (cx, cy, r) postos à mão. Primeiro os de trás.
CANOPY = [
    [(14, 10, 12), (28, 4, 12), (6, 22, 9), (22, 20, 11)],
    [(46, 6, 13), (60, 2, 11), (40, 18, 10), (56, 17, 10)],
    [(80, 4, 12), (96, 0, 13), (88, 14, 10), (72, 15, 8)],
    [(116, 2, 13), (132, 6, 12), (122, 14, 10), (108, 14, 8)],
    [(150, 6, 12), (164, 2, 11), (158, 16, 10), (144, 17, 8)],
    [(182, 10, 11), (194, 16, 8), (178, 21, 9)],
    [(30, 31, 9), (42, 29, 8), (20, 33, 7)],
    [(70, 28, 9), (82, 30, 8), (60, 31, 6)],
    [(130, 28, 9), (142, 30, 8), (153, 28, 7)],
    [(172, 30, 7), (184, 32, 6), (165, 33, 5)],
    [(100, 24, 9), (112, 26, 8), (92, 29, 5)],
    # cachos pendurados, cada um numa altura, para a base da copa não ser reta
    [(10, 40, 6), (16, 46, 4)],
    [(48, 38, 6), (52, 44, 4)],
    [(76, 37, 5)],
    [(86, 36, 4), (88, 41, 3)],
    [(122, 36, 5), (126, 42, 4), (124, 47, 2)],
    [(158, 39, 6), (154, 45, 4)],
    [(174, 40, 4)],
    [(194, 37, 5), (190, 43, 3)],
]
LEAF_EDGE = [0, -1, 1, 0, -2, 1, 0, -1, 1, 0, -1, -2, 1, 0, 1, -1]   # px no raio de cada setor, à mão
LEAF_HI = [  # brilhos de lua nas folhas de cima, cachos de 2 a 3, à mão
    [(8, 2), (9, 2)], [(20, 0), (21, 0), (21, 1)], [(36, 9), (37, 9)], [(50, 0), (51, 0)], [(66, 5), (67, 5)],
    [(84, 0), (85, 0)], [(104, 0), (105, 0), (105, 1)], [(124, 0), (125, 0)], [(140, 2), (141, 2)],
    [(156, 0), (157, 0)], [(174, 2), (175, 2), (175, 3)], [(24, 24), (25, 24)], [(62, 20), (63, 20)],
    [(94, 17), (95, 17)], [(136, 20), (137, 20)], [(186, 22), (187, 22)], [(32, 23), (33, 23)],
    [(64, 21), (65, 21)], [(124, 20), (125, 20)], [(168, 24), (169, 24)],
]
CLEFT_O = (97, 86)
CLEFT = [  # rachadura que anda em zigue-zague, mais larga no alto do meio, beiço torto
    ".........l.......",
    ".........l.......",
    "........lgl......",
    "........lgl......",
    ".......lgl.......",
    ".......lgl.......",
    "......lggl.......",
    "......lgl........",
    ".....lggl........",
    ".....lgggl.......",
    "......lggl.......",
    "......lgggl......",
    ".......lgggl.....",
    ".......lggggl....",
    "......lgggggl....",
    "......lggggggl...",
    ".....lggggggl....",
    ".....lgggggl.....",
    "....lggggggl.....",
    "....lgggggggl....",
    ".....lggggggl....",
    ".....lgggggggl...",
    "......lggggggl...",
    "......lgggggl....",
    ".....lgggggl.....",
    ".....lggggl......",
    "....lgggggl......",
    "....lggggl.......",
    ".....lgggl.......",
    ".....lggggl......",
    "......lgggl......",
    "......lggggl.....",
    ".......lgggl.....",
    ".......lggl......",
    "......lggl.......",
    "......lgl........",
    ".....lggl........",
    ".....lgl.........",
    "......lgl........",
    "......lggl.......",
    ".......lgl.......",
    ".......lgl.......",
    "........lgl......",
    "........lgl......",
    ".........l.......",
    ".........l.......",
]

SACI = [
    ".p...........",
    ".pp..........",
    "..pp.........",
    "..pppq.......",
    "..ppppq......",
    "..kkkkkr.....",
    "..kkkkkkr....",
    "..kkkkkkkr...",
    "...kkkkkkkkee",
    "...kkkkkr.kk.",
    "....kkkr.....",
    "...kkkkkr....",
    "..kkkkkkkr...",
    "..kkkkkkkkr..",
    "..kkkkkkkkkr.",
    "...kkkkkkkkr.",
    ".........kr..",
    ".........kr..",
    ".........kr..",
    ".........kkr.",
]

CURU = [
    "...kkkkk...",
    "..rkkkkkk..",
    ".rkkkkkkk..",
    "..rkkkkkk..",
    "...rkkkk...",
    "....kkk....",
    "..rkkkkkk..",
    ".rkkkkkkkk.",
    ".rkkkkkkkk.",
    "rk.kkkkkk.k",
    "rk.kkkkkk.k",
    "rk.kkkkkk.k",
    ".r.kkkkkk.k",
    "...kkkkkk..",
    "...kkkkkk..",
    "...kkk.kk..",
    "...kk..kk..",
    "...rk..kk..",
    "...rk..kk..",
    "...rk..kk..",
    "...rk..kk..",
    "...rkkkkkkk",
    "...kkkkkkkk",
]
# cabelo de fogo, 8 quadros à mão; linha de baixo encosta no topo da cabeça (y 127)

CURU_HAIR = [
    ["....r..", "...rr..", "..ryr.r", ".ryyrr.", ".ryyyr.", "rrrrrr."],
    ["...r...", "...rr.r", "..ryrr.", ".ryyyr.", ".ryyyr.", "rrrrrr."],
    ["..r..r.", "..rr.r.", "..ryrr.", ".ryyyr.", "rryyyr.", "rrrrrr."],
    [".....r.", "..r.rr.", "..ryyr.", ".ryyyr.", ".ryyrr.", "rrrrrr."],
    ["....r..", "....rr.", "..rryr.", ".ryyyr.", ".ryyyr.", "rrrrrr."],
    ["...r...", "..rr..r", "..ryrr.", ".ryyr..", ".ryyyr.", "rrrrrr."],
    ["..r....", "..rr...", ".rryr.r", ".ryyrr.", "rryyyr.", "rrrrrr."],
    ["...r...", "...rr..", "..ryr.r", ".ryyyr.", ".ryyyr.", "rrrrrr."],
]

POOL_GLINT = [  # coluna de reflexo da fenda atrás da Iara e brilhos soltos na frente
    [(50, 147, 5, "F2C14E"), (47, 149, 4, "D8B67A"), (55, 150, 3, "D8B67A"), (44, 152, 3, "A8703E"),
     (58, 153, 3, "A8703E"), (30, 158, 3, "A8703E"), (24, 161, 2, "7E3C28")],
    [(49, 147, 6, "F2C14E"), (46, 149, 5, "D8B67A"), (56, 150, 2, "D8B67A"), (43, 152, 3, "A8703E"),
     (58, 154, 3, "A8703E"), (31, 158, 2, "A8703E"), (23, 161, 3, "7E3C28")],
    [(49, 147, 6, "F0E2B6"), (46, 149, 5, "F2C14E"), (55, 150, 3, "D8B67A"), (44, 152, 4, "D8B67A"),
     (57, 153, 3, "A8703E"), (29, 158, 3, "A8703E"), (24, 161, 2, "7E3C28")],
    [(50, 147, 5, "F0E2B6"), (47, 149, 4, "F2C14E"), (54, 150, 4, "D8B67A"), (45, 152, 3, "D8B67A"),
     (58, 153, 2, "A8703E"), (30, 159, 3, "A8703E"), (25, 161, 2, "7E3C28")],
    [(50, 147, 5, "F2C14E"), (48, 149, 4, "F2C14E"), (55, 150, 3, "D8B67A"), (44, 152, 3, "D8B67A"),
     (57, 154, 3, "A8703E"), (31, 158, 3, "A8703E"), (23, 161, 3, "7E3C28")],
    [(51, 147, 4, "F2C14E"), (47, 149, 4, "D8B67A"), (56, 150, 2, "D8B67A"), (43, 152, 3, "A8703E"),
     (58, 153, 3, "A8703E"), (30, 158, 2, "A8703E"), (24, 161, 3, "7E3C28")],
    [(50, 147, 4, "D8B67A"), (47, 149, 3, "D8B67A"), (55, 150, 2, "A8703E"), (44, 152, 2, "A8703E"),
     (57, 154, 2, "A8703E"), (29, 158, 3, "7E3C28"), (24, 162, 2, "7E3C28")],
    [(50, 147, 5, "D8B67A"), (47, 149, 4, "D8B67A"), (55, 150, 3, "D8B67A"), (44, 152, 3, "A8703E"),
     (58, 153, 2, "A8703E"), (30, 158, 3, "A8703E"), (23, 161, 2, "7E3C28")],
]


MOTES = [  # por quadro: (x, y, cor da cabeça, cor da cauda ou None)
    [(80, 117, "A8703E", None), (91, 71, "A8703E", None)],
    [(80, 115, "D8B67A", "A8703E"), (120, 89, "A8703E", None)],
    [(79, 112, "F2C14E", "D8B67A"), (121, 86, "D8B67A", "A8703E")],
    [(79, 109, "D8B67A", "A8703E"), (121, 83, "F2C14E", "D8B67A"), (132, 124, "A8703E", None)],
    [(80, 107, "A8703E", None), (122, 81, "D8B67A", "A8703E"), (132, 121, "D8B67A", "A8703E")],
    [(122, 79, "A8703E", None), (133, 118, "F2C14E", "D8B67A"), (92, 80, "A8703E", None)],
    [(133, 115, "D8B67A", "A8703E"), (91, 77, "D8B67A", "A8703E")],
    [(132, 113, "A8703E", None), (91, 74, "D8B67A", "A8703E")],
]
EMBER = ["F2C14E", "F2C14E", "C9402E", "C9402E", "F2C14E", "F2C14E", "F2C14E", "C9402E"]
SMOKE = [  # fumaça do cachimbo: cachos de 2 px que sobem e somem, à mão
    [(65, 87), (65, 86), (66, 82), (67, 82), (67, 78)],
    [(65, 86), (66, 85), (66, 81), (67, 80), (68, 77)],
    [(65, 87), (66, 84), (66, 83), (67, 79), (68, 79)],
    [(65, 86), (65, 85), (67, 82), (67, 81), (68, 77)],
    [(65, 87), (66, 85), (66, 84), (67, 80), (68, 78)],
    [(66, 86), (66, 85), (67, 82), (68, 81)],
    [(65, 87), (65, 86), (67, 83), (67, 82), (68, 79)],
    [(65, 86), (66, 85), (66, 82), (67, 81), (67, 78)],
]
SMOKE_COL = ["8E8388", "5E5664", "5E5664", "45383E", "45383E"]

# rachaduras escuras da casca (veio da madeira, sem luz), à mão
FISSURES = [
    [(91, 34), (92, 46), (91, 60), (90, 74), (91, 88), (89, 102), (88, 116)],
    [(97, 40), (97, 52), (98, 64), (96, 78)],
    [(116, 36), (117, 48), (118, 60), (117, 72), (119, 86), (120, 100), (121, 112)],
    [(123, 44), (124, 58), (125, 70), (124, 82)],
    [(94, 96), (93, 108)], [(95, 122), (94, 133)],
    [(116, 118), (117, 130)],
    [(110, 46), (110, 56)],
]
# placas de casca que pegam luz (1 tom mais claro), cachos de 2 a 3
BARK_LIGHT = [[(99, 82), (100, 82), (100, 83)], [(112, 86), (113, 86)], [(94, 66), (95, 66)],
              [(114, 68), (114, 69)], [(108, 140), (109, 140), (110, 141)], [(96, 128), (97, 128)],
              [(119, 122), (119, 123)], [(102, 60), (103, 60)]]


VEINS = [
    [(106, 84), (105, 83), (105, 79), (104, 75), (104, 71), (103, 67), (102, 63), (100, 59), (99, 55),
     (97, 51), (94, 47), (91, 44)],
    [(105, 79), (107, 75), (109, 71), (110, 67), (112, 63), (114, 59), (116, 55), (119, 51), (122, 47)],
    [(106, 132), (105, 134), (103, 137), (100, 139), (96, 141), (92, 142), (87, 143)],
    [(107, 131), (109, 135), (113, 138), (118, 139), (123, 140), (128, 141)],
    [(101, 110), (98, 112), (96, 115), (94, 117)],
    [(112, 104), (115, 102), (118, 101), (120, 99)],
    [(84, 119), (78, 120), (72, 121), (66, 124), (60, 127)],        # na raiz da esquerda
    [(128, 121), (133, 124), (138, 127), (143, 130), (148, 134)],  # na raiz da direita
]

SACI_O = (68, 99)
CURU_O = (146, 128)
CURU_HAIR_O = (CURU_O[0] + 1, CURU_O[1] - 6)
CLEFT_PX = ascii_px(CLEFT, *CLEFT_O)

# Iara maior, de costas, sentada na pedra, olhando a Árvore. w: borda fria da poça (forte), v: fria fraca,
# r: borda quente da fenda
IARA_O = (32, 133)
IARA = [
    "............kkk..........",
    "...........kkkkk.........",
    "..........wkkkkkr........",
    "..........wkkkkkkr.......",
    "..........wkkkkkkr.......",
    "...........vkkkkr........",
    "..........wkkkkkkr.......",
    ".........wkkkkkkkkr......",
    "........wkkkkkkkkkkr.....",
    "........wkkkkkkkkkkkr....",
    ".......wkkkkkkkkkk.kkr...",
    ".......wkkkkkkkkkk..kkr..",
    "........wkkkkkkkkr...kkr.",
    "........vkkkkkkkkr....kkr",
    ".........vkkkkkkkr....kk.",
    "........vkkkkkkkkkr......",
    ".......wkkkkkkkkkkr......",
    ".....wwkkkkkkkkkkr.......",
    "...wwkkkkkkkkkkr.........",
    ".wwkkkkkkkkkr............",
    "wkkkkkkk.................",
    "kkkk.....................",
]
STONE_O = (38, 150)
STONE = [  # pedra da Iara: 'a' topo na lua, 'b' face, 'c' sombra à direita e embaixo
    "....aaaaaaa....",
    "..aaaaaaaaaab..",
    ".abbbbbbbbbbbb.",
    "abbbbbbbbbbbbbc",
    "bbbbbbbbbbbbccc",
    ".bbbbbbbbbcccc.",
]
TAIL_FIN_O = (21, 147)
TAIL_FIN = [
    "w...k",
    "wk.kk",
    ".wkk.",
    "..k..",
]
POOL = [  # (y, x0, x1), à mão
    (146, 42, 56), (147, 37, 62), (148, 34, 66), (149, 32, 68), (150, 31, 69), (151, 30, 69), (152, 28, 68),
    (153, 25, 66), (154, 22, 63), (155, 20, 60), (156, 18, 58), (157, 17, 56), (158, 16, 54), (159, 16, 51),
    (160, 16, 49), (161, 17, 47), (162, 18, 45), (163, 20, 42), (164, 23, 38), (165, 27, 33),
]
POOL_SET = {(x, y) for y, x0, x1 in POOL for x in range(x0, x1 + 1)}
WATER = ["2E7F8E", "1B4A68", "0E2236"]
POOL_SKY = [(22, 158, 4), (27, 161, 3), (18, 156, 2), (36, 163, 3)]   # o céu e a lua refletidos (frio), à mão

# chão perto da Árvore: pedrinhas e rachaduras (1 tom mais claro / mais escuro)
GROUND_UP = [[(76, 158), (77, 158)], [(140, 166), (141, 166), (141, 165)], [(110, 162), (111, 162)],
             [(160, 158), (161, 158)], [(86, 170), (87, 170), (88, 171)]]
GROUND_DN = [[(84, 152), (85, 153), (87, 153), (88, 154)], [(126, 168), (127, 169), (129, 169)],
             [(66, 162), (67, 163)], [(112, 172), (113, 172), (115, 173)]]

TUFTS = [  # cachos de folha pendurados: topo preso, ponta balança (desvio por quadro, à mão)
    (28, 38, ["kk.", "kkk", ".kk", ".k."], [0, 0, 1, 1, 1, 0, 0, 0]),
    (64, 35, [".kk", "kkk", "kk.", "k..", "k.."], [0, -1, -1, 0, 0, 0, 1, 0]),
    (139, 37, ["kkk", ".kk", ".kk", "..k"], [0, 0, 0, 1, 1, 1, 0, 0]),
    (182, 36, ["kk", "kk", "k.", "k.", "k."], [1, 0, 0, 0, -1, -1, 0, 1]),
    (15, 49, ["kk", "kk", ".k"], [0, 1, 1, 0, 0, -1, 0, 0]),
    (53, 47, ["kk", ".k"], [0, 0, -1, -1, 0, 0, 1, 1]),
    (156, 48, ["kk", "k.", "k."], [0, 0, 0, 1, 1, 0, 0, -1]),
]


# ---- formas ---------------------------------------------------------------------------------
def trunk_px():
    return {(x, y) for y in range(0, 148) for x in range(edge_at(TRUNK_L, y), edge_at(TRUNK_R, y) + 1)}


TRUNK = trunk_px()


def thick_path(pts, widths):
    """Galho/raiz grosso. {(x,y): lado}: 'top' (pega a lua), 'mid', 'bot' (sombra), 'edge' (linha de baixo)."""
    px = {}
    rank = {"top": 0, "mid": 1, "bot": 2}
    for (a, wa), (b, wb) in zip(zip(pts, widths), zip(pts[1:], widths[1:])):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        n = max(1, int(L * 4))
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        if ny < 0:
            nx, ny = -nx, -ny
        for s in range(n + 1):
            t = s / n
            cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            h = (wa + (wb - wa) * t) / 2
            for x in range(int(cx - h - 1), int(cx + h + 2)):
                for y in range(int(cy - h - 1), int(cy + h + 2)):
                    ox, oy = x + 0.5 - cx, y + 0.5 - cy
                    if ox * ox + oy * oy <= h * h:
                        o = ox * nx + oy * ny
                        side = "bot" if o > h * 0.3 else ("top" if o < -h * 0.4 else "mid")
                        prev = px.get((x, y))
                        if prev is None or rank[side] < rank[prev]:
                            px[(x, y)] = side
    for (x, y) in list(px):
        if (x, y + 1) not in px:
            px[(x, y)] = "edge"
    return px


BOUGH_PX = [thick_path(p, w) for p, w in BOUGHS]
ROOT_PX = [thick_path(p, w) for p, w in ROOTS]
SIDE_W = {"top": 0, "mid": 0, "bot": 1, "edge": 2}
SIDE_MOON = {"top": "5E5664", "mid": "45383E", "bot": "392A31", "edge": "221A25"}
FIS_SET = {p for pts in FISSURES for p in polyline(pts)}


def wood_color(x, y, side, f, scale=1.0):
    b = band(x, y, f, scale) + SIDE_W[side]
    return WARM_BARK[b] if b <= 3 else SIDE_MOON[side]


# casca do lado da lua: sulcos que pegam a lua ('l', 1 tom mais claro) e lascas marrons ('b'), postos à mão.
# (distância da borda esquerda, y de cima, y de baixo)
MOON_STROKES_L = [
    (1, 54, 66), (0, 70, 78), (2, 80, 95), (1, 98, 108), (0, 112, 118),
    (4, 50, 58), (5, 60, 72), (4, 76, 84), (6, 88, 100), (5, 104, 112), (4, 114, 120),
    (8, 56, 62), (9, 66, 80), (8, 86, 92), (10, 96, 106), (9, 110, 116),
    (12, 52, 60), (13, 70, 76), (12, 84, 94), (13, 100, 104),
]
MOON_STROKES_B = [
    (3, 63, 66), (6, 74, 77), (7, 82, 86), (3, 106, 109), (11, 62, 66), (10, 78, 83), (14, 88, 92),
    (7, 114, 118), (11, 108, 112), (2, 72, 74), (14, 64, 68), (6, 92, 94),
]
MOON_L_SET = {(dx, y) for dx, a, b in MOON_STROKES_L for y in range(a, b + 1)}
MOON_B_SET = {(dx, y) for dx, a, b in MOON_STROKES_B for y in range(a, b + 1)}
MOON_TEX = [(2, "5E5664"), (8, "45383E"), (14, "392A31")]   # tom de base por distância da borda
MOON_UP = {"5E5664": "8E8388", "45383E": "5E5664", "392A31": "45383E"}


def trunk_color(x, y, f):
    xl, xr = edge_at(TRUNK_L, y), edge_at(TRUNK_R, y)
    rad = (xr - xl) / 2
    cx = (xl + xr) / 2
    u = (x - xl) / (xr - xl)
    j = TRUNK_J[(y // 3) % len(TRUNK_J)]
    # luz da fenda: distância medida pela volta do cilindro (some rápido para os lados) e pelo comprido do tronco
    th = math.asin(max(-1, min(1, (x + 0.5 - cx) / rad)))
    thc = math.asin(max(-1, min(1, (106 - cx) / rad)))
    s = abs(th - thc) * rad
    dy = max(0, abs(y - 108) - 21)
    wd = math.hypot(s * 1.3, dy * 0.9) + j * 0.9 + mottle(x, y) * 0.7 - PULSE[f] * 0.7
    lv = 0 if wd < 6 else 1 if wd < 11 else 2 if wd < 16 else 3 if wd < 22 else None
    if lv is not None:
        if u > 0.8:
            lv += 1                        # o lado direito vira para longe da fenda e da lua
        if lv <= 3:
            return WARM_BARK[lv]
    # lua: casca riscada no lado esquerdo, entre a copa e o pé
    dxl = x - xl
    if 46 <= y <= 122 and dxl <= 14 + (j > 0):
        base = next((c for lim, c in MOON_TEX if dxl <= lim + (j < 0)), "392A31")
        if (dxl, y) in MOON_B_SET:
            return "5C3F35"
        if (dxl, y) in MOON_L_SET:
            return MOON_UP[base]
        return base
    # lua: cilindro de cima à esquerda
    uu = u + j * 0.025
    m = 0 if uu < 0.035 else 1 if uu < 0.17 else 2 if uu < 0.5 else 3 if uu < 0.8 else 4
    if y < 52:
        m = min(4, m + 1)                  # a copa tapa a lua no alto do tronco
    if y >= 118:
        m = min(4, m + 1)
    if y >= 138:
        m = min(4, m + 1)
    return MOON_BARK[m]


def canopy_layer(f):
    px = {}
    for lobes in CANOPY:
        ccx = sum(l[0] for l in lobes) / len(lobes)
        ccy = sum(l[1] for l in lobes) / len(lobes)
        cr = max(math.hypot(l[0] - ccx, l[1] - ccy) + l[2] for l in lobes)
        for lx, ly, lr in lobes:
            for y in range(ly - lr, ly + lr + 1):
                for x in range(lx - lr, lx + lr + 1):
                    dx, dy = x + 0.5 - lx, y + 0.5 - ly
                    a = (math.atan2(dy, dx) / (2 * math.pi)) % 1.0 * 16
                    rr = lr + LEAF_EDGE[(int(a) + lx // 3) % 16]
                    if dx * dx + dy * dy > rr * rr:
                        continue
                    nx, ny = (x + 0.5 - ccx) / cr, (y + 0.5 - ccy) / cr
                    # cada lóbulo é uma bola: luz no alto à esquerda, sombra embaixo à direita (sem faixa reta)
                    lit = math.hypot(dx + lr * 0.4, dy + lr * 0.5) < lr * 0.72
                    shade = math.hypot(dx - lr * 0.45, dy - lr * 0.55) < lr * 0.78
                    k = 1 if lit else (2 if shade else 1.5)
                    k += 0.6 if ny > 0.2 else (-0.6 if ny < -0.35 else 0)   # o cacho todo também tem lado
                    c = MOON_LEAF[max(0, min(3, round(k - 0.01)))]
                    if lit and ny < -0.35 and math.hypot(dx + lr * 0.45, dy + lr * 0.55) < lr * 0.4:
                        c = MOON_LEAF[0]
                    # por baixo, virado para a fenda: luz dourada
                    if ny > 0.25 and dy > 0:
                        wb = band(x, y, f, 0.55)
                        if 1 <= wb <= 2:
                            c = WARM_LEAF[wb]
                    px[(x, y)] = c
    for pts in LEAF_HI:
        for p in pts:
            if px.get(p) in (MOON_LEAF[0], MOON_LEAF[1]):
                px[p] = "A3A585" if px[p] == MOON_LEAF[0] else MOON_LEAF[0]
    for tx, ty, rows, sway in TUFTS:
        s = sway[f]
        for j, row in enumerate(rows):
            off = 0 if j < 2 else s
            for i, ch in enumerate(row):
                if ch != ".":
                    x, y = tx + i + off, ty + j
                    wb = band(x, y, f, 0.55)
                    px[(x, y)] = WARM_LEAF[wb] if 1 <= wb <= 2 and j else MOON_LEAF[2 if j < 2 else 3]
    return px


def frame_layers(f):
    ceu, hor, chao, tronco, copa, raizes, veios, lendas, part = {}, {}, {}, {}, {}, {}, {}, {}, {}
    # céu
    for y in range(HZ):
        for x in range(W):
            j = wave(SKY_J, x)
            ceu[(x, y)] = SKY[0] if y < SKY_Y[0] + j else (SKY[1] if y < SKY_Y[1] + j else SKY[2])
    for x, y, i in SKY_SPECK:
        ceu[(x, y)] = SKY[i]
    for x, y, c in STARS:
        ceu[(x, y)] = TWINKLE.get((x, y), [c] * NF)[f]
    for x, y in BIG_STARS:
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ceu[(x + d[0], y + d[1])] = "4B4A55"
    # serra
    for (xa, ya), (xb, yb) in zip(HILLS, HILLS[1:]):
        for x in range(xa, xb + 1):
            top = round(ya + (yb - ya) * (x - xa) / (xb - xa))
            for y in range(top, HZ):
                hor[(x, y)] = HILL_BODY
            if yb > ya:                    # encosta que desce para a direita está virada para a lua
                hor[(x, top)] = HILL_LIT
    for shape, bx, by, near in BUSHES:
        cmap = {"l": "69705A", "m": "3B4238", "d": "221A25"} if near else {"l": "3B4238", "m": "221A25", "d": "221A25"}
        for (x, y), ch in ascii_px(shape, bx, by).items():
            hor[(x, y)] = cmap[ch]
    for (x, y), ch in ascii_px(MANDACARU, *MANDACARU_O).items():
        hor[(x, y)] = {"l": "69705A", "m": "3B4238", "d": "221A25"}[ch]
    # chão: perto da Árvore, a luz da fenda (anéis: é superfície plana); longe, a lua
    for y in range(HZ, H):
        for x in range(W):
            j = wave(GROUND_J, x, 12)
            night = GROUND_NIGHT[0] if y < GROUND_Y[0] + j else (GROUND_NIGHT[1] if y < GROUND_Y[1] + j else GROUND_NIGHT[2])
            b = ground_band(x, y, f)
            chao[(x, y)] = WARM_GROUND[b] if b <= 3 else night
    for x0, y, n in MOON_PATCH:
        for x in range(x0, x0 + n):
            if chao[(x, y)] in GROUND_NIGHT:
                chao[(x, y)] = "5E5664"
    for pts in GROUND_CRACK:
        for p in pts:
            chao[p] = DARKER[chao[p]]
    for y, x0, x1 in MOON_SHADOW:
        for x in range(x0, x1 + 1):
            if ground_band(x, y, f) >= 3:
                chao[(x, y)] = DARKER.get(chao[(x, y)], chao[(x, y)]) if chao[(x, y)] in WARM_GROUND else "221A25"
    for grp, d in ((GROUND_UP, LIGHTER), (GROUND_DN, DARKER)):
        for pts in grp:
            for p in pts:
                chao[p] = d.get(chao[p], chao[p])
    for y, x0, x1 in POOL:
        for x in range(x0, x1 + 1):
            edge = x in (x0, x1) or y in (146, 165)
            b = ground_band(x, y, f)
            chao[(x, y)] = WATER[2] if edge else (WATER[0] if b <= 2 else WATER[1])
    for x0, y, n in POOL_SKY:
        for x in range(x0, x0 + n):
            chao[(x, y)] = "6E92BE"
    for x0, y, n, c in POOL_GLINT[f]:
        for x in range(x0, x0 + n):
            chao[(x, y)] = c
    # tronco
    for (x, y) in TRUNK:
        tronco[(x, y)] = trunk_color(x, y, f)
    for (x, y) in FIS_SET:
        if (x, y) in TRUNK:
            tronco[(x, y)] = DARKER[DARKER[tronco[(x, y)]]]
            q = (x + 1, y) if x > 106 else (x - 1, y)   # parede da rachadura virada para a fenda pega luz
            if q in TRUNK and q not in FIS_SET and tronco[q] in WARM_BARK:
                tronco[q] = LIGHTER.get(tronco[q], tronco[q])
    for bp in BOUGH_PX:
        for (x, y), side in bp.items():
            if 0 <= y < H:
                c = wood_color(x, y, side, f, 0.9)
                tronco[(x, y)] = DARKER.get(c, c) if c not in WARM_BARK else c   # embaixo da copa, pouca lua
    # copa
    copa.update(canopy_layer(f))
    # raízes e a oclusão que cada uma joga no chão
    for rp in ROOT_PX:
        for (x, y), side in rp.items():
            raizes[(x, y)] = wood_color(x, y, side, f)
        for (x, y), side in rp.items():
            if side == "edge":
                q = (x, y + 1)
                if q in chao and q not in POOL_SET and q not in rp:
                    chao[q] = DARKER.get(chao[q], chao[q])
    # fenda e veios
    for (x, y), ch in CLEFT_PX.items():
        if ch == "l":
            veios[(x, y)] = "7E3C28"
        else:
            row = [xx for (xx, yy), cc in CLEFT_PX.items() if yy == y and cc == "g"]
            mid = (min(row) + max(row)) / 2
            e = abs(x - mid) * 1.6 + max(0, abs(y - 106) - 10) * 0.14 - PULSE[f] * 0.55
            veios[(x, y)] = "F0E2B6" if e < 2.2 else ("F2C14E" if e < 4.0 else "D8B67A")
    for pts in VEINS:
        for x, y in polyline(pts):
            if (x, y) in CLEFT_PX:
                continue
            c = VEIN[band(x, y, f, 1.35)]
            if c and ((x, y) in tronco or (x, y) in raizes):
                veios[(x, y)] = c
    # lendas
    def put(rows, o, cmap):
        for (x, y), ch in ascii_px(rows, *o).items():
            lendas[(x, y)] = RIM[clamp(band(x, y, f) - 1)] if ch == "r" else cmap[ch]
    for (x, y), ch in ascii_px(STONE, *STONE_O).items():
        lendas[(x, y)] = {"a": "7B7880", "b": "4B4A55", "c": "26262F"}[ch]
    for x in range(STONE_O[0] + 6, STONE_O[0] + 17):   # sombra da pedra na poça/chão, para a direita
        p = (x, STONE_O[1] + 6)
        lendas[p] = "0E2236" if p in POOL_SET else "221A25"
    put(IARA, IARA_O, {"k": INK, "w": "78C2B8", "v": "2E7F8E"})
    put(TAIL_FIN, TAIL_FIN_O, {"k": INK, "w": "78C2B8"})
    put(SACI, SACI_O, {"k": INK, "p": "6E1C22", "q": "C9402E", "e": EMBER[f]})
    put(CURU, CURU_O, {"k": INK})
    for (x, y), ch in ascii_px(CURU_HAIR[f], *CURU_HAIR_O).items():
        lendas[(x, y)] = {"r": "C9402E", "y": "F2C14E"}[ch]
    # partículas
    for x, y, c, t in MOTES[f]:
        part[(x, y)] = c
        if t:
            part[(x, y + 1)] = t
    for i, (x, y) in enumerate(SMOKE[f]):
        part[(x - 52 + SACI_O[0], y - 82 + SACI_O[1])] = SMOKE_COL[min(i, 4)]
    return dict(ceu=ceu, horizonte=hor, chao=chao, tronco=tronco, copa=copa, raizes=raizes, veios=veios,
                lendas=lendas, particulas=part)


def guide():
    g = {}
    c = "F04CA8"
    for y in range(H):
        g[(107, y)] = c; g[(213, y)] = c
    for x in range(W):
        g[(x, 60)] = c; g[(x, 120)] = c
    for x in range(210, 311):
        g[(x, 20)] = c; g[(x, 160)] = c
    for y in range(20, 161):
        g[(210, y)] = c; g[(310, y)] = c
    for d in range(-3, 4):
        g[(106 + d, 108)] = c; g[(106, 108 + d)] = c
    return g


LAYERS = ["ceu", "horizonte", "chao", "tronco", "copa", "raizes", "veios", "lendas", "particulas", "guia"]


def compose(layers):
    out = {}
    for name in LAYERS:
        if name != "guia":
            out.update(layers.get(name, {}))
    return out


def main():
    frames = []
    for f in range(NF):
        fr = frame_layers(f)
        fr["guia"] = guide() if f == 0 else {}
        frames.append(fr)
    for fr in frames:
        for name, px in fr.items():
            bad = {c for c in px.values() if c not in ALLOWED}
            assert not bad, (name, bad)
    write_ase(OUT / f"{NAME}.aseprite", W, H, LAYERS, frames, PALETTE, hidden=("guia",),
              tags=(("tree_loop", 0, NF - 1),), dur=DUR)
    tmp = HERE / "_frames"
    tmp.mkdir(exist_ok=True)
    for f, fr in enumerate(frames):
        write_png(tmp / f"f{f}.png", W, H, compose(fr))
    print("ok", OUT / f"{NAME}.aseprite")


if __name__ == "__main__":
    main()
