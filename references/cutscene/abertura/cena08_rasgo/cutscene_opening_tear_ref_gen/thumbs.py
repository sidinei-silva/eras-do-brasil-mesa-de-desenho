"""Folha de silhuetas da cena 08 (módulos 12-14): esqueleto -> volumes -> silhueta de 1 cor, no tamanho da cena.

Uma linha por personagem, 3 poses (A, B, C). Cada figura é uma lista de segmentos (cilindros), discos e polígonos
em coordenadas do quadro, com os pés na linha y=GY. Uso: python3 -B thumbs.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import util as B  # noqa: E402
from ase import write_ase, write_png  # noqa: E402

CW, CH = 34, 34          # célula
GY = 29                  # linha do chão dentro da célula (pés)
SIL = B.INK


def seg_pts(a, b, r):
    (x0, y0), (x1, y1) = a, b
    out = set()
    for y in range(int(min(y0, y1) - r - 1), int(max(y0, y1) + r + 2)):
        for x in range(int(min(x0, x1) - r - 1), int(max(x0, x1) + r + 2)):
            px, py = x + 0.5, y + 0.5
            dx, dy = x1 - x0, y1 - y0
            L2 = dx * dx + dy * dy
            t = 0 if L2 == 0 else max(0, min(1, ((px - x0) * dx + (py - y0) * dy) / L2))
            qx, qy = x0 + t * dx, y0 + t * dy
            if (px - qx) ** 2 + (py - qy) ** 2 <= r * r:
                out.add((x, y))
    return out


def disc(c, r):
    return seg_pts(c, c, r)


def poly(pts):
    return B.poly_pts([(int(round(x)), int(round(y))) for x, y in pts])


def limb(*pts, r=0.85):
    s = set()
    for a, b in zip(pts, pts[1:]):
        s |= seg_pts(a, b, r)
    return s


def foot(ankle, d=-1, ln=2):
    """pé curto apontando para d (-1 esquerda, +1 direita)."""
    x, y = ankle
    return {(int(x) + d * k, int(y)) for k in range(0, ln + 1)} | {(int(x), int(y) - 1)}


# ---------------------------------------------------------------------------------------------------
# Adulto do Eras em escala de cena: ~22 px, cabeça r=1.9 (6 cabeças). Pés em y=GY. Olha para a esquerda
# (o rasgo e a Árvore estão à esquerda e no alto).
# ---------------------------------------------------------------------------------------------------
def person(head, sh_f, sh_b, hip_f, hip_b, arm_f, arm_b, leg_f, leg_b, hat=False, skirt=None, extra=()):
    s = disc(head, 1.9)
    s |= poly([sh_f, sh_b, hip_b, hip_f])
    msh = ((sh_f[0] + sh_b[0]) / 2, (sh_f[1] + sh_b[1]) / 2 + 0.8)
    mhp = ((hip_f[0] + hip_b[0]) / 2, (hip_f[1] + hip_b[1]) / 2 - 0.8)
    s |= seg_pts(msh, mhp, 1.6)                                     # volume do tronco
    s |= limb(sh_f, *arm_f, r=0.8)
    s |= limb(sh_b, *arm_b, r=0.8)
    s |= limb(hip_f, *leg_f, r=0.95)
    s |= limb(hip_b, *leg_b, r=0.95)
    s |= foot(leg_f[-1], -1)
    s |= foot(leg_b[-1], -1 if leg_b[-1][0] <= hip_b[0] + 2 else 1)
    s |= limb((head[0], head[1] + 1.5), ((sh_f[0] + sh_b[0]) / 2, (sh_f[1] + sh_b[1]) / 2), r=0.7)
    if hat:   # chapéu de couro: aba de 7 px, copa de 3
        hx, hy = head
        s |= {(int(hx) + k, int(hy - 2)) for k in range(-3, 4)}
        s |= {(int(hx) + k, int(hy - 3)) for k in range(-1, 2)}
    if skirt:
        s |= poly(skirt)
    for e in extra:
        s |= e
    return s


def P(x, y):
    return (x, y)


# --- gente 1: apontando para o rasgo ---
def point_A():   # em pé, braço esticado a 45° para o alto à esquerda; o outro solto
    return person(P(15, 9), P(14, 12), P(17, 12), P(14.5, 19), P(16.5, 19),
                  [P(10, 8), P(6, 4)], [P(18.5, 16), P(19, 20)],
                  [P(13, 24), P(12, GY)], [P(17.5, 24), P(18.5, GY)], hat=True)


def point_B():   # corpo jogado para trás, braço quase vertical; a outra mão na cabeça (espanto)
    return person(P(17, 9), P(16, 12), P(18.5, 12.5), P(15.5, 19), P(17.5, 19),
                  [P(13, 7), P(11, 2)], [P(20.5, 9), P(18.5, 6.5)],
                  [P(13.5, 24), P(12.5, GY)], [P(18, 24), P(19.5, GY)], hat=True)


def point_C():   # passo à frente, aponta e puxa o outro braço para trás (chamando alguém)
    return person(P(13, 9.5), P(12.5, 12.5), P(15.5, 12.5), P(13.5, 19), P(15.5, 19),
                  [P(9, 9), P(4, 6)], [P(18.5, 15), P(22, 17)],
                  [P(10.5, 24), P(9, GY)], [P(17, 24), P(19.5, GY)], hat=True)


# --- gente 2: recuando ---
def recoil_A():  # recua um passo para a direita, tronco para trás, antebraços na frente do rosto
    return person(P(18, 10), P(17, 13), P(19.5, 13), P(16, 19.5), P(18, 19.5),
                  [P(13.5, 13), P(13, 9)], [P(15.5, 11.5), P(15, 7.5)],
                  [P(13.5, 24), P(12, GY)], [P(19.5, 24), P(21.5, GY)],
                  skirt=[P(14, 19), P(19.5, 19), P(21, 25), P(12.5, 25)])


def recoil_B():  # caiu sentada para trás, uma mão no chão, a outra levantada como escudo
    s = disc(P(17, 15), 1.9)
    s |= poly([P(16, 18), P(19, 18), P(20, 24), P(16.5, 25)])
    s |= limb(P(16, 18.5), P(12.5, 17), P(11.5, 13), r=0.8)        # braço escudo
    s |= limb(P(19, 18.5), P(22, 23), P(23, GY - 0.5), r=0.8)      # mão no chão atrás
    s |= limb(P(17, 25), P(12, 25.5), P(9, GY - 0.5), r=0.95)      # perna esticada
    s |= limb(P(18, 25), P(14.5, 22.5), P(13, GY - 0.5), r=0.95)   # joelho levantado
    s |= limb(P(17, 16.5), P(17.5, 18), r=0.7)
    s |= poly([P(15.5, 23), P(21, 23), P(20, GY), P(13, GY)])      # saia no chão
    return s


def recoil_C():  # foge para a direita: corpo inclinado para a frente, cabeça virada para trás, passada larga
    return person(P(16, 10.5), P(17.5, 13), P(19.5, 13.5), P(16.5, 19.5), P(18.5, 19.5),
                  [P(22, 15.5), P(24.5, 13.5)], [P(14.5, 16), P(12, 18.5)],
                  [P(21, 23.5), P(23.5, GY)], [P(13.5, 23), P(10.5, 25)],
                  skirt=[P(15.5, 19), P(19.5, 19), P(21, 24), P(14, 24)])


# --- gente 3: um terceiro morador ---
def third_A():   # ajoelhado de perfil, tronco reto, mãos juntas erguidas para o rasgo
    s = disc(P(15.5, 12.5), 1.9)
    s |= seg_pts(P(16, 15.5), P(16.5, 21.5), 1.7)                  # tronco
    s |= limb(P(15, 16), P(12, 16.5), P(10.5, 12.5), r=0.8)        # braços juntos, mãos no alto
    s |= limb(P(16.5, 16), P(13, 17), P(11.5, 12.5), r=0.75)
    s |= limb(P(16.5, 22), P(12.5, 24.5), P(11.5, GY - 0.5), r=1.0)  # coxa até o joelho no chão
    s |= limb(P(11.5, GY - 0.5), P(19, GY - 0.5), r=0.9)           # canela deitada no chão
    s |= {(20, GY - 1), (20, GY - 2)}                               # ponta do pé virada
    s |= limb(P(16, 14), P(16, 15.5), r=0.7)
    s |= {(x, 10) for x in range(12, 20)} | {(x, 9) for x in range(14, 18)} | {(x, 8) for x in range(15, 17)}
    return s


def third_B():   # mãe puxando a criança pela mão, as duas olhando para o rasgo
    s = person(P(18, 9), P(17.5, 12), P(19.5, 12), P(17.5, 19), P(19.5, 19),
               [P(16, 15), P(13.5, 17.5)], [P(21, 15.5), P(22, 19)],
               [P(16.5, 24), P(15.5, GY)], [P(20, 24), P(21, GY)],
               skirt=[P(16.5, 18.5), P(20.5, 18.5), P(22, 26), P(14.5, 26)])
    # criança (13 px), 2 px de vão até a saia, mão na mão da mãe
    s |= disc(P(9, 18), 1.6)
    s |= poly([P(8, 20.5), P(10.5, 20.5), P(10.5, 25), P(8, 25)])
    s |= limb(P(10.5, 21), P(13, 18), r=0.7)
    s |= limb(P(8, 21), P(6, 24), r=0.7)
    s |= limb(P(8.5, 25), P(7.5, GY), r=0.8) | limb(P(10, 25), P(11, GY), r=0.8)
    return s


def third_C():   # vaqueiro que larga a enxada, mãos abertas para o alto, enxada caindo
    s = person(P(16, 9), P(15, 12), P(18, 12), P(15.5, 19), P(17.5, 19),
               [P(12.5, 9.5), P(11, 6)], [P(20.5, 10), P(22, 6.5)],
               [P(14, 24), P(13, GY)], [P(18.5, 24), P(19.5, GY)], hat=True)
    s |= limb(P(7, 14), P(11, GY - 1), r=0.6)                       # cabo da enxada no ar
    s |= {(6, 13), (7, 13), (8, 13), (6, 14)}                       # lâmina
    return s


# --- Saci: uma perna só, gorro pontudo; ~18 px ---
def saci(head, sh_f, sh_b, hip, arm_f, arm_b, leg, tip):
    s = disc(head, 1.8)
    s |= poly([sh_f, sh_b, (hip[0] + 1.2, hip[1]), (hip[0] - 1.2, hip[1])])
    s |= limb(sh_f, *arm_f, r=0.75) | limb(sh_b, *arm_b, r=0.75)
    s |= limb(hip, *leg, r=0.95)
    s |= foot(leg[-1], -1)
    hx, hy = head
    s |= poly([(hx - 2, hy - 1), (hx + 2, hy - 1.5), tip])           # gorro: ponta caída para trás
    s |= limb((hx, hy + 1.5), ((sh_f[0] + sh_b[0]) / 2, sh_f[1]), r=0.7)
    return s


def saci_A():    # pulando numa perna só, joelho dobrado, braços abertos
    return saci(P(15, 10), P(14, 13), P(16.5, 13), P(15.5, 19), [P(11.5, 13.5), P(10, 11.5)],
                [P(19, 14.5), P(21, 13)], [P(14.5, 22.5), P(16, 26)], P(20, 6))


def saci_B():    # em pé numa perna, mãos na cintura: cotovelos bem para fora, vão triangular dos dois lados
    return saci(P(16, 11), P(14.5, 14), P(17.5, 14), P(16, 21), [P(11.5, 16), P(14.5, 19.5)],
                [P(20.5, 16), P(17.5, 19.5)], [P(16, 25), P(16, GY)], P(21.5, 6.5))


def saci_C():    # girando no redemoinho: tronco torcido, braços para cima, poeira em espiral no pé
    s = saci(P(16, 9), P(15, 12), P(17.5, 12), P(16, 18.5), [P(13, 8.5), P(12.5, 5)],
             [P(19.5, 9), P(21, 6)], [P(16, 23), P(16, 26)], P(12, 5))
    for a in range(0, 330, 30):       # redemoinho: arco aberto de 1 px em volta da perna
        r = 4.5 + a / 120
        x = 16 + r * math.cos(math.radians(a)); y = 26.5 + r * 0.4 * math.sin(math.radians(a))
        s.add((int(round(x)), int(round(y))))
    return s


# --- Curupira: cabelo em chama, pés virados para trás; ~17 px ---
def flame(cx, top, lean):
    """cabelo de chama: 3 línguas de alturas diferentes, puxadas para trás (lean > 0 = para a direita)."""
    s = set()
    for dx, h in ((-1.5, 4), (0.5, 6.5), (2, 4.5)):
        s |= poly([(cx + dx - 1.3, top + 1), (cx + dx + 1.3, top + 1), (cx + dx + lean * h * 0.5, top - h)])
    return s


def curu(head, sh_f, sh_b, hip_f, hip_b, arm_f, arm_b, leg_f, leg_b, lean):
    s = disc(head, 1.8)
    s |= poly([sh_f, sh_b, hip_b, hip_f])
    s |= limb(sh_f, *arm_f, r=0.75) | limb(sh_b, *arm_b, r=0.75)
    s |= limb(hip_f, *leg_f, r=0.9) | limb(hip_b, *leg_b, r=0.9)
    s |= foot(leg_f[-1], +1) | foot(leg_b[-1], +1)                  # pés virados para trás (para a direita)
    s |= limb((head[0], head[1] + 1.5), ((sh_f[0] + sh_b[0]) / 2, sh_f[1]), r=0.7)
    s |= flame(head[0], head[1] - 1.5, lean)
    return s


def curu_A():    # correndo para a esquerda, cabelo puxado para trás
    return curu(P(12, 12), P(12, 15), P(14.5, 15), P(13, 20.5), P(15, 20.5), [P(9.5, 18), P(8, 16)],
                [P(17, 17.5), P(19, 19.5)], [P(10.5, 24), P(10, GY)], [P(17, 23.5), P(19.5, 26)], 1.2)


def curu_B():    # agachado como bicho, mãos no chão, cabeça erguida olhando o rasgo
    return curu(P(10.5, 16.5), P(12, 19.5), P(14.5, 19), P(18, 21.5), P(19, 21.5), [P(10.5, 23), P(10, GY)],
                [P(14, 22.5), P(13.5, GY)], [P(16, 25), P(16.5, GY)], [P(21.5, 25), P(21, GY)], 1.0)


def curu_C():    # em pé, braços abertos para baixo, cabelo subindo reto (assustado e bravo)
    return curu(P(16, 12), P(14.5, 15), P(17.5, 15), P(15, 21), P(17, 21), [P(12.5, 18), P(10.5, 20.5)],
                [P(19.5, 18), P(21.5, 20.5)], [P(14.5, 25), P(14, GY)], [P(17.5, 25), P(18, GY)], 0.0)


# --- Iara: na beira do açude; corpo de moça, cauda de peixe, cabelo comprido ---
def iara_A():    # sentada numa pedra da margem, cauda na água, penteando o cabelo, olhando o céu
    s = disc(P(14, 13), 1.8)
    s |= poly([P(13, 16), P(16, 16), P(16.5, 22), P(13.5, 22)])
    s |= limb(P(13.5, 16.5), P(11, 14.5), P(12, 11.5), r=0.75)      # braço que penteia
    s |= limb(P(16, 16.5), P(17.5, 20), P(17, 22.5), r=0.75)
    s |= poly([P(15, 11.5), P(17.5, 13), P(19, 18), P(20, 22), P(17, 21), P(15.5, 15)])  # cabelo caindo nas costas
    s |= limb(P(15, 22), P(12, 24), P(8.5, 25.5), r=1.1)            # cauda saindo para a água
    s |= poly([P(8.5, 24), P(5, 22.5), P(6, 25.5), P(4.5, 28), P(8.5, 26.5)])  # nadadeira levantada
    s |= limb(P(14, 15), P(14.5, 16.5), r=0.7)
    return s


def iara_B():    # metade fora da água, braços abertos para o alto, cabelo molhado colado
    s = disc(P(16, 13), 1.8)
    s |= poly([P(14.5, 16), P(17.5, 16), P(18, 23.5), P(14, 23.5)])
    s |= limb(P(14.5, 16.5), P(11.5, 13.5), P(10, 10), r=0.75)
    s |= limb(P(17.5, 16.5), P(20.5, 13.5), P(22, 10), r=0.75)
    s |= poly([P(14, 12), P(18, 12), P(19, 19), P(13, 19)]) - disc(P(16, 13), 0.5)  # cabelo nos ombros
    s |= limb(P(16, 15), P(16, 16.5), r=0.7)
    s |= poly([P(23, 23), P(26, 19.5), P(27, 23), P(29, 22.5), P(27.5, 24)])  # nadadeira saindo atrás
    return s


def iara_C():    # deitada de bruços na margem, apoiada nos cotovelos, cauda curvada para cima
    s = disc(P(9, 19), 1.8)
    s |= poly([P(10, 21), P(19, 21.5), P(19, 24.5), P(10, 24)])
    s |= limb(P(10.5, 22.5), P(8, 24.5), P(6, 24.5), r=0.75)       # cotovelo no chão
    s |= poly([P(9, 17.5), P(12, 17), P(17, 19.5), P(12, 20.5)])  # cabelo escorrendo nas costas
    s |= limb(P(19, 23), P(23, 22), P(25, 18), r=1.1)              # cauda subindo
    s |= poly([P(24, 18.5), P(23, 14.5), P(25.5, 16.5), P(28, 15), P(26.5, 18.5)])
    return s


ROWS = [
    ("gente: apontando", [point_A, point_B, point_C], "chao"),
    ("gente: recuando", [recoil_A, recoil_B, recoil_C], "chao"),
    ("gente: 3º morador", [third_A, third_B, third_C], "chao"),
    ("Saci", [saci_A, saci_B, saci_C], "chao"),
    ("Curupira", [curu_A, curu_B, curu_C], "chao"),
    ("Iara", [iara_A, iara_B, iara_C], "agua"),
]


def cell_bg(kind):
    d = {}
    for y in range(CH):
        for x in range(CW):
            if y < 7:
                c = B.SKY_LO
            elif y < 9:
                c = B.HAZE
            else:
                c = B.OCRE if kind == "chao" else (B.OCRE if y < 24 - (x > 14) * 0 and x > 12 else B.AG1)
            d[(x, y)] = c
    if kind == "agua":
        # margem à direita, água à esquerda e embaixo
        for y in range(9, CH):
            for x in range(CW):
                bank = x > 10 + (CH - y) * 0.15 and y < 27
                d[(x, y)] = B.OCRE if bank else B.AG1
        for x0, y, ln in ((2, 14, 4), (5, 19, 3), (1, 25, 5), (12, 30, 4), (22, 31, 3), (3, 31, 2)):
            for k in range(ln):
                if d.get((x0 + k, y)) == B.AG1:
                    d[(x0 + k, y)] = B.AG2
    return d


def main():
    gap = 2
    W = 3 * (CW + gap) + gap
    H = len(ROWS) * (CH + gap) + gap
    bg, sil, guia = {}, {}, {}
    for r, (name, poses, kind) in enumerate(ROWS):
        for c, fn in enumerate(poses):
            ox, oy = gap + c * (CW + gap), gap + r * (CH + gap)
            for (x, y), col in cell_bg(kind).items():
                bg[(ox + x, oy + y)] = col
            for (x, y) in fn():
                if 0 <= x < CW and 0 <= y < CH:
                    sil[(ox + x, oy + y)] = SIL
            # régua de altura: 22 px (adulto) e 16 px, em pontinhos na borda esquerda
            for k in (GY - 22, GY - 16):
                guia[(ox, oy + k)] = "F2C14E"
    for y in range(H):
        for x in range(W):
            bg.setdefault((x, y), B.STONE0)
    out = HERE.parent / "personagens"
    out.mkdir(exist_ok=True)
    write_ase(out / "tear_thumbnails_ref.aseprite", W, H, ["guia", "fundo", "silhueta"],
              [{"fundo": bg, "silhueta": sil, "guia": guia}], B.PALETTE, hidden=("guia",))
    write_png(out / "tear_thumbnails_ref_x4.png", W, H, {**bg, **sil}, scale=4)
    print("ok", W, H)


if __name__ == "__main__":
    main()
