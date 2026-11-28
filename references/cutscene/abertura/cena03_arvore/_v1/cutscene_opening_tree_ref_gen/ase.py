"""Escreve .aseprite RGBA direto (formato documentado), sem Lua. Mesmo método do ui_dice_ref_gen.py."""
import struct, zlib


def s_str(t):
    b = t.encode(); return struct.pack("<H", len(b)) + b


def chunk(t, data):
    return struct.pack("<IH", len(data) + 6, t) + data


def cel(li, px, W, H):
    px = {p: c for p, c in px.items() if 0 <= p[0] < W and 0 <= p[1] < H}
    if not px:
        return None
    xs = [p[0] for p in px]; ys = [p[1] for p in px]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    w, h = x1 - x0 + 1, y1 - y0 + 1
    raw = bytearray(w * h * 4)
    for (x, y), c in px.items():
        i = ((y - y0) * w + (x - x0)) * 4
        raw[i:i + 4] = bytes((*bytes.fromhex(c), 255))
    data = struct.pack("<HhhBHh5x", li, x0, y0, 255, 2, 0) + struct.pack("<HH", w, h) + zlib.compress(bytes(raw), 9)
    return chunk(0x2005, data)


def write_ase(path, W, H, layer_names, frames, palette, hidden=("guia",), tags=(), dur=400):
    """frames: lista de {layer: {(x,y): 'RRGGBB'}}; layer_names de baixo para cima."""
    blob = b""
    for fi, layers in enumerate(frames):
        chunks = []
        if fi == 0:
            for name in layer_names:
                flags = 2 | (0 if name in hidden else 1)
                chunks.append(chunk(0x2004, struct.pack("<HHHHHHB3x", flags, 0, 0, 0, 0, 0, 255) + s_str(name)))
            pal = struct.pack("<III8x", len(palette), 0, len(palette) - 1)
            for hx, name in palette:
                pal += struct.pack("<H4B", 1, *bytes.fromhex(hx), 255) + s_str(name[:60])
            chunks.append(chunk(0x2019, pal))
            if tags:
                t = struct.pack("<H8x", len(tags))
                for n, a, b in tags:
                    t += struct.pack("<HHBH6x3Bx", a, b, 0, 0, 0, 0, 0) + s_str(n)
                chunks.append(chunk(0x2018, t))
        for li, name in enumerate(layer_names):
            c = cel(li, layers.get(name, {}), W, H)
            if c:
                chunks.append(c)
        body = b"".join(chunks)
        blob += struct.pack("<IHHH2xI", len(body) + 16, 0xF1FA, len(chunks), dur, len(chunks)) + body
    header = struct.pack("<IHHHHHIHIIB3xHBBhhHH84x", 128 + len(blob), 0xA5E0, len(frames), W, H, 32, 1, dur,
                         0, 0, 0, 0, 1, 1, 0, 0, 16, 16)
    assert len(header) == 128
    open(path, "wb").write(header + blob)


def write_png(path, W, H, px, scale=1, bg=None):
    rows = []
    for y in range(H):
        line = bytearray()
        for x in range(W):
            c = px.get((x, y))
            if c is None:
                pix = bytes((*bytes.fromhex(bg), 255)) if bg else b"\0\0\0\0"
            else:
                pix = bytes((*bytes.fromhex(c), 255))
            line += pix * scale
        for _ in range(scale):
            rows.append(b"\0" + bytes(line))
    raw = b"".join(rows)

    def ck(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    ihdr = struct.pack(">IIBBBBB", W * scale, H * scale, 8, 6, 0, 0, 0)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + ck(b"IHDR", ihdr) + ck(b"IDAT", zlib.compress(raw, 9)) + ck(b"IEND", b""))
