"""Cena 08: as 6 figuras redesenhadas à mão na escala da cena (módulo 14, passo 3), uma subcamada cada.

Nada é reduzido com filtro: cada figura é um desenho em texto (ASCII), pixel a pixel, no tamanho da sua distância
(quem está mais longe é menor). Pessoas viradas para o Rasgo (de costas ou de três-quartos, olhando para o alto à
esquerda); encantados chegando, sem medo.
Contorno SELETIVO: cada pixel de contorno pega o tom mais escuro da parte que ele contorna; preto #1A1515 só no
ponto de contato com o chão. Contraluz magenta de 1 px no lado virado para o Rasgo (esquerda, metade de cima).
Posições escritas à mão (FIG_PLACES), sempre pelo ponto de apoio (pé no chão; Iara: linha d'água).
Uso: importado pelo scene.py; python3 -B figures_scene.py gera a folha de revisão ×8.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ase import write_png  # noqa: E402

INK = "1A1515"
FRAME = 0                  # quadro da animação, posto pelo scene.py
RIM = "9C2470"             # contraluz do Rasgo

# tom mais escuro de cada rampa (o contorno seletivo usa este)
DARK = {
    "A8683F": "5A3426", "8C5236": "5A3426", "D39A6C": "8C5236", "E3B288": "A8683F", "5A3426": "2A1814",
    "2A1814": "2A1814", "E0D5B5": "8E8388", "C1B49A": "8E8388", "8E8388": "5E5664", "44609E": "1F1C3E",
    "2E3A72": "1F1C3E", "C9402E": "4A2226", "6E1C22": "4A2226", "D8B67A": "7E3C28", "A8703E": "5A2620",
    "8A4228": "2E1519", "5A2620": "2E1519", "7C5A3A": "3D261C", "3D261C": "2E1519", "221A25": "221A25",
    "392A31": "221A25", "5A4448": "221A25", "5E5664": "392A31", "3D7A3C": "3B4238", "3B4238": "26262F",
    "F2C14E": "C9402E", "F0E2B6": "C9402E", "2E7F8E": "1B4A68", "78C2B8": "2E7F8E", "1B4A68": "0E2236",
    "7B7880": "4B4A55", "4B4A55": "26262F",
}

# legendas (cor B2 de cada letra)
COMMON = {"W": "3D261C"}
L_1A = {**COMMON, "H": "D8B67A", "h": "A8703E", "N": "392A31", "S": "8C5236", "s": "5A3426", "L": "A8683F",
        "C": "E0D5B5", "c": "C1B49A", "b": "5A2620", "A": "44609E", "a": "2E3A72"}
L_2A = {**COMMON, "K": "221A25", "J": "392A31", "S": "5A3426", "s": "2A1814", "L": "8C5236",
        "C": "E0D5B5", "c": "C1B49A", "R": "C9402E", "r": "6E1C22"}
L_3C = {**COMMON, "T": "7C5A3A", "t": "3D261C", "L": "D39A6C", "S": "A8683F", "s": "8C5236",
        "G": "8A4228", "g": "5A2620", "Y": "5E5664", "y": "392A31"}
L_5C = {**COMMON, "e": "2A1814", "R": "C9402E", "Y": "F2C14E", "O": "F0E2B6", "L": "A8683F", "S": "8C5236", "s": "5A3426",
        "G": "3D7A3C", "g": "3B4238"}
L_6B = {"h": "392A31", "j": "5A4448", "L": "E3B288", "I": "D39A6C", "i": "A8683F", "e": "221A25",
        "T": "3D7A3C", "t": "3B4238", "U": "86B04F"}                  # cauda verde, ligada ao corpo
L_FIN = {"T": "3D7A3C", "t": "3B4238", "U": "86B04F"}           # cauda verde: contrasta com a água
L_SACI = {**COMMON, "R": "C9402E", "r": "6E1C22", "L": "8C5236", "S": "5A3426", "s": "2A1814",
          "C": "C1B49A", "c": "8E8388", "E": "F2C14E"}

# 1A (rua, distância média: 12 px): de costas, três-quartos, apontando o Rasgo no alto à esquerda
F_1A = ["S..........",
        ".S....HH...",
        "..S..HHHHh.",
        "...C..NNs..",
        "....CCCCCc.",
        ".....CCCCc.",
        ".....CCCCc.",
        ".....bbbbb.",
        ".....AA.aa.",
        ".....Aa..a.",
        "....WW...WW"]
# 2A (primeiro plano, junto da casa da frente: 27 px): de lado/três-quartos para o Rasgo, recuando; antebraço
# diante do rosto, o outro braço jogado para trás, passo largo para trás, pernas à vista
F_2A = ["....L...............",
        "....LS..KKKK........",
        "....SS.KKKKKJJ......",
        ".....S.LKKKKJJJ.....",
        ".....S.LSSKKJJ......",
        ".....S..SsK.........",
        "......S.CCCCc.......",
        ".....SSCCCCCCcS.....",
        "........CCCCCc.SS...",
        "........CCCCCc...SS.",
        "........CCCCCc....Ss",
        ".......RRRRRRrr.....",
        ".......RRRRRRrrr....",
        "......RRRRRRRrrrr...",
        "......RRRRRRRRrrrr..",
        ".....RRRRRRRRRRrrrr.",
        ".....RRRRRRRRRRRrrr.",
        "......rRRRRRRRRrrr..",
        ".......LS....Ss.....",
        ".......LS.....Ss....",
        "......LS.......Ss...",
        "......LS.......Ss...",
        ".....LS.........Ss..",
        ".....WW..........WW.",
        "....WWW..........WWW"]
# 3C (rua, mais no fundo: 10 px): de costas, braços erguidos; a enxada fica no chão ao lado
F_3C = ["L.....L",
        "G.TTT.G",
        "GTTTTtG",
        ".GsSsG.",
        "..GGGg.",
        "..YY.y.",
        "..Yy.y.",
        ".WW..WW"]
ENXADA = [(-7, 0, "4B4A55"), (-6, 0, "7B7880"), (-5, 0, "A8703E"), (-4, 0, "A8703E"), (-3, 0, "7C5A3A"),
          (-6, 1, "3D261C"), (-4, 1, "3D261C")]
# 5C (primeiro plano, à direita: 28 px): Curupira entrando, andando para a esquerda, o fogo deitado para trás
F_5C = [".......R........",
        "....R..RR...R...",
        "....RR.RYR.RR...",
        ".....RRYYRRYRR..",
        ".....RYYOYYYRR..",
        ".....RYOOOYYR...",
        "......RYOOYR....",
        ".....LSSSSs.....",
        "....LSeSSSs.....",
        "....LSSSSs......",
        ".....SSSs.......",
        "......SSs.......",
        ".....SSSSSs.....",
        "....SSSSSSs.....",
        "...SS.SSSSsS....",
        "..SS..SSSSs.Ss..",
        "..L...SSSSs..s..",
        "......GGGGg.....",
        ".....GGgGGgg....",
        ".....SS...ss....",
        "....SS.....ss...",
        "....Ss......ss..",
        "...SS.......ss..",
        "...Ss........ss.",
        "..SSs........Sss",
        ".SSS.........sS."]
FLAMES = [None,
          ["........R.......",
           ".....R..RR..R...",
           "....RR.RYRR.RR..",
           ".....RRYYRRYYR..",
           ".....RYYOYYYR...",
           ".....RYOOOYYRR..",
           "......RYOOYR...."],
          ["......R.....R...",
           "....R.RR...RR...",
           "....RRRYR.RYR...",
           ".....RYYYRRYRR..",
           ".....RYYOOYYR...",
           ".....RYOOOYYR...",
           "......RYOOYR...."]]
FLAME_SEQ = [0, 1, 2, 1, 0, 2, 1, 2]


# 6B: Iara em pé na água até a cintura, três-quartos para o povo; a cauda sai da água atrás dela, ligada às
# costas na linha d'água, e se curva para cima até a nadadeira. A última linha é a linha d'água.
F_6B = ["....hhhh..........",
        "...hhhhhh.........",
        "..hLIIhhhh........",
        "..hIeIihhh........",
        "..hLIIihhhh.......",
        "...hIiihhhh.......",
        "...LIIIihhhh......",
        "..LIIIIIihhh......",
        ".L..IIIIihhh..U.T.",
        "Li..IIIIi.hh...UT.",
        "Li..IIIIi..h..UTT.",
        ".i..IIIIii...TTt..",
        "....IIIIiiTTTTt...",
        "....IIIIiiTTt....."]
# Saci (chão aberto do meio, sozinho): o redemoinho é desenhado em volta
F_SACI = [".....RRr.....",
          "....RRRRr....",
          "L...RRRRrr..L",
          "S...LSSs..r.S",
          ".S.ELSSs...S.",
          "..SSSSSSsSS..",
          ".....SSSs....",
          ".....SSSs....",
          ".....CCCc....",
          "......SS.....",
          "......Ss.....",
          "......Ss.....",
          ".....SSs....."]


def sprite(rows, legend, apoio_x, ground=True, rim=True, rim_frac=0.6):
    """{(dx,dy): cor} relativo ao apoio (meio dos pés na última linha), com contorno seletivo e contraluz."""
    h = len(rows)
    fill = {}
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                fill[(x - apoio_x, y - (h - 1))] = legend[ch]
    line = {}
    for (x, y), c in fill.items():
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if q in fill:
                continue
            if ground and q[1] == 1:
                line[q] = INK                                     # contato com o chão: o único preto
            elif q not in line:
                line[q] = DARK.get(c, c)
    if rim:
        top = -(h - 1)
        for (x, y) in list(line):
            if (x + 1, y) in fill and (x - 1, y) not in fill and y <= top + int(h * rim_frac):
                line[(x, y)] = RIM                                # lado virado para o Rasgo
    return {**line, **fill}


def put(d, x, y, c):
    if 0 <= x < 320 and 0 <= y < 180:
        d[(x, y)] = c


def place(d, spr, ax, ay):
    for (x, y), c in spr.items():
        put(d, ax + x, ay + y, c)


def contact_shadow(d, x0, x1, y):
    for x in range(x0, x1 + 1):
        put(d, x, y, "7C5A3A")


def whirl_scene(cx, base_y, phase=0.0):
    """redemoinho na escala da cena: hélice de 2,5 voltas num cone de 27 px; trás e frente separados."""
    back, front = {}, {}
    top = base_y - 27
    for ph in (phase, phase + 2.3):
        for k in range(500):
            t = k / 500
            y = base_y + (top - base_y) * t
            r = 4.5 + (base_y - y) * 0.27
            th = ph + t * 2.5 * 2 * math.pi
            x = cx + r * math.cos(th) + (1 if t > 0.6 else 0)
            yy = y + r * 0.34 * math.sin(th)
            q = (int(round(x)), int(round(yy)))
            side = math.cos(th)
            if math.sin(th) > 0:
                front[q] = "E0D5B5" if side < -0.35 else "D8B67A" if side < 0.5 else "C1B49A"
            else:
                back[q] = "7C5A3A" if side < 0 else "45383E"
            if t > 0.55:                                          # voltas de cima com 2 px
                q2 = (q[0], q[1] + 1)
                (front if math.sin(th) > 0 else back).setdefault(q2, front.get(q) or back.get(q))
    for x in range(cx - 5, cx + 6):
        back[(x, base_y)] = "D8B67A" if abs(x - cx) < 4 else "C1B49A"
        if abs(x - cx) < 3:
            back[(x, base_y - 1)] = "E0D5B5"
    return back, front


# ---------------------------------------------------------------------------------------------------------
# LISTA DE POSIÇÕES (à mão). Cada figura num lugar com função; ~20 px ou mais entre elas; nada na legenda.
# ---------------------------------------------------------------------------------------------------------
FIG_PLACES = {
    "1A": (84, 108),           # na rua, em frente ao bloco de 3 casas, apontando o Rasgo
    "3C": (140, 98),           # no meio da rua, mais no fundo (menor), a enxada caída
    "2A": (62, 177),           # primeiro plano, junto da casa da frente, recuando
    "SACI": (150, 152),        # sozinho no chão aberto do meio, girando
    "6B": (216, 163),          # Iara em pé na água até a cintura
    "5C": (284, 178),          # Curupira em primeiro plano, entrando pela direita, perto do curral
}
# pegadas do Curupira (3 px): atrás dele, à direita, com o dedo apontando para a direita (o contrário de onde vai)
PRINTS = [(293, 177), (297, 179), (301, 177)]


def figures_layers():
    """devolve {nome da subcamada: pixels}: uma subcamada por figura (módulo 16)."""
    L = {}
    d = {}
    ax, ay = FIG_PLACES["1A"]
    contact_shadow(d, ax - 2, ax + 5, ay + 1)
    place(d, sprite(F_1A, L_1A, 7, rim_frac=0.3), ax, ay)
    L["40_fig_1A"] = d
    d = {}
    ax, ay = FIG_PLACES["3C"]
    contact_shadow(d, ax - 2, ax + 4, ay + 1)
    for dx, dy, c in ENXADA:
        put(d, ax + dx, ay + dy, c)
    place(d, sprite(F_3C, L_3C, 3, rim_frac=0.3), ax, ay)
    L["40_fig_3C"] = d
    d = {}
    ax, ay = FIG_PLACES["2A"]
    contact_shadow(d, ax - 6, ax + 12, ay + 1)
    place(d, sprite(F_2A, L_2A, 9), ax, ay)
    L["40_fig_2A"] = d
    # Saci: o redemoinho de trás, o Saci erguido do chão, a volta da frente na cintura
    d = {}
    sx, sy = FIG_PLACES["SACI"]
    back, front = whirl_scene(sx, sy, phase=-FRAME * math.pi / 4)
    for (x, y), c in back.items():
        put(d, x, y, c)
    saci = sprite(F_SACI, L_SACI, 6, ground=False)
    place(d, saci, sx, sy - 5)
    body = {(sx + x, sy - 5 + y) for (x, y) in saci}
    waist = sy - 5 - 4
    cross = FRAME in (1, 2, 5, 6)                          # a volta cruza o corpo só nestes quadros
    for (x, y), c in front.items():
        if y <= sy - 10 and abs(x - sx) <= 8:
            continue                                        # acima da cintura a frente some: braços e gorro à vista
        if (x, y) not in body or (cross and y in (waist, waist + 1)):
            put(d, x, y, c)
    put(d, sx - 4, sy - 5 - 9, "B3ACA2")                    # fiapo de fumaça do cachimbo
    L["40_fig_saci"] = d
    # Iara: da linha d'água para cima; braços na margem; nadadeira fora d'água à direita; anel de água
    d = {}
    ix, iy = FIG_PLACES["6B"]
    spr = {q: c for q, c in sprite(F_6B, L_6B, 6, ground=False).items() if q[1] <= 0}
    place(d, spr, ix, iy)
    for k in (0, 4):                                        # dois anéis abrindo, um a cada 4 quadros
        t = (FRAME + k) % 8
        rx = 5 + t * 1.6
        for dx in range(-int(rx) - 1, int(rx) + 2):
            e = abs(dx) / rx
            if 0.82 <= e <= 1.0 and not (-1 <= dx <= 3):
                yy = iy + 1 + (1 if t > 4 and abs(dx) < rx * 0.9 else 0)
                put(d, ix + dx, yy, "78C2B8" if t < 4 else "2E7F8E")
    L["40_fig_iara"] = d
    # Curupira: pegadas atrás (3 px cada: calcanhar escuro à esquerda, dedos à direita), depois ele
    d = {}
    for (x, y) in PRINTS:
        put(d, x, y, "45383E"); put(d, x + 1, y, "7C5A3A"); put(d, x + 2, y - 1, "45383E")
    ax, ay = FIG_PLACES["5C"]
    contact_shadow(d, ax - 6, ax + 10, ay + 1)
    fl = FLAMES[FLAME_SEQ[FRAME % 8]]
    rows = (fl + F_5C[7:]) if fl else F_5C
    place(d, sprite(rows, L_5C, 7, rim_frac=0.33), ax, ay)
    L["40_fig_curupira"] = d
    return L


FIG_LAYER_NAMES = ["40_fig_1A", "40_fig_3C", "40_fig_2A", "40_fig_saci", "40_fig_iara", "40_fig_curupira"]


def review_sheet():
    """folha ×8 só com as figuras reduzidas, lado a lado, sobre o chão da cena."""
    items = [(F_1A, L_1A, 7), (F_3C, L_3C, 3), (F_2A, L_2A, 9), (F_SACI, L_SACI, 6), (F_6B, L_6B, 6),
             (F_5C, L_5C, 7)]
    W, H = 6 * 26, 34
    img = {(x, y): ("B3ACA2" if y < 29 else "9E7D52") for x in range(W) for y in range(H)}
    for i, (rows, leg, ax) in enumerate(items):
        place(img, sprite(rows, leg, ax), i * 26 + 12, 28)
    out = HERE.parent / "personagens"
    write_png(out / "char_tear_figures_scene_ref_x8.png", W, H, img, scale=8)
    write_png(out / "char_tear_figures_scene_ref.png", W, H, img)


if __name__ == "__main__":
    review_sheet()
    print("ok")
