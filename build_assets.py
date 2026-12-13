#!/usr/bin/env python3
"""
Generate the profile README SVG cards.

Design: dark glass card, mono eyebrow labels, condensed display type,
accent-coloured key words, diagonal /// brand mark, photo panel.

Animation is CSS-only (GitHub strips <script> but keeps <style> and SMIL),
so every card carries a <style> block with keyframes.

Run:  python build_assets.py
Out:  assets/*.svg
"""
import base64
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- theme
BG0 = "#05080f"
BG1 = "#0a1020"
BG2 = "#111a2e"
LINE = "#1e2c47"
INK = "#eef4ff"
MUTED = "#8fa3c4"
DIM = "#5a6d8c"
ACC = "#22d3ee"
ACC2 = "#a855f7"

DISP = "'Arial Black','Helvetica Neue',Impact,sans-serif"
MONO = "'Consolas','SF Mono','DejaVu Sans Mono',monospace"
BODY = "'Segoe UI','Helvetica Neue',Arial,sans-serif"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace("'", "&#39;"))


def img_b64(name):
    path = os.path.join(HERE, name)
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()


def style_block(uid):
    """CSS animations. GitHub keeps <style> inside SVG."""
    return f"""
  <style>
    @keyframes {uid}-rise {{
      from {{ opacity: 0; transform: translateY(14px); }}
      to   {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes {uid}-fade {{
      from {{ opacity: 0; }}
      to   {{ opacity: 1; }}
    }}
    @keyframes {uid}-pulse {{
      0%, 100% {{ opacity: 0.35; }}
      50%      {{ opacity: 1; }}
    }}
    @keyframes {uid}-spin {{
      from {{ transform: rotate(0deg); }}
      to   {{ transform: rotate(360deg); }}
    }}
    @keyframes {uid}-spin-rev {{
      from {{ transform: rotate(360deg); }}
      to   {{ transform: rotate(0deg); }}
    }}
    @keyframes {uid}-drift {{
      0%, 100% {{ transform: translateY(0); }}
      50%      {{ transform: translateY(-6px); }}
    }}
    @keyframes {uid}-blink {{
      0%, 49%   {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes {uid}-bar {{
      from {{ transform: scaleX(0); }}
      to   {{ transform: scaleX(1); }}
    }}
    @keyframes {uid}-marquee {{
      from {{ transform: translateX(0); }}
      to   {{ transform: translateX(-50%); }}
    }}
    @keyframes {uid}-type {{
      from {{ width: 0; }}
      to   {{ width: 100%; }}
    }}
    .{uid}-rise  {{ animation: {uid}-rise 0.7s cubic-bezier(.2,.7,.3,1) both; }}
    .{uid}-fade  {{ animation: {uid}-fade 1.1s ease both; }}
    .{uid}-pulse {{ animation: {uid}-pulse 2.4s ease-in-out infinite; }}
    .{uid}-drift {{ animation: {uid}-drift 5s ease-in-out infinite; }}
    .{uid}-blink {{ animation: {uid}-blink 1.1s step-end infinite; }}
    .{uid}-spin  {{ animation: {uid}-spin 26s linear infinite; transform-origin: center; }}
    .{uid}-spinr {{ animation: {uid}-spin-rev 34s linear infinite; transform-origin: center; }}
    .{uid}-bar   {{ animation: {uid}-bar 1.1s cubic-bezier(.2,.7,.3,1) both; transform-origin: left; }}
    .{uid}-marquee {{ animation: {uid}-marquee 22s linear infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .{uid}-rise, .{uid}-fade, .{uid}-pulse, .{uid}-drift,
      .{uid}-blink, .{uid}-spin, .{uid}-spinr, .{uid}-bar, .{uid}-marquee {{
        animation: none !important;
      }}
    }}
  </style>"""


def defs(uid):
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
    <linearGradient id="{uid}-accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ACC}"/>
      <stop offset="100%" stop-color="#67e8f9"/>
    </linearGradient>
    <pattern id="{uid}-grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{LINE}" stroke-width="1" stroke-opacity="0.35"/>
    </pattern>
  </defs>"""


def frame(uid, w, h, r=18):
    return f"""
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#{uid}-bg)"/>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#{uid}-grid)" opacity="0.5"/>
  <ellipse cx="{int(w*0.18)}" cy="{int(h*0.1)}" rx="{int(w*0.42)}" ry="{int(h*0.5)}" fill="url(#{uid}-glow)"/>
  <ellipse cx="{int(w*0.88)}" cy="{int(h*0.92)}" rx="{int(w*0.38)}" ry="{int(h*0.55)}" fill="url(#{uid}-glow2)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="{r}" fill="none" stroke="{LINE}" stroke-width="1"/>"""


def slashes(x, y, scale=1.0, color=ACC, cls=""):
    s = scale
    out = []
    for i in range(3):
        ox = x + i * 11 * s
        out.append(
            f'<path d="M{ox:.1f} {y:.1f} l{5*s:.1f} 0 l{-9*s:.1f} {16*s:.1f} '
            f'l{-5*s:.1f} 0 Z" fill="{color}"/>'
        )
    joined = "".join(out)
    return f'<g class="{cls}">{joined}</g>' if cls else joined


def eyebrow(x, y, text, color=DIM, size=11, spacing=2.6, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'fill="{color}" letter-spacing="{spacing}"{c}>{esc(text)}</text>')


def display(x, y, text, size=64, fill=INK, spacing=-1.5, anchor="start", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" font-family="{DISP}" font-size="{size}" '
            f'font-weight="900" fill="{fill}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}"{c}>{esc(text)}</text>')


def mono(x, y, text, size=13, fill=MUTED, spacing=0.4, anchor="start",
         weight="400", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'fill="{fill}" letter-spacing="{spacing}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{c}>{esc(text)}</text>')


def body(x, y, text, size=14, fill=MUTED, anchor="start", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" font-family="{BODY}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}"{c}>{esc(text)}</text>')


def photo(uid, x, y, w, h, name, r=12):
    """Place a pre-cropped photo at its native aspect - no slicing, no distortion."""
    data = img_b64(name)
    if not data:
        return ""
    return (
        f'<clipPath id="{uid}-clip-{name}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{BG2}"/>'
        f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" '
        f'clip-path="url(#{uid}-clip-{name})" href="{data}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{LINE}"/>'
    )


# ---------------------------------------------------------------- hero
def hero():
    uid = "hero"
    W, H = 1200, 640
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Pratham Agarwal — Full Stack Developer">']
    s.append(style_block(uid))
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    s.append(eyebrow(44, 46, "PA / FULL STACK DEVELOPER", MUTED, cls=f"{uid}-fade"))
    s.append(eyebrow(430, 46, "KOLKATA, IN", MUTED, cls=f"{uid}-fade"))
    s.append(slashes(1092, 34, 1.0, ACC, cls=f"{uid}-drift"))
    s.append(f'<line x1="44" y1="66" x2="1156" y2="66" stroke="{LINE}" stroke-width="1"/>')

    s.append(f'<rect x="44" y="96" width="150" height="30" rx="6" fill="{ACC}" fill-opacity="0.12" '
             f'stroke="{ACC}" stroke-opacity="0.45"/>')
    s.append(eyebrow(58, 116, "OPEN TO COLLABS", ACC, 10, 2.2))
    s.append(f'<circle cx="212" cy="111" r="4" fill="{ACC}" class="{uid}-pulse"/>')

    s.append(body(44, 176, "Hi there, I'm", 17, MUTED, cls=f"{uid}-rise"))
    s.append(display(40, 288, "PRATHAM", 92, INK, cls=f"{uid}-rise"))
    s.append(display(40, 384, "AGARWAL", 92, ACC, cls=f"{uid}-rise"))

    s.append(display(44, 434, "Full Stack Developer", 22, INK, -0.3, cls=f"{uid}-rise"))
    s.append(body(44, 468, "Building products end-to-end — from C to LLMs.", 14, MUTED, cls=f"{uid}-rise"))
    s.append(body(44, 490, "Security-minded. Ships things that stay shipped.", 14, MUTED, cls=f"{uid}-rise"))

    s.append(slashes(560, 424, 0.9, ACC2, cls=f"{uid}-drift"))
    s.append(display(560, 452, "BUILD.", 20, INK, -0.5))
    s.append(display(560, 476, "SHIP.", 20, INK, -0.5))

    s.append(f'<line x1="44" y1="540" x2="700" y2="540" stroke="{LINE}" stroke-width="1"/>')
    for label, x in [("Kolkata", 44), ("IIT Kharagpur", 210), ("68 repos", 420), ("19 followers", 560)]:
        s.append(f'<circle cx="{x+4}" cy="572" r="3" fill="{ACC}" fill-opacity="0.8"/>')
        s.append(mono(x + 16, 577, label, 12, MUTED))

    # --- scrolling marquee strip along the bottom
    words = ["FULL STACK", "CYBER SECURITY", "CTF", "AI / LLM", "SYSTEMS", "DESIGN"]
    strip = "   ◆   ".join(words)
    # duplicate so the -50% translate loops seamlessly
    s.append(f'<clipPath id="{uid}-marq"><rect x="44" y="596" width="656" height="26"/></clipPath>')
    s.append(f'<g clip-path="url(#{uid}-marq)">')
    s.append(f'<g class="{uid}-marquee">')
    s.append(mono(44, 614, strip + "   ◆   " + strip + "   ◆   ", 11, ACC, 3.2))
    s.append("</g></g>")

    s.append(photo(uid, 700, 96, 375, 500, "photo-portrait.jpg", 14))

    s.append(f'<rect x="860" y="486" width="286" height="62" rx="10" fill="{BG0}" fill-opacity="0.92" '
             f'stroke="{ACC}" stroke-opacity="0.35"/>')
    s.append(slashes(878, 500, 0.85, ACC))
    s.append(display(920, 514, "ENGINEER / BUILDER", 15, INK, 0.2))
    s.append(mono(920, 534, "@UniquePratham", 11, MUTED))

    s.append(eyebrow(880, 612, "01 / ENGINEERED TO EVOLVE", DIM, 10, 2.2))
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- about
def about():
    uid = "about"
    W, H = 1200, 650
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="What I build and what I do outside it">']
    s.append(style_block(uid))
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    s.append(eyebrow(44, 46, "01 / FROM THOUGHT TO THING", MUTED))
    s.append(display(40, 96, "IDEAS. BUILT DIFFERENT.", 40, INK, -1.0, cls=f"{uid}-rise"))

    s.append(f'<rect x="44" y="126" width="520" height="212" rx="10" fill="{BG2}" stroke="{LINE}"/>')
    s.append(f'<rect x="44" y="126" width="520" height="30" rx="10" fill="#0d1626"/>')
    s.append(f'<rect x="44" y="146" width="520" height="10" fill="#0d1626"/>')
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        s.append(f'<circle cx="{62 + i*16}" cy="141" r="4.5" fill="{c}"/>')
    s.append(mono(120, 145, "github.com / UniquePratham / build", 11, DIM))
    s.append(mono(64, 186, "> turn_curiosity_into_impact()", 13, ACC))
    s.append(f'<rect x="330" y="176" width="8" height="14" fill="{ACC}" class="{uid}-blink"/>')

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

    s.append(f'<line x1="600" y1="30" x2="600" y2="620" stroke="{LINE}" stroke-width="1"/>')
    s.append(eyebrow(636, 46, "02 / LIFE OUTSIDE THE COMMIT", MUTED))
    s.append(display(632, 96, "MORE THAN A JOB TITLE.", 34, INK, -1.0, cls=f"{uid}-rise"))

    for i, w in enumerate([120, 120, 120]):
        s.append(f'<rect x="{636 + i*132}" y="112" width="{w}" height="3" rx="1.5" '
                 f'fill="{ACC if i == 0 else LINE}"/>')

    s.append(photo(uid, 636, 136, 230, 230, "photo-square.jpg", 12))

    items = [("01", "FIND THE GAP", "Where the tooling hurts."),
             ("02", "BUILD THE FIX", "Small, sharp, shipped."),
             ("03", "SHARE IT", "Write it up, open the repo.")]
    for i, (num, title, sub) in enumerate(items):
        y = 176 + i * 74
        s.append(display(896, y, num, 26, ACC if i == 0 else DIM, 0))
        s.append(eyebrow(940, y - 6, title, INK, 11, 1.8))
        s.append(body(940, y + 14, sub, 12, MUTED))

    s.append(f'<line x1="636" y1="404" x2="1156" y2="404" stroke="{LINE}" stroke-width="1"/>')
    s.append(eyebrow(636, 434, "MAKE THE NEXT MOVE.", DIM, 10, 2.2))
    s.append(display(632, 486, "Competitive Programming", 28, INK, -0.8))
    s.append(body(636, 514, "Algorithms under pressure. CTFs on weekends.", 13, MUTED))

    bars = []
    for i in range(64):
        hgt = 6 + abs(math.sin(i * 0.55)) * 26
        op = 0.25 + 0.5 * abs(math.sin(i * 0.55))
        delay = f"{(i % 12) * 0.12:.2f}s"
        bars.append(
            f'<rect x="{636 + i*8}" y="{566 - hgt/2:.1f}" width="3" height="{hgt:.1f}" rx="1.5" '
            f'fill="{ACC}" fill-opacity="{op:.2f}" class="{uid}-pulse" style="animation-delay:{delay}"/>'
        )
    s.append("".join(bars))
    s.append(eyebrow(636, 612, "02 / 03", DIM, 10, 2.2))
    s.append(slashes(1108, 596, 0.9, ACC2, cls=f"{uid}-drift"))

    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- stack
def stack():
    """Orbit diagram: visible rings, nodes evenly spaced on three radii."""
    uid = "stack"
    W, H = 1200, 680
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Languages, frameworks and tools I use">']
    s.append(style_block(uid))
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    s.append(eyebrow(44, 46, "03 / MY ENGINE ROOM", MUTED))
    s.append(display(40, 100, "TOOLS CHANGE. CURIOSITY DOESN'T.", 42, INK, -1.2, cls=f"{uid}-rise"))
    s.append(eyebrow(44, 128, "LANGUAGES / SYSTEMS / INTELLIGENCE", DIM, 11, 2.4))
    s.append(slashes(1092, 74, 1.0, ACC, cls=f"{uid}-drift"))

    cx, cy = 300, 392

    # --- orbit rings: visible, sized to stay inside the left panel
    s.append(f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{LINE}" stroke-width="1"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="146" fill="none" stroke="{LINE}" stroke-width="1"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="196" fill="none" stroke="{LINE}" stroke-width="1" stroke-opacity="0.7"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="146" fill="none" stroke="{ACC}" stroke-width="1.2" '
             f'stroke-opacity="0.35" stroke-dasharray="6 14" class="{uid}-spin"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="196" fill="none" stroke="{ACC2}" stroke-width="1.2" '
             f'stroke-opacity="0.28" stroke-dasharray="4 18" class="{uid}-spinr"/>')

    s.append(f'<rect x="{cx-48}" y="{cy-48}" width="96" height="96" rx="14" fill="{BG2}" '
             f'stroke="{ACC}" stroke-opacity="0.5"/>')
    s.append(display(cx, cy + 13, "PA", 36, ACC, -1, "middle"))

    # 12 nodes: 3 / 4 / 5 per ring, evenly spaced, no two within 50px
    layout = [
        ("TS", 96, -90, ACC), ("Py", 96, 30, ACC), ("JS", 96, 150, ACC),
        ("C", 146, -135, ACC2), ("Go", 146, -45, ACC2), ("Re", 146, 45, ACC), ("Nx", 146, 135, ACC),
        ("Nd", 196, -126, ACC), ("Mg", 196, -54, ACC2), ("LLM", 196, 18, ACC2),
        ("AWS", 196, 90, ACC), ("CTF", 196, 162, ACC2),
    ]
    for label, rad, deg, col in layout:
        a = math.radians(deg)
        x = cx + math.cos(a) * rad
        y = cy + math.sin(a) * rad
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" '
                 f'stroke-opacity="0.14" stroke-width="1"/>')
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="{BG0}" stroke="{col}" stroke-opacity="0.6"/>')
        s.append(mono(x, y + 4, label, 10, col, 0, "middle", "700"))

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
def dashboard():
    uid = "dash"
    W, H = 1200, 800
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Builder credentials and public snapshot">']
    s.append(style_block(uid))
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    s.append(display(30, 130, "THE", 76, "#0c1524", -2))
    s.append(display(30, 200, "HUMAN.", 76, "#0c1524", -2))
    s.append(display(30, 762, "BEHIND THE CODE.", 42, "#0c1524", -1.5))

    px, py, pw, ph = 92, 190, 340, 470
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="{BG2}" stroke="{ACC}" stroke-opacity="0.4"/>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="6" rx="3" fill="{ACC}"/>')
    s.append(display(px + 20, py + 40, "PA / BUILDER PASS", 15, INK, 0.2))
    s.append(mono(px + pw - 20, py + 40, "1099", 13, ACC, 0, "end", "700"))

    # photo 260x260 -> occupies py+58 .. py+318
    s.append(photo(uid, px + 20, py + 58, 260, 260, "photo-card.jpg", 10))

    # role chip sits on the photo's bottom edge
    s.append(f'<rect x="{px+20}" y="{py+300}" width="150" height="26" rx="6" fill="{ACC}"/>')
    s.append(mono(px + 32, py + 318, "FULL STACK DEV", 10, BG0, 1.2, "start", "700"))

    # name block below the photo
    s.append(display(px + 20, py + 362, "PRATHAM", 28, INK, -0.8))
    s.append(display(px + 20, py + 392, "AGARWAL", 28, ACC, -0.8))
    s.append(mono(px + 20, py + 414, "KOLKATA / INDIA", 10.5, MUTED, 1.4))

    # barcode
    random.seed(7)
    bx = px + 20
    for i in range(46):
        w = random.choice([1, 1, 2, 3])
        s.append(f'<rect x="{bx}" y="{py+430}" width="{w}" height="26" fill="{MUTED}" fill-opacity="0.5"/>')
        bx += w + random.choice([1, 2])
    s.append(mono(px + 20, py + 468, "INDEPENDENT BUILDER ID", 8, DIM, 1.0))

    s.append(eyebrow(500, 46, "04 / BUILDER CREDENTIALS", MUTED))
    s.append(display(496, 100, "REAL WORK. REAL IMPACT.", 42, INK, -1.2, cls=f"{uid}-rise"))
    s.append(eyebrow(500, 128, "PUBLIC SNAPSHOT / 14 DEC 2026", DIM, 10, 2.2))

    stats = [("REPOSITORIES", "68", "PUBLIC GITHUB"), ("CONTRIBUTIONS", "204", "LAST 12 MONTHS"),
             ("FOLLOWERS", "19", "COMMUNITY")]
    for i, (label, val, sub) in enumerate(stats):
        x = 500 + i * 224
        s.append(f'<rect x="{x}" y="156" width="208" height="118" rx="10" fill="{BG2}" stroke="{LINE}"/>')
        s.append(eyebrow(x + 18, 182, label, DIM, 9.5, 2.0))
        s.append(display(x + 18, 232, val, 44, ACC if i == 0 else INK, -1.5))
        s.append(mono(x + 18, 256, sub, 9.5, DIM, 1.6))

    s.append(eyebrow(500, 312, "SELECTED / PUBLIC REPOSITORIES", DIM, 10, 2.2))
    repos = [("Terminator", 100), ("tidycsv", 72), ("regexlab", 58), ("locally-uncensored", 46)]
    for i, (name, pct) in enumerate(repos):
        y = 344 + i * 52
        s.append(mono(500, y, name, 13, INK, 0.2))
        s.append(f'<rect x="500" y="{y+10}" width="656" height="8" rx="4" fill="{BG0}"/>')
        s.append(f'<rect x="500" y="{y+10}" width="{656*pct/100:.0f}" height="8" rx="4" '
                 f'fill="url(#{uid}-accent)" class="{uid}-bar" style="animation-delay:{i*0.12:.2f}s"/>')

    s.append(f'<rect x="500" y="576" width="656" height="112" rx="12" fill="{BG2}" stroke="{ACC}" stroke-opacity="0.3"/>')
    s.append(f'<rect x="520" y="596" width="62" height="24" rx="6" fill="{ACC2}"/>')
    s.append(mono(551, 612, "NOW", 10, INK, 1.4, "middle", "700"))
    s.append(display(520, 654, "M.Tech CSE at IIT Kharagpur", 24, INK, -0.6))
    s.append(body(520, 676, "Building tools between coursework. Shipping on weekends.", 12.5, MUTED))

    s.append(eyebrow(500, 740, "GROW WITH PRATHAM // UNIQUEPRATHAM", DIM, 10, 2.2))
    s.append(slashes(1108, 726, 0.9, ACC, cls=f"{uid}-drift"))

    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- connect
def connect():
    uid = "conn"
    W, H = 1200, 640
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" aria-label="Connect with Pratham Agarwal">']
    s.append(style_block(uid))
    s.append(defs(uid))
    s.append(frame(uid, W, H))

    s.append(eyebrow(44, 46, "05 / START A CONVERSATION", MUTED))
    s.append(display(40, 118, "LET'S", 68, INK, -2, cls=f"{uid}-rise"))
    s.append(display(40, 186, "CONNECT.", 68, ACC, -2, cls=f"{uid}-rise"))

    s.append(photo(uid, 44, 222, 267, 356, "photo-tall.jpg", 14))

    s.append(display(420, 96, "BUILD SOMETHING GREAT.", 38, INK, -1.2, cls=f"{uid}-rise"))
    s.append(body(424, 126, "Ideas. Opportunities. Your next move.", 14, MUTED))
    s.append(slashes(1092, 74, 1.0, ACC, cls=f"{uid}-drift"))

    links = [
        ("LinkedIn", "Connect & exchange ideas", ACC),
        ("X / Twitter", "@unique_pratham", ACC2),
        ("Instagram", "@unique_pratham", ACC),
        ("Portfolio", "uniquepratham-portfolio.web.app", ACC2),
    ]
    for i, (name, sub, col) in enumerate(links):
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


def main():
    cards = {
        "hero.svg": hero(),
        "about-life.svg": about(),
        "stack.svg": stack(),
        "id-dashboard.svg": dashboard(),
        "connect.svg": connect(),
    }
    for name, svg in cards.items():
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"{name:22s} {len(svg):>8,} chars")


if __name__ == "__main__":
    main()
