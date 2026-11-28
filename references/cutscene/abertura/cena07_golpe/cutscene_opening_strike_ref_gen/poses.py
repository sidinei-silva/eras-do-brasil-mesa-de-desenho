"""Cena 07 (o golpe): Agripino cravando o ferro, em quadro separado x2 (módulos 12, 13 e 14).

Reusa o rasterizador da cena 06 (Camada, bezier, chapeu, limpar). Cada pose: linha de ação -> esqueleto (pontos)
-> volumes -> silhueta. As poses são montadas olhando para a direita e espelhadas no fim: na cena ele está à
direita da Árvore, olhando para a esquerda, para a fenda.
Uso: python3 -B poses.py   (escreve em ../personagens/)
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "cena06_encruzilhada" / "cutscene_opening_crossroads_ref_gen"))
import figuras as F06  # noqa: E402
from ase import write_ase, write_png  # noqa: E402

Camada, bezier, chapeu, limpar = F06.Camada, F06.bezier, F06.chapeu, F06.limpar

W, H, CHAO = 176, 144, 138
TINTA = "#1A1515"
FUNDO = "#4B4A55"          # céu nublado
TRONCO = "#392A31"
FENDA = "#F04CA8"
GESTO, OSSO, VOLUME = "#C9402E", "#F2C14E", "#6E92BE"
TRUNK_X = 150              # face do tronco (em x2, antes do espelho)
CLEFT = (150, 60, 96)      # x, y de cima, y de baixo da fenda

OSSOS = [("cabeca", "pescoco"), ("pescoco", "costas"), ("costas", "quadril"), ("pescoco", "ombro"),
         ("quadril", "joelho_t"), ("joelho_t", "pe_t"), ("quadril", "joelho_f"), ("joelho_f", "pe_f"),
         ("ombro", "cotovelo_f"), ("cotovelo_f", "mao_f"), ("ombro", "cotovelo_t"), ("cotovelo_t", "mao_t"),
         ("barra_a", "barra_b")]

POSES = {
    # 1: estocada: perna de trás esticada, tronco na diagonal, ferro na altura do peito
    1: dict(P=dict(cabeca=(92, 64), pescoco=(84, 70), costas=(72, 80), quadril=(62, 97), ombro=(84, 74),
                   joelho_t=(50, 117), pe_t=(38, 137), joelho_f=(84, 112), pe_f=(88, 137),
                   cotovelo_f=(98, 80), mao_f=(110, 84), cotovelo_t=(94, 84), mao_t=(102, 86),
                   barra_a=(94, 88), barra_b=(156, 76)),
            gesto=[(38, 137), (56, 106), (76, 78), (96, 62)], tilt=12, chao_f=CHAO),
    # 2: de cima para baixo: braços no alto, o ferro desce na fenda
    2: dict(P=dict(cabeca=(90, 62), pescoco=(82, 68), costas=(70, 78), quadril=(64, 98), ombro=(82, 72),
                   joelho_t=(54, 118), pe_t=(46, 137), joelho_f=(88, 114), pe_f=(94, 137),
                   cotovelo_f=(98, 58), mao_f=(112, 44), cotovelo_t=(94, 60), mao_t=(106, 48),
                   barra_a=(102, 38), barra_b=(156, 82)),
            gesto=[(46, 137), (60, 100), (80, 70), (110, 42)], tilt=6, chao_f=CHAO),
    # 3: aríete baixo: corpo quase deitado, cabeça entre os braços, ferro na altura do quadril
    3: dict(P=dict(cabeca=(96, 80), pescoco=(86, 82), costas=(72, 88), quadril=(58, 104), ombro=(86, 86),
                   joelho_t=(44, 120), pe_t=(28, 137), joelho_f=(84, 116), pe_f=(86, 137),
                   cotovelo_f=(100, 94), mao_f=(112, 98), cotovelo_t=(96, 98), mao_t=(104, 100),
                   barra_a=(94, 102), barra_b=(156, 90)),
            gesto=[(28, 137), (50, 112), (76, 88), (100, 78)], tilt=20, chao_f=CHAO),
    # 4: pé da frente na raiz, calcanhar de trás no ar, ferro sobe para a fenda
    4: dict(P=dict(cabeca=(94, 60), pescoco=(86, 67), costas=(74, 78), quadril=(64, 96), ombro=(86, 71),
                   joelho_t=(52, 116), pe_t=(40, 136), joelho_f=(90, 104), pe_f=(98, 125),
                   cotovelo_f=(100, 74), mao_f=(112, 74), cotovelo_t=(96, 78), mao_t=(104, 77),
                   barra_a=(96, 80), barra_b=(156, 64)),
            gesto=[(40, 136), (60, 104), (80, 74), (98, 58)], tilt=10, chao_f=126),
}


def agripino(v, vento=0, barra_b=None):
    """Mesmo velho da cena 06: magro, corcunda no alto, chapéu de abas, paletó comprido. Cabeça r=7 (x2)."""
    d = POSES[v]
    P = d["P"]
    vol = []
    q, cs, pc, o = P["quadril"], P["costas"], P["pescoco"], P["ombro"]
    # pernas finas com joelho; pé curto (calcanhar e ponta)
    for lado in ("t", "f"):
        pe = P["pe_" + lado]
        vol += [("capsula", q, P["joelho_" + lado], 3.4, 2.5), ("capsula", P["joelho_" + lado], pe, 2.5, 1.9)]
        if lado == "t" and v == 4:          # na ponta do pé
            vol.append(("poligono", [(pe[0] - 1, pe[1] - 3), (pe[0] + 5, pe[1] - 1), (pe[0] + 6, pe[1] + 2), (pe[0] + 1, pe[1] + 2)]))
        else:
            vol.append(("poligono", [(pe[0] - 3, pe[1] - 3), (pe[0] + 4, pe[1] - 2), (pe[0] + 6, pe[1] + 1), (pe[0] - 3, pe[1] + 1)]))
    # tronco: coluna em arco com a corcunda no alto
    vol += [("capsula", pc, cs, 5.5, 6.5), ("capsula", cs, q, 6.5, 6.0),
            ("elipse", (pc[0] + cs[0]) / 2 - 2, (pc[1] + cs[1]) / 2 - 2, 7, 5.5,
             math.degrees(math.atan2(pc[1] - cs[1], pc[0] - cs[0])))]
    # aba do paletó: cai do quadril até o joelho, solta para trás (é ela que balança)
    ax, ay = q[0] - 7 - vento * 2, q[1] + 18
    vol.append(("poligono", [(q[0] - 6, q[1] - 6), (q[0] + 7, q[1] - 2), (q[0] + 6 - vento, q[1] + 12),
                             (ax + 2, ay), (ax - 2, ay - 2), (q[0] - 8 - vento, q[1] + 4)]))
    # braços esticados: ombro -> cotovelo -> mão; as duas mãos no ferro
    for lado in ("t", "f"):
        vol += [("capsula", o, P["cotovelo_" + lado], 3.2, 2.6), ("capsula", P["cotovelo_" + lado], P["mao_" + lado], 2.6, 2.1),
                ("elipse", P["mao_" + lado][0], P["mao_" + lado][1], 2.8, 2.4, 0)]
    # pescoço magro e cabeça
    cx, cy = P["cabeca"]
    vol += [("capsula", pc, (cx, cy), 2.4, 3), ("elipse", cx, cy, 6.2, 7, -10)]
    vol += chapeu(cx + 1, cy - 6, 15, d["tilt"], copa_w=6, copa_h=8)
    # o ferro: barra reta de 2-3 px, ponta afinando (entra na fenda)
    a, b = P["barra_a"], barra_b or P["barra_b"]
    barra = [("capsula", a, b, 1.4, 1.0)]
    return dict(p=P, gesto=d["gesto"], ossos=OSSOS, volumes=vol + barra, corpo=vol, barra=barra, r_cabeca=7)


def partes(v, vento=0, barra_b=None):
    """Os mesmos volumes de agripino(), separados por material e na ordem de desenho (de trás para a frente),
    para pintar com cor: perna/braço de trás, paletó, perna da frente, cabeça, chapéu, ferro, braço da frente."""
    d = POSES[v]
    P = d["P"]
    q, cs, pc, o = P["quadril"], P["costas"], P["pescoco"], P["ombro"]
    out = []

    def perna(lado):
        pe = P["pe_" + lado]
        sh = [("capsula", q, P["joelho_" + lado], 3.4, 2.5), ("capsula", P["joelho_" + lado], pe, 2.5, 1.9)]
        if lado == "t" and v == 4:
            sapato = [("poligono", [(pe[0] - 1, pe[1] - 3), (pe[0] + 5, pe[1] - 1), (pe[0] + 6, pe[1] + 2), (pe[0] + 1, pe[1] + 2)])]
        else:
            sapato = [("poligono", [(pe[0] - 3, pe[1] - 3), (pe[0] + 4, pe[1] - 2), (pe[0] + 6, pe[1] + 1), (pe[0] - 3, pe[1] + 1)])]
        return sh, sapato

    def braco(lado):
        m = P["mao_" + lado]
        return ([("capsula", o, P["cotovelo_" + lado], 3.2, 2.6), ("capsula", P["cotovelo_" + lado], m, 2.6, 2.1)],
                [("elipse", m[0], m[1], 3.4, 2.9, 0)])

    lt, st = perna("t")
    out += [("perna_t", lt), ("sapato_t", st)]
    bt, mt = braco("t")
    out += [("braco_t", bt), ("mao_t", mt)]
    ax, ay = q[0] - 7 - vento * 2, q[1] + 18
    paleto = [("capsula", pc, cs, 5.5, 6.5), ("capsula", cs, q, 6.5, 6.0),
              ("elipse", (pc[0] + cs[0]) / 2 - 2, (pc[1] + cs[1]) / 2 - 2, 7, 5.5,
               math.degrees(math.atan2(pc[1] - cs[1], pc[0] - cs[0]))),
              ("poligono", [(q[0] - 6, q[1] - 6), (q[0] + 7, q[1] - 2), (q[0] + 6 - vento, q[1] + 12),
                            (ax + 2, ay), (ax - 2, ay - 2), (q[0] - 8 - vento, q[1] + 4)])]
    out.append(("paleto", paleto))
    lf, sf = perna("f")
    out += [("perna_f", lf), ("sapato_f", sf)]
    cx, cy = P["cabeca"]
    out += [("rosto", [("capsula", pc, (cx, cy), 2.4, 3), ("elipse", cx, cy, 6.2, 7, -10)]),
            ("chapeu", chapeu(cx + 1, cy - 6, 15, d["tilt"], copa_w=6, copa_h=8)),
            ("ferro", [("capsula", P["barra_a"], barra_b or P["barra_b"], 1.4, 1.0)])]
    bf, mf = braco("f")
    out += [("braco_f", bf), ("mao_f", mf)]
    return out


def bengala():
    """Bengala caída no chão, atrás do pé de trás, com o castão curvo."""
    c = Camada(W, H)
    c.capsula((6, CHAO - 1), (30, CHAO - 2), .9, .9, TINTA)
    c.capsula((30, CHAO - 2), (33, CHAO - 5), .9, .9, TINTA)
    return c


def tronco_ref(v):
    c = Camada(W, H)
    for y in range(0, CHAO + 2):
        for x in range(TRUNK_X - (2 if y > 110 else 0) - max(0, (y - 120) // 3), W):
            c.put(x, y, TRONCO)
    if v == 4:                               # raiz onde o pé da frente pisa
        c.poligono([(90, 126), (TRUNK_X, 112), (TRUNK_X, CHAO + 1), (86, CHAO + 1), (84, 130)], TRONCO)
    x, y0, y1 = CLEFT
    for y in range(y0, y1):
        c.put(x + 2 + (1 if (y // 5) % 2 else 0), y, FENDA)
    return c


def espelho(cam):
    m = Camada(cam.w, cam.h)
    for (x, y), c in cam.px.items():
        m.put(cam.w - 1 - x, y, c)
    return m


def desenhar(fig):
    g, e, vo, s = Camada(), Camada(), Camada(), Camada()
    g.w = e.w = vo.w = s.w = W
    g.curva(fig["gesto"], GESTO)
    P = fig["p"]
    for a, b in fig["ossos"]:
        e.linha(P[a], P[b], OSSO)
    for p in P.values():
        e.put(round(p[0]), round(p[1]), GESTO)
    cx, cy = P["cabeca"]
    for i in range(48):
        t = i / 48 * 2 * math.pi
        e.put(round(cx + math.cos(t) * 7), round(cy + math.sin(t) * 7), OSSO)
    for y in range(round(P["pescoco"][1]), CHAO + 1, 2):      # linha de gravidade
        e.put(round(P["pescoco"][0]), y, VOLUME)
    for tipo, *args in fig["volumes"]:
        getattr(vo, tipo)(*args, VOLUME)
        getattr(s, tipo)(*args, TINTA)
    limpar(s)
    return dict(gesto=g, esqueleto=e, volumes=vo, silhueta=s)


def hexpx(cam, dx=0):
    return {(x + dx, y): c.lstrip("#").upper() for (x, y), c in cam.px.items()}


def main():
    out = HERE.parent / "personagens"
    out.mkdir(exist_ok=True)
    layers = {n: {} for n in ("fundo", "tronco_ref", "gesto", "esqueleto", "volumes", "silhueta")}
    for i in range(1, 5):
        cams = desenhar(agripino(i))
        cams["silhueta"].colar(bengala())
        cams = {k: espelho(c) for k, c in cams.items()}
        tr = espelho(tronco_ref(i))
        dx = (i - 1) * W
        layers["tronco_ref"].update(hexpx(tr, dx))
        for k, c in cams.items():
            layers[k].update(hexpx(c, dx))
    WW = 4 * W
    for x in range(WW):
        for y in range(H):
            layers["fundo"][(x, y)] = FUNDO[1:]
    # folha de thumbnails: fundo + tronco + silhueta (cor única)
    folha = {}
    for k in ("fundo", "tronco_ref", "silhueta"):
        folha.update(layers[k])
    write_png(out / "strike_thumbnails_ref_x4.png", WW, H, folha, scale=4)
    proc = dict(layers["fundo"])
    for k in ("tronco_ref", "volumes", "esqueleto", "gesto"):
        proc.update(layers[k])
    write_png(out / "strike_process_ref_x3.png", WW, H, proc, scale=3)
    pal = [(c, "") for c in sorted({c for L in layers.values() for c in L.values()})]
    names = ["fundo", "tronco_ref", "volumes", "silhueta", "esqueleto", "gesto"]
    write_ase(out / "strike_agripino_poses_ref.aseprite", WW, H, names, [layers], pal, hidden=())
    print("ok", out)


if __name__ == "__main__":
    main()
