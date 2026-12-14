"""Generate the SVG assets used by README.md (dark, reddish-black, retro-futuristic).

Run from the repo root:  python3 scripts/build_assets.py
"""
import random
import re
import textwrap
from html import escape as esc

W = 1280
BG, RULE = "#12050a", "#3a1620"
RED, HOT, AMBER = "#ff2a3d", "#ff1f6d", "#ff8a3d"
TXT, MUTED = "#f6eced", "#ab8b92"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "'Helvetica Neue',-apple-system,'Segoe UI',Arial,sans-serif"
L, R = 60, 1220

STYLE = f"""<style>.m{{font-family:{MONO}}}.s{{font-family:{SANS}}}
.cur{{animation:b 1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
.tag{{opacity:0;animation:c 12s infinite}}.d2{{animation-delay:4s}}.d3{{animation-delay:8s}}
@keyframes c{{0%{{opacity:0}}3%{{opacity:1}}30%{{opacity:1}}33%{{opacity:0}}100%{{opacity:0}}}}
.pulse{{animation:p 3s ease-in-out infinite alternate}}@keyframes p{{to{{opacity:.55}}}}</style>"""

GLOW = """<filter id="glow" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur in="SourceAlpha" stdDeviation="5" result="b"/><feFlood flood-color="#ff2a3d" flood-opacity=".75"/><feComposite in2="b" operator="in" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="blur2" x="-5%" y="-500%" width="110%" height="1100%"><feGaussianBlur stdDeviation="5"/></filter>"""


def svg(h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f'<defs>{STYLE}{GLOW}{defs}</defs><rect width="{W}" height="{h}" fill="{BG}"/>{body}</svg>')


def hr(y, x1=L, x2=R, c=RULE):
    return f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="1" fill="{c}"/>'


def t(x, y, s, cls="s", size=18, fill=TXT, weight=400, anchor="start", ls=0, extra=""):
    return (f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" {extra}>{esc(s)}</text>')


def lab(x, y, s, fill=MUTED, anchor="start"):
    return t(x, y, s, "m", 13, fill, 600, anchor, 3)


# ------------------------------------------------------------------ hero (sun, horizon, grid)
def hero():
    H, HZ, CX = 470, 312, 640
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.randint(20, W-20)}" cy="{rnd.randint(70, 250)}" r="{rnd.choice([1, 1, 1.4, 1.8])}" '
        f'fill="#ffd9de" opacity="{rnd.choice([.35, .5, .8])}"/>' for _ in range(46))
    defs = f"""
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#34081a"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc247"/><stop offset=".38" stop-color="{AMBER}"/><stop offset=".72" stop-color="{HOT}"/><stop offset="1" stop-color="#a3104f"/></linearGradient>
<linearGradient id="chrome" gradientUnits="userSpaceOnUse" x1="0" y1="168" x2="0" y2="262"><stop offset="0" stop-color="#ffffff"/><stop offset=".46" stop-color="#ffd3d8"/><stop offset=".5" stop-color="#ff5a68"/><stop offset="1" stop-color="#9d0b25"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0814"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<mask id="slits"><rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>
<rect x="0" y="268" width="{W}" height="2" fill="#000"/><rect x="0" y="281" width="{W}" height="4" fill="#000"/>
<rect x="0" y="294" width="{W}" height="6" fill="#000"/><rect x="0" y="305" width="{W}" height="9" fill="#000"/></mask>"""
    b = f'<rect width="{W}" height="{HZ}" fill="url(#sky)"/>' + stars
    b += f'<circle class="pulse" cx="{CX}" cy="250" r="150" fill="{HOT}" opacity=".5" filter="url(#blur)"/>'
    b += f'<circle cx="{CX}" cy="250" r="128" fill="url(#sun)" mask="url(#slits)"/>'
    # floor + perspective grid
    b += f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#floor)"/>'
    g = ""
    for i in range(-16, 17):
        g += f'<line x1="{CX}" y1="{HZ}" x2="{CX + i*130}" y2="{H}" />'
    for k in (0.06, 0.15, 0.28, 0.46, 0.7, 1.0):
        g += f'<line x1="0" y1="{HZ + (H-HZ)*k:.1f}" x2="{W}" y2="{HZ + (H-HZ)*k:.1f}" />'
    b += f'<g stroke="{RED}" stroke-width="1.4" opacity=".75">{g}</g>'
    b += f'<rect x="0" y="{HZ-2}" width="{W}" height="4" fill="{RED}" filter="url(#blur2)"/>'
    b += f'<rect x="0" y="{HZ-1}" width="{W}" height="2" fill="#ffd3d8"/>'
    # name, role, taglines
    b += (f'<text class="s" x="{CX}" y="258" text-anchor="middle" font-size="108" font-weight="900" font-style="italic" '
          f'letter-spacing="3" fill="url(#chrome)" stroke="{BG}" stroke-width="5" paint-order="stroke" filter="url(#glow)">PRITAM LASKAR</text>')
    b += (f'<text class="m" x="{CX}" y="360" text-anchor="middle" font-size="19" fill="#fff" letter-spacing="5">'
          f'DATA OPERATIONS SPECIALIST <tspan fill="{RED}">//</tspan> CRIMSON EDUCATION</text>')
    tags = ["Humans decide. Machines do the doing.", "Automate the boring. Keep the judgement calls.",
            "If you can't follow it, you can't trust it."]
    for i, s_ in enumerate(tags):
        cls = ["tag", "tag d2", "tag d3"][i]
        b += (f'<text class="m {cls}" x="{CX}" y="420" text-anchor="middle" font-size="21" fill="#fff"><tspan fill="{RED}">&gt; </tspan>{esc(s_)}'
              f'<tspan class="cur" fill="{RED}">_</tspan></text>')
    b += lab(L, 44, "PRITAM.LASKAR // 2026", MUTED) + lab(R, 44, "SYS ONLINE", MUTED, "end")
    b += f'<circle class="cur" cx="{R-150}" cy="40" r="4" fill="{RED}"/>'
    return svg(H, b, defs)


# ------------------------------------------------------------------ stats (template; numbers filled in by scripts/update_stats.py)
def stats():
    import json, os
    d = json.load(open("assets/stats.json")) if os.path.exists("assets/stats.json") else {"month": 0, "total": 0}
    tiles = [("3+", "YEARS DATA & AUTOMATION OPS"), (f"{d['month']:,}", "CONTRIBUTIONS / MONTH"), (f"{d['total']:,}", "CONTRIBUTIONS / TOTAL")]
    b = hr(0)
    cw = (R - L) / 3
    for i, (v, l) in enumerate(tiles):
        x = L + i * cw
        if i:
            b += f'<rect x="{x-1}" y="24" width="1" height="82" fill="{RULE}"/>'
        px = x + (36 if i else 0)
        b += f'<rect x="{px}" y="26" width="20" height="3" fill="{RED}"/>'
        b += t(px, 74, v, size=48, weight=800, ls=-1.5) + t(px, 98, l, "m", 12, MUTED, 600, ls=2)
    return svg(130, b + hr(129))


# ------------------------------------------------------------------ section heading
def heading(n, title):
    b = hr(0) + t(L, 56, n, "m", 16, RED, 700, ls=2)
    b += t(L + 48, 60, title.upper(), size=30, weight=800, ls=-0.5, extra='filter="url(#glow)"')
    return svg(72, b)


# ------------------------------------------------------------------ about
def about():
    b = ""
    brief = ("Tech specialist with 3+ years of experience across data operations, AI workflows "
             "and automations, and system architecture. Scholarship recipient at the University "
             "College Dublin, Ireland.")
    for i, ln in enumerate(textwrap.wrap(brief, 50)):
        b += t(L, 32 + i * 32, ln, size=22, weight=400)
    b += lab(720, 20, "MY APPROACH", RED)
    for i, s_ in enumerate(["Humans decide. Machines do the doing.",
                            "Automate the boring. Keep the judgement calls.",
                            "Nothing goes to production without a human saying yes."]):
        y = 58 + i * 38
        b += t(720, y, f"0{i+1}", "m", 13, RED, 700) + t(756, y, s_, size=16, weight=500)
    return svg(160, b)


# ------------------------------------------------------------------ projects
PROJECTS = [
    ("01", "Crimson Unified Database", "One database for summer programs, competitions, colleges and majors."),
    ("02", "UMatch Database", "University and course database for UMatch Global, with partner data and counsellor access."),
    ("03", "Summer Program Monitoring", "Daily check for 2027 summer program updates, review-only."),
    ("04", "Deadline Monitoring", "Weekly check of college application deadlines against official sites."),
    ("05", "Test Score Monitoring", "Weekly SAT/ACT policy check. AI reads the facts, fixed rules decide."),
    ("06", "Ranking Monitor", "Weekly sync of US university data with US News rankings."),
    ("07", "US Statistics Monitor", "Monthly check of US universities' At a Glance stats."),
]


def tile(x, y, w, h, p, ts):
    n, title, desc = p
    b = f'<rect x="{x}.5" y="{y}.5" width="{w}" height="{h}" fill="none" stroke="{RULE}"/>'
    b += f'<rect x="{x}" y="{y}" width="{w+1}" height="3" fill="{RED}"/>'
    b += t(x + 22, y + 40, n, "m", 13, RED, 700, ls=2)
    b += t(x + 22, y + 72, title, size=ts, weight=800, ls=-0.5)
    cy = y + 98
    for ln in textwrap.wrap(desc, int((w - 44) / 7.6)):
        b += t(x + 22, cy, ln, size=14, fill=MUTED); cy += 21
    return b, cy - y + 8


def work():
    gap, y, b = 20, 0, ""
    for row, cols, ts in [(PROJECTS[:3], 3, 22), (PROJECTS[3:], 4, 18)]:
        w = int((R - L - gap * (cols - 1)) / cols)
        h = max(tile(0, 0, w, 0, p, ts)[1] for p in row)
        for i, p in enumerate(row):
            b += tile(L + i * (w + gap), y, w, h, p, ts)[0]
        y += h + gap
    return svg(y - gap + 1, b)


# ------------------------------------------------------------------ stack (language donut + tools per category)
COLORS = [RED, AMBER, HOT, "#ffc247", "#a3104f", "#6e5359", "#ff6f91"]
STACK = [
    ("AI & AUTOMATION", ["n8n", "Claude Code", "OpenAI", "Gemini", "Codex", "Cursor", "Make", "Zapier", "Replit", "Lovable", "Tavily"]),
    ("LANGUAGES & WEB", ["Python", "TypeScript", "JavaScript", "React", "Next.js", "Node.js", "HTML", "CSS"]),
    ("BACKEND & PIPELINES", ["FastAPI", "REST APIs", "Webhooks", "GitHub Actions", "Docker", "Git / GitHub", "Postman", "Google APIs", "Scrapling"]),
    ("DATA", ["SQL", "NoSQL", "SQLite", "Baserow", "Snowflake", "Databricks", "PySpark", "Airflow", "Supabase", "Airtable", "Power BI", "Tableau", "Algolia"]),
    ("CMS & COMMERCE", ["Contentful", "WordPress", "Shopify", "Salesforce", "HubSpot"]),
    ("DESIGN & MEDIA", ["Canva", "Nano Banana", "Google Flow", "OpenAI Image 2.0", "ElevenLabs", "Higgsfield AI", "Adobe Lightroom", "CapCut"]),
]


def donut(cx, cy, r=104, sw=34):
    """Pie of tool count per category (colour matches the square next to each category)."""
    import math
    C = 2 * math.pi * r
    total = sum(len(it) for _, it in STACK)
    out, off = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RULE}" stroke-width="{sw}"/>', 0.0
    for (name, items), col in zip(STACK, COLORS):
        seg = C * len(items) / total
        out += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" '
                f'stroke-dasharray="{seg-3:.1f} {C-seg+3:.1f}" stroke-dashoffset="{-off:.1f}" '
                f'transform="rotate(-90 {cx} {cy})"/>')
        off += seg
    out += t(cx, cy + 6, "STACK", "m", 14, MUTED, 600, "middle", 5)
    out += t(cx, cy + 28, "MIX", "m", 14, MUTED, 600, "middle", 5)
    return out


def tools_lines(items, maxw=700, cw=7.9):
    lines, cur, w = [], [], 0
    for it in items:
        iw = len(it) * cw + 26
        if cur and w + iw > maxw:
            lines.append(cur); cur, w = [], 0
        cur.append(it); w += iw
    return lines + [cur]


def tech():
    rx, y, b = 520, 0, ""
    for (cat, items), col in zip(STACK, COLORS):
        b += hr(y, rx, R)
        b += f'<rect x="{rx}" y="{y+21}" width="11" height="11" fill="{col}"/>'
        b += lab(rx + 24, y + 32, cat, RED)
        b += t(R, y + 33, str(len(items)), "m", 15, TXT, 700, "end")
        lines = tools_lines(items)
        for i, ln in enumerate(lines):
            sep = f'<tspan fill="{MUTED}">  /  </tspan>'
            tail = f'<tspan fill="{MUTED}"> /</tspan>' if i < len(lines) - 1 else ""
            b += (f'<text class="s" x="{rx}" y="{y+62+i*22}" font-size="15" font-weight="600" fill="{TXT}">'
                  f'{sep.join(esc(v) for v in ln)}{tail}</text>')
        y += 46 + len(lines) * 22 + 6
    H = max(y, 360)
    b += lab(L, 32, "TOOLS BY CATEGORY", RED) + donut(L + 190, H // 2 + 6) + hr(0, L, 460)
    return svg(H, b + hr(H - 1))


# ------------------------------------------------------------------ experience
EXP = [
    ("JUL 2026 - NOW", "Data Operations Specialist", "Crimson Education, Remote Shanghai"),
    ("JAN 2025 - JUN 2026", "Founder's Office", "Weekday (YC W21), Remote Bengaluru"),
    ("DEC 2023 - DEC 2024", "MIS Analyst", "Tesco Ireland, Dublin"),
    ("SEP 2023 - NOV 2023", "Reporting Analyst", "Centra, Dublin"),
    ("JUN 2020 - FEB 2021", "Project Support - Data & Digital Strategy", "United Nations Volunteers, Remote Yaounde"),
]


def experience():
    b, y = "", 0
    for i, (d, role, org) in enumerate(EXP):
        b += hr(y) + t(L, y + 40, d, "m", 13, RED if i == 0 else MUTED, 600, ls=1)
        b += t(300, y + 40, role, size=20, weight=700) + t(R, y + 40, org, "m", 13, MUTED, anchor="end")
        y += 62
    return svg(y, b + hr(y - 1))


# ------------------------------------------------------------------ education
EDU = [("MASTER'S", "Information Systems", "University College Dublin, Ireland", "2024"),
       ("PG CERTIFICATE", "Data Analytics", "AIMA, India", "2023"),
       ("BACHELOR'S", "Business", "Manipal University Jaipur, India", "2022")]


def education():
    b = hr(0)
    for i, (k, deg, sc, yr) in enumerate(EDU):
        x = L + i * 400
        if i:
            b += f'<rect x="{x-28}" y="24" width="1" height="118" fill="{RULE}"/>'
        b += lab(x, 46, k, RED) + t(x, 82, deg, size=24, weight=800, ls=-0.5) + t(x, 106, sc, size=14, fill=MUTED)
        b += t(x + 340, 126, yr, "m", 26, TXT, 300, "end")
    return svg(160, b + hr(159))


def stack_page(parts):
    """Stack section SVGs into one continuous page image (no gaps between sections)."""
    y, body = 0, ""
    for part in parts:
        h = int(re.search(r'height="(\d+)"', part).group(1))
        inner = part[part.index(">") + 1: part.rindex("</svg>")]
        body += f'<svg x="0" y="{y}" width="{W}" height="{h}" viewBox="0 0 {W} {h}">{inner}</svg>'
        y += h
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y}" viewBox="0 0 {W} {y}">'
            f'<rect width="{W}" height="{y}" fill="{BG}"/>{body}</svg>')


if __name__ == "__main__":
    parts = [hero(), stats(), heading("01", "About"), about(), heading("02", "Here at Crimson"), work(),
             heading("03", "Tech Stack"), tech(), heading("04", "Experience"), experience(),
             heading("05", "Education"), education()]
    open("assets/k-page.svg", "w").write(stack_page(parts))
