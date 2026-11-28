"""Cena 03 da abertura: "E no meio disso tudo / uma Árvore se erguia". Quadro de cutscene 320x180 (×6 = 1920x1080).
A Árvore imensa e antiga, de noite; a luz sai de uma fenda no tronco (dourado: a vida; o magenta fica guardado para a
ferida da cena 07). Entre as raízes, três lendas em silhueta: o Saci sentado na raiz com o cachimbo, o Curupira no vão
da raiz da direita (cabelo de fogo) e a Iara de costas, na beira de uma poça.
Loop de 8 quadros a 8 fps: a fenda pulsa, os cachos de folha balançam, faíscas sobem, a fumaça do cachimbo sobe,
o cabelo do Curupira tremula e a poça brilha.
Rodar daqui: python3 -B build.py   (escreve em ../ ; lê a paleta B2 de references/palettes/)

Mesma fórmula da lamparina: o único cálculo é a queda da luz (distância até a fenda), com bordas tortas escolhidas à
mão (JIT, MOTTLE) e o pulso de cada quadro escolhido à mão (PULSE). Forma do tronco, raízes, copa, fenda, veios,
lendas, faíscas, fumaça, cabelo, folhas e reflexos são listas de pontos ou linhas ASCII postas à mão.
"""
import math
from pathlib import Path
from ase import write_ase, write_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REF = OUT.parents[2]                       # references/
NAME = "cutscene_opening_tree_ref"
W, H = 320, 180
NF = 8
DUR = 125                                  # ms (8 fps)

GPL = REF / "palettes" / "eras-sertao_b2_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    if line[:1].isdigit() or line[:1] == " ":
        r, g, b = map(int, line.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), line.split("\t", 1)[1] if "\t" in line else ""))
ALLOWED = {h for h, _ in PALETTE}

INK = "1A1515"
# rampas sob a luz da fenda (índice 0 = mais perto). Quente perto, fria longe, até o preto.
BARK = ["D8B67A", "A8703E", "7C5A3A", "5C3F35", "45383E", "221A25", INK]
GROUND = ["B89976", "9E7D52", "7C5A3A", "5C3F35", "45383E", "221A25", INK]
LEAF = ["A3A585", "69705A", "3B4238", "3B4238", "392A31", "221A25", INK]
AIR = ["392A31", "392A31", "221A25", "221A25", INK, INK, INK]
RIM = ["F0E2B6", "D8B67A", "A8703E", "7E3C28", "4A2226", "2E1519", INK]   # borda de luz nas silhuetas
VEIN = ["F2C14E", "D8B67A", "A8703E", "7E3C28", None, None, None]        # None: o veio some na casca
LAST = 6

# ---- luz ------------------------------------------------------------------------------------
SEG = ((106, 96), (106, 120))             # a fenda: a luz sai de um segmento, não de um ponto
R = [9, 18, 29, 42, 57, 74]
JIT = [1, -2, 0, 3, -1, 2, 0, -2, 2, 1, -1, 3, 0, -2, 1, -1]
PULSE = [0, 1.0, 2.0, 2.4, 1.6, 0.6, -0.5, -0.9]   # sobe devagar, cai mais rápido; 7 -> 0 sem salto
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
        k = 0.3 + i * 0.17                 # borda de dentro quase parada, a de fora pulsa mais
        if d < r + j * (0.4 + i * 0.12) + PULSE[f] * k:
            return i
    return LAST


def band(x, y, f, scale=1.0):
    d, dx, dy = seg_dist(x, y)
    return band_d(d * scale + mottle(x, y) * 1.6, f, jit(dx, dy))


def ground_band(x, y, f):
    dx, dy = x - 106, (y - 146) * 2.8      # chão visto de cima e de frente: profundidade encurtada
    d = math.hypot(math.hypot(dx, dy), 16) - 2 + mottle(x * 1.4, y * 2.5) * 1.4
    return band_d(d, f, jit(dx, dy))


def clamp(b):
    return max(0, min(LAST, b))


# ---- traço: linha de pixel em pixel entre pontos postos à mão -------------------------------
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


# ---- tronco: bordas escolhidas à mão (y: x), ligadas em reta ---------------------------------
TRUNK_L = [(0, 86), (16, 84), (30, 83), (46, 84), (60, 82), (76, 81), (92, 80), (106, 79), (118, 77), (128, 75),
           (136, 72), (142, 68), (147, 64)]
TRUNK_R = [(0, 126), (16, 127), (30, 129), (46, 128), (60, 130), (76, 131), (92, 132), (106, 133), (118, 135),
           (128, 137), (136, 140), (142, 144), (147, 148)]


def edge_at(tab, y):
    for (ya, xa), (yb, xb) in zip(tab, tab[1:]):
        if ya <= y <= yb:
            return round(xa + (xb - xa) * (y - ya) / (yb - ya))
    return None


# galhos grossos que somem na copa: (caminho, larguras) postos à mão
BOUGHS = [
    ([(94, 50), (86, 42), (76, 35), (64, 29), (50, 24), (34, 20)], [16, 13, 11, 9, 7, 5]),
    ([(118, 48), (128, 40), (140, 33), (154, 28), (168, 24), (182, 21)], [16, 13, 11, 9, 7, 5]),
]
# raízes: (caminho, larguras), de trás para a frente. Arco da esquerda (onde o Saci senta) e da direita (vão do Curupira)
ROOTS = [
    ([(82, 122), (70, 124), (58, 130), (46, 138), (36, 143), (24, 147), (12, 152), (3, 153)],
     [22, 19, 16, 13, 10, 7, 4, 2]),
    ([(130, 124), (142, 130), (152, 138), (160, 146), (170, 150), (182, 152)], [20, 17, 14, 10, 6, 3]),
    ([(92, 136), (88, 146), (80, 152), (74, 160), (72, 168)], [17, 14, 10, 6, 3]),
    ([(121, 136), (126, 146), (134, 151), (140, 158), (141, 166)], [16, 13, 9, 6, 3]),
    ([(106, 144), (104, 152), (101, 159)], [10, 6, 2]),
]

# copa: cachos (cx, cy, r) postos à mão, de trás para a frente
CANOPY = [(48, 2, 16), (96, 4, 15), (120, 2, 15), (164, 3, 15), (22, 12, 17), (70, 10, 14), (140, 10, 15),
          (184, 14, 12), (6, 26, 13), (46, 24, 14), (160, 22, 13), (26, 34, 10), (78, 29, 9), (137, 27, 10),
          (195, 30, 7), (104, 22, 9)]
# borda torta dos cachos: 16 setores escolhidos à mão (px a mais ou a menos no raio); cada cacho começa num setor
LEAF_EDGE = [0, -1, 1, 1, -2, 0, 1, -1, 2, 0, -1, -2, 1, 0, 2, -1]
# recortes na borda dos cachos (folhas que faltam / pontas que sobram), à mão
CANOPY_NOTCH = [(18, 38), (19, 38), (34, 37), (58, 34), (59, 35), (88, 33), (143, 34), (170, 31), (171, 31), (200, 35)]
CANOPY_TIPS = [(30, 45), (31, 46), (52, 39), (53, 40), (74, 39), (84, 37), (85, 38), (132, 38), (148, 37), (149, 38),
               (165, 36), (190, 38), (12, 40), (13, 41)]

# fenda de luz no tronco. 'l' beiço da casca, 'g' luz. Coluna 7 = x 106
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
CLEFT_PX = ascii_px(CLEFT, *CLEFT_O)

# veios de luz que saem da fenda (rachaduras da casca), postos à mão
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

# ---- lendas em silhueta (k corpo, r borda de luz, p/q gorro, e brasa) ------------------------
SACI_O = (70, 101)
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
CURU_O = (146, 128)                        # de perfil, olhando para a Árvore (esquerda); pés virados para trás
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
CURU_HAIR_O = (CURU_O[0] + 1, CURU_O[1] - 6)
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
IARA_O = (40, 146)                         # de costas, sentada na pedra, olhando a Árvore; cauda na poça
IARA = [  # w: borda fria (a poça clareia por baixo, à esquerda); r: borda quente (a Árvore, à direita)
    "..........kkk.........",
    ".........kkkkkr.......",
    "........wkkkkkkr......",
    "........wkkkkkkr......",
    ".........wkkkkr.......",
    "........wkkkkkkkr.....",
    ".......wkkkkkkkkkr....",
    ".......wkkkkkkkkkkr...",
    "......wkkkkkkkkk.kkr..",
    "......wkkkkkkkkk..kkr.",
    ".......wkkkkkkkr...kr.",
    "........wkkkkkkr...kk.",
    ".......wkkkkkkkkr.....",
    ".....wwkkkkkkkkkr.....",
    "...wwkkkkkkkkkr.......",
    ".wwkkkkkkk............",
    "wkkkk.................",
]
STONE = [  # pedra onde a Iara senta: 'a' topo claro, 'b' face, 'c' base escura
    "....aaaaaa....",
    "..aaaaaaaaab..",
    ".abbbbbbbbbbb.",
    "abbbbbbbbbbbbc",
    "bbbbbbbbbbbccc",
    ".bbbbbbbbcccc.",
]
STONE_O = (46, 158)
TAIL_FIN = [  # barbatana da Iara saindo da água, à esquerda
    "w...k",
    "wk.kk",
    ".wkk.",
    "..k..",
]
TAIL_FIN_O = (25, 156)

# ---- poça na frente da Iara: forma à mão ----------------------------------------------------
POOL = [  # (y, x0, x1)
    (146, 42, 56), (147, 37, 62), (148, 34, 66), (149, 32, 68), (150, 31, 69), (151, 30, 69), (152, 28, 68),
    (153, 27, 66), (154, 25, 63), (155, 23, 60), (156, 22, 58), (157, 21, 56), (158, 20, 54), (159, 19, 51),
    (160, 19, 49), (161, 19, 47), (162, 20, 45), (163, 22, 42), (164, 25, 38), (165, 29, 34),
]
POOL_SET = {(x, y) for y, x0, x1 in POOL for x in range(x0, x1 + 1)}
WATER = ["78C2B8", "2E7F8E", "2E7F8E", "1B4A68", "1B4A68", "0E2236", "0E2236"]
# reflexo da fenda na poça: traços curtos por quadro, à mão (x0, y, comprimento, cor)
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

# chão: pedrinhas, folhas caídas e terra rachada, à mão (1 tom mais claro / mais escuro)
GROUND_UP = [[(76, 158), (77, 158)], [(140, 166), (141, 166), (141, 165)], [(110, 162), (111, 162)],
             [(58, 168), (59, 168)], [(160, 158), (161, 158)], [(86, 170), (87, 170), (88, 171)]]
GROUND_DN = [[(84, 152), (85, 153), (87, 153), (88, 154)], [(126, 168), (127, 169), (129, 169)],
             [(150, 152), (151, 152)], [(66, 162), (67, 163)], [(112, 172), (113, 172), (115, 173)]]
GROUND_TOP = 144

# ---- animação: faíscas, fumaça, cachos de folha ---------------------------------------------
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
# cachos de folha pendurados: topo preso, ponta balança (desvio por quadro escolhido à mão)
TUFTS = [  # (x, y, linhas, desvio por quadro)
    (29, 44, ["kk.", "kkk", ".kk", ".k."], [0, 0, 1, 1, 1, 0, 0, 0]),
    (63, 37, [".kk", "kkk", "kk.", "k.."], [0, -1, -1, 0, 0, 0, 1, 0]),
    (146, 37, ["kkk", ".kk", ".kk", "..k"], [0, 0, 0, 1, 1, 1, 0, 0]),
    (187, 38, ["kk", "kk", "k.", "k."], [1, 0, 0, 0, -1, -1, 0, 1]),
    (12, 40, ["kkk", "kk.", ".k."], [0, 1, 1, 0, 0, -1, 0, 0]),
]


# ---- montagem por quadro --------------------------------------------------------------------
def trunk_px():
    px = {}
    for y in range(0, 148):
        xl, xr = edge_at(TRUNK_L, y), edge_at(TRUNK_R, y)
        for x in range(xl, xr + 1):
            px[(x, y)] = "t"
    return px


TRUNK = trunk_px()


def thick_path(pts, widths):
    """Pinta um galho/raiz grosso. Volta {(x,y): lado} com lado 'top' (pega luz), 'mid', 'bot' (sombra), 'edge'."""
    px = {}
    for (a, wa), (b, wb) in zip(zip(pts, widths), zip(pts[1:], widths[1:])):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        n = max(1, int(L * 4))
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        if ny < 0:
            nx, ny = -nx, -ny              # normal apontando para baixo
        for s in range(n + 1):
            t = s / n
            cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            h = (wa + (wb - wa) * t) / 2
            for x in range(int(cx - h - 1), int(cx + h + 2)):
                for y in range(int(cy - h - 1), int(cy + h + 2)):
                    ox, oy = x + 0.5 - cx, y + 0.5 - cy
                    if ox * ox + oy * oy <= h * h:
                        o = ox * nx + oy * ny      # >0: lado de baixo
                        side = "bot" if o > h * 0.3 else ("top" if o < -h * 0.55 else "mid")
                        prev = px.get((x, y))
                        rank = {"top": 0, "mid": 1, "bot": 2, "edge": 3}
                        if prev is None or rank[side] < rank[prev]:
                            px[(x, y)] = side
    for (x, y) in list(px):
        if (x, y + 1) not in px:
            px[(x, y)] = "edge"            # só o pixel que encosta no que está embaixo
    return px


BOUGH_PX = [thick_path(p, w) for p, w in BOUGHS]
ROOT_PX = [thick_path(p, w) for p, w in ROOTS]
SIDE_D = {"top": 0, "mid": 0, "bot": 1, "edge": 2}


def canopy_layer(f):
    px = {}
    for n, (cx, cy, r) in enumerate(CANOPY):
        lx, ly = 106 - cx, 108 - cy            # direção da fenda, vista do cacho
        ll = math.hypot(lx, ly)
        for y in range(cy - r - 3, cy + r + 3):
            for x in range(cx - r - 3, cx + r + 3):
                dx, dy = x + 0.5 - cx, y + 0.5 - cy
                a = (math.atan2(dy, dx) / (2 * math.pi)) % 1.0 * 16
                rr = r + LEAF_EDGE[(int(a) + n * 5) % 16]
                dd = math.hypot(dx, dy)
                if dd > rr:
                    continue
                b = band(x, y, f, 0.5)
                facing = (dx * lx + dy * ly) / (max(dd, 0.1) * ll)   # 1: virado para a luz
                if dd < rr * 0.45:
                    facing = 0
                b += 0 if facing > 0.55 else (1 if facing > -0.2 else 2)
                px[(x, y)] = LEAF[clamp(b)]
    for x, y in CANOPY_NOTCH:
        px.pop((x, y), None)
    for x, y in CANOPY_TIPS:
        px[(x, y)] = LEAF[clamp(band(x, y, f, 0.5))]
    for tx, ty, rows, sway in TUFTS:
        s = sway[f]
        for j, row in enumerate(rows):
            off = 0 if j < 2 else s
            for i, ch in enumerate(row):
                if ch != ".":
                    x, y = tx + i + off, ty + j
                    px[(x, y)] = LEAF[clamp(band(x, y, f, 0.5) + (0 if j else 1))]
    return px


def frame_layers(f):
    fundo, chao, copa, tronco, raizes, veios, lendas, part = {}, {}, {}, {}, {}, {}, {}, {}
    # fundo: o ar em volta da Árvore (névoa que pega a luz) e o breu
    for y in range(H):
        for x in range(W):
            fundo[(x, y)] = AIR[band(x, y, f, 1.1)] if y < GROUND_TOP else INK
    # chão
    for y in range(GROUND_TOP, H):
        for x in range(W):
            b = ground_band(x, y, f)
            if y == GROUND_TOP:
                b += 1                     # a borda de trás do chão some no escuro
            chao[(x, y)] = GROUND[clamp(b)]
    for grp, d in ((GROUND_UP, -1), (GROUND_DN, 1)):
        for pts in grp:
            for x, y in pts:
                b = ground_band(x, y, f)
                if b < LAST - 1:
                    chao[(x, y)] = GROUND[clamp(b + d)]
    for y, x0, x1 in POOL:
        for x in range(x0, x1 + 1):
            b = ground_band(x, y, f) + (1 if x in (x0, x1) or y in (146, 165) else 0)
            chao[(x, y)] = WATER[clamp(b)]
    for x0, y, n, c in POOL_GLINT[f]:
        for x in range(x0, x0 + n):
            chao[(x, y)] = c
    # copa e galhos
    copa.update(canopy_layer(f))
    # tronco
    for (x, y) in TRUNK:
        b = band(x, y, f)
        xl, xr = edge_at(TRUNK_L, y), edge_at(TRUNK_R, y)
        if x >= xr - 1:
            b += 1                         # quina da direita vira para longe
        if x == xl:
            b += 1
        if y >= 145:
            b += 1                         # pé do tronco encontrando o chão
        tronco[(x, y)] = BARK[clamp(b)]
    for pts in FISSURES:
        for x, y in polyline(pts):
            if (x, y) in TRUNK:
                tronco[(x, y)] = BARK[clamp(band(x, y, f) + 2)]
    for pts in BARK_LIGHT:
        for x, y in pts:
            b = band(x, y, f)
            if b < LAST - 1:
                tronco[(x, y)] = BARK[clamp(b - 1)]
    for bp in BOUGH_PX:
        for (x, y), side in bp.items():
            if 0 <= y < H and (x, y) not in copa:
                tronco[(x, y)] = BARK[clamp(band(x, y, f) + SIDE_D[side])]
    # raízes (e a oclusão que cada uma joga no chão logo embaixo)
    for rp in ROOT_PX:
        for (x, y), side in rp.items():
            raizes[(x, y)] = BARK[clamp(band(x, y, f) + min(SIDE_D[side], 2))]
        for (x, y), side in rp.items():
            if side == "edge":
                for k in (1, 2):
                    q = (x, y + k)
                    if q not in rp and q in chao and q[1] > GROUND_TOP and q not in POOL_SET:
                        chao[q] = GROUND[clamp(ground_band(*q, f) + 3 - k)]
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
            if ch == "r":
                lendas[(x, y)] = RIM[clamp(band(x, y, f) - 1)]
            else:
                lendas[(x, y)] = cmap[ch]
    for (x, y), ch in ascii_px(STONE, *STONE_O).items():
        b = ground_band(x, y - 4, f)
        lendas[(x, y)] = {"a": "4B4A55", "b": "26262F", "c": INK}[ch] if b > 3 else \
            {"a": "7B7880", "b": "4B4A55", "c": "26262F"}[ch]
    put(IARA, IARA_O, {"k": INK, "w": "2E7F8E"})
    put(TAIL_FIN, TAIL_FIN_O, {"k": INK, "w": "2E7F8E"})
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
    return dict(fundo=fundo, chao=chao, copa=copa, tronco=tronco, raizes=raizes, veios=veios, lendas=lendas,
                particulas=part)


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
        g[(106 + d, 112)] = c; g[(106, 112 + d)] = c
    return g


LAYERS = ["fundo", "chao", "tronco", "copa", "raizes", "veios", "lendas", "particulas", "guia"]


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
