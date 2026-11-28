"""Cena 06 v4: personagens em quadro separado, escala x2 (módulos 12, 13 e 14).

Cada pose é: linha de ação -> esqueleto (lista de pontos) -> volumes -> silhueta.
Gera PNGs por camada (gesto, esqueleto, volumes, silhueta) e a folha de thumbnails.
Sem dependências: rasterizador e escritor de PNG em Python puro.
Uso: python3 -I figuras.py <pasta_de_saida>
"""
import math
import struct
import sys
import zlib
from pathlib import Path

# Paleta B2 (só cores dela)
TINTA = "#1A1515"      # silhueta
FUNDO = "#2E3A72"      # azul da cena (anil sombra, cor dos morros)
CEU = "#1F1C3E"
GESTO = "#C9402E"
OSSO = "#F2C14E"
VOLUME = "#6E92BE"

W, H = 128, 144        # quadro de cada figura em x2
CHAO = 138


def hx(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


# ---------------------------------------------------------------- raster
class Camada:
    def __init__(self, w=W, h=H):
        self.w, self.h = w, h
        self.px = {}

    def put(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[(x, y)] = c

    def disco(self, cx, cy, r, c):
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(cx - r - 1), int(cx + r + 2)):
                if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r:
                    self.put(x, y, c)

    def elipse(self, cx, cy, rx, ry, ang, c):
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        R = max(rx, ry) + 1
        for y in range(int(cy - R), int(cy + R + 1)):
            for x in range(int(cx - R), int(cx + R + 1)):
                dx, dy = x + .5 - cx, y + .5 - cy
                u = dx * ca + dy * sa
                v = -dx * sa + dy * ca
                if (u / rx) ** 2 + (v / ry) ** 2 <= 1:
                    self.put(x, y, c)

    def capsula(self, p, q, r1, r2, c):
        n = max(2, int(math.dist(p, q) * 2))
        for i in range(n + 1):
            t = i / n
            self.disco(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t,
                       r1 + (r2 - r1) * t, c)

    def poligono(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            yc = y + .5
            xs = []
            for i in range(len(pts)):
                (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
                if (y1 <= yc < y2) or (y2 <= yc < y1):
                    xs.append(x1 + (yc - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(int(math.ceil(a - .5)), int(math.floor(b - .5)) + 1):
                    self.put(x, y, c)

    def linha(self, p, q, c):
        x0, y0, x1, y1 = round(p[0]), round(p[1]), round(q[0]), round(q[1])
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        e = dx + dy
        while True:
            self.put(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * e
            if e2 >= dy:
                e += dy
                x0 += sx
            if e2 <= dx:
                e += dx
                y0 += sy

    def curva(self, pts, c):
        b = bezier(pts, 40)
        for p, q in zip(b, b[1:]):
            self.linha(p, q, c)

    def colar(self, outra, dx=0, dy=0):
        for (x, y), c in outra.px.items():
            self.put(x + dx, y + dy, c)


def bezier(ctrl, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        p = list(ctrl)
        while len(p) > 1:
            p = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(p, p[1:])]
        out.append(p[0])
    return out


def limpar(cam):
    """Tira pixel solto (menos de 2 vizinhos de 4) e tapa buraco de 1 px."""
    for _ in range(2):
        tira = [k for k in cam.px if sum((k[0] + a, k[1] + b) in cam.px
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) < 2]
        for k in tira:
            del cam.px[k]
    c = next(iter(cam.px.values()))
    for y in range(cam.h):
        for x in range(cam.w):
            if (x, y) not in cam.px and sum((x + a, y + b) in cam.px
                    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 3:
                cam.px[(x, y)] = c


# ---------------------------------------------------------------- png
def salvar_png(cam, caminho, fundo=None, escala=1):
    w, h = cam.w * escala, cam.h * escala
    bg = hx(fundo) if fundo else (0, 0, 0, 0)
    linhas = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            c = cam.px.get((x // escala, y // escala))
            row += bytes(hx(c) if c else bg)
        linhas.append(bytes(row))
    raw = zlib.compress(b"".join(linhas), 9)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    Path(caminho).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                              + chunk(b"IDAT", raw) + chunk(b"IEND", b""))


# ---------------------------------------------------------------- figura genérica
def desenhar(fig):
    """fig: dict com gesto (bezier), ossos (pontos), volumes (formas), extras.
    Devolve as 4 camadas do processo."""
    g, e, v, s = Camada(), Camada(), Camada(), Camada()
    g.curva(fig["gesto"], GESTO)
    P = fig["p"]
    for a, b in fig["ossos"]:
        e.linha(P[a], P[b], OSSO)
    for k, p in P.items():
        e.put(round(p[0]), round(p[1]), GESTO)
    cx, cy = P["cabeca"]
    for i in range(48):
        a = i / 48 * 2 * math.pi
        e.put(round(cx + math.cos(a) * fig["r_cabeca"]), round(cy + math.sin(a) * fig["r_cabeca"]), OSSO)
    # linha de gravidade: vertical do pescoço até o chão
    for y in range(round(P["pescoco"][1]), CHAO + 1, 2):
        e.put(round(P["pescoco"][0]), y, VOLUME)
    for forma in fig["volumes"]:
        tipo, *args = forma
        getattr(v, tipo)(*args, VOLUME)
        getattr(s, tipo)(*args, TINTA)
    for forma in fig.get("so_silhueta", []):
        tipo, *args = forma
        getattr(s, tipo)(*args, TINTA)
    limpar(s)
    return {"gesto": g, "esqueleto": e, "volumes": v, "silhueta": s}


def chapeu(cx, cy, meia_aba, tilt, copa_w=8, copa_h=9):
    """Chapéu de abas largas centrado na testa (cx, cy). tilt em graus (positivo: frente desce).
    A aba é uma faixa curva de 3 px que cai nas pontas; a copa tem o vinco no alto."""
    t = math.radians(tilt)

    def rot(pts):
        return [(cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)) for x, y in pts]
    hw = meia_aba
    cima = bezier([(-hw, 1.5), (-hw * .5, -1.5), (hw * .5, -1.5), (hw, 1.5)], 14)
    baixo = bezier([(hw - .5, 5), (hw * .5, 2.6), (-hw * .5, 2.6), (-hw + .5, 5)], 14)
    copa = [(-copa_w, .5), (-copa_w + 1, -copa_h + 2), (-copa_w + 3, -copa_h), (-1, -copa_h + 1.5),
            (copa_w - 3, -copa_h), (copa_w - 1, -copa_h + 2), (copa_w, .5)]
    return [("poligono", rot(cima + baixo)), ("poligono", rot(copa))]


# ---------------------------------------------------------------- Agripino
OSSOS = [("cabeca", "pescoco"), ("pescoco", "ombro_t"), ("pescoco", "ombro_f"), ("pescoco", "costas"),
         ("costas", "quadril"), ("quadril", "joelho_t"), ("joelho_t", "pe_t"), ("quadril", "joelho_f"),
         ("joelho_f", "pe_f"), ("ombro_f", "cotovelo_f"), ("cotovelo_f", "mao_f"),
         ("ombro_t", "cotovelo_t"), ("cotovelo_t", "mao_t")]

POSES_A = {
    # 1: curva em C, bengala à frente, mão de trás nas costas
    1: (dict(cabeca=(72, 66), pescoco=(64, 64), ombro_t=(54, 62), ombro_f=(61, 66), costas=(48, 72),
             quadril=(50, 96), joelho_t=(48, 116), joelho_f=(60, 114), pe_t=(44, 136), pe_f=(58, 136),
             cotovelo_f=(70, 80), mao_f=(80, 96), cotovelo_t=(44, 84), mao_t=(48, 92), bengala=(86, 137)),
        [(44, 136), (44, 90), (50, 56), (78, 68)], 10),
    # 2: muito curvado, as duas mãos na bengala, cabeça abaixo dos ombros
    2: (dict(cabeca=(76, 72), pescoco=(66, 68), ombro_t=(54, 62), ombro_f=(62, 68), costas=(47, 70),
             quadril=(48, 96), joelho_t=(47, 116), joelho_f=(58, 115), pe_t=(43, 136), pe_f=(56, 136),
             cotovelo_f=(70, 86), mao_f=(78, 98), cotovelo_t=(64, 88), mao_t=(77, 104), bengala=(81, 137)),
        [(43, 136), (40, 86), (52, 52), (84, 76)], 14),
    # 3: escutando: cabeça vira e sobe um pouco, braço livre caído
    3: (dict(cabeca=(66, 61), pescoco=(61, 66), ombro_t=(53, 64), ombro_f=(60, 67), costas=(48, 76),
             quadril=(51, 97), joelho_t=(48, 117), joelho_f=(60, 115), pe_t=(45, 136), pe_f=(60, 136),
             cotovelo_f=(70, 82), mao_f=(79, 97), cotovelo_t=(50, 84), mao_t=(53, 100), bengala=(85, 137)),
        [(45, 136), (45, 92), (50, 60), (62, 52)], -5),
    # 4: encolhido de medo: ombros sobem, corpo recua, bengala longe
    4: (dict(cabeca=(70, 68), pescoco=(63, 64), ombro_t=(53, 59), ombro_f=(60, 62), costas=(47, 72),
             quadril=(55, 96), joelho_t=(52, 116), joelho_f=(66, 114), pe_t=(48, 136), pe_f=(68, 136),
             cotovelo_f=(72, 78), mao_f=(88, 92), cotovelo_t=(58, 76), mao_t=(64, 80), bengala=(95, 137)),
        [(68, 136), (54, 96), (48, 58), (76, 72)], 12),
}


def agripino(v):
    """Velho, magro, coronel. Olha para a direita. Cabeça r=7 (14 px em x2): ~6,3 cabeças em pé."""
    P, gesto, tilt = POSES_A[v]
    P = dict(P)
    cx, cy = P["cabeca"]
    vol = []
    # pernas finas com joelho dobrado; pé curto apontando para a frente (calcanhar e ponta)
    for lado in ("t", "f"):
        pe = P["pe_" + lado]
        vol += [("capsula", P["quadril"], P["joelho_" + lado], 3.4, 2.5),
                ("capsula", P["joelho_" + lado], pe, 2.5, 1.9),
                ("poligono", [(pe[0] - 3, pe[1] - 3), (pe[0] + 4, pe[1] - 2), (pe[0] + 6, pe[1] + 1), (pe[0] - 3, pe[1] + 1)])]
    # paletó comprido: costas arredondadas (corcunda no alto), barra no joelho com fenda atrás
    o_t, cs, q, pc = P["ombro_t"], P["costas"], P["quadril"], P["pescoco"]
    barra = q[1] + 19
    costas = bezier([(pc[0] - 2, pc[1] - 5), (o_t[0] - 6, o_t[1] - 9), (cs[0] - 9, cs[1] - 2), (cs[0] - 5, cs[1] + 14)], 14)
    costas += bezier([(cs[0] - 5, cs[1] + 15), (q[0] - 5, q[1] - 2), (q[0] - 6, barra - 6), (q[0] - 6, barra)], 8)[1:]
    frente = bezier([(q[0] + 9, barra), (q[0] + 9, q[1] - 6), (P["ombro_f"][0] + 5, P["ombro_f"][1] + 12), (pc[0] + 2, pc[1] + 1)], 12)
    vol.append(("poligono", costas + [(q[0] - 3, barra + 1), (q[0] - 1, barra - 2), (q[0] + 2, barra + 1)] + frente))
    # braços: ombro -> cotovelo -> mão (bloco de 2x2 a 3x4 em x1)
    for lado in ("f", "t"):
        vol += [("capsula", P["ombro_" + lado], P["cotovelo_" + lado], 3.4, 2.7),
                ("capsula", P["cotovelo_" + lado], P["mao_" + lado], 2.7, 2.1),
                ("elipse", P["mao_" + lado][0], P["mao_" + lado][1] + .5, 2.8, 2.4, 0)]
    # pescoço magro e cabeça; nada sai do rosto
    vol += [("capsula", pc, P["cabeca"], 2.4, 3), ("elipse", cx, cy, 6.2, 7, -10)]
    # bengala de 2 px com castão curvo
    m, b = P["mao_f"], P["bengala"]
    vol += [("capsula", (m[0] + 1, m[1] - 3), b, 1.0, 1.0), ("capsula", (m[0] - 3, m[1] - 4), (m[0] + 1, m[1] - 4), 1.1, 1.1)]
    vol += chapeu(cx + 1, cy - 6, 15, tilt, copa_w=6, copa_h=8)
    return dict(p=P, gesto=gesto, ossos=OSSOS + [("mao_f", "bengala")], volumes=vol, r_cabeca=7)


# ---------------------------------------------------------------- Homem sem rosto
OSSOS_H = [("cabeca", "pescoco"), ("pescoco", "ombro_t"), ("pescoco", "ombro_f"), ("pescoco", "peito"),
           ("peito", "quadril"), ("quadril", "joelho_t"), ("joelho_t", "pe_t"), ("quadril", "joelho_f"),
           ("joelho_f", "pe_f"), ("ombro_f", "cotovelo_f"), ("cotovelo_f", "mao_f")]

POSES_H = {
    # 1: arco da v1: capa em sino, corcunda alta, cabeça desce à frente
    1: dict(P=dict(cabeca=(78, 46), pescoco=(68, 42), ombro_t=(54, 38), ombro_f=(66, 44), peito=(54, 62),
                   quadril=(46, 90), joelho_t=(42, 113), joelho_f=(52, 113), pe_t=(38, 136), pe_f=(52, 136),
                   cotovelo_f=(82, 58), mao_f=(92, 68)),
            gesto=[(40, 136), (40, 80), (52, 28), (84, 48)],
            tras=[(8, 137), (22, 106), (34, 62), (56, 32)], frente=[(70, 44), (80, 76), (72, 112), (66, 137)], tilt=14),
    # 2: muito alto e reto; só o pescoço dobra em gancho
    2: dict(P=dict(cabeca=(68, 32), pescoco=(58, 26), ombro_t=(46, 28), ombro_f=(56, 32), peito=(50, 54),
                   quadril=(48, 86), joelho_t=(45, 111), joelho_f=(54, 111), pe_t=(43, 136), pe_f=(56, 136),
                   cotovelo_f=(70, 50), mao_f=(84, 58)),
            gesto=[(46, 136), (48, 60), (50, 18), (72, 36)],
            tras=[(28, 137), (32, 100), (36, 58), (48, 24)], frente=[(60, 28), (66, 70), (66, 110), (64, 137)], tilt=16),
    # 3: capa jogada para trás pelo vento, corpo em diagonal sobre o outro
    3: dict(P=dict(cabeca=(86, 48), pescoco=(76, 44), ombro_t=(62, 40), ombro_f=(74, 48), peito=(62, 64),
                   quadril=(52, 90), joelho_t=(44, 112), joelho_f=(58, 113), pe_t=(38, 136), pe_f=(60, 136),
                   cotovelo_f=(88, 60), mao_f=(98, 70)),
            gesto=[(38, 136), (48, 96), (62, 46), (92, 50)],
            tras=[(2, 130), (18, 104), (38, 64), (62, 36)], frente=[(76, 46), (80, 76), (70, 108), (66, 137)], tilt=12),
    # 4: abutre: ombros acima da cabeça, capa fecha para a frente
    4: dict(P=dict(cabeca=(78, 52), pescoco=(70, 46), ombro_t=(52, 34), ombro_f=(66, 40), peito=(56, 60),
                   quadril=(52, 90), joelho_t=(48, 113), joelho_f=(58, 113), pe_t=(46, 136), pe_f=(60, 136),
                   cotovelo_f=(86, 60), mao_f=(94, 72)),
            gesto=[(46, 136), (42, 70), (54, 26), (82, 54)],
            tras=[(18, 137), (24, 100), (32, 52), (50, 30)], frente=[(68, 38), (88, 62), (84, 110), (80, 137)], tilt=16),
}


def homem(v, mao=None, cabeca=None):
    """Alto, chapéu e capa longa, inclinado para a direita sobre o Agripino. Cabeça r=8.
    mao/cabeca: na dupla, a mão pousa no ombro e a cabeça vai junto do ouvido do Agripino."""
    d = POSES_H[v]
    P = dict(d["P"])
    tras, frente = list(d["tras"]), list(d["frente"])
    if cabeca:
        dx, dy = cabeca[0] - P["cabeca"][0], cabeca[1] - P["cabeca"][1]
        P["cabeca"] = cabeca
        P["pescoco"] = (P["pescoco"][0] + dx * .7, P["pescoco"][1] + dy * .7)
        P["ombro_f"] = (P["ombro_f"][0] + dx * .4, P["ombro_f"][1] + dy * .4)
        P["ombro_t"] = (P["ombro_t"][0] + dx * .3, P["ombro_t"][1] + dy * .3)
        tras[3] = (tras[3][0] + dx * .3, tras[3][1] + dy * .3)
        frente[0] = (frente[0][0] + dx * .4, frente[0][1] + dy * .4)
    if mao:
        P["mao_f"] = mao
        o = P["ombro_f"]
        P["cotovelo_f"] = ((o[0] + mao[0]) / 2 + 3, (o[1] + mao[1]) / 2 - 3)
    cx, cy = P["cabeca"]
    vol = []
    for lado in ("t", "f"):
        p = P["pe_" + lado]
        vol += [("capsula", P["joelho_" + lado], p, 3.4, 2.6),
                ("poligono", [(p[0] - 3, p[1] - 3), (p[0] + 5, p[1] - 2), (p[0] + 7, p[1] + 1), (p[0] - 3, p[1] + 1)])]
    # capa (estilo v1): borda de trás côncava e longa, barra quase reta, frente cai do ombro
    tr = bezier(tras, 22)
    fr = bezier(frente, 22)
    barra = [(tr[0][0] + (fr[-1][0] - tr[0][0]) * k / 8, CHAO - (1 if k in (3, 4) else 0)) for k in range(1, 8)]
    vol.append(("poligono", list(reversed(tr)) + barra + list(reversed(fr))))
    # ombros e tronco por baixo da capa: dão a largura e a corcunda
    vol += [("capsula", tras[3], frente[0], 3.5, 3.5), ("capsula", P["pescoco"], P["peito"], 5.5, 8)]
    # braço sai da capa até a mão; a mão "abraça" a forma do ombro de quem é tocado
    vol += [("capsula", P["ombro_f"], P["cotovelo_f"], 3.6, 3.0), ("capsula", P["cotovelo_f"], P["mao_f"], 3.0, 2.5),
            ("elipse", P["mao_f"][0] + 1, P["mao_f"][1] + 1, 3.4, 2.4, 20)]
    # cabeça sem rosto e chapéu
    vol += [("capsula", P["pescoco"], P["cabeca"], 3.4, 4), ("elipse", cx, cy, 7, 8, -20)]
    vol += chapeu(cx + 1, cy - 7, 17, d["tilt"], copa_w=7, copa_h=10)
    return dict(p=P, gesto=d["gesto"], ossos=OSSOS_H, volumes=vol, r_cabeca=8)


# ---------------------------------------------------------------- saída
def main(saida):
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    figs = {}
    for n in range(1, 5):
        figs[f"agripino_{n}"] = desenhar(agripino(n))
        figs[f"homem_{n}"] = desenhar(homem(n))
    # duplas: homem atrás (esquerda), Agripino na frente; mão pousa no ombro de trás do Agripino
    duplas = {}
    for nome, (vh, va, dx) in {"dupla_1": (1, 1, 40), "dupla_2": (3, 2, 40)}.items():
        a = agripino(va)
        o, ca = a["p"]["ombro_t"], a["p"]["cabeca"]
        mao = (o[0] + dx + 1, o[1] - 7)                   # em coordenadas do homem
        cab = (ca[0] + dx - 14, ca[1] - 17)               # acima e atrás do ouvido
        h = desenhar(homem(vh, mao=mao, cabeca=cab))
        ad = desenhar(a)
        sil = Camada(W + 48, H)
        sil.colar(h["silhueta"])
        # vão de 1 px entre os contornos (fora do ponto de contato): apaga em volta do Agripino
        borda = Camada(W + 48, H)
        for (x, y) in ad["silhueta"].px:
            for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                borda.put(x + dx + a_, y + b_, 1)
        for k in list(sil.px):
            if k in borda.px and not (abs(k[0] - (mao[0])) <= 4 and abs(k[1] - mao[1]) <= 4):
                del sil.px[k]
        sil.colar(ad["silhueta"], dx)
        # a mão por cima do ombro (quem toca fica na frente no ponto de contato)
        mao_c = Camada(W + 48, H)
        mao_c.elipse(mao[0] + 1, mao[1] + 1, 3.2, 2.4, 15, TINTA)
        sil.colar(mao_c)
        duplas[nome] = sil
    for nome, camadas in figs.items():
        for cam_nome, cam in camadas.items():
            salvar_png(cam, saida / f"{nome}_{cam_nome}.png")
    for nome, sil in duplas.items():
        salvar_png(sil, saida / f"{nome}_silhueta.png")
    # folha de thumbnails: linha 1 Agripino, linha 2 homem, linha 3 duplas
    folha = Camada(4 * W, 3 * H)
    for i in range(4):
        folha.colar(figs[f"agripino_{i + 1}"]["silhueta"], i * W, 0)
        folha.colar(figs[f"homem_{i + 1}"]["silhueta"], i * W, H)
    folha.colar(duplas["dupla_1"], 0, 2 * H)
    folha.colar(duplas["dupla_2"], 2 * W, 2 * H)
    salvar_png(folha, saida / "folha_thumbnails.png", fundo=FUNDO)
    salvar_png(folha, saida / "folha_thumbnails_x4.png", fundo=FUNDO, escala=4)
    for nome in ("agripino", "homem"):
        for cam_nome in ("gesto", "esqueleto", "volumes", "silhueta"):
            larga = Camada(4 * W, H)
            for i in range(4):
                larga.colar(figs[f"{nome}_{i + 1}"][cam_nome], i * W, 0)
            salvar_png(larga, saida / f"{nome}_poses_{cam_nome}.png")
    fundo = Camada(4 * W, 3 * H)
    salvar_png(fundo, saida / "fundo.png", fundo=FUNDO)
    salvar_png(folha, saida / "folha_silhuetas.png")
    # processo (gesto + esqueleto + volumes) para conferência
    proc = Camada(4 * W, 2 * H)
    for i in range(4):
        for nome, linha in (("agripino", 0), ("homem", 1)):
            f = figs[f"{nome}_{i + 1}"]
            proc.colar(f["volumes"], i * W, linha * H)
            proc.colar(f["esqueleto"], i * W, linha * H)
            proc.colar(f["gesto"], i * W, linha * H)
    salvar_png(proc, saida / "processo.png", fundo=CEU)
    salvar_png(proc, saida / "processo_x3.png", fundo=CEU, escala=3)


if __name__ == "__main__":
    main(sys.argv[1])
