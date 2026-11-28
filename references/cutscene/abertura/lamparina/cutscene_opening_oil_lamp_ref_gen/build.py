"""Lamparina de lata na mesa, à noite, numa casa de taipa. Quadro de cutscene 320x180 (×6 = 1920x1080).
Chama em loop de 8 quadros a 12 fps; a luz em volta pulsa junto (1 tom nas bordas).
Rodar daqui: python3 -B build.py   (escreve em ../ ; lê a paleta B2 de references/palettes/)
Sem dependências, sem Lua. O .aseprite é escrito direto (ase.py, o mesmo da casa de taipa v3).

Lição 11: nada de textura por laço/fórmula. As chamas (8 quadros), a lata, a alça, o remendo, as rachaduras,
os calombos, as tábuas e o veio são desenhados à mão, em linhas ASCII ou listas de pixels. Os laços só pintam o
que as listas mandam. O único cálculo é a queda da luz (distância até a chama), com bordas tortas escolhidas à mão
por setor (JIT) e um pulso escolhido à mão por quadro (PULSE).
"""
import math
from pathlib import Path
from ase import write_ase, write_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REF = OUT.parents[2]                       # references/
NAME = "cutscene_opening_oil_lamp_ref"
W, H = 320, 180
NF = 8
DUR = 83                                   # ms (12 fps)

# ---- paleta B2 (só estas cores) -------------------------------------------------------------
GPL = REF / "palettes" / "eras-sertao_b2_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    if line[:1].isdigit() or line[:1] == " ":
        r, g, b = map(int, line.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), line.split("\t", 1)[1] if "\t" in line else ""))
ALLOWED = {h for h, _ in PALETTE}

INK = "1A1515"
# Rampas sob a luz da chama: quente perto, fria (vinho -> roxo) longe. Índice 0 = mais claro.
WALL = ["D8B67A", "C4876A", "A8703E", "8A4228", "5A2620", "4A2226", "2E1519", INK]
WOOD = ["A8703E", "7C5A3A", "5C3F35", "3D261C", "2E1519", INK, INK, INK]
LAST = len(WALL) - 1
WOOD_GLINT = "D8B67A"                      # brilho na quina das tábuas perto da lata (posto à mão)

# ---- luz ------------------------------------------------------------------------------------
FX, FY = 134, 66                           # meio da chama
R_WALL = [7, 14, 22, 31, 41, 53, 67]   # raio de cada borda de tom na parede
# borda torta da luz: 16 setores (de 0° = direita, sentido horário na tela), escolhidos à mão
JIT = [0, 2, -1, 3, 1, -2, 0, 2, -1, 1, 3, 0, -2, 1, 0, -1]
# pulso por quadro (px nas bordas de fora), acompanha a altura da chama; sem salto de 7 para 0
PULSE = [0, 0.9, 1.7, 1.4, 0.8, 0.1, -0.6, -0.9]


# relevo do barro: a luz não cai em círculo liso. Grade de 16 px escolhida à mão (0..6 = -3..+3 px)
MOTTLE = [
    "334233453334243334333",
    "342351243325423533424",
    "435224361533264325343",
    "324462135225314642433",
    "253135423614352235324",
    "342514354263125432453",
    "433242315342543224343",
    "324353243325432433334",
    "343334333433343333433",
]


def mottle(x, y):
    gx, gy = x / 16.0, y / 16.0
    i, j = int(gx), int(gy)
    tx, ty = gx - i, gy - j
    def v(a, b):
        a = min(a, 20); b = min(b, 8)
        return int(MOTTLE[b][a]) - 3
    top = v(i, j) * (1 - tx) + v(i + 1, j) * tx
    bot = v(i, j + 1) * (1 - tx) + v(i + 1, j + 1) * tx
    return top * (1 - ty) + bot * ty


def jit(dx, dy):
    a = (math.atan2(dy, dx) / (2 * math.pi)) % 1.0 * 16
    i = int(a); t = a - i
    return JIT[i % 16] * (1 - t) + JIT[(i + 1) % 16] * t


def band_from(d, radii, f, j):
    for i, r in enumerate(radii):
        if i >= LAST:
            break
        k = 0.35 + i * 0.16                # borda de dentro quase parada, borda de fora pulsa mais
        if d < r + j * (0.4 + i * 0.12) + PULSE[f] * k:
            return i
    return LAST


def wall_band(x, y, f):
    dx, dy = x - FX, y - FY
    return band_from(math.hypot(dx, dy) + mottle(x, y), R_WALL, f, jit(dx, dy))


TABLE_BACK, TABLE_FRONT, EDGE_BOT = 104, 121, 126
BX, BY = 134, 113                          # centro da base da lata no tampo
R_TABLE = [11, 21, 37, 55, 75]


def table_band(x, y, f):
    dx, dy = x - BX, (y - BY) * 4.2        # tampo visto de cima e de frente: profundidade encurtada
    r = math.hypot(dx, dy)
    d = math.hypot(r, 47) - 44 + mottle(x * 1.7, y * 3) * 1.3   # a chama fica ~47 px acima do tampo
    return band_from(d, R_TABLE, f, jit(dx, dy))


def clamp(b):
    return max(0, min(LAST, b))


# ---- textura da parede: tudo posto à mão ----------------------------------------------------
# remendo de reboco caído, mostrando a taipa (barro e varas). '#' barro fundo, 'v' vara, 'e' borda de
# cima (sombra da espessura do reboco), 'l' borda de baixo (pega a luz da chama, que está embaixo à direita)
PATCH_O = (96, 36)
PATCH = [
    "......eeee..............",
    "...eee####ee....eeee....",
    "..e#########eeee####e...",
    ".e###v###############e..",
    "e####v######vv#########.",
    "e###vvvvvvvv###v#####l..",
    ".#####v#######v####l....",
    ".l####v#######ll##l.....",
    "..l###v######l...l......",
    "...ll##l####l...........",
    ".....l#l.ll.............",
    "......l.................",
]
CRACKS = [  # rachaduras finas, pixel a pixel
    [(156, 41), (157, 42), (157, 43), (158, 44), (159, 45), (159, 46), (160, 47), (162, 48), (163, 49)],
    [(112, 86), (113, 87), (115, 87), (116, 88), (116, 89), (117, 90), (118, 91)],
    [(150, 26), (150, 27), (151, 28), (151, 29), (153, 30)],
    [(166, 78), (167, 79), (167, 80), (168, 81), (170, 82), (171, 83)],
]
BUMPS = [  # calombos de barro que pegam luz (1 tom mais claro), cachos de 2 a 3
    [(121, 57), (122, 57)], [(147, 69), (148, 69), (148, 70)], [(117, 66), (117, 67)],
    [(152, 60), (153, 60)], [(140, 49), (141, 49), (141, 50)], [(127, 75), (128, 75)],
    [(160, 64), (160, 65), (161, 65)], [(109, 60), (110, 60)],
]
PITS = [  # furinhos e falhas (1 tom mais escuro)
    [(129, 46), (130, 46)], [(162, 72), (162, 73)], [(106, 73), (107, 73), (107, 74)],
    [(145, 38), (146, 38)], [(119, 80), (120, 80)], [(170, 58), (170, 59)],
]

# ---- tampo da mesa: tábuas e veio postos à mão -----------------------------------------------
SEAMS = [(0, 61, 110), (64, 90, 110), (91, 179, 110), (180, 232, 111), (236, 319, 110),
         (0, 46, 116), (48, 118, 116), (119, 176, 117), (177, 211, 116), (214, 319, 116)]          # (x0, x1, y) frestas entre tábuas
GRAIN = [(58, 106, 5), (86, 113, 3), (161, 107, 4), (171, 114, 3), (101, 119, 4), (188, 119, 3),
         (152, 119, 5), (74, 119, 3), (113, 107, 2), (196, 108, 4), (66, 113, 2), (205, 113, 3)]
KNOT = [(178, 107), (179, 107), (178, 108)]
CHIP = [(152, 122), (153, 122), (154, 122), (153, 123)]             # lasca na quina da frente
LEGS = [(80, 85), (190, 195)]                                         # pernas, quase no escuro
GLINTS = [(108, 109), (109, 109), (110, 109), (158, 115), (159, 115), (104, 115), (105, 115),
          (163, 109), (164, 109)]                                     # quina de tábua que pega a chama

# ---- a lamparina: desenhada à mão em linhas ASCII --------------------------------------------
# origem x=122, y=74. Coluna 12 = x 134 (eixo). k contorno, w pavio, H/L/M/D/S lata (clara -> funda),
# g/c brilho da chama na lata, b/a luz quente que volta do tampo (reflexo), '.' vazio
LAMP_O = (122, 75)
LAMP = [
    "............k.............",   # 75 ponta do pavio queimada
    "...........kwk............",   # 76
    "..........kLwLk...........",   # 77 boca do bico
    "..........kHMDk...........",   # 78
    "..........kHMDk...........",   # 79
    "..........kHMDk...........",   # 80
    "........kkkLMSkkk.........",   # 81 bico entra no ombro
    ".......kLLkSSSkMDk........",   # 82
    "......kLHHLcgLLMMDk.......",   # 83 ombro (cone), virado para a chama
    ".....kLHHHLLLLLMMMDk......",   # 84
    "....kLLHHLLLLLLLMMMDk.....",   # 85
    "...kLLLLLLLLLLLLMMMDDk....",   # 86
    "..kMLLLLLLLLLLLLLMMDDDkkk.",   # 87 aba; a alça sai daqui
    "..kSMLLLLLLLLLLLMMMDDSkLLk",   # 88
    "..kDSSMMLLLLLLMMMDDSSDkkDk",   # 89 vinco da aba (curva)
    "..kDMLMSSSSSSSSSSSDSSSk.Mk",   # 90
    "..kDMLMDDDDDDDDDDDDSDSk.Mk",   # 91 corpo: no escuro, com reflexo
    "..kDMLMDDDDDDDDDDDDMDSk.Mk",   # 92
    "..kDMLMDDDDDDDDDDDDMDSk.Dk",   # 93
    "..kDMLMDDDDDDDDDDDDMDSk.Dk",   # 94
    "..kDMLMDDDDDDDDDDDDMSSk.Dk",   # 95
    "..kMMLMDDDDDDDDDDDDMSSk.Dk",   # 96
    "..kMLHLMMDDDDDDDMMDMDSk.Dk",   # 97 friso da lata (pega reflexo)
    "..kSDMDSSMMMMMMMSSSMSSk.Dk",   # 98
    "..kDMLMDDSSSSSSSDDDMSSk.Dk",   # 99
    "..kDMLMDDDDDDDDDDDDMSSk.Dk",   # 100
    "..kDMLMDSSDDDDDDDDDMSSk.Dk",   # 101 amassado
    "..kDMLMSMSDDDDDDDDDMSSk.Dk",   # 102
    "..kDMLMDMDDDDDDDDDDMSSkkDk",   # 103
    "..kDMLMDDDDDDDDDDDDMSSkDk.",   # 104
    "..kDMLMDDDDDDDDDDDDMSSkk..",   # 105 alça volta ao corpo
    "..kDMLMDDDDDDDDDDDDMSSk...",   # 106
    "..kbMLMDDDDDDDDDDDDbSSk...",   # 107
    "..kbbLbbDDDDDDDDDbbbbSk...",   # 108 luz quente do tampo
    "..kSabbbbbDDDDDbbbbbbSk...",   # 109
    "..kSbaaabbbbbbbbbbbbSSk...",   # 110
    "...kSbaaaaaaabbbbbSSSk....",   # 111
    "....kkSSbbbbbbbSSSSkk.....",   # 112
    "......kkkkkkkkkkkkk.......",   # 113
]
LAMP_COL = {"k": INK, "w": "3D261C", "H": "DADDD6", "L": "B3ACA2", "M": "7B7880", "D": "4B4A55",
            "S": "26262F", "g": "F2C14E", "c": "F0E2B6", "b": "7C5A3A", "a": "A8703E"}

# ---- a chama: 8 quadros desenhados à mão -----------------------------------------------------
# 11 colunas, coluna 5 = x 134. A última linha encosta no pavio (y 74). r borda, y meio, c miolo, b base azul
FLAME_COL = {"r": "C9402E", "y": "F2C14E", "c": "F0E2B6", "b": "44609E"}
FLAMES = [
    [  # 0: 16 de altura, ponta no eixo
        ".....r.....",
        ".....r.....",
        "....rr.....",
        "....ryr....",
        "....ryr....",
        "...ryyr....",
        "...ryyyr...",
        "...rycyr...",
        "..ryccyr...",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
    [  # 1: 17, a ponta começa a ir para a direita
        "......r....",
        ".....r.....",
        ".....rr....",
        "....ryr....",
        "....ryr....",
        "....ryyr...",
        "....ryyr...",
        "...ryyyr...",
        "...rycyr...",
        "...ryccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
    [  # 2: 18, o ponto mais alto, ponta à direita
        ".......r...",
        "......r....",
        "......r....",
        ".....rr....",
        "....ryr....",
        "....ryyr...",
        "....ryyr...",
        "...ryyyr...",
        "...rycyr...",
        "...ryccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
    [  # 3: 17, a ponta encolhe e o corpo engorda para a direita
        "......r....",
        "......r....",
        "......rr...",
        ".....ryr...",
        "....ryyr...",
        "....ryyr...",
        "....ryyyr..",
        "...ryycyr..",
        "...ryccyr..",
        "...rycccyr.",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
    [  # 4: 17, volta para o eixo
        ".....r.....",
        ".....rr....",
        ".....rr....",
        "....ryr....",
        "....ryyr...",
        "....ryyr...",
        "...ryyyr...",
        "...rycyr...",
        "...ryccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
    [  # 5: 16, a ponta vai para a esquerda
        "....r......",
        "....r......",
        "....rr.....",
        "....ryr....",
        "...ryyr....",
        "...ryyr....",
        "...ryyyr...",
        "..ryccyr...",
        "..ryccyr...",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
    [  # 6: 15, a mais baixa, deitada para a esquerda
        "...r.......",
        "...rr......",
        "...ryr.....",
        "...ryyr....",
        "..ryyyr....",
        "..rycyyr...",
        "..ryccyr...",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
    [  # 7: 15, endireita para emendar no 0
        "....r......",
        "....rr.....",
        "....ryr....",
        "...ryyr....",
        "...ryyyr...",
        "...rycyr...",
        "..ryccyr...",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..rycccyr..",
        "..ryccyyr..",
        "...rycyr...",
        "....rbr....",
        ".....b.....",
    ],
]


def flame_px(f):
    rows = FLAMES[f]
    # segurança: linha vazia no fim não pode levantar a base da chama
    while rows and not rows[-1].strip("."):
        rows = rows[:-1]
    px = {}
    y0 = 74 - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != ".":
                px[(129 + i, y0 + j)] = FLAME_COL[ch]
    return px


def lamp_px():
    px = {}
    ox, oy = LAMP_O
    for j, row in enumerate(LAMP):
        for i, ch in enumerate(row):
            if ch != ".":
                px[(ox + i, oy + j)] = LAMP_COL[ch]
    return px


LAMP_PX = lamp_px()


def in_wall_shadow(x, y):
    # a lata tapa a luz que desce para a parede logo atrás e abaixo do ombro
    if y < 92 or y >= TABLE_BACK:
        return False
    half = 10 + (y - 92) * 0.35
    return abs(x - BX) <= half


def in_table_shadow(x, y):
    # sombra redonda da lata no tampo: a chama fica no alto do bico, o ombro tapa um disco em volta da base
    dx, dy = (x - BX) / 17.0, (y - BY) / 5.5
    return dx * dx + dy * dy <= 1.0


def frame_layers(f):
    parede, mesa, sombra = {}, {}, {}
    # parede de taipa
    for y in range(TABLE_BACK):
        for x in range(W):
            parede[(x, y)] = WALL[wall_band(x, y, f)]
    ox, oy = PATCH_O
    for j, row in enumerate(PATCH):
        for i, ch in enumerate(row):
            if ch == ".":
                continue
            x, y = ox + i, oy + j
            b = wall_band(x, y, f)
            d = {"#": 1, "v": -1, "e": 2, "l": -1}[ch]
            parede[(x, y)] = WALL[clamp(b + d)] if b < LAST else INK
    for group, d in ((CRACKS, 1), (BUMPS, -1), (PITS, 1)):
        for pts in group:
            for x, y in pts:
                b = wall_band(x, y, f)
                if b < LAST - 1:
                    parede[(x, y)] = WALL[clamp(b + d)]
    for x in range(W):                      # oclusão onde a parede encontra o tampo
        b = wall_band(x, TABLE_BACK - 1, f)
        parede[(x, TABLE_BACK - 1)] = WALL[clamp(b + 2)]
    # mesa: tampo, quina da frente, perna; o resto embaixo é breu
    for y in range(TABLE_BACK, H):
        for x in range(W):
            if y <= TABLE_FRONT:
                b = table_band(x, y, f)
                if y == TABLE_BACK:
                    b += 2
                mesa[(x, y)] = WOOD[clamp(b)]
            elif y <= EDGE_BOT:
                b = table_band(x, TABLE_FRONT, f) + (1 if y == TABLE_FRONT + 1 else 3)
                mesa[(x, y)] = WOOD[clamp(b)]
            elif any(a <= x <= c for a, c in LEGS) and y > EDGE_BOT:
                b = table_band(x, TABLE_FRONT, f) + 2 + (1 if any(x == c for a, c in LEGS) else 0) + (y - EDGE_BOT) // 14
                mesa[(x, y)] = WOOD[clamp(b)]
            else:
                mesa[(x, y)] = INK
    for x0, x1, y in SEAMS:
        for x in range(x0, x1 + 1):
            b = table_band(x, y, f)
            if b < LAST:
                mesa[(x, y)] = WOOD[clamp(b + 2)]
    for x0, y, n in GRAIN:
        for x in range(x0, x0 + n):
            b = table_band(x, y, f)
            if b < LAST - 1:
                mesa[(x, y)] = WOOD[clamp(b + 1)]
    for x, y in KNOT:
        mesa[(x, y)] = WOOD[clamp(table_band(x, y, f) + 2)]
    for x, y in GLINTS:
        if table_band(x, y, f) == 0:
            mesa[(x, y)] = WOOD_GLINT
    for x, y in CHIP:
        mesa[(x, y)] = WOOD[clamp(table_band(x, TABLE_FRONT, f) + (0 if y == 122 else 4))]
    # sombras da própria lata (camada separada, por cima da parede e da mesa)
    for y in range(88, TABLE_BACK):
        for x in range(W):
            if in_wall_shadow(x, y):
                sombra[(x, y)] = WALL[clamp(max(wall_band(x, y, f) + 2, 4))]
    for y in range(TABLE_BACK, TABLE_FRONT + 1):
        for x in range(W):
            if in_table_shadow(x, y):
                dx, dy = (x - BX) / 17.0, (y - BY) / 5.5
                edge = dx * dx + dy * dy > 0.6
                sombra[(x, y)] = WOOD[2 if edge else 3]
    for k in (SEAMS,):
        for x0, x1, y in k:
            for x in range(x0, x1 + 1):
                if (x, y) in sombra:
                    sombra[(x, y)] = WOOD[4]
    return parede, mesa, sombra


def guide():
    g = {}
    c = "F04CA8"
    for y in range(H):
        g[(160, y)] = c
        g[(107, y)] = c
        g[(213, y)] = c
    for x in range(210, 311):
        g[(x, 20)] = c; g[(x, 160)] = c
    for y in range(20, 161):
        g[(210, y)] = c; g[(310, y)] = c
    for d in range(-3, 4):
        g[(FX + d, FY)] = c; g[(FX, FY + d)] = c
    return g


LAYERS = ["parede", "mesa", "sombra", "lamparina", "chama", "guia"]


def compose(layers):
    out = {}
    for name in LAYERS:
        if name == "guia":
            continue
        out.update(layers.get(name, {}))
    return out


def main():
    frames = []
    for f in range(NF):
        parede, mesa, sombra = frame_layers(f)
        frames.append({"parede": parede, "mesa": mesa, "sombra": sombra, "lamparina": LAMP_PX,
                       "chama": flame_px(f), "guia": guide() if f == 0 else {}})
    for fr in frames:
        for name, px in fr.items():
            bad = {c for c in px.values() if c not in ALLOWED}
            assert not bad, (name, bad)
    write_ase(OUT / f"{NAME}.aseprite", W, H, LAYERS, frames, PALETTE, hidden=("guia",),
              tags=(("flame_loop", 0, NF - 1),), dur=DUR)
    tmp = HERE / "_frames"
    tmp.mkdir(exist_ok=True)
    for f, fr in enumerate(frames):
        write_png(tmp / f"f{f}.png", W, H, compose(fr))
    print("ok", OUT / f"{NAME}.aseprite")


if __name__ == "__main__":
    main()
