#!/usr/bin/env python3
"""
Generate the Code x Security v2 Obsidian Bento SVG suite and README.md
for https://github.com/brounverma-tech/brounverma-tech

Run from repo root:
    python3 scripts/generate_readme.py
"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "code-security" / "v2"
OUT.mkdir(parents=True, exist_ok=True)

# Design tokens
BG = "#070c0b"          # Outer obsidian canvas
CARD_TOP = "#111c19"    # Card gradient start
CARD_BOT = "#0b1211"    # Card gradient end
BORDER = "#1e302a"      # Default hairline border
BORDER_HI = "#2e483f"   # Highlight border
TEXT = "#f2f5ef"        # Primary chalk white
MUTED = "#9eb0a9"       # Secondary sage grey
DIM = "#6c8079"         # Tertiary muted label
SURFACE = "#09100f"     # Inset terminal/UI surface

# Domain accents
LIME = "#a2ff78"        # Security Lab
LIME_BG = "#102418"
LIME_BD = "#2f5737"
LIME_INK = "#0c1c07"

BLUE = "#7ab3ff"        # Web & Platforms
BLUE_BG = "#0e1d30"
BLUE_BD = "#27476f"
BLUE_INK = "#071629"

VIOLET = "#c8a2ff"      # C Programming
VIOLET_BG = "#1a1428"
VIOLET_BD = "#423063"

AMBER = "#ffbe6b"       # Open Books & Notes
AMBER_BG = "#241a0d"
AMBER_BD = "#573f21"

CORAL = "#ff7c6e"       # Alert / failed log accent

FONT_SANS = "Arial, 'Liberation Sans', sans-serif"
FONT_MONO = "Consolas, 'Liberation Mono', monospace"

BASE_STYLE = """
<style>
  .sans{font-family:Arial,'Liberation Sans',sans-serif}
  .mono{font-family:Consolas,'Liberation Mono',monospace}
  .pulse{animation:pulse 3.2s ease-in-out infinite}
  .blink{animation:blink 1.3s steps(2,end) infinite}
  .trace{animation:trace 8s linear infinite}
  .scan{animation:scan 4.5s ease-in-out infinite}
  .float{transform-box:fill-box;transform-origin:center;animation:float 5.5s ease-in-out infinite}
  .radar{transform-box:fill-box;transform-origin:center;animation:spin 6s linear infinite}
  .bar1{transform-box:fill-box;transform-origin:bottom;animation:barP 2.8s ease-in-out infinite}
  .bar2{transform-box:fill-box;transform-origin:bottom;animation:barP 2.8s .35s ease-in-out infinite}
  .bar3{transform-box:fill-box;transform-origin:bottom;animation:barP 2.8s .7s ease-in-out infinite}
  .bar4{transform-box:fill-box;transform-origin:bottom;animation:barP 2.8s 1.05s ease-in-out infinite}
  .bar5{transform-box:fill-box;transform-origin:bottom;animation:barP 2.8s 1.4s ease-in-out infinite}
  @keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
  @keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
  @keyframes trace{to{stroke-dashoffset:-220}}
  @keyframes scan{0%,100%{transform:translateX(0)}50%{transform:translateX(190px)}}
  @keyframes float{0%,100%{transform:translateY(0) rotate(0deg)}50%{transform:translateY(-8px) rotate(10deg)}}
  @keyframes spin{to{transform:rotate(360deg)}}
  @keyframes barP{0%,100%{transform:scaleY(1);opacity:1}50%{transform:scaleY(.62);opacity:.72}}
  @media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
""".strip()


def esc(s: str) -> str:
    return escape(s, quote=True)


def write_svg(name: str, w: int, h: int, title: str, body: str, defs: str = "") -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
        f'<title>{esc(title)}</title>'
        f'<defs>'
        f'<linearGradient id="card" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="{CARD_TOP}"/>'
        f'<stop offset="100%" stop-color="{CARD_BOT}"/>'
        f'</linearGradient>'
        f'<linearGradient id="cardEdge" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#355248" stop-opacity="0.9"/>'
        f'<stop offset="40%" stop-color="{BORDER}" stop-opacity="0.9"/>'
        f'<stop offset="100%" stop-color="#14211d" stop-opacity="1"/>'
        f'</linearGradient>'
        f'<linearGradient id="surfaceGrad" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#0b1412"/>'
        f'<stop offset="100%" stop-color="#060a09"/>'
        f'</linearGradient>'
        f'{defs}'
        f'</defs>'
        f'{BASE_STYLE}'
        f'<rect width="{w}" height="{h}" fill="{BG}"/>'
        f'{body}'
        f'</svg>\n'
    )
    (OUT / name).write_text(svg, encoding="utf-8")


def card_rect(x: int, y: int, w: int, h: int, accent: str = LIME, rx: int = 16,
              glow_id: str | None = None, top_stripe: bool = True, border_color: str | None = None) -> str:
    parts = []
    if glow_id:
        parts.append(
            f'<clipPath id="cl_{glow_id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
        )
    parts.append(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="url(#card)" stroke="{border_color or "url(#cardEdge)"}" stroke-width="1.2"/>'
    )
    if glow_id:
        parts.append(
            f'<g clip-path="url(#cl_{glow_id})">'
            f'<ellipse cx="{x + w - 40}" cy="{y - 10}" rx="{int(w * 0.65)}" ry="{int(h * 0.65)}" '
            f'fill="url(#{glow_id})"/>'
            f'</g>'
        )
    if top_stripe:
        parts.append(
            f'<line x1="{x + rx}" y1="{y + 0.8}" x2="{x + min(w - rx, 110)}" y2="{y + 0.8}" '
            f'stroke="{accent}" stroke-width="2" stroke-linecap="round" opacity="0.9"/>'
        )
    return "".join(parts)


def glow_def(gid: str, color: str, opacity: str = "0.14") -> str:
    return (
        f'<radialGradient id="{gid}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{color}" stop-opacity="{opacity}"/>'
        f'<stop offset="100%" stop-color="{color}" stop-opacity="0"/>'
        f'</radialGradient>'
    )


def pill(x: int, y: int, label: str, fg: str, bg: str, bd: str, fs: int = 12,
         h: int = 24, pad_x: int = 10, rx: int = 6) -> tuple[str, int]:
    w = int(len(label) * fs * 0.64 + pad_x * 2)
    svg = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{bg}" stroke="{bd}" stroke-width="1"/>'
        f'<text class="mono" x="{x + w/2:.1f}" y="{y + h/2 + fs*0.35:.1f}" '
        f'fill="{fg}" font-size="{fs}" text-anchor="middle" letter-spacing="0.4">{esc(label)}</text>'
    )
    return svg, w


def arrow_chip(cx: int, cy: int, size: int, accent: str, bg: str, bd: str) -> str:
    x = cx - size // 2
    y = cy - size // 2
    return (
        f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{int(size*0.3)}" '
        f'fill="{bg}" stroke="{bd}" stroke-width="1"/>'
        f'<text class="sans" x="{cx}" y="{cy + 6}" fill="{accent}" '
        f'font-size="{int(size*0.52)}" font-weight="600" text-anchor="middle">↗</text>'
    )


# ---------------------------------------------------------------------------
# GRID MATH (all rows align cleanly at x=26 .. x=1174 on 1200px virtual grid)
#   Full-width: 1200px -> card x=26, w=1148
#   2-col:      600px  -> col0 x=26 w=566 | col1 x=8 w=566  (gutter 16px)
#   3-col:      400px  -> col0 x=26 w=372 | col1 x=14 w=372 | col2 x=2 w=372 (gutter 16px)
# ---------------------------------------------------------------------------
COL2 = [(26, 566), (8, 566)]
COL3 = [(26, 372), (14, 372), (2, 372)]


def build_dock() -> None:
    """Row 1: 3-column Quick Action Command Dock right below hero."""
    items = [
        ("action-brounstack.svg", "LIVE PLATFORM · 01", "BrounStack", "brounstack.in", BLUE, BLUE_BG, BLUE_BD, "g_bs"),
        ("action-indelvia.svg", "WEB STUDIO · 02", "Indelvia", "indelvia.com", BLUE, BLUE_BG, BLUE_BD, "g_in"),
        ("action-linkedin.svg", "CONNECT · 03", "LinkedIn", "People & ideas", LIME, LIME_BG, LIME_BD, "g_li"),
    ]
    h = 108
    for idx, (fname, kicker, title, sub, acc, bg, bd, gid) in enumerate(items):
        x, w = COL3[idx]
        defs = glow_def(gid, acc, "0.14")
        body = (
            card_rect(x, 14, w, 82, accent=acc, rx=14, glow_id=gid)
            + f'<circle class="pulse" cx="{x + 26}" cy="38" r="3.5" fill="{acc}"/>'
            + f'<text class="mono" x="{x + 38}" y="42" fill="{acc}" font-size="11.5" letter-spacing="1.2">{esc(kicker)}</text>'
            + f'<text class="sans" x="{x + 22}" y="73" fill="{TEXT}" font-size="23" font-weight="700">{esc(title)}</text>'
            + f'<text class="mono" x="{x + 22 + len(title)*13.2 + 8}" y="71" fill="{DIM}" font-size="12.5">{esc(sub)}</text>'
            + arrow_chip(x + w - 34, 55, 36, acc, bg, bd)
        )
        # Mobile: extra bold, minimal subtitle for crisp readability at ~125px
        m_body = (
            card_rect(x, 10, w, 88, accent=acc, rx=16, glow_id=gid)
            + f'<text class="mono" x="{x + w/2}" y="40" fill="{acc}" font-size="15" font-weight="700" text-anchor="middle" letter-spacing="1">OPEN ↗</text>'
            + f'<text class="sans" x="{x + w/2}" y="74" fill="{TEXT}" font-size="30" font-weight="700" text-anchor="middle">{esc(title)}</text>'
        )
        # Correct sub-text spacing cleanly using fixed offset or anchor
        # Better: right-align sub-text or compute safely
        sub_x = x + w - 62
        body = (
            card_rect(x, 14, w, 82, accent=acc, rx=14, glow_id=gid)
            + f'<circle class="pulse" cx="{x + 26}" cy="37" r="3.5" fill="{acc}"/>'
            + f'<text class="mono" x="{x + 38}" y="41" fill="{acc}" font-size="11.5" letter-spacing="1.2">{esc(kicker)}</text>'
            + f'<text class="sans" x="{x + 22}" y="74" fill="{TEXT}" font-size="24" font-weight="700">{esc(title)}</text>'
            + f'<text class="mono" x="{sub_x}" y="72" fill="{DIM}" font-size="12" text-anchor="end">{esc(sub)}</text>'
            + arrow_chip(x + w - 32, 55, 34, acc, bg, bd)
        )
        write_svg(fname, 400, h, f"{title} — {sub}", body, defs)
        write_svg(fname.replace(".svg", "-mobile.svg"), 400, h, f"{title} — {sub}", m_body, defs)


def build_identity_bento() -> None:
    """Row 2: 2-column Identity Bio + Verified KPIs | Live Terminal whoami."""
    h = 310
    # Left: About + 4 real KPI tiles
    x, w = COL2[0]
    defs_l = glow_def("g_about", LIME, "0.10")
    kpis = [
        ("14", "PUBLIC REPOS", LIME),
        ("06", "SECURITY TOOLS", LIME),
        ("04", "OPEN BOOKS", AMBER),
        ("02", "LIVE SITES", BLUE),
    ]
    kpi_svgs = []
    kw = 122
    kgap = 10
    kx0 = x + 24
    for i, (num, label, col) in enumerate(kpis):
        kx = kx0 + i * (kw + kgap)
        kpi_svgs.append(
            f'<rect x="{kx}" y="206" width="{kw}" height="74" rx="10" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>'
            f'<text class="sans" x="{kx + 14}" y="242" fill="{col}" font-size="28" font-weight="700">{num}</text>'
            f'<text class="mono" x="{kx + 14}" y="264" fill="{MUTED}" font-size="10.2" letter-spacing="0.8">{label}</text>'
        )
    left = (
        card_rect(x, 8, w, 294, accent=LIME, rx=16, glow_id="g_about")
        + f'<text class="mono" x="{x + 26}" y="44" fill="{LIME}" font-size="12" letter-spacing="1.6">THE PERSON BEHIND THE PROJECTS</text>'
        + f'<text class="sans" x="{x + 26}" y="86" fill="{TEXT}" font-size="33" font-weight="700">Two worlds. <tspan fill="{LIME}">One mindset.</tspan></text>'
        + f'<text class="sans" x="{x + 26}" y="128" fill="{MUTED}" font-size="16.5">BCA student and recruitment professional building</text>'
        + f'<text class="sans" x="{x + 26}" y="153" fill="{MUTED}" font-size="16.5">thoughtful web experiences and practical Python</text>'
        + f'<text class="sans" x="{x + 26}" y="178" fill="{MUTED}" font-size="16.5">security tools — learning in public every day.</text>'
        + "".join(kpi_svgs)
    )
    write_svg("about-bento.svg", 600, h, "Broun Verma — Two worlds, one mindset. 14 public repos, 6 security tools, 4 open books, 2 live sites.", left, defs_l)

    # Right: Sleek Terminal Card
    x, w = COL2[1]
    defs_r = glow_def("g_term", BLUE, "0.10")
    term_lines = [
        (LIME, "broun@lab", "~ $ ", TEXT, "cat profile.json"),
        (DIM, "  {", "", "", ""),
        (BLUE, '    "role"', ": ", TEXT, '"Recruiter · BCA Student",'),
        (BLUE, '    "base"', ": ", TEXT, '"Lakhimpur Kheri, IN",'),
        (BLUE, '    "focus"', ": ", LIME, '["Web Dev", "Cybersecurity"],'),
        (BLUE, '    "stack"', ": ", TEXT, '["Python", "C", "TS", "React"],'),
        (BLUE, '    "ships"', ": ", AMBER, '["BrounStack", "Indelvia"],'),
        (BLUE, '    "status"', ": ", LIME, '"● building &amp; learning"'),
        (DIM, "  }", "", "", ""),
    ]
    rows_svg = []
    ty = 82
    for c1, t1, sep, c2, t2 in term_lines:
        if sep:
            rows_svg.append(
                f'<text class="mono" x="{x + 28}" y="{ty}" font-size="13.5" xml:space="preserve">'
                f'<tspan fill="{c1}">{t1}</tspan><tspan fill="{DIM}">{sep}</tspan><tspan fill="{c2}">{t2}</tspan></text>'
            )
        else:
            rows_svg.append(
                f'<text class="mono" x="{x + 28}" y="{ty}" fill="{c1}" font-size="13.5" xml:space="preserve">{t1}</text>'
            )
        ty += 22.5
    right = (
        card_rect(x, 8, w, 294, accent=BLUE, rx=16, glow_id="g_term")
        # Terminal chrome header
        + f'<rect x="{x + 1}" y="9" width="{w - 2}" height="42" rx="15" fill="#0d1715"/>'
        + f'<rect x="{x + 1}" y="34" width="{w - 2}" height="17" fill="#0d1715"/>'
        + f'<line x1="{x + 1}" y1="51" x2="{x + w - 1}" y2="51" stroke="{BORDER}" stroke-width="1"/>'
        + f'<circle cx="{x + 26}" cy="30" r="5" fill="#ff5f56" opacity="0.85"/>'
        + f'<circle cx="{x + 44}" cy="30" r="5" fill="#ffbd2e" opacity="0.85"/>'
        + f'<circle cx="{x + 62}" cy="30" r="5" fill="#27c93f" opacity="0.85"/>'
        + f'<text class="mono" x="{x + w/2}" y="34" fill="{DIM}" font-size="12" text-anchor="middle">broun@lab:~ — zsh</text>'
        + "".join(rows_svg)
        + f'<text class="mono" x="{x + 28}" y="281" font-size="13.5" fill="{LIME}">broun@lab</text>'
        + f'<text class="mono" x="{x + 108}" y="281" font-size="13.5" fill="{DIM}">~ $</text>'
        + f'<rect class="blink" x="{x + 142}" y="268" width="9" height="16" rx="1.5" fill="{LIME}"/>'
    )
    write_svg("terminal-whoami.svg", 600, h, "Terminal card showing Broun Verma profile summary.", right, defs_r)


def build_code_interface() -> None:
    """Row 3: Upgraded Code <-> Interface + Security Shield Split Showcase."""
    w, h = 1200, 390
    defs = (
        glow_def("g_ci1", LIME, "0.10")
        + glow_def("g_ci2", BLUE, "0.12")
        + '<linearGradient id="mintCard" x1="0" y1="0" x2="1" y2="1">'
        + '<stop offset="0%" stop-color="#e8eedb"/>'
        + '<stop offset="100%" stop-color="#c3e6b0"/>'
        + '</linearGradient>'
    )
    cx, cw = 26, 1148
    cy, ch = 10, 368

    code_lines = [
        ("01", '<tspan fill="#d4b3ff">export const </tspan><tspan fill="#f2f5ef">builder = {</tspan>'),
        ("02", '<tspan fill="#9eb0a9">  name: </tspan><tspan fill="#a2ff78">\'Broun Verma\'</tspan><tspan fill="#9eb0a9">,</tspan>'),
        ("03", '<tspan fill="#9eb0a9">  tracks: [</tspan><tspan fill="#7ab3ff">\'web\'</tspan><tspan fill="#9eb0a9">, </tspan><tspan fill="#a2ff78">\'security\'</tspan><tspan fill="#9eb0a9">],</tspan>'),
        ("04", '<tspan fill="#9eb0a9">  toolkit: [</tspan><tspan fill="#ffbe6b">\'Python\'</tspan><tspan fill="#9eb0a9">, </tspan><tspan fill="#ffbe6b">\'C\'</tspan><tspan fill="#9eb0a9">, </tspan><tspan fill="#ffbe6b">\'React\'</tspan><tspan fill="#9eb0a9">],</tspan>'),
        ("05", '<tspan fill="#9eb0a9">  principle: </tspan><tspan fill="#a2ff78">\'build it, then secure it\'</tspan>'),
        ("06", '<tspan fill="#f2f5ef">};</tspan>'),
        ("07", ''),
        ("08", '<tspan fill="#6c8079">// learn by shipping real tools</tspan>'),
        ("09", '<tspan fill="#7ab3ff">verifyIntegrity</tspan><tspan fill="#f2f5ef">(builder, </tspan><tspan fill="#a2ff78">\'SHA-256\'</tspan><tspan fill="#f2f5ef">);</tspan>'),
    ]
    code_svg = []
    # Highlight active bar cycling quietly
    code_svg.append(
        f'<rect class="pulse" x="{cx + 16}" y="140" width="548" height="26" rx="4" fill="{LIME}" fill-opacity="0.06"/>'
    )
    ly = 98
    for num, content in code_lines:
        code_svg.append(f'<text class="mono" x="{cx + 28}" y="{ly}" fill="#4d625b" font-size="13.5">{num}</text>')
        if content:
            code_svg.append(f'<text class="mono" x="{cx + 62}" y="{ly}" font-size="14.5" xml:space="preserve">{content}</text>')
        ly += 27

    # Right side: crisp browser preview card
    bx, by, bw, bh = cx + 610, cy + 62, 508, 250
    browser = (
        f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="12" fill="url(#mintCard)"/>'
        f'<rect x="{bx}" y="{by}" width="{bw}" height="32" rx="12" fill="#d3dec7"/>'
        f'<rect x="{bx}" y="{by + 18}" width="{bw}" height="14" fill="#d3dec7"/>'
        f'<circle cx="{bx + 18}" cy="{by + 16}" r="4" fill="#829978"/>'
        f'<circle cx="{bx + 32}" cy="{by + 16}" r="4" fill="#829978"/>'
        f'<circle cx="{bx + 46}" cy="{by + 16}" r="4" fill="#829978"/>'
        f'<rect x="{bx + 130}" y="{by + 7}" width="248" height="18" rx="9" fill="#e6eddc"/>'
        f'<text class="mono" x="{bx + 254}" y="{by + 20}" fill="#354a2e" font-size="10.5" text-anchor="middle">brounstack.in / design-demo</text>'
        f'<text class="sans" x="{bx + 28}" y="{by + 92}" fill="#142411" font-size="38" font-weight="700">Ideas become</text>'
        f'<text class="sans" x="{bx + 28}" y="{by + 136}" fill="#142411" font-size="38" font-weight="700">interfaces.</text>'
        f'<text class="sans" x="{bx + 28}" y="{by + 168}" fill="#3f5737" font-size="15">A little curiosity. A lot of iteration.</text>'
        f'<rect x="{bx + 28}" y="{by + 190}" width="160" height="34" rx="8" fill="#182b15"/>'
        f'<text class="sans" x="{bx + 108}" y="{by + 212}" fill="#e9f2df" font-size="13.5" font-weight="600" text-anchor="middle">Built to explore →</text>'
        # Floating geometric accent
        f'<rect class="float" x="{bx + 422}" y="{by + 126}" width="44" height="44" rx="10" fill="none" stroke="#395c2d" stroke-width="2.2"/>'
        # Floating security seal chip overlapping bottom-right corner
        f'<rect x="{bx + 298}" y="{by + 204}" width="194" height="32" rx="8" fill="#0b1512" stroke="{LIME_BD}" stroke-width="1.2"/>'
        f'<circle class="pulse" cx="{bx + 314}" cy="{by + 220}" r="3.5" fill="{LIME}"/>'
        f'<text class="mono" x="{bx + 326}" y="{by + 224}" fill="{LIME}" font-size="11" letter-spacing="0.6">DESIGN DEMO · NOT LIVE</text>'
    )

    body = (
        card_rect(cx, cy, cw, ch, accent=LIME, rx=18, glow_id="g_ci1")
        + f'<clipPath id="cl_ci_all"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18"/></clipPath>'
        + f'<g clip-path="url(#cl_ci_all)">'
        + f'<ellipse cx="{cx + cw - 120}" cy="{cy + ch - 40}" rx="360" ry="220" fill="url(#g_ci2)"/>'
        # Header bar
        + f'<rect x="{cx}" y="{cy}" width="{cw}" height="46" fill="#0d1715"/>'
        + f'<line x1="{cx}" y1="{cy + 46}" x2="{cx + cw}" y2="{cy + 46}" stroke="{BORDER}" stroke-width="1"/>'
        + f'<circle cx="{cx + 26}" cy="{cy + 23}" r="4.5" fill="{LIME}"/>'
        + f'<text class="mono" x="{cx + 40}" y="{cy + 27}" fill="{MUTED}" font-size="12.5">builder.ts</text>'
        + f'<text class="mono" x="{cx + 128}" y="{cy + 27}" fill="{DIM}" font-size="12.5">/ CODE × INTERFACE PREVIEW</text>'
        + f'<text class="mono" x="{cx + cw - 24}" y="{cy + 27}" fill="{DIM}" font-size="11.5" text-anchor="end">ILLUSTRATIVE DEMO</text>'
        # Vertical splitter
        + f'<line x1="{cx + 584}" y1="{cy + 46}" x2="{cx + 584}" y2="{cy + ch - 44}" stroke="{BORDER}" stroke-width="1"/>'
        + "".join(code_svg)
        + browser
        # Bottom status bar
        + f'<line x1="{cx}" y1="{cy + ch - 44}" x2="{cx + cw}" y2="{cy + ch - 44}" stroke="{BORDER}" stroke-width="1"/>'
        + f'<circle class="pulse" cx="{cx + 26}" cy="{cy + ch - 22}" r="4" fill="{LIME}"/>'
        + f'<text class="mono" x="{cx + 40}" y="{cy + ch - 18}" fill="{MUTED}" font-size="12" letter-spacing="1.2">BUILD. SECURE. LEARN. ITERATE.</text>'
        + f'<text class="mono" x="{cx + cw - 42}" y="{cy + ch - 18}" fill="{DIM}" font-size="11.5" text-anchor="end">UTF-8  ·  CODE × SECURITY</text>'
        + f'<rect class="blink" x="{cx + cw - 30}" y="{cy + ch - 31}" width="8" height="17" rx="1.5" fill="{LIME}"/>'
        + f'</g>'
    )
    write_svg("code-interface-v2.svg", w, h, "Code meets interface design — illustrative split editor and website preview.", body, defs)


def build_section_header(fname: str, num: str, kicker: str, title: str, right_tag: str, accent: str) -> None:
    w, h = 1200, 96
    body = (
        f'<text class="mono" x="28" y="42" fill="{accent}" font-size="13" font-weight="700" letter-spacing="1.6">{esc(num)} / {esc(kicker)}</text>'
        + f'<text class="sans" x="28" y="79" fill="{TEXT}" font-size="33" font-weight="700">{esc(title)}</text>'
        + f'<line class="trace" x1="780" y1="38" x2="965" y2="38" stroke="{accent}" stroke-width="1.6" stroke-dasharray="8 8" opacity="0.55"/>'
        + f'<text class="mono" x="1172" y="42" fill="{DIM}" font-size="12" text-anchor="end" letter-spacing="1.1">{esc(right_tag)}</text>'
        + f'<line x1="28" y1="94" x2="1172" y2="94" stroke="{BORDER}" stroke-width="1"/>'
    )
    write_svg(fname, w, h, f"{num} / {kicker} — {title}", body)


def build_security_cards() -> None:
    """Section 01: 3 flagship cards with custom micro-UIs + 3 compact secondary cards."""
    # Top row: 3 flagship cards (height 358)
    h = 358
    cw_inner = 324

    # 1. Log File Analyzer — animated IP failure bar chart
    x, w = COL3[0]
    p1, pw1 = pill(x + 24, 294, "PYTHON", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    p2, _ = pill(x + 24 + pw1 + 8, 294, "LOG ANALYSIS", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    micro_log = (
        f'<rect x="{x + 24}" y="198" width="{cw_inner}" height="78" rx="10" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>'
        f'<text class="mono" x="{x + 36}" y="218" fill="{DIM}" font-size="10.5">auth.log — failed attempts (demo)</text>'
        f'<text class="mono" x="{x + cw_inner + 12}" y="218" fill="{CORAL}" font-size="10.5" text-anchor="end">FLAGGED</text>'
        # Bars
        f'<rect class="bar1" x="{x + 38}" y="246" width="18" height="20" rx="2" fill="{LIME}" opacity="0.5"/>'
        f'<rect class="bar2" x="{x + 64}" y="238" width="18" height="28" rx="2" fill="{LIME}" opacity="0.7"/>'
        f'<rect class="bar3" x="{x + 90}" y="226" width="18" height="40" rx="2" fill="{CORAL}"/>'
        f'<rect class="bar4" x="{x + 116}" y="249" width="18" height="17" rx="2" fill="{LIME}" opacity="0.45"/>'
        f'<rect class="bar5" x="{x + 142}" y="232" width="18" height="34" rx="2" fill="{AMBER}"/>'
        # Right mini labels
        f'<text class="mono" x="{x + 180}" y="238" fill="{MUTED}" font-size="10.5">10.0.0.42</text>'
        f'<text class="mono" x="{x + cw_inner + 12}" y="238" fill="{CORAL}" font-size="10.5" text-anchor="end">14× FAIL</text>'
        f'<text class="mono" x="{x + 180}" y="256" fill="{MUTED}" font-size="10.5">10.0.0.17</text>'
        f'<text class="mono" x="{x + cw_inner + 12}" y="256" fill="{LIME}" font-size="10.5" text-anchor="end">2× OK</text>'
    )
    b1 = (
        card_rect(x, 12, w, 332, accent=LIME, rx=16, glow_id="gs1")
        + f'<text class="mono" x="{x + 24}" y="48" fill="{LIME}" font-size="12" letter-spacing="1.2">SEC / 01</text>'
        + arrow_chip(x + w - 34, 44, 30, LIME, LIME_BG, LIME_BD)
        + f'<text class="sans" x="{x + 24}" y="90" fill="{TEXT}" font-size="24" font-weight="700">Security Log Analyzer</text>'
        + f'<text class="sans" x="{x + 24}" y="124" fill="{MUTED}" font-size="15">Parse auth logs, track IP activity,</text>'
        + f'<text class="sans" x="{x + 24}" y="147" fill="{MUTED}" font-size="15">and flag repeated failed login</text>'
        + f'<text class="sans" x="{x + 24}" y="170" fill="{MUTED}" font-size="15">attempts automatically.</text>'
        + micro_log + p1 + p2
        + f'<text class="mono" x="{x + w - 24}" y="310" fill="{LIME}" font-size="11.5" text-anchor="end">REPO ↗</text>'
    )
    write_svg("card-sec-log.svg", 400, h, "Security Log Analyzer — Python auth log analysis tool.", b1, glow_def("gs1", LIME))

    # 2. File Integrity Checker — animated SHA-256 hash diff preview
    x, w = COL3[1]
    p1, pw1 = pill(x + 24, 294, "PYTHON", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    p2, _ = pill(x + 24 + pw1 + 8, 294, "SHA-256", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    micro_hash = (
        f'<rect x="{x + 24}" y="198" width="{cw_inner}" height="78" rx="10" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>'
        f'<text class="mono" x="{x + 36}" y="218" fill="{DIM}" font-size="10.5">baseline check (illustrative)</text>'
        f'<circle cx="{x + 41}" cy="238" r="3.5" fill="{LIME}"/>'
        f'<text class="mono" x="{x + 52}" y="242" fill="{TEXT}" font-size="11">app.conf</text>'
        f'<text class="mono" x="{x + 128}" y="242" fill="{DIM}" font-size="11">9f86d08...e2f1</text>'
        f'<text class="mono" x="{x + cw_inner + 12}" y="242" fill="{LIME}" font-size="10.5" text-anchor="end">MATCH</text>'
        f'<circle class="pulse" cx="{x + 41}" cy="259" r="3.5" fill="{CORAL}"/>'
        f'<text class="mono" x="{x + 52}" y="263" fill="{TEXT}" font-size="11">keys.txt</text>'
        f'<text class="mono" x="{x + 128}" y="263" fill="{CORAL}" font-size="11">a14c7b0...889d</text>'
        f'<text class="mono" x="{x + cw_inner + 12}" y="263" fill="{CORAL}" font-size="10.5" text-anchor="end">CHANGED</text>'
    )
    b2 = (
        card_rect(x, 12, w, 332, accent=LIME, rx=16, glow_id="gs2")
        + f'<text class="mono" x="{x + 24}" y="48" fill="{LIME}" font-size="12" letter-spacing="1.2">SEC / 02</text>'
        + arrow_chip(x + w - 34, 44, 30, LIME, LIME_BG, LIME_BD)
        + f'<text class="sans" x="{x + 24}" y="90" fill="{TEXT}" font-size="24" font-weight="700">File Integrity Checker</text>'
        + f'<text class="sans" x="{x + 24}" y="124" fill="{MUTED}" font-size="15">Detect file tampering fast by</text>'
        + f'<text class="sans" x="{x + 24}" y="147" fill="{MUTED}" font-size="15">comparing SHA-256 hashes against</text>'
        + f'<text class="sans" x="{x + 24}" y="170" fill="{MUTED}" font-size="15">a saved trusted baseline.</text>'
        + micro_hash + p1 + p2
        + f'<text class="mono" x="{x + w - 24}" y="310" fill="{LIME}" font-size="11.5" text-anchor="end">REPO ↗</text>'
    )
    write_svg("card-sec-integrity.svg", 400, h, "File Integrity Checker — SHA-256 hashing tool.", b2, glow_def("gs2", LIME))

    # 3. Network Port Scanner — mini radar + localhost port matrix
    x, w = COL3[2]
    p1, pw1 = pill(x + 24, 294, "PYTHON", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    p2, _ = pill(x + 24 + pw1 + 8, 294, "TCP / NET", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    micro_scan = (
        f'<rect x="{x + 24}" y="198" width="{cw_inner}" height="78" rx="10" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>'
        # Tiny animated radar circle on left
        f'<circle cx="{x + 64}" cy="237" r="24" fill="#0d1d17" stroke="#254230" stroke-width="1"/>'
        f'<circle cx="{x + 64}" cy="237" r="14" fill="none" stroke="#254230" stroke-width="1"/>'
        f'<line class="radar" x1="{x + 64}" y1="237" x2="{x + 86}" y2="225" stroke="{LIME}" stroke-width="2" stroke-linecap="round"/>'
        f'<circle class="pulse" cx="{x + 73}" cy="229" r="2.8" fill="{LIME}"/>'
        f'<circle cx="{x + 56}" cy="245" r="2" fill="{BLUE}"/>'
        # Port grid on right
        f'<rect x="{x + 106}" y="211" width="106" height="22" rx="5" fill="{LIME_BG}" stroke="{LIME_BD}"/>'
        f'<text class="mono" x="{x + 159}" y="226" fill="{LIME}" font-size="10.5" text-anchor="middle">:22  OPEN</text>'
        f'<rect x="{x + 220}" y="211" width="114" height="22" rx="5" fill="{LIME_BG}" stroke="{LIME_BD}"/>'
        f'<text class="mono" x="{x + 277}" y="226" fill="{LIME}" font-size="10.5" text-anchor="middle">:80  OPEN</text>'
        f'<rect x="{x + 106}" y="241" width="106" height="22" rx="5" fill="{LIME_BG}" stroke="{LIME_BD}"/>'
        f'<text class="mono" x="{x + 159}" y="256" fill="{LIME}" font-size="10.5" text-anchor="middle">:443 OPEN</text>'
        f'<rect x="{x + 220}" y="241" width="114" height="22" rx="5" fill="#101817" stroke="{BORDER}"/>'
        f'<text class="mono" x="{x + 277}" y="256" fill="{DIM}" font-size="10.5" text-anchor="middle">:8080 CLOSED</text>'
    )
    b3 = (
        card_rect(x, 12, w, 332, accent=LIME, rx=16, glow_id="gs3")
        + f'<text class="mono" x="{x + 24}" y="48" fill="{LIME}" font-size="12" letter-spacing="1.2">SEC / 03</text>'
        + arrow_chip(x + w - 34, 44, 30, LIME, LIME_BG, LIME_BD)
        + f'<text class="sans" x="{x + 24}" y="90" fill="{TEXT}" font-size="24" font-weight="700">Network Port Scanner</text>'
        + f'<text class="sans" x="{x + 24}" y="124" fill="{MUTED}" font-size="15">Explore TCP handshakes and map</text>'
        + f'<text class="sans" x="{x + 24}" y="147" fill="{MUTED}" font-size="15">open ports on localhost in a safe</text>'
        + f'<text class="sans" x="{x + 24}" y="170" fill="{MUTED}" font-size="15">learning environment.</text>'
        + micro_scan + p1 + p2
        + f'<text class="mono" x="{x + w - 24}" y="310" fill="{LIME}" font-size="11.5" text-anchor="end">REPO ↗</text>'
    )
    write_svg("card-sec-scanner.svg", 400, h, "Network Port Scanner — Python TCP port scanner.", b3, glow_def("gs3", LIME))

    # Bottom row: 3 compact security lab cards (height 156)
    ch2 = 156
    compact = [
        (
            "card-sec-pwcheck.svg",
            "SEC / 04",
            "Password Strength",
            "Evaluate passwords against rules",
            "PYTHON · RULES",
            # Strength bar micro visual
            lambda x, w: (
                f'<rect x="{x + 24}" y="114" width="38" height="6" rx="3" fill="{CORAL}"/>'
                f'<rect x="{x + 68}" y="114" width="38" height="6" rx="3" fill="{AMBER}"/>'
                f'<rect x="{x + 112}" y="114" width="38" height="6" rx="3" fill="{LIME}"/>'
                f'<rect x="{x + 156}" y="114" width="38" height="6" rx="3" fill="{LIME}" opacity="0.32"/>'
            ),
        ),
        (
            "card-sec-pwgen.svg",
            "SEC / 05",
            "Password Generator",
            "Cryptographically random secrets",
            "PYTHON · ENTROPY",
            lambda x, w: (
                f'<text class="mono" x="{x + 24}" y="121" fill="{LIME}" font-size="12" letter-spacing="1.4">xK9#mP2!qR7$vL</text>'
            ),
        ),
        (
            "card-sec-linux.svg",
            "SEC / 06",
            "Linux Audit Tool",
            "Users, perms, services &amp; sysinfo",
            "LINUX · AUDIT",
            lambda x, w: (
                f'<text class="mono" x="{x + 24}" y="121" fill="{LIME}" font-size="11.5">✓ perms   ✓ ports   ✓ users</text>'
            ),
        ),
    ]
    for idx, (fname, kicker, title, desc, tag, micro_fn) in enumerate(compact):
        x, w = COL3[idx]
        body = (
            card_rect(x, 6, w, 140, accent=LIME, rx=14, glow_id=f"gsc{idx}")
            + f'<text class="mono" x="{x + 24}" y="34" fill="{LIME}" font-size="11" letter-spacing="1.2">{kicker}</text>'
            + arrow_chip(x + w - 32, 32, 26, LIME, LIME_BG, LIME_BD)
            + f'<text class="sans" x="{x + 24}" y="68" fill="{TEXT}" font-size="21" font-weight="700">{esc(title)}</text>'
            + f'<text class="sans" x="{x + 24}" y="94" fill="{MUTED}" font-size="14">{desc}</text>'
            + micro_fn(x, w)
            + f'<text class="mono" x="{x + w - 24}" y="121" fill="{DIM}" font-size="10.2" text-anchor="end">{esc(tag)}</text>'
        )
        write_svg(fname, 400, ch2, f"{title} — {desc}", body, glow_def(f"gsc{idx}", LIME, "0.09"))


def build_web_cards() -> None:
    """Section 02: 3-column Electric Cobalt Live Web Showcase with mini browser wireframes."""
    h = 336
    cw_inner = 324

    # 1. BrounStack
    x, w = COL3[0]
    p1, pw1 = pill(x + 24, 276, "PLATFORM", BLUE, BLUE_BG, BLUE_BD, fs=11, h=22)
    p2, _ = pill(x + 24 + pw1 + 8, 276, "LIVE", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    win1 = (
        f'<rect x="{x + 24}" y="176" width="{cw_inner}" height="82" rx="9" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>'
        f'<rect x="{x + 24}" y="176" width="{cw_inner}" height="20" rx="9" fill="#0f1c2b"/>'
        f'<rect x="{x + 24}" y="188" width="{cw_inner}" height="8" fill="#0f1c2b"/>'
        f'<circle cx="{x + 38}" cy="186" r="2.8" fill="{BLUE}"/>'
        f'<text class="mono" x="{x + 50}" y="189" fill="{MUTED}" font-size="9.8">brounstack.in</text>'
        f'<rect x="{x + 38}" y="209" width="110" height="10" rx="3" fill="{BLUE}" opacity="0.85"/>'
        f'<rect x="{x + 38}" y="226" width="190" height="6" rx="2" fill="#2c435a"/>'
        f'<rect x="{x + 38}" y="238" width="150" height="6" rx="2" fill="#213245"/>'
        f'<rect x="{x + 258}" y="209" width="76" height="36" rx="5" fill="#102133" stroke="{BLUE_BD}"/>'
        f'<text class="mono" x="{x + 296}" y="231" fill="{BLUE}" font-size="10" text-anchor="middle">LEARN</text>'
    )
    b1 = (
        card_rect(x, 12, w, 310, accent=BLUE, rx=16, glow_id="gw1")
        + f'<text class="mono" x="{x + 24}" y="48" fill="{BLUE}" font-size="12" letter-spacing="1.2">WEB / 01</text>'
        + arrow_chip(x + w - 34, 44, 30, BLUE, BLUE_BG, BLUE_BD)
        + f'<text class="sans" x="{x + 24}" y="90" fill="{TEXT}" font-size="25" font-weight="700">BrounStack</text>'
        + f'<text class="sans" x="{x + 24}" y="124" fill="{MUTED}" font-size="15">My programming, tech &amp; learning</text>'
        + f'<text class="sans" x="{x + 24}" y="147" fill="{MUTED}" font-size="15">platform — a home for what I build.</text>'
        + win1 + p1 + p2
        + f'<text class="mono" x="{x + w - 24}" y="292" fill="{BLUE}" font-size="11.5" text-anchor="end">VISIT ↗</text>'
    )
    write_svg("card-web-brounstack.svg", 400, h, "BrounStack — programming, technology, and learning platform.", b1, glow_def("gw1", BLUE))

    # 2. Indelvia
    x, w = COL3[1]
    p1, pw1 = pill(x + 24, 276, "BUSINESS", BLUE, BLUE_BG, BLUE_BD, fs=11, h=22)
    p2, _ = pill(x + 24 + pw1 + 8, 276, "LIVE", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    win2 = (
        f'<rect x="{x + 24}" y="176" width="{cw_inner}" height="82" rx="9" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>'
        f'<rect x="{x + 24}" y="176" width="{cw_inner}" height="20" rx="9" fill="#0f1c2b"/>'
        f'<rect x="{x + 24}" y="188" width="{cw_inner}" height="8" fill="#0f1c2b"/>'
        f'<circle cx="{x + 38}" cy="186" r="2.8" fill="{BLUE}"/>'
        f'<text class="mono" x="{x + 50}" y="189" fill="{MUTED}" font-size="9.8">indelvia.com</text>'
        # 3-column layout mini wireframe
        f'<rect x="{x + 38}" y="209" width="90" height="36" rx="5" fill="#102133" stroke="{BLUE_BD}"/>'
        f'<rect x="{x + 138}" y="209" width="90" height="36" rx="5" fill="#0e1b29" stroke="{BORDER}"/>'
        f'<rect x="{x + 238}" y="209" width="96" height="36" rx="5" fill="#0e1b29" stroke="{BORDER}"/>'
        f'<text class="mono" x="{x + 83}" y="231" fill="{BLUE}" font-size="9.5" text-anchor="middle">BRAND</text>'
        f'<text class="mono" x="{x + 183}" y="231" fill="{MUTED}" font-size="9.5" text-anchor="middle">CLEAN UI</text>'
        f'<text class="mono" x="{x + 286}" y="231" fill="{MUTED}" font-size="9.5" text-anchor="middle">SPEED</text>'
    )
    b2 = (
        card_rect(x, 12, w, 310, accent=BLUE, rx=16, glow_id="gw2")
        + f'<text class="mono" x="{x + 24}" y="48" fill="{BLUE}" font-size="12" letter-spacing="1.2">WEB / 02</text>'
        + arrow_chip(x + w - 34, 44, 30, BLUE, BLUE_BG, BLUE_BD)
        + f'<text class="sans" x="{x + 24}" y="90" fill="{TEXT}" font-size="25" font-weight="700">Indelvia</text>'
        + f'<text class="sans" x="{x + 24}" y="124" fill="{MUTED}" font-size="15">A professional business website</text>'
        + f'<text class="sans" x="{x + 24}" y="147" fill="{MUTED}" font-size="15">built for clarity and modern UX.</text>'
        + win2 + p1 + p2
        + f'<text class="mono" x="{x + w - 24}" y="292" fill="{BLUE}" font-size="11.5" text-anchor="end">VISIT ↗</text>'
    )
    write_svg("card-web-indelvia.svg", 400, h, "Indelvia — modern business web experience.", b2, glow_def("gw2", BLUE))

    # 3. Modern Calculator
    x, w = COL3[2]
    p1, pw1 = pill(x + 24, 276, "HTML/CSS/JS", BLUE, BLUE_BG, BLUE_BD, fs=11, h=22)
    p2, _ = pill(x + 24 + pw1 + 8, 276, "LIVE", LIME, LIME_BG, LIME_BD, fs=11, h=22)
    keys = ["7", "8", "9", "÷", "4", "5", "6", "×"]
    ksvg = []
    for ki, kl in enumerate(keys):
        col = ki % 4
        row = ki // 4
        kx = x + 170 + col * 41
        ky = 207 + row * 22
        fg = BLUE if col == 3 else TEXT
        ksvg.append(
            f'<rect x="{kx}" y="{ky}" width="35" height="17" rx="3.5" fill="#132231" stroke="{BORDER}"/>'
            f'<text class="mono" x="{kx + 17.5}" y="{ky + 12}" fill="{fg}" font-size="10.5" text-anchor="middle">{kl}</text>'
        )
    win3 = (
        f'<rect x="{x + 24}" y="176" width="{cw_inner}" height="82" rx="9" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>'
        f'<rect x="{x + 24}" y="176" width="{cw_inner}" height="20" rx="9" fill="#0f1c2b"/>'
        f'<rect x="{x + 24}" y="188" width="{cw_inner}" height="8" fill="#0f1c2b"/>'
        f'<circle cx="{x + 38}" cy="186" r="2.8" fill="{BLUE}"/>'
        f'<text class="mono" x="{x + 50}" y="189" fill="{MUTED}" font-size="9.8">github.io/modern-calculator</text>'
        f'<rect x="{x + 38}" y="207" width="120" height="39" rx="6" fill="#0b1724" stroke="{BLUE_BD}"/>'
        f'<text class="mono" x="{x + 148}" y="233" fill="{BLUE}" font-size="20" font-weight="700" text-anchor="end">4,096</text>'
        + "".join(ksvg)
    )
    b3 = (
        card_rect(x, 12, w, 310, accent=BLUE, rx=16, glow_id="gw3")
        + f'<text class="mono" x="{x + 24}" y="48" fill="{BLUE}" font-size="12" letter-spacing="1.2">WEB / 03</text>'
        + arrow_chip(x + w - 34, 44, 30, BLUE, BLUE_BG, BLUE_BD)
        + f'<text class="sans" x="{x + 24}" y="90" fill="{TEXT}" font-size="25" font-weight="700">Modern Calculator</text>'
        + f'<text class="sans" x="{x + 24}" y="124" fill="{MUTED}" font-size="15">Responsive browser calculator</text>'
        + f'<text class="sans" x="{x + 24}" y="147" fill="{MUTED}" font-size="15">with clean UI and instant math.</text>'
        + win3 + p1 + p2
        + f'<text class="mono" x="{x + w - 24}" y="292" fill="{BLUE}" font-size="11.5" text-anchor="end">TRY LIVE ↗</text>'
    )
    write_svg("card-web-calc.svg", 400, h, "Modern Calculator — live HTML, CSS, and JavaScript web app.", b3, glow_def("gw3", BLUE))

    # Source sub-bar for Modern Calculator
    bar = (
        card_rect(26, 6, 1148, 52, accent=BLUE, rx=12, top_stripe=False, border_color=BORDER)
        + f'<text class="mono" x="50" y="37" fill="{BLUE}" font-size="12.5" font-weight="700">&lt;/&gt;</text>'
        + f'<text class="sans" x="88" y="37" fill="{MUTED}" font-size="14.5">Want to inspect the code behind <tspan fill="{TEXT}" font-weight="700">Modern Calculator</tspan>?</text>'
        + f'<text class="mono" x="1148" y="37" fill="{BLUE}" font-size="12.5" text-anchor="end">VIEW HTML / CSS / JS SOURCE ↗</text>'
    )
    write_svg("bar-calc-source.svg", 1200, 66, "Inspect Modern Calculator source code on GitHub.", bar)


def build_toolkit_and_radar() -> None:
    """Section 03: Toolkit Matrix (left) | Live Learning Radar (right) + Repo Breakdown Bar."""
    h = 336
    # Left: Toolkit Matrix
    x, w = COL2[0]
    def pill_row(y: int, cat: str, labels: list[str], fg: str, bg: str, bd: str) -> str:
        out = [f'<text class="mono" x="{x + 26}" y="{y}" fill="{DIM}" font-size="11" letter-spacing="1.2">{cat}</text>']
        px = x + 26
        for lbl in labels:
            ps, pw = pill(px, y + 10, lbl, fg, bg, bd, fs=12.5, h=30, pad_x=13, rx=8)
            out.append(ps)
            px += pw + 8
        return "".join(out)

    left = (
        card_rect(x, 12, w, 310, accent=BLUE, rx=16, glow_id="gt1")
        + f'<text class="mono" x="{x + 26}" y="48" fill="{BLUE}" font-size="12" letter-spacing="1.4">03 / THE EVERYDAY TOOLKIT</text>'
        + f'<text class="sans" x="{x + 26}" y="86" fill="{TEXT}" font-size="28" font-weight="700">Tools behind the work.</text>'
        + pill_row(122, "FRONTEND &amp; WEB", ["HTML", "CSS", "JavaScript", "TypeScript", "React", "Next.js"], BLUE, BLUE_BG, BLUE_BD)
        + pill_row(192, "LANGUAGES", ["Python", "C"], LIME, LIME_BG, LIME_BD)
        + pill_row(262, "SYSTEMS &amp; WORKFLOW", ["Linux", "Git", "GitHub", "VS Code"], TEXT, "#13201c", BORDER_HI)
    )
    write_svg("card-toolkit.svg", 600, h, "Toolkit: HTML, CSS, JS, TS, React, Next.js, Python, C, Linux, Git, GitHub, VS Code.", left, glow_def("gt1", BLUE, "0.10"))

    # Right: Learning Radar (honest status labels — NO fake percentages!)
    x, w = COL2[1]
    tracks = [
        ("Linux &amp; Shell Security", "ACTIVE", LIME, 4),
        ("Networking &amp; TCP/IP", "ACTIVE", LIME, 3),
        ("Python Security Tooling", "BUILDING", AMBER, 4),
        ("React, Next.js &amp; TypeScript", "EXPLORING", BLUE, 3),
    ]
    tsvg = []
    ty = 128
    for label, status, col, bars in tracks:
        tsvg.append(
            f'<circle class="pulse" cx="{x + 32}" cy="{ty - 5}" r="4" fill="{col}"/>'
            f'<text class="sans" x="{x + 48}" y="{ty}" fill="{TEXT}" font-size="15.5" font-weight="600">{label}</text>'
            f'<text class="mono" x="{x + w - 108}" y="{ty - 1}" fill="{col}" font-size="10.5" text-anchor="end" letter-spacing="0.8">{status}</text>'
        )
        # 5 discrete signal blocks
        for bi in range(5):
            bx = x + w - 94 + bi * 14
            fill = col if bi < bars else "#162420"
            tsvg.append(f'<rect x="{bx}" y="{ty - 11}" width="10" height="12" rx="2.5" fill="{fill}" opacity="{1 if bi < bars else 0.7}"/>')
        tsvg.append(f'<line x1="{x + 26}" y1="{ty + 18}" x2="{x + w - 26}" y2="{ty + 18}" stroke="{BORDER}" stroke-width="0.9"/>')
        ty += 48

    right = (
        card_rect(x, 12, w, 310, accent=LIME, rx=16, glow_id="gf1")
        + f'<text class="mono" x="{x + 26}" y="48" fill="{LIME}" font-size="12" letter-spacing="1.4">LEARNING.NOW</text>'
        + f'<text class="sans" x="{x + 26}" y="86" fill="{TEXT}" font-size="28" font-weight="700">Always iterating.</text>'
        + "".join(tsvg[:-1])  # drop last divider
    )
    write_svg("card-focus.svg", 600, h, "Currently learning Linux, networking, Python security tooling, React, Next.js and TypeScript.", right, glow_def("gf1", LIME, "0.10"))

    # Compact verified 14-repo composition bar
    # Real counts: 6 Security Tools, 4 Bilingual Books, 2 C Programs, 1 Web App, 1 Profile README
    segs = [
        ("6 Security Tools", 6, LIME),
        ("4 Bilingual Books", 4, AMBER),
        ("2 C Programs", 2, VIOLET),
        ("1 Web App", 1, BLUE),
        ("1 Profile", 1, MUTED),
    ]
    total_w = 1098
    bx = 51
    bar_rects = []
    legend = []
    lx = 51
    for lbl, cnt, col in segs:
        sw = int(total_w * cnt / 14) - 4
        bar_rects.append(f'<rect x="{bx}" y="42" width="{sw}" height="10" rx="5" fill="{col}"/>')
        bx += sw + 4
        legend.append(
            f'<circle cx="{lx + 5}" cy="70" r="4" fill="{col}"/>'
            f'<text class="mono" x="{lx + 16}" y="74" fill="{MUTED}" font-size="11.5">{lbl}</text>'
        )
        lx += int(len(lbl) * 7.6 + 38)

    stats = (
        card_rect(26, 4, 1148, 86, accent=LIME, rx=14, top_stripe=False, border_color=BORDER)
        + f'<text class="mono" x="51" y="29" fill="{DIM}" font-size="11" letter-spacing="1.2">PUBLIC REPOSITORY BREAKDOWN  ·  GITHUB.COM/BROUNVERMA-TECH</text>'
        + f'<text class="mono" x="1148" y="29" fill="{LIME}" font-size="11.5" text-anchor="end">14 PUBLIC REPOS</text>'
        + "".join(bar_rects)
        + "".join(legend)
    )
    write_svg("bar-repo-stats.svg", 1200, 98, "14 public repositories: 6 security tools, 4 bilingual books, 2 C programs, 1 web app, 1 profile.", stats)


def build_c_cards() -> None:
    """Section 04: 2-column Soft Violet C Programming cards."""
    h = 196
    cards = [
        (
            "card-c-grade.svg",
            "C / 01",
            "Student Grade Calculator",
            "Calculates marks, percentage, and grades with clean input validation.",
            "float pct = total / 5.0f;  // validated",
            "INPUT VALIDATION",
        ),
        (
            "card-c-guess.svg",
            "C / 02",
            "Number Guessing Game",
            "Interactive guessing loop built with random numbers and conditionals.",
            "int target = rand() % 100 + 1;  // loop",
            "LOOPS & LOGIC",
        ),
    ]
    for idx, (fname, kicker, title, desc, code, tag) in enumerate(cards):
        x, w = COL2[idx]
        p1, _ = pill(x + 26, 134, "C", VIOLET, VIOLET_BG, VIOLET_BD, fs=11, h=22)
        p2, _ = pill(x + 68, 134, tag, VIOLET, VIOLET_BG, VIOLET_BD, fs=11, h=22)
        body = (
            card_rect(x, 10, w, 174, accent=VIOLET, rx=16, glow_id=f"gc{idx}")
            + f'<text class="mono" x="{x + 26}" y="42" fill="{VIOLET}" font-size="11.5" letter-spacing="1.2">{kicker}</text>'
            + arrow_chip(x + w - 34, 40, 30, VIOLET, VIOLET_BG, VIOLET_BD)
            + f'<text class="sans" x="{x + 26}" y="78" fill="{TEXT}" font-size="24" font-weight="700">{esc(title)}</text>'
            + f'<text class="sans" x="{x + 26}" y="108" fill="{MUTED}" font-size="14.5">{esc(desc)}</text>'
            + p1 + p2
            + f'<text class="mono" x="{x + w - 26}" y="150" fill="{DIM}" font-size="10.2" text-anchor="end">{esc(code)}</text>'
        )
        write_svg(fname, 600, h, f"{title} — {desc}", body, glow_def(f"gc{idx}", VIOLET, "0.10"))


def build_book_cards() -> None:
    """Section 05: 2x2 Warm Amber Editorial Open Books grid."""
    h = 156
    books = [
        ("card-book-web.svg", "VOL 01", "Web Technology", "HTML, CSS, JS notes, examples &amp; exam prep", "EN + HINGLISH"),
        ("card-book-psp.svg", "VOL 02", "Problem Solving w/ Programming", "Syllabus notes, C++ programs &amp; Q&amp;A bank", "EN + HINGLISH"),
        ("card-book-math.svg", "VOL 03", "Mathematics for BCA", "Complete bilingual concepts &amp; solved problems", "EN + HINGLISH"),
        ("card-book-eng.svg", "VOL 04", "Functional English I", "Grammar, writing, MCQs &amp; viva preparation", "EN + HINGLISH"),
    ]
    for idx, (fname, vol, title, desc, badge) in enumerate(books):
        col = idx % 2
        x, w = COL2[col]
        p, _ = pill(x + 40, 107, badge, AMBER, AMBER_BG, AMBER_BD, fs=10.5, h=22)
        t_fs = 20.5 if len(title) > 24 else 22
        body = (
            card_rect(x, 8, w, 138, accent=AMBER, rx=14, glow_id=f"gb{idx}", top_stripe=False)
            # Editorial book spine stripe on left
            + f'<rect x="{x + 12}" y="22" width="12" height="110" rx="4" fill="{AMBER_BG}" stroke="{AMBER_BD}" stroke-width="1"/>'
            + f'<rect x="{x + 15}" y="30" width="6" height="24" rx="2" fill="{AMBER}" opacity="0.9"/>'
            + f'<text class="mono" x="{x + 40}" y="42" fill="{AMBER}" font-size="11.5" letter-spacing="1.2">{vol}  ·  BCA OPEN BOOK</text>'
            + arrow_chip(x + w - 34, 42, 30, AMBER, AMBER_BG, AMBER_BD)
            + f'<text class="sans" x="{x + 40}" y="75" fill="{TEXT}" font-size="{t_fs}" font-weight="700">{title}</text>'
            + f'<text class="sans" x="{x + 40}" y="97" fill="{MUTED}" font-size="13.5">{desc}</text>'
            + p
            + f'<text class="mono" x="{x + w - 24}" y="122" fill="{AMBER}" font-size="11" text-anchor="end">READ NOTES ↗</text>'
        )
        write_svg(fname, 600, h, f"{title} — bilingual BCA book.", body, glow_def(f"gb{idx}", AMBER, "0.09"))


def build_footer() -> None:
    """Section 06: Beyond Code + 2-column closing CTAs + Colophon."""
    # Beyond Code
    beyond = (
        card_rect(26, 12, 1148, 174, accent=LIME, rx=18, glow_id="g_bc")
        + f'<text class="mono" x="58" y="50" fill="{LIME}" font-size="12" letter-spacing="1.6">06 / BEYOND THE CODE</text>'
        + f'<text class="sans" x="58" y="96" fill="{TEXT}" font-size="34" font-weight="700">People skills. Technical curiosity.</text>'
        + f'<text class="sans" x="58" y="132" fill="{MUTED}" font-size="17">Recruitment sharpened communication, coordination, and working with people.</text>'
        + f'<text class="sans" x="58" y="158" fill="{MUTED}" font-size="17">My BCA journey pairs those human strengths with security-first engineering.</text>'
        # Subtle right-side trait tags
        + f'<rect x="936" y="46" width="208" height="30" rx="8" fill="{SURFACE}" stroke="{BORDER}"/>'
        + f'<text class="mono" x="1040" y="65" fill="{LIME}" font-size="11" text-anchor="middle" letter-spacing="0.8">COMMUNICATION</text>'
        + f'<rect x="936" y="86" width="208" height="30" rx="8" fill="{SURFACE}" stroke="{BORDER}"/>'
        + f'<text class="mono" x="1040" y="105" fill="{BLUE}" font-size="11" text-anchor="middle" letter-spacing="0.8">COORDINATION</text>'
        + f'<rect x="936" y="126" width="208" height="30" rx="8" fill="{SURFACE}" stroke="{BORDER}"/>'
        + f'<text class="mono" x="1040" y="145" fill="{AMBER}" font-size="11" text-anchor="middle" letter-spacing="0.8">CONTINUOUS LEARNING</text>'
    )
    write_svg("card-beyond-code.svg", 1200, 198, "Beyond the code — recruitment people skills paired with technical curiosity.", beyond, glow_def("g_bc", LIME, "0.09"))

    # Dual closing CTA buttons (2-col)
    x, w = COL2[0]
    c_left = (
        f'<rect x="{x}" y="8" width="{w}" height="82" rx="14" fill="{LIME}" stroke="{LIME}"/>'
        + f'<text class="mono" x="{x + 28}" y="38" fill="{LIME_INK}" font-size="11" font-weight="700" letter-spacing="1.2" opacity="0.75">MORE CODE · MORE EXPERIMENTS</text>'
        + f'<text class="sans" x="{x + 28}" y="70" fill="{LIME_INK}" font-size="23" font-weight="700">Explore all 14 repositories</text>'
        + f'<text class="sans" x="{x + w - 34}" y="61" fill="{LIME_INK}" font-size="26" font-weight="700" text-anchor="middle">↗</text>'
    )
    write_svg("cta-repos.svg", 600, 100, "Explore all 14 GitHub repositories.", c_left)

    x, w = COL2[1]
    c_right = (
        card_rect(x, 8, w, 82, accent=BLUE, rx=14, glow_id="g_cta2")
        + f'<text class="mono" x="{x + 28}" y="38" fill="{BLUE}" font-size="11" letter-spacing="1.2">PEOPLE · IDEAS · OPPORTUNITIES</text>'
        + f'<text class="sans" x="{x + 28}" y="70" fill="{TEXT}" font-size="23" font-weight="700">Connect on LinkedIn</text>'
        + arrow_chip(x + w - 38, 49, 38, BLUE, BLUE_BG, BLUE_BD)
    )
    write_svg("cta-linkedin.svg", 600, 100, "Connect with Broun Verma on LinkedIn.", c_right, glow_def("g_cta2", BLUE, "0.14"))

    # Colophon footer
    colophon = (
        f'<line x1="26" y1="16" x2="1174" y2="16" stroke="{BORDER}" stroke-width="1"/>'
        + f'<circle class="pulse" cx="38" cy="44" r="3.5" fill="{LIME}"/>'
        + f'<text class="mono" x="52" y="48" fill="{MUTED}" font-size="11.5" letter-spacing="1.3">BROUN VERMA  ·  CODE × SECURITY</text>'
        + f'<text class="mono" x="600" y="48" fill="{DIM}" font-size="11" text-anchor="middle" letter-spacing="1.1">LAKHIMPUR KHERI, INDIA</text>'
        + f'<text class="mono" x="1170" y="48" fill="{DIM}" font-size="11" text-anchor="end" letter-spacing="1.1">BUILD · SECURE · SHARE</text>'
        # Subtle full-width domain spectrum bar (Security, Web, C, Books)
        + f'<rect x="26" y="70" width="1148" height="3" rx="1.5" fill="#13221d"/>'
        + f'<rect x="26" y="70" width="490" height="3" rx="1.5" fill="{LIME}" opacity="0.82"/>'
        + f'<rect x="522" y="70" width="240" height="3" rx="1.5" fill="{BLUE}" opacity="0.78"/>'
        + f'<rect x="768" y="70" width="150" height="3" rx="1.5" fill="{VIOLET}" opacity="0.75"/>'
        + f'<rect x="924" y="70" width="250" height="3" rx="1.5" fill="{AMBER}" opacity="0.72"/>'
    )
    write_svg("footer-colophon.svg", 1200, 88, "Broun Verma — Code x Security footer.", colophon)


def write_readme() -> None:
    """Write the sleek zero-gap Bento README.md."""
    readme = """<div align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/code-security/hero-mobile-still.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/code-security/hero-still.png">
  <source media="(max-width: 600px)" srcset="./assets/code-security/hero-mobile.gif">
  <img align="top" src="./assets/code-security/hero.gif" alt="Broun Verma — Code × Security. Build the interface. Understand what protects it. BCA student, web builder, and cybersecurity learner." width="100%">
</picture>
<a href="https://brounstack.in/"><picture><source media="(max-width: 600px)" srcset="./assets/code-security/v2/action-brounstack-mobile.svg"><img align="top" src="./assets/code-security/v2/action-brounstack.svg" alt="BrounStack — brounstack.in" width="33.3%"></picture></a><a href="https://www.indelvia.com/"><picture><source media="(max-width: 600px)" srcset="./assets/code-security/v2/action-indelvia-mobile.svg"><img align="top" src="./assets/code-security/v2/action-indelvia.svg" alt="Indelvia — indelvia.com" width="33.3%"></picture></a><a href="https://www.linkedin.com/in/broun-v-a399332a9"><picture><source media="(max-width: 600px)" srcset="./assets/code-security/v2/action-linkedin-mobile.svg"><img align="top" src="./assets/code-security/v2/action-linkedin.svg" alt="Connect on LinkedIn" width="33.3%"></picture></a>
<img align="top" src="./assets/code-security/v2/about-bento.svg" alt="Two worlds. One mindset. 14 public repos, 6 security tools, 4 open books, 2 live sites." width="49.9%"><img align="top" src="./assets/code-security/v2/terminal-whoami.svg" alt="broun@lab terminal profile" width="49.9%">
<img align="top" src="./assets/code-security/v2/code-interface-v2.svg" alt="Code meets interface design — illustrative split editor and preview demo." width="100%">
<img align="top" src="./assets/code-security/v2/sec-01-security.svg" alt="01 / Security Lab — Security, through building." width="100%">
<a href="https://github.com/brounverma-tech/log-file-analyzer"><img align="top" src="./assets/code-security/v2/card-sec-log.svg" alt="Security Log Analyzer — Python auth log analysis." width="33.3%"></a><a href="https://github.com/brounverma-tech/file-integrity-checker"><img align="top" src="./assets/code-security/v2/card-sec-integrity.svg" alt="File Integrity Checker — SHA-256 baseline hashing." width="33.3%"></a><a href="https://github.com/brounverma-tech/network-port-scanner"><img align="top" src="./assets/code-security/v2/card-sec-scanner.svg" alt="Network Port Scanner — Python TCP localhost scanner." width="33.3%"></a>
<a href="https://github.com/brounverma-tech/password-strength-checker"><img align="top" src="./assets/code-security/v2/card-sec-pwcheck.svg" alt="Password Strength Checker" width="33.3%"></a><a href="https://github.com/brounverma-tech/secure-password-generator"><img align="top" src="./assets/code-security/v2/card-sec-pwgen.svg" alt="Secure Password Generator" width="33.3%"></a><a href="https://github.com/brounverma-tech/linux-security-audit-tool"><img align="top" src="./assets/code-security/v2/card-sec-linux.svg" alt="Linux Security Audit Tool" width="33.3%"></a>
<img align="top" src="./assets/code-security/v2/sec-02-web.svg" alt="02 / Web &amp; Live Platforms — Interfaces with purpose." width="100%">
<a href="https://brounstack.in/"><img align="top" src="./assets/code-security/v2/card-web-brounstack.svg" alt="BrounStack — programming, technology, and learning platform." width="33.3%"></a><a href="https://www.indelvia.com/"><img align="top" src="./assets/code-security/v2/card-web-indelvia.svg" alt="Indelvia — modern business web experience." width="33.3%"></a><a href="https://brounverma-tech.github.io/modern-calculator/"><img align="top" src="./assets/code-security/v2/card-web-calc.svg" alt="Modern Calculator — live responsive web app." width="33.3%"></a>
<a href="https://github.com/brounverma-tech/modern-calculator"><img align="top" src="./assets/code-security/v2/bar-calc-source.svg" alt="View Modern Calculator HTML, CSS, and JavaScript source code." width="100%"></a>
<img align="top" src="./assets/code-security/v2/card-toolkit.svg" alt="Toolkit: HTML, CSS, JavaScript, TypeScript, React, Next.js, Python, C, Linux, Git, GitHub, VS Code." width="49.9%"><img align="top" src="./assets/code-security/v2/card-focus.svg" alt="Currently learning Linux, networking, Python security tooling, React, Next.js, and TypeScript." width="49.9%">
<img align="top" src="./assets/code-security/v2/bar-repo-stats.svg" alt="14 public repositories breakdown: 6 security tools, 4 bilingual books, 2 C programs, 1 web app, 1 profile." width="100%">
<img align="top" src="./assets/code-security/v2/sec-04-c.svg" alt="04 / C Programming — Back to the fundamentals." width="100%">
<a href="https://github.com/brounverma-tech/c-student-grade-calculator"><img align="top" src="./assets/code-security/v2/card-c-grade.svg" alt="Student Grade Calculator in C." width="49.9%"></a><a href="https://github.com/brounverma-tech/c-number-guessing-game"><img align="top" src="./assets/code-security/v2/card-c-guess.svg" alt="Number Guessing Game in C." width="49.9%"></a>
<img align="top" src="./assets/code-security/v2/sec-05-books.svg" alt="05 / Open Books &amp; Notes — Learning, shared in English + Hinglish." width="100%">
<a href="https://github.com/brounverma-tech/web-technology-book"><img align="top" src="./assets/code-security/v2/card-book-web.svg" alt="Web Technology — bilingual BCA book." width="49.9%"></a><a href="https://github.com/brounverma-tech/problem-solving-with-programming-book"><img align="top" src="./assets/code-security/v2/card-book-psp.svg" alt="Problem Solving with Programming — bilingual BCA book." width="49.9%"></a>
<a href="https://github.com/brounverma-tech/mathematics-book"><img align="top" src="./assets/code-security/v2/card-book-math.svg" alt="Mathematics for BCA — bilingual book." width="49.9%"></a><a href="https://github.com/brounverma-tech/functional-english-1-book"><img align="top" src="./assets/code-security/v2/card-book-eng.svg" alt="Functional English I — bilingual BCA book." width="49.9%"></a>
<img align="top" src="./assets/code-security/v2/card-beyond-code.svg" alt="Beyond the code — recruitment people skills paired with technical curiosity." width="100%">
<a href="https://github.com/brounverma-tech?tab=repositories"><img align="top" src="./assets/code-security/v2/cta-repos.svg" alt="Explore all 14 repositories on GitHub." width="49.9%"></a><a href="https://www.linkedin.com/in/broun-v-a399332a9"><img align="top" src="./assets/code-security/v2/cta-linkedin.svg" alt="Connect with Broun Verma on LinkedIn." width="49.9%"></a>
<img align="top" src="./assets/code-security/v2/footer-colophon.svg" alt="Broun Verma — Code × Security." width="100%">
</div>
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")


def main() -> None:
    build_dock()
    build_identity_bento()
    build_code_interface()
    build_section_header("sec-01-security.svg", "01", "THE SECURITY LAB", "Security, through building.", "6 TOOLS · PYTHON & LINUX", LIME)
    build_security_cards()
    build_section_header("sec-02-web.svg", "02", "WEB & LIVE PLATFORMS", "Interfaces with purpose.", "LIVE ON THE WEB", BLUE)
    build_web_cards()
    build_toolkit_and_radar()
    build_section_header("sec-04-c.svg", "04", "C PROGRAMMING", "Back to the fundamentals.", "2 PROGRAMS · PURE C", VIOLET)
    build_c_cards()
    build_section_header("sec-05-books.svg", "05", "OPEN BOOKS & NOTES", "Shared in English + Hinglish.", "4 BCA BOOKS · BILINGUAL", AMBER)
    build_book_cards()
    build_footer()
    write_readme()
    count = len(list(OUT.glob("*.svg")))
    print(f"Generated {count} SVGs in {OUT} and updated {ROOT / 'README.md'}")


if __name__ == "__main__":
    main()
