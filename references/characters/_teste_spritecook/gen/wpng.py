import struct, zlib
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
