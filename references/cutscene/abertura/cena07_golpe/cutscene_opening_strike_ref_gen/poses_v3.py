"""Cena 07 v3: o golpe a partir do Agripino APROVADO da cena 06 (mesmos volumes de figuras.agripino: chapéu de
aba 15 e copa 6x8, cabeça r=7, paletó comprido com a corcunda e a barra no joelho, pernas e braços com a mesma
grossura). Só a pose muda: dois braços no ferro, sem bengala. ~6,5 cabeças em pé.

As poses são montadas olhando para a direita (como na cena 06) e espelhadas na cena.
Uso: python3 -B poses_v3.py   (escreve a folha de 3 silhuetas em ../personagens/)
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "cena06_encruzilhada" / "cutscene_opening_crossroads_ref_gen"))
import figuras as F06  # noqa: E402  (cena 06)
from ase import write_ase, write_png  # noqa: E402

Camada, bezier, chapeu, limpar = F06.Camada, F06.bezier, F06.chapeu, F06.limpar

BAR_R = (1.7, 1.4)        # ferro grosso: ~3 px na cena (x0,9), ponta um pouco mais fina

# A: estocada de corpo inteiro: perna de trás reta empurrando o chão, tronco a 45°, braços esticados, ferro sobe
# B: ferro na altura do quadril, mão de trás na ponta do ferro contra o quadril, corpo baixo como quem empurra um poste
# C: o peso cai de cima: mãos no alto, cotovelos dobrados, ferro desce na fenda; pé de trás na ponta, empurrando
POSES = {
    "A": dict(P=dict(cabeca=(87, 69), pescoco=(78, 73), ombro_t=(70, 72), ombro_f=(77, 76), costas=(62, 85),
                     quadril=(52, 100), joelho_t=(39, 119), pe_t=(27, 136), joelho_f=(74, 106), pe_f=(84, 128),
                     cotovelo_t=(88, 83), mao_t=(97, 86), cotovelo_f=(92, 80), mao_f=(106, 82)),
              butt=(88, 90), tip=(150, 58), tilt=14, toes=False),
    "B": dict(P=dict(cabeca=(89, 78), pescoco=(79, 81), ombro_t=(71, 80), ombro_f=(78, 84), costas=(62, 91),
                     quadril=(50, 104), joelho_t=(36, 120), pe_t=(22, 136), joelho_f=(73, 110), pe_f=(84, 128),
                     cotovelo_t=(66, 96), mao_t=(66, 104), cotovelo_f=(92, 92), mao_f=(102, 96)),
              butt=(58, 106), tip=(152, 86), tilt=20, toes=False),
    "C": dict(P=dict(cabeca=(88, 64), pescoco=(79, 69), ombro_t=(71, 68), ombro_f=(78, 72), costas=(64, 82),
                     quadril=(54, 98), joelho_t=(42, 116), pe_t=(31, 134), joelho_f=(79, 107), pe_f=(86, 128),
                     cotovelo_t=(92, 82), mao_t=(102, 73), cotovelo_f=(98, 79), mao_f=(112, 76)),
              butt=(94, 69), tip=(152, 94), tilt=10, toes=True),
}


def partes(v, vento=0):
    """Volumes da cena 06 separados por material, na ordem de desenho (de trás para a frente)."""
    d = POSES[v]
    P = d["P"]
    q, cs, pc = P["quadril"], P["costas"], P["pescoco"]
    o_t, o_f = P["ombro_t"], P["ombro_f"]

    def perna(lado):
        pe = P["pe_" + lado]
        sh = [("capsula", q, P["joelho_" + lado], 3.4, 2.5), ("capsula", P["joelho_" + lado], pe, 2.5, 1.9)]
        if lado == "t" and d["toes"]:     # na ponta do pé, o calcanhar no ar
            sap = [("poligono", [(pe[0] - 1, pe[1] - 3), (pe[0] + 5, pe[1] - 1), (pe[0] + 6, pe[1] + 2), (pe[0] + 1, pe[1] + 2)])]
        else:                             # pé chapado, empurrando o chão
            sap = [("poligono", [(pe[0] - 3, pe[1] - 3), (pe[0] + 4, pe[1] - 2), (pe[0] + 6, pe[1] + 1), (pe[0] - 3, pe[1] + 1)])]
        return sh, sap

    def braco(lado):
        m = P["mao_" + lado]
        o = o_f if lado == "f" else o_t
        return ([("capsula", o, P["cotovelo_" + lado], 3.4, 2.7), ("capsula", P["cotovelo_" + lado], m, 2.7, 2.1)],
                [("elipse", m[0], m[1] + .5, 3.0, 2.6, 0)])

    # paletó da cena 06 (mesma largura: ~15 px na barra, corcunda no alto das costas), montado ao longo da coluna
    # inclinada: as costas seguem a coluna por trás com a corcunda nos ombros; o peito, por dentro. A aba cai do
    # quadril pela gravidade (vertical), até o joelho, com a fenda atrás; o vento mexe nela.
    def off(p, a_, n):                    # ponto deslocado n px para trás (n>0) ou para a frente (n<0) da coluna
        dx, dy = a_[0] - p[0], a_[1] - p[1]
        L = math.hypot(dx, dy) or 1
        return (p[0] - dy / L * n, p[1] + dx / L * n)
    back = bezier([off(pc, q, 3), off(o_t, q, 8.5), off(cs, q, 9), off(q, pc, -7)], 16)
    chest = bezier([off(q, pc, 8), off(cs, q, -6.5), off(o_f, q, -5), off(pc, q, -2)], 12)
    tronco = [("poligono", back + chest)]
    barra = q[1] + 19
    aba = [("poligono", [(q[0] - 7, q[1] - 4), (q[0] + 8, q[1] - 2), (q[0] + 9 - vento, barra),
                         (q[0] + 2 - vento, barra + 1), (q[0] - 1 - vento, barra - 2), (q[0] - 3 - vento * 2, barra + 1),
                         (q[0] - 7 - vento * 2, barra)])]
    paleto = tronco + aba

    out = []
    lt, st = perna("t")
    out += [("perna_t", lt), ("sapato_t", st)]
    bt, mt = braco("t")
    out += [("braco_t", bt), ("mao_t", mt)]
    out.append(("paleto", paleto))
    lf, sf = perna("f")
    out += [("perna_f", lf), ("sapato_f", sf)]
    cx, cy = P["cabeca"]
    out += [("rosto", [("capsula", pc, (cx, cy), 2.4, 3), ("elipse", cx, cy, 6.2, 7, -10)]),
            ("chapeu", chapeu(cx + 1, cy - 6, 15, d["tilt"], copa_w=6, copa_h=8)),
            ("ferro", [("capsula", d["butt"], d["tip"], BAR_R[0], BAR_R[1])])]
    bf, mf = braco("f")
    out += [("braco_f", bf), ("mao_f", mf)]
    return out


def raster(v, transform, k, w, h, vento=0):
    """{(x,y): parte}, rasterizado de novo na escala k (não é redução de imagem)."""
    owner = {}
    for nome, shapes in partes(v, vento):
        c = Camada(w, h)
        for tipo, *a in shapes:
            if tipo == "poligono":
                c.poligono([transform(p) for p in a[0]], 1)
            elif tipo == "capsula":
                c.capsula(transform(a[0]), transform(a[1]), max(a[2] * k, .6), max(a[3] * k, .6), 1)
            elif tipo == "elipse":
                cx, cy = transform((a[0], a[1]))
                c.elipse(cx, cy, max(a[2] * k, .8), max(a[3] * k, .8), -a[4], 1)
        for p in c.px:
            owner[p] = nome
    u = Camada(w, h)
    for p in owner:
        u.put(*p, 1)
    limpar(u)
    return {p: owner.get(p) or next((owner[q] for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1),
                                                         (p[0], p[1] - 1)) if q in owner), "paleto") for p in u.px}


# ---- folha de 3 miniaturas (só a mancha), x2 da cena ----------------------------------------------------
K2 = 1.8
CW, CH = 270, 210
FUNDO, TRONCO, RAIZ, CHAO_C, FENDA, TINTA = "4B4A55", "392A31", "5C3F35", "45383E", "F04CA8", "1A1515"


def main():
    out = HERE.parent / "personagens"
    sheet = {}
    for i, v in enumerate("ABC"):
        ox = i * CW

        def T(p, ox=ox):
            return (ox - 24 + (176 - p[0]) * K2, -40 + p[1] * K2)
        tip = T(POSES[v]["tip"])
        ground = round(T((0, 136))[1]) + 2
        for x in range(ox, ox + CW):
            for y in range(CH):
                sheet[(x, y)] = CHAO_C if y > ground else FUNDO
        edge = round(tip[0]) + 6                       # face do tronco logo à direita da ponta do ferro
        for y in range(CH):
            for x in range(ox, min(ox + CW, edge + (max(0, y - 160) // 2))):
                sheet[(x, y)] = TRONCO
        for y in range(round(tip[1]) - 3, round(tip[1]) + 4):     # onde o ferro entra
            sheet[(round(tip[0]) + 1, y)] = FENDA
        root = Camada(ox + CW, CH)                     # raiz onde pisa o pé da frente
        pf = T(POSES[v]["P"]["pe_f"])
        root.capsula((edge - 4, ground - 14), (pf[0] + 26, ground - 2), 9, 4, 1)
        for p in root.px:
            if p[0] >= ox and p[1] <= ground + 1:
                sheet[p] = RAIZ
        for p in raster(v, T, K2, ox + CW, CH):
            if ox <= p[0] < ox + CW:
                sheet[p] = TINTA
    W = 3 * CW
    write_png(out / "strike_v3_thumbnails_ref_x2.png", W, CH, sheet, scale=2)
    write_ase(out / "strike_v3_thumbnails_ref.aseprite", W, CH, ["silhuetas"], [{"silhuetas": sheet}],
              [(c, "") for c in sorted(set(sheet.values()))], hidden=())
    print("ok")


if __name__ == "__main__":
    main()
