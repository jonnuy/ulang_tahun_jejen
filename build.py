#!/usr/bin/env python3
"""Membuat website ulang tahun statis dari templates/index.html + config.py.

Pemakaian:
    python build.py            # hasil di folder docs/
    python build.py --serve    # build lalu buka preview di http://localhost:8000
"""
import argparse
import html
import http.server
import json
import shutil
import socketserver
import sys
from pathlib import Path

import config

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "templates" / "index.html"
ASSETS = ROOT / "assets"
OUT = ROOT / "docs"


def hex_to_rgb(value: str) -> str:
    value = value.lstrip("#")
    return ",".join(str(int(value[i:i + 2], 16)) for i in (0, 2, 4))


def esc(text: str) -> str:
    """Escape teks biasa, tapi jaga tag <br/> yang sengaja dipakai."""
    return html.escape(text, quote=False).replace("&lt;br/&gt;", "<br/>")


def build_context() -> dict:
    c = config
    return {
        "TITLE": esc(c.TITLE),
        "TITLE_TEXT": esc(c.TITLE_TEXT),
        "NAME": html.escape(c.NAME, quote=True),
        "SUBTITLE": esc(c.SUBTITLE),
        "MESSAGE": esc(c.MESSAGE),
        "EMOJI_ROW": esc(c.EMOJI_ROW),
        "NAV_1": esc(c.NAV_1),
        "GAME_SUBTITLE": esc(c.GAME_SUBTITLE),
        "CONFETTI": esc(c.CONFETTI),
        "WIN_TEXT": esc(c.WIN_TEXT),
        "MUSIC_LABEL": esc(c.MUSIC_LABEL),
        "PETALS_JSON": json.dumps(c.PETALS, ensure_ascii=False),
        "PHOTO_SRC": f"assets/{c.PHOTO_FILE}",
        "MUSIC_SRC": f"assets/{c.MUSIC_FILE}",
        "C1": c.C1, "C2": c.C2, "C3": c.C3, "C4": c.C4,
        "DEEP": c.DEEP, "TEXT": c.TEXT,
        "C1_RGB": hex_to_rgb(c.C1), "C2_RGB": hex_to_rgb(c.C2),
        "C4_RGB": hex_to_rgb(c.C4), "DEEP_RGB": hex_to_rgb(c.DEEP),
    }


def build() -> None:
    for name in (config.PHOTO_FILE, config.MUSIC_FILE):
        if not (ASSETS / name).exists():
            sys.exit(f"File tidak ditemukan: assets/{name}")

    page = TEMPLATE.read_text(encoding="utf-8")
    for key, value in build_context().items():
        page = page.replace("{{" + key + "}}", value)

    if "{{" in page and "}}" in page:
        left = sorted({w for w in page.split() if w.startswith("{{")})
        print("Peringatan: placeholder belum terisi:", left)

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    (OUT / "index.html").write_text(page, encoding="utf-8")
    (OUT / ".nojekyll").touch()  # supaya GitHub Pages tidak memproses ulang
    for name in (config.PHOTO_FILE, config.MUSIC_FILE):
        shutil.copy2(ASSETS / name, OUT / "assets" / name)

    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
    print(f"Selesai: {OUT / 'index.html'}  (total {size / 1_048_576:.1f} MB)")


def serve(port: int = 8000) -> None:
    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(*a, directory=str(OUT), **kw)
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"Preview: http://localhost:{port}  (Ctrl+C untuk berhenti)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serve", action="store_true", help="jalankan server preview setelah build")
    args = parser.parse_args()
    build()
    if args.serve:
        serve()
