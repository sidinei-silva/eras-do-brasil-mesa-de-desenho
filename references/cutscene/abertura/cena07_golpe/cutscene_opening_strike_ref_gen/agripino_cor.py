"""Pinta o Agripino (pose 4) a partir dos volumes, em qualquer escala: x2 para o estudo de cor e x0,9 para a cena.
Não é redução de imagem: cada escala rasteriza os volumes de novo e pinta pixel a pixel pelas regras abaixo.

- Cada parte tem a sua cor de material (base e sombra). A sombra fica do lado de baixo/direita da parte
  (as duas luzes vêm da esquerda: a ferida, e do alto: o nublado).
- Onde uma parte passa na frente de outra, a de trás escurece 1 tom junto da borda (oclusão).
- Contorno #1A1515 em volta, menos nas bordas viradas para a ferida: ali vai a contraluz magenta
  (mais forte perto da ferida; some longe dela). Nunca fecha o contorno.
- O alto do chapéu e dos ombros pega o nublado, fraco e frio.
"""
import math
import poses_v3 as FG

INK = "1A1515"
MAT = {  # parte: (base, sombra, luz do nublado no alto ou None)
    "perna_t": ("221A25", INK, None), "sapato_t": ("2E1519", INK, None),
    "braco_t": ("221A25", INK, None), "mao_t": ("5A3426", "2A1814", None),
    "paleto": ("392A31", "221A25", "45383E"),
    "perna_f": ("26262F", INK, None), "sapato_f": ("2E1519", INK, None),
    "rosto": ("2A1814", INK, None), "chapeu": ("221A25", INK, "45383E"),
    "ferro": ("4B4A55", "26262F", "7B7880"),
    "braco_f": ("392A31", "221A25", "45383E"), "mao_f": ("8C5236", "5A3426", None),
}
DARK = {"392A31": "221A25", "221A25": INK, "26262F": INK, "2E1519": INK, "5A3426": "2A1814", "2A1814": INK,
        "4B4A55": "26262F", INK: INK, "45383E": "392A31", "7B7880": "4B4A55"}


def render(pose, light, transform, k, hot=True, vento=0, w=320, h=180, rim_hot=56, rim_mid=85, rim_far=120):
    """transform(p) -> (x, y) em px; k = escala dos raios. Devolve camadas {nome: {(x,y): cor}} e a máscara."""
    parts = FG.partes(pose, vento=vento)
    owner = {}
    order = {}
    for i, (nome, shapes) in enumerate(parts):
        c = FG.Camada(w, h)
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
        order[nome] = i
    # limpeza da união: tira pixel solto, tapa buraco de 1 px
    u = FG.Camada(w, h)
    for p in owner:
        u.put(*p, 1)
    FG.limpar(u)
    owner = {p: owner.get(p) or next((owner[q] for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1),
                                                           (p[0], p[1] - 1)) if q in owner), "paleto")
             for p in u.px}
    d = max(1, round(k))                       # espessura das faixas (1 px na cena, 2 px no x2)
    base, sombra, luz, contra = {}, {}, {}, {}
    for (x, y), nome in owner.items():
        b, s, top = MAT[nome]
        base[(x, y)] = b
        same = lambda q: owner.get(q) == nome  # noqa: E731
        if any(not same((x + i, y)) for i in range(1, d + 1)) or any(not same((x, y + i)) for i in range(1, d + 1)):
            sombra[(x, y)] = s
        # oclusão: parte de trás junto de uma da frente
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            o = owner.get(q)
            if o and o != nome and order[o] > order[nome]:
                sombra[(x, y)] = DARK[s]
        if top and (x, y - 1) not in owner:
            luz[(x, y)] = top
    # contorno e contraluz
    lx, ly = light
    for (x, y), nome in owner.items():
        nb = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        if all(q in owner for q in nb) and not nome.startswith("mao"):
            continue
        dx, dy = lx - x, ly - y
        dist = max(math.hypot(dx, dy), 0.5)
        ux, uy = dx / dist, dy / dist
        free = lambda q: q not in owner or (nome.startswith("mao") and owner[q] == "ferro")  # noqa: E731
        open_ = [q for q in nb if free(q) and (q[0] - x) * ux + (q[1] - y) * uy > 0.3]
        toward = open_[0] if open_ else None
        if toward and dist < rim_far:
            c1 = ("F04CA8" if hot else "9C2470") if dist < rim_hot else ("9C2470" if dist < rim_mid else "3A1030")
            if nome.startswith("mao"):
                c1 = "F04CA8"                  # as mãos no ferro: o ponto de maior contraste, em todos os quadros
            contra[(x, y)] = c1
            if d > 1:                          # no x2, a contraluz tem 2 px: o de dentro um tom abaixo
                inner = (2 * x - toward[0], 2 * y - toward[1])
                if inner in owner:
                    contra.setdefault(inner, {"F04CA8": "9C2470", "9C2470": "3A1030", "3A1030": "3A1030"}[c1])
        elif not all(q in owner for q in nb):
            sombra[(x, y)] = INK
    # contraluz só nas bordas viradas para a ferida: chapéu, rosto, braços, mãos, peito e a perna da frente.
    # Nada nas costas, na aba de trás do paletó nem na perna de trás.
    P = FG.POSES[pose]["P"]
    pc, qd = transform(P["pescoco"]), transform(P["quadril"])
    side_light = (qd[0] - pc[0]) * (ly - pc[1]) - (qd[1] - pc[1]) * (lx - pc[0])
    ok_parts = {"chapeu", "rosto", "braco_f", "braco_t", "mao_f", "mao_t", "perna_f", "sapato_f", "ferro"}
    for (x, y) in list(contra):
        nome = owner[(x, y)]
        if nome == "paleto":
            side = (qd[0] - pc[0]) * (y - pc[1]) - (qd[1] - pc[1]) * (x - pc[0])
            keep = side * side_light > 0 and y < qd[1]
        else:
            keep = nome in ok_parts
        if not keep:
            del contra[(x, y)]
            nb = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            if not all(q in owner for q in nb):
                sombra[(x, y)] = INK
    for p in list(luz):
        if p in contra:
            del luz[p]
    # o ferro: barra escura e grossa; só a ponta que entra na fenda pega a luz (nada de linha acesa inteira)
    tx, ty = transform(FG.POSES[pose]["tip"])
    for (x, y), nome in owner.items():
        if nome != "ferro":
            continue
        for L in (sombra, luz, contra):
            L.pop((x, y), None)
        dt = math.hypot(x + .5 - tx, y + .5 - ty)
        if dt < 2.6 * k:
            base[(x, y)] = "F04CA8" if hot else "9C2470"
        elif dt < 4.6 * k:
            base[(x, y)] = "9C2470" if hot else "3A1030"
        elif owner.get((x, y - 1)) != "ferro":
            base[(x, y)] = "45383E"            # o nublado no alto da barra, fraco
        elif owner.get((x, y + 1)) != "ferro":
            base[(x, y)] = INK
        else:
            base[(x, y)] = "26262F"
    return dict(silhueta={p: INK for p in owner}, base=base, sombra=sombra, luz=luz, contraluz=contra), owner


def flat(layers):
    out = {}
    for n in ("base", "sombra", "luz", "contraluz"):
        out.update(layers[n])
    return out
