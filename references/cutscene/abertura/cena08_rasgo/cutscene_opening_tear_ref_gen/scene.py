"""Cena 08, O Rasgo: plano GERAL, câmera um pouco alta (composição B escolhida), 9 camadas do módulo 16.

Montagem por LISTA DE POSIÇÕES escrita à mão (PLACES); as peças vêm do kit do povoado (kit.get).
O Rasgo nasce na copa da Árvore e se abre para cima e para a esquerda (fundo #3A1030, meio #9C2470, só as
bordas desfiadas acesas). Uma fileira de casinhas passa no pé do tronco para dar escala à Árvore.
Este passo é só o cenário (quadro 0); figuras e animação vêm depois da aprovação.

Uso: python3 -B scene.py
"""
import math
import random
import sys
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT_GEN = HERE.parents[3] / "environment" / "riacho_fundo" / "kit" / "riacho_fundo_kit_ref_gen"
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(KIT_GEN))
from ase import write_ase, write_png  # noqa: E402
import util as B  # noqa: E402  (cores B2 e utilidades de desenho)
import kit as KIT  # noqa: E402
import figures_scene as FIG  # noqa: E402

W, H = 320, 180
HZ = 62
OUT = HERE.parent
NAME = "cutscene_opening_tear_ref"
LAYERS = ["90_guia", "70_fx", "60_luz", "50_frente", "40_fig_curupira", "40_fig_iara", "40_fig_saci",
          "40_fig_2A", "40_fig_1A", "40_fig_3C", "30_meio", "20_meio_fundo", "10_fundo",
          "00_ceu"]                                     # ordem do módulo 16 (de cima para baixo)

MG_DEEP, MG, MG_HI, CREAM = "3A1030", "9C2470", "F04CA8", "F0E2B6"
SKY_TOP, SKY, SKY_LO, HAZE = "44609E", "3A78C0", "6E92BE", "B3ACA2"
CLOTH_HI, CLOTH, CLOTH_SH, CLOTH_BK, CLOTH_DK = "6E92BE", "3A78C0", "44609E", "2E3A72", "1F1C3E"
G_HAZE, G_FAR, G_MID, G_SH, G_DK = "C1B49A", "B89976", "9E7D52", "7C5A3A", "45383E"
G_HI = "D8B67A"
TINT_G, TINT_CAL, TINT_ROOF = "C4876A", "E3B288", "D39A6C"   # o que está virado para o rasgo
CAA0, CAA1, CAA2 = "3B4238", "69705A", "A3A585"
ST0, ST1, ST2 = "26262F", "4B4A55", "7B7880"
SERRA_C = "8E8388"


FRAME = 0                                               # quadro da animação (0-7), posto pelo main()
NF = 8


def phi():
    return 2 * math.pi * FRAME / NF


def pulse():
    return (1 - math.cos(phi())) / 2                    # 0 -> 1 -> 0 em 8 quadros


def put(d, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        d[(x, y)] = c


def lerp_tab(tab, x, step=8):
    i = x // step; t = (x % step) / step
    return tab[min(i, len(tab) - 1)] * (1 - t) + tab[min(i + 1, len(tab) - 1)] * t


# =====================================================================================================
# 00_ceu: céu de sertão às 3 da tarde e o Rasgo
# =====================================================================================================
SKY_B0 = [4, 5, 5, 6, 7, 7, 6, 6, 7, 8, 8, 7, 7, 8, 9, 9, 8, 8, 9, 10, 10, 9, 9, 8, 8, 9, 10, 10, 9, 9, 8, 8,
          9, 9, 10, 10, 9, 9, 8, 8, 8]
SKY_B1 = [31, 32, 32, 33, 34, 34, 33, 33, 34, 35, 35, 34, 34, 35, 36, 36, 35, 35, 36, 37, 37, 36, 35, 35, 36,
          37, 37, 36, 36, 35, 35, 36, 36, 37, 37, 36, 36, 35, 35, 36, 36]
SKY_B2 = [53, 53, 54, 54, 55, 55, 54, 54, 53, 53, 54, 55, 55, 54, 54, 55, 56, 56, 55, 54, 54, 55, 55, 54, 54,
          55, 56, 56, 55, 55, 54, 54, 55, 55, 56, 56, 55, 54, 54, 55, 55]
SKY_WISPS = [(132, 33, 7, SKY_LO), (176, 34, 5, SKY_LO), (238, 9, 6, SKY), (262, 30, 8, SKY_LO),
             (288, 35, 4, SKY), (196, 52, 9, HAZE), (300, 53, 6, HAZE), (226, 6, 4, SKY)]

TX = 124                                                # tronco da Árvore
# ---------------------------------------------------------------------------------------------------------
# O RASGO como PANO rasgado. Talho em lente: a ponta nasce na copa (106,15) e o talho sobe para a esquerda,
# alargando até ~40 px, e fecha de novo em (15,5): as duas pontas aparecem, então lê como talho, não como mancha.
# Da borda para dentro: aba enrolada para trás (avesso #2E3A72/#1F1C3E, largura à mão por trecho), a espessura
# do pano acesa (1 px), fios desfiados, faixas de #9C2470 que correm para as bordas como num túnel, fundo #3A1030.
# ---------------------------------------------------------------------------------------------------------
TEAR_EDGE = [(110, 8), (104, 4), (96, 1), (86, -1), (68, -2), (40, -2), (22, -1), (10, 3), (4, 10), (3, 20),
             (6, 31), (12, 41), (22, 48), (34, 52), (46, 50), (55, 44), (61, 35), (64, 26), (70, 19), (80, 15),
             (90, 12), (100, 10), (110, 8)]
TEETH = [0, 1, 0, 2, 0, -1, 1, 0, 2, 1, 0, -1, 0, 1, 3, 0, 1, -1, 0, 2, 0, 1, 0, -1, 2]
# largura da aba enrolada (avesso) por trecho de 8 px em x: onde é larga, o pano virou e mostra o verso
LIP = [5, 4, 6, 5, 4, 5, 6, 4, 5, 6, 5, 4, 4, 5]
MIDW = [2, 3, 1, 2, 4, 3, 2, 1, 3, 2, 4, 3, 2, 2]       # faixa #9C2470 colada na espessura, por trecho
FRAY_LEN = [3, 2, 4, 2, 3, 5, 2, 3]
TUNNEL_C = (58, 19)                                     # fundo do túnel (o ponto mais longe)
# faixas do túnel: (ângulo em graus, raio inicial, torção à mão em px no meio da faixa)
TUNNEL = [(8, 5, 1), (28, 7, -1), (52, 5, 2), (80, 6, 0), (112, 5, -2), (140, 6, 1), (166, 5, -1),
          (190, 7, 2), (212, 5, 0), (236, 6, -2), (262, 5, 1), (290, 6, -1), (318, 5, 2), (342, 7, 0)]
# o pano caído: tira larga pendurada na borda de baixo (x, y do canto de cima-esquerdo)
CLOTH_AT = (14, 36)
CLOTH_L = [0, 0, 0, -1, -1, -1, -2, -2, -2, -3, -3, -3, -3, -4, -4, -4, -4, -4, -4, -4]
CLOTH_W = [26, 26, 26, 26, 26, 26, 25, 25, 25, 25, 25, 25, 25, 25, 25, 24, 24, 24, 24, 24]
CLOTH_HEM = [2, 0, 3, 1, 4, 2, 0, 1, 3, 5, 2, 1, 0, 2, 4, 1, 3, 0, 2, 1, 3, 2, 0, 1]   # barra: fios por coluna
CLOTH_FOLDS = [(6, 3), (13, 4), (19, -3)]          # (coluna inicial, deriva: px a cada 20 linhas)
CLOTH_CURL = 6                                      # canto de baixo à direita enrolado (mostra o avesso)


def seg_pts(a, b):
    tmp = {}
    B.line(tmp, a, b, "x")
    return set(tmp)


def sky_layer():
    d = {}
    for x in range(W):
        b0, b1, b2 = lerp_tab(SKY_B0, x), lerp_tab(SKY_B1, x), lerp_tab(SKY_B2, x)
        for y in range(HZ):
            d[(x, y)] = SKY_TOP if y < b0 else SKY if y < b1 else SKY_LO if y < b2 else HAZE
    for x, y, n, c in SKY_WISPS:
        for i in range(n):
            put(d, x + i, y, c)
    return d


def tear_outline():
    pts, tips, k = [], [], 0
    for (ax, ay), (bx, by) in zip(TEAR_EDGE, TEAR_EDGE[1:]):
        ln = max(1, int(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5 // 3))
        nx, ny = (by - ay), -(bx - ax)
        nl = (nx * nx + ny * ny) ** 0.5 or 1
        for i in range(ln):
            t = i / ln
            y0 = ay + (by - ay) * t
            o = TEETH[k % len(TEETH)] if y0 > 0 else 0
            k += 1
            pts.append((int(round(ax + (bx - ax) * t + nx / nl * o)), int(round(y0 + ny / nl * o))))
            if o >= 2:
                tips.append(pts[-1])
    return pts, tips


TEAR_MASK = None
TEAR_DIST = None


def tear_geometry():
    global TEAR_MASK, TEAR_DIST
    if TEAR_MASK is None:
        outline, tips = tear_outline()
        mask = {p for p in B.poly_pts(outline) if 0 <= p[0] < W and 0 <= p[1] < H}
        dist, q = {}, deque()
        for (x, y) in mask:
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in mask:
                    dist[(x, y)] = 0; q.append((x, y)); break
        while q:
            x, y = q.popleft()
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if (nx, ny) in mask and (nx, ny) not in dist:
                    dist[(nx, ny)] = dist[(x, y)] + 1; q.append((nx, ny))
        TEAR_MASK, TEAR_DIST = mask, (dist, tips)
    return TEAR_MASK, TEAR_DIST


def sky_dist():
    """distância de cada pixel do céu até o rasgo (até 16): o céu escurece e puxa para o roxo perto dele."""
    mask, _ = tear_geometry()
    out, q = {}, deque()
    for p in mask:
        out[p] = 0; q.append(p)
    while q:
        x, y = q.popleft()
        if out[(x, y)] >= 16:
            continue
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < W and 0 <= ny < HZ and (nx, ny) not in out:
                out[(nx, ny)] = out[(x, y)] + 1; q.append((nx, ny))
    return out


def wob(x, y):
    import math
    return 1.6 * math.sin(x / 5.3 + y / 9.1) + 1.2 * math.sin(y / 3.7 - x / 11.0)


def contaminate_sky(d):
    sd = sky_dist()
    for (x, y), k in sd.items():
        if k == 0:
            continue
        c = d.get((x, y))
        k2 = k + 2.6 * wob(x * 0.45, y * 0.6)
        if c == SKY and k2 < 7:
            d[(x, y)] = SKY_TOP
        elif c == HAZE and k2 < 9:
            d[(x, y)] = "8E8388"


def tear_into(d):
    mask, (dist, tips) = tear_geometry()
    for p in mask:
        k = dist.get(p, 99)
        lip = LIP[min(p[0] // 8, len(LIP) - 1)] + round(0.9 * math.sin(phi() + p[0] / 9 + p[1] / 13))
        if k < lip:
            # aba enrolada para trás: crista de fora pega luz, depois o pano, depois o avesso na sombra
            r = k / lip + 0.12 * wob(p[0] * 1.1 + 2 * math.sin(phi()), p[1] * 0.7)
            c = CLOTH_HI if k == 0 else CLOTH if r < 0.4 else CLOTH_BK if r < 0.8 else CLOTH_DK
            if wob(p[0] * 0.9, p[1] * 0.9) > 1.7 and 0 < k < lip - 1:
                c = CLOTH_SH                                     # vinco da aba
            d[p] = c
        elif k == lip:
            hot = pulse() > 0.7 and (p[0] * 3 + p[1] + FRAME) % 11 == 0
            d[p] = CREAM if hot else MG_HI                       # o rasgo: 1 px aceso onde o pano rompe
        else:
            # degradê quebrado: #9C2470 perto da borda, #3A1030 no centro; a passagem em cachos, sem anel
            kk = k - lip + wob(p[0] * 0.6, p[1] * 0.8) * 1.3 - pulse() * 0.7   # a luz pulsa para dentro
            if kk < 3:
                d[p] = MG
            elif kk < 8:
                d[p] = MG if wob(p[0] * 1.7 + 3, p[1] * 2.1) > (kk - 3) * 0.75 - 1.2 else MG_DEEP
            else:
                d[p] = MG_DEEP
    # fios desfiados: saem da linha do rasgo para dentro, curtos
    for (x, y) in sorted(p for p in mask if dist.get(p) == LIP[min(p[0] // 8, len(LIP) - 1)]):
        sway = math.sin(phi() + x * 0.7)
        if (x * 7 + y * 13) % 11 != 0:
            continue
        n = 2 + (x + y) % 3
        cx, cy = x, y
        for i in range(n):
            nb = [(cx + a, cy + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and (cx + a, cy + b) in dist]
            if not nb:
                break
            cx, cy = max(nb, key=lambda q: (dist[q], -abs(q[0] - cx) - abs(q[1] - cy)))
            off = round(sway * i / 2)                           # a ponta do fio balança, a raiz não
            d[(cx + off, cy)] = MG_HI if i < n - 1 else CREAM if (x % 3 == 0) else MG_HI
    for p in [(104, 8), (103, 7), (105, 9)]:
        put(d, p[0], p[1], CREAM)                                 # brasa na ponta, onde nasce


def cloth_into(d):
    """pano caído: tira larga com dobras verticais que derivam, barra ondulada e canto enrolado (avesso)."""
    ox, oy = CLOTH_AT
    n = len(CLOTH_W)
    for r in range(n):
        sw = round(1.7 * math.sin(phi() - r / 4) * r / n)     # balanço: zero em cima, maior na barra
        l, w = CLOTH_L[r] + sw, CLOTH_W[r]
        folds = [l + c0 + int(drift * r / 20) + round(math.sin(phi() + r / 6 + c0)) for c0, drift in CLOTH_FOLDS]
        mask, (dist, _) = tear_geometry()
        for i in range(l, l + w):
            q = (ox + i, oy + r)
            if q in mask and dist.get(q, 0) > LIP[min(q[0] // 8, len(LIP) - 1)]:
                continue                                           # a tira sai de trás da borda do talho
            rel = i - l
            if i == l or i == l + w - 1:
                c = MG_HI if (r + i) % 4 else MG                  # beira acesa pelo rasgo atrás
            elif r >= n - CLOTH_CURL and rel >= w - (r - (n - CLOTH_CURL)) - 3:
                c = CLOTH_DK if rel >= w - 2 else CLOTH_BK         # canto enrolado: avesso
            elif rel == 1:
                c = CLOTH_HI
            elif i in folds or i - 1 in folds and r % 4 != 0:
                c = CLOTH_SH                                       # vale da dobra (2 px)
            elif i + 1 in folds:
                c = CLOTH_HI                                       # crista da dobra, do lado da luz
            else:
                c = CLOTH
            put(d, ox + i, oy + r, c)
    # barra de baixo desfiada: fios de comprimentos diferentes
    l, w = CLOTH_L[-1] + round(1.7 * math.sin(phi() - (n - 1) / 4) * (n - 1) / n), CLOTH_W[-1]
    for i in range(w):
        ln = CLOTH_HEM[i % len(CLOTH_HEM)] + (1 if math.sin(phi() + i * 1.3) > 0.6 else 0)
        for j in range(1, ln + 1):
            put(d, ox + l + i, oy + n - 1 + j, CLOTH if j < ln - 1 else CLOTH_SH if j < ln else MG_HI)


def layer_ceu():
    d = sky_layer()
    contaminate_sky(d)
    tear_into(d)
    cloth_into(d)
    return d


# =====================================================================================================
# 10_fundo: serra, a Árvore imensa (com a fenda e a racha que sobe para o rasgo), casinhas no pé do tronco,
#           o chão inteiro (longe claro, perto ocre), o alto da capela, o largo, a rua
# =====================================================================================================
SERRA = [(0, 57), (18, 56), (34, 57), (52, 55), (70, 56), (150, 57), (170, 55), (186, 56), (204, 54),
         (222, 55), (240, 57), (258, 56), (276, 54), (292, 55), (306, 57), (319, 56)]
CROWN_POLY = [(66, 30), (70, 24), (76, 21), (84, 18), (92, 16), (104, 14), (116, 13), (128, 13), (140, 14),
              (152, 16), (162, 19), (170, 23), (174, 28), (172, 33), (166, 35), (160, 38), (152, 36), (146, 39),
              (138, 37), (130, 38), (122, 36), (114, 38), (106, 36), (98, 39), (90, 37), (82, 39), (74, 36),
              (68, 35)]
# cachos que pendem da borda de baixo (x, y, largura, altura)
HANG = [(70, 34, 4, 4), (84, 38, 5, 3), (97, 38, 4, 4), (112, 37, 6, 3), (128, 37, 4, 3), (144, 38, 5, 4),
        (158, 37, 4, 3), (167, 33, 4, 4)]


def crown_px():
    rng = random.Random(3)                       # textura de folha (posição dos cachinhos), seed fixa
    cp = B.poly_pts(CROWN_POLY)
    for (x, y, w, h) in HANG:
        for yy in range(y, y + h):
            for xx in range(x + (yy - y) // 2, x + w - (yy - y) // 2):
                cp.add((xx, yy))
    crown = {p: CAA1 for p in cp}
    bots = {}
    for (x, y) in cp:
        bots[x] = max(bots.get(x, -1), y)
    for (x, y) in cp:
        if y >= bots[x] - 2:
            crown[(x, y)] = CAA0                  # barriga
    # cachinhos de folha: 6 formas desenhadas à mão (L luz, M meio, d sombra), posição com seed fixa;
    # a forma muda de um cacho para o outro, então não forma escama
    stamps = [[".LL.", "LMMd", ".Mdd"], ["LL...", ".LMd.", "..Mdd"], ["..L", ".LM", "LMd", ".dd"],
              [".LLL..", "LMMMMd", ".ddMd."], ["L.", "LM", "Md", ".d"], [".L..", "LMM.", ".MMd", "..dd"]]
    for _ in range(58):
        x, y = rng.randrange(66, 174), rng.randrange(12, 38)
        if (x, y) not in cp:
            continue
        st = stamps[rng.randrange(len(stamps))]
        lit = x < 152
        for j, row in enumerate(st):
            for i, ch in enumerate(row):
                q = (x + i, y + j)
                if ch != "." and q in cp:
                    crown[q] = {"L": CAA2 if lit else CAA1, "M": CAA1, "d": CAA0}[ch]
    for _ in range(16):                              # vãos escuros entre cachos, tortos
        x, y = rng.randrange(68, 172), rng.randrange(16, 36)
        for i in range(rng.choice((1, 2, 2, 3))):
            q = (x + i, y + (i % 2))
            if q in cp:
                crown[q] = CAA0
    for x in range(66, 175):                       # topo chato pega o sol
        ys = [y for (xx, y) in cp if xx == x]
        if ys and x < 156 and rng.random() < 0.7:
            crown[(x, min(ys))] = CAA2
    for p in [(80, 20), (81, 20), (120, 13), (150, 16), (172, 30), (100, 36), (136, 36), (88, 17)]:
        crown.pop(p, None)
    return crown


CROWN_SET = None


def crown_set():
    global CROWN_SET
    if CROWN_SET is None:
        CROWN_SET = set(crown_px())
    return CROWN_SET


TRUNK = [(113, 32), (133, 32), (134, 40), (135, 49), (137, 55), (142, 59), (149, 63), (98, 63), (104, 59),
         (109, 55), (111, 49), (112, 40)]
LIMBS = [[(116, 34), (106, 28), (96, 26)], [(130, 34), (140, 29), (150, 27)], [(122, 33), (124, 24)]]
# racha acesa que sobe da fenda do tronco, atravessa a copa e chega na ponta do rasgo
CROWN_CRACK = [(122, 34), (119, 31), (120, 28), (115, 25), (113, 21), (108, 19), (106, 16), (104, 14)]
FENDA = [(122, 36), (124, 40), (121, 44), (124, 48), (121, 52), (123, 56), (122, 59)]
GROUND_B1 = [65, 66, 66, 67, 67, 66, 66, 67, 68, 68, 67, 67, 66, 66, 67, 68, 68, 67, 67, 66, 66, 67, 67, 68,
             68, 67, 66, 66, 67, 67, 68, 68, 67, 67, 66, 66, 67, 67, 68, 68, 67]
GROUND_B2 = [80, 81, 80, 79, 79, 80, 82, 83, 82, 81, 80, 80, 81, 82, 82, 81, 80, 79, 79, 80, 81, 82, 82, 81,
             80, 80, 81, 82, 83, 82, 81, 80, 80, 81, 82, 82, 81, 80, 80, 81, 81]
HILL = [(136, 94), (144, 88), (152, 83), (160, 80), (170, 77), (186, 77), (196, 79), (206, 83), (214, 88),
        (222, 94)]
LARGO = [(160, 85), (168, 82), (186, 82), (196, 84), (199, 88), (190, 91), (166, 91), (158, 89)]
STREET = [(168, 91), (150, 95), (130, 99), (110, 102), (90, 105), (70, 107), (50, 110), (30, 113), (10, 117),
          (-6, 120)]
STREET_HW = [2, 3, 3, 3, 4, 4, 4, 5, 5, 5]
RUTS = [(150, 95, 6), (136, 98, 5), (118, 101, 7), (96, 104, 5), (74, 107, 6), (56, 109, 4), (34, 112, 6),
        (14, 116, 5)]
CRACKS = [  # (caminho, largura no fim); saem do pé da Árvore e vêm até o terreiro
    ([(118, 64), (116, 68), (118, 72), (115, 76)], 1),
    ([(113, 103), (117, 109), (114, 116), (120, 124), (118, 132), (125, 140), (122, 150), (130, 160),
      (127, 170), (133, 180)], 3),
    ([(117, 109), (106, 114), (98, 117)], 1), ([(120, 124), (132, 127), (140, 133)], 2),
    ([(125, 140), (112, 146), (104, 152)], 2), ([(130, 160), (146, 163), (154, 169)], 2),
    ([(140, 133), (148, 131)], 1), ([(104, 152), (96, 151)], 1),
]


def ground_into(d):
    rng = random.Random(8)
    for x in range(W):
        b1, b2 = lerp_tab(GROUND_B1, x), lerp_tab(GROUND_B2, x)
        for y in range(HZ, H):
            d[(x, y)] = G_HAZE if y < b1 else G_FAR if y < b2 else G_MID
    # cachos de chão (seed fixa): mais raros e mais curtos longe; a área da legenda fica calma
    for _ in range(620):
        y = rng.randrange(HZ + 2, H); x = rng.randrange(W)
        near = (y - HZ) / (H - HZ)
        if rng.random() > 0.25 + near or (208 <= x <= 312 and 18 <= y <= 142 and rng.random() < 0.75):
            continue
        n = rng.choice((2, 2, 3, 4)) + int(near * 2)
        base = d[(x, y)]
        if base not in (G_HAZE, G_FAR, G_MID):
            continue
        lt = rng.random() < 0.5
        c = {G_HAZE: (G_HI, G_FAR), G_FAR: (G_HAZE, G_MID), G_MID: (G_FAR, G_SH)}[base][0 if lt else 1]
        for i in range(n):
            if d.get((x + i, y)) == base:
                d[(x + i, y)] = c
        if near > 0.55 and rng.random() < 0.4:
            for i in range(1, n - 1):
                if d.get((x + i, y + 1)) == base:
                    d[(x + i, y + 1)] = c


def serra_into(d):
    for x in range(W):
        top = 62
        for (x0, y0), (x1, y1) in zip(SERRA, SERRA[1:]):
            if x0 <= x <= x1:
                top = int(round(y0 + (y1 - y0) * (x - x0) / (x1 - x0)))
        for y in range(top, HZ):
            d[(x, y)] = SERRA_C if y > top or x % 23 > 9 else HAZE


def tree_into(d):
    tp = B.poly_pts(TRUNK)
    for (x, y) in tp:
        xs = [xx for (xx, yy) in tp if yy == y]
        l, r = min(xs), max(xs)
        f = (x - l) / max(1, r - l)
        d[(x, y)] = ST2 if f < 0.18 else ST1 if f < 0.62 else ST0
    for (x, y) in tp:                               # rugas de casca, verticais, à mão
        if x in (108, 116, 129, 136) and y % 5 != 0 and d[(x, y)] != ST0:
            d[(x, y)] = ST0 if x > 120 else ST1
    for path in LIMBS:
        for a, b in zip(path, path[1:]):
            for (x, y) in seg_pts(a, b):
                d[(x, y)] = ST1; d[(x, y + 1)] = ST0
    cp = crown_set()
    d.update(crown_px())
    # fenda do tronco: talho escuro de 2 px, bordas acesas, brasa no meio
    for a, b in zip(FENDA, FENDA[1:]):
        for (x, y) in seg_pts(a, b):
            d[(x - 1, y)] = MG; d[(x, y)] = MG_DEEP; d[(x + 1, y)] = MG_DEEP; d[(x + 2, y)] = MG
    for a, b in zip(FENDA, FENDA[1:]):
        for (x, y) in seg_pts(a, b):
            a = round(3 * pulse())
            if 44 - a <= y <= 52 + a:
                d[(x, y)] = MG_HI
            if 47 - a <= y <= 48 + a:
                d[(x + 1, y)] = CREAM


def hill_into(d):
    hp = B.poly_pts(HILL)
    for (x, y) in hp:
        if 0 <= x < W:
            d[(x, y)] = G_FAR if x < 196 or y < 82 else G_MID
    for x0, y0, n in [(150, 85, 4), (198, 84, 5), (204, 87, 6), (210, 90, 4), (142, 90, 3)]:
        for i in range(n):
            put(d, x0 + i, y0, G_SH if x0 > 190 else G_HAZE)
    for p in B.poly_pts(LARGO):
        d[p] = G_HAZE
    for x0, y0, n in [(170, 86, 5), (182, 88, 4), (164, 89, 3), (190, 85, 3)]:
        for i in range(n):
            put(d, x0 + i, y0, G_HI)


STREET_PX = set()


def street_into(d):
    for i, ((ax, ay), (bx, by)) in enumerate(zip(STREET, STREET[1:])):
        for x in range(bx, ax + 1):
            t = 0 if ax == bx else (ax - x) / (ax - bx)
            cy = ay + (by - ay) * t
            hw = STREET_HW[i] + (STREET_HW[i + 1] - STREET_HW[i]) * t
            for y in range(int(round(cy - hw)), int(round(cy + hw)) + 1):
                put(d, x, y, G_HAZE); STREET_PX.add((x, y))
            put(d, x, int(round(cy + hw)) + 1, G_FAR)      # beira de baixo da rua, gasta
    for x0, y0, n in RUTS:
        for i in range(n):
            put(d, x0 + i, y0 + (1 if i > n // 2 else 0), G_FAR)


def cracks_into(d, ymin, ymax):
    for path, wend in CRACKS:
        for a, b in zip(path, path[1:]):
            for (x, y) in seg_pts(a, b):
                if not (ymin <= y < ymax):
                    continue
                near = (y - HZ) / (H - HZ)
                w = max(1, min(wend, 1 + int(near * wend * 1.2)))
                for k in range(w):
                    put(d, x + k, y, G_DK)
                if w >= 2:
                    put(d, x + w // 2, y, MG)                # veio magenta fino
                    if (x, y + 1) not in d or d[(x, y + 1)] not in (G_DK, MG):
                        put(d, x, y + 1, G_SH)
                if w >= 3 and y % 7 == 0:
                    put(d, x + 1, y, MG_HI)


def layer_fundo():
    d = {}
    serra_into(d)
    ground_into(d)
    tree_into(d)
    hill_into(d)
    street_into(d)
    for kind, var, x, y in PLACES_FUNDO:
        place(d, KIT.get(kind, var), x, y)
    for kind, var, x, y in PLACES_LEGENDA:          # dentro da área da legenda: longe e com pouco contraste
        place(d, KIT.get(kind, var), x, y, remap=HAZE_MAP)
    rocado_into(d)
    OBJ.append(("arvore", set(B.poly_pts(TRUNK))))
    return d


# =====================================================================================================
# LISTA DE POSIÇÕES (à mão): peça, variação, ponto de apoio na cena
# =====================================================================================================
PLACES_FUNDO = [  # fileira de casinhas passando no pé do tronco (escala da Árvore)
    ("casa_horizonte", "A", 96, 64),
    ("casa_horizonte", "C", 109, 65),
    ("casa_horizonte", "B", 128, 64),
    ("casa_horizonte", "A", 146, 65),
    ("casa_horizonte", "C", 176, 63),
]
PLACES_LEGENDA = [  # o povoado continua para a direita, mas só ao longe: casinhas na linha do horizonte
    ("casa_horizonte", "B", 226, 64),
    ("casa_horizonte", "A", 240, 63),
    ("casa_horizonte", "C", 282, 64),
]
HAZE_MAP = {"DADDD6": "E0D5B5", "E0D5B5": "E0D5B5", "B3ACA2": "B89976", "C1B49A": "B89976",
            "D8B67A": "B89976", "A8703E": "9E7D52", "7E3C28": "9E7D52", "4A2226": "7C5A3A", "7B7880": "9E7D52",
            "26262F": "7C5A3A", "3D261C": "7C5A3A", "7C5A3A": "9E7D52", "B89976": "B89976", "9E7D52": "9E7D52",
            "44609E": "8E8388", "45383E": "7C5A3A"}
ATM_GREEN = {"86B04F": "A3A585", "3D7A3C": "69705A", "3B4238": "3B4238", "4B4A55": "4B4A55",
             "3D261C": "45383E"}
ROCADO = [(228, 74), (288, 72), (298, 86), (234, 89)]     # roçado seco, sulcos seguindo o terreno
PLACES_MEIO_FUNDO = [
    ("capela_longe", "A", 176, 80),           # no alto, de frente para o largo
    # cercas do largo (fecham o adro da capela; a porteira dá para a rua)
    ("cerca_longe", "B", 157, 89),
    ("cerca_longe", "A", 201, 90),
    ("cerca_longe", "C", 182, 94),
    # quintais atrás das casas: as cercas aparecem por cima dos telhados
    ("cerca_longe", "A", 78, 80),
    ("cerca_longe", "B", 22, 88),
    # bloco 1: três casas de frente para a rua, alturas e larguras diferentes
    ("casa_longe", "C", 137, 96),
    ("casa_longe", "A", 110, 99),
    ("casa_longe", "B", 80, 102),
    # vão do bloco: quintal com juazeiro e porteira
    ("juazeiro", "longe", 56, 103),
    ("cerca_longe", "C", 58, 107),
    # bloco 2
    ("casa_longe", "A", 34, 108),
    ("casa_longe", "C", 6, 111),
]
WALL_KINDS = {"casa_meio", "capela_longe"}
WALL_COLORS = {"DADDD6", "B3ACA2", "E0D5B5", "C1B49A", "7C5A3A", "44609E", "45383E", "B89976", "9E7D52"}
PLACES_MEIO = [
    ("casa_meio", "B", 20, 152),              # casa da frente, à esquerda: a porta dá a escala das figuras
    ("cerca", "A", 62, 150),                  # quintal da casa da frente (com o varal)
    ("cerca", "C", 84, 151),
    ("juazeiro_atm", "A", 192, 141),          # sombra para o açude (cores puxadas para o cinza-verde)
    # curral perto do açude: fundo reto e velho, frente com porteira
    ("cerca", "A", 276, 147),
    ("cerca", "B", 294, 148),
    ("cerca", "C", 272, 161),
    ("cerca", "B", 290, 162),
    ("casa_meio", "C", 324, 186),             # casa na borda direita, embaixo (cortada pelo quadro)
]
PLACES_FRENTE = [
    ("moita", "C", 206, 184),
]


OBJ = []          # (nome, conjunto de pixels da base): paredes, capela, cruzeiro, árvore


def place(d, piece, ax, ay, remap=None, tag=None):
    for lay in ("sombra", "base"):
        for (x, y), c in piece[lay].items():
            put(d, ax + x, ay + y, (remap or {}).get(c, c))
    if tag:
        OBJ.append((tag, {(ax + x, ay + y) for (x, y) in piece["base"]}))


# =====================================================================================================
# 20_meio_fundo: capela, cruzeiro, casas longe, juazeiro, cerca longe, varal  (+ costura)
# =====================================================================================================
def tiny_fence(d, x0, x1, yb):
    for x in range(x0, x1 + 1):
        if (x - x0) % 3 == 0 or x in (x0 + 7,):
            for k in range(4 + (1 if (x - x0) % 6 == 0 else 0)):
                put(d, x, yb - k, "3D261C" if x % 2 else "7C5A3A")
        put(d, x, yb - 1, "7C5A3A"); put(d, x, yb - 3, "7C5A3A")


def cruzeiro_far(d, x, yb):
    for k in range(1, 7):
        put(d, x, yb - k, "3D261C")
    for dx in (-1, 1):
        put(d, x + dx, yb - 5, "3D261C")
    put(d, x - 1, yb - 6 + 1, "7C5A3A")
    for dx in (-1, 0, 1):
        put(d, x + dx, yb, "DADDD6")
    put(d, x + 2, yb, "7C5A3A")


def layer_meio_fundo():
    d = {}
    for kind, var, x, y in PLACES_MEIO_FUNDO:
        place(d, KIT.get(kind, var), x, y, tag=kind if kind in WALL_KINDS else None)
    cruzeiro_far(d, 172, 88)                         # cruzeiro no largo, na frente da capela
    OBJ.append(("cruzeiro", {(172, 88 - k) for k in range(1, 7)} | {(171, 83)}))
    # costura: poeira clara nas quinas das paredes e no pé da capela
    for x, y in [(123, 96), (124, 96), (152, 95), (96, 99), (97, 98), (125, 99), (64, 102), (95, 102),
                 (20, 108), (49, 108), (-3, 111), (167, 80), (186, 80), (21, 107)]:
        put(d, x, y, G_HI)
    return d


# =====================================================================================================
# 30_meio: o chão da frente (onde as figuras pisam), a casa da frente, cercas, varal, pote, açude, rachas
# =====================================================================================================
POND = [(200, 155), (205, 151), (214, 150), (222, 147), (232, 148), (240, 146), (250, 148), (258, 151),
        (263, 156), (260, 161), (252, 165), (246, 169), (236, 170), (226, 168), (216, 169), (206, 166),
        (199, 161), (200, 155)]
POND_WOB = [0, 1, 0, -1, 2, 0, 1, -1, 0, 1, 2, 0, -1, 1, 0]        # margem comida pela seca, à mão
GLINTS = [(212, 153, 4, "78C2B8"), (228, 151, 6, "78C2B8"), (246, 152, 3, "78C2B8"), (218, 158, 5, "2E7F8E"),
          (236, 157, 7, "2E7F8E"), (206, 161, 3, "2E7F8E"), (224, 164, 6, "2E7F8E"), (244, 163, 4, "2E7F8E")]
MUD_CRACKS = [(196, 160, 2), (210, 172, 3), (240, 173, 3), (262, 166, 2), (230, 144, 3)]
REEDS = [(201, 153), (203, 151), (204, 152), (262, 154), (264, 155), (212, 168), (256, 166)]


def pond_into(d):
    outline, k = [], 0
    for (ax, ay), (bx, by) in zip(POND, POND[1:]):
        n = max(1, int(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5 // 2))
        nx, ny = (by - ay), -(bx - ax)
        nl = (nx * nx + ny * ny) ** 0.5 or 1
        for i in range(n):
            o = POND_WOB[k % len(POND_WOB)]; k += 1
            outline.append((int(round(ax + (bx - ax) * i / n + nx / nl * o)),
                            int(round(ay + (by - ay) * i / n + ny / nl * o))))
    pp = B.poly_pts(outline)
    mud = set()
    for (x, y) in pp:
        rx = 3 + (x // 7) % 3                       # anel de lama mais largo em uns trechos
        for dx in range(-rx, rx + 1):
            for dy in range(-2, 4):
                if abs(dx) / rx + abs(dy) / 3 <= 1:
                    mud.add((x + dx, y + dy))
    for p in mud - pp:
        put(d, p[0], p[1], G_SH)
    for (x, y) in mud - pp:                             # beira molhada, colada na água
        if any((x + a, y + b) in pp for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            put(d, x, y, G_DK)
    for x, y, n in MUD_CRACKS:
        for i in range(n):
            put(d, x + i, y, G_DK)
    top = {}
    for (x, y) in pp:
        top[x] = min(top.get(x, 999), y)
    for (x, y) in pp:
        k = y - top[x]
        d[(x, y)] = "0E2236" if k == 0 else "2E7F8E" if k <= 4 else "1B4A68"
    for x, y, n, c in GLINTS:
        for i in range(n):
            if (x + i, y) in pp:
                d[(x + i, y)] = c
    for x, y in REEDS:
        put(d, x, y, CAA1); put(d, x, y - 1, CAA0 if x % 2 else CAA1)


def varal_into(d):
    # varal entre dois paus no quintal da casa da frente
    for x, top in ((50, 128), (76, 129)):
        for y in range(top, 147):
            put(d, x, y, "3D261C")
    for x in range(51, 76):
        put(d, x, 129 + (1 if 56 <= x <= 70 else 0) + (1 if 60 <= x <= 66 else 0), "4B4A55")
    for x0, w, h, c, sh in [(53, 4, 6, "44609E", "2E3A72"), (59, 5, 5, "E0D5B5", "C1B49A"),
                            (66, 3, 7, "6E1C22", "4A2226"), (71, 3, 4, "C1B49A", "8E8388")]:
        ytop = 130 + (1 if 56 <= x0 <= 70 else 0) + (1 if 60 <= x0 <= 66 else 0)
        for y in range(ytop, ytop + h):
            for x in range(x0, x0 + w):
                put(d, x, y, sh if x == x0 + w - 1 or y == ytop + h - 1 and x % 2 else c)


def pote_into(d, x, yb):
    rows = [".bb.", "bOOb", "OOOb", "OObb", ".bb."]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != ".":
                put(d, x + i, yb - len(rows) + 1 + j, {"b": "7C5A3A", "O": "A8703E"}[ch])
    put(d, x + 4, yb, G_SH); put(d, x + 1, yb + 1, G_SH); put(d, x + 2, yb + 1, G_SH)


def layer_meio():
    d = {}
    pond_into(d)
    varal_into(d)
    for kind, var, x, y in PLACES_MEIO:
        if kind == "juazeiro_atm":
            place(d, KIT.get("juazeiro", var), x, y, remap=ATM_GREEN)
            continue
        place(d, KIT.get(kind, var), x, y, tag=kind if kind in WALL_KINDS else None)
    pote_into(d, 44, 151)
    cabra_into(d, 268, 171)
    # costura: poeira no pé da casa da frente e das cercas
    for x, y, n in [(-4, 152, 3), (45, 151, 2), (52, 151, 3), (96, 152, 2)]:
        for i in range(n):
            put(d, x + i, y, G_FAR)
    return d


def rocado_into(d):
    zone = B.poly_pts(ROCADO)
    for (x, y) in zone:
        if (y - (x - 228) // 40) % 4 == 0:
            d[(x, y)] = G_MID if d.get((x, y)) == G_FAR else G_FAR       # sulco contínuo, quase sem contraste
    for x, y in [(236, 78), (251, 80), (262, 76), (275, 83), (244, 85), (284, 78), (268, 87), (290, 84)]:
        put(d, x, y, G_HAZE); put(d, x, y - 1, G_HAZE)                    # touceiras secas
    posts = [222, 227, 233, 238, 244, 251, 256, 262, 269, 274, 280, 287, 292, 298]
    for x in range(222, 299):
        put(d, x, 91 + (x - 222) // 30, "9E7D52")                         # vara de cima
    for x in posts:
        yb = 92 + (x - 222) // 30
        put(d, x, yb, G_SH); put(d, x, yb - 1, G_SH); put(d, x, yb - 2, "9E7D52")


def cabra_into(d, x, yb):
    rows = ["..WW.....", ".WCW.....", "..CCCCCC.", "..CCCCcc.", "..b.b.bb.", "..b.b..b."]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != ".":
                put(d, x + i, yb - len(rows) + 1 + j, {"W": "3D261C", "C": "E0D5B5", "c": "C1B49A",
                                                       "b": "5C3F35"}[ch])
    put(d, x + 3, yb + 1, G_SH); put(d, x + 4, yb + 1, G_SH); put(d, x + 7, yb + 1, G_SH)


# moita de moldura entrando pelo canto de baixo à esquerda: galhos à mão, cachos de folha nas pontas
FRAME_TWIGS = [[(0, 180), (6, 170), (10, 162), (12, 155)], [(6, 170), (16, 166), (24, 160)],
               [(10, 162), (4, 156)], [(14, 180), (20, 172), (30, 168), (36, 164)], [(20, 172), (22, 164)],
               [(30, 168), (34, 172)], [(2, 168), (0, 166)]]
FRAME_LEAVES = [(0, 172, 7), (8, 176, 6), (4, 162, 5), (12, 156, 5), (14, 166, 6), (22, 160, 5),
                (24, 170, 5), (32, 166, 4), (36, 174, 5), (18, 177, 5), (28, 178, 4), (2, 152, 3),
                (40, 168, 3), (10, 148, 3)]


def frame_bush(d):
    for path in FRAME_TWIGS:
        for a, b in zip(path, path[1:]):
            for (x, y) in seg_pts(a, b):
                put(d, x, y, "3D261C"); put(d, x + 1, y, "4B4A55" if y > 170 else "3D261C")
    for (cx, cy, r) in FRAME_LEAVES:
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r - 1, cx + r + 2):
                lob = 1 + 0.18 * wob(x * 1.3, y * 1.1)          # beira encaroçada de folha
                if ((x - cx) / (r + 1)) ** 2 + ((y - cy) / r) ** 2 <= lob:
                    t = (x - cx) + (y - cy)
                    c = CAA2 if t < -r * 0.9 else CAA1 if t < -r * 0.2 else CAA0 if t < r * 0.7 else "26262F"
                    put(d, x, y, c)
    for path in FRAME_TWIGS[:3]:                          # uns galhos aparecem por cima, entre as folhas
        for (x, y) in seg_pts(path[-2], path[-1]):
            if (x + y) % 3:
                put(d, x, y, "3D261C")


def layer_frente():
    d = {}
    for kind, var, x, y in PLACES_FRENTE:
        place(d, KIT.get(kind, var), x, y)
    frame_bush(d)
    return d


# =====================================================================================================
# 60_luz: o magenta do rasgo pousa no que está virado para ele (cima e esquerda). Cores da paleta, à mão.
# =====================================================================================================
def crack_px():
    out = set()
    for path, wend in CRACKS:
        for a, b in zip(path, path[1:]):
            out |= seg_pts(a, b)
    return out


def layer_luz(base):
    d = {}
    # 1) chão tingido em volta da rachadura e no pé da Árvore (o lado oposto fica com cor de sertão)
    near = {}
    for (x, y) in B.poly_pts([(84, 64), (104, 63), (144, 63), (166, 64), (150, 70), (124, 73), (98, 70)]):
        near[(x, y)] = min(near.get((x, y), 9), 1)
    for q, k in near.items():
        c = base.get(q)
        if q in STREET_PX or c is None or q[1] < HZ:
            continue
        if wob(q[0] * 0.9, q[1] * 1.7) < -0.6 + (2 - k) * 0.5:
            continue                                         # tingido em manchas, beira quebrada
        if c in (G_HAZE, G_HI, G_FAR) and k <= 4:
            d[q] = TINT_G
        elif c == G_MID and k <= 1 + (q[0] + q[1]) % 2:
            d[q] = TINT_G
        elif c == G_SH and k <= 2:
            d[q] = "7E3C28"
    # 2) contraluz magenta de 1 px nas faces viradas para o rasgo (beira esquerda de cada objeto)
    for tag, px in OBJ:
        for (x, y) in px:
            if (x - 1, y) in px or not (0 <= x < W and 0 <= y < H):
                continue
            c0 = base.get((x, y))
            if c0 is None or y > 176:
                continue
            if tag == "arvore" and c0 not in (ST0, ST1, ST2):
                continue                                         # só o tronco que aparece (a copa cobre o resto)
            if tag in WALL_KINDS and c0 not in WALL_COLORS:
                continue                                         # telhado, beiral e madeira: sem contraluz
            strong = tag in ("arvore", "capela_longe", "cruzeiro") or x < 110
            d[(x, y)] = MG_HI if strong else MG
    return {p: c for p, c in d.items() if c}


# =====================================================================================================
# 70_fx: fumaça de fogão, poeira levantada, fiapos acesos soltos do rasgo (quadro 0; anima depois)
# =====================================================================================================
SMOKE_SRC = (140, 77)
DUST = [(70, 126), (150, 140), (172, 120), (40, 160), (172, 160), (96, 132), (126, 170), (240, 182 - 8)]


def layer_fx():
    """fumaça do fogão subindo e deitando com o vento; poeira levantada; laço de 8 quadros."""
    d = {}
    sx, sy = SMOKE_SRC
    for k in range(6):                                  # 6 baforadas, uma nasce a cada 8/6 de quadro
        t = (FRAME * 2 + k * 3) % 16                    # idade (0-15)
        x = sx + int(t * 0.7) + (1 if t % 4 == 3 else 0)
        y = sy - t
        c = "DADDD6" if t < 6 else "B3ACA2" if t < 12 else "8E8388"
        put(d, x, y, c)
        if t < 10:
            put(d, x + 1, y, "B3ACA2" if t > 3 else "DADDD6")
    for i, (x, y) in enumerate(DUST):                   # poeira: sobe e corre para a direita, volta ao laço
        t = (FRAME + i * 3) % 8
        xx, yy = x + t, y - t // 2
        put(d, xx, yy, G_HI)
        if t < 5:
            put(d, xx + 1, yy, G_HI)
    return d


def guide():
    g = {}
    for x in range(210, 311):
        g[(x, 20)] = "F04CA8"; g[(x, 140)] = "F04CA8"
    for y in range(20, 141):
        g[(210, y)] = "F04CA8"; g[(310, y)] = "F04CA8"
    for x in range(0, W, 2):
        g[(x, HZ)] = "F2C14E"
    for y in range(0, H, 3):
        g[(106, y)] = "78C2B8"; g[(213, y)] = "78C2B8"
    for x, y in [(x, y) for x in range(96, 201, 2) for y in (130, 176)] + \
                [(x, y) for y in range(130, 177, 2) for x in (96, 200)]:
        g[(x, y)] = "F2C14E"                          # chão livre para as figuras
    return g


def compose(layers):
    out = {}
    for name in reversed(LAYERS):
        if name != "90_guia":
            out.update(layers.get(name, {}))
    return out


def build_frame(f, static):
    global FRAME
    FRAME = f
    FIG.FRAME = f
    fr = dict(static)
    fr["00_ceu"] = layer_ceu()
    fr["10_fundo"] = layer_fundo()
    fr.update(FIG.figures_layers())
    fr["70_fx"] = layer_fx()
    return fr


def main():
    import subprocess
    global FRAME
    FRAME = 0
    static = {
        "20_meio_fundo": layer_meio_fundo(),
        "30_meio": layer_meio(),
        "50_frente": layer_frente(),
    }
    frames = []
    for f in range(NF):
        OBJ.clear()
        fr = build_frame(f, static)
        below = {}
        for name in ("00_ceu", "10_fundo", "20_meio_fundo", "30_meio"):
            below.update(fr[name])
        fr["60_luz"] = layer_luz(below)
        fr["90_guia"] = guide() if f == 0 else {}
        for name, px in fr.items():
            bad = {c for c in px.values() if c not in B.ALLOWED}
            assert not bad, (name, bad)
        frames.append(fr)
    imgs = [compose(fr) for fr in frames]
    write_ase(OUT / f"{NAME}.aseprite", W, H, LAYERS, frames, B.PALETTE, hidden=("90_guia",),
              tags=(("tear_loop", 0, NF - 1),), dur=125)
    # quadro parado (o 0) para a revisão, como antes
    write_png(OUT / f"{NAME}_scene.png", W, H, imgs[0])
    write_png(OUT / f"{NAME}_scene_x4.png", W, H, imgs[0], scale=4)
    write_png(OUT / f"{NAME}_scene_guide_x4.png", W, H, {**imgs[0], **frames[0]["90_guia"]}, scale=4)
    # folha 1× (8 quadros numa linha) e prévia x4 de 3 quadros (1, 4, 7), como nas outras cenas
    sheet = {}
    for i, im in enumerate(imgs):
        for (x, y), c in im.items():
            sheet[(x + i * W, y)] = c
    write_png(OUT / f"{NAME}_sheet.png", W * NF, H, sheet)
    prev = {}
    for k, i in enumerate((1, 4, 7)):
        for (x, y), c in imgs[i].items():
            prev[(x + k * (W + 2), y)] = c
        for y in range(H):
            prev[(k * (W + 2) - 2, y)] = "26262F"; prev[(k * (W + 2) - 1, y)] = "26262F"
    write_png(OUT / f"{NAME}_preview_x4_3frames.png", 3 * W + 4, H, {p: c for p, c in prev.items() if p[0] >= 0},
              scale=4)
    tmp = HERE / "_frames"
    tmp.mkdir(exist_ok=True)
    for i, im in enumerate(imgs):
        write_png(tmp / f"f{i}.png", W, H, im)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", "8", "-i", str(tmp / "f%d.png"),
                    "-vf", "scale=1920:1080:flags=neighbor,split[a][b];[a]palettegen=reserve_transparent=0[p];"
                    "[b][p]paletteuse=dither=none", "-loop", "0", str(OUT / f"{NAME}_x6.gif")], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "9", "-framerate", "8",
                    "-i", str(tmp / "f%d.png"), "-vf", "scale=1920:1080:flags=neighbor,fps=24,format=yuv420p",
                    "-c:v", "libx264", "-crf", "16", "-t", "10", str(OUT / f"{NAME}_1080p_10s.mp4")], check=True)
    print("ok")


if __name__ == "__main__":
    main()
