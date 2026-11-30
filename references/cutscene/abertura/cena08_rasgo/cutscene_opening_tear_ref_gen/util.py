"""Utilidades comuns da cena 08: paleta B2, cores nomeadas e desenho (linha, polígono)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF = HERE.parents[3]                       # .../references
W, H = 320, 180

GPL = REF / "palettes" / "eras-sertao_b2_ref.gpl"
PALETTE = []
for line in GPL.read_text().splitlines():
    if line[:1].isdigit() or line[:1] == " ":
        r, g, b = map(int, line.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), line.split("\t", 1)[1] if "\t" in line else ""))
ALLOWED = {h for h, _ in PALETTE}

# ---- cores (todas da B2) ----
INK = "1A1515"
SKY_TOP, SKY, SKY_LO, HAZE = "44609E", "3A78C0", "6E92BE", "B3ACA2"
CL_HI, CL_BASE, CL_SH, CL_DEEP, CL_DARK = "6E92BE", "3A78C0", "44609E", "2E3A72", "1F1C3E"
MG_DEEP, MG, MG_HI, CREAM = "3A1030", "9C2470", "F04CA8", "F0E2B6"
OCRE, OCRE_LT, OCRE_HI, OCRE_SH, OCRE_DK = "9E7D52", "B89976", "D8B67A", "7C5A3A", "45383E"
TINT_LT, TINT_SH, TINT_DK = "C4876A", "7E3C28", "5A2620"   # ocre tingido pelo rasgo
STONE0, STONE1, STONE2, STONE3 = "26262F", "4B4A55", "7B7880", "B3ACA2"
CAA0, CAA1, CAA2, MATA = "3B4238", "69705A", "A3A585", "3D7A3C"
AG0, AG1, AG2, AG3 = "0E2236", "1B4A68", "2E7F8E", "78C2B8"
CAL, CAL_SH = "DADDD6", "B3ACA2"
TELHA, TELHA_SH, TELHA_DK, TELHA_HI = "A8703E", "7E3C28", "4A2226", "D8B67A"
WOOD0, WOOD1 = "3D261C", "7C5A3A"


# ---- utilidades ----
def put(d, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        d[(x, y)] = c


def line(d, a, b, c):
    (x0, y0), (x1, y1) = a, b
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        put(d, x0, y0, c)
        if (x0, y0) == (x1, y1):
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy; x0 += sx
        if e2 <= dx:
            err += dx; y0 += sy


def poly_pts(pts):
    """Pontos dentro de um polígono (scanline, regra par-ímpar)."""
    ys = [p[1] for p in pts]
    out = set()
    for y in range(min(ys), max(ys) + 1):
        xs = []
        n = len(pts)
        for i in range(n):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(int(round(xs[i])), int(round(xs[i + 1])) + 1):
                out.add((x, y))
    return out


def polyline_pts(path):
    s = set()
    for a, b in zip(path, path[1:]):
        tmp = {}
        line(tmp, a, b, "x")
        s |= set(tmp)
    return s


def interp(path, y):
    """x de uma polilinha (ordenada em y) na altura y."""
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        if y0 <= y <= y1:
            return x0 if y1 == y0 else x0 + (x1 - x0) * (y - y0) / (y1 - y0)
    return path[-1][0] if y > path[-1][1] else path[0][0]


