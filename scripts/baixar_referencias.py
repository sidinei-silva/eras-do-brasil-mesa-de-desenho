#!/usr/bin/env python3
"""Baixa as imagens das páginas listadas em references/style/refs.txt.

Uso (na raiz da mesa de desenho):
    python3 scripts/baixar_referencias.py
    python3 scripts/baixar_referencias.py --min-kb 15 --max 20

Só biblioteca padrão. As imagens vão para references/style/<nome>/NN.<ext>.
São referência de estudo: nunca entram no jogo.
"""
import argparse
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser

REFS = os.path.join("references", "style", "refs.txt")
OUT = os.path.join("references", "style")
UA = "Mozilla/5.0 (X11; Linux x86_64) eras-ref-downloader"
EXTS = (".png", ".gif", ".jpg", ".jpeg", ".webp")


class ImgParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            for key in ("data-src", "data-image", "src"):
                if a.get(key):
                    self.urls.append(a[key])
                    break
        if tag == "meta" and a.get("property") == "og:image" and a.get("content"):
            self.urls.append(a["content"])
        if tag == "a" and a.get("href", "").lower().split("?")[0].endswith(EXTS):
            self.urls.append(a["href"])


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(), r.headers.get("Content-Type", "")


def read_refs():
    items = []
    with open(REFS, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "|" not in line:
                continue
            name, url = (p.strip() for p in line.split("|", 1))
            if "COLE-AQUI" in url:
                continue
            items.append((re.sub(r"[^a-z0-9_]+", "_", name.lower()), url))
    return items


def image_urls(page_url, html):
    p = ImgParser()
    p.feed(html)
    seen, out = set(), []
    for u in p.urls:
        if u.startswith("data:"):
            continue
        full = urllib.parse.urljoin(page_url, u)
        # Squarespace (Slynyrd): pede a imagem original, sem redimensionar
        if "squarespace-cdn.com" in full:
            full = full.split("?")[0] + "?format=original"
        key = full.split("?")[0]
        if key not in seen:
            seen.add(key)
            out.append(full)
    return out


def ext_for(url, ctype):
    path = urllib.parse.urlparse(url).path.lower()
    for e in EXTS:
        if path.endswith(e):
            return e
    if "png" in ctype:
        return ".png"
    if "gif" in ctype:
        return ".gif"
    if "webp" in ctype:
        return ".webp"
    return ".jpg"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-kb", type=int, default=8, help="ignora imagens menores (ícones, logos)")
    ap.add_argument("--max", type=int, default=30, help="máximo de imagens por página")
    args = ap.parse_args()

    if not os.path.exists(REFS):
        sys.exit(f"Não achei {REFS}. Rode na raiz da mesa de desenho.")

    for name, page in read_refs():
        dest = os.path.join(OUT, name)
        os.makedirs(dest, exist_ok=True)
        print(f"\n== {name}: {page}")
        try:
            html, _ = fetch(page)
        except Exception as e:  # noqa: BLE001
            print(f"   erro ao abrir a página: {e}")
            continue
        urls = image_urls(page, html.decode("utf-8", "ignore"))
        saved = 0
        for u in urls:
            if saved >= args.max:
                break
            try:
                data, ctype = fetch(u)
            except Exception as e:  # noqa: BLE001
                print(f"   pulei {u} ({e})")
                continue
            if not ctype.startswith("image/") or len(data) < args.min_kb * 1024:
                continue
            saved += 1
            path = os.path.join(dest, f"{saved:02d}{ext_for(u, ctype)}")
            with open(path, "wb") as f:
                f.write(data)
            print(f"   {path} ({len(data) // 1024} KB)")
            time.sleep(0.5)
        with open(os.path.join(dest, "FONTE.txt"), "w", encoding="utf-8") as f:
            f.write(f"{page}\nSó para estudo. Não usar no jogo.\n")
        print(f"   {saved} imagens")


if __name__ == "__main__":
    main()
