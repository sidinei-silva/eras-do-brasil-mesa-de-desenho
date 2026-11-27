"""Casa de taipa e cal do Riacho Fundo, v3: parte da v1 (telhado e desgaste) com a escala nova.
Objeto (sprite), não tile. Quadro 120x96, fundo transparente, pivô no centro da linha de chão.
Rodar daqui: python3 -B build.py   (escreve em ../ ; lê a paleta B, a v1 e a v2 de references/)
Sem dependências, sem Lua. Escreve o .aseprite direto (ase.py).

Lição 11: nada de textura por laço/fórmula. Listas (larguras, emendas, brilhos, barrado, manchas)
são escolhidas à mão, valor por valor; os laços só pintam o que a lista manda.
"""
from pathlib import Path
from ase import write_ase, write_png
from png import read_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
KIT = OUT.parent
REF = KIT.parents[2]                      # references/
NAME = "env_riacho_fundo_house_taipa_v3_ref"
W, H = 120, 96

# ---- paleta B (só estas cores) --------------------------------------------------------------
GPL = REF / "palettes" / "eras-sertao_b_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    if line[:1].isdigit() or line[:1] == " ":
        r, g, b = map(int, line.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), line.split("\t", 1)[1] if "\t" in line else ""))
ALLOWED = {h for h, _ in PALETTE}

T0, T1, T2, T3 = "3D261C", "8C5236", "A8703E", "D8B67A"      # telha: fresta, sombra, base, luz
C0, C1, C2, C3 = "7B7880", "B3ACA2", "DADDD6", "F0E2B6"      # cal
M0, M1, M2, M3 = "3D261C", "7C5A3A", "9E7D52", "B89976"      # madeira / taipa (barro)
CHAO, CHAO_L, CHAO_D = "9E7D52", "B89976", "7C5A3A"           # tile de chão de teste
SOMBRA = "7C5A3A"
for c in (T0, T1, T2, T3, C0, C1, C2, C3, M0, M1, M2, M3, SOMBRA):
    assert c in ALLOWED, c

# coordenadas de desenho (como na v1); no fim desloca SY para o pivô
F = {}       # cor final
LAY = {}     # camada de cada pixel
ROOF_L, BASE_L, DET_L = "telhado", "base", "detalhe"


def put(x, y, c, layer):
    F[(x, y)] = c
    LAY[(x, y)] = layer


# =============================================================== telhado (telha canal, da v1) ==
RX0, RX1 = 8, 111
WIDTHS = [5, 5, 4, 5, 6, 5, 4, 5, 5, 6, 4, 5, 5, 4, 6, 5, 5, 4, 5, 6, 5]   # larguras misturadas 4/5/6
CAPAW  = [3, 3, 3, 4, 4, 3, 3, 3, 4, 4, 3, 3, 3, 3, 4, 3, 4, 3, 3, 4, 3]   # capa de 3 ou 4 px
OFF    = [0, 3, 5, 1, 4, 6, 2, 5, 0, 3, 6, 1, 4, 2, 5, 3, 7, 1, 4, 6, 2]   # emendas desencontradas
EV     = [0, 0, 1, 1, 1, 2, 1, 2, 2, 2, 1, 2, 2, 1, 2, 1, 1, -1, 1, 0, 0]  # beiral cede no meio
assert len(WIDTHS) == len(CAPAW) == len(OFF) == len(EV)
assert sum(WIDTHS) == RX1 - RX0 + 1
COLS = []
x = RX0
for w in WIDTHS:
    COLS.append((x, w)); x += w

# brilho no começo da capa, escolhido fiada a fiada: muito à esquerda, raro à direita (luz geral)
LIT = {0: {0, 1, 3}, 1: {1, 2}, 2: {0, 2, 3}, 3: {-1, 1, 3}, 4: {1, 3}, 5: {0, 2}, 6: {1, 2},
       7: {0, 3}, 8: {2}, 9: {1, 3}, 10: {0, 2}, 11: {3}, 12: {1}, 13: {2}, 14: {0},
       15: {3}, 17: {1}}
LONG_LIT = {0, 2, 4}                     # colunas da ponta esquerda: brilho de 3 linhas
DIM = set(range(14, 21))                 # meia direita: meio da capa já pende para a sombra
DIMMER = {18, 19, 20}                    # ponta direita: quase sem luz


def ridge_y(x):
    if 84 <= x <= 90:
        return 7                         # capote levantado
    if 46 <= x <= 62:
        return 10                        # cumeeira cedida no meio
    if 26 <= x <= 95:
        return 9
    return 8


TILE = 8
CAPA_X = set()
for c, (x0, w) in enumerate(COLS):
    ye = 44 + EV[c]
    cw = CAPAW[c]
    for i in range(w):
        x = x0 + i
        capa = i < cw
        if capa:
            CAPA_X.add(x)
        for y in range(ridge_y(x) + 4, ye + 1):
            t = (y - 16 + OFF[c]) % TILE
            n = (y - 16 + OFF[c]) // TILE
            if y == ye - 1:                                     # boca da telha no beiral
                col = (T2 if i == 0 else T0) if capa else T1
            elif y == ye:
                col = (T1 if i < 2 else None) if capa else T0
            elif capa:
                if t == 0:
                    col = T0 if i == cw - 1 else T1             # a capa de cima cobre a de baixo
                elif i == 0:
                    on = n in LIT.get(c, ()) and (t in (1, 2) or (t == 3 and c in LONG_LIT))
                    col = T3 if on else (T1 if c in DIMMER and t in (5, 6) else T2)
                elif i == cw - 1:
                    col = T1
                else:
                    col = T1 if (c in DIM and i == cw - 2 and t in (3, 4, 5)) else T2
            else:
                col = T0 if i == cw else T1                     # canal, na sombra da capa
            if col is None:
                continue
            if x == RX0 and t == 0:
                continue                                        # ponta esquerda dentada
            if x == RX1:
                col = T0
            put(x, y, col, ROOF_L)
for y in range(29, 35):
    put(RX1 + 1, y, T0, ROOF_L)                                  # telha da ponta saindo 1 px
for y in range(15, 19):
    put(RX0 - 1, y, T1, ROOF_L)                                  # e outra do lado esquerdo

# cumeeira: capotes deitados de comprimentos diferentes; brilho some à direita
STARTS = [8, 15, 24, 32, 39, 48, 55, 63, 70, 77, 84, 91, 98, 105]
for x in range(RX0, RX1 + 1):
    s = max(v for v in STARTS if v <= x)
    nxt = min([v for v in STARTS if v > x] + [RX1 + 1])
    y0 = ridge_y(x)
    if x == s:
        rows = [T1, T1, T0]
    else:
        rows = [T3 if (x - s) < (nxt - s) - 2 and x < 92 else T2, T2, T1]
    if x == RX1:
        rows = [T1, T0, T0]
    for k, col in enumerate(rows):
        put(x, y0 + k, col, ROOF_L)
    put(x, y0 + 3, T0 if x != s + 1 else T1, ROOF_L)
for x in range(84, 91):
    put(x, 10, T0, ROOF_L)                                       # fresta do capote levantado

# --- desgaste do telhado (cada um posto à mão) ---
# telha torta (coluna 5, escorregou 1 px para a direita)
x0, w = COLS[5]
blk = {(x, y): F[(x, y)] for x in range(x0, x0 + w) for y in range(22, 29)}
for (x, y), col in sorted(blk.items(), reverse=True):
    put(x + 1, y, col, DET_L)
for y in range(22, 29):
    put(x0, y, T0, DET_L)
# telha nova, mais clara (coluna 3)
x0, w = COLS[3]
for y in range(30, 35):
    put(x0, y, T3, DET_L)
    put(x0 + 1, y, T3 if y < 33 else T2, DET_L)
    put(x0 + 2, y, T2, DET_L)
# telha velha, queimada e escura (coluna 16)
x0, w = COLS[16]
for y in range(26, 33):
    put(x0, y, T2 if y < 29 else T1, DET_L)
    put(x0 + 1, y, T1, DET_L)
    put(x0 + 2, y, T1 if y < 31 else T0, DET_L)
# telha faltando (coluna 11): vão escuro com a ripa atravessada
x0, w = COLS[11]
for y in range(25, 31):
    for x in range(x0, x0 + w - 1):
        if (y == 25 and x == x0 + w - 2) or (y == 30 and x == x0):
            continue
        put(x, y, T0, DET_L)
for x in range(x0, x0 + w - 1):
    put(x, 27, M1 if x > x0 else M2, DET_L)
# caco quebrado no beiral (coluna 13)
x0, w = COLS[13]
put(x0 + 2, 42, T1, DET_L); put(x0 + 3, 42, T0, DET_L)

ROOF = set(F)

# ======================================================================= parede de cal ======
WX0, WX1, WY1 = 12, 107, 95             # base de 96 px = 6 tiles; WY1 = última linha da parede
GROUND = WY1 + 1                        # linha de chão
for x in range(WX0, WX1 + 1):
    ytop = next(y for y in range(30, 60) if (x, y) not in ROOF and y > 40)
    for y in range(ytop, WY1 + 1):
        put(x, y, C2, BASE_L)
    put(x, ytop, C0, BASE_L)                                     # sombra funda do beiral (fria)
    put(x, ytop + 1, C1, BASE_L)
    if x in CAPA_X:
        put(x, ytop + 2, C1, BASE_L)
for y in range(48, 86):
    put(WX1, y, C1, BASE_L)                                      # quina direita, de costas p/ luz
for y in list(range(49, 57)) + list(range(60, 71)) + list(range(74, 84)):
    put(WX0, y, C3, BASE_L)                                      # quina esquerda, de frente p/ luz
EAVE_LOW = max(y for (x, y) in ROOF)

# manchas da cal (cachos à mão)
# escorridos de água da chuva saindo de 2 canais do beiral (comprimentos diferentes)
for p in [(53, 50), (53, 51), (53, 52), (54, 52), (54, 53), (54, 54), (54, 55),
          (63, 50), (63, 51), (63, 52), (63, 53)]:
    put(*p, C1, DET_L)
# mancha de umidade subindo do barrado, à direita da janela (forma rasgada, à mão)
STAIN = {76: (88,), 77: (88, 89), 78: (87, 88, 89), 79: (84, 85, 87, 88, 89, 90),
         80: (84, 85, 86, 87, 88, 89, 90), 81: (83, 84, 85, 86, 87, 88, 89, 90, 93, 94),
         82: (83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95),
         83: (83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98)}
for y, xs in STAIN.items():
    for x in xs:
        put(x, y, C1, DET_L)
# cal nova (retoque mais claro) em 2 lugares: lado da luz
for p in [(15, 68), (16, 68), (17, 68), (15, 69), (16, 69), (46, 62), (47, 62), (46, 63)]:
    put(*p, C3, DET_L)

# barrado de barro (eco da cheia): altura escolhida à mão por trecho, escorridos à mão.
# Corpo em #7C5A3A (mais escuro que o chão #9E7D52) para não afundar no terreno.
BAR = [(12, 85), (17, 86), (25, 86), (44, 85), (50, 86), (59, 87), (71, 86), (76, 85),
       (82, 84), (95, 85), (101, 86)]
DRIPS = {21: 2, 22: 1, 66: 3, 67: 2, 104: 2}


def bar_top(x):
    return max((s, y) for s, y in BAR if s <= x)[1] - DRIPS.get(x, 0)


for x in range(WX0, WX1 + 1):
    for y in range(bar_top(x), WY1):
        put(x, y, M1, BASE_L)
    put(x, WY1, M0, BASE_L)                                      # oclusão no pé da parede
for p in [(22, 90), (23, 90), (23, 91), (56, 91), (57, 91), (76, 89), (77, 89), (77, 90),
          (97, 92), (98, 92), (15, 92), (16, 92)]:
    put(*p, M2, DET_L)                                           # barro seco, mais claro
for p in [(48, 92), (49, 92), (85, 90), (85, 91), (63, 93), (64, 93)]:
    put(*p, M0, DET_L)                                           # mancha de umidade
for p in [(26, 84), (27, 84), (27, 83), (58, 85), (59, 85), (97, 83), (98, 83), (98, 82)]:
    put(*p, M3, DET_L)                                           # respingo de lama na cal


# reboco caído mostrando a taipa: formas rasgadas à mão, nada redondo
def patch(ox, oy, rows, sticks):
    P = {(ox + i, oy + j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch == "#"}
    for (x, y) in P:
        lip = (x, y - 1) not in P or (x - 1, y) not in P
        col = M1 if lip else (M0 if (x, y) in sticks else M2)
        put(x, y, col, DET_L)
    for (x, y) in P:
        for (nx, ny) in ((x + 1, y), (x, y + 1)):
            if (nx, ny) not in P and F.get((nx, ny)) in (C2, C1):
                put(nx, ny, C3, DET_L)                           # beirada do reboco pega luz
    return P


patch(14, 54, ["######....",          # quebra reta em cima (o reboco partiu numa linha)
               "########..",
               "#########.",
               ".########.",
               "..######..",
               "..#######.",
               "...#####..",
               "....###...",
               "....##....",
               ".....#...."],
      {(16, 56), (17, 56), (18, 56), (19, 56), (20, 56), (18, 59), (19, 59), (20, 59), (21, 59)})
patch(88, 52, ["..######....",       # o maior: lasca comprida, ponta que escorre
               ".##########.",
               "###########.",
               ".#########..",
               "..########..",
               "...#######..",
               "....###.##..",
               ".....#......"],
      {(90, 54), (91, 54), (92, 54), (93, 54), (94, 54), (95, 54), (96, 54),
       (92, 57), (93, 57), (94, 57), (95, 57), (96, 57), (97, 57)})
patch(51, 79, [".###.",              # pequeno, desce até o barrado
               "####.",
               "..###",
               "...##",
               "...##"], set())

# rachadura descendo do peitoril (degraus 1-1-2-2)
for p in [(70, 76), (69, 77), (68, 78), (68, 79), (67, 80), (67, 81)]:
    put(*p, C0, DET_L)

# ================================================================================ porta ======
DX0, DX1, DY0 = 30, 43, 60              # 14 x 36 px
for x in range(DX0 - 2, DX1 + 4):                                 # verga, ponta esquerda maior
    put(x, DY0 - 2, M3 if x < DX1 + 2 else M2, BASE_L)
    put(x, DY0 - 1, M1, BASE_L)
put(DX0 - 2, DY0 - 1, M0, BASE_L)
PLANK = {31: M2, 32: M1, 33: M1, 34: M0,                          # tábuas de 4, 5 e 4 px
         35: M2, 36: M1, 37: M1, 38: M1, 39: M0,
         40: M2, 41: M1, 42: M1, 43: M1}
for y in range(DY0, WY1 + 1):
    for x in range(DX0, DX1 + 1):
        col = M0 if (x == DX0 or y == DY0) else PLANK[x]
        if y in (66, 86) and DX0 < x:                             # travessas
            col = M2
        if y in (67, 87) and DX0 < x and col != M0:
            col = M0 if x < DX0 + 3 else M1
        if x in (35, 36, 37, 38) and y >= 93:                     # tábua do meio mais curta
            col = M0
        put(x, y, col, BASE_L)
    put(DX1 + 1, y, C3, BASE_L)                                   # batente direito pega luz
put(41, 76, M3, DET_L); put(42, 76, M3, DET_L); put(41, 77, M0, DET_L)   # tramela

for x in range(DX0 - 1, DX1 + 2):                                 # soleira de pedra
    put(x, GROUND, C1, BASE_L)
for x in range(DX0, DX1 + 3):
    put(x, GROUND + 1, C0, BASE_L)

# =============================================================================== janela ======
JX0, JX1, JY0, JY1 = 68, 78, 64, 73
for x in range(JX0 - 1, JX1 + 2):
    put(x, JY0 - 2, M3, BASE_L); put(x, JY0 - 1, M1, BASE_L)
for y in range(JY0, JY1 + 1):
    for x in range(JX0, JX1 + 1):
        if x <= 73:                                                # folha esquerda fechada
            col = M2 if x == JX0 + 1 else (M0 if x in (JX0, 73) or y == JY0 else M1)
            if y == 68 and JX0 < x < 73:
                col = M0
        else:                                                      # folha direita aberta: vão
            col = M0
            if y == JY1 and x > 75:
                col = M1
        put(x, y, col, BASE_L)
for y in range(JY0, JY1 + 1):                                      # folha aberta, de lado
    put(79, y, M3, BASE_L); put(80, y, M1, BASE_L); put(81, y, M2 if y < JY1 else M1, BASE_L)
    put(82, y, C1, BASE_L)
for x in range(JX0 - 1, JX1 + 2):
    put(x, JY1 + 1, M3, BASE_L)                                    # peitoril
for x in range(JX0, JX1 + 3):
    put(x, JY1 + 2, C1, BASE_L)

HOUSE = set(F)

# ======================================================================= sombra projetada ======
SHADOW = {}
for y in range(37, GROUND + 2):
    xl = WX1 + 1 if y >= 45 else RX1 + 1
    if y < 44:
        xr = min(RX1 + 5, RX1 + 1 + (y - 37))
    else:
        xr = RX1 + 5 - (1 if y in (54, 55, 56, 57, 71, 72, 73) else 0)
    if y >= GROUND:
        xr = RX1 + 4 - (y - GROUND)
    for x in range(xl, xr + 1):
        SHADOW[(x, y)] = SOMBRA
for y in (GROUND, GROUND + 1):
    for x in range(WX0 + 2 + (y - WY1) * 2, WX1 + 1):
        SHADOW[(x, y)] = SOMBRA
SHADOW = {p: c for p, c in SHADOW.items() if p not in HOUSE}

# ============================================================== alinhar no quadro / pivô ======
SY = -4
PIVOT = ((WX0 + WX1 + 1) // 2, GROUND + SY)          # (60, 92): centro da linha de chão


def shift(d):
    return {(x, y + SY): v for (x, y), v in d.items()}


F, LAY, SHADOW = shift(F), shift(LAY), shift(SHADOW)
assert all(0 <= x < W and 0 <= y < H for (x, y) in list(F) + list(SHADOW)), "fora do quadro"

L = {"guia": {}, "sombra_projetada": dict(SHADOW), "base": {}, "telhado": {}, "detalhe": {}}
for p, c in F.items():
    L[LAY[p]][p] = c
for x in range(W):
    L["guia"][(x, PIVOT[1])] = "C9402E"
for gx in range(PIVOT[0] % 16, W, 16):
    for y in range(0, H, 2):
        L["guia"][(gx, y)] = "F2C14E"
ORDER = ["guia", "sombra_projetada", "base", "telhado", "detalhe"]
for name, px in L.items():
    for c in px.values():
        assert c in ALLOWED, (name, c)

COMP = dict(SHADOW); COMP.update(F)
used = sorted(set(COMP.values()))
orph = [(x, y, c) for (x, y), c in COMP.items()
        if all(COMP.get((x + dx, y + dy)) != c for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
print("cores usadas:", len(used), used)
print("órfãos:", len(orph), sorted(orph)[:60])

write_ase(OUT / f"{NAME}.aseprite", W, H, ORDER, [L], PALETTE, hidden=("guia",))
write_png(OUT / f"{NAME}.png", W, H, COMP)

# ============================================================ tile de chão de teste (16x16) ==
# Não existe tile de chão do Riacho Fundo no repo ainda: terra seca desenhada à mão só para teste.
GT = ["................",
      "................",
      "...LL...........",
      "....L...........",
      "................",
      "................",
      "..........DD....",
      "...........D....",
      "................",
      "................",
      "................",
      "................",
      ".....D..........",
      ".....DD.........",
      "................",
      "................"]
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


write_png(OUT / f"{NAME}_preview_x8.png", W, H, on_ground(W, H, [(COMP, 0, 0)]), scale=8)


def rect(h, fill):
    return {(x, y): ("1A1515" if x in (0, 11) or y in (0, h - 1) else fill) for x in range(12) for y in range(h)}


R32, R40 = rect(32, "4B4A55"), rect(40, "7B7880")

# ======================================== comparação: v1 | v2 | v3 | 32 | 40, x3, sobre o chão ==
def load(p):
    _, _, px = read_png(p)
    return {q: "%02X%02X%02X" % c[:3] for q, c in px.items() if len(c) < 4 or c[3]}


v1 = load(KIT / "_v1_casa_taipa" / "env_riacho_fundo_house_taipa_ref.png")
v2 = load(KIT / "_v2_casa_taipa" / "env_riacho_fundo_house_taipa_v2_ref.png")
v1_ground = max(y for (x, y), c in v1.items() if c != SOMBRA) + 1 - 2   # soleira desce 2 linhas
v2_ground = 88
GAP = 8
BASE = GAP + PIVOT[1]
v3s = dict(COMP)
paste(v3s, R32, DX0 - 13, PIVOT[1] - 32)           # encostado na parede, à esquerda da porta
paste(v3s, R40, DX1 + 3, PIVOT[1] - 40)            # braço levantado, à direita da porta
xs = [GAP, GAP * 2 + 80, GAP * 3 + 80 + 120]
CW = xs[2] + W + GAP + 12 + GAP + 12 + GAP
CH = BASE + GAP + 2
cmp_ = on_ground(CW, CH, [(v1, xs[0], BASE - v1_ground), (v2, xs[1], BASE - v2_ground),
                          (v3s, xs[2], GAP),
                          (R32, xs[2] + W + GAP, BASE - 32), (R40, xs[2] + W + GAP * 2 + 12, BASE - 40)])
write_png(OUT / f"{NAME}_vs_v1_v2_x3.png", CW, CH, cmp_, scale=3)

# ===================================== testes do módulo 10: silhueta | cinza | espelho | 3x ==
def lum(hx):
    r, g, b = bytes.fromhex(hx)
    v = int(0.299 * r + 0.587 * g + 0.114 * b)
    return "%02X%02X%02X" % (v, v, v)


silh = {p: "3D261C" for p in COMP}
gray = {p: lum(c) for p, c in on_ground(W, H, [(COMP, 0, 0)]).items()}
mirr = {(W - 1 - x, y): c for (x, y), c in COMP.items()}
TW = W * 3 + GAP * 4
top = on_ground(TW, H + GAP * 2, [(silh, GAP, GAP), (mirr, GAP * 3 + W * 2, GAP)])
paste(top, gray, GAP * 2 + W, GAP)
rep = on_ground(TW, H + GAP, [(COMP, GAP + i * (W - 4), GAP // 2) for i in range(3)])
sheet = dict(top)
paste(sheet, rep, 0, H + GAP * 2)
write_png(OUT / f"{NAME}_tests_x3.png", TW, H * 2 + GAP * 3, sheet, scale=3)

print("pivô:", PIVOT, "| beiral mais baixo (quadro):", EAVE_LOW + SY,
      "| parede chão->beiral:", GROUND - EAVE_LOW - 1, "px | porta:", DX1 - DX0 + 1, "x", GROUND - DY0,
      "| topo do rect 40:", PIVOT[1] - 40, "| folga do 40 até o beiral:", (PIVOT[1] - 40) - (EAVE_LOW + SY) - 1)
print("bbox casa:", min(x for x, _ in F), min(y for _, y in F), max(x for x, _ in F), max(y for _, y in F))
