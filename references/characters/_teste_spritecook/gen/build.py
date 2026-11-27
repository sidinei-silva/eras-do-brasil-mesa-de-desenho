"""Teste SpriteCook: converte as brutas para a B2 (cor mais próxima, RGB) e monta as comparações x3.
Rodar: cd gen && python3 -B build.py   (só stdlib; lê base_body e casa_taipa, não escreve lá)"""
import json
from pathlib import Path
from png import read_png
from wpng import write_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REF = OUT.parents[1]
GPL = REF / "palettes" / "eras-sertao_b2_ref.gpl"
PAL = [tuple(map(int, l.split()[:3])) for l in GPL.read_text().splitlines()
       if len(l.split()) >= 4 and l.split()[0].isdigit()]
hx = lambda c: "%02X%02X%02X" % tuple(c[:3])

def nearest(c):
    return min(PAL, key=lambda p: (p[0]-c[0])**2 + (p[1]-c[1])**2 + (p[2]-c[2])**2)

def bbox(px):
    xs = [x for x, _ in px]; ys = [y for _, y in px]
    return min(xs), min(ys), max(xs), max(ys)

info = {}
imgs = {}
for raw in sorted((OUT / "raw").glob("*_ref.png")):
    w, h, px = read_png(raw)
    conv = {p: nearest(c) for p, c in px.items()}
    write_png(raw.with_name(raw.stem + "_b2.png"), w, h, {p: hx(c) for p, c in conv.items()})
    x0, y0, x1, y1 = bbox(px)
    dist = sum(((c[0]-n[0])**2+(c[1]-n[1])**2+(c[2]-n[2])**2)**.5 for c, n in ((px[p], conv[p]) for p in px)) / len(px)
    info[raw.stem] = dict(size=[w, h], bbox=[x0, y0, x1, y1], altura=y1-y0+1, largura=x1-x0+1,
                          pe_y=y1, centro_x=(x0+x1)/2, cores_bruta=len(set(px.values())),
                          cores_b2=len(set(conv.values())), dist_media_rgb=round(dist, 1))
    imgs[raw.stem] = ({p: hx(c) for p, c in px.items()}, {p: hx(c) for p, c in conv.items()})
print(json.dumps(info, indent=1))

# ------------------------------------------------------------------ comparações x3 ---
CHAO, CHAO_L, CHAO_D = "9E7D52", "B89976", "7C5A3A"     # mesmo chão de teste da v4
GT = ["................", "................", "...LL...........", "....L...........",
      "................", "................", "..........DD....", "...........D....",
      "................", "................", "................", "................",
      ".....D..........", ".....DD.........", "................", "................"]
GMAP = {".": CHAO, "L": CHAO_L, "D": CHAO_D}
def ground(w, h): return {(x, y): GMAP[GT[y % 16][x % 16]] for x in range(w) for y in range(h)}
def paste(d, s, ox, oy):
    for (x, y), c in s.items(): d[(x + ox, y + oy)] = c
def lum(h):
    r, g, b = bytes.fromhex(h); v = int(.299*r + .587*g + .114*b); return "%02X%02X%02X" % (v, v, v)

BEST = "char_sertanejo_sc_a_ref"
_, _, v4p = read_png(REF / "characters" / "base_body" / "char_base_body_ref_sheet.png")
v4 = {p: hx(c) for p, c in v4p.items()}
raw, b2 = imgs[BEST]
CX0, CY0, CW, CH = 12, 8, 40, 54                       # mesmo recorte para todos (quadro 64x64 inteiro na altura)
cut = lambda s: {(x - CX0, y - CY0): c for (x, y), c in s.items() if CX0 <= x < CX0 + CW and y >= CY0}
gray = {p: lum(c) for p, c in ground(CW, CH).items()}
gray.update({p: lum(c) for p, c in cut(b2).items()})
panels = [cut(v4), cut(raw), cut(b2), {p: "3D261C" for p in cut(b2)}]
GAP = 4; TW = CW * 5 + GAP * 6
img = ground(TW, CH)
for i, s in enumerate(panels): paste(img, s, GAP * (i + 1) + CW * i, 0)
paste(img, gray, GAP * 5 + CW * 4, 0)
write_png(OUT / "char_sertanejo_sc_tests_x3.png", TW, CH, img, scale=3)

# ------------------------------------------- na porta da casa de taipa v3 (+ v4 ao lado) ---
KIT = REF / "environment" / "riacho_fundo" / "kit" / "casa_taipa"
_, _, hp = read_png(KIT / "env_riacho_fundo_house_taipa_v3_ref.png")
house = {q: hx(c) for q, c in hp.items()}
HPIV = (60, 92); DOOR_X0, DOOR_X1 = 30, 43
foot = lambda s: max(y for _, y in s)                  # alinha a sola mais baixa na linha da porta
SW, SH = 128 + 8, 96 + 4
scene = ground(SW, SH); paste(scene, house, 0, 0)
ox = (DOOR_X0 + DOOR_X1 + 1) // 2 - 32
paste(scene, b2, ox, HPIV[1] - foot(b2))
paste(scene, v4, DOOR_X1 + 30 - 32, HPIV[1] - foot(v4))
write_png(OUT / "char_sertanejo_sc_door_x3.png", SW, SH, scene, scale=3)
print("v4 bbox", bbox(v4p), "altura", bbox(v4p)[3] - bbox(v4p)[1] + 1)
