"""Kit do povoado (Riacho Fundo) para cenas em plano geral: peças por distância, ponto de apoio na base.

Módulos 06, 11, 15 e 16. Cada peça devolve camadas {"sombra": {...}, "base": {...}} em coordenadas relativas ao
PONTO DE APOIO (0, 0) = pixel do meio da base, na linha do chão. Tudo acima do chão tem y < 0.
Nada é reduzido com filtro: as versões meio e longe são redesenhadas a partir das medidas e da receita da v3.
Os valores (cortes de faixa, beirais, barrados, manchas, cachos) são escolhidos à mão, peça por peça.

Rodar daqui: python3 -B kit.py   (escreve uma pasta por peça em ../)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ase import write_ase, write_png  # noqa: E402

KIT = HERE.parent
REF = KIT.parents[2]
GPL = REF / "palettes" / "eras-sertao_b2_ref.gpl"
PALETTE = []
for _l in GPL.read_text().splitlines():
    if _l[:1].isdigit() or _l[:1] == " ":
        r, g, b = map(int, _l.split()[:3])
        PALETTE.append(("%02X%02X%02X" % (r, g, b), _l.split("\t", 1)[1] if "\t" in _l else ""))
ALLOWED = {h for h, _ in PALETTE}

# legenda única de letras -> cor B2
K = {
    "H": "D8B67A", "T": "A8703E", "t": "7E3C28", "k": "4A2226",          # telha
    "C": "DADDD6", "c": "B3ACA2", "g": "7B7880",                         # cal
    "Q": "E0D5B5", "q": "C1B49A",                                        # cal creme (pintada)
    "b": "7C5A3A", "d": "45383E", "o": "B89976", "O": "9E7D52",          # barro / taipa
    "W": "3D261C", "D": "26262F",                                        # madeira escura / vão
    "A": "44609E", "a": "2E3A72",                                        # anil (barrado, porta pintada)
    "G": "86B04F", "M": "3D7A3C", "n": "3B4238", "v": "69705A", "V": "A3A585",  # folha
    "p": "4B4A55", "P": "7B7880",                                        # galho, pedra
    "s": "7C5A3A",                                                       # sombra projetada no chão
    "z": "F2C14E",                                                       # (só guia)
}
for _c in K.values():
    assert _c in ALLOWED, _c


def ascii_piece(rows, px, py):
    """rows de texto; (px, py) = ponto de apoio dentro do desenho. Devolve {(x,y): cor} relativo ao apoio."""
    w = len(rows[0])
    out = {}
    for y, row in enumerate(rows):
        assert len(row) == w, (row, len(row), w)
        for x, ch in enumerate(row):
            if ch != ".":
                out[(x - px, y - py)] = K[ch]
    return out


def rect(d, x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            d[(x, y)] = K[ch]


def poly_fill(pts):
    ys = [p[1] for p in pts]
    out = set()
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(len(pts)):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y + 0.5 - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(int(round(xs[i])), int(round(xs[i + 1]))):
                out.add((x, y))
    return out


def shadow_right(base, dx_max, rows):
    """sombra projetada no chão: a luz vem de cima à esquerda, então a sombra deita para a direita e para trás.
    Paralelogramo de `rows` linhas encostado na base, que encurta para cima, mais 1 linha de contato embaixo."""
    sh = {}
    foot = [x for (x, y) in base if y == 0]
    if not foot:
        return sh
    xl, xr = min(foot), max(foot)
    for k in range(rows + 1):                 # k = linhas acima do chão
        y = -k
        right = max((x for (x, yy) in base if yy == y), default=xr)
        for x in range(right + 1, right + 1 + max(1, dx_max - k // 2)):
            sh[(x + k // 2, y)] = K["s"]
    for x in range(xl + 1, xr + 2):
        sh[(x, 1)] = K["s"]                   # sombra de contato
    return {p: c for p, c in sh.items() if p not in base}


# =====================================================================================================
# CASA DE TAIPA, versões MEIO e LONGE (da v3: telha canal, cal, barrado, porta com folga)
#   v3 (perto): parede 96 x 49, porta 14 x 36, telhado ~37.
#   meio: parede 44 x 22, porta 7 x 16, telhado 12  (boneco de cena ~15-16 px)
#   longe: parede 26 x 12, porta 4 x 8,  telhado 8   (2 tons por material, nada interno)
# =====================================================================================================
def house(spec):
    w, wall, roof, ov = spec["w"], spec["wall"], spec["roof"], spec["over"]
    d = {}
    x0 = -(w // 2)
    x1 = x0 + w - 1
    wt = -wall + 1                        # primeira linha da parede (logo abaixo do beiral)
    cal, cal_sh = spec.get("cal", ("C", "c"))
    # parede
    rect(d, x0, wt, x1, 0, cal)
    rect(d, x1 - spec.get("shade", 1) + 1, wt, x1, 0, cal_sh)
    # sombra do beiral (linha à mão)
    for i, ch in enumerate(spec["eave_sh"]):
        if ch != ".":
            d[(x0 + i, wt)] = K[ch]
    if "eave_sh2" in spec:
        for i, ch in enumerate(spec["eave_sh2"]):
            if ch != ".":
                d[(x0 + i, wt + 1)] = K[ch]
    # barrado: altura por coluna, à mão (dígitos)
    bch = spec.get("barrado", "b")
    for i, hch in enumerate(spec["bar"]):
        for k in range(int(hch)):
            d[(x0 + i, -k)] = K[bch] if x0 + i < x1 - spec.get("shade", 1) + 1 else K["d"]
    for x in range(x0, x1 + 1):
        d[(x, 0)] = K["d"]                 # oclusão no pé da parede
    # remendos/manchas à mão: (x, y_da_base, linhas)
    for (px, py, rows) in spec.get("patches", []):
        for yy, row in enumerate(rows):
            for xx, ch in enumerate(row):
                if ch != ".":
                    d[(x0 + px + xx, py + yy)] = K[ch]
    # porta
    for door in spec["doors"]:
        dx, dw, dh, kind = door
        X0 = x0 + dx
        for y in range(-dh + 1, 1):
            for x in range(X0, X0 + dw):
                if kind == "aberta":
                    ch = "b" if x == X0 else "D"
                elif kind == "anil":
                    ch = "a" if x == X0 + dw // 2 or y == -dh + 1 else "A"
                else:
                    ch = "W" if x == X0 + dw // 2 or y == -dh + 1 else "b"
                d[(x, y)] = K[ch]
        if spec["scale"] == "meio":
            for x in range(X0 - 1, X0 + dw + 1):
                d[(x, -dh)] = K["b"]       # verga
        d[(X0 - 1, 0)] = K["g"]; d[(X0 + dw, 0)] = K["g"]
    # janelas
    for (wx, wy, ww, wh, kind) in spec.get("wins", []):
        X0, Y0 = x0 + wx, wt + wy
        for y in range(Y0, Y0 + wh):
            for x in range(X0, X0 + ww):
                d[(x, y)] = K["W"] if kind != "anil" else K["a"]
        if spec["scale"] == "meio":
            for x in range(X0 - 1, X0 + ww + 1):
                d[(x, Y0 + wh)] = K["o"]   # peitoril
            if kind == "aberta":
                for y in range(Y0, Y0 + wh):
                    d[(X0 + ww, y)] = K["b"]
    # telhado: 2-3 faixas de valor (lição: nada de telha por telha nesta escala)
    rx0, rx1 = x0 - ov, x1 + ov
    ry0 = wt - roof
    for r, (lc, split, rc) in enumerate(spec["roof_rows"]):
        y = ry0 + r
        for x in range(rx0, rx1 + 1):
            d[(x, y)] = K[lc] if x - rx0 < split else K[rc]
    # beiral: linha de baixo, com ponta dentada (string à mão sobre a largura do telhado)
    for i, ch in enumerate(spec["eave"]):
        if ch != ".":
            d[(rx0 + i, wt - 1)] = K[ch]
    # contorno de cima do telhado cede/sobe à mão
    for i, ch in enumerate(spec.get("ridge", "")):
        if ch == "-":
            d.pop((rx0 + i, ry0), None)
        elif ch != ".":
            d[(rx0 + i, ry0 - 1)] = K[ch]
    # marcas no telhado: canal, telha nova, falta, brilho (x relativo ao telhado, y relativo à cumeeira)
    for (mx, my, rows) in spec.get("roof_marks", []):
        for yy, row in enumerate(rows):
            for xx, ch in enumerate(row):
                if ch != ".":
                    d[(rx0 + mx + xx, ry0 + my + yy)] = K[ch]
    # puxada (meia-água) à direita, mais baixa
    if "annex" in spec:
        a = spec["annex"]
        ax0, ax1 = x1 + 1, x1 + a["w"]
        awt = -a["wall"] + 1
        rect(d, ax0, awt, ax1, 0, cal)
        rect(d, ax1, awt, ax1, 0, cal_sh)
        for i, hch in enumerate(a["bar"]):
            for k in range(int(hch)):
                d[(ax0 + i, -k)] = K[bch] if i < a["w"] - 1 else K["d"]
        for x in range(ax0, ax1 + 1):
            d[(x, 0)] = K["d"]; d[(x, awt)] = K["g"]
        for r, (lc, split, rc) in enumerate(a["roof_rows"]):
            for x in range(ax0, ax1 + 2):
                d[(x, awt - len(a["roof_rows"]) + r)] = K[lc] if x - ax0 < split else K[rc]
        for (wx, wy, ww, wh) in a.get("wins", []):
            rect(d, ax0 + wx, awt + wy, ax0 + wx + ww - 1, awt + wy + wh - 1, "W")
    sh = shadow_right(d, spec["sh_dx"], spec["sh_rows"])
    return {"sombra": sh, "base": d}


# ---- MEIO: 3 variações (silhuetas diferentes: telhado mais alto, mais largo, com puxada) ----------
HOUSE_MID = {
    "A": dict(  # porta à esquerda, janela à direita; telha com uma nova e uma faltando
        scale="meio", w=44, wall=22, roof=12, over=2, shade=2,
        roof_rows=[("H", 28, "T"), ("H", 22, "T"), ("T", 34, "t"), ("T", 33, "t"), ("T", 35, "t"),
                   ("T", 31, "t"), ("T", 30, "t"), ("T", 29, "t"), ("T", 26, "t"), ("t", 48, "t"),
                   ("t", 48, "t")],
        eave="kkkkkkkk.kkkkkkkkkkkkkk.kkkkkkkkkkk.kkkkkkkkkk",
        ridge=".....-...........................-..........",
        roof_marks=[(9, 3, ["H", "H", "T"]), (17, 2, ["W", "W"]), (30, 4, ["H", "T"]), (6, 6, ["t", "t"]),
                    (24, 5, ["k", "k", "t"])],
        eave_sh="gggggggggggggggggggggggggggggggggggggggggggg",
        eave_sh2="c.cc..c.ccc...c..cc.c...cc.c...c.cccccccccc",
        bar="33443222334443322233444333222334443322333433",
        doors=[(8, 7, 16, "fechada")], wins=[(29, 5, 6, 5, "aberta")],
        patches=[(20, -12, ["oo.", "obo", ".o."]), (3, -6, [".c", "cc", "c."]), (38, -15, ["oo", "bo"]),
                 (14, -19, ["c", "c", "g", "c"]), (36, -19, ["c", "c", "c"]), (25, -6, ["..c..", ".ccc.", "cc.cc"]),
                 (33, -9, ["g.", ".g", ".g"]), (6, -14, ["C"])],
        sh_dx=6, sh_rows=4,
    ),
    "B": dict(  # mais larga, porta no meio aberta, duas janelas; cal creme e barrado anil (casa pintada)
        scale="meio", w=50, wall=21, roof=11, over=2, shade=2, cal=("Q", "q"), barrado="A",
        roof_rows=[("H", 30, "T"), ("T", 38, "t"), ("T", 37, "t"), ("T", 36, "t"), ("T", 34, "t"),
                   ("T", 33, "t"), ("T", 30, "t"), ("t", 54, "t"), ("t", 54, "t"), ("t", 54, "t")],
        eave="kkkkkk.kkkkkkkkkkkkkk.kkkkkkkkkkkkkkkkk.kkkkkkkkkkkkkk",
        ridge="..........----..........................................",
        roof_marks=[(5, 2, ["H", "T"]), (14, 3, ["H", "H"]), (40, 2, ["k", "t"]), (25, 5, ["t", "t", "t"])],
        eave_sh="gggggggggggggggggggggggggggggggggggggggggggggggggg",
        eave_sh2="q.qq...q..qqq.q...q..q.qq....q.q..qq.q...qqqqqqqq",
        bar="22333222233322223333222233332222333222233332222333",
        doors=[(21, 8, 16, "aberta")], wins=[(6, 5, 6, 5, "fechada"), (37, 5, 6, 5, "anil")],
        patches=[(13, -14, ["oo.", "ooo", ".b."]), (44, -10, ["q.", "qq"]), (17, -18, ["q", "q", "q", "g"]),
                 (46, -18, ["q", "q"]), (32, -5, ["..q.", ".qqq", "qq.q"]), (9, -9, ["g", ".g"])],
        sh_dx=6, sh_rows=4,
    ),
    "C": dict(  # menor, telhado mais alto, porta à direita, com puxada de meia-água à direita
        scale="meio", w=36, wall=23, roof=13, over=2, shade=1,
        roof_rows=[("H", 20, "T"), ("H", 14, "T"), ("T", 28, "t"), ("T", 27, "t"), ("T", 27, "t"),
                   ("T", 25, "t"), ("T", 24, "t"), ("T", 22, "t"), ("T", 21, "t"), ("t", 40, "t"),
                   ("t", 40, "t"), ("t", 40, "t")],
        eave="kkkkkkkkkkk.kkkkkkkkkkkkk.kkkkkkkkkk",
        ridge="...........HH.........................",
        roof_marks=[(4, 4, ["H", "H", "T"]), (12, 6, ["k", "k"]), (19, 3, ["W", "b"]), (26, 5, ["t", "k"])],
        eave_sh="gggggggggggggggggggggggggggggggggggg",
        eave_sh2="cc.c..cc.c...c.cc...c..cc.c.cccccc",
        bar="444333222334443332223344433322233343",
        doors=[(22, 7, 16, "anil")], wins=[(6, 6, 5, 5, "fechada")],
        patches=[(12, -9, ["ooo", "obb", ".oo", "..o"]), (5, -17, ["c.", "cc"]), (9, -20, ["c", "c", "c", "g"]),
                 (30, -20, ["c", "c"]), (15, -6, ["...c", ".ccc", "cc.c"]), (3, -11, ["g", "g", ".g"])],
        annex=dict(w=12, wall=14, bar="222333222233",
                   roof_rows=[("T", 6, "t"), ("T", 4, "t"), ("t", 13, "t"), ("k", 13, "k")],
                   wins=[(4, 4, 3, 3)]),
        sh_dx=6, sh_rows=4,
    ),
}

# ---- LONGE: 3 variações, 2 tons por material, nada interno além de porta/janela -----------------
HOUSE_FAR = {
    "A": dict(scale="longe", w=26, wall=12, roof=8, over=1, shade=1,
              roof_rows=[("H", 17, "T"), ("T", 25, "t"), ("T", 25, "t"), ("T", 25, "t"), ("T", 25, "t"),
                         ("t", 28, "t"), ("t", 28, "t")],
              eave="kkkkkkk.kkkkkkkkkk.kkkkkkkk", ridge="",
              eave_sh="gggggggggggggggggggggggggg", bar="22222111222221112222211222",
              doors=[(5, 4, 8, "fechada")], wins=[(16, 3, 3, 2, "fechada")], sh_dx=3, sh_rows=2),
    "B": dict(scale="longe", w=30, wall=11, roof=7, over=1, shade=1, cal=("Q", "q"), barrado="A",
              roof_rows=[("H", 20, "T"), ("T", 29, "t"), ("T", 29, "t"), ("T", 29, "t"), ("t", 32, "t"),
                         ("t", 32, "t")],
              eave="kkkkkkkkkkk.kkkkkkkkkkkk.kkkkkkk", ridge="",
              eave_sh="gggggggggggggggggggggggggggggg", bar="111222211122211112222111122211",
              doors=[(13, 4, 8, "aberta")], wins=[(4, 3, 3, 2, "fechada"), (22, 3, 3, 2, "fechada")],
              sh_dx=3, sh_rows=2),
    "C": dict(scale="longe", w=20, wall=13, roof=9, over=1, shade=1,
              roof_rows=[("H", 13, "T"), ("T", 20, "t"), ("T", 20, "t"), ("T", 20, "t"), ("T", 20, "t"),
                         ("t", 22, "t"), ("t", 22, "t"), ("t", 22, "t")],
              eave="kkkkk.kkkkkkkkkk.kkkkk", ridge="",
              eave_sh="gggggggggggggggggggg", bar="22211122222111222212",
              doors=[(12, 4, 8, "anil")], wins=[(3, 3, 3, 2, "fechada")],
              annex=dict(w=7, wall=8, bar="1112221", roof_rows=[("T", 4, "t"), ("t", 8, "t"), ("k", 8, "k")]),
              sh_dx=3, sh_rows=2),
}


# ---- HORIZONTE: casinhas no pé da Árvore (escala da coisa gigante); 2 tons, sem barrado desenhado ----------
HOUSE_HZ = {
    "A": ["HHTTTTTTtt", "TTTTTTTTtt", ".gggggggg.", ".CCDCCCCc.", ".CCDCCWCc.", ".OOdOOOOd."],
    "B": ["HHHTTTTTTTtt", "TTTTTTTTTTtt", ".gggggggggg.", ".QWQQDQQWQq.", ".QQQQDQQQQq.", ".OOOOdOOOOd."],
    "C": ["..HTTt..", ".HTTTtt.", "HTTTTttt", ".gggggg.", ".CCCDCc.", ".CCCDCc.", ".OOOdOd."],
}


def house_hz(var):
    rows = HOUSE_HZ[var]
    base = ascii_piece(rows, len(rows[0]) // 2, len(rows) - 1)
    return {"sombra": {(x, 1): K["s"] for x in range(-len(rows[0]) // 2 + 2, len(rows[0]) // 2 + 1)},
            "base": base}


# ---- CAPELA LONGE: frontão com cruz, torre sineira à direita; degraus do frontão irregulares (2-1-2-1-1) ----
CHAPEL_FAR = {
    "A": ["................g...",
          "...............ggg..",
          "................g...",
          "...............HT...",
          "..............HTTt..",
          ".............HTTTtt.",
          ".............Cgggcc.",
          ".............CDDCcc.",
          "......g......CDDCcc.",
          ".....ggg.....CCCCcc.",
          "......g......CCCCcc.",
          ".....CCc.....CCCCcc.",
          "....CCCCc....CCCCcc.",
          "....CCCCc....CCCCcc.",
          "..CCCCCCCCc..CCCCcc.",
          ".CCCCCCCCCCc.CCCCcc.",
          "CCCCCCCCCCCCcCCCCcc.",
          "CCCCCWWCCCCCcCCCCcc.",
          "CCCCCCCCCCCCcCCCCcc.",
          "CCCCWWWWCCCCcCCCCcc.",
          "CCCCWDDWCCCCcCCCCcc.",
          "CCCCWDDWCCCCcCCDCcc.",
          "CCCCWDDWCCCCcCCDCcc.",
          "OOOOWDDWOOOOdOOOOdd."],
}


def chapel_far(var):
    rows = CHAPEL_FAR[var]
    base = ascii_piece(rows, 9, len(rows) - 1)
    sh = {(x, 1): K["s"] for x in range(-8, 12)}
    for k, x0 in enumerate((11, 11, 12)):
        for x in range(x0, x0 + 4 - k):
            sh[(x, -k)] = K["s"]
    return {"sombra": {p_: c for p_, c in sh.items() if p_ not in base}, "base": base}


# =====================================================================================================
# CAPELA (meio-fundo: fica no alto, atrás do largo) e CRUZEIRO (no largo)
#   escala: ~2,2x a altura da casa longe (21 px) -> ~48 px com a cruz
# =====================================================================================================
def chapel(var):
    d = {}
    if var == "A":   # frontão com volutas + torre sineira à direita
        # torre
        rect(d, 9, -33, 16, 0, "C"); rect(d, 15, -33, 16, 0, "c")
        rect(d, 9, -40, 16, -34, "C"); rect(d, 15, -40, 16, -34, "c")
        rect(d, 11, -39, 14, -35, "D")                         # vão do sino
        d[(11, -39)] = K["C"]; d[(14, -39)] = K["C"]            # arco
        rect(d, 12, -38, 13, -36, "T"); d[(12, -38)] = K["H"]   # sino
        for x in range(8, 18):
            d[(x, -41)] = K["c"]; d[(x, -33)] = K["c"]          # cornijas
            d[(x, -32)] = K["g"]
        for p in poly_fill([(8, -41), (18, -41), (13, -47), (12, -47)]):
            d[p] = K["T"] if p[0] < 13 else K["t"]              # coruchéu
        for y in range(-51, -46):
            d[(12, y)] = K["p"]
        d[(11, -49)] = K["p"]; d[(13, -49)] = K["p"]
        # frontão
        rect(d, -12, -24, 8, 0, "C")
        for p in poly_fill([(-12, -24), (-10, -27), (-7, -28), (-5, -31), (-2, -33), (0, -33), (3, -31),
                            (5, -28), (8, -26), (9, -24)]):
            d[p] = K["C"]
        for x in range(-13, 10):
            d[(x, -24)] = K["c"]
        for x in range(-12, 9):
            d[(x, -23)] = K["g"]
        rect(d, -1, -40, -1, -33, "p"); rect(d, -3, -38, 1, -38, "p")     # cruz do frontão
        for p in [(-2, -30), (-1, -30), (0, -30), (-2, -29), (0, -29), (-2, -28), (-1, -28), (0, -28)]:
            d[p] = K["g"]
        d[(-1, -29)] = K["D"]                                    # óculo
        # porta em arco e janelas
        rect(d, -5, -14, 2, 0, "b"); rect(d, -2, -14, -1, 0, "W")
        for x in range(-4, 2):
            d[(x, -15)] = K["b"]
        for x in range(-3, 1):
            d[(x, -16)] = K["b"]
        for x in range(-6, 4):
            if (x, -15) not in d or d[(x, -15)] == K["C"]:
                pass
        rect(d, -10, -19, -9, -16, "D"); rect(d, 5, -19, 6, -16, "D")
        bar = "3344332223344433222334443332233"
        for i, h in enumerate(bar):
            x = -12 + i
            for k in range(int(h)):
                if d.get((x, -k)) in (K["C"], K["c"]):
                    d[(x, -k)] = K["A"] if x < 15 else K["a"]
        for x in range(-12, 17):
            d[(x, 0)] = K["d"] if d.get((x, 0)) != K["W"] else K["W"]
        # desgaste: reboco caído na torre, mancha no frontão
        for p in [(10, -12), (11, -12), (10, -11), (11, -11), (12, -11), (11, -10)]:
            d[p] = K["o"]
        d[(11, -11)] = K["b"]
        for p in [(-9, -6), (-9, -7), (-8, -6), (-10, -6), (-9, -8)]:
            d[p] = K["c"]
    else:            # B: sem torre; sineira na empena e sacristia baixa à esquerda
        # sacristia
        rect(d, -20, -12, -11, 0, "C"); rect(d, -20, -12, -11, -12, "g")
        for r, split in enumerate((7, 5, 4)):
            for x in range(-21, -10):
                d[(x, -15 + r)] = K["T"] if x + 21 < split else K["t"]
        for x in range(-21, -10):
            d[(x, -13)] = K["k"] if x % 5 else K["t"]
        rect(d, -17, -8, -16, -6, "D")
        # frontão
        rect(d, -11, -26, 10, 0, "C"); rect(d, 10, -26, 10, 0, "c")
        for p in poly_fill([(-11, -26), (-9, -28), (-6, -29), (-4, -32), (-1, -34), (1, -34), (4, -32),
                            (6, -29), (9, -28), (11, -26)]):
            d[p] = K["C"]
        for x in range(-12, 12):
            d[(x, -26)] = K["c"]
        for x in range(-11, 11):
            d[(x, -25)] = K["g"]
        # sineira de empena (arco com sino no alto do frontão)
        rect(d, -3, -42, 3, -34, "C"); rect(d, 3, -42, 3, -34, "c")
        rect(d, -1, -40, 1, -36, "D"); d[(-1, -40)] = K["C"]; d[(1, -40)] = K["C"]
        rect(d, 0, -39, 0, -37, "T"); d[(0, -39)] = K["H"]
        for x in range(-4, 5):
            d[(x, -43)] = K["c"]
        rect(d, 0, -48, 0, -44, "p"); rect(d, -1, -46, 1, -46, "p")
        # óculo, porta, janelas
        for p in [(-1, -30), (0, -30), (1, -30), (-1, -29), (1, -29), (-1, -28), (0, -28), (1, -28)]:
            d[p] = K["g"]
        d[(0, -29)] = K["D"]
        rect(d, -3, -15, 4, 0, "b"); rect(d, 0, -15, 1, 0, "W")
        for x in range(-2, 4):
            d[(x, -16)] = K["b"]
        rect(d, -8, -20, -7, -17, "D"); rect(d, 7, -20, 8, -17, "D")
        bar = "222333222223333222223332222333222"
        for i, h in enumerate(bar):
            x = -20 + i
            for k in range(int(h)):
                if d.get((x, -k)) in (K["C"], K["c"]):
                    d[(x, -k)] = K["b"] if x < 10 else K["d"]
        for x in range(-20, 11):
            if d.get((x, 0)) != K["W"]:
                d[(x, 0)] = K["d"]
        for p in [(6, -9), (7, -9), (6, -8), (7, -8), (8, -8), (7, -7)]:
            d[p] = K["o"]
        d[(7, -8)] = K["b"]
    sh = shadow_right(d, 5, 3)
    return {"sombra": sh, "base": d}


CRUZEIRO = {
    "A": [  # madeira escura em pedestal caiado de 2 degraus
        "....bW....",
        "....bW....",
        "bbbbbWbbbW",
        "WWWWWWWWWW",
        "....bW....",
        "....bW....",
        "....bW....",
        "....bW....",
        "....bW....",
        "....bW....",
        "...CCCc...",
        "..CCCCCc..",
        ".CCCCCCCc.",
        ".ggggggggg",
    ],
    "B": [  # cruz caiada mais alta, base de pedra solta
        "....Cc....",
        "....Cc....",
        "....Cc....",
        ".CCCCCCCc.",
        ".ccccccccc",
        "....Cc....",
        "....Cc....",
        "....Cc....",
        "....Cc....",
        "....Cc....",
        "....Cc....",
        "..PPPPpp..",
        ".PPpPPPpp.",
        "PPPPpPPPpp",
    ],
}


def cruzeiro(var):
    rows = CRUZEIRO[var]
    base = ascii_piece(rows, 5, len(rows) - 1)
    return {"sombra": shadow_right(base, 2, 3), "base": base}


# =====================================================================================================
# CERCA DE VARA (meio): módulo de 16 px; varas fincadas tortas, 2 travessas amarradas
# =====================================================================================================
FENCE = {
    "A": [  # reta
        ".o.......o.....o.",
        ".o..o....o..o..o.",
        ".o..o..o.o..o..o.",
        "bbbbbbbbbbbbbbbbb",
        ".o..o..o.o..o..o.",
        ".o..o..o.o..o..o.",
        "bbbbbbbbbbbbbbbbb",
        ".o..o..o.o..o..o.",
        ".W..W..W.W..W..W.",
    ],
    "B": [  # reta velha: uma vara caída em diagonal e a travessa de cima quebrada
        "..o......o.......",
        "..o..o...o...o...",
        "..o..o...o...o.o.",
        "bbbbbbbbbb.....bb",
        "..o..o...o.o.o.o.",
        "..o..o...o..oo.o.",
        "bbbbbbbbbbbbbbbbb",
        "..o..o...o...o.o.",
        "..W..W...W...W.W.",
    ],
    "C": [  # porteira: moldura com diagonal
        ".o..............o",
        ".obbbbbbbbbbbbbbo",
        ".oo..........o.o.",
        ".o.o.......o...o.",
        ".obbbbbbbbbbbbbbo",
        ".o...o...o.....o.",
        ".o.....oo......o.",
        ".obbbbbbbbbbbbbbo",
        ".W.............W.",
    ],
}


# longe: 5 px de altura (quintais atrás das casas longe, largo da capela)
FENCE_FAR = {
    "A": ["W..W...W..W..W", "bbbbbbbbbbbbbb", "o..o...o..o..o", "bbbbbbbbbbbbbb", "W..W...W..W..W"],
    "B": ["W......W....W.", "bbbbb..WbbbbW.", "o..o.o.o..o.bb", "bbb.bbbbb..bbW", "W..W..WW..W..W"],
    "C": ["W.........W...", "WbbbbbbbbbW...", "W.b.....o.W..o", "Wbbbbbbbbbbbbb", "W.........W..W"],
}


def fence_far(var):
    rows = FENCE_FAR[var]
    base = ascii_piece(rows, len(rows[0]) // 2, len(rows) - 1)
    sh = {(x + 1, 1): K["s"] for (x, y) in base if y == 0}
    return {"sombra": {p: c for p, c in sh.items() if p not in base}, "base": base}


def fence(var):
    base = ascii_piece(FENCE[var], 8, 8)
    # sombra fina: 1 px à direita do pé de cada vara e um risco ralo da travessa de baixo no chão
    sh = {(x + 1, 0): K["s"] for (x, y) in base if y == 0}
    for x in range(-7, 9, 3):
        sh[(x + 2, 1)] = K["s"]; sh[(x + 3, 1)] = K["s"]
    return {"sombra": {p: c for p, c in sh.items() if p not in base}, "base": base}


# =====================================================================================================
# MOITA COM GALHOS (meio) e moita longe
# =====================================================================================================
BUSH = {
    "A": ["....P......p..", "...P..P...p...", ".P.P.P...pp.p.", "..PPVV.vv.pp..", ".PVVVvvvvvnp..",
          "..VVvvvvvnnnp.", ".VVvvvPvvnnn..", "..vvvvpvvnnnn.", "...vnnpnnnnn..", "....nnpnnn....",
          "......pp......"],
    "B": ["..p.....P.......", "...p..P.P...p...", ".p.pVVPVV..p.p..", "..vVVVVvvvvpp...",
          ".vVVvvvvvvvnnnp.", "vVvvvvpvvvnnnnn.", ".vvvnnpvnnnnnnn.", "..nnnnpnnnnn....",
          "....p..pp......."],
    "C": ["..P....p....", "...P..p..p..", ".P..Pp..p...", "..P.Pp.p..p.", "...PPppp.p..", ".V..Ppp.pv..",
          "VVv.Pp.vvn..", ".vvvPpvvnn..", "..nnppnnn...", "....pp......"],
    "longe": [".P.p.", "vVvn.", ".vnn."],
}


def bush(var):
    rows = BUSH[var]
    w = len(rows[0])
    base = ascii_piece(rows, w // 2, len(rows) - 1)
    sh = {(x, 1): K["s"] for x in range(-w // 2 + 2, w // 2 + 2)} if var != "longe" else {}
    return {"sombra": {p: c for p, c in sh.items() if p not in base}, "base": base}


# =====================================================================================================
# JUAZEIRO (meio e longe): copa densa e verde (o juazeiro não perde a folha na seca), tronco curto e torto
# =====================================================================================================
JUA = {
    "A": dict(cachos=[(-6, -16, 5), (0, -19, 6), (7, -17, 5), (-10, -11, 4), (-3, -12, 6), (5, -11, 5),
                      (11, -12, 3)],
              trunk=[[(0, 0), (-1, -4), (0, -7)], [(0, -7), (-4, -9)], [(0, -7), (4, -9)], [(1, 0), (2, -3)]],
              notch=[(-12, -9), (-7, -7), (3, -6), (13, -11), (-1, -25), (9, -21)],
              trunk_rows=["....pW...", "....pW...", "...pW....", "...pW....", "..ppW.W..", "...pWpW..",
                          "...ppW...", "..pppWW.."], trunk_px=4,
              sh=(-6, 15, 3)),
    "B": dict(cachos=[(-4, -14, 5), (2, -17, 5), (8, -14, 4), (-8, -10, 3), (1, -10, 5), (10, -9, 3)],
              trunk=[[(-2, 0), (-1, -3), (1, -6)], [(1, -6), (-3, -8)], [(1, -6), (6, -8)],
                     [(-1, 0), (-3, -2)]],
              notch=[(-9, -7), (5, -5), (11, -7), (-2, -21), (12, -13)],
              trunk_rows=[".....pW.", "....pW..", "....pW..", "...pW...", "...pW...", ".p.pW...",
                          "..ppW...", ".pppWW.."], trunk_px=4,
              sh=(-4, 14, 3)),
}


def _line(a, b):
    (x0, y0), (x1, y1) = a, b
    pts = []
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        pts.append((round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)))
    return pts


def juazeiro(var):
    if var == "longe":
        rows = ["...vMMv.....", "..MGGMMMn...", ".MGGMMMMnn..", "MGMMMMMnnnn.", ".MMMMnnnnn..", "..nn.pn.n...",
                ".....p......", ".....p......"]
        base = ascii_piece(rows, 5, len(rows) - 1)
        return {"sombra": {(x, 0): K["s"] for x in range(-2, 7) if (x, 0) not in base}, "base": base}
    s = JUA[var]
    d = {}
    # tronco e galhos (aparecem por baixo da copa)
    # tronco desenhado à mão linha por linha (luz à esquerda p, sombra à direita W), degraus de 2 em 2
    d.update(ascii_piece(s["trunk_rows"], s["trunk_px"], len(s["trunk_rows"]) - 1))
    crown = {}
    for (cx, cy, r) in s["cachos"]:
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 * 1.25 <= r * r + 0.5:
                    t = (x - cx) + (y - cy)            # luz de cima à esquerda, por cacho
                    ch = "G" if t < -r * 0.6 else ("n" if t > r * 0.55 else "M")
                    old = crown.get((x, y))
                    # o cacho de cima (o que vem antes) manda na luz; o de baixo só pinta onde não há folha
                    if old is None or (ch == "G" and old != "G" and y < cy):
                        crown[(x, y)] = ch
    lowest = max(y for _, y in crown)
    for (x, y), ch in list(crown.items()):
        if y >= lowest - 2:
            crown[(x, y)] = "n"                       # barriga da copa no escuro
    for p in s["notch"]:
        crown.pop(p, None)
    for p, ch in crown.items():
        d[p] = K[ch]
    x0, x1, h = s["sh"]
    sh = {}
    for y in range(0, h):
        for x in range(x0 + y * 2, x1 + y):
            sh[(x, y - 1 if y else 0)] = K["s"]
    return {"sombra": {p: c for p, c in sh.items() if p not in d}, "base": d}


# =====================================================================================================
# saída: uma pasta por peça, um quadro por variação, ponto de apoio no mesmo pixel em todos
# =====================================================================================================
def bbox(pieces):
    xs, ys = [], []
    for pc in pieces:
        for lay in pc.values():
            for x, y in lay:
                xs.append(x); ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)


def export(folder, name, variants, pad=3):
    """variants: lista de (nome, peça). Escreve .aseprite (1 quadro por variação), folha .png e prévia x8."""
    out = KIT / folder
    out.mkdir(exist_ok=True)
    pcs = [p for _, p in variants]
    x0, y0, x1, y1 = bbox(pcs)
    W = x1 - x0 + 1 + 2 * pad
    H = y1 - y0 + 1 + 2 * pad
    ox, oy = -x0 + pad, -y0 + pad                     # posição do apoio no quadro
    frames = []
    for vname, pc in variants:
        fr = {"guia": {(ox, oy + 1): K["z"], (ox - 1, oy + 1): K["z"], (ox + 1, oy + 1): K["z"]}}
        for lay, px in pc.items():
            fr[lay] = {(x + ox, y + oy): c for (x, y), c in px.items()}
        frames.append(fr)
    for fr in frames:
        for lay, px in fr.items():
            bad = {c for c in px.values() if c not in ALLOWED}
            assert not bad, (name, lay, bad)
    tags = [(vn, i, i) for i, (vn, _) in enumerate(variants)]
    write_ase(out / f"{name}.aseprite", W, H, ["guia", "sombra", "base"], frames, PALETTE, hidden=("guia",),
              tags=tags, dur=1000)
    # folha lado a lado, fundo transparente (tamanho real) e prévia x8 sobre o chão ocre com o apoio marcado
    sheet, prev = {}, {}
    for i, fr in enumerate(frames):
        dx = i * W
        for lay in ("sombra", "base"):
            for (x, y), c in fr[lay].items():
                sheet[(x + dx, y)] = c
        for y in range(H):
            for x in range(W):
                prev[(x + dx, y)] = "9E7D52" if y > oy else "B3ACA2"
        prev.update({(x + dx, y): c for (x, y), c in fr["sombra"].items()})
        prev.update({(x + dx, y): c for (x, y), c in fr["base"].items()})
        prev[(ox + dx, oy + 1)] = "F04CA8"
    write_png(out / f"{name}.png", W * len(frames), H, sheet)
    write_png(out / f"{name}_preview_x8.png", W * len(frames), H, prev, scale=8)
    return W, H, (ox, oy)


PIECES = {}


def build_all():
    info = {}
    hm = [(f"meio_{k}", house(v)) for k, v in HOUSE_MID.items()]
    hf = [(f"longe_{k}", house(v)) for k, v in HOUSE_FAR.items()]
    info["casa meio"] = export("casa_taipa", "env_riacho_fundo_house_taipa_mid_ref", hm)
    info["casa longe"] = export("casa_taipa", "env_riacho_fundo_house_taipa_far_ref", hf)
    info["capela"] = export("capela", "env_riacho_fundo_chapel_ref", [("A", chapel("A")), ("B", chapel("B"))])
    info["cruzeiro"] = export("capela", "env_riacho_fundo_cross_ref",
                              [("A", cruzeiro("A")), ("B", cruzeiro("B"))])
    info["cerca"] = export("cerca_vara", "env_riacho_fundo_fence_stick_ref",
                           [(k, fence(k)) for k in FENCE])
    info["moita"] = export("moita", "env_riacho_fundo_bush_ref", [(k, bush(k)) for k in BUSH])
    info["juazeiro"] = export("juazeiro", "env_riacho_fundo_juazeiro_ref",
                              [("A", juazeiro("A")), ("B", juazeiro("B")), ("longe", juazeiro("longe"))])
    info["casa horizonte"] = export("casa_taipa", "env_riacho_fundo_house_taipa_horizon_ref",
                                    [(k, house_hz(k)) for k in HOUSE_HZ])
    info["cerca longe"] = export("cerca_vara", "env_riacho_fundo_fence_stick_far_ref",
                                 [(k, fence_far(k)) for k in FENCE_FAR])
    info["capela longe"] = export("capela", "env_riacho_fundo_chapel_far_ref", [("A", chapel_far("A"))])
    for k, v in info.items():
        print(k, "quadro %dx%d, apoio %s" % (v[0], v[1], v[2]))


def get(kind, var):
    """para as cenas: devolve a peça (camadas relativas ao apoio)."""
    return {
        "casa_meio": lambda v: house(HOUSE_MID[v]), "casa_longe": lambda v: house(HOUSE_FAR[v]),
        "capela": chapel, "capela_longe": chapel_far, "casa_horizonte": house_hz, "cruzeiro": cruzeiro, "cerca": fence, "cerca_longe": fence_far, "moita": bush, "juazeiro": juazeiro,
    }[kind](var)


if __name__ == "__main__":
    build_all()
