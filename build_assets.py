#!/usr/bin/env python3
"""
Generate the profile README SVG cards.

Design language: dark glass card, mono eyebrow labels, condensed display type,
accent-coloured key words, diagonal /// brand mark, photo panel.

Run:  python build_assets.py
Out:  assets/*.svg
"""
import base64
import os
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- theme
BG0 = "#05080f"      # deepest
BG1 = "#0a1020"      # card base
BG2 = "#111a2e"      # raised panel
LINE = "#1e2c47"     # hairline
INK = "#eef4ff"      # primary text
MUTED = "#8fa3c4"    # secondary text
DIM = "#5a6d8c"      # tertiary
ACC = "#22d3ee"      # primary accent (cyan)
ACC2 = "#a855f7"     # secondary accent (violet)
ACC_DIM = "#0e7490"

DISP = "'Arial Black','Helvetica Neue',Impact,sans-serif"
MONO = "'Consolas','SF Mono','DejaVu Sans Mono',monospace"
BODY = "'Segoe UI','Helvetica Neue',Arial,sans-serif"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace("'", "&#39;"))


def photo_b64(path):
    if not path or not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


def defs(uid):
    """Shared gradients, grid pattern and noise."""
    return f"""
  <defs>
    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG1}"/>
      <stop offset="55%" stop-color="{BG0}"/>
      <stop offset="100%" stop-color="#0b1424"/>
    </linearGradient>
    <radialGradient id="{uid}-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{ACC}" stop-opacity="0.30"/>
      <stop offset="60%" stop-color="{ACC}" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="{ACC}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{uid}-glow2" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{ACC2}" stop-opacity="0.26"/>
      <stop offset="60%" stop-color="{ACC2}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{ACC2}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}-rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ACC}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{ACC}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{uid}-accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ACC}"/>
      <stop offset="100%" stop-color="#67e8f9"/>
    </linearGradient>
    <pattern id="{uid}-grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{LINE}" stroke-width="1" stroke-opacity="0.35"/>
    </pattern>
  </defs>"""


def frame(uid, w, h, r=18):
    """Card background: gradient, grid, two glows, border."""
    return f"""
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#{uid}-bg)"/>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#{uid}-grid)" opacity="0.5"/>
  <ellipse cx="{int(w*0.18)}" cy="{int(h*0.1)}" rx="{int(w*0.42)}" ry="{int(h*0.5)}" fill="url(#{uid}-glow)"/>
  <ellipse cx="{int(w*0.88)}" cy="{int(h*0.92)}" rx="{int(w*0.38)}" ry="{int(h*0.55)}" fill="url(#{uid}-glow2)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="{r}" fill="none" stroke="{LINE}" stroke-width="1"/>"""


def slashes(x, y, scale=1.0, color=ACC):
    """The /// brand mark: three skewed bars."""
    s = scale
    out = []
    for i in range(3):
        ox = x + i * 11 * s
        out.append(
            f'<path d="M{ox:.1f} {y:.1f} l{5*s:.1f} 0 l{-9*s:.1f} {16*s:.1f} '
            f'l{-5*s:.1f} 0 Z" fill="{color}"/>'
        )
    return "".join(out)


def eyebrow(x, y, text, color=DIM, size=11, spacing=2.6):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'fill="{color}" letter-spacing="{spacing}">{esc(text)}</text>')


def display(x, y, text, size=64, fill=INK, spacing=-1.5, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{DISP}" font-size="{size}" '
            f'font-weight="900" fill="{fill}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}">{esc(text)}</text>')


def mono(x, y, text, size=13, fill=MUTED, spacing=0.4, anchor="start", weight="400"):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'fill="{fill}" letter-spacing="{spacing}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{esc(text)}</text>')


def body(x, y, text, size=14, fill=MUTED, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{BODY}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}">{esc(text)}</text>')


def wrap_lines(text, width):
    return textwrap.wrap(text, width=width)


# ---------------------------------------------------------------- hero
def hero(photo):
    uid = "hero"
    W, H = 1200, 640
    img = photo_b64(photo)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Pratham Agarwal — Full Stack Developer">']
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    # top meta row
    s.append(eyebrow(44, 46, "PA / FULL STACK DEVELOPER", MUTED))
    s.append(eyebrow(430, 46, "KOLKATA, IN", MUTED))
    s.append(slashes(1092, 34, 1.0, ACC))
    s.append(f'<line x1="44" y1="66" x2="1156" y2="66" stroke="{LINE}" stroke-width="1"/>')

    # open-to badge
    s.append(f'<rect x="44" y="96" width="150" height="30" rx="6" fill="{ACC}" fill-opacity="0.12" '
             f'stroke="{ACC}" stroke-opacity="0.45"/>')
    s.append(eyebrow(58, 116, "OPEN TO COLLABS", ACC, 10, 2.2))
    s.append(f'<circle cx="212" cy="111" r="4" fill="{ACC}"/>')

    # name block
    s.append(body(44, 176, "Hi there, I'm", 17, MUTED))
    s.append(display(40, 288, "PRATHAM", 92, INK))
    s.append(display(40, 384, "AGARWAL", 92, ACC))

    # role + description
    s.append(display(44, 434, "Full Stack Developer", 22, INK, -0.3))
    s.append(body(44, 468, "Building products end-to-end — from C to LLMs.", 14, MUTED))
    s.append(body(44, 490, "Security-minded. Ships things that stay shipped.", 14, MUTED))

    # BUILD / SHIP mark, right of the description
    s.append(slashes(560, 424, 0.9, ACC2))
    s.append(display(560, 452, "BUILD.", 20, INK, -0.5))
    s.append(display(560, 476, "SHIP.", 20, INK, -0.5))

    # footer meta
    s.append(f'<line x1="44" y1="540" x2="700" y2="540" stroke="{LINE}" stroke-width="1"/>')
    meta = [("Kolkata", 44), ("IIT Kharagpur", 210), ("68 repos", 420), ("19 followers", 560)]
    for label, x in meta:
        s.append(f'<circle cx="{x+4}" cy="572" r="3" fill="{ACC}" fill-opacity="0.8"/>')
        s.append(mono(x + 16, 577, label, 12, MUTED))
    # photo panel
    if img:
        s.append(f'<clipPath id="{uid}-clip"><rect x="700" y="96" width="456" height="470" rx="14"/></clipPath>')
        s.append(f'<rect x="700" y="96" width="456" height="470" rx="14" fill="{BG2}"/>')
        s.append(f'<image x="700" y="96" width="456" height="470" preserveAspectRatio="xMidYMid slice" '
                 f'clip-path="url(#{uid}-clip)" href="{img}"/>')
        s.append(f'<rect x="700" y="96" width="456" height="470" rx="14" fill="none" stroke="{LINE}"/>')

    # floating role chip over photo
    s.append(f'<rect x="860" y="486" width="286" height="62" rx="10" fill="{BG0}" fill-opacity="0.92" '
             f'stroke="{ACC}" stroke-opacity="0.35"/>')
    s.append(slashes(878, 500, 0.85, ACC))
    s.append(display(920, 514, "ENGINEER / BUILDER", 15, INK, 0.2))
    s.append(mono(920, 534, "@UniquePratham", 11, MUTED))

    s.append(eyebrow(880, 612, "01 / ENGINEERED TO EVOLVE", DIM, 10, 2.2))
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- about
def about(photo):
    uid = "about"
    W, H = 1200, 650
    img = photo_b64(photo)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="What I build and what I do outside it">']
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    # ---- left panel
    s.append(eyebrow(44, 46, "01 / FROM THOUGHT TO THING", MUTED))
    s.append(display(40, 96, "IDEAS. BUILT DIFFERENT.", 40, INK, -1.0))

    # terminal window
    s.append(f'<rect x="44" y="126" width="520" height="212" rx="10" fill="{BG2}" stroke="{LINE}"/>')
    s.append(f'<rect x="44" y="126" width="520" height="30" rx="10" fill="#0d1626"/>')
    s.append(f'<rect x="44" y="146" width="520" height="10" fill="#0d1626"/>')
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        s.append(f'<circle cx="{62 + i*16}" cy="141" r="4.5" fill="{c}"/>')
    s.append(mono(120, 145, "github.com / UniquePratham / build", 11, DIM))
    s.append(mono(64, 186, "> turn_curiosity_into_impact()", 13, ACC))

    # three step boxes
    steps = [("01", "IDEATE", ACC), ("02", "ENGINEER", ACC), ("03", "SHIP", ACC2)]
    for i, (num, label, col) in enumerate(steps):
        x = 64 + i * 168
        s.append(f'<rect x="{x}" y="206" width="140" height="76" rx="8" fill="{BG0}" '
                 f'stroke="{col}" stroke-opacity="0.55"/>')
        s.append(display(x + 14, 236, num, 22, col, 0))
        s.append(eyebrow(x + 14, 262, label, MUTED, 10, 2.0))
        if i < 2:
            s.append(f'<path d="M{x+148} 244 h12 m-5 -5 l5 5 l-5 5" stroke="{DIM}" '
                     f'stroke-width="1.6" fill="none"/>')

    # three capability rows
    caps = [
        ("Modern Web & App Dev", "From first interaction to production.", 372),
        ("AI & Cloud Integration", "Scalable systems. Useful intelligence.", 452),
        ("Cyber Security & CTF", "Breaking things to build them better.", 532),
    ]
    for title, sub, y in caps:
        s.append(f'<line x1="44" y1="{y-26}" x2="564" y2="{y-26}" stroke="{LINE}" stroke-width="1"/>')
        s.append(f'<rect x="44" y="{y-14}" width="26" height="26" rx="6" fill="{ACC}" fill-opacity="0.12"/>')
        s.append(f'<path d="M52 {y-2} l5 5 l-5 5 M60 {y-2} l5 5 l-5 5" stroke="{ACC}" '
                 f'stroke-width="1.6" fill="none"/>')
        s.append(display(84, y + 4, title, 19, INK, -0.3))
        s.append(body(84, y + 24, sub, 12.5, MUTED))

    # ---- right panel
    s.append(f'<line x1="600" y1="30" x2="600" y2="620" stroke="{LINE}" stroke-width="1"/>')
    s.append(eyebrow(636, 46, "02 / LIFE OUTSIDE THE COMMIT", MUTED))
    s.append(display(632, 96, "MORE THAN A JOB TITLE.", 34, INK, -1.0))

    # progress ticks
    for i, w in enumerate([120, 120, 120]):
        s.append(f'<rect x="{636 + i*132}" y="112" width="{w}" height="3" rx="1.5" '
                 f'fill="{ACC if i == 0 else LINE}"/>')

    # photo card
    if img:
        s.append(f'<clipPath id="{uid}-clip"><rect x="636" y="136" width="230" height="230" rx="12"/></clipPath>')
        s.append(f'<rect x="636" y="136" width="230" height="230" rx="12" fill="{BG2}"/>')
        s.append(f'<image x="636" y="136" width="230" height="230" preserveAspectRatio="xMidYMid slice" '
                 f'clip-path="url(#{uid}-clip)" href="{img}"/>')
        s.append(f'<rect x="636" y="136" width="230" height="230" rx="12" fill="none" stroke="{LINE}"/>')

    # numbered list beside photo
    items = [("01", "FIND THE GAP", "Where the tooling hurts."),
             ("02", "BUILD THE FIX", "Small, sharp, shipped."),
             ("03", "SHARE IT", "Write it up, open the repo.")]
    for i, (num, title, sub) in enumerate(items):
        y = 176 + i * 74
        s.append(display(896, y, num, 26, ACC if i == 0 else DIM, 0))
        s.append(eyebrow(940, y - 6, title, INK, 11, 1.8))
        s.append(body(940, y + 14, sub, 12, MUTED))

    # bottom band
    s.append(f'<line x1="636" y1="404" x2="1156" y2="404" stroke="{LINE}" stroke-width="1"/>')
    s.append(eyebrow(636, 434, "MAKE THE NEXT MOVE.", DIM, 10, 2.2))
    s.append(display(632, 486, "Competitive Programming", 28, INK, -0.8))
    s.append(body(636, 514, "Algorithms under pressure. CTFs on weekends.", 13, MUTED))

    # waveform strip
    import math
    bars = []
    for i in range(64):
        hgt = 6 + abs(math.sin(i * 0.55)) * 26
        bars.append(f'<rect x="{636 + i*8}" y="{566 - hgt/2}" width="3" height="{hgt:.1f}" '
                    f'rx="1.5" fill="{ACC}" fill-opacity="{0.25 + 0.5*abs(math.sin(i*0.55)):.2f}"/>')
    s.append("".join(bars))
    s.append(eyebrow(636, 612, "02 / 03", DIM, 10, 2.2))
    s.append(slashes(1108, 596, 0.9, ACC2))

    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- stack
def stack():
    uid = "stack"
    W, H = 1200, 680
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Languages, frameworks and tools I use">']
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    s.append(eyebrow(44, 46, "03 / MY ENGINE ROOM", MUTED))
    s.append(display(40, 100, "TOOLS CHANGE. CURIOSITY DOESN'T.", 42, INK, -1.2))
    s.append(eyebrow(44, 128, "LANGUAGES / SYSTEMS / INTELLIGENCE", DIM, 11, 2.4))
    s.append(slashes(1092, 74, 1.0, ACC))

    # ---- orbit diagram
    cx, cy = 300, 400
    s.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{LINE}" stroke-width="1"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="205" fill="none" stroke="{LINE}" stroke-width="1" stroke-opacity="0.6"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="255" fill="none" stroke="{LINE}" stroke-width="1" stroke-opacity="0.35"/>')

    # centre cube
    s.append(f'<rect x="{cx-52}" y="{cy-52}" width="104" height="104" rx="14" fill="{BG2}" '
             f'stroke="{ACC}" stroke-opacity="0.5"/>')
    s.append(display(cx, cy + 14, "PA", 40, ACC, -1, "middle"))

    # orbiting nodes
    import math
    nodes = [
        ("TS", 0.0, 150, ACC), ("Py", 0.9, 150, ACC), ("JS", 1.8, 150, ACC),
        ("C", 2.7, 150, ACC2), ("Go", 3.6, 150, ACC2), ("Re", 4.5, 150, ACC),
        ("Nx", 0.45, 205, ACC), ("Nd", 1.35, 205, ACC), ("Mg", 2.25, 205, ACC2),
        ("LLM", 3.15, 205, ACC2), ("AWS", 4.05, 205, ACC), ("CTF", 4.95, 205, ACC2),
    ]
    for label, ang, rad, col in nodes:
        x = cx + math.cos(ang) * rad
        y = cy + math.sin(ang) * rad
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" '
                 f'stroke-opacity="0.18" stroke-width="1"/>')
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="26" fill="{BG0}" stroke="{col}" stroke-opacity="0.55"/>')
        s.append(mono(x, y + 4, label, 12, col, 0, "middle", "700"))

    # ---- right column
    s.append(f'<line x1="600" y1="30" x2="600" y2="650" stroke="{LINE}" stroke-width="1"/>')

    groups = [
        ("01 / LANGUAGES", [("TypeScript", "TS"), ("Python", "Py"), ("JavaScript", "JS")], 176),
        ("02 / FRONTEND & RUNTIME", [("React", "Re"), ("Next.js", "Nx"), ("Node.js", "Nd")], 336),
        ("03 / BACKEND, CLOUD & AI", [("Express", "Ex"), ("MongoDB", "Mg"), ("LLM APIs", "AI")], 496),
    ]
    for title, items, y in groups:
        s.append(eyebrow(636, y, title, DIM, 10, 2.2))
        for i, (name, abbr) in enumerate(items):
            x = 636 + i * 176
            s.append(f'<rect x="{x}" y="{y+16}" width="160" height="86" rx="10" fill="{BG2}" stroke="{LINE}"/>')
            s.append(f'<rect x="{x}" y="{y+16}" width="160" height="86" rx="10" fill="{ACC}" fill-opacity="0.04"/>')
            s.append(f'<rect x="{x+14}" y="{y+30}" width="30" height="30" rx="7" fill="{ACC}" fill-opacity="0.14"/>')
            s.append(mono(x + 29, y + 50, abbr, 11, ACC, 0, "middle", "700"))
            s.append(display(x + 14, y + 84, name, 17, INK, -0.3))
            s.append(f'<rect x="{x+14}" y="{y+92}" width="40" height="2" rx="1" fill="{ACC}" fill-opacity="0.7"/>')

    s.append(eyebrow(44, 640, "CODE IS THE TOOL. IMPACT IS THE POINT.", DIM, 10, 2.2))
    s.append(eyebrow(636, 640, "BUILD / MENTOR / CREATE / REPEAT", DIM, 10, 2.2))

    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- dashboard
def dashboard(photo):
    uid = "dash"
    W, H = 1200, 800
    img = photo_b64(photo)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Builder credentials and public snapshot">']
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    # ghost headline behind the pass
    s.append(display(30, 130, "THE", 76, "#0c1524", -2))
    s.append(display(30, 200, "HUMAN.", 76, "#0c1524", -2))
    s.append(display(30, 762, "BEHIND THE CODE.", 42, "#0c1524", -1.5))

    # ---- builder pass
    px, py, pw, ph = 92, 190, 340, 470
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="{BG2}" stroke="{ACC}" stroke-opacity="0.4"/>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="6" rx="3" fill="{ACC}"/>')
    s.append(display(px + 20, py + 40, "PA / BUILDER PASS", 15, INK, 0.2))
    s.append(mono(px + pw - 20, py + 40, "1099", 13, ACC, 0, "end", "700"))

    if img:
        s.append(f'<clipPath id="{uid}-clip"><rect x="{px+20}" y="{py+58}" width="{pw-40}" height="200" rx="10"/></clipPath>')
        s.append(f'<rect x="{px+20}" y="{py+58}" width="{pw-40}" height="200" rx="10" fill="{BG0}"/>')
        s.append(f'<image x="{px+20}" y="{py+58}" width="{pw-40}" height="200" preserveAspectRatio="xMidYMid slice" '
                 f'clip-path="url(#{uid}-clip)" href="{img}"/>')
        s.append(f'<rect x="{px+20}" y="{py+58}" width="{pw-40}" height="200" rx="10" fill="none" stroke="{LINE}"/>')

    s.append(f'<rect x="{px+20}" y="{py+228}" width="150" height="26" rx="6" fill="{ACC}"/>')
    s.append(mono(px + 32, py + 246, "FULL STACK DEV", 10, BG0, 1.2, "start", "700"))

    s.append(display(px + 20, py + 316, "PRATHAM", 30, INK, -0.8))
    s.append(display(px + 20, py + 350, "AGARWAL", 30, ACC, -0.8))
    s.append(mono(px + 20, py + 374, "KOLKATA / INDIA", 11, MUTED, 1.4))

    # barcode
    import random
    random.seed(7)
    bx = px + 20
    for i in range(46):
        w = random.choice([1, 1, 2, 3])
        s.append(f'<rect x="{bx}" y="{py+396}" width="{w}" height="34" fill="{MUTED}" fill-opacity="0.55"/>')
        bx += w + random.choice([1, 2])
    s.append(mono(px + 20, py + 452, "INDEPENDENT BUILDER ID · UNIQUEPRATHAM", 9, DIM, 1.0))

    # ---- right column
    s.append(eyebrow(500, 46, "04 / BUILDER CREDENTIALS", MUTED))
    s.append(display(496, 100, "REAL WORK. REAL IMPACT.", 42, INK, -1.2))
    s.append(eyebrow(500, 128, "PUBLIC SNAPSHOT / 14 DEC 2026", DIM, 10, 2.2))

    # stat tiles
    stats = [("REPOSITORIES", "68", "PUBLIC GITHUB"), ("CONTRIBUTIONS", "204", "LAST 12 MONTHS"),
             ("FOLLOWERS", "19", "COMMUNITY")]
    for i, (label, val, sub) in enumerate(stats):
        x = 500 + i * 224
        s.append(f'<rect x="{x}" y="156" width="208" height="118" rx="10" fill="{BG2}" stroke="{LINE}"/>')
        s.append(eyebrow(x + 18, 182, label, DIM, 9.5, 2.0))
        s.append(display(x + 18, 232, val, 44, ACC if i == 0 else INK, -1.5))
        s.append(mono(x + 18, 256, sub, 9.5, DIM, 1.6))

    # repo bars
    s.append(eyebrow(500, 312, "SELECTED / PUBLIC REPOSITORIES", DIM, 10, 2.2))
    repos = [("Terminator", 100), ("tidycsv", 72), ("regexlab", 58), ("locally-uncensored", 46)]
    for i, (name, pct) in enumerate(repos):
        y = 344 + i * 52
        s.append(mono(500, y, name, 13, INK, 0.2))
        s.append(f'<rect x="500" y="{y+10}" width="656" height="8" rx="4" fill="{BG0}"/>')
        s.append(f'<rect x="500" y="{y+10}" width="{656*pct/100:.0f}" height="8" rx="4" fill="url(#{uid}-accent)"/>')

    # now card
    s.append(f'<rect x="500" y="576" width="656" height="112" rx="12" fill="{BG2}" stroke="{ACC}" stroke-opacity="0.3"/>')
    s.append(f'<rect x="520" y="596" width="62" height="24" rx="6" fill="{ACC2}"/>')
    s.append(mono(551, 612, "NOW", 10, INK, 1.4, "middle", "700"))
    s.append(display(520, 654, "M.Tech CSE at IIT Kharagpur", 24, INK, -0.6))
    s.append(body(520, 676, "Building tools between coursework. Shipping on weekends.", 12.5, MUTED))

    s.append(eyebrow(500, 740, "GROW WITH PRATHAM // UNIQUEPRATHAM", DIM, 10, 2.2))
    s.append(slashes(1108, 726, 0.9, ACC))

    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- connect
def connect(photo):
    uid = "conn"
    W, H = 1200, 640
    img = photo_b64(photo)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Connect with Pratham Agarwal">']
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    s.append(eyebrow(44, 46, "05 / START A CONVERSATION", MUTED))
    s.append(display(40, 118, "LET'S", 68, INK, -2))
    s.append(display(40, 186, "CONNECT.", 68, ACC, -2))

    if img:
        s.append(f'<clipPath id="{uid}-clip"><rect x="44" y="222" width="300" height="356" rx="14"/></clipPath>')
        s.append(f'<rect x="44" y="222" width="300" height="356" rx="14" fill="{BG2}"/>')
        s.append(f'<image x="44" y="222" width="300" height="356" preserveAspectRatio="xMidYMid slice" '
                 f'clip-path="url(#{uid}-clip)" href="{img}"/>')
        s.append(f'<rect x="44" y="222" width="300" height="356" rx="14" fill="none" stroke="{LINE}"/>')

    # right column
    s.append(display(420, 96, "BUILD SOMETHING GREAT.", 38, INK, -1.2))
    s.append(body(424, 126, "Ideas. Opportunities. Your next move.", 14, MUTED))
    s.append(slashes(1092, 74, 1.0, ACC))

    links = [
        ("LinkedIn", "Connect & exchange ideas", "linkedin.com/in/uniquepratham", ACC),
        ("X / Twitter", "@unique_pratham", "x.com/unique_pratham", ACC2),
        ("Instagram", "@unique_pratham", "instagram.com/unique_pratham", ACC),
        ("Portfolio", "uniquepratham-portfolio.web.app", "See the work", ACC2),
    ]
    for i, (name, sub, url, col) in enumerate(links):
        y = 168 + i * 96
        s.append(f'<rect x="420" y="{y}" width="736" height="80" rx="10" fill="{BG2}" stroke="{LINE}"/>')
        s.append(f'<rect x="420" y="{y}" width="4" height="80" rx="2" fill="{col}"/>')
        s.append(f'<rect x="444" y="{y+22}" width="36" height="36" rx="8" fill="{col}" fill-opacity="0.16"/>')
        s.append(mono(462, y + 45, name[0], 15, col, 0, "middle", "700"))
        s.append(display(496, y + 36, name, 20, INK, -0.4))
        s.append(mono(496, y + 58, sub, 11, MUTED, 0.3))
        s.append(f'<path d="M1108 {y+40} h16 m-6 -6 l6 6 l-6 6" stroke="{col}" stroke-width="1.8" fill="none"/>')

    s.append(eyebrow(420, 596, "GOOD PEOPLE. GOOD IDEAS. LET'S TALK.", DIM, 10, 2.2))

    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- main
def main():
    photo = os.path.join(HERE, "photo.png")
    if not os.path.exists(photo):
        photo = os.path.join(HERE, "avatar.png")

    cards = {
        "hero.svg": hero(photo),
        "about-life.svg": about(photo),
        "stack.svg": stack(),
        "id-dashboard.svg": dashboard(photo),
        "connect.svg": connect(photo),
    }
    for name, svg in cards.items():
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"{name:22s} {len(svg):>8,} chars")


if __name__ == "__main__":
    main()
