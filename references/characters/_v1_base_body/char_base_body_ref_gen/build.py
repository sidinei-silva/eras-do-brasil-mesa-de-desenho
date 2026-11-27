"""Boneco base (do zero), 1 quadro: parado, de frente (sul). Quadro 64x64, pivô nos pés (32, 56).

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

# ---------------------------------------------------------------- paleta B (só estas cores) ---
GPL = REF / "palettes" / "eras-sertao_b_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    p = line.split()
    if len(p) >= 4 and p[0].isdigit():
        PALETTE.append(("%02X%02X%02X" % tuple(map(int, p[:3])), " ".join(p[3:])))
ALLOWED = {h for h, _ in PALETTE}

# letra -> (cor, camada). Cada slot tem cores só dele.
KEY = {
    "O": ("1A1515", "linhas"),       # contorno
    "H": ("3D261C", "cabelo"),       # cabelo (1 cor; o contorno faz o escuro)
    "s": ("5A3426", "pele"),         # pele média: sombra
    "k": ("A8683F", "pele"),         #             base
    "K": ("D39A6C", "pele"),         #             luz
    "W": ("F0E2B6", "camisa"),       # algodão cru: luz (quente)
    "w": ("B3ACA2", "camisa"),       #              sombra (fria)
    "P": ("B89976", "calca"),        # calça: base (quente)
    "p": ("7B7880", "calca"),        #        sombra (fria)
    "G": ("7C5A3A", "sombra"),       # sombra no chão, 1 cor (igual à da casa)
}

# Grade: colunas x0..x0+24, linhas y0... ; '.' = vazio. Peso na perna esquerda (da tela),
# mão direita na cintura, braço esquerdo solto do corpo.
X0, Y0 = 20, 25
#        0123456789012345678901234
DRAW = [
    ".........OOOOOOO.........",  # 25 topo do cabelo
    "........OHHHHHHHO........",  # 26
    "........OHHHHHHHHO.......",  # 27 volume do cabelo para a direita
    "........OHKKKHHHHO.......",  # 28 franja caída para a direita
    "........OHKKkkkHO........",  # 29
    "........OkKOkOksO........",  # 30 olhos
    "........OkKKksssO........",  # 31 sombra do nariz e da face direita
    ".........OKkkksO.........",  # 32
    "..........OkksO..........",  # 33 queixo
    "..........OsssOOO........",  # 34 pescoço; ombro direito mais alto
    ".......OOOWssWWWWOO......",  # 35 gola em V; ombros caídos
    ".....OOWWWWsWWWWwWwO.....",  # 36
    "....OWWwWWWWWWwwOWwO.....",  # 37
    "...OWwOWWWWWWWwwOOWwO....",  # 38 braço esquerdo sai do corpo
    "...OWwOWWWWWWWwwO.OWwO...",  # 39 manga dobrada acima do cotovelo
    "...OKkOOWWWWwWwwO.OksO...",  # 40 antebraços
    "..OKkO.OWWWwWWwOOksO.....",  # 41 vão entre braço e corpo
    "..OKkO.OWWwWWwOkksO......",  # 42 mão na cintura
    "..OksO.OWwwWwwOssO.......",  # 43 barra da camisa, solta
    "...OO..OOOOOOOOOOO.......",  # 44
    ".........OPPpOpppO.......",  # 45 oclusão sob a barra
    ".........OPPpOPPpO.......",  # 46
    ".........OPPpOPPpO.......",  # 47
    ".........OPPpOOPPpO......",  # 48 perna solta abre para fora
    ".........OPPpOOPPpO......",  # 49
    ".........OPPpO.OPPpO.....",  # 50
    ".........OPPpO.OPPpO.....",  # 51
    ".........OPPpO.OPpO......",  # 52
    ".........OPPpO.OPpO......",  # 53 barra da calça
    ".........OksO...OksO.....",  # 54 tornozelo
    "........OKkksO.OKkksO....",  # 55 pé descalço; o da direita vira para fora
    "........OOOOOO.OOOOOO....",  # 56 sola = linha do pivô
]
SHADOW_ROWS = {          # sombra elíptica, 1 cor, um pouco para a direita (luz de cima à esquerda)
    55: (28, 42),
    56: (26, 43),
    57: (28, 41),
}

# --------------------------------------------------------------------------- montagem ---
LAYERS = ["guia", "sombra", "pele", "calca", "camisa", "cabelo", "linhas"]
L = {n: {} for n in LAYERS}
for r, row in enumerate(DRAW):
    assert len(row) == 25, (r + Y0, len(row))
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
            L["sombra"][(x, y)] = KEY["G"][0]
# guia: cruz no pivô, linha de chão, marca de 32 px e da cabeça (oculta)
for x in range(0, W):
    L["guia"][(x, PIVOT[1])] = "C9402E"
for y in range(0, H):
    L["guia"][(PIVOT[0], y)] = "C9402E"
L["guia"][(4, PIVOT[1] - 31)] = "F2C14E"

COMP = dict(L["sombra"]); COMP.update(BODY)
used = set(COMP.values())
assert used <= ALLOWED, used - ALLOWED

# --------------------------------------------------------------------------- exports ---
write_ase(OUT / f"{NAME}.aseprite", W, H, LAYERS, [L], PALETTE, hidden=("guia",),
          tags=[("idle_down", 0, 0)])
write_png(OUT / f"{NAME}_sheet.png", W, H, COMP)                  # 1 linha (só sul por enquanto)

# chão de teste: o mesmo tile de terra da casa v3 (só para teste)
CHAO, CHAO_L, CHAO_D = "9E7D52", "B89976", "7C5A3A"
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


# recorte em volta do boneco (para os testes não ficarem cheios de chão vazio)
CX0, CY0, CW, CH = 12, 18, 40, 44
crop = {(x - CX0, y - CY0): c for (x, y), c in COMP.items()}
write_png(OUT / f"{NAME}_preview_x8.png", CW, CH, on_ground(CW, CH, [(crop, 0, 0)]), scale=8)

# testes: boneco | silhueta | cinza | espelho
silh = {p: "3D261C" for p in crop}
mirr = {(CW - 1 - x, y): c for (x, y), c in crop.items()}
gray = {p: lum(c) for p, c in on_ground(CW, CH, [(crop, 0, 0)]).items()}
GAP = 4
TW = CW * 4 + GAP * 5
tests = on_ground(TW, CH, [(crop, GAP, 0), (silh, GAP * 2 + CW, 0), (mirr, GAP * 4 + CW * 3, 0)])
paste(tests, gray, GAP * 3 + CW * 2, 0)
write_png(OUT / f"{NAME}_tests_x3.png", TW, CH, tests, scale=3)

# escala: boneco encostado na porta da casa v3 aprovada + retângulo de 40 px (braço levantado)
KIT = REF / "environment" / "riacho_fundo" / "kit" / "casa_taipa"
_, _, hp = read_png(KIT / "env_riacho_fundo_house_taipa_v3_ref.png")
house = {q: "%02X%02X%02X" % c[:3] for q, c in hp.items()}
HPIV = (60, 92)                      # pivô da casa (centro da linha de chão)
DOOR_X0, DOOR_X1 = 30, 43            # porta 14x36 no quadro da casa
R40 = {(x, y): ("1A1515" if x in (0, 11) or y in (0, 39) else "7B7880") for x in range(12) for y in range(40)}
SW, SH = 120 + 8, 96 + 4
ox = (DOOR_X0 + DOOR_X1 + 1) // 2 - PIVOT[0]        # pivô do boneco no meio da porta
oy = HPIV[1] - PIVOT[1]
scene = on_ground(SW, SH, [(house, 0, 0), (COMP, ox, oy), (R40, DOOR_X1 + 3, HPIV[1] - 40)])
write_png(OUT / f"{NAME}_scale_x3.png", SW, SH, scene, scale=3)

# medidas
ys = [y for (_, y) in BODY]; xs = [x for (x, _) in BODY]
head = [y for (x, y), c in L["linhas"].items() if y <= 33] + [y for (_, y) in L["cabelo"]]
print("altura:", max(ys) - min(ys) + 1, "px | largura:", max(xs) - min(xs) + 1,
      "| cabeça:", 33 - min(ys) + 1, "px =", round((33 - min(ys) + 1) / (max(ys) - min(ys) + 1) * 100), "%")
print("cores do boneco:", len(set(BODY.values())), "+ sombra no chão | pé mais baixo y =", max(ys))
