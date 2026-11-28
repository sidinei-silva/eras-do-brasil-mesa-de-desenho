"""Cena 07 v3 da abertura: o golpe na Árvore, em PLANO FECHADO. Quadro 320x180 (x6 = 1920x1080), paleta B2.
"cravou um ferro no tronco, / e a Árvore, machucada, / gritou um grito tão grande / que estremeceu a chapada."

Câmera baixa e próxima: o tronco ocupa o terço esquerdo de cima a baixo (a copa sai do quadro; só galhos e folhas no
alto); o Agripino (~84 px, de perfil) no centro, cravando o ferro na fenda; as mãos e o ferro no ponto de maior
contraste; legenda à direita (x 210-310) sobre o céu.
Da cena 03 vêm a linguagem do tronco (cilindro, sulcos, placas), a fenda (o mesmo desenho, em x2) e as raízes
(o mesmo pincel thick_path, com o lado de cima, o meio, a sombra e a borda). A luz da ferida segue o volume do
tronco: fica na fenda, nas rachaduras e numa faixa estreita da casca; o resto da casca continua visível.
v1 (plano aberto) em ../_v1/. Rodar daqui: python3 -B estudo_x2.py && python3 -B build.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "cena03_arvore" / "cutscene_opening_tree_ref_gen"))
import build as B  # noqa: E402  (cena 03: pincel, fenda, mandacaru, tabelas)
sys.path.insert(0, str(HERE))
import agripino_cor as AC  # noqa: E402
from ase import write_ase, write_png  # noqa: E402

OUT = HERE.parent
NAME = "cutscene_opening_strike_ref"
W, H, NF, DUR = 320, 180, 8, 125
INK = "1A1515"

PULSE = [3.4, 0.6, -1.0, 2.2, -0.2, -1.2, 3.0, 1.0]   # forte e irregular
HOT = [p >= 2.0 for p in PULSE]
SHAKE = {3: (0, 1), 6: (1, 0)}                          # o chão treme 1 px em 2 quadros

HZ = 150                                                # horizonte baixo: câmera baixa

# ---- tronco ----------------------------------------------------------------------------------------
# borda direita (y, x), à mão; a esquerda sai do quadro. Centro do cilindro fora do quadro, à esquerda.
TRUNK_R = [(0, 88), (12, 92), (26, 96), (40, 98), (56, 99), (72, 100), (90, 101), (106, 103), (120, 104),
           (132, 106), (142, 110), (152, 117), (160, 126), (166, 136)]
TRUNK_CX, TRUNK_RAD = 34, 68
# A ferida (v3): uma fenda que segue o veio da casca, sem zigue-zague regular. Linha do meio por 8 px de altura e
# meia-largura extra por 4 px, à mão; mais aberta e mais forte onde o ferro entra (E), fechando para cima e para baixo.
E = (86, 99)                         # onde o ferro entra: o ponto mais forte e a luz do Agripino
SLIT_Y = (64, 154)
SLIT_X = [82, 81, 81, 83, 84, 84, 85, 86, 85, 85, 86, 88, 87, 87]          # a cada 8 px, de y 64 para baixo
# borda esquerda e direita tortas cada uma do seu jeito (px a mais por trecho de 3 px de altura), à mão
SLIT_JL = [0, 1, 1, 0, 0, 1, 2, 1, 0, 0, 1, 0, 1, 1, 0, 2, 1, 0, 0, 1, 0, 0, 1, 2, 1, 0, 1, 0, 0, 1, 0]
SLIT_JR = [1, 0, 0, 0, 1, 1, 0, 0, 2, 1, 0, 0, 1, 0, 0, 0, 1, 2, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1]


def slit_cx(y):
    i = (y - SLIT_Y[0]) / 8
    k = min(int(i), len(SLIT_X) - 2)
    t = i - k
    return SLIT_X[k] * (1 - t) + SLIT_X[k + 1] * t


def slit_half(y):
    """Mais aberta onde o ferro entra; uma segunda boca pequena mais acima, onde a casca já rachava."""
    return 0.2 + 1.8 * math.exp(-((y - E[1]) / 12.0) ** 2) + 0.9 * math.exp(-((y - E[1] + 27) / 4.0) ** 2)


def slit_edges(y):
    c, h = slit_cx(y), slit_half(y)
    i = (y - SLIT_Y[0]) // 3
    wl = h + SLIT_JL[i % len(SLIT_JL)] * min(1.0, h)
    wr = h * 0.6 + SLIT_JR[i % len(SLIT_JR)] * min(1.0, h * 0.8)
    xl = math.floor(c - wl)
    return xl, max(xl, math.ceil(c + wr) - 1)


CLEFT_SET = {}
for y_ in range(SLIT_Y[0], SLIT_Y[1] + 1):
    xl_, xr_ = slit_edges(y_)
    if y_ in (SLIT_Y[0], SLIT_Y[1]):
        xr_ = xl_
    for x_ in range(xl_, xr_ + 1):
        CLEFT_SET[(x_, y_)] = "g"
    CLEFT_SET[(xl_ - 1, y_)] = "l"
    if xr_ - xl_ >= 1 or abs(y_ - E[1]) < 30:
        CLEFT_SET[(xr_ + 1, y_)] = "l"
CLEFT_ROWS = {}
for (cx_, cy_), ch_ in CLEFT_SET.items():
    if ch_ == "g":
        CLEFT_ROWS.setdefault(cy_, []).append(cx_)
CLEFT_MID = {y: (min(v) + max(v)) / 2 for y, v in CLEFT_ROWS.items()}
CLEFT_Y = (min(CLEFT_ROWS), max(CLEFT_ROWS))
LIGHT = E

# sulcos verticais da casca (x no topo, deriva por 16 px de altura, y0, y1), à mão; o lado esquerdo de cada
# sulco pega o nublado (placa clara); perto da fenda, a parede virada para ela pega a ferida
FURROWS = [
    (53, [0, 1, 1, 0, 0, -1, -1, 0, 1, 1, 0, 0], 0, 70), (55, [0, -1, 0, 1, 1, 0, 0], 84, 164),
    (61, [0, 0, 1, 1, 0, 0, -1, 0, 0, 1, 1, 0], 6, 56), (64, [0, 1, 0, 0, -1, 0, 1], 150, 168),
    (93, [0, 1, 1, 0, 0, 1, 0, -1, 0, 0, 1, 1], 4, 64), (96, [0, 0, 1, 1, 0, 0, 1, 1, 0], 150, 166),
    (97, [0, -1, 0, 0, 1, 1, 0, 0, -1], 72, 150), (78, [0, 1, 0, -1, 0, 0], 4, 50),
]
# sulcos fundos da casca à esquerda (x 0-50): 4 sulcos verticais tortos, postos à mão (pontos), com a largura
# por trecho (1 ou 2 px) e trechos em que o sulco some. Tons da casca da cena 03: fundo #221A25/#392A31, beiço
# esquerdo que pega o nublado #5E5664 e lascas #5C3F35.
LEFT_FURROWS = [
    ([(8, 0), (7, 13), (9, 27), (8, 41), (10, 56), (9, 72), (12, 88), (10, 104), (11, 121), (8, 138), (9, 156),
      (7, 172)], [2, 1, 2, 2, 1, 0, 2, 2, 1, 2, 1]),
    ([(21, 4), (22, 19), (20, 33), (22, 47), (25, 63), (24, 80), (26, 95), (24, 112), (27, 128), (26, 146), (28, 166)],
     [1, 2, 2, 0, 2, 1, 2, 2, 0, 1]),
    ([(35, 0), (34, 16), (37, 31), (39, 47), (38, 62), (35, 78), (36, 97), (39, 114), (38, 130), (41, 150)],
     [2, 2, 1, 2, 0, 1, 2, 2, 1]),
    ([(47, 18), (48, 34), (46, 49), (47, 63), (50, 80), (48, 94)], [1, 2, 2, 1, 0]),
]
LEFT_CHIPS = [(10, 64), (23, 100), (37, 40), (36, 120), (48, 70), (9, 130)]   # lascas marrons ao lado do sulco


# placas soltas de casca (x, y, comprimento), um tom mais clara do lado do nublado, à mão
PLATES = [(6, 40, 5), (8, 96, 4), (14, 70, 6), (24, 30, 5), (24, 110, 4), (32, 58, 6), (40, 132, 5),
          (48, 88, 4), (50, 36, 5), (58, 120, 4), (16, 140, 5), (42, 12, 4), (70, 26, 4), (84, 40, 5)]
# rachaduras do tronco que saem da fenda (vazam luz em seqüência): (pontos, quadro em que acendem), à mão
FISSURES = [
    ([(84, 96), (82, 91), (81, 86), (79, 82), (78, 76), (76, 71), (76, 65)], 0),
    ([(88, 96), (90, 92), (92, 89), (95, 86), (97, 82), (98, 78)], 0),
    ([(89, 101), (92, 104), (95, 107), (98, 111), (100, 115)], 1),
    ([(83, 102), (79, 105), (75, 106), (71, 110), (68, 115), (66, 121)], 1),
    ([(82, 99), (77, 98), (72, 100), (67, 98), (61, 99)], 2),
    ([(79, 82), (74, 79), (71, 74), (68, 71)], 2),
    ([(75, 106), (74, 112), (75, 118)], 3),
    ([(92, 89), (95, 90), (98, 92)], 2),
]
# galhos no alto (pincel thick_path da cena 03): a copa fica fora do quadro
BOUGHS = [([(64, 22), (74, 10), (90, -2), (104, -12)], [22, 18, 15, 12]),
          ([(78, 30), (98, 20), (122, 12), (150, 4), (178, -4)], [16, 13, 10, 8, 6]),
          ([(132, 9), (142, 0), (150, -6)], [5, 4, 3])]
# cachos de folha pendurados na borda de cima (cx, cy, r), à mão
LEAF_CLUMPS = [[(104, 2, 9), (116, 6, 7), (96, 8, 5)], [(150, 4, 8), (162, 8, 6), (142, 9, 5)],
               [(186, 0, 7), (196, 4, 5)], [(20, -2, 10), (34, 3, 7)], [(126, 14, 4)], [(174, 12, 3)]]

# ---- raízes: as da cena 03 vistas de perto (mesmo pincel); a da direita recebe o pé da frente ----------
ROOTS = [
    ([(98, 150), (112, 158), (126, 165), (140, 170), (156, 173), (174, 175), (190, 176)], [26, 20, 15, 11, 8, 5, 2]),
    ([(66, 156), (54, 166), (42, 176), (32, 186)], [26, 22, 19, 16]),
    ([(16, 154), (6, 162), (-6, 168)], [20, 17, 14]),
    ([(84, 162), (86, 172), (82, 184)], [16, 13, 11]),
]
ROOT_COL = {"top": "5C3F35", "mid": "392A31", "bot": "221A25", "edge": INK}
ROOT_VEINS = [  # veios finos nas raízes, à mão; acendem depois das rachaduras do tronco
    ([(104, 154), (112, 158), (120, 161), (128, 165), (136, 167), (146, 170), (156, 172)], 3),
    ([(64, 160), (58, 164), (52, 169), (46, 174), (40, 180)], 4),
    ([(12, 158), (4, 163), (-2, 166)], 5),
    ([(84, 166), (85, 172), (83, 179)], 4),
]

# ---- chão, rachaduras e onda --------------------------------------------------------------------------
RIFTS = [
    ([(190, 174), (196, 175), (201, 173), (208, 174), (214, 176), (222, 175), (230, 177)], 5),
    ([(176, 177), (182, 179)], 6),
    ([(100, 176), (106, 177), (110, 179)], 5),
    ([(156, 172), (160, 175), (166, 176), (171, 178)], 6),
]
WAVE_R = [12, 28, 48, 72, 100, 132, None, None]
WAVE_GAP = [0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0]

# ---- céu: massas grandes e irregulares ------------------------------------------------------------------
SKY_J = [0, -3, -6, -4, 2, 5, 3, -1, -5, -2, 3, 6, 2, -3, -4, 0, 4, 1, -2, -5, -1, 3]
# (cor, cor da borda de baixo ou None, lóbulos (cx, cy, rx, ry)); as de cima primeiro
MASSES = [
    ("1A1515", "221A25", [(250, 6, 90, 26), (180, -4, 60, 18), (310, 30, 46, 22), (226, 34, 36, 12),
                          (286, 50, 28, 9)]),
    ("392A31", None, [(160, 54, 36, 12), (192, 60, 30, 10), (128, 48, 24, 10), (214, 68, 18, 6), (148, 64, 16, 5)]),
    ("26262F", "45383E", [(282, 112, 48, 9), (316, 120, 26, 8), (244, 120, 24, 6)]),
    ("392A31", None, [(132, 132, 18, 5), (178, 136, 28, 6)]),
]
MAGENTA_EDGE = (100, 168)             # x onde a borda de baixo da massa 2 pega o reflexo da ferida
GAP = [(158, 116, 50, 24), (128, 124, 26, 14), (196, 128, 22, 10)]   # vão claro atrás do Agripino

# ---- Agripino --------------------------------------------------------------------------------------------
K = 0.97                              # ~81 px inclinado (~88 px se ficasse em pé)
POSE = "A"                            # escolha do Sidinei na folha v3
OX, OY = 60.8, 42.7                   # a ponta do ferro (150, 58) cai em E; o pé de trás em y 175
CAPA = [0, 1, 2, 2, 1, 0, -1, -1]


def T(p):
    return (OX + (176 - p[0]) * K, OY + p[1] * K)


BENGALA = [(150, 177), (160, 177), (172, 176), (184, 176)]   # caída ao lado do pé de trás

# ---- folhas e pó caindo dos galhos: (x, y0, queda por quadro, fase, balanço) --------------------------------
LEAVES = [(110, 10, 14, 0, 1), (138, 12, 16, 3, -1), (160, 10, 13, 5, 1), (186, 6, 15, 2, -1), (96, 14, 12, 6, 1),
          (124, 16, 17, 1, -1), (172, 14, 14, 7, 1), (206, 8, 12, 4, -1), (148, 4, 18, 6, 1), (60, 30, 13, 2, 1)]
SWAY = [0, 1, 2, 1, 0, -1, -2, -1]
LEAF_SHAPE = [((0, 0), (1, 0), (2, 1)), ((0, 0), (1, 1)), ((0, 0), (0, 1), (1, 2)), ((1, 0), (0, 1))]
DUST = [(104, 20, 18, 0), (118, 24, 20, 4), (134, 18, 19, 2), (152, 22, 21, 6), (170, 20, 18, 1), (90, 30, 20, 5),
        (196, 16, 19, 3), (144, 12, 22, 7), (112, 8, 20, 3), (126, 30, 18, 6), (164, 28, 22, 0), (182, 26, 19, 5)]

SEQ = [INK, "3A1030", "9C2470", "F04CA8", "9C2470", "3A1030", INK, INK]
WOUND_BARK = ["9C2470", "6E1C22", "4A2226", "3A1030"]
UP = {"221A25": "392A31", "392A31": "45383E", "45383E": "5E5664", "26262F": "392A31", "3A1030": "4A2226",
      "4A2226": "6E1C22", "6E1C22": "9C2470", "9C2470": "F04CA8", INK: "221A25", "5E5664": "5E5664"}
DOWN = {"5E5664": "45383E", "45383E": "392A31", "392A31": "221A25", "221A25": INK, "26262F": INK, INK: INK,
        "9C2470": "6E1C22", "6E1C22": "4A2226", "4A2226": "3A1030", "3A1030": "2E1519", "2E1519": INK}


def blob(cx, cy, rx, ry, seed, grow=0.09):
    """Elipse com a borda roída por uma tabela à mão (a mesma das folhas da cena 03)."""
    out = set()
    for y in range(int(cy - ry - 2), int(cy + ry + 3)):
        for x in range(int(cx - rx - 2), int(cx + rx + 3)):
            dx, dy = (x + .5 - cx) / rx, (y + .5 - cy) / ry
            a = (math.atan2(dy, dx) / (2 * math.pi)) % 1.0 * 16
            if dx * dx + dy * dy <= 1 + B.LEAF_EDGE[(int(a) + seed) % 16] * grow:
                out.add((x, y))
    return out


def edge_r(y):
    if y <= TRUNK_R[0][0]:
        return TRUNK_R[0][1]
    for (ya, xa), (yb, xb) in zip(TRUNK_R, TRUNK_R[1:]):
        if ya <= y <= yb:
            return round(xa + (xb - xa) * (y - ya) / (yb - ya))
    return TRUNK_R[-1][1]


def furrow_x(fx, drift, y, y0):
    i = (y - y0) // 16
    t = ((y - y0) % 16) / 16
    a = drift[min(i, len(drift) - 1)]
    return fx + round(sum(drift[:min(i, len(drift))]) * 0.5 + a * t)


def wound_level(x, y, f):
    """Quanto a ferida acende a casca: distância pela volta do cilindro (some rápido para os lados) e pelo
    comprido do tronco. 0 = colado no beiço da fenda ... 3 = quase nada; None = fora."""
    if not (CLEFT_Y[0] - 14 <= y <= CLEFT_Y[1] + 10):
        return None
    yy = min(max(y, CLEFT_Y[0]), CLEFT_Y[1])
    row = CLEFT_ROWS.get(yy) or [84]
    mid = (min(row) + max(row)) / 2
    half = (max(row) - min(row)) / 2 + 2
    th = math.asin(max(-1, min(1, (x + 0.5 - TRUNK_CX) / TRUNK_RAD)))
    thc = math.asin(max(-1, min(1, (mid - TRUNK_CX) / TRUNK_RAD)))
    s = max(0, abs(th - thc) * TRUNK_RAD - half)
    if th > thc:
        s *= 1.6                      # para a direita a casca vira para longe da fenda
    dy = max(0, CLEFT_Y[0] - y, y - CLEFT_Y[1])
    j = B.TRUNK_J[(y // 3) % len(B.TRUNK_J)]
    wd = math.hypot(s, dy * 1.2) + max(0, abs(y - E[1]) - 4) * 0.45 + j * 0.8 + B.mottle(x * 1.3, y) * 0.9 - PULSE[f] * 0.7
    return 0 if wd < 1.0 else 1 if wd < 2.5 else 2 if wd < 4.5 else 3 if wd < 7 else None


def bark_base(x, y):
    """Casca fria do nublado: o cilindro pega a luz de cima à esquerda; o lado da fenda já vira para a sombra."""
    u = (x + 0.5 - (TRUNK_CX - TRUNK_RAD)) / (2 * TRUNK_RAD)
    uu = u + B.TRUNK_J[(y // 3) % len(B.TRUNK_J)] * 0.012
    c = "45383E" if uu < 0.4 else "392A31" if uu < 0.6 else "221A25" if uu < 0.95 else INK
    if uu < 0.3 and (x * 7 + y // 9 * 5) % 23 == 0:
        c = "5E5664"
    return DOWN[c] if y > 150 else c


def trunk_layer(f):
    px = {}
    for y in range(0, H):
        for x in range(0, edge_r(y) + 1):
            px[(x, y)] = bark_base(x, y)
    furrow = set()
    for fx, drift, y0, y1 in FURROWS:
        for y in range(y0, min(y1, H)):
            seg = (y - y0) // 9 + fx
            if seg % 5 == 3:                           # o sulco some e volta: a casca não é listrada
                continue
            x = furrow_x(fx, drift, y, y0) + (1 if seg % 7 == 2 else 0)
            wide = seg % 3 == 0 and fx < 60
            for xx in ((x, x + 1) if wide else (x,)):
                if (xx, y) in px:
                    furrow.add((xx, y))
                    px[(xx, y)] = DOWN[px[(xx, y)]]
            if (x - 1, y) in px and x < 60 and seg % 2 == 0:   # o lado esquerdo do sulco pega o nublado
                px[(x - 1, y)] = UP.get(px[(x - 1, y)], px[(x - 1, y)])
    for pts, widths in LEFT_FURROWS:
        for i, (pa, pb) in enumerate(zip(pts, pts[1:])):
            wd = widths[i]
            if wd == 0:
                continue
            for (x, y) in B.polyline([pa, pb]):
                if (x, y) not in px:
                    continue
                deep = DOWN[DOWN[bark_base(x, y)]]
                px[(x, y)] = deep if wd == 2 else DOWN[bark_base(x, y)]
                furrow.add((x, y))
                if wd == 2 and (x + 1, y) in px:
                    px[(x + 1, y)] = DOWN[bark_base(x + 1, y)]
                    furrow.add((x + 1, y))
                if (x - 1, y) in px and (y // 5) % 3 != 2:     # o beiço esquerdo pega o nublado, com falhas
                    px[(x - 1, y)] = "5E5664" if bark_base(x - 1, y) == "45383E" else "45383E"
    for cx_, cy_ in LEFT_CHIPS:
        for p in ((cx_ + 1, cy_), (cx_ + 1, cy_ + 1), (cx_ + 2, cy_ + 1)):
            if p in px and p not in furrow:
                px[p] = "5C3F35"
    for x0, y, n in PLATES:
        for x in range(x0, x0 + n):
            if (x, y) in px and (x, y) not in furrow:
                px[(x, y)] = UP.get(px[(x, y)], px[(x, y)])
    for (x, y) in list(px):
        lv = wound_level(x, y, f)
        if lv is None:
            continue
        if (x, y) in furrow:
            px[(x, y)] = DOWN.get(WOUND_BARK[min(3, lv + 1)], INK)
        else:
            c = WOUND_BARK[lv]
            row = CLEFT_ROWS.get(min(max(y, CLEFT_Y[0]), CLEFT_Y[1])) or [84]
            nb = (x + 1, y) if x < (min(row) + max(row)) / 2 else (x - 1, y)
            if nb in furrow:                           # parede do sulco virada para a fenda
                c = UP.get(c, c)
            px[(x, y)] = c
    return px


def boughs_layer(f):
    out = {}
    for pts, widths in BOUGHS:
        for (x, y), side in B.thick_path(pts, widths).items():
            if 0 <= x < W and 0 <= y < H:
                out[(x, y)] = {"top": "45383E", "mid": "392A31", "bot": "221A25", "edge": INK}[side]
    for lobes in LEAF_CLUMPS:
        for lx, ly, lr in lobes:
            for (x, y) in blob(lx, ly, lr, lr, lx // 3, 0.12):
                if 0 <= x < W and 0 <= y < H:
                    dx, dy = x + .5 - lx, y + .5 - ly
                    lit = math.hypot(dx + lr * 0.4, dy + lr * 0.5) < lr * 0.6
                    under = dy > lr * 0.35
                    c = "3B4238" if lit else ("221A25" if under else ("3B4238" if dx < 0 else "221A25"))
                    if under and x < 140 and HOT[f]:
                        c = "3A1030"
                    out[(x, y)] = c
    return out


def roots_layer(f):
    out = {}
    for p, w in ROOTS:
        for (x, y), side in B.thick_path(p, w).items():
            if 0 <= x < W and 0 <= y < H:
                c = ROOT_COL[side]
                if side == "top" and math.hypot(x - LIGHT[0], (y - LIGHT[1]) * 0.8) < 52:
                    c = "4A2226"                      # o lado de cima perto da ferida: vinho, fino
                out[(x, y)] = c
    return out


def vein_layer(f, trunk, roots):
    v = {}
    for (x, y), ch in CLEFT_SET.items():
        dy = abs(y - E[1])
        if ch == "l":
            v[(x, y)] = ("6E1C22" if HOT[f] else "4A2226") if dy < 14 else ("3A1030" if dy < 30 else "2E1519")
        else:
            e = dy + abs(x + 0.5 - CLEFT_MID[y]) * 2.5 - PULSE[f] * 2.5
            v[(x, y)] = ("F0E2B6" if (e < 4 and HOT[f]) else "F04CA8" if e < 14 else "9C2470" if e < 28
                         else "6E1C22" if e < 40 else "3A1030")
    for pts, start in FISSURES:
        c = SEQ[(f - start) % NF]
        for p in B.polyline(pts):
            if p in trunk and p not in CLEFT_SET:
                cc = c
                if cc != INK and math.hypot(p[0] - E[0], p[1] - E[1]) > 12:
                    cc = DOWN.get(cc, cc)              # longe do ferro, a rachadura acende menos
                v[p] = cc if cc != INK else DOWN.get(trunk[p], INK)
    for pts, start in ROOT_VEINS:
        c = SEQ[(f - start) % NF]
        for p in B.polyline(pts):
            if p in roots:
                v[p] = c if c != INK else "2E1519"
    return v


def sky_layer():
    ceu = {}
    for y in range(HZ):
        for x in range(W):
            j = B.wave(SKY_J, x, 16)
            ceu[(x, y)] = "221A25" if y < 64 + j else ("26262F" if y < 108 + j else "4B4A55")
    for cx, cy, rx, ry in GAP:                       # vão claro atrás do Agripino
        for (x, y) in blob(cx, cy, rx, ry, cx // 5):
            if 0 <= x < W and 0 <= y < HZ:
                dx, dy = (x + .5 - cx) / rx, (y + .5 - cy) / ry
                ceu[(x, y)] = "5E5664" if dx * dx + dy * dy < 0.55 else "4B4A55"
    for i, (col, rim, lobes) in enumerate(MASSES):
        mine = set()
        for cx, cy, rx, ry in lobes:
            mine |= {p for p in blob(cx, cy, rx, ry, cx // 7) if 0 <= p[0] < W and 0 <= p[1] < HZ}
        for p in mine:
            ceu[p] = col
        for (x, y) in mine:
            if (x, y + 1) in mine or y + 1 >= HZ:
                continue
            if i == 1 and MAGENTA_EDGE[0] <= x <= MAGENTA_EDGE[1]:
                # o reflexo da ferida na barriga da nuvem: mais forte perto da Árvore
                ceu[(x, y)] = "9C2470" if x < 138 else "3A1030"
                if x < 124 and (x, y - 1) in mine:
                    ceu[(x, y - 1)] = "3A1030"
            elif rim and (x - 1, y) in mine and (x + 1, y) in mine:
                ceu[(x, y)] = rim
    return ceu


def horizon_layer():
    hor = {}
    hills = [(100, 146), (130, 143), (160, 145), (196, 141), (226, 144), (262, 142), (292, 145), (320, 143)]
    for (xa, ya), (xb, yb) in zip(hills, hills[1:]):
        for x in range(xa, xb + 1):
            top = round(ya + (yb - ya) * (x - xa) / (xb - xa))
            for y in range(top, HZ):
                hor[(x, y)] = "392A31"
            hor[(x, top)] = "45383E" if yb > ya else "392A31"
    for (x, y), ch in B.ascii_px(B.MANDACARU, 0, 0).items():   # o mandacaru da cena 03, longe (metade)
        if x % 2 == 0 and y % 2 == 0:
            hor[(268 + x // 2, 140 + y // 2)] = "221A25"
    for shape, bx in ((B.BUSH_B, 236), (B.BUSH_B, 300), (B.BUSH_A, 204)):
        for (x, y), ch in B.ascii_px(shape, bx, HZ - len(shape) + 1).items():
            hor[(x, y)] = "221A25" if ch != "l" else "392A31"
    return hor


def ground_layer(f):
    chao = {}
    for y in range(HZ, H):
        for x in range(W):
            j = B.wave(B.GROUND_J, x, 12)
            c = "392A31" if y < 158 + j // 2 else "45383E"
            dx, dy = x - 92, (y - 168) * 4.0          # chão plano: aqui os anéis valem
            d = math.hypot(dx, dy) + B.mottle(x * 1.4, y * 3) * 2 - PULSE[f] * 1.5
            if d < 40:
                c = "3A1030" if d > 24 else ("4A2226" if d > 12 else "6E1C22")
            chao[(x, y)] = c
    for x0, y, n in [(210, 166, 6), (244, 172, 5), (276, 160, 7), (300, 176, 6), (232, 158, 4), (186, 162, 4)]:
        for x in range(x0, x0 + n):
            chao[(x, y)] = "4B4A55"
    for pts in ([(250, 168), (253, 169), (256, 169)], [(290, 164), (292, 165)], [(222, 178), (225, 178)]):
        for p in pts:
            chao[p] = "392A31"
    return chao


def rifts_layer(f):
    out = {}
    for pts, start in RIFTS:
        k = (f - start) % NF
        head = k * 9 if k < 5 else None
        for s, p in enumerate(B.polyline(pts)):
            if head is None:
                c = "2E1519"
            elif s <= head - 10:
                c = "3A1030"
            elif s <= head - 4:
                c = "9C2470"
            elif s <= head:
                c = "F04CA8"
            else:
                c = INK
            out[p] = c
    return out


def wave_layer(f):
    out = {}
    r = WAVE_R[f]
    if r is None:
        return out
    cx, cy = 92, 168
    col = "F04CA8" if r < 30 else ("9C2470" if r < 80 else "3A1030")
    for i in range(int(r * 8)):
        t = i / (r * 8) * 2 * math.pi
        if math.sin(t) < -0.1 or WAVE_GAP[int(t / (2 * math.pi) * 24) % 24]:
            continue
        x, y = round(cx + math.cos(t) * r), round(cy + math.sin(t) * r / 5.0)
        if HZ <= y < H and 0 <= x < W:
            out[(x, y)] = col
    return out


def shadow_layer(owner):
    """Sombra que a ferida faz o Agripino jogar: longa para a direita, rente ao chão (a fonte está baixa)."""
    out = {}
    ground = 175
    for (x, y) in owner:
        h = ground - y
        if h < 0:
            continue
        sx, sy = x + h * 1.5, ground - 1 + h * 0.05
        for d in (0, 1):
            p = (round(sx) + d, round(sy))
            if 0 <= p[0] < W and HZ <= p[1] < H:
                out[p] = INK
    return out


def bengala_layer():
    out = {}
    for x, y in B.polyline(BENGALA):
        out[(x, y)] = "7B7880"
        out[(x, y + 1)] = "4B4A55"
        out[(x, y + 2)] = INK
    for p in [(149, 176), (148, 175), (148, 174), (149, 173), (150, 173)]:
        out[p] = "7B7880"
    out[(148, 174)] = "9C2470"               # o castão pega a ferida
    return out


def particles(f):
    part = {}
    for x0, y0, v, ph, sw in LEAVES:
        k = (f + ph) % NF
        x, y = x0 + SWAY[k] * sw, y0 + k * v
        d = math.hypot(x - LIGHT[0], y - LIGHT[1])
        c = "9C2470" if d < 40 else ("3A1030" if d < 60 else ("3B4238" if k < 4 else "221A25"))
        for dx, dy in LEAF_SHAPE[(k + ph) % 4]:
            if 0 <= y + dy < H:
                part[(x + dx, y + dy)] = c
    for x0, y0, v, ph in DUST:
        k = (f + ph) % NF
        x, y = x0 + (k % 3 == 2), y0 + k * v
        d = math.hypot(x - LIGHT[0], y - LIGHT[1])
        if y < H:
            part[(x, y)] = "9C2470" if d < 36 else "4B4A55"
            if k > 1:
                part[(x, y - 1)] = "3A1030" if d < 36 else "392A31"
    return part


def shift(px, dx, dy, fill_edges=False):
    if not (dx or dy):
        return px
    out = {(x + dx, y + dy): c for (x, y), c in px.items() if 0 <= x + dx < W and 0 <= y + dy < H}
    if fill_edges:
        for (x, y), c in px.items():
            if dx and x == (0 if dx > 0 else W - 1):
                out[(x, y + dy)] = c
            if dy and y == (0 if dy > 0 else H - 1):
                out.setdefault((x + dx, y), c)
    return out


def frame_layers(f):
    trunk = trunk_layer(f)
    roots = roots_layer(f)
    ag, owner = AC.render(POSE, LIGHT, T, K, hot=HOT[f], vento=CAPA[f])
    layers = dict(ceu=sky_layer(), horizonte=horizon_layer(), chao=ground_layer(f), rachaduras=rifts_layer(f),
                  onda=wave_layer(f), sombra_agripino=shadow_layer(owner), bengala=bengala_layer(),
                  tronco=trunk, galhos=boughs_layer(f), raizes=roots, veios=vein_layer(f, trunk, roots),
                  agripino=AC.flat(ag), particulas=particles(f))
    if f in SHAKE:
        dx, dy = SHAKE[f]
        for k in list(layers):
            if k != "ceu":
                layers[k] = shift(layers[k], dx, dy, fill_edges=k in ("chao", "horizonte", "tronco", "raizes"))
    return layers


LAYERS = ["ceu", "horizonte", "chao", "rachaduras", "onda", "sombra_agripino", "bengala", "tronco", "galhos",
          "raizes", "veios", "agripino", "particulas", "guia"]


def guide():
    g = {}
    c = "F04CA8"
    for y in range(H):
        g[(107, y)] = c
        g[(213, y)] = c
    for x in range(W):
        g[(x, 60)] = c
        g[(x, 120)] = c
    for x in range(210, 311):
        g[(x, 20)] = c
        g[(x, 140)] = c
    for y in range(20, 141):
        g[(210, y)] = c
        g[(310, y)] = c
    return g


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
            bad = {c for c in px.values() if c not in B.ALLOWED}
            assert not bad, (name, bad)
    write_ase(OUT / f"{NAME}.aseprite", W, H, LAYERS, frames, B.PALETTE, hidden=("guia",),
              tags=(("strike_loop", 0, NF - 1),), dur=DUR)
    tmp = HERE / "_frames"
    tmp.mkdir(exist_ok=True)
    for f, fr in enumerate(frames):
        write_png(tmp / f"f{f}.png", W, H, compose(fr))
    print("ok", OUT / f"{NAME}.aseprite")


if __name__ == "__main__":
    main()
