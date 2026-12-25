"""Generates the profile README artwork ("flashlight" theme).

Usage: python3 scripts/gen.py assets
"""
import os
import random
import sys
import textwrap
from html import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

# Palette from the avatar: near-black warm shadows, a wall lit by a weak warm light.
BLACK = "#050403"
EDGE = "#2a221b"
BONE = "#e6d5bb"
LIT = "#cdbda2"
DUST = "#b9a788"
AMBER = "#d9a565"
SCRATCH = "#0a0705"

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

LANG = {"PHP": "#9c98d6", "Python": "#7fb0dc", "TypeScript": "#6fa6e6", "HCL": "#b493e6"}

GRAIN = """<filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="11" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 0.92  0 0 0 0 0.8  0 0 0 OPACITY 0"/>
    </filter>"""
STAIN = """<filter id="stain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves="3" seed="SEED"/>
      <feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.5 -0.55"/>
    </filter>"""
WARM = """<radialGradient id="warm" GEOM>
      <stop offset="0" stop-color="#8f7350"/><stop offset="0.6" stop-color="#4d3c29"/><stop offset="1" stop-color="#241b13"/>
    </radialGradient>"""
BEAM = """<radialGradient id="beamg">
      <stop offset="0" stop-color="#fff"/><stop offset="0.55" stop-color="#fff" stop-opacity="0.85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>"""
MOTE_CSS = """.mote { opacity: 0; animation: drift 10s linear infinite; }
      @keyframes drift { 0% { opacity: 0; transform: translate(0, 14px); } 20% { opacity: .7; } 80% { opacity: .5; } 100% { opacity: 0; transform: translate(18px, -46px); } }
      .jit { animation: jit 3.1s steps(1) infinite; }
      @keyframes jit { 0%, 100% { opacity: 1; } 55% { opacity: .8; } 57% { opacity: 1; } 83% { opacity: .6; } 84% { opacity: 1; } }
      @media (prefers-reduced-motion: reduce) { .mote, .jit { animation: none; } }"""


def motes(n, seed, w, h, x0=0):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        out.append(
            f'<circle class="mote" cx="{rnd.uniform(x0, w):.0f}" cy="{rnd.uniform(20, h - 10):.0f}" r="{rnd.uniform(0.8, 2.4):.1f}" fill="#f1dfbd" '
            f'style="animation-duration:{rnd.uniform(7, 16):.1f}s;animation-delay:{-rnd.uniform(0, 16):.1f}s"/>'
        )
    return "".join(out)


def tally(x, y, h=44, strokes=5):
    """Scratched tally marks: up to four uprights and a slash."""
    s = "".join(f"M{x + i * h * 0.3:.1f} {y} l{(-1) ** i * 2} {h} " for i in range(min(strokes, 4)))
    if strokes == 5:
        s += f"M{x - h * 0.23:.1f} {y + h * 0.77:.1f} L{x + h * 1.14:.1f} {y + h * 0.18:.1f} "
    return s


def sweep(attr, values):
    spl = ";".join([".45 0 .55 1"] * 4)
    return (
        f'<animate attributeName="{attr}" dur="16s" repeatCount="indefinite" calcMode="spline" '
        f'keyTimes="0;0.3;0.5;0.8;1" values="{values}" keySplines="{spl}"/>'
    )


def write(name, svg):
    open(os.path.join(OUT, name), "w").write(svg)


def header():
    W, H = 1280, 400
    tagline = "Voice agents, speech recognition and modules for MikoPBX"
    marks = "".join(tally(880 + i * 84, 250 + (i % 2) * 6) for i in range(4))

    def words(c1, c2, c3):
        return f"""<text x="66" y="232" font-family="{SANS}" font-size="132" font-weight="800" letter-spacing="6" fill="{c1}">EGOR</text>
      <text x="72" y="282" font-family="{MONO}" font-size="24" fill="{c2}">@excla1mmm</text>
      <text x="72" y="330" font-family="{SANS}" font-size="21" fill="{c3}">{tagline}</text>"""

    write(
        "header.svg",
        f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Egor, excla1mmm. Telephony, voice AI, DevSecOps. {tagline}.">
  <defs>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
    <radialGradient id="vig" cx="50%" cy="50%" r="72%">
      <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.85"/>
    </radialGradient>
    {BEAM}
    {WARM.replace("GEOM", "")}
    <mask id="beam" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <ellipse cx="300" cy="200" rx="300" ry="250" fill="url(#beamg)">
        {sweep("cx", "300;1040;1000;470;300")}
        {sweep("cy", "200;250;290;170;200")}
      </ellipse>
    </mask>
    {STAIN.replace("SEED", "5")}
    {GRAIN.replace("OPACITY", "0.22")}
    <style>
      {MOTE_CSS}
    </style>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BLACK}"/>
    {words("#1f1913", "#19140f", "#17120e")}
    <g mask="url(#beam)"><g class="jit">
      <rect width="{W}" height="{H}" fill="url(#warm)"/>
      <rect width="{W}" height="{H}" filter="url(#stain)" opacity=".45"/>
      <path d="{marks}" fill="none" stroke="{SCRATCH}" stroke-width="3.5" stroke-linecap="round"/>
      <text x="884" y="344" font-family="{MONO}" font-size="17" font-weight="700" letter-spacing="3" fill="{SCRATCH}">DO NOT ANSWER IT</text>
      <text x="72" y="92" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{DUST}">TELEPHONY / VOICE AI / DEVSECOPS</text>
      {words(BONE, AMBER, LIT)}
      {motes(46, 3, W, H)}
    </g></g>
    <rect width="{W}" height="{H}" filter="url(#grain)"/>
    <rect width="{W}" height="{H}" fill="url(#vig)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="17.5" fill="none" stroke="{EDGE}" stroke-width="1.5"/>
</svg>
""",
    )


def card(slug, n, title, desc, lang):
    W, H = 480, 168
    lines = textwrap.wrap(desc, 60)
    assert len(lines) <= 2, (slug, lines)
    tspans = "".join(f'<tspan x="28" dy="{0 if i == 0 else 21}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    rnd = random.Random(n * 7)
    # The beam is held by hand: it lands a little differently on every card.
    cx, cy = rnd.uniform(110, 230), rnd.uniform(48, 86)
    write(
        f"card-{slug}.svg",
        f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)}: {escape(desc)}">
  <defs>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
    <radialGradient id="spot" gradientUnits="userSpaceOnUse" cx="{cx:.0f}" cy="{cy:.0f}" r="330" gradientTransform="translate(0 {cy * 0.4:.0f}) scale(1 0.6)">
      <stop offset="0" stop-color="#7a6244"/><stop offset="0.45" stop-color="#3b2e20"/><stop offset="1" stop-color="{BLACK}"/>
    </radialGradient>
    {STAIN.replace("SEED", str(n + 2))}
    {GRAIN.replace("OPACITY", "0.2")}
    <style>
      {MOTE_CSS}
    </style>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BLACK}"/>
    <g class="jit" style="animation-delay:{-rnd.uniform(0, 3):.1f}s">
      <rect width="{W}" height="{H}" fill="url(#spot)"/>
      <rect width="{W}" height="{H}" filter="url(#stain)" opacity=".4"/>
      <path d="{tally(W - 64, H - 40, 20, ((n - 1) % 5) + 1)}" fill="none" stroke="{SCRATCH}" stroke-opacity=".9" stroke-width="2.2" stroke-linecap="round"/>
      {motes(7, n, W - 40, H, 20)}
    </g>
    <rect width="{W}" height="{H}" filter="url(#grain)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="13.25" fill="none" stroke="{EDGE}" stroke-width="1.5"/>
  <text x="28" y="40" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{DUST}" fill-opacity=".8">{n:02d}</text>
  <text x="{W - 28}" y="44" text-anchor="end" font-family="{SANS}" font-size="20" fill="{AMBER}">↗</text>
  <text x="28" y="70" font-family="{SANS}" font-size="21" font-weight="700" fill="{BONE}">{escape(title)}</text>
  <text x="28" y="96" font-family="{SANS}" font-size="14.5" fill="{LIT}">{tspans}</text>
  <circle cx="33" cy="{H - 24}" r="5" fill="{LANG[lang]}"/>
  <text x="46" y="{H - 19.5}" font-family="{MONO}" font-size="12.5" fill="{DUST}">{lang}</text>
</svg>
""",
    )


def section(slug, n, title):
    W, H = 1280, 56
    # Sits on GitHub's own background, so the colours must read on both white and #0d1117.
    tx = 20 + n * 9
    lx = tx + len(title) * 18.3 + 36
    write(
        f"section-{slug}.svg",
        f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)}">
  <path d="{tally(4, 15, 28, n)}" fill="none" stroke="#a67c4e" stroke-width="3" stroke-linecap="round"/>
  <text x="{tx}" y="37" font-family="{MONO}" font-size="22" letter-spacing="5" fill="#8a826f">{escape(title.upper())}</text>
  <rect x="{lx:.0f}" y="28" width="{W - lx:.0f}" height="1.5" fill="#8a826f" opacity="0.45"/>
</svg>
""",
    )


def footer():
    W, H = 1280, 96
    marks = "".join(tally(60 + i * 62, 30 + (i * 7 % 5), 34) for i in range(19))
    write(
        "footer.svg",
        f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="presentation">
  <defs>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
    {BEAM}
    {WARM.replace("GEOM", "")}
    <mask id="beam" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <ellipse cx="1000" cy="48" rx="260" ry="120" fill="url(#beamg)">
        {sweep("cx", "1000;240;300;860;1000")}
      </ellipse>
    </mask>
    {STAIN.replace("SEED", "9")}
    {GRAIN.replace("OPACITY", "0.22")}
    <style>
      {MOTE_CSS}
    </style>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BLACK}"/>
    <g mask="url(#beam)"><g class="jit">
      <rect width="{W}" height="{H}" fill="url(#warm)"/>
      <rect width="{W}" height="{H}" filter="url(#stain)" opacity=".45"/>
      <path d="{marks}" fill="none" stroke="{SCRATCH}" stroke-width="3" stroke-linecap="round"/>
      {motes(14, 4, W, H)}
    </g></g>
    <rect width="{W}" height="{H}" filter="url(#grain)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="13.25" fill="none" stroke="{EDGE}" stroke-width="1.5"/>
</svg>
""",
    )


CARDS = [
    ("mikopbx-mcp", "mikopbx-mcp", "MCP server that lets AI assistants read calls, employees, queues and routes via the MikoPBX REST API", "TypeScript"),
    ("voiceagent-runtime", "ModuleVoiceAgent-runtime", "Cloud runtime of the MikoPBX AI voice secretary: speech recognition, LLM and TTS", "Python"),
    ("voiceagent-worker", "VoiceAgentWorkerDocker", "The same voice agent fully on-premises: GigaAM, Piper and llama.cpp in one container", "Python"),
    ("local-stt", "ModuleLocalSpeechToText", "Call transcription that keeps recordings inside the PBX and recognizes them on a local worker", "PHP"),
    ("messenger-hub", "ModuleMessengerHub", "Delivers PBX and module events to Telegram and MAX bots", "PHP"),
    ("module-applications", "module-applications", "Automated validation and review pipeline for third-party MikoPBX marketplace modules", "Python"),
    ("grapple", "Grapple", "Detects unpinned and compromised GitHub Actions before they become a supply chain attack", "Python"),
    ("url-shortener", "url-shortener", "URL shortener with a full DevSecOps pipeline: Terraform, AWS, CI/CD, Prometheus and Grafana", "HCL"),
]

header()
for i, (slug, title, desc, lang) in enumerate(CARDS, 1):
    card(slug, i, title, desc, lang)
section("voice", 1, "Voice AI and telephony")
section("security", 2, "Security and infrastructure")
section("opensource", 3, "Open source")
footer()
print(sorted(os.listdir(OUT)))
