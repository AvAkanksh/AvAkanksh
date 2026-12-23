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
    "measure first, then make it fast",
]

TAPE = [
    ("TICK-OPS", "▲", "5.1× vs pandas on Q3", "green"),
    ("MPMC-QUEUE", "▼", "p99 -99.97%", "green"),
    ("HAND-OFF", "●", "p50 0.370µs", "cyan"),
    ("BOOK-RECON", "✓", "1,048,318 / 1,048,318", "green"),
    ("SVI", "▲", "arbitrage-free smiles", "green"),
    ("DUPIRE", "∂", "local vol via jax.grad", "amber"),
    ("LEARNML", "▲", "406 topics · 7 domains", "green"),
    ("R-ALOUD", "●", "local neural TTS · 0 cloud", "cyan"),
    ("ECPP", "▲", "55 items · -O3 -march=native", "green"),
    ("FUTEX", "▼", "0 syscalls on the hot path", "red"),
]


def candles(seed=None, n=42):
    """Deterministic walk; picks the first seed whose YTD return is a clean +10–15%."""
    if seed is None:
        seed = next(sd for sd in range(7, 500) if 1.10 <= (lambda c: c[-1][3] / c[0][0])(candles(sd, n)) <= 1.15
                    and min(x[2] for x in candles(sd, n)) > 80)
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
    b.append(spans(28, 29.5, [("◆ AKANKSH.AV", t["amber"], 800),
                              ("   │   QUANT · SYSTEMS · ML", t["muted"])], size=15))
    b.append(f'<circle cx="{W - 166}" cy="24.5" r="5" fill="{t["green"]}" class="pulse"/>')
    b.append(f'<circle cx="{W - 166}" cy="24.5" r="5" fill="none" stroke="{t["green"]}" class="ring"/>')
    b.append(text(W - 28, 29.5, "MARKET OPEN", 15, t["green"], 700, "end"))

    # left: whoami + name
    x0 = 60
    b.append(spans(x0, 112, [("❯ ", t["amber"], 700), ("whoami", t["muted"])], size=18))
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
    rs, ry = 24, 268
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
            f".t{i}{{animation:t{i} {period}s linear 1.2s infinite both}}"
            f".v{i}{{animation:v{i} {period}s step-end 1.2s infinite both}}"
        )
        b.append(f'<clipPath id="rc{i}"><rect x="{tx:.1f}" y="{ry - rs}" width="{w:.1f}" height="{rs * 1.4}" class="t{i}"/></clipPath>')
        b.append(f'<g clip-path="url(#rc{i})" class="role{i}">{text(tx, ry, role, rs, t["text"], 400)}</g>')
        b.append(f'<g class="v{i}"><g class="t{i}"><rect x="{tx + w + 2:.1f}" y="{ry - rs + 3}" '
                 f'width="{rs * ADV:.1f}" height="{rs * 1.05:.1f}" fill="{t["amber"]}" class="blink"/></g></g>')

    # chips
    cx = x0
    for label, col in [("MSR · IIT BOMBAY '27", t["amber"]), ("B.TECH EE · IIT TIRUPATI '22", t["cyan"])]:
        w = tw(label, 14) + 34
        b.append(f'<g class="fade" style="animation-delay:1.4s"><rect x="{cx}" y="298" width="{w:.0f}" height="34" rx="17" '
                 f'fill="{t["panel"]}" stroke="{t["border"]}"/>'
                 f'<circle cx="{cx + 16}" cy="315" r="3.5" fill="{col}"/>'
                 f'{text(cx + 26, 320, label, 14, t["text"], 700)}</g>')
        cx += w + 12

    # right: chart panel
    px, py, pw, ph = 700, 70, 530, 296
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>')
    cs = candles()
    k_ = 2048 / cs[-1][3]
    cs = [(o * k_, h * k_, l * k_, c * k_, v) for o, h, l, c, v in cs]
    pct = (cs[-1][3] / cs[0][0] - 1) * 100
    b.append(spans(px + 20, py + 31, [("$AKSH", t["text"], 800), (f"  {'▲' if pct >= 0 else '▼'} {cs[-1][3]:,.2f}", t["green" if pct >= 0 else "red"], 700),
                                      (f"  {pct:+.2f}%", t["green" if pct >= 0 else "red"])], size=16))
    tf = ["1D", "1W", "1M", "YTD"]
    rx_ = px + pw - 20
    for lab in reversed(tf):
        wlab = tw(lab, 13)
        if lab == "YTD":
            b.append(f'<rect x="{rx_ - wlab - 8:.1f}" y="{py + 14}" width="{wlab + 16:.1f}" height="24" rx="5" fill="{t["amber"]}" opacity=".15"/>')
        b.append(text(rx_ - wlab, py + 31, lab, 13, t["amber"] if lab == "YTD" else t["muted"], 700))
        rx_ -= wlab + 26
    b.append(f'<line x1="{px}" y1="{py + 46.5}" x2="{px + pw}" y2="{py + 46.5}" stroke="{t["border"]}"/>')

    cx0, cx1, cy0, cy1 = px + 20, px + pw - 78, py + 62, py + 212
    vy0, vy1 = py + 222, py + 266
    lo = min(c[2] for c in cs)
    hi = max(c[1] for c in cs)
    vmax = max(c[4] for c in cs)
    Y = lambda v: cy1 - (v - lo) / (hi - lo) * (cy1 - cy0)
    step = (cx1 - cx0) / len(cs)
    tick = next(st for st in (25, 50, 100, 200, 250, 500) if (hi - lo) / st <= 5)
    ly_last = Y(cs[-1][3])
    v_ = math.ceil(lo / tick) * tick
    while v_ <= hi:
        yy = Y(v_)
        b.append(f'<line x1="{cx0}" y1="{yy:.1f}" x2="{cx1}" y2="{yy:.1f}" stroke="{t["grid"]}" stroke-dasharray="2 4"/>')
        if abs(yy - ly_last) > 22:
            b.append(text(cx1 + 10, yy + 4.5, f"{v_:,.0f}", 13, t["dim"]))
        v_ += tick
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
             f'<rect x="{cx1 + 4}" y="{ly - 12:.1f}" width="66" height="24" rx="5" fill="{t["green"]}"/>'
             f'{text(cx1 + 37, ly + 5, f"{cs[-1][3]:,.0f}", 13, t["bg"], 800, "middle")}'
             f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.5" fill="{t["green"]}"/>'
             f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.5" fill="none" stroke="{t["green"]}" class="ring"/></g>')
    b.append(spans(px + 20, py + ph - 9, [("VOL ", t["dim"], 700), ("MA(7) ", t["amber"], 700),
                                          ("· not financial advice", t["dim"])], size=12))

    # ticker tape
    ty = 386
    b.append(f'<rect x="0" y="{ty}" width="{W}" height="{H - ty}" fill="{t["panel"]}"/>')
    b.append(f'<line x1="0" y1="{ty + .5}" x2="{W}" y2="{ty + .5}" stroke="{t["border"]}"/>')
    fs, x, items = 15, 0.0, []
    for sym, arrow, val, col in TAPE:
        items.append(spans(x, ty + 34, [(sym, t["text"], 800), (f" {arrow} ", t[col], 800), (val, t[col], 400),
                                        ("   ◆   ", t["dim"], 400)], size=fs))
        x += tw(f"{sym} {arrow} {val}   ◆   ", fs)
    seg = "".join(items)
    dur = x / 55
    b.append(f'<g class="tape"><g transform="translate(130 0)">{seg}'
             f'<g transform="translate({x:.1f} 0)">{seg}</g></g></g>')
    css.append(f"@keyframes tape{{to{{transform:translateX(-{x:.1f}px)}}}}.tape{{animation:tape {dur:.1f}s linear infinite}}")
    b.append(f'<rect x="0" y="{ty + 1}" width="120" height="{H - ty}" fill="{t["amber"]}"/>')
    b.append(text(60, ty + 34, "TAPE ▸", 15, t["bg"], 800, "middle"))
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
    ".blink,.pulse,.ring,.tape,[class^=t],[class^=v]{animation:none!important}"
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
    ("OS", "Manjaro Linux x86_64 (Arch-based)"),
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
    W, H = 1280, 570
    b = [f'<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="118" x2="0" y2="352">'
         f'<stop offset="0" stop-color="{t["amber"]}"/><stop offset="1" stop-color="{t["amber2"]}"/></linearGradient></defs>',
         frame(W, H, t, 14)]
    b.append(f'<path d="M1 15a14 14 0 0 1 14-14h{W - 30}a14 14 0 0 1 14 14v27H1z" fill="{t["panel"]}"/>')
    b.append(f'<line x1="0" y1="42.5" x2="{W}" y2="42.5" stroke="{t["border"]}"/>')
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        b.append(f'<circle cx="{26 + i * 20}" cy="21.5" r="6" fill="{c}"/>')
    b.append(text(W / 2, 26.5, "akanksh@iitb: ~ — zsh — 128×36", 14, t["muted"], 400, "middle"))

    def prompt(y, cmd, delay, cursor=False):
        out = spans(36, y, [("akanksh", t["green"], 700), ("@", t["muted"]), ("iitb", t["cyan"], 700),
                            (" ~ ", t["muted"]), ("❯ ", t["amber"], 800), (cmd, t["text"])], size=17,
                    extra=f'class="fade" style="animation-delay:{delay}s"')
        if cursor:
            cx = 36 + tw(f"akanksh@iitb ~ ❯ {cmd}", 17) + 2
            out += f'<rect x="{cx:.1f}" y="{y - 15}" width="10" height="19" fill="{t["amber"]}" class="blink"/>'
        return out

    b.append(prompt(80, "fastfetch --logo av --config quant.jsonc", 0.1))

    ls = 30
    for i, row in enumerate(LOGO):
        b.append(f'<text x="44" y="{150 + i * ls * 1.31:.1f}" font-size="{ls}" font-weight="700" fill="url(#lg)" '
                 f'xml:space="preserve" class="slide" style="animation-delay:{0.3 + i * 0.07:.2f}s">{esc(row)}</text>')
    # caption + palette under logo
    b.append(text(44, 396, "// tirupati → bombay → ?", 15, t["muted"], 400, extra='class="fade" style="animation-delay:1.2s"'))
    pal = [t["red"], t["amber2"], t["amber"], t["green"], t["cyan"], t["violet"], t["muted"], t["text"]]
    for i, c in enumerate(pal):
        b.append(f'<rect x="{44 + i * 38}" y="418" width="32" height="20" rx="3" fill="{c}" class="fade" '
                 f'style="animation-delay:{1.3 + i * 0.05:.2f}s"/>')

    ix, iy, lh = 390, 122, 30
    b.append(spans(ix, iy, [("akanksh", t["amber"], 800), ("@", t["muted"]), ("github", t["amber"], 800)], size=18,
                   extra='class="slide" style="animation-delay:.45s"'))
    b.append(text(ix, iy + 18, "─" * 14, 18, t["dim"], extra='class="slide" style="animation-delay:.5s"'))
    for i, (k, v) in enumerate(INFO):
        y = iy + 50 + i * lh
        b.append(spans(ix, y, [(f"{k:<10}", t["amber"], 700), (v, t["text"])], size=17,
                       extra=f'class="slide" style="animation-delay:{0.6 + i * 0.09:.2f}s"'))
    b.append(prompt(H - 30, "", 1.9, cursor=True))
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
    b.append(text(4, 43, num, 32, "url(#ag)", 800))
    b.append(spans(70, 42, [("// ", t["dim"], 700), (title, t["text"], 800)], size=26))
    x = 70 + tw("// " + title, 26) + 22
    b.append(f'<line x1="{x:.0f}" y1="33.5" x2="{W - 6}" y2="33.5" stroke="{t["dim"]}" '
             f'stroke-dasharray="1 7" stroke-linecap="round" stroke-width="2.5" opacity=".7"/>')
    return document(W, H, "".join(b), "", f"{num} {title}")


# ───────────────────────────────────────────────────────────── project cards

CW, CH = 620, 372
VW, VH = CW - 60, 104  # viz box


def wrap(s, size, width):
    return textwrap.wrap(s, int(width / (size * ADV)))


def card(t, num, kind, title, desc, viz, metrics):
    b = [f"<defs>{amber_grad(t)}</defs>", frame(CW, CH, t, 16, t["panel"])]
    b.append(spans(30, 44, [(num, t["amber"], 800), ("  /  ", t["dim"]), (kind, t["muted"], 700)], size=14))
    b.append(text(CW - 30, 45, "↗", 20, t["muted"], 700, "end"))
    b.append(text(30, 90, title, 30, t["text"], 800))
    lines = wrap(desc, 15, CW - 60)
    assert len(lines) <= 2, (title, lines)
    for i, line in enumerate(lines):
        b.append(text(30, 122 + i * 22, line, 15, t["muted"]))
    b.append(f'<g transform="translate(30 186)">{viz(t)}</g>')
    b.append(f'<line x1="30" y1="300.5" x2="{CW - 30}" y2="300.5" stroke="{t["border"]}"/>')
    colw = (CW - 60) / 3
    for i, (val, lab, col) in enumerate(metrics):
        x = 30 + i * colw
        b.append(text(x, 336, val, 27, t[col], 800))
        b.append(text(x, 358, lab, 13, t["muted"], 400))
    return document(CW, CH, "".join(b), BASE_CSS, title)


def viz_tickops(t):
    rows = [("DuckDB", 842, "842ms"), ("Polars", 935, "935ms"), ("ClickHouse", 1580, "1.58s"),
            ("pandas", 4330, "4.33s"), ("QuestDB", 6680, "6.68s")]
    out = [text(0, 0, "Q3 · order-book rebuild · lower is better", 13, t["dim"], 700)]
    lab_w, val_w = 96, 56
    for i, (name, v, lab) in enumerate(rows):
        y = 12 + i * 18.5
        w = (VW - lab_w - val_w) * v / 6680
        win = i == 0
        out.append(text(0, y + 11, name, 13, t["text"] if win else t["muted"], 700 if win else 400))
        out.append(f'<rect x="{lab_w}" y="{y}" width="{w:.1f}" height="13" rx="3" '
                   f'fill="{"url(#ag)" if win else t["muted"]}" opacity="{1 if win else .45}" class="bar" '
                   f'style="animation-delay:{0.2 + i * 0.12:.2f}s"/>')
        out.append(text(lab_w + w + 8, y + 11, lab, 13, t["amber"] if win else t["muted"], 700 if win else 400))
    return "".join(out)


def viz_mpmc(t):
    rows = [("p50", 2.314, 0.370), ("p99", 2500.479, 0.832), ("p99.9", 8614.824, 1.734)]
    lo, hi = -1, 4
    lab_w = 60
    X = lambda us: (math.log10(us) - lo) / (hi - lo) * (VW - lab_w - 80)
    out = [text(0, 0, "latency µs · log scale", 13, t["dim"], 700)]
    lx = VW - tw("mutex", 13) - tw("lock-free", 13) - 52
    out.append(f'<rect x="{lx:.0f}" y="-10" width="10" height="10" rx="2" fill="{t["red"]}"/>')
    out.append(text(lx + 15, 0, "mutex", 13, t["red"], 700))
    lx2 = lx + 15 + tw("mutex", 13) + 14
    out.append(f'<rect x="{lx2:.0f}" y="-10" width="10" height="10" rx="2" fill="{t["green"]}"/>')
    out.append(text(lx2 + 15, 0, "lock-free", 13, t["green"], 700))
    for i, (lab, base, lf) in enumerate(rows):
        y = 14 + i * 30
        out.append(text(0, y + 17, lab, 13, t["text"], 700))
        for j, (v, col) in enumerate([(base, t["red"]), (lf, t["green"])]):
            w = X(v)
            yy = y + j * 13
            out.append(f'<rect x="{lab_w}" y="{yy}" width="{w:.1f}" height="10" rx="2" fill="{col}" class="bar" '
                       f'style="animation-delay:{0.2 + i * 0.15 + j * 0.08:.2f}s"/>')
            out.append(text(lab_w + w + 7, yy + 10, f"{v:,.3f}", 12, col, 700))
    return "".join(out)


SVI = [(0.1, .0040, .040, -.40, .00, .08), (0.5, .0180, .080, -.35, .02, .15), (1.0, .0300, .110, -.30, .04, .22)]


def viz_derivs(t):
    out = [text(0, 0, "SVI implied-vol smiles · shared σ axis", 13, t["dim"], 700)]
    x0, x1, y0, y1 = 18, VW - 104, 14, 96
    cols = [t["amber"], t["cyan"], t["violet"]]
    vlo, vhi = 0.20, 0.65
    Yv = lambda v: y1 - (v - vlo) / (vhi - vlo) * (y1 - y0)
    out.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{t["border"]}"/>')
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{t["border"]}"/>')
    out.append(f'<line x1="{(x0 + x1) / 2}" y1="{y0}" x2="{(x0 + x1) / 2}" y2="{y1}" stroke="{t["border"]}" stroke-dasharray="2 3"/>')
    out.append(text(0, y0 + 10, "σ", 13, t["muted"], 700))
    out.append(text(x1 + 6, y1 + 4, "k", 13, t["muted"], 700))
    for j, (tau, a, bb, rho, m, s_) in enumerate(SVI):
        P = []
        for i in range(61):
            k = -0.6 + 1.2 * i / 60
            w = a + bb * (rho * (k - m) + math.sqrt((k - m) ** 2 + s_ * s_))
            P.append((x0 + (x1 - x0) * i / 60, Yv(math.sqrt(w / tau))))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in P)
        L = sum(math.dist(P[i], P[i + 1]) for i in range(len(P) - 1))
        out.append(f'<path d="{d}" stroke="{cols[j]}" stroke-width="2.2" style="stroke-dasharray:{L:.0f};'
                   f'stroke-dashoffset:{L:.0f};animation:draw 1.4s {0.2 + j * 0.25:.2f}s ease-out forwards"/>')
        for i in range(4, 60, 9):
            x, y = P[i]
            out.append(f'<circle cx="{x:.1f}" cy="{y + (2 if i % 2 else -2):.1f}" r="2.3" fill="{cols[j]}" opacity=".6" '
                       f'class="fade" style="animation-delay:{1.2 + j * 0.2:.1f}s"/>')
        out.append(text(x1 + 30, 30 + j * 22, f"τ = {tau}", 13, cols[j], 700))
    return "".join(out)


def viz_ecpp(t):
    lines = [
        [("// item 4 · keep the hot path in one cache line", t["dim"])],
        [("struct ", t["violet"]), ("alignas", t["cyan"]), ("(64) ", t["amber"]), ("Order ", t["text"]),
         ("{ u64 px, qty; u32 id; };", t["muted"])],
        [("static_assert", t["cyan"]), ("(sizeof(Order) == ", t["muted"]), ("64", t["amber"]), (");", t["muted"])],
        [("$ ", t["green"]), ("g++ -std=c++20 -O3 -march=native -flto", t["text"])],
    ]
    out = [f'<rect x="0" y="-14" width="{VW}" height="{VH + 8}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}"/>']
    for i, ln in enumerate(lines):
        out.append(spans(14, 12 + i * 23, [(f"{i + 1}  ", t["dim"])] + ln, size=13,
                         extra=f'class="slide" style="animation-delay:{0.2 + i * 0.15:.2f}s"'))
    return "".join(out)


def viz_learnml(t):
    doms = [("Classical ML", t["amber"]), ("Classical NLP", t["cyan"]), ("Classical RL", t["green"]),
            ("Classical CV", t["violet"]), ("Modern NLP & LLMs", t["amber2"]), ("Modern RL", t["green"]),
            ("Modern CV", t["cyan"])]
    out = [text(0, 0, "7 domains · each topic ranked P0 → P3", 13, t["dim"], 700)]
    x, y = 0.0, 14
    for i, (d, col) in enumerate(doms):
        w = tw(d, 13) + 34
        if x + w > VW:
            x, y = 0.0, y + 38
        out.append(f'<g class="fade" style="animation-delay:{0.2 + i * 0.1:.1f}s">'
                   f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                   f'<circle cx="{x + 15:.1f}" cy="{y + 14}" r="4" fill="{col}"/>'
                   f'{text(x + 25, y + 18.5, d, 13, t["text"], 700)}</g>')
        x += w + 9
    return "".join(out)


def viz_raloud(t):
    out = [spans(0, 0, [("▸ ", t["amber"], 700), ("now reading · Kokoro-82M on CPU", t["dim"], 700)], size=13)]
    sentence = "“Read web pages aloud in Chrome and Firefox.”"
    out.append(f'<rect x="0" y="12" width="{tw(sentence, 14) + 18:.1f}" height="26" rx="5" fill="{t["amber"]}" opacity=".16"/>')
    out.append(text(9, 30, sentence, 14, t["text"], 700))
    rnd = random.Random(3)
    n = 60
    bw = VW / n
    for i in range(n):
        h = 8 + abs(math.sin(i * 0.45)) * 26 + rnd.random() * 12
        out.append(f'<rect x="{i * bw:.1f}" y="{76 - h / 2:.1f}" width="{bw * 0.55:.1f}" height="{h:.1f}" rx="1.5" '
                   f'fill="{t["amber"] if i < 26 else t["muted"]}" opacity="{1 if i < 26 else .35}" class="wave" '
                   f'style="animation-delay:-{rnd.random() * 1.1:.2f}s"/>')
    return "".join(out)


PROJECTS = [
    ("tick-ops", "01", "QUANT DATA · PYTHON", "tick-ops",
     "Arrow + Parquet + DuckDB tick stack vs pandas, Polars, ClickHouse "
     "and QuestDB. Every timing gated by an oracle.",
     viz_tickops, [("5.1×", "vs pandas on Q3", "amber"), ("1.05M", "book states verified", "green"),
                   ("5", "engines, 1 oracle", "cyan")]),
    ("mpmc", "02", "LOW LATENCY · C++20", "lock-free-mpmc-queue",
     "Vyukov-style bounded MPMC ring for UDP feeds: cache-line aligned, allocation-free hot path, "
     "recvmmsg batching.",
     viz_mpmc, [("0.37µs", "p50 hand-off", "amber"), ("-99.97%", "p99 tail vs mutex", "green"),
                ("0", "futex syscalls", "cyan")]),
    ("derivs", "03", "DERIVATIVES · JAX", "derivatives-pricing",
     "JAX pricing engine: Black-Scholes, dividend-aware trees, Crank-Nicolson PDE, SVI surfaces and "
     "Dupire local vol.",
     viz_derivs, [("3", "pricing models", "amber"), ("5", "autodiff Greeks", "green"),
                  ("0", "static-arb violations", "cyan")]),
    ("ecpp", "04", "C++ · MECHANICAL SYMPATHY", "ecpp",
     "All 55 items of Effective C++ reworked for the HFT hot path: cache lines, branch prediction, "
     "register pressure.",
     viz_ecpp, [("55", "items reworked", "amber"), ("50", "interview deep-dives", "green"),
                ("C++20", "-O3 -march=native", "cyan")]),
    ("learnml", "05", "ML · FIELD GUIDE", "learnml",
     "ML interview field guide: topics ranked by how often they come up, each mapped to curated "
     "blogs, tutorials and notes.",
     viz_learnml, [("406", "topics", "amber"), ("7", "domains", "green"), ("3,000+", "curated resources", "cyan")]),
    ("raloud", "06", "BROWSER EXTENSION · LOCAL TTS", "r-aloud",
     "Reads web pages & PDFs aloud in Chrome and Firefox with neural TTS running on your own "
     "machine. No cloud.",
     viz_raloud, [("2.7×", "faster than real time", "amber"), ("~0.6s", "to first audio", "green"),
                  ("0", "cloud calls", "cyan")]),
]

# ───────────────────────────────────────────────────────────── footer


def footer(t):
    W, H = 1280, 112
    b = [f"<defs>{amber_grad(t)}<linearGradient id='fa' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{t['amber']}' stop-opacity='.2'/>"
         f"<stop offset='1' stop-color='{t['amber']}' stop-opacity='0'/></linearGradient></defs>"]
    rnd = random.Random(5)
    raw, p = [], 0.0
    for i in range(121):
        p += rnd.gauss(0.18, 1.0)
        raw.append(p)
    lo, hi = min(raw), max(raw)
    top, bot = 10, 64
    pts = [(10 + i * (W - 40) / 120, bot - (v - lo) / (hi - lo) * (bot - top)) for i, v in enumerate(raw)]
    d = "M" + " L".join(f"{x:.1f} {yy:.1f}" for x, yy in pts)
    L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    b.append(f'<path d="{d} L{pts[-1][0]:.1f} 72 L{pts[0][0]:.1f} 72Z" fill="url(#fa)" class="fade" style="animation-delay:1.8s"/>')
    b.append(f'<path d="{d}" stroke="url(#ag)" stroke-width="2.2" stroke-linejoin="round" style="stroke-dasharray:{L:.0f};'
             f'stroke-dashoffset:{L:.0f};animation:draw 2.6s .2s ease-out forwards"/>')
    ex, ey = pts[-1]
    b.append(f'<g class="fade" style="animation-delay:2.6s"><circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="{t["green"]}"/>'
             f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="none" stroke="{t["green"]}" class="ring"/></g>')
    b.append(f'<line x1="0" y1="72.5" x2="{W}" y2="72.5" stroke="{t["border"]}"/>')
    b.append(spans(W / 2, 104, [("❯ ", t["amber"], 800), ("exit 0", t["text"], 700),
                                ("   ·   thanks for stopping by, PRs and ideas welcome", t["muted"])],
                   size=17, extra='text-anchor="middle"'))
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
