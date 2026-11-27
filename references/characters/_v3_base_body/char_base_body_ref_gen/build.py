"""Boneco base v3 (pose neutra), 1 quadro: parado, de frente (sul). Quadro 64x64, pivô nos pés (32, 56).

Parte da v2 (mesma pose e proporções). Paleta B2. 16 cores no boneco.
O desenho é a grade DRAW abaixo, digitada à mão pixel a pixel (sem laço gerando forma ou textura).
O script só traduz letras em cores, separa por camada e exporta os testes.
Rodar: cd char_base_body_ref_gen && python3 -B build.py
"""
from pathlib import Path
from ase import write_ase, write_png
from png import read_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REF = OUT.parents[1]                                   # references/
NAME = "char_base_body_ref"
W = H = 64
PIVOT = (32, 56)

# ---------------------------------------------------------------- paleta B2 (só estas cores) ---
GPL = REF / "palettes" / "eras-sertao_b2_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    p = line.split()
    if len(p) >= 4 and p[0].isdigit():
        PALETTE.append(("%02X%02X%02X" % tuple(map(int, p[:3])), " ".join(p[3:])))
ALLOWED = {h for h, _ in PALETTE}

# letra -> (cor, camada). Cada slot tem cores só dele. 16 cores no boneco.
KEY = {
    "O": ("1A1515", "linhas"),       # contorno (e olhos)
    "s": ("5A3426", "pele"),         # pele média: sombra funda (pescoço)
    "m": ("8C5236", "pele"),         #             sombra
    "k": ("A8683F", "pele"),         #             base (rosto e braço; nunca na mão/pé sobre o chão)
    "K": ("D39A6C", "pele"),         #             luz
    "a": ("392A31", "cabelo"),       # cabelo castanho: sombra
    "H": ("5C3F35", "cabelo"),       #                  base
    "h": ("85614A", "cabelo"),       #                  mecha de luz
    "W": ("C1B49A", "roupa_cima"),   # camisa de tecido cru: sombra
    "L": ("E0D5B5", "roupa_cima"),   #                       base
    "V": ("F0E2B6", "roupa_cima"),   #                       luz (creme quente)
    "q": ("1F1C3E", "roupa_baixo"),  # calça de anil: sombra
    "P": ("2E3A72", "roupa_baixo"),  #                base
    "Y": ("44609E", "roupa_baixo"),  #                luz
    "u": ("5A2620", "calcado"),      # alpercata de couro: sola
    "U": ("8A4228", "calcado"),      #                     tira
}
SHADOW = "7C5A3A"                    # sombra no chão, 1 cor (igual à da casa v3)

# Grade: colunas x = 22..42 (21), linhas y = 25..56. Eixo de simetria em x = 32 (coluna 10).
X0, Y0 = 22, 25
#        012345678901234567890
DRAW = [
    "........OOOOO........",  # 25 topo do cabelo
    ".......OhhHHHOO......",  # 26 mecha de luz em cima à esquerda
    "......OhHHHHHaaO.....",  # 27 tufo à direita, na sombra
    "......OHKKKHHaO......",  # 28 risca à esquerda, franja para a direita
    "......OHKKKkkaO......",  # 29
    "......OKOKkkOmO......",  # 30 olhos
    "......OKKKkkkmO......",  # 31 sombra só na borda direita
    ".......OKkkkmO.......",  # 32
    "........OkmmO........",  # 33 queixo
    "........OsssO........",  # 34 pescoço na sombra do queixo
    ".......OOLmLOO.......",  # 35 gola; ombro começa junto do pescoço
    ".....OOVVLWLLWOO.....",  # 36 ombro arredondado: degraus 2-2-1-1
    "....OVVLLLLLLLWWO....",  # 37 luz no alto do ombro esquerdo
    "...OVLWVLLLLLLWLWO...",  # 38 manga | tronco separados pela sombra da camisa
    "...OWWWVLLLLLLWWWO...",  # 39 barra da manga
    "...OKkOVLLLLWWOkmO...",  # 40 braço encosta no tronco: 1 contorno só
    "...OKkOVWWLLWWOkmO...",  # 41 dobra da camisa
    "..OKkOqPPPPPPqqOkmO..",  # 42 cotovelo: o contorno do braço é a borda do cós (sem 2 pretos)
    ".OKmO.OYPPPPqqO.OKmO.",  # 43 mão em luz e sombra (sem o tom base, que some no chão)
    ".OKmO.OYPPPPqqO.OKmO.",  # 44
    "..OO..OYPPqPqqO..OO..",  # 45 costura do gancho
    "......OYPqOPPqO......",  # 46
    "......OYPO.OPqO......",  # 47 pés na largura do quadril
    "......OYPO.OPqO......",  # 48
    "......OYPO.OPqO......",  # 49
    "......OPPO.OPqO......",  # 50 joelho: a luz some
    "......OYPO.OPqO......",  # 51
    "......OPqO.OqqO......",  # 52 barra
    "......OKmO.OKmO......",  # 53 tornozelo
    ".....OUUuO.OUUuO.....",  # 54 tira da alpercata no peito do pé
    ".....OKKmO.OKKmO.....",  # 55 dedos em luz
    ".....OuuuO.OuuuO.....",  # 56 sola de couro = linha do pivô
]
SHADOW_ROWS = {          # sombra elíptica, 1 cor, 1 px para a direita (luz de cima à esquerda)
    55: (28, 40),
    56: (26, 41),
    57: (27, 39),
}

# --------------------------------------------------------------------------- montagem ---
LAYERS = ["guia", "sombra", "pele", "calcado", "roupa_baixo", "roupa_cima", "cabelo", "linhas"]
L = {n: {} for n in LAYERS}
for r, row in enumerate(DRAW):
    assert len(row) == 21, (r + Y0, len(row))
    for c, ch in enumerate(row):
        if ch != ".":
            col, lay = KEY[ch]
            L[lay][(X0 + c, Y0 + r)] = col
BODY = {}
for n in LAYERS[2:]:
    BODY.update(L[n])
for y, (a, b) in SHADOW_ROWS.items():
    for x in range(a, b + 1):
        if (x, y) not in BODY:
            L["sombra"][(x, y)] = SHADOW
for x in range(0, W):
    L["guia"][(x, PIVOT[1])] = "C9402E"
for y in range(0, H):
    L["guia"][(PIVOT[0], y)] = "C9402E"
L["guia"][(4, PIVOT[1] - 31)] = "F2C14E"

COMP = dict(L["sombra"]); COMP.update(BODY)
assert set(COMP.values()) <= ALLOWED, set(COMP.values()) - ALLOWED

write_ase(OUT / f"{NAME}.aseprite", W, H, LAYERS, [L], PALETTE, hidden=("guia",),
          tags=[("idle_down", 0, 0)])
write_png(OUT / f"{NAME}_sheet.png", W, H, COMP)

# ------------------------------------------------------------------------------ testes ---
CHAO, CHAO_L, CHAO_D = "9E7D52", "B89976", "7C5A3A"     # tile de terra da casa v3 (só teste)
GT = ["................", "................", "...LL...........", "....L...........",
      "................", "................", "..........DD....", "...........D....",
      "................", "................", "................", "................",
      ".....D..........", ".....DD.........", "................", "................"]
GMAP = {".": CHAO, "L": CHAO_L, "D": CHAO_D}


def ground(w, h):
    return {(x, y): GMAP[GT[y % 16][x % 16]] for x in range(w) for y in range(h)}


def paste(dst, src, ox, oy):
    for (x, y), c in src.items():
        dst[(x + ox, y + oy)] = c


def on_ground(w, h, items):
    img = ground(w, h)
    for src, ox, oy in items:
        paste(img, src, ox, oy)
    return img


def lum(hx):
    r, g, b = bytes.fromhex(hx)
    v = int(0.299 * r + 0.587 * g + 0.114 * b)
    return "%02X%02X%02X" % (v, v, v)


CX0, CY0, CW, CH = 12, 18, 40, 44
crop = {(x - CX0, y - CY0): c for (x, y), c in COMP.items() if CX0 <= x < CX0 + CW}
write_png(OUT / f"{NAME}_preview_x8.png", CW, CH, on_ground(CW, CH, [(crop, 0, 0)]), scale=8)

# v1 | v2 | v3 | silhueta | cinza, x3, sobre o chão
def old(ver):
    _, _, px = read_png(OUT.parent / f"_{ver}_base_body" / "char_base_body_ref_sheet.png")
    return {(x - CX0, y - CY0): "%02X%02X%02X" % c[:3] for (x, y), c in px.items()
            if CX0 <= x < CX0 + CW}


v1, v2 = old("v1"), old("v2")
silh = {p: "3D261C" for p in crop}
gray = {p: lum(c) for p, c in on_ground(CW, CH, [(crop, 0, 0)]).items()}
GAP = 4
TW = CW * 5 + GAP * 6
tests = on_ground(TW, CH, [(v1, GAP, 0), (v2, GAP * 2 + CW, 0), (crop, GAP * 3 + CW * 2, 0),
                           (silh, GAP * 4 + CW * 3, 0)])
paste(tests, gray, GAP * 5 + CW * 4, 0)
write_png(OUT / f"{NAME}_tests_x3.png", TW, CH, tests, scale=3)

# escala: boneco na porta da casa v3 aprovada + retângulo de 40 px (braço levantado)
KIT = REF / "environment" / "riacho_fundo" / "kit" / "casa_taipa"
_, _, hp = read_png(KIT / "env_riacho_fundo_house_taipa_v3_ref.png")
house = {q: "%02X%02X%02X" % c[:3] for q, c in hp.items()}
HPIV = (60, 92)
DOOR_X0, DOOR_X1 = 30, 43
R40 = {(x, y): ("1A1515" if x in (0, 11) or y in (0, 39) else "7B7880") for x in range(12) for y in range(40)}
SW, SH = 120 + 8, 96 + 4
ox = (DOOR_X0 + DOOR_X1 + 1) // 2 - PIVOT[0]
oy = HPIV[1] - PIVOT[1]
scene = on_ground(SW, SH, [(house, 0, 0), (COMP, ox, oy), (R40, DOOR_X1 + 3, HPIV[1] - 40)])
write_png(OUT / f"{NAME}_scale_x3.png", SW, SH, scene, scale=3)

ys = [y for (_, y) in BODY]; xs = [x for (x, _) in BODY]
print("altura:", max(ys) - min(ys) + 1, "| largura:", max(xs) - min(xs) + 1,
      "| cabeça: 9 px =", round(9 / (max(ys) - min(ys) + 1) * 100), "%",
      "| cores:", len(set(BODY.values())), "| pé mais baixo y =", max(ys))
