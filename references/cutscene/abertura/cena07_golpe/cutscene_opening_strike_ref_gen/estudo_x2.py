"""Estudo de cor da pose A (v3, sobre o Agripino da cena 06) em x2 (módulos 13 e 14): cor e contraluz antes de reduzir. Escreve em ../personagens/."""
from pathlib import Path
import agripino_cor as AC
from ase import write_ase, write_png

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "personagens"
K = 1.94                       # x2 da cena (na cena o Agripino é desenhado em 0,9 das coordenadas da pose)
W, H = 310, 214
OX, OY = -24, -70
POSE = "A"


def T(p):
    return (OX + (176 - p[0]) * K, OY + p[1] * K)


def main():
    tip = T(AC.FG.POSES[POSE]["tip"])
    light = (tip[0] - 2, tip[1] + 2)
    layers, owner = AC.render(POSE, light, T, K, hot=True, w=W, h=H,
                              rim_hot=56 * 2, rim_mid=85 * 2, rim_far=120 * 2)
    fundo = {(x, y): "26262F" if y < 120 else "45383E" for x in range(W) for y in range(H)}
    for x in range(0, round(tip[0]) + 6):                    # casca de referência e a ferida
        for y in range(H):
            fundo[(x, y)] = "221A25"
    for y in range(round(tip[1]) - 30, round(tip[1]) + 30):     # a fenda: forte onde o ferro entra
        dy = abs(y - tip[1])
        for x in range(round(tip[0]) - 2, round(tip[0]) + 3):
            fundo[(x, y)] = "F04CA8" if dy < 10 and abs(x - tip[0]) < 1.6 else ("9C2470" if dy < 22 else "3A1030")
    comp = dict(fundo)
    comp.update(AC.flat(layers))
    write_png(OUT / "strike_v3_agripino_x2_color_ref_x2.png", W, H, comp, scale=2)
    names = ["fundo", "silhueta", "base", "sombra", "luz", "contraluz"]
    lay = dict(layers)
    lay["fundo"] = fundo
    pal = [(c, "") for c in sorted({c for L in lay.values() for c in L.values()})]
    write_ase(OUT / "strike_v3_agripino_x2_color_ref.aseprite", W, H, names, [lay], pal, hidden=("silhueta",))
    print("ok")


if __name__ == "__main__":
    main()
