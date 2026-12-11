#!/usr/bin/env python3
"""Generate the SVG artwork for the mustafaras profile README.

The design language mirrors https://mustafaras.github.io/ — warm paper on deep
space: ember #FF6B35, cyan #5FD8D4, violet #A98CFF; serif display, mono data.
Everything here is deterministic; regenerate with:

    python3 scripts/generate_assets.py
"""
import math
import os

OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"))
os.makedirs(OUT, exist_ok=True)

# ── palette (site tokens) ─────────────────────────────────────────────────────
BG = "#07070A"
SURFACE = "#101017"
SURFACE_2 = "#15151E"
INK = "#F3F1EA"
INK_2 = "#B6B3AA"
INK_3 = "#86847C"
EMBER = "#FF6B35"
CYAN = "#5FD8D4"
VIOLET = "#A98CFF"

SERIF = "Georgia, 'Iowan Old Style', 'Times New Roman', serif"
MONO = "ui-monospace, 'JetBrains Mono', Menlo, Consolas, monospace"
SANS = "-apple-system, 'Segoe UI', system-ui, Helvetica, Arial, sans-serif"


def w(name, svg):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"  + {name}  ({os.path.getsize(path)} B)")


def svg_open(width, height, label):
    return (f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">')


# ── hero ─────────────────────────────────────────────────────────────────────
def hero():
    W, H = 1000, 340
    p = [svg_open(W, H, "Mustafa Rasit Sahin - research profile")]
    p.append(f"""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{BG}"/><stop offset="0.62" stop-color="#0A0A0F"/><stop offset="1" stop-color="{SURFACE}"/>
</linearGradient>
<radialGradient id="warm" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="{EMBER}" stop-opacity="0.16"/><stop offset="1" stop-color="{EMBER}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="cool" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="{CYAN}" stop-opacity="0.10"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{EMBER}"/><stop offset="1" stop-color="{EMBER}" stop-opacity="0"/>
</linearGradient>
</defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    p.append(f'<ellipse cx="846" cy="122" rx="240" ry="186" fill="url(#warm)"/>')
    p.append(f'<ellipse cx="690" cy="300" rx="270" ry="120" fill="url(#cool)"/>')

    for x in range(0, W + 1, 40):
        p.append(f'<path d="M{x}.5 0V{H}" stroke="#FFFFFF" stroke-opacity="0.030"/>')
    for y in range(0, H + 1, 40):
        p.append(f'<path d="M0 {y}.5H{W}" stroke="#FFFFFF" stroke-opacity="0.022"/>')

    # brand mark
    p.append(f'<rect x="64" y="50" width="42" height="42" rx="12" fill="{EMBER}"/>')
    p.append(f'<text x="85" y="80" text-anchor="middle" font-family="{SERIF}" font-size="27" fill="{BG}">m</text>')

    # eyebrow
    p.append(f'<circle cx="127" cy="69" r="3" fill="{EMBER}"/>')
    p.append(f'<text x="139" y="73" font-family="{MONO}" font-size="9.5" letter-spacing="2.6" fill="{INK_3}">METU - ANKARA - OPEN TO COLLABORATION</text>')

    # name
    p.append(f'<text x="64" y="170" font-family="{SERIF}" font-size="54" fill="{INK}">Mustafa Ra&#351;it &#350;ahin</text>')
    p.append(f'<rect x="64" y="194" width="360" height="1.6" fill="url(#rule)"/>')

    # roles
    p.append(f'<text x="64" y="228" font-family="{MONO}" font-size="12" letter-spacing="2.1" fill="{INK_2}">'
             f'URBAN MORPHOLOGY<tspan fill="{EMBER}">  ·  </tspan>SPATIAL COMPLEXITY<tspan fill="{EMBER}">  ·  </tspan>AGENTIC AI</text>')

    # lead
    p.append(f'<text x="64" y="260" font-family="{SANS}" font-size="12.5" fill="{INK_3}">I study how cities scale, adapt and flip between morphological regimes -</text>')
    p.append(f'<text x="64" y="278" font-family="{SANS}" font-size="12.5" fill="{INK_3}">and build the software that makes the argument reproducible.</text>')

    # regime-field figure
    cx, cy = 812, 152
    p.append(f'<text x="{cx}" y="52" text-anchor="middle" font-family="{MONO}" font-size="8.5" letter-spacing="2.4" fill="{INK_3}">REGIME FIELD · &#916;t +10 YR</text>')
    for r, col, op, dash in ((86, CYAN, 0.18, "1 8"), (64, EMBER, 0.28, ""), (44, INK, 0.14, "")):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1"{extra}/>')
    for i in range(0, 360, 30):
        a = math.radians(i)
        x1, y1 = cx + 44 * math.cos(a), cy + 44 * math.sin(a)
        x2, y2 = cx + 86 * math.cos(a), cy + 86 * math.sin(a)
        p.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{INK}" stroke-opacity="0.10"/>')
    for angle, radius, col in ((0, 86, EMBER), (90, 86, CYAN), (180, 64, EMBER), (270, 86, CYAN)):
        a = math.radians(angle)
        x, y = cx + radius * math.cos(a), cy + radius * math.sin(a)
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{col}" fill-opacity="0.9"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{EMBER}"/>')

    # plate
    p.append(f'<path d="M64 306H936" stroke="#FFFFFF" stroke-opacity="0.12"/>')
    p.append(f'<text x="64" y="326" font-family="{MONO}" font-size="9" letter-spacing="2" fill="{INK_3}">FIG. 01 - REGIME FIELD</text>')
    p.append(f'<text x="500" y="326" text-anchor="middle" font-family="{MONO}" font-size="9" letter-spacing="2" fill="{INK_3}">39.89&#176; N · 32.78&#176; E</text>')
    p.append(f'<text x="936" y="326" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="2" fill="{INK_3}">ANKARA</text>')

    p.append("</svg>")
    w("hero.svg", "\n".join(p))


# ── divider ──────────────────────────────────────────────────────────────────
def divider():
    # Split hairlines so the divider reads on both GitHub themes (no background knockout).
    p = [svg_open(1000, 16, "divider"),
         f'<rect x="80" y="7.25" width="410" height="1.5" fill="{INK_3}" fill-opacity="0.55"/>',
         f'<rect x="510" y="7.25" width="410" height="1.5" fill="{INK_3}" fill-opacity="0.55"/>',
         f'<rect x="496" y="3" width="8" height="8" transform="rotate(45 500 7)" fill="{EMBER}"/>',
         f'<circle cx="80" cy="8" r="1.8" fill="{EMBER}" fill-opacity="0.7"/>',
         f'<circle cx="920" cy="8" r="1.8" fill="{CYAN}" fill-opacity="0.6"/>',
         "</svg>"]
    w("divider.svg", "\n".join(p))


# ── focus icons ──────────────────────────────────────────────────────────────
def icon_sierpinski():
    p = [svg_open(72, 72, "Urban complexity")]
    p.append(f'<path d="M36 7 67 61H5Z" fill="none" stroke="{EMBER}" stroke-opacity="0.9" stroke-width="1.5" stroke-linejoin="round"/>')
    p.append(f'<path d="M20.5 34H51.5L36 61Z" fill="none" stroke="{EMBER}" stroke-opacity="0.45" stroke-width="1.2" stroke-linejoin="round"/>')
    p.append(f'<path d="M36 7 51.5 34H20.5Z M5 61 20.5 34H36 M67 61 51.5 34H36" fill="none" stroke="{EMBER}" stroke-opacity="0.30" stroke-width="1.1"/>')
    p.append(f'<circle cx="36" cy="38" r="2.2" fill="{EMBER}"/>')
    p.append(f'<circle cx="61" cy="13" r="2" fill="{CYAN}" fill-opacity="0.85"/>')
    p.append("</svg>")
    w("icon-urban.svg", "\n".join(p))


def icon_contours():
    p = [svg_open(72, 72, "Spatial intelligence")]
    for x in (14, 36, 58):
        for y in (14, 36, 58):
            p.append(f'<circle cx="{x}" cy="{y}" r="1.4" fill="{INK_3}" fill-opacity="0.9"/>')
    for rx, op, dash in ((11, 0.75, ""), (21, 0.42, "3 4"), (31, 0.22, "2 6")):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        p.append(f'<ellipse cx="36" cy="36" rx="{rx}" ry="{rx}" fill="none" stroke="{CYAN}" stroke-opacity="{op}" stroke-width="1.3"{extra}/>')
    p.append(f'<rect x="49.5" y="11.5" width="9" height="9" rx="2.2" fill="none" stroke="{EMBER}" stroke-width="1.4"/>')
    p.append(f'<circle cx="36" cy="36" r="2.2" fill="{CYAN}"/>')
    p.append("</svg>")
    w("icon-spatial.svg", "\n".join(p))


def icon_neural():
    p = [svg_open(72, 72, "Agentic systems")]
    center = (36, 36)
    nodes = [(36, 8), (12, 26), (60, 26), (20, 58), (52, 58), center]
    for x, y in nodes[:-1]:
        p.append(f'<path d="M{center[0]} {center[1]}L{x} {y}" stroke="{INK}" stroke-opacity="0.22" stroke-width="1"/>')
    p.append(f'<path d="M12 26 36 8 60 26M20 58 60 26M12 26 20 58M52 58 60 26" fill="none" stroke="{VIOLET}" stroke-opacity="0.30" stroke-width="1"/>')
    for i, (x, y) in enumerate(nodes[:-1]):
        col = (EMBER, CYAN, VIOLET, CYAN, EMBER)[i]
        p.append(f'<circle cx="{x}" cy="{y}" r="3.4" fill="{BG}" stroke="{col}" stroke-width="1.4"/>')
    p.append(f'<circle cx="{center[0]}" cy="{center[1]}" r="4.4" fill="{BG}" stroke="{VIOLET}" stroke-width="1.6"/>')
    p.append(f'<circle cx="{center[0]}" cy="{center[1]}" r="1.8" fill="{VIOLET}"/>')
    p.append("</svg>")
    w("icon-agentic.svg", "\n".join(p))


# ── project cards ────────────────────────────────────────────────────────────
CARDS = [
    ("card-urban-analytics.svg", "URBAN · GIS", "Synapse IDE - Urban Analytics",
     ["Tri-modal spatial intelligence platform for urban",
      "science, planning, risk and evidence-based decisions."],
     ["TypeScript", "GIS", "Spatial ML"], EMBER),
    ("card-quantum-gravity.svg", "SCIENTIFIC ATLAS", "Horizon - Quantum Gravity Atlas",
     ["Interactive quantum-gravity atlas: black-hole",
      "thermodynamics, QFT scattering, holography."],
     ["JavaScript", "WebGL", "Physics"], VIOLET),
    ("card-belief-emergence.svg", "RESEARCH", "Belief Emergence",
     ["Reproducible study of bounded nonlinear response",
      "surfaces for macro-urban belief emergence."],
     ["TypeScript", "LaTeX", "Visual Analytics"], CYAN),
    ("card-synapse-ide.svg", "AGENTIC · IDE", "Synapse IDE",
     ["Browser IDE with a streaming AI assistant and a safe",
      "apply-plan pipeline that turns model output into edits."],
     ["React", "Monaco", "LLM"], VIOLET),
    ("card-moodforge.svg", "HEALTH AI", "MoodForge Advanced",
     ["Multimodal engine simulating synthetic patients with",
      "longitudinal psychological profiles and metrics."],
     ["Python", "NLP", "Psychometrics"], CYAN),
    ("card-flux2.svg", "GENERATIVE", "FLUX.2 - Architectural Studio",
     ["Generative environment for architectural and urban",
      "design exploration, iteration and form-finding."],
     ["Python", "Streamlit", "Diffusion"], EMBER),
]


def card(fname, domain, name, desc_lines, chips, accent, index, total):
    W, H = 460, 150
    p = [svg_open(W, H, name)]
    p.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="{SURFACE}" stroke="#FFFFFF" stroke-opacity="0.10"/>')
    p.append(f'<rect x="16" y="18" width="2" height="{H - 36}" rx="1" fill="{accent}" fill-opacity="0.75"/>')
    p.append(f'<text x="30" y="30" font-family="{MONO}" font-size="8.5" letter-spacing="2.2" fill="{accent}">{domain}</text>')
    p.append(f'<text x="436" y="30" text-anchor="end" font-family="{MONO}" font-size="8.5" letter-spacing="1.6" fill="{INK_3}">{index:02d} / {total:02d}</text>')
    p.append(f'<text x="30" y="62" font-family="{SERIF}" font-size="19.5" fill="{INK}">{name}</text>')
    for i, line in enumerate(desc_lines):
        p.append(f'<text x="30" y="{86 + i * 16}" font-family="{MONO}" font-size="10.2" fill="{INK_2}">{line}</text>')
    cx = 30
    for chip in chips:
        cw = 5.9 * len(chip) + 17
        p.append(f'<rect x="{cx:.1f}" y="116" width="{cw:.1f}" height="20" rx="10" fill="{SURFACE_2}" stroke="#FFFFFF" stroke-opacity="0.10"/>')
        p.append(f'<text x="{cx + cw / 2:.1f}" y="130" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{INK_2}">{chip}</text>')
        cx += cw + 7
    p.append(f'<text x="436" y="142" text-anchor="end" font-family="{MONO}" font-size="8" letter-spacing="1.6" fill="{INK_3}">GITHUB &#8599;</text>')
    p.append(f'<path d="M {W - 22} {H - 12} L {W - 12} {H - 12} L {W - 12} {H - 22}" stroke="{accent}" stroke-opacity="0.35" stroke-width="1.2" fill="none"/>')
    p.append("</svg>")
    w(fname, "\n".join(p))


# ── contact pills ────────────────────────────────────────────────────────────
PILLS = [
    ("pill-email.svg", "MUSTAFARASIT@GMAIL.COM", EMBER),
    ("pill-metu.svg", "RSAHIN@METU.EDU.TR", CYAN),
    ("pill-orcid.svg", "ORCID 0009-0001-4809-3950", VIOLET),
    ("pill-linkedin.svg", "LINKEDIN / MUSTAFARASIT", CYAN),
    ("pill-github.svg", "GITHUB / MUSTAFARAS", INK_2),
    ("pill-site.svg", "MUSTAFARAS.GITHUB.IO", EMBER),
]


def pill(fname, label, accent):
    W, H = 46 + len(label) * 6.9, 34
    p = [svg_open(int(W), H, label)]
    p.append(f'<rect x="0.5" y="0.5" width="{W - 1:.1f}" height="{H - 1}" rx="{H / 2 - 0.5}" fill="{SURFACE}" stroke="#FFFFFF" stroke-opacity="0.18"/>')
    p.append(f'<circle cx="18" cy="17" r="3.4" fill="{accent}"/>')
    p.append(f'<text x="31" y="21.5" font-family="{MONO}" font-size="9.6" letter-spacing="1.1" fill="{INK_2}">{label}</text>')
    p.append("</svg>")
    w(fname, "\n".join(p))


# ── footer ───────────────────────────────────────────────────────────────────
def footer():
    W, H = 1000, 210
    p = [svg_open(W, H, "Contact")]
    p.append(f"""<defs>
<linearGradient id="fbg" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{SURFACE_2}"/><stop offset="1" stop-color="{BG}"/>
</linearGradient>
<linearGradient id="frule" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{EMBER}"/><stop offset="0.55" stop-color="{EMBER}" stop-opacity="0.25"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
</linearGradient>
</defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#fbg)"/>')
    p.append(f'<path d="M0 1H1000" stroke="url(#frule)" stroke-width="1.6"/>')
    p.append(f'<rect x="912" y="44" width="38" height="38" rx="11" fill="{EMBER}"/>')
    p.append(f'<text x="931" y="71" text-anchor="middle" font-family="{SERIF}" font-size="24" fill="{BG}">m</text>')
    p.append(f'<text x="64" y="46" font-family="{MONO}" font-size="9.5" letter-spacing="2.6" fill="{INK_3}">06 - CONTACT</text>')
    p.append(f'<text x="64" y="104" font-family="{SERIF}" font-size="38" fill="{INK}">Send a problem, not a pitch.</text>')
    p.append(f'<text x="64" y="136" font-family="{SANS}" font-size="12.5" fill="{INK_2}">Collaborations on urban form, spatial data infrastructure and agentic research tooling -</text>')
    p.append(f'<text x="64" y="154" font-family="{SANS}" font-size="12.5" fill="{INK_2}">academic or applied. The fastest route is e-mail.</text>')
    p.append(f'<path d="M64 176H936" stroke="#FFFFFF" stroke-opacity="0.12"/>')
    p.append(f'<text x="64" y="196" font-family="{MONO}" font-size="9" letter-spacing="1.8" fill="{INK_3}">MUSTAFARASIT@GMAIL.COM · RSAHIN@METU.EDU.TR · ORCID 0009-0001-4809-3950</text>')
    p.append(f'<text x="936" y="196" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="1.8" fill="{INK_3}">ANKARA · 39.89&#176; N</text>')
    p.append("</svg>")
    w("footer.svg", "\n".join(p))


if __name__ == "__main__":
    print("Generating profile assets ->", OUT)
    hero()
    divider()
    icon_sierpinski()
    icon_contours()
    icon_neural()
    total = len(CARDS)
    for i, c in enumerate(CARDS, start=1):
        card(*c, index=i, total=total)
    for pill_def in PILLS:
        pill(*pill_def)
    footer()
    print("done.")
