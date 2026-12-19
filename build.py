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

ASSET_FILES = (config.PHOTO_FILE, config.TOP_PHOTO_FILE, config.VIDEO_FILE, config.PAPER_FILE, config.MUSIC_FILE)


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
        "WIDGETS_TITLE": esc(c.WIDGETS_TITLE),
        "WIDGETS_HINT": esc(c.WIDGETS_HINT),
        "W1_ICON": c.W1_ICON, "W1_LABEL": esc(c.W1_LABEL), "W1_DESC": esc(c.W1_DESC),
        "W2_ICON": c.W2_ICON, "W2_LABEL": esc(c.W2_LABEL), "W2_DESC": esc(c.W2_DESC),
        "W3_ICON": c.W3_ICON, "W3_LABEL": esc(c.W3_LABEL), "W3_DESC": esc(c.W3_DESC),
        "VIDEO_CAPTION": esc(c.VIDEO_CAPTION),
        "VIDEO_BG": c.VIDEO_BG,
        "VIDEO_SRC": f"assets/{c.VIDEO_FILE}",
        "PAPER_SRC": f"assets/{c.PAPER_FILE}",
        "PAPER_TEXT": c.PAPER_TEXT,
        "LETTER_HTML": "\n        ".join(f"<p>{esc(t)}</p>" for t in c.LETTER),
        "GAME_INTRO": esc(c.GAME_INTRO),
        "GAME_SECONDS": str(max(5, int(c.GAME_SECONDS))),
        "MUSIC_LABEL": esc(c.MUSIC_LABEL),
        "PHOTO_SRC": f"assets/{c.PHOTO_FILE}",
        "TOP_PHOTO_SRC": f"assets/{c.TOP_PHOTO_FILE}",
        "TOP_PHOTO_ALT": html.escape(c.TOP_PHOTO_ALT, quote=True),
        "MUSIC_SRC": f"assets/{c.MUSIC_FILE}",
        "C1": c.C1, "C2": c.C2, "C3": c.C3, "C4": c.C4,
        "C5": c.C5, "C6": c.C6, "DEEP": c.DEEP, "TEXT": c.TEXT,
        "C3_RGB": hex_to_rgb(c.C3), "C5_RGB": hex_to_rgb(c.C5),
        "C1_RGB": hex_to_rgb(c.C1), "C2_RGB": hex_to_rgb(c.C2),
        "C4_RGB": hex_to_rgb(c.C4), "DEEP_RGB": hex_to_rgb(c.DEEP),
        # warna yang dipakai bunga (kecuali C1 yang jadi latar animasi)
        "FLOWER_COLORS_JSON": json.dumps([c.C2, c.C3, c.C4, c.C5, c.C6]),
        "FLOWER_CENTER_LIGHT": c.C1,
        "FLOWER_CENTER_DARK": c.DEEP,
        "INTRO_SECONDS": str(max(2, int(c.INTRO_SECONDS))),
        "INTRO_ENABLED": "true" if c.INTRO_ENABLED else "false",
        "BG_FLOWERS": str(max(0, int(c.BACKGROUND_FLOWERS))),
    }


def build() -> None:
    for name in ASSET_FILES:
        if not (ASSETS / name).exists():
            sys.exit(f"File tidak ditemukan: assets/{name}")

    page = TEMPLATE.read_text(encoding="utf-8")
    for key, value in build_context().items():
        page = page.replace("{{" + key + "}}", value)

    left = sorted({w for w in page.replace("}}", "}} ").split() if w.startswith("{{")})
    if left:
        print("Peringatan: placeholder belum terisi:", left)

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    (OUT / "index.html").write_text(page, encoding="utf-8")
    (OUT / ".nojekyll").touch()  # supaya GitHub Pages tidak memproses ulang
    for name in ASSET_FILES:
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
