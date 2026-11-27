"""Gera eras-sertao_b2_ref.gpl e o cartão de amostra x8. Uso: python3 build.py"""
import colorsys, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
B = os.path.join(OUT, "eras-sertao_b_ref.gpl")

# cores novas (hex, nome). Hue shifting: sombra fria (puxa p/ roxo/azul), luz quente (puxa p/ amarelo)
NEW = [
    ("#C4876A", "NOVA Pele clara sombra"),
    ("#221A25", "NOVA Cabelo escuro sombra"),
    ("#392A31", "NOVA Cabelo escuro base / castanho sombra"),
    ("#5A4448", "NOVA Cabelo escuro mecha de luz"),
    ("#5C3F35", "NOVA Cabelo castanho base"),
    ("#85614A", "NOVA Cabelo castanho luz"),
    ("#AE8A63", "NOVA Cabelo castanho mecha"),
    ("#5E5664", "NOVA Tecido cru dobra"),
    ("#8E8388", "NOVA Tecido cru sombra"),
    ("#C1B49A", "NOVA Tecido cru base"),
    ("#E0D5B5", "NOVA Tecido cru luz"),
    ("#1F1C3E", "NOVA Anil dobra"),
    ("#2E3A72", "NOVA Anil sombra"),
    ("#44609E", "NOVA Anil base"),
    ("#6E92BE", "NOVA Anil luz"),
    ("#2E1519", "NOVA Couro dobra"),
    ("#5A2620", "NOVA Couro sombra"),
    ("#8A4228", "NOVA Couro base"),
    ("#B56A3A", "NOVA Couro luz"),
    ("#45383E", "NOVA Terra sombra fria"),
    ("#4A2226", "NOVA Telha sombra funda"),
    ("#7E3C28", "NOVA Telha sombra"),
]

RAMPS = [  # nome no cartão, cores (escura -> clara)
    ("contorno", ["#1A1515"]),
    ("pele escura", ["#2A1814", "#5A3426", "#8C5236", "#A8683F"]),
    ("pele media", ["#5A3426", "#8C5236", "#A8683F", "#D39A6C"]),
    ("pele clara", ["#A8683F", "#C4876A", "#E3B288", "#F4D3AE"]),
    ("cabelo escuro", ["#221A25", "#392A31", "#5A4448"]),
    ("cabelo castanho", ["#392A31", "#5C3F35", "#85614A", "#AE8A63"]),
    ("tecido cru", ["#5E5664", "#8E8388", "#C1B49A", "#E0D5B5"]),
    ("anil", ["#1F1C3E", "#2E3A72", "#44609E", "#6E92BE"]),
    ("couro", ["#2E1519", "#5A2620", "#8A4228", "#B56A3A"]),
    ("terra / chao", ["#45383E", "#7C5A3A", "#9E7D52", "#B89976"]),
    ("telha", ["#4A2226", "#7E3C28", "#A8703E", "#D8B67A"]),
    ("madeira", ["#3D261C", "#7C5A3A", "#A8703E"]),
    ("cal", ["#7B7880", "#DADDD6", "#F0E2B6"]),
    ("caatinga", ["#3B4238", "#69705A", "#A3A585"]),
    ("mata", ["#3D7A3C", "#86B04F"]),
    ("pedra", ["#26262F", "#4B4A55", "#7B7880", "#B3ACA2"]),
    ("agua", ["#0E2236", "#1B4A68", "#2E7F8E", "#78C2B8"]),
    ("ceu", ["#3A78C0"]),
    ("sobrenatural E6", ["#3A1030", "#9C2470", "#F04CA8"]),
    ("estado UI", ["#6E1C22", "#C9402E", "#F2C14E"]),
]

def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def hsl(h):
    r, g, b = [c / 255 for c in rgb(h)]
    H, L, S = colorsys.rgb_to_hls(r, g, b)
    return H * 360, S * 100, L * 100

# 1) lê a B
bcols = []
head = []
for line in open(B, encoding="utf-8"):
    m = re.match(r"\s*(\d+)\s+(\d+)\s+(\d+)\s+(.*)", line)
    if m:
        bcols.append(("#%02X%02X%02X" % tuple(int(m.group(i)) for i in (1, 2, 3)), m.group(4).strip()))
allhex = [h for h, _ in bcols]
for h, _ in NEW:
    assert h not in allhex, h
    allhex.append(h)
for name, r in RAMPS:
    for h in r: assert h in allhex, (name, h)

# 2) checagem: valor sobe, matiz anda p/ o quente
print("rampa              | H S L por tom")
for name, r in RAMPS:
    print(f"{name:18} | " + "  ".join("%s H%3.0f S%2.0f L%2.0f" % ((h,) + hsl(h)) for h in r))
    Ls = [hsl(h)[2] for h in r]
    if Ls != sorted(Ls): print("   !! valor fora de ordem")
# distância mínima das novas para qualquer outra
def d(a, b): return sum((x - y) ** 2 for x, y in zip(rgb(a), rgb(b))) ** .5
for h, n in NEW:
    near = min((d(h, o), o) for o in allhex if o != h)
    if near[0] < 20: print("  perto demais:", h, near)

# 3) .gpl
with open(os.path.join(OUT, "eras-sertao_b2_ref.gpl"), "w", encoding="utf-8") as f:
    f.write("GIMP Palette\nName: Eras sertao B2 (B ampliada, ref)\nColumns: 8\n#\n")
    f.write("# 36 cores da B sem mudar + rampas novas (NOVA). Rampas: ver eras-sertao_b2_ref_card_x8.png\n")
    for h, n in bcols + NEW:
        r, g, b = rgb(h)
        f.write(f"{r:3d} {g:3d} {b:3d}\t{n}" + ("" if h in n else f" {h}") + "\n")
print("total de cores:", len(allhex))

# 4) cartão: swatch nativo 4x4, x8 = 32 px; nome à esquerda, hex embaixo
SW, Z = 4, 8
cell = SW * Z
labw, rowh = 200, cell + 22
W = labw + 5 * (cell + 8) + 10
Hh = len(RAMPS) * rowh + 44
cmd = ["magick", "-size", f"{W}x{Hh}", "xc:#D9D4C7", "-font", "DejaVu-Sans", "-pointsize", "13"]
for i, (name, r) in enumerate(RAMPS):
    y = 10 + i * rowh
    cmd += ["-fill", "#1A1515", "-annotate", f"+10+{y + cell // 2 + 5}", name]
    for j, h in enumerate(r):
        x = labw + j * (cell + 8)
        new = any(h == n for n, _ in NEW)
        cmd += ["-fill", h, "-stroke", "#1A1515" if not new else "#F04CA8", "-strokewidth", "1" if not new else "2",
                "-draw", f"rectangle {x},{y} {x + cell - 1},{y + cell - 1}", "-stroke", "none",
                "-fill", "#1A1515", "-pointsize", "9", "-annotate", f"+{x}+{y + cell + 11}", h[1:], "-pointsize", "13"]
cmd += ["-fill", "#1A1515", "-annotate", f"+10+{Hh - 14}", "borda rosa = cor nova (22); borda preta = veio da B (36). Total 58."]
cmd += [os.path.join(OUT, "eras-sertao_b2_ref_card_x8.png")]
subprocess.run(cmd, check=True)
