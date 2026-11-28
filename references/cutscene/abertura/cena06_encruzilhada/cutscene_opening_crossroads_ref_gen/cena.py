"""Cena 06 v4, passo 3: dupla escolhida (Homem 2 + Agripino 3).

1. Dupla em x2 com cores de base e borda de luz (só do lado da lua: cima/esquerda).
2. Mesma dupla reconstruída na escala da cena (x0,5) a partir do esqueleto e dos volumes
   (não é redução de imagem), 8 quadros com a capa mexendo, e a sombra projetada.
Depois disso, o retoque é feito à mão no Aseprite.
Uso: python3 -I cena.py <pasta_de_saida>
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import figuras as F  # noqa: E402

# cores (paleta B2)
H_BASE, H_DOBRA, H_LUZ, H_LUZ2 = "#1A1515", "#0E2236", "#78C2B8", "#2E7F8E"
A_BASE, A_SOMBRA, A_LUZ, A_CONT = "#392A31", "#221A25", "#B3ACA2", "#1A1515"
BENGALA, BENGALA_LUZ = "#7B7880", "#B3ACA2"
A_LUZ_CENA = "#8E8388"
SOMBRA_CHAO = "#1A1515"

DX = 26          # Agripino à direita do homem (x2)
CAPA = [0, 1, 2, 2, 1, 0, -1, -1]   # vento na barra de trás da capa, por quadro (x2/2 = px de cena)


def escalar(forma, k, dx=0, dy=0):
    tipo, *a = forma
    P = lambda p: (p[0] * k + dx, p[1] * k + dy)  # noqa: E731
    if tipo == "poligono":
        return (tipo, [P(p) for p in a[0]])
    if tipo == "capsula":
        return (tipo, P(a[0]), P(a[1]), max(a[2] * k, .55), max(a[3] * k, .55))
    if tipo == "elipse":
        c = P((a[0], a[1]))
        return (tipo, c[0], c[1], max(a[2] * k, .8), max(a[3] * k, .8), a[4])
    if tipo == "disco":
        c = P((a[0], a[1]))
        return (tipo, c[0], c[1], max(a[2] * k, .7))
    raise ValueError(tipo)


def dupla(vento=0):
    a = F.agripino(3)
    o, ca = a["p"]["ombro_t"], a["p"]["cabeca"]
    mao = (o[0] + DX + 1, o[1] - 6)
    d = F.POSES_H[2]
    orig = (dict(d["P"]), list(d["tras"]), list(d["frente"]))
    # ajuste da dupla: ombros mais baixos que a cabeça (cabeça e chapéu acima da linha dos ombros),
    # o pescoço dobra só um pouco (pedido do Sidinei) e o braço sai da capa na altura do peito
    d["P"].update(pescoco=(60, 30), ombro_t=(46, 40), ombro_f=(60, 44))
    t = d["tras"]
    d["tras"] = [(t[0][0] - vento * 2, t[0][1]), (t[1][0] - vento, t[1][1]), t[2], (47, 36)]
    d["frente"] = [(62, 38)] + d["frente"][1:]
    h = F.homem(2, mao=mao, cabeca=(71, 31))
    d["P"], d["tras"], d["frente"] = orig
    return h, a, mao


def raster(fig, k, dx, w, h, cor):
    c = F.Camada(w, h)
    for f in fig["volumes"]:
        tipo, *args = escalar(f, k, dx)
        getattr(c, tipo)(*args, cor)
    return c


def borda_luz(cam, cor, cor_baixa, ate_y, bloqueio=None, lado_ate=10 ** 6):
    """1 px de luz nas bordas viradas para cima/esquerda; não fecha o contorno."""
    out = {}
    for (x, y) in cam.px:
        livre = lambda p: p not in cam.px and (bloqueio is None or p not in bloqueio)  # noqa: E731
        if livre((x, y - 1)) or (livre((x - 1, y)) and y < lado_ate):
            # só se o lado de baixo/direita estiver ocupado (evita fechar pontas)
            out[(x, y)] = cor if y < ate_y else cor_baixa
    return out


def sombra_projetada(cams, chao, k=1.15, m=.2):
    s = F.Camada(200, 100)
    for cam in cams:
        for (x, y) in cam.px:
            hgt = chao - y
            if hgt < 0:
                continue
            sx, sy = x + hgt * k, chao + hgt * m
            s.put(round(sx), round(sy), SOMBRA_CHAO)
            s.put(round(sx) + 1, round(sy), SOMBRA_CHAO)
    return s


def principal(saida):
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    # ---------------- x2 com detalhe e borda de luz
    h, a, mao = dupla()
    W2 = 176
    hs = raster(h, 1, 0, W2, F.H, H_BASE)
    F.limpar(hs)
    as_ = raster(a, 1, DX, W2, F.H, A_BASE)
    x2 = F.Camada(W2, F.H)
    # vão de 1 px entre os dois, fora do ponto de contato
    for (x, y) in list(hs.px):
        if any((x + i, y + j) in as_.px for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) and math.dist((x, y), mao) > 5:
            del hs.px[(x, y)]
    x2.colar(hs)
    # Agripino: sombra própria no lado de baixo/direita
    for (x, y) in as_.px:
        x2.put(x, y, A_SOMBRA if ((x + 1, y) not in as_.px or (x + 1, y + 1) not in as_.px) else A_BASE)
    for p, c in borda_luz(hs, H_LUZ, H_LUZ2, 90, as_.px).items():
        x2.put(*p, c)
    for p, c in borda_luz(as_, A_LUZ, A_LUZ, 200, hs.px, lado_ate=78).items():
        x2.put(*p, c)
    mao_c = F.Camada(W2, F.H)
    mao_c.elipse(mao[0] + 1, mao[1] + 1, 3.4, 2.4, 20, H_BASE)
    x2.colar(mao_c)
    F.salvar_png(x2, saida / "dupla_x2.png", fundo=F.FUNDO, escala=4)

    # ---------------- escala da cena: 8 quadros
    W1, H1 = 96, 80          # caixa da dupla na cena
    for q, v in enumerate(CAPA, 1):
        h, a, mao = dupla(v)
        hs = raster(h, .5, 0, W1, H1, H_BASE)
        as_ = raster(a, .5, DX * .5, W1, H1, A_BASE)
        chao = round(F.CHAO * .5)
        for (x, y) in list(hs.px):
            if any((x + i, y + j) in as_.px for i, j in ((1, 0), (0, 1))) and math.dist((x, y), (mao[0] * .5, mao[1] * .5)) > 3:
                del hs.px[(x, y)]
        F.limpar(hs)
        homem = F.Camada(W1, H1)
        homem.colar(hs)
        # dobras da capa (estilo v1): 2 curvas que descem do ombro e abrem até a barra, longe da borda
        for t, y0 in ((.35, 56), (.62, 64)):
            curva = F.bezier([(47 + 4 * t, y0), (40 + 8 * t, 90), (34 + 14 * t - v, 115), (30 + 18 * t - v * 2, 134)], 40)
            for (cx, cy) in curva:
                p = (round(cx * .5), round(cy * .5))
                viz = [(p[0] + i, p[1] + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
                if all(z in hs.px for z in viz):
                    homem.put(*p, H_DOBRA)
        for p, c in borda_luz(hs, H_LUZ, H_LUZ2, 45, as_.px).items():
            homem.put(*p, c)
        # na cena o Agripino é escuro (contraluz) e se separa do homem pelo vão e pela luz do alto
        agr = F.Camada(W1, H1)
        for (x, y) in as_.px:
            agr.put(x, y, A_CONT if (x + 1, y) not in as_.px else A_SOMBRA)
        for p, c in borda_luz(as_, A_LUZ_CENA, A_LUZ_CENA, 200, hs.px, lado_ate=0).items():
            agr.put(*p, c)
        # bengala de 1 px em pedra média, da mão ao chão
        m, b = a["p"]["mao_f"], a["p"]["bengala"]
        bx0, by0, bx1, by1 = (m[0] + 1 + DX) * .5, (m[1] - 2) * .5, (b[0] + DX) * .5, b[1] * .5
        n = int(abs(by1 - by0)) + 1
        for i in range(n + 1):
            t = i / n
            agr.put(round(bx0 + (bx1 - bx0) * t), round(by0 + (by1 - by0) * t), BENGALA)
        mao_c = F.Camada(W1, H1)
        mx, my = round(mao[0] * .5), round(mao[1] * .5)
        for p in ((mx, my), (mx + 1, my), (mx, my + 1), (mx + 1, my + 1), (mx - 1, my + 1)):
            mao_c.put(*p, H_BASE)
        F.salvar_png(homem, saida / f"homem_q{q}.png")
        F.salvar_png(agr, saida / f"agripino_q{q}.png")
        F.salvar_png(mao_c, saida / f"mao_q{q}.png")
        sh = sombra_projetada([hs, as_], chao)
        F.salvar_png(sh, saida / f"sombra_q{q}.png")
    print("chao (y local) =", chao)


if __name__ == "__main__":
    principal(sys.argv[1])
