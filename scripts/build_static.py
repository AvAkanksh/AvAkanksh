"""Builds the hand-crafted, mostly-static SVGs used by the profile README.

    python3 scripts/build_static.py

Outputs light + dark variants of: hero, fetch card, section headers,
featured-project cards and footer into assets/.
"""
from __future__ import annotations

import math
import random
import textwrap

from svgkit import ADV, THEMES, document, esc, spans, text, tw, write

# ───────────────────────────────────────────────────────────── helpers


def frame(w, h, t, rx=16, fill=None):
    return (
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" '
        f'fill="{fill or t["bg"]}" stroke="{t["border"]}"/>'
    )


def grid_bg(w, h, t, step=32, uid="g"):
    return (
        f'<defs><pattern id="{uid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
        f'<path d="M{step} 0H0V{step}" stroke="{t["grid"]}" stroke-width="1"/></pattern>'
        f'<radialGradient id="{uid}f" cx="35%" cy="30%" r="75%">'
        f'<stop offset="0" stop-color="#fff" stop-opacity="1"/>'
        f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        f'<mask id="{uid}m"><rect width="{w}" height="{h}" fill="url(#{uid}f)"/></mask></defs>'
        f'<rect width="{w}" height="{h}" fill="url(#{uid})" mask="url(#{uid}m)"/>'
    )


def amber_grad(t, uid="ag", vertical=False):
    xy = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return (
        f'<linearGradient id="{uid}" {xy}><stop offset="0" stop-color="{t["amber"]}"/>'
        f'<stop offset="1" stop-color="{t["amber2"]}"/></linearGradient>'
    )


# ───────────────────────────────────────────────────────────── hero

ROLES = [
    "quant researcher in the making",
    "low-latency C++ · lock-free everything",
    "ML × market microstructure",
    "linux ricer · hyprland · vim",
    "building things that go brrr",
]

TAPE = [
    ("TICK-OPS", "▲", "6.0× vs pandas", "green"),
    ("MPMC-QUEUE", "▼", "p99 −99.97%", "green"),
    ("HAND-OFF", "●", "p50 0.370µs", "cyan"),
    ("BOOK-RECON", "✓", "1,048,318 / 1,048,318", "green"),
    ("SVI", "▲", "arbitrage-free smiles", "green"),
    ("DUPIRE", "∂", "local vol via jax.grad", "amber"),
    ("LEARNML", "▲", "406 topics · 7 domains", "green"),
    ("R-ALOUD", "●", "local neural TTS · 0 cloud", "cyan"),
    ("ECPP", "▲", "55 items · -O3 -march=native", "green"),
    ("FUTEX", "▼", "0 syscalls on the hot path", "red"),
    ("COFFEE", "▲", "+∞%", "amber"),
]


def candles(seed=7, n=42):
    rnd = random.Random(seed)
    p, out = 100.0, []
    for i in range(n):
        drift = 0.55 if i > n * 0.35 else -0.05
        o = p
        c = o + rnd.gauss(drift, 2.1)
        h = max(o, c) + abs(rnd.gauss(0, 1.2))
        l = min(o, c) - abs(rnd.gauss(0, 1.2))
        v = abs(rnd.gauss(1, 0.45)) + (0.6 if abs(c - o) > 2.5 else 0)
        out.append((o, h, l, c, v))
        p = c
    return out


def hero(t):
    W, H = 1280, 440
    b, css = [], []
    b.append(f"<defs>{amber_grad(t)}{amber_grad(t, 'agv', True)}"
             f'<radialGradient id="glow" cx="22%" cy="40%" r="45%">'
             f'<stop offset="0" stop-color="{t["amber"]}" stop-opacity=".16"/>'
             f'<stop offset="1" stop-color="{t["amber"]}" stop-opacity="0"/></radialGradient>'
             f'<clipPath id="fr"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="15"/></clipPath>'
             f'<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{t["amber"]}" stop-opacity=".22"/>'
             f'<stop offset="1" stop-color="{t["amber"]}" stop-opacity="0"/></linearGradient></defs>')
    b.append(frame(W, H, t))
    b.append('<g clip-path="url(#fr)">')
    b.append(grid_bg(W, H, t, uid="hg"))
    b.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')

    # status bar
    b.append(f'<rect x="0" y="0" width="{W}" height="46" fill="{t["panel"]}" opacity=".85"/>')
    b.append(f'<line x1="0" y1="46.5" x2="{W}" y2="46.5" stroke="{t["border"]}"/>')
    b.append(spans(28, 29, [("◆ AKANKSH.AV", t["amber"], 800),
                            ("   │   TERMINAL v26.12   │   MSR · CMInDS · IIT BOMBAY   │   QUANT · SYSTEMS · ML", t["muted"])], size=12.5))
    b.append(f'<circle cx="{W - 150}" cy="24.5" r="4.5" fill="{t["green"]}" class="pulse"/>')
    b.append(f'<circle cx="{W - 150}" cy="24.5" r="4.5" fill="none" stroke="{t["green"]}" class="ring"/>')
    b.append(text(W - 134, 29, "MARKET OPEN", 12.5, t["green"], 700))

    # left: whoami + name
    x0 = 60
    b.append(spans(x0, 112, [("❯ ", t["amber"], 700), ("whoami", t["muted"])], size=16))
    name, size = "Akanksh AV", 86
    for i, ch in enumerate(name):
        if ch == " ":
            continue
        fill = "url(#ag)" if i >= 8 else t["text"]
        b.append(f'<text x="{x0 + i * size * ADV:.1f}" y="200" font-size="{size}" font-weight="800" '
                 f'fill="{fill}" class="ch" style="animation-delay:{0.15 + i * 0.06:.2f}s">{esc(ch)}</text>')
    b.append(f'<rect x="{x0}" y="218" width="{tw(name, size):.0f}" height="4" rx="2" fill="url(#ag)" class="ul"/>')
    css.append(f".ul{{transform-origin:{x0}px 0;transform:scaleX(0);animation:grow 1.1s .9s cubic-bezier(.2,.8,.2,1) forwards}}")

    # role typer
    rs, ry = 22, 268
    tx = x0 + tw("> ", rs)
    b.append(text(x0, ry, ">", rs, t["amber"], 700))
    period, slot = len(ROLES) * 3.6, 3.6
    for i, role in enumerate(ROLES):
        n, w = len(role), tw(role, rs)
        s = i * slot
        a, bb, c, d = s, s + 1.5, s + 3.0, s + 3.4
        pc = lambda v: f"{v / period * 100:.3f}%"
        css.append(
            f"@keyframes t{i}{{0%{{transform:translateX(-{w:.1f}px)}}"
            f"{pc(a)}{{transform:translateX(-{w:.1f}px);animation-timing-function:steps({n},end)}}"
            f"{pc(bb)}{{transform:translateX(0)}}"
            f"{pc(c)}{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
            f"{pc(d)}{{transform:translateX(-{w:.1f}px)}}100%{{transform:translateX(-{w:.1f}px)}}}}"
            f"@keyframes v{i}{{0%{{opacity:0}}{pc(a)}{{opacity:1}}{pc(d)}{{opacity:0}}100%{{opacity:0}}}}"
            f".t{i}{{animation:t{i} {period}s linear infinite}}"
            f".v{i}{{animation:v{i} {period}s step-end infinite}}"
        )
        b.append(f'<clipPath id="rc{i}"><rect x="{tx:.1f}" y="{ry - rs}" width="{w:.1f}" height="{rs * 1.4}" class="t{i}"/></clipPath>')
        b.append(f'<g clip-path="url(#rc{i})" class="role{i}">{text(tx, ry, role, rs, t["text"], 400)}</g>')
        b.append(f'<g class="v{i}"><g class="t{i}"><rect x="{tx + w + 2:.1f}" y="{ry - rs + 3}" '
                 f'width="{rs * ADV:.1f}" height="{rs * 1.05:.1f}" fill="{t["amber"]}" class="blink"/></g></g>')

    # chips
    cx = x0
    for label, col in [("MSR · IIT BOMBAY '27", t["amber"]), ("B.TECH EE · IIT TIRUPATI '22", t["cyan"]),
                       ("QUANT · SYSTEMS · ML", t["green"])]:
        w = tw(label, 12) + 28
        b.append(f'<g class="fade" style="animation-delay:1.4s"><rect x="{cx}" y="300" width="{w:.0f}" height="30" rx="15" '
                 f'fill="{t["panel"]}" stroke="{t["border"]}"/>'
                 f'<circle cx="{cx + 14}" cy="315" r="3" fill="{col}"/>'
                 f'{text(cx + 23, 319.5, label, 12, t["text"], 700)}</g>')
        cx += w + 10

    # right: chart panel
    px, py, pw, ph = 700, 70, 530, 296
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>')
    b.append(spans(px + 20, py + 30, [("$AKSH", t["text"], 800), ("  ▲ 2,048.00", t["green"], 700),
                                      ("  +12.80%", t["green"])], size=14))
    tf = ["1D", "1W", "1M", "YTD"]
    rx_ = px + pw - 20
    for lab in reversed(tf):
        wlab = tw(lab, 11)
        if lab == "YTD":
            b.append(f'<rect x="{rx_ - wlab - 8:.1f}" y="{py + 16}" width="{wlab + 16:.1f}" height="20" rx="4" fill="{t["amber"]}" opacity=".15"/>')
        b.append(text(rx_ - wlab, py + 30, lab, 11, t["amber"] if lab == "YTD" else t["muted"], 700))
        rx_ -= wlab + 24
    b.append(f'<line x1="{px}" y1="{py + 46.5}" x2="{px + pw}" y2="{py + 46.5}" stroke="{t["border"]}"/>')

    cs = candles()
    cx0, cx1, cy0, cy1 = px + 20, px + pw - 70, py + 62, py + 212
    vy0, vy1 = py + 222, py + 266
    lo = min(c[2] for c in cs)
    hi = max(c[1] for c in cs)
    vmax = max(c[4] for c in cs)
    Y = lambda v: cy1 - (v - lo) / (hi - lo) * (cy1 - cy0)
    step = (cx1 - cx0) / len(cs)
    for k in range(5):
        yy = cy0 + k * (cy1 - cy0) / 4
        val = hi - k * (hi - lo) / 4
        b.append(f'<line x1="{cx0}" y1="{yy:.1f}" x2="{cx1}" y2="{yy:.1f}" stroke="{t["grid"]}" stroke-dasharray="2 4"/>')
        if k:
            b.append(text(cx1 + 12, yy + 4, f"{val * 19.2:,.0f}", 10.5, t["dim"]))
    pts = []
    for i, (o, h, l, c, v) in enumerate(cs):
        x = cx0 + i * step + step / 2
        up = c >= o
        col = t["green"] if up else t["red"]
        top, bot = Y(max(o, c)), Y(min(o, c))
        b.append(f'<g class="cd" style="animation-delay:{0.3 + i * 0.04:.2f}s">'
                 f'<line x1="{x:.1f}" y1="{Y(h):.1f}" x2="{x:.1f}" y2="{Y(l):.1f}" stroke="{col}" stroke-width="1.2"/>'
                 f'<rect x="{x - step * 0.32:.1f}" y="{top:.1f}" width="{step * 0.64:.1f}" height="{max(bot - top, 1.2):.1f}" rx="1" fill="{col}"/>'
                 f'<rect x="{x - step * 0.32:.1f}" y="{vy1 - v / vmax * (vy1 - vy0):.1f}" width="{step * 0.64:.1f}" '
                 f'height="{v / vmax * (vy1 - vy0):.1f}" fill="{col}" opacity=".35"/></g>')
        pts.append((x, Y(c)))
    # moving average
    ma = []
    for i in range(len(cs)):
        win = [cs[j][3] for j in range(max(0, i - 6), i + 1)]
        ma.append((pts[i][0], Y(sum(win) / len(win))))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ma)
    area = d + f" L{ma[-1][0]:.1f} {cy1} L{ma[0][0]:.1f} {cy1} Z"
    L = sum(math.dist(ma[i], ma[i + 1]) for i in range(len(ma) - 1))
    b.append(f'<path d="{area}" fill="url(#area)" class="fade" style="animation-delay:2.2s"/>')
    b.append(f'<path d="{d}" stroke="url(#ag)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" '
             f'style="stroke-dasharray:{L:.0f};stroke-dashoffset:{L:.0f};animation:draw 1.8s 1.9s ease-out forwards"/>')
    lx, ly = pts[-1]
    b.append(f'<g class="fade" style="animation-delay:2.6s">'
             f'<line x1="{cx0}" y1="{ly:.1f}" x2="{cx1}" y2="{ly:.1f}" stroke="{t["green"]}" stroke-dasharray="3 3" opacity=".7"/>'
             f'<rect x="{cx1 + 4}" y="{ly - 10:.1f}" width="58" height="20" rx="4" fill="{t["green"]}"/>'
             f'{text(cx1 + 33, ly + 4, "2,048", 11, t["bg"], 800, "middle")}'
             f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.5" fill="{t["green"]}"/>'
             f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.5" fill="none" stroke="{t["green"]}" class="ring"/></g>')
    b.append(spans(px + 20, py + ph - 8, [("VOL ", t["dim"], 700), ("MA(7) ", t["amber"], 700),
                                          ("· not financial advice", t["dim"])], size=10))

    # ticker tape
    ty = 386
    b.append(f'<rect x="0" y="{ty}" width="{W}" height="{H - ty}" fill="{t["panel"]}"/>')
    b.append(f'<line x1="0" y1="{ty + .5}" x2="{W}" y2="{ty + .5}" stroke="{t["border"]}"/>')
    fs, x, items = 13.5, 0.0, []
    for sym, arrow, val, col in TAPE:
        items.append(spans(x, ty + 33, [(sym, t["text"], 800), (f" {arrow} ", t[col], 800), (val, t[col], 400),
                                        ("   ◆   ", t["dim"], 400)], size=fs))
        x += tw(f"{sym} {arrow} {val}   ◆   ", fs)
    seg = "".join(items)
    dur = x / 55
    b.append(f'<g style="animation:tape {dur:.1f}s linear infinite"><g transform="translate(120 0)">{seg}'
             f'<g transform="translate({x:.1f} 0)">{seg}</g></g></g>')
    css.append(f"@keyframes tape{{to{{transform:translateX(-{x:.1f}px)}}}}")
    b.append(f'<rect x="0" y="{ty + 1}" width="112" height="{H - ty}" fill="{t["amber"]}"/>')
    b.append(text(56, ty + 33, "TAPE ▸", 13, t["bg"], 800, "middle"))
    b.append("</g>")

    css.append(BASE_CSS)
    return document(W, H, "".join(b), "".join(css), "Akanksh AV — quant · systems · ML")


BASE_CSS = (
    ".ch{opacity:0;animation:rise .8s cubic-bezier(.2,.8,.2,1) forwards}"
    "@keyframes rise{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}"
    "@keyframes grow{to{transform:scaleX(1)}}"
    ".cd{opacity:0;transform-box:fill-box;transform-origin:center;animation:cd .5s ease-out forwards}"
    "@keyframes cd{from{opacity:0;transform:scaleY(.05)}to{opacity:1;transform:none}}"
    "@keyframes draw{to{stroke-dashoffset:0}}"
    ".fade{opacity:0;animation:fade .8s ease-out forwards}"
    "@keyframes fade{to{opacity:1}}"
    ".blink{animation:blink 1s step-end infinite}"
    "@keyframes blink{50%{opacity:0}}"
    ".pulse{animation:pulse 2s ease-in-out infinite}"
    "@keyframes pulse{50%{opacity:.45}}"
    ".ring{transform-box:fill-box;transform-origin:center;animation:ring 2s ease-out infinite}"
    "@keyframes ring{from{transform:scale(1);opacity:.9}to{transform:scale(2.3);opacity:0}}"
    ".slide{opacity:0;animation:slide .5s ease-out forwards}"
    "@keyframes slide{from{opacity:0;transform:translateX(-10px)}to{opacity:1;transform:none}}"
    ".bar{transform-box:fill-box;transform-origin:left center;transform:scaleX(0);"
    "animation:grow .9s cubic-bezier(.2,.8,.2,1) forwards}"
    ".wave{transform-box:fill-box;transform-origin:center;animation:wave 1.1s ease-in-out infinite alternate}"
    "@keyframes wave{from{transform:scaleY(.25)}to{transform:scaleY(1)}}"
    "@media (prefers-reduced-motion:reduce){.ch,.cd,.fade,.slide,.bar,.wave,.ul{animation:none!important;opacity:1!important;transform:none!important}"
    "path[style*=dashoffset]{stroke-dashoffset:0!important;animation:none!important}"
    ".blink,.pulse,.ring,[class^=t],[class^=v]{animation:none!important}"
    ".role1,.role2,.role3,.role4,.v1,.v2,.v3,.v4{display:none}}"
)

# ───────────────────────────────────────────────────────────── fetch card

LOGO = [
    " █████╗ ██╗   ██╗",
    "██╔══██╗██║   ██║",
    "███████║██║   ██║",
    "██╔══██║╚██╗ ██╔╝",
    "██║  ██║ ╚████╔╝ ",
    "╚═╝  ╚═╝  ╚═══╝  ",
]

INFO = [
    ("OS", "Manjaro Linux x86_64  (yes, I use arch btw)"),
    ("Host", "IIT Bombay — MS by Research, CMInDS ('27)"),
    ("Kernel", "B.Tech Electrical Engineering, IIT Tirupati ('22)"),
    ("Uptime", "shipping code since 2019 · 250+ public repos"),
    ("Shell", "zsh + starship"),
    ("WM", "Hyprland · niri"),
    ("Terminal", "ghostty · kitty"),
    ("Editor", "vim · VS Code"),
    ("CPU", "AMD Ryzen 5 4600H — 12 threads, 0 locks"),
    ("Research", "ML × market microstructure · volatility surfaces"),
    ("Stack", "C++20 · Python · JAX · PyTorch · DuckDB · TypeScript"),
    ("Now", "lock-free queues, IV surfaces & LLMs from scratch"),
]


def fetch_card(t):
    W, H = 1280, 530
    b = [f"<defs>{amber_grad(t, 'lg', True)}</defs>", frame(W, H, t, 14)]
    b.append(f'<path d="M1 15a14 14 0 0 1 14-14h{W - 30}a14 14 0 0 1 14 14v27H1z" fill="{t["panel"]}"/>')
    b.append(f'<line x1="0" y1="42.5" x2="{W}" y2="42.5" stroke="{t["border"]}"/>')
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        b.append(f'<circle cx="{26 + i * 20}" cy="21.5" r="6" fill="{c}"/>')
    b.append(text(W / 2, 26, "akanksh@iitb: ~ — zsh — 128×36", 12, t["muted"], 400, "middle"))

    def prompt(y, cmd, delay, cursor=False):
        out = spans(36, y, [("akanksh", t["green"], 700), ("@", t["muted"]), ("iitb", t["cyan"], 700),
                            (" ~ ", t["muted"]), ("❯ ", t["amber"], 800), (cmd, t["text"])], size=15,
                    extra=f'class="fade" style="animation-delay:{delay}s"')
        if cursor:
            cx = 36 + tw(f"akanksh@iitb ~ ❯ {cmd}", 15) + 2
            out += f'<rect x="{cx:.1f}" y="{y - 13}" width="9" height="17" fill="{t["amber"]}" class="blink"/>'
        return out

    b.append(prompt(80, "fastfetch --logo av --config quant.jsonc", 0.1))

    ls = 30
    for i, row in enumerate(LOGO):
        b.append(f'<text x="44" y="{150 + i * ls * 1.32:.1f}" font-size="{ls}" font-weight="700" fill="url(#lg)" '
                 f'xml:space="preserve" class="slide" style="animation-delay:{0.3 + i * 0.07:.2f}s">{esc(row)}</text>')
    # caption + palette under logo
    b.append(text(44, 392, "// tirupati → bombay → ?", 13, t["dim"], 400, extra='class="fade" style="animation-delay:1.2s"'))
    pal = [t["red"], t["amber2"], t["amber"], t["green"], t["cyan"], t["violet"], t["muted"], t["text"]]
    for i, c in enumerate(pal):
        b.append(f'<rect x="{44 + i * 38}" y="412" width="32" height="18" rx="3" fill="{c}" class="fade" '
                 f'style="animation-delay:{1.3 + i * 0.05:.2f}s"/>')

    ix, iy, lh = 400, 120, 27
    b.append(spans(ix, iy, [("akanksh", t["amber"], 800), ("@", t["muted"]), ("github", t["amber"], 800)], size=16,
                   extra='class="slide" style="animation-delay:.45s"'))
    b.append(text(ix, iy + 16, "─" * 14, 16, t["dim"], extra='class="slide" style="animation-delay:.5s"'))
    for i, (k, v) in enumerate(INFO):
        y = iy + 44 + i * lh
        b.append(spans(ix, y, [(f"{k:<10}", t["amber"], 700), (v, t["text"])], size=15,
                       extra=f'class="slide" style="animation-delay:{0.6 + i * 0.09:.2f}s"'))
    b.append(prompt(H - 34, "", 1.9, cursor=True))
    return document(W, H, "".join(b), BASE_CSS, "fastfetch — about Akanksh")


# ───────────────────────────────────────────────────────────── section headers

SECTIONS = [
    ("01", "whoami", "about"),
    ("02", "featured builds", "projects"),
    ("03", "toolkit", "stack"),
    ("04", "telemetry", "stats"),
    ("05", "open a socket", "connect"),
]


def section(t, num, title, slug):
    W, H = 1280, 64
    b = [f"<defs>{amber_grad(t)}</defs>"]
    b.append(text(4, 42, num, 30, "url(#ag)", 800))
    b.append(spans(66, 41, [("// ", t["dim"], 700), (title, t["text"], 800)], size=24))
    x = 66 + tw("// " + title, 24) + 20
    right = f"[ {slug} ]"
    rw = tw(right, 12)
    b.append(f'<line x1="{x:.0f}" y1="33.5" x2="{W - rw - 20:.0f}" y2="33.5" stroke="{t["border"]}" '
             f'stroke-dasharray="1 5" stroke-linecap="round" stroke-width="2"/>')
    b.append(text(W - 4, 38, right, 12, t["muted"], 700, "end"))
    return document(W, H, "".join(b), "", f"{num} {title}")


# ───────────────────────────────────────────────────────────── project cards

CW, CH = 620, 346


def wrap(s, size, width):
    return textwrap.wrap(s, int(width / (size * ADV)))


def card(t, num, kind, title, desc, viz, metrics):
    b = [f"<defs>{amber_grad(t)}</defs>", frame(CW, CH, t, 16, t["panel"])]
    b.append(f'<rect x="1" y="1" width="4" height="{CH - 2}" rx="2" fill="url(#ag)" opacity=".0"/>')
    b.append(spans(30, 42, [(num, t["amber"], 800), ("  /  ", t["dim"]), (kind, t["muted"], 700)], size=12))
    b.append(text(CW - 30, 42, "↗", 16, t["muted"], 700, "end"))
    b.append(text(30, 82, title, 27, t["text"], 800))
    for i, line in enumerate(wrap(desc, 13.5, CW - 60)[:3]):
        b.append(text(30, 110 + i * 20, line, 13.5, t["muted"]))
    b.append(f'<g transform="translate(30 184)">{viz(t)}</g>')
    b.append(f'<line x1="30" y1="278.5" x2="{CW - 30}" y2="278.5" stroke="{t["border"]}"/>')
    colw = (CW - 60) / 3
    for i, (val, lab, col) in enumerate(metrics):
        x = 30 + i * colw
        b.append(text(x, 312, val, 22, t[col], 800))
        b.append(text(x, 332, lab, 11, t["muted"], 400))
    return document(CW, CH, "".join(b), BASE_CSS, title)


VW, VH = CW - 60, 80  # viz box


def viz_tickops(t):
    rows = [("DuckDB", 842, "842ms"), ("Polars", 935, "935ms"), ("ClickHse", 1580, "1.58s"),
            ("pandas", 4330, "4.33s"), ("QuestDB", 6680, "6.68s")]
    out = [text(0, 0, "Q3 · order-book reconstruction (lower is better)", 11, t["dim"], 700)]
    for i, (name, v, lab) in enumerate(rows):
        y = 12 + i * 14.5
        w = (VW - 150) * v / 6680
        col = "url(#ag)" if i == 0 else t["border"]
        out.append(text(0, y + 9, name, 11, t["text"] if i == 0 else t["muted"], 700 if i == 0 else 400))
        out.append(f'<rect x="78" y="{y}" width="{w:.1f}" height="10" rx="3" fill="{col}" class="bar" '
                   f'style="animation-delay:{0.2 + i * 0.12:.2f}s"/>')
        out.append(text(78 + w + 8, y + 9, lab, 11, t["amber"] if i == 0 else t["muted"], 700 if i == 0 else 400))
    return "".join(out)


def viz_mpmc(t):
    rows = [("p50", 2.314, 0.370), ("p99", 2500.479, 0.832), ("p99.9", 8614.824, 1.734)]
    lo, hi = -1, 4
    X = lambda us: 56 + (math.log10(us) - lo) / (hi - lo) * (VW - 130)
    out = [spans(0, 0, [("latency µs, log scale  ", t["dim"], 700), ("■ mutex ", t["red"], 700),
                        ("■ lock-free", t["green"], 700)], size=11)]
    for i, (lab, base, lf) in enumerate(rows):
        y = 14 + i * 22
        out.append(text(0, y + 13, lab, 11, t["text"], 700))
        for j, (v, col) in enumerate([(base, t["red"]), (lf, t["green"])]):
            w = X(v) - 56
            yy = y + j * 9
            out.append(f'<rect x="56" y="{yy}" width="{w:.1f}" height="7" rx="2" fill="{col}" class="bar" '
                       f'style="animation-delay:{0.2 + i * 0.15 + j * 0.08:.2f}s"/>')
            out.append(text(56 + w + 6, yy + 7, f"{v:,.3f}", 9.5, col))
    return "".join(out)


def viz_derivs(t):
    out = [text(0, 0, "SVI implied-vol smiles · σ(k, τ)", 11, t["dim"], 700)]
    x0, x1, y0, y1 = 0, VW - 90, 12, 80
    out.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{t["border"]}"/>')
    out.append(f'<line x1="{(x0 + x1) / 2}" y1="{y0}" x2="{(x0 + x1) / 2}" y2="{y1}" stroke="{t["border"]}" stroke-dasharray="2 3"/>')
    cols = [t["amber"], t["cyan"], t["violet"]]
    curves = []
    for j, (tau, a, bb, rho, m, s) in enumerate([(0.1, .010, .11, -.45, .02, .10),
                                                 (0.5, .020, .09, -.35, .03, .14),
                                                 (1.0, .035, .07, -.30, .04, .18)]):
        pts = []
        for i in range(61):
            k = -0.6 + 1.2 * i / 60
            w = a + bb * (rho * (k - m) + math.sqrt((k - m) ** 2 + s * s))
            vol = math.sqrt(w / tau)
            pts.append((x0 + (x1 - x0) * i / 60, vol))
        curves.append((pts, cols[j], tau))
    # normalise vols into box
    res = out
    for j, (pts, col, tau) in enumerate(curves):
        vlo, vhi = min(v for _, v in pts), max(v for _, v in pts)
        P = [(x, y1 - 6 - j * 9 - (v - vlo) / (vhi - vlo) * (y1 - y0 - 30)) for x, v in pts]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in P)
        L = sum(math.dist(P[i], P[i + 1]) for i in range(len(P) - 1))
        res.append(f'<path d="{d}" stroke="{col}" stroke-width="2" style="stroke-dasharray:{L:.0f};'
                   f'stroke-dashoffset:{L:.0f};animation:draw 1.4s {0.2 + j * 0.25:.2f}s ease-out forwards"/>')
        for i in range(4, 60, 9):
            x, y = P[i]
            res.append(f'<circle cx="{x:.1f}" cy="{y + (1.5 if i % 2 else -1.5):.1f}" r="2" fill="{col}" opacity=".55" class="fade" '
                       f'style="animation-delay:{1.2 + j * 0.2:.1f}s"/>')
        res.append(text(x1 + 14, 26 + j * 18, f"τ = {tau}", 11, col, 700))
    return "".join(res)


def viz_ecpp(t):
    lines = [
        [("// item 4 · keep the hot path in one cache line", t["dim"])],
        [("struct ", t["violet"]), ("alignas", t["cyan"]), ("(64) ", t["amber"]), ("Order ", t["text"]),
         ("{ u64 px, qty; u32 id; };", t["muted"])],
        [("static_assert", t["cyan"]), ("(sizeof(Order) == ", t["muted"]), ("64", t["amber"]), (");", t["muted"])],
        [("$ ", t["green"]), ("g++ -std=c++20 -O3 -march=native -flto -fno-rtti", t["text"])],
    ]
    out = [f'<rect x="0" y="-14" width="{VW}" height="{VH + 2}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}"/>']
    for i, ln in enumerate(lines):
        out.append(spans(14, 6 + i * 18, [(f"{i + 1} ", t["dim"])] + ln, size=11.5,
                         extra=f'class="slide" style="animation-delay:{0.2 + i * 0.15:.2f}s"'))
    return "".join(out)


def viz_learnml(t):
    doms = [("Classical ML", t["amber"]), ("Classical NLP", t["cyan"]), ("Classical RL", t["green"]),
            ("Classical CV", t["violet"]), ("Modern NLP & LLMs", t["amber2"]), ("Modern RL", t["green"]),
            ("Modern CV", t["cyan"])]
    out = [text(0, 0, "7 domains · ranked P0 → P3", 11, t["dim"], 700)]
    x, y = 0.0, 12
    for i, (d, col) in enumerate(doms):
        w = tw(d, 11.5) + 30
        if x + w > VW:
            x, y = 0.0, y + 32
        out.append(f'<g class="fade" style="animation-delay:{0.2 + i * 0.1:.1f}s">'
                   f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="24" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                   f'<circle cx="{x + 13:.1f}" cy="{y + 12}" r="3.5" fill="{col}"/>'
                   f'{text(x + 22, y + 16, d, 11.5, t["text"], 700)}</g>')
        x += w + 8
    return "".join(out)


def viz_raloud(t):
    out = [spans(0, 0, [("▸ ", t["amber"], 700), ("reading aloud · Kokoro-82M on CPU", t["dim"], 700)], size=11)]
    sentence = "“Nothing is sent to a cloud service.”"
    out.append(f'<rect x="0" y="10" width="{tw(sentence, 12) + 16:.1f}" height="22" rx="4" fill="{t["amber"]}" opacity=".16"/>')
    out.append(text(8, 25, sentence, 12, t["text"], 700))
    rnd = random.Random(3)
    n = 64
    bw = VW / n
    for i in range(n):
        h = 8 + abs(math.sin(i * 0.45)) * 22 + rnd.random() * 10
        out.append(f'<rect x="{i * bw:.1f}" y="{62 - h / 2:.1f}" width="{bw * 0.55:.1f}" height="{h:.1f}" rx="1.5" '
                   f'fill="{t["amber"] if i < 26 else t["border"]}" class="wave" '
                   f'style="animation-delay:-{rnd.random() * 1.1:.2f}s"/>')
    return "".join(out)


PROJECTS = [
    ("tick-ops", "01", "QUANT DATA · PYTHON", "tick-ops",
     "Arrow + Parquet + DuckDB tick-research stack benchmarked against pandas, Polars, ClickHouse & "
     "QuestDB — every timing gated by a correctness oracle.",
     viz_tickops, [("6.0×", "faster than pandas (Q5)", "amber"), ("1.05M", "book states verified", "green"),
                   ("6", "engines benchmarked", "cyan")]),
    ("mpmc", "02", "LOW LATENCY · C++20", "lock-free-mpmc-queue",
     "Vyukov-style bounded MPMC ring decoupling UDP feed I/O from parsing: cache-line aligned, "
     "allocation-free hot path, recvmmsg batching, pinned threads.",
     viz_mpmc, [("0.37µs", "p50 hand-off latency", "amber"), ("−99.97%", "p99 tail vs mutex", "green"),
                ("0", "futex syscalls", "cyan")]),
    ("derivs", "03", "DERIVATIVES · JAX", "derivatives-pricing",
     "Model-agnostic pricing & vol research engine: Black–Scholes, dividend-aware trees, Crank–Nicolson "
     "PDE, SVI surfaces and Dupire local vol — JIT-compiled.",
     viz_derivs, [("3", "pricing models", "amber"), ("5", "Greeks by exact autodiff", "green"),
                  ("0", "static arbitrage, checked", "cyan")]),
    ("ecpp", "04", "C++ · MECHANICAL SYMPATHY", "ecpp",
     "All 55 items of Effective C++ reworked for the HFT hot path: cache-line footprints, branch "
     "prediction, register pressure and compiler codegen.",
     viz_ecpp, [("55", "items reworked", "amber"), ("50", "final-boss interview Qs", "green"),
                ("-O3", "codegen-first lens", "cyan")]),
    ("learnml", "05", "ML · FIELD GUIDE", "learnml",
     "An ML interview field guide: topics ranked by how often they actually come up, each mapped to "
     "hand-picked blogs, tutorials and course notes.",
     viz_learnml, [("406", "topics", "amber"), ("7", "domains", "green"), ("3,000+", "curated resources", "cyan")]),
    ("raloud", "06", "BROWSER EXTENSION · LOCAL TTS", "r-aloud",
     "Reads web pages and PDFs aloud in Chrome & Firefox with open-source neural TTS running on your own "
     "machine. Sentence highlighting, gapless streaming.",
     viz_raloud, [("2.7×", "faster than real time", "amber"), ("~0.6s", "to first audio", "green"),
                  ("0", "bytes sent to a cloud", "cyan")]),
]

# ───────────────────────────────────────────────────────────── footer


def footer(t):
    W, H = 1280, 150
    b = [f"<defs>{amber_grad(t)}<linearGradient id='fa' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{t['amber']}' stop-opacity='.18'/>"
         f"<stop offset='1' stop-color='{t['amber']}' stop-opacity='0'/></linearGradient></defs>"]
    rnd = random.Random(11)
    pts, y = [], 70.0
    for i in range(129):
        y += rnd.gauss(-0.12, 3.2)
        y = min(max(y, 24), 100)
        pts.append((i * 10, y))
    d = "M" + " L".join(f"{x:.0f} {yy:.1f}" for x, yy in pts)
    L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    b.append(f'<path d="{d} L1280 110 L0 110Z" fill="url(#fa)" class="fade" style="animation-delay:1.5s"/>')
    b.append(f'<path d="{d}" stroke="url(#ag)" stroke-width="2" style="stroke-dasharray:{L:.0f};'
             f'stroke-dashoffset:{L:.0f};animation:draw 3s .2s ease-out forwards"/>')
    b.append(f'<line x1="0" y1="110.5" x2="{W}" y2="110.5" stroke="{t["border"]}"/>')
    b.append(spans(W / 2, 140, [("❯ ", t["amber"], 800), ("exit 0", t["text"], 700),
                                ("   ·   thanks for stopping by — PRs, ideas & alpha welcome", t["muted"])],
                   size=13, extra='text-anchor="middle"'))
    return document(W, H, "".join(b), BASE_CSS, "exit 0")


# ───────────────────────────────────────────────────────────── main

if __name__ == "__main__":
    for mode, t in THEMES.items():
        print(f"[{mode}]")
        write(f"hero-{mode}.svg", hero(t))
        write(f"fetch-{mode}.svg", fetch_card(t))
        for num, title, slug in SECTIONS:
            write(f"section-{slug}-{mode}.svg", section(t, num, title, slug))
        for key, num, kind, title, desc, viz, metrics in PROJECTS:
            write(f"card-{key}-{mode}.svg", card(t, num, kind, title, desc, viz, metrics))
        write(f"footer-{mode}.svg", footer(t))
