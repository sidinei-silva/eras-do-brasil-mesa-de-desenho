"""Cena 08: estudo ×2 do Saci no redemoinho em espiral (módulos 12, 13 e 14).

Quadro separado, fundo neutro, escala ×2 da cena (Saci ~30 px de corpo aqui, ~15 px na cena).
Ordem: linha de ação -> esqueleto -> volumes -> silhueta -> cor por região -> luz de cima à esquerda -> contorno.
O redemoinho é uma hélice de 3 voltas num cone (estreito no chão, largo em cima); o trecho da volta que passa
atrás do Saci fica na camada de trás e mais escuro; o da frente cobre o corpo e é mais claro.
Uso: python3 -B saci_study.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ase import write_ase, write_png  # noqa: E402
import util as B  # noqa: E402

W, H = 72, 88
GROUND = 82
OUT = HERE.parent / "personagens"
NAME = "char_saci_whirl_study_x2_ref"
INK = "1A1515"
SKIN, SKIN_LT, SKIN_SH = "5A3426", "8C5236", "2A1814"
CAP, CAP_SH = "C9402E", "6E1C22"
CLOTH, CLOTH_SH = "C1B49A", "8E8388"           # tecido cru, sombra: o olho vai para o gorro
PIPE, EMBER, SMOKE = "7C5A3A", "F2C14E", "B3ACA2"
EYE = "F4D3AE"
D_LT, D_MID, D_SH, D_DK = "D8B67A", "B89976", "9E7D52", "7C5A3A"     # poeira
BG, BG_G = "B3ACA2", "9E7D52"


def seg(a, b, r):
    (x0, y0), (x1, y1) = a, b
    out = set()
    for y in range(int(min(y0, y1) - r - 1), int(max(y0, y1) + r + 2)):
        for x in range(int(min(x0, x1) - r - 1), int(max(x0, x1) + r + 2)):
            dx, dy = x1 - x0, y1 - y0
            L = dx * dx + dy * dy
            t = 0 if L == 0 else max(0, min(1, ((x - x0) * dx + (y - y0) * dy) / L))
            px, py = x0 + t * dx, y0 + t * dy
            if (x - px) ** 2 + (y - py) ** 2 <= r * r:
                out.add((x, y))
    return out


def limb(pts, r):
    s = set()
    for a, b in zip(pts, pts[1:]):
        s |= seg(a, b, r)
    return s


def disc(c, rx, ry):
    cx, cy = c
    return {(x, y) for y in range(int(cy - ry - 1), int(cy + ry + 2)) for x in range(int(cx - rx - 1), int(cx + rx + 2))
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1}


# ---------------------------------------------------------------------------------------------------------
# ESQUELETO (à mão). Linha de ação: uma curva em C da ponta do pé (embaixo, à esquerda) até a mão de trás lá em
# cima: o corpo gira junto com o vento. Olha para a esquerda. Uma perna só; o pé aponta para a esquerda.
# ---------------------------------------------------------------------------------------------------------
HEAD = (35.5, 43.0)
NECK, SH_F, SH_B, HIP = (36, 47), (33, 48.5), (39.5, 48), (36.5, 57)
LEG = [(36.5, 58), (34.5, 64), (36, 69.5)]
FOOT = [(36, 70), (32.5, 70.5)]
ARM_F = [(33, 49), (27.5, 48.5), (26, 41.5)]         # braço da frente: braço quase deitado, antebraço em pé
ARM_B = [(39.5, 48.5), (45.5, 48), (48, 41)]          # cotovelo marcado     # braço de trás: erguido
HAND_F = [(25, 39), (26, 39), (25, 40), (26, 40), (27, 40), (24, 38), (26, 38)]   # mão aberta, dedos à mão
HAND_B = [(48, 39), (49, 39), (48, 38), (49, 38), (50, 39), (48, 37), (47, 39)]
# gorro: cone que sobe da cabeça e tomba para trás numa ponta só (barrete)
CAP_POLY = [(32, 41.5), (33, 38), (34.8, 34.5), (37, 31.8), (39.5, 30.6), (41.8, 31.2), (43.5, 33.2),
            (44.8, 36.4), (45.4, 39.8), (44, 39.2), (42.4, 35.8), (41, 36.4), (40.6, 41.5), (32, 42.3)]
TORSO = [(32.5, 47.5), (39.5, 47.5), (39, 53), (38.5, 57), (33.5, 57), (33, 53)]
SHORTS = [(33.2, 55.5), (38.8, 55.5), (39, 58.5), (37.6, 59.5), (34.6, 59.5), (33.4, 58.5)]
PIPE_PTS = [(32, 46), (31, 47), (30, 47), (29, 48)]
BOWL = [(28, 47), (28, 48), (29, 47)]


def body():
    parts = {}
    parts["perna"] = limb(LEG, 1.55) | limb(FOOT, 1.0)
    parts["braco_b"] = limb(ARM_B, 1.15) | set(HAND_B)
    parts["tronco"] = B.poly_pts([(int(round(x)), int(round(y))) for x, y in TORSO])
    parts["braco_f"] = limb(ARM_F, 1.15) | set(HAND_F)
    parts["calcao"] = B.poly_pts([(int(round(x)), int(round(y))) for x, y in SHORTS])
    parts["cabeca"] = disc(HEAD, 3.4, 3.9) | {(32, 44), (31, 44)}           # nariz à esquerda
    parts["gorro"] = B.poly_pts([(int(round(x)), int(round(y))) for x, y in CAP_POLY])
    return parts


def shade(region, base, lt, sh, d):
    """luz de cima à esquerda: a beira de cima/esquerda clareia (1 px), a de baixo/direita escurece (1-2 px)."""
    for (x, y) in region:
        c = base
        if (x - 1, y) not in region or (x, y - 1) not in region:
            c = lt
        if (x + 1, y) not in region or (x + 1, y + 1) not in region:
            c = sh
        d[(x, y)] = c


def saci_layers():
    p = body()
    lay = {"saci_pele": {}, "saci_roupa": {}, "saci_gorro": {}, "cachimbo": {}, "saci_linhas": {}}
    # pele: braço de trás mais escuro (está atrás e longe da luz)
    shade(p["braco_b"], SKIN, SKIN, SKIN_SH, lay["saci_pele"])
    shade(p["perna"], SKIN, SKIN_LT, SKIN_SH, lay["saci_pele"])
    shade(p["tronco"], SKIN, SKIN_LT, SKIN_SH, lay["saci_pele"])
    shade(p["braco_f"], SKIN, SKIN_LT, SKIN_SH, lay["saci_pele"])
    shade(p["cabeca"], SKIN, SKIN_LT, SKIN_SH, lay["saci_pele"])
    lay["saci_pele"][(33, 42)] = EYE                                  # olho (branco) e sobrancelha
    lay["saci_pele"][(34, 42)] = INK
    lay["saci_pele"][(33, 45)] = SKIN_SH                              # canto da boca
    shade(p["calcao"], CLOTH, CLOTH, CLOTH_SH, lay["saci_roupa"])
    for q in [(35, 58), (36, 59), (38, 57)]:
        lay["saci_roupa"][q] = CLOTH_SH                               # vinco do calção
    shade(p["gorro"], CAP, CAP, CAP_SH, lay["saci_gorro"])
    for (x, y) in p["gorro"]:
        if x >= 41 or (x >= 39 and y <= 33):
            lay["saci_gorro"][(x, y)] = CAP_SH                         # lado de trás e a ponta tombada na sombra
    for q in [(33, 37), (34, 36), (35, 35)]:
        if q in p["gorro"]:
            lay["saci_gorro"][q] = "F04CA8" if False else CAP
    lay["cachimbo"][(31, 46)] = PIPE                                  # cachimbo: só a brasa e um fiapo
    lay["cachimbo"][(30, 46)] = EMBER
    # contorno de 1 px em volta da silhueta inteira (gorro, corpo, cachimbo)
    sil = set()
    for k, v in lay.items():
        sil |= set(v)
    for (x, y) in sil:
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if q not in sil:
                lay["saci_linhas"][q] = INK
    lay["fumaca"] = {(29, 44): SMOKE, (29, 43): SMOKE, (28, 42): SMOKE, (28, 41): "DADDD6", (27, 40): SMOKE}
    # contorno interno só onde dois volumes se cruzam (braço da frente sobre o tronco)
    for q in [(32, 49), (31, 48)]:
        lay["saci_linhas"][q] = INK
    return lay, sil


# ---------------------------------------------------------------------------------------------------------
# REDEMOINHO: hélice de 3 voltas num cone. Cada volta é uma faixa de 2-3 px de poeira; onde ela passa na frente
# (sin > 0) vai para a camada da frente, clara do lado da luz (esquerda); atrás, vai para trás e escurece.
# ---------------------------------------------------------------------------------------------------------
AX = [(36, 82), (37, 70), (36, 58), (34, 46), (35, 34), (38, 26)]     # eixo do cone, levemente torto (à mão)
TURNS = 3.1
PHASES = [0.0, 2.3]                                                  # duas faixas de poeira entrelaçadas
LEAVES = [(18, 36, "A8703E"), (52, 30, "7E3C28"), (55, 47, "A8703E"), (16, 55, "7E3C28"), (50, 62, "A8703E")]
TWIGS = [((20, 47), (23, 45)), ((53, 39), (56, 40))]


def axis_x(y):
    return B.interp(AX[::-1], y)


SACI_FRONT_OK = range(55, 58)          # só uma volta da frente cruza o Saci, na cintura; a perna fica limpa


def whirl(sil=frozenset()):
    back, front = {}, {}
    y0, y1 = 82, 26
    for ph_i, ph in enumerate(PHASES):
        for k in range(0, 900):
            t = k / 900
            y = y0 + (y1 - y0) * t
            r = 2.5 + (y0 - y) * 0.36                                    # cone: largo em cima
            th = ph + t * TURNS * 2 * math.pi
            x = axis_x(y) + r * math.cos(th)
            yy = y + r * 0.34 * math.sin(th)                             # elipse achatada (vista de lado)
            depth = math.sin(th)
            w = 2            # faixa mais grossa no meio
            for j in range(w):
                q = (int(round(x)), int(round(yy)) + j)
                side = math.cos(th)                                      # -1 = lado esquerdo (luz)
                if depth > 0:
                    c = D_LT if side < -0.35 else D_MID if side < 0.5 else D_SH
                    if ph_i:
                        c = D_MID if side < 0 else D_SH
                    if q in sil and q[1] not in SACI_FRONT_OK:
                        back[q] = D_SH                                   # passa por trás do corpo
                        continue
                    front[q] = c
                else:
                    back[q] = D_SH if side < 0 else D_DK
    # falhas na faixa: o vento não é um arame (trechos sem poeira, escolhidos à mão)
    for q in [(30, 70), (31, 70), (45, 52), (46, 52), (26, 40), (27, 40), (48, 33), (49, 33), (24, 60), (25, 60)]:
        front.pop(q, None); back.pop(q, None)
    # saia de poeira no chão
    skirt = {}
    for x in range(22, 52):
        hgt = 2 + int(2 * math.sin((x - 22) / 4.5) ** 2) - (1 if x in (22, 23, 50, 51) else 0)
        for y in range(GROUND - hgt, GROUND + 1):
            skirt[(x, y)] = D_LT if (y == GROUND - hgt and x < 37) else D_MID if y < GROUND else D_SH
    for x, y, c in LEAVES:
        front[(x, y)] = c; front[(x + 1, y)] = c
    for a, b in TWIGS:
        for q in B.polyline_pts([a, b]):
            front[q] = "3D261C"
    return back, front, skirt


def guide():
    g = {}
    for x in range(W):
        g[(x, GROUND)] = "F2C14E"
    for y in range(0, H, 2):
        g[(36, y)] = "78C2B8"
    for y in (40, 70):                                                   # topo da cabeça e pé: 30 px de corpo
        for x in range(56, 62):
            g[(x, y)] = "F04CA8"
    return g


def main():
    lay, sil = saci_layers()
    back, front, skirt = whirl(set(sil) | set(lay["saci_linhas"]))
    bg = {(x, y): (BG if y < GROUND else BG_G) for y in range(H) for x in range(W)}
    shadow = {(x, GROUND + 1): "7C5A3A" for x in range(30, 44)}
    layers = {
        "guia": guide(), "fundo_neutro": bg, "redemoinho_tras": {**skirt, **back}, "sombra": shadow,
        **lay, "redemoinho_frente": front,
    }
    order = ["guia", "fumaca", "redemoinho_frente", "saci_linhas", "cachimbo", "saci_gorro", "saci_roupa", "saci_pele",
             "sombra", "redemoinho_tras", "fundo_neutro"]
    for n, px in layers.items():
        bad = {c for c in px.values() if c not in B.ALLOWED}
        assert not bad, (n, bad)
    OUT.mkdir(exist_ok=True)
    write_ase(OUT / f"{NAME}.aseprite", W, H, order, [layers], B.PALETTE, hidden=("guia",),
              tags=(("estudo", 0, 0),), dur=125)
    comp = {}
    for n in reversed(order):
        if n != "guia":
            comp.update(layers[n])
    # painel ao lado: silhueta (tudo #1A1515) para o teste de leitura do módulo 13
    panel = dict(comp)
    for (x, y) in list(bg):
        panel[(x + W + 4, y)] = BG if y < GROUND else BG_G
    for q in set(front) | set(back) | set(skirt):
        panel[(q[0] + W + 4, q[1])] = "7B7880"                            # o vento em cinza
    for q in set(sil) | set(lay["saci_linhas"]):
        panel[(q[0] + W + 4, q[1])] = INK                                 # o Saci em preto
    for q in front:
        if q[1] in SACI_FRONT_OK:
            panel[(q[0] + W + 4, q[1])] = "7B7880"
    for y in range(H):
        for x in range(W, W + 4):
            panel[(x, y)] = "26262F"
    write_png(OUT / f"{NAME}.png", W, H, comp)
    write_png(OUT / f"{NAME}_preview_x8.png", W * 2 + 4, H, panel, scale=8)
    write_png(OUT / f"{NAME}_guide_x8.png", W, H, {**comp, **layers["guia"]}, scale=8)
    print("ok")


if __name__ == "__main__":
    main()
