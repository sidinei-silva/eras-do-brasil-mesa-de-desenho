"""Cena 08: estudo ×2 das outras 5 figuras numa folha só (1A, 2A, 3C, 5C, 6B), com cor e teste de silhueta.

Escala ×2 da cena. Adulto com 36 px de corpo e cabeça de ~5,8 px (6,2 cabeças); na cena vira ~18 px.
Cada figura: esqueleto à mão -> volumes (segmentos grossos, discos, polígonos) -> cor por região -> luz de cima à
esquerda -> contorno #1A1515. Mãos e detalhes pequenos pixel a pixel.
Uso: python3 -B figures_study.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ase import write_ase, write_png  # noqa: E402
import util as B  # noqa: E402
from saci_study import seg, limb, disc  # noqa: E402

CW, CH = 64, 80
GY = 74                     # chão (pés)
OUT = HERE.parent / "personagens"
NAME = "char_tear_figures_study_x2_ref"
INK = "1A1515"
BG, BG_G = "B3ACA2", "9E7D52"
W_DEEP, W_MID, W_HI = "1B4A68", "2E7F8E", "78C2B8"

# rampas (base, luz, sombra) por material; cada figura usa as suas
SKIN_A = ("A8683F", "D39A6C", "8C5236")          # pele clara-morena
SKIN_B = ("8C5236", "A8683F", "5A3426")          # pele morena
SKIN_C = ("5A3426", "8C5236", "2A1814")          # pele escura
SKIN_I = ("D39A6C", "E3B288", "A8683F")          # Iara
CRU = ("E0D5B5", "E0D5B5", "C1B49A")
CRU_SH = ("C1B49A", "C1B49A", "8E8388")
ANIL = ("44609E", "6E92BE", "2E3A72")
RED = ("C9402E", "C9402E", "6E1C22")
COURO = ("8A4228", "B56A3A", "5A2620")
COURO_DK = ("5A2620", "8A4228", "2E1519")
TERRA = ("7C5A3A", "A8703E", "3D261C")           # chapéu de couro curtido, mais pardo que o gibão
PALHA = ("D8B67A", "F0E2B6", "A8703E")
HAIR = ("221A25", "392A31", "221A25")
HAIR_I = ("392A31", "5A4448", "221A25")
TAIL = ("2E7F8E", "78C2B8", "1B4A68")
FOLHA = ("3D7A3C", "86B04F", "3B4238")
FLAME = ("F2C14E", "F0E2B6", "C9402E")
CINZA = ("5E5664", "8E8388", "392A31")


def P(pts):
    return B.poly_pts([(int(round(x)), int(round(y))) for x, y in pts])


def shade(region, ramp):
    base, lt, sh = ramp
    out = {}
    for (x, y) in region:
        c = base
        if (x - 1, y) not in region or (x, y - 1) not in region:
            c = lt
        if (x + 1, y) not in region or (x + 1, y + 1) not in region:
            c = sh
        out[(x, y)] = c
    return out


# ---------------------------------------------------------------------------------------------------------
# Cada figura devolve uma lista de (região, rampa) de trás para a frente, e extras (pixels soltos à mão).
# Coordenadas na célula 64×80, pés em y=74. Todas olham para a esquerda (para o Rasgo).
# ---------------------------------------------------------------------------------------------------------
def fig_1A():
    """1A: homem apontando o Rasgo, braço a 45° para cima e para a esquerda, chapéu de palha. Base larga."""
    parts = [
        (limb([(35.5, 47), (37.5, 52), (37.5, 57)], 1.2), SKIN_B),              # braço de trás, caído
        (limb([(35, 57), (36.5, 65), (38.5, 72.5)], 1.6), ANIL),                # perna de trás
        (limb([(38.5, 73.5), (41, 74)], 1.0), COURO_DK),                       # pé de trás
        (limb([(32, 57), (29.5, 65), (27.5, 72.5)], 1.6), ANIL),               # perna da frente
        (limb([(27.5, 73.5), (24.5, 74)], 1.0), COURO_DK),                     # pé da frente
        (P([(29.8, 45.5), (37, 45.5), (36.8, 51), (36.5, 57.5), (30.5, 57.5), (30.4, 51)]), CRU),   # camisa
        (P([(30.4, 56), (36.6, 56), (36.4, 58.5), (30.6, 58.5)]), COURO_DK),  # cinto
        (disc((33, 41), 2.6, 3.0) | {(30, 41), (30, 42)}, SKIN_B),             # cabeça, nariz à esquerda
        (limb([(31, 47), (26, 44.5), (21.5, 41)], 1.15), CRU),                 # manga do braço que aponta
        (P([(27.5, 35.5), (34.5, 35.5), (35, 38.2), (27.2, 38.2)]), PALHA),   # copa do chapéu
        (P([(28, 38.2), (38, 38.2), (37.5, 39.4), (28.4, 39.4)]), PALHA),     # aba
    ]
    extra = {(20, 40): SKIN_B[0], (19, 39): SKIN_B[0], (18, 38): SKIN_B[1], (20, 41): SKIN_B[2],
             (21, 40): SKIN_B[0],                                              # mão com o dedo apontando
             (31, 40): INK, (31, 43): SKIN_B[2], (37, 57): SKIN_B[2], (38, 57): SKIN_B[0]}
    return parts, extra


def fig_2A():
    """2A: mulher recuando: passo largo para trás, tronco jogado para trás, antebraços diante do rosto, saia."""
    parts = [
        (limb([(41.5, 47.5), (45, 51), (48.5, 53.5)], 1.1), SKIN_C),           # braço de trás, jogado para trás
        (P([(41.5, 38.5), (44.5, 38), (45.5, 41), (43, 43.2)]), HAIR),         # coque atrás da cabeça
        (limb([(42, 65), (45, 69.5), (48, 73)], 1.3), SKIN_C),                  # canela de trás (passo atrás)
        (limb([(48, 73.8), (50.5, 74)], 0.9), COURO_DK),
        (limb([(35.5, 65), (34, 69.5), (33, 73)], 1.3), SKIN_C),                # canela da frente
        (limb([(33, 73.8), (30.5, 74)], 0.9), COURO_DK),
        (P([(35, 54), (42, 54), (46.5, 61), (48.5, 67.5), (41.5, 68.5), (35, 68), (32, 66.5)]), RED),   # saia
        (P([(35.6, 46), (41.8, 47), (42.4, 51.5), (41.8, 55), (35.4, 55), (35.2, 50.5)]), CRU),    # blusa
        (disc((39.2, 41.5), 2.6, 3.0) | {(36.3, 42)}, SKIN_C),                  # cabeça jogada para trás
        (P([(36.8, 38.2), (41.6, 37.8), (42.6, 40), (38.8, 39.4), (36.8, 40)]), HAIR),
        (limb([(36.5, 47), (31.5, 48.5), (31, 41)], 1.15), SKIN_C),            # braço da frente: antebraço em pé
    ]
    extra = {(30, 39): SKIN_C[0], (31, 39): SKIN_C[1], (30, 40): SKIN_C[1], (31.5, 38): SKIN_C[0],
             (49.5, 54): SKIN_C[0], (50, 53): SKIN_C[1],                       # mão de trás aberta
             (37, 60): RED[2], (41, 62): RED[2], (39, 65): RED[2], (44, 64): RED[2]}
    return parts, extra


def fig_3C():
    """3C: vaqueiro que solta a enxada e ergue as mãos. Chapéu de couro de aba virada, gibão."""
    parts = [
        (limb([(35, 46.5), (40, 44), (42, 37.5)], 1.15), COURO),             # braço de trás erguido (gibão)
        (limb([(34, 57), (35, 65), (35.5, 72.5)], 1.6), CINZA),
        (limb([(35.5, 73.5), (38, 74)], 1.0), COURO_DK),
        (limb([(31, 57), (30, 65), (29.5, 72.5)], 1.6), CINZA),
        (limb([(29.5, 73.5), (26.5, 74)], 1.0), COURO_DK),
        (P([(29, 45.5), (36, 45.5), (36.5, 51), (36.3, 58), (29.3, 58), (29, 51)]), COURO),   # gibão
        (P([(31.5, 46), (33.5, 46), (33.2, 52), (31.8, 52)]), CRU_SH),          # camisa aparecendo no peito
        (disc((32.2, 41), 2.6, 3.0) | {(29.3, 41.5)}, SKIN_A),
        (limb([(29.5, 46.5), (24.5, 44), (22.5, 37.5)], 1.15), COURO),            # braço da frente erguido
        (P([(29, 35), (35.5, 35), (36, 38.3), (28.6, 38.3)]), TERRA),           # copa do chapéu de couro
        (P([(26.8, 37.2), (28.5, 38.5), (36, 38.5), (38, 37.2), (37.4, 39.4), (27.4, 39.4)]), TERRA),  # aba de meia-lua
    ]
    extra = {(22, 36): SKIN_A[0], (21, 36): SKIN_A[1], (22, 35): SKIN_A[1], (23, 35): SKIN_A[0],   # mãos abertas
             (42, 36): SKIN_A[0], (43, 36): SKIN_A[0], (42, 35): SKIN_A[1], (41, 35): SKIN_A[1],
             (30, 40): INK, (33, 38.6): "F0E2B6", (34, 38.6): "F0E2B6"}
    # a enxada caindo, solta, longe das mãos: cabo inclinado e lâmina
    for q in B.polyline_pts([(22, 56), (16, 67)]):
        extra[q] = "7C5A3A"
    for q in B.polyline_pts([(23, 56), (17, 67)]):
        extra[q] = "A8703E"
    for q in [(13, 66), (14, 67), (15, 68), (13, 67), (14, 68), (15, 67), (16, 68)]:
        extra[q] = "7B7880"
    extra[(13, 68)] = "4B4A55"; extra[(14, 69)] = "4B4A55"
    return parts, extra


def fig_5C():
    """5C: Curupira em pé, braços abertos, cabelo de fogo para cima, pés virados para trás. Tamanho de menino."""
    parts = [
        (limb([(30.5, 62), (30.2, 67.5), (30, 72.5)], 1.35), SKIN_B),
        (limb([(34, 62), (34.3, 67.5), (34.5, 72.5)], 1.35), SKIN_B),
        # pés para trás: os dedos apontam para a direita (ele olha para a esquerda)
        (limb([(29.5, 73.6), (32.5, 74)], 0.9), SKIN_B),
        (limb([(34, 73.6), (37, 74)], 0.9), SKIN_B),
        (P([(28.8, 53), (35.6, 53), (35.4, 58), (35, 62), (29.4, 62), (29, 58)]), SKIN_B),   # tronco
        (P([(28.8, 59.5), (35.6, 59.5), (36.2, 64), (33.6, 63), (32.2, 65), (30.8, 63), (28.2, 64)]), FOLHA),  # tanga
        (limb([(29, 54), (25, 53), (21.5, 49)], 1.1), SKIN_B),                   # braços abertos, cotovelo
        (limb([(35.5, 54), (39.5, 53), (43, 49)], 1.1), SKIN_B),
        (disc((32.2, 48.5), 2.7, 3.0) | {(29.4, 49)}, SKIN_B),
        # cabelo de fogo: línguas para cima, de comprimentos diferentes (à mão)
        (P([(28.8, 47), (28.5, 43), (26.5, 37.5), (29.5, 40.5), (29.5, 34), (31.8, 39), (33, 30.5), (34.2, 38.5),
            (36.5, 33), (36, 40), (38.2, 37.5), (36.4, 44), (36.2, 47), (32.5, 45.6)]), FLAME),
    ]
    extra = {(21, 48): SKIN_B[0], (20, 47): SKIN_B[1], (21, 47): SKIN_B[0], (43.5, 48): SKIN_B[0],
             (44, 47): SKIN_B[0], (43, 47): SKIN_B[1],                         # mãos
             (30, 48): INK}
    return parts, extra


def fig_6B():
    """6B: Iara dentro do açude, água na cintura, braços erguidos; cabelo longo e molhado cobre o peito."""
    parts = [
        (P([(34.5, 39), (37.6, 40.5), (38.4, 46), (38.8, 54), (39.4, 60), (36.6, 60), (36.4, 52), (36, 46)]), HAIR_I),
        (P([(46.5, 60), (48.5, 60), (48.2, 56.5), (50.5, 52.5), (53.5, 50.5), (52.4, 54.5), (50, 57),
            (48.8, 58.5), (47.6, 57.5), (46, 54), (44, 50.5), (46.4, 52.8), (47.6, 56)]), TAIL),     # nadadeira
        (P([(29.8, 47.5), (36.4, 47.5), (36.6, 53), (36.2, 60), (30, 60), (29.6, 53)]), SKIN_I),   # tronco
        (limb([(36, 48), (41.5, 45), (43.5, 38)], 1.15), SKIN_I),                # braços erguidos em V
        (limb([(30, 48), (26.5, 44), (25.5, 37.5)], 1.15), SKIN_I),
        (disc((33, 42.5), 2.6, 3.0) | {(30.2, 43)}, SKIN_I),
        (P([(30.4, 40.2), (31.4, 38.6), (33.5, 38.2), (36, 39.2), (36.8, 41.6), (35.4, 40.4), (33, 39.8),
            (31, 40.6)]), HAIR_I),                                               # topo (sem franja: rosto livre)
        (P([(30.4, 46), (32, 45.5), (33.2, 49), (32.8, 55), (31, 56.5), (30, 53)]), HAIR_I),   # mecha na frente
    ]
    extra = {(25, 36): SKIN_I[0], (24.5, 35): SKIN_I[1], (26, 36): SKIN_I[0],
             (43.5, 36.5): SKIN_I[0], (44, 35.5): SKIN_I[1], (43, 36.5): SKIN_I[1],
             (31, 42): INK, (31, 44): SKIN_I[2], (37, 50): HAIR_I[1], (38, 55): HAIR_I[1]}
    return parts, extra


WATER_Y = 60


def render(fn, water=False):
    parts, extra = fn()
    img = {}
    sil = set()
    for region, ramp in parts:
        region = {(int(round(x)), int(round(y))) for (x, y) in region}
        if ramp is FLAME:
            for (x, y) in region:
                k = min(abs(x - a) + abs(y - b) for (a, b) in
                        [q for q in ((x + i, y + j) for i in range(-3, 4) for j in range(-3, 4)) if q not in region]
                        or [(x + 9, y)])
                img[(x, y)] = "C9402E" if k <= 1 else "F2C14E" if k <= 2 or y < 41 else "F0E2B6"
            for (x, y) in region:
                if (x + 1, y) not in region and k > 0 and y > 42:
                    img[(x, y)] = "6E1C22"
            sil |= region
            continue
        img.update(shade(region, ramp))
        sil |= region
    for (x, y), c in extra.items():
        q = (int(round(x)), int(round(y)))
        img[q] = c
        if c != INK:
            sil.add(q)
    if water:                                       # corta o corpo na linha d'água
        img = {q: c for q, c in img.items() if q[1] < WATER_Y}
        sil = {q for q in sil if q[1] < WATER_Y}
    line = {}
    for (x, y) in sil:
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if q not in sil and not (water and q[1] >= WATER_Y):
                line[q] = INK
    img.update(line)
    return img, sil | set(line)


def water_cell():
    d = {}
    for y in range(WATER_Y, CH):
        for x in range(CW):
            d[(x, y)] = W_MID if y < WATER_Y + 4 else W_DEEP
    for x0, y, n in [(8, 63, 6), (20, 66, 5), (44, 62, 7), (52, 67, 4), (12, 70, 5), (38, 71, 6)]:
        for i in range(n):
            d[(x0 + i, y)] = W_HI if y < 66 else W_MID
    for x in range(24, 44):                         # anel na cintura e brilho na linha d'água
        if x not in range(29, 37):
            d[(x, WATER_Y)] = W_HI
    for x in range(26, 41):
        if x % 3:
            d[(x, WATER_Y + 1)] = W_MID
    return d


FIGS = [("1A", fig_1A, False), ("2A", fig_2A, False), ("3C", fig_3C, False), ("5C", fig_5C, False),
        ("6B", fig_6B, True)]


def guide_ticks(ox):
    g = {}
    for y in range(CH):
        if y in (38, 74):
            for x in range(54, 62):
                g[(ox + x, y)] = "F04CA8"
    for k in range(7):                              # 6 cabeças de 5,8 px, do topo da cabeça ao pé
        y = round(38 + k * 5.8)
        g[(ox + 58, y)] = "F2C14E"; g[(ox + 59, y)] = "F2C14E"
    return g


def main():
    gap = 4
    SW = len(FIGS) * (CW + gap) + gap
    SH = 2 * CH + 3 * gap
    sheet = {(x, y): "26262F" for x in range(SW) for y in range(SH)}
    layers = {"guia": {}, "fundo_neutro": {}, "silhuetas": {}}
    for i, (name, fn, water) in enumerate(FIGS):
        ox = gap + i * (CW + gap)
        oy2 = 2 * gap + CH
        bg = {}
        for y in range(CH):
            for x in range(CW):
                bg[(x, y)] = BG if y < GY + 1 else BG_G
        if water:
            bg.update(water_cell())
        img, sil = render(fn, water)
        lay = {}
        for (x, y), c in bg.items():
            sheet[(ox + x, gap + y)] = c; sheet[(ox + x, oy2 + y)] = c
            layers["fundo_neutro"][(ox + x, gap + y)] = c
            layers["fundo_neutro"][(ox + x, oy2 + y)] = c
        for (x, y), c in img.items():
            if 0 <= x < CW and 0 <= y < CH:
                sheet[(ox + x, gap + y)] = c
                lay[(ox + x, gap + y)] = c
        for (x, y) in sil:
            if 0 <= x < CW and 0 <= y < CH:
                sheet[(ox + x, oy2 + y)] = INK
                layers["silhuetas"][(ox + x, oy2 + y)] = INK
        if water:                                   # água por cima da silhueta também (ela está dentro)
            for x in range(CW):
                for y in range(WATER_Y, CH):
                    sheet[(ox + x, oy2 + y)] = bg[(x, y)]
        layers[f"fig_{name}"] = lay
        if name != "5C" and name != "6B":
            layers["guia"].update({(k[0], k[1] + gap): v for k, v in guide_ticks(ox).items()})
    order = ["guia"] + [f"fig_{n}" for n, _, _ in FIGS] + ["silhuetas", "fundo_neutro"]
    for n, px in layers.items():
        bad = {c for c in px.values() if c not in B.ALLOWED}
        assert not bad, (n, bad)
    write_ase(OUT / f"{NAME}.aseprite", SW, SH, order, [layers], B.PALETTE, hidden=("guia",),
              tags=(("estudo", 0, 0),), dur=125)
    write_png(OUT / f"{NAME}.png", SW, SH, sheet)
    write_png(OUT / f"{NAME}_preview_x8.png", SW, SH, sheet, scale=8)
    write_png(OUT / f"{NAME}_guide_x8.png", SW, SH, {**sheet, **layers["guia"]}, scale=8)
    print("ok")


if __name__ == "__main__":
    main()
