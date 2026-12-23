"""Shared helpers for the profile's hand-built SVGs.

Every SVG embeds its own subset of JetBrains Mono (only the glyphs it uses),
so it renders identically on GitHub regardless of the viewer's installed fonts.
"""
from __future__ import annotations

import base64
import io
import re
from html import escape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets"

# Monospace advance width: JetBrains Mono glyphs are 600/1000 em.
ADV = 0.6

THEMES = {
    "dark": {
        "bg": "#0A0E13",
        "panel": "#0F151C",
        "panel2": "#131B24",
        "border": "#1F2A36",
        "grid": "#16202A",
        "text": "#E6EDF3",
        "muted": "#7D8896",
        "dim": "#6B7685",
        "amber": "#FFB020",
        "amber2": "#FF7A1A",
        "green": "#3FD07A",
        "red": "#FF5C5C",
        "cyan": "#3CC8D8",
        "violet": "#A78BFA",
        "heat": ["#141C25", "#4A3410", "#8A5A0F", "#D18A14", "#FFB020"],
    },
    "light": {
        "bg": "#FFFFFF",
        "panel": "#F7F8FA",
        "panel2": "#EEF1F5",
        "border": "#D6DCE3",
        "grid": "#ECEFF3",
        "text": "#14181F",
        "muted": "#5B6573",
        "dim": "#7A8594",
        "amber": "#A85F00",
        "amber2": "#D9480F",
        "green": "#13854A",
        "red": "#D12F2F",
        "cyan": "#0A7F8C",
        "violet": "#6D4ED8",
        "heat": ["#EBEEF2", "#FCE3B0", "#F5BC5C", "#E08E10", "#B35F00"],
    },
}

WEIGHTS = {400: "Regular", 700: "Bold", 800: "ExtraBold"}


def esc(s: str) -> str:
    return escape(s, quote=True)


def tw(text: str, size: float) -> float:
    """Exact rendered width of `text` in the embedded monospace font."""
    return len(text) * size * ADV


def _font_face(weight: int, chars: set[str]) -> str:
    f = TTFont(FONTS / f"JetBrainsMono-{WEIGHTS[weight]}.ttf")
    opts = subset.Options()
    opts.layout_features = []
    opts.hinting = False
    opts.flavor = "woff"
    opts.notdef_outline = True
    s = subset.Subsetter(opts)
    s.populate(unicodes=sorted({ord(c) for c in chars} | {0x20}))
    s.subset(f)
    f.flavor = "woff"
    buf = io.BytesIO()
    f.save(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return (
        "@font-face{font-family:'JBM';font-weight:%d;"
        "src:url(data:font/woff;base64,%s) format('woff');}" % (weight, b64)
    )


def _text_chars(svg_body: str) -> set[str]:
    # Text content lives between > and <; strip tags then unescape entities.
    from html import unescape

    chunks = re.findall(r">([^<]+)<", svg_body)
    return set(unescape("".join(chunks)))


def document(width: int, height: int, body: str, css: str = "", title: str = "") -> str:
    chars = _text_chars(body) - {"\n", "\t"}
    used = {int(w) for w in re.findall(r'font-weight="(\d+)"', body)} & set(WEIGHTS) | {400}
    faces = "".join(_font_face(w, chars) for w in sorted(used))
    base_css = (
        "text{font-family:'JBM','JetBrains Mono',ui-monospace,SFMono-Regular,"
        "Menlo,Consolas,monospace;font-variant-ligatures:none;}"
    )
    t = f"<title>{esc(title)}</title>" if title else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" role="img">{t}'
        f"<style>{faces}{base_css}{css}</style>{body}</svg>\n"
    )


def write(name: str, svg: str) -> None:
    path = OUT / name
    path.write_text(svg, encoding="utf-8")
    print(f"  wrote {path.relative_to(ROOT)}  ({len(svg) / 1024:.1f} KiB)")


def text(x, y, s, size=14, fill="#fff", weight=400, anchor="start", extra="", cls="") -> str:
    c = f' class="{cls}"' if cls else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}"{c} {extra}>{esc(s)}</text>'
    )


def spans(x, y, parts, size=14, weight=400, extra="", cls="") -> str:
    """Render [(text, fill[, weight])...] on one baseline."""
    c = f' class="{cls}"' if cls else ""
    inner = ""
    for p in parts:
        s, fill = p[0], p[1]
        w = p[2] if len(p) > 2 else weight
        inner += f'<tspan fill="{fill}" font-weight="{w}">{esc(s)}</tspan>'
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}"{c} '
        f'xml:space="preserve" {extra}>{inner}</text>'
    )
