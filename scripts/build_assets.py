"""Generate the dark-theme SVG assets used by README.md.

Run from the repo root:  python3 scripts/build_assets.py
stats.svg is NOT written here, it is produced from stats-template.svg by update_stats.py.
"""
import textwrap
from html import escape as esc

BG, CARD, CARD2 = "#07080a", "#0e1014", "#14171d"
LINE, RED, RED2 = "#23272f", "#e11d2e", "#ff4d5a"
TXT, MUTED = "#f2f4f7", "#8f98a6"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
W = 1280

STYLE = f"""<style>
.m{{font-family:{MONO}}}.s{{font-family:{SANS}}}
.pulse{{animation:p 1.8s infinite}}@keyframes p{{50%{{opacity:.2}}}}
</style>"""


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{STYLE}{defs}'
            f'<linearGradient id="card" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CARD2}"/><stop offset="1" stop-color="{CARD}"/></linearGradient>'
            f'<radialGradient id="glow" cx="100%" cy="0%" r="70%"><stop offset="0" stop-color="{RED}" stop-opacity=".18"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>'
            f'</defs>{body}</svg>')


def card(x, y, w, h, accent=True):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="url(#card)" stroke="{LINE}"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="url(#glow)"/>')
    if accent:
        s += f'<rect x="{x}" y="{y+18}" width="3" height="{h-36}" rx="1.5" fill="{RED}"/>'
    return s


def chip(x, y, t, kind="gray", fs=15, h=34):
    w = round(len(t) * fs * 0.6 + 28)
    if kind == "red":
        f, st, c = "#2a0d11", "#7a1c25", "#ffdfe2"
    else:
        f, st, c = "#14171d", "#2f353f", "#e8ebf0"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h//2}" fill="{f}" stroke="{st}"/>'
            f'<text class="m" x="{x+w/2}" y="{y+h/2+fs*0.35}" font-size="{fs}" fill="{c}" text-anchor="middle">{esc(t)}</text>'), w


def flow(items, x0, y0, maxw, kind="gray", fs=15, h=34, gap=10):
    out, x, y = "", x0, y0
    for t in items:
        s, w = chip(0, 0, t, kind, fs, h)
        if x + w > x0 + maxw and x > x0:
            x, y = x0, y + h + gap
        s, _ = chip(x, y, t, kind, fs, h)
        out += s
        x += w + gap
    return out, y + h


def label(x, y, t, color=RED2):
    return f'<text class="m" x="{x}" y="{y}" font-size="14" font-weight="700" fill="{color}" letter-spacing="4">{esc(t)}</text>'


# ---------------------------------------------------------------- banner
def banner():
    body = f"""
<defs>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern>
<radialGradient id="g" cx="90%" cy="0%" r="75%"><stop offset="0" stop-color="{RED}" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#aab2bd"/></linearGradient>
<linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{RED}"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient>
<style>
.n{{font-family:{SANS};font-weight:800;letter-spacing:6px}}
.tag{{opacity:0;animation:cyc 12s infinite}}.d2{{animation-delay:4s}}.d3{{animation-delay:8s}}
@keyframes cyc{{0%{{opacity:0;transform:translateY(8px)}}3%{{opacity:1;transform:none}}30%{{opacity:1}}33%{{opacity:0}}100%{{opacity:0}}}}
.cur{{animation:p 1s steps(1) infinite}}
.scan{{animation:s 7s linear infinite}}@keyframes s{{from{{transform:translateX(-300px)}}to{{transform:translateX(1300px)}}}}
</style></defs>
<rect width="{W}" height="340" fill="{BG}"/>
<rect width="{W}" height="340" fill="url(#grid)"/>
<rect width="{W}" height="340" fill="url(#g)"/>
<rect class="scan" y="0" width="300" height="340" fill="#fff" opacity=".022"/>
<text class="m" x="80" y="92" font-size="15" fill="{RED2}" letter-spacing="6">CRIMSON EDUCATION</text>
<text class="n" x="76" y="170" font-size="84" fill="url(#t)">PRITAM LASKAR</text>
<rect x="80" y="192" width="520" height="3" fill="url(#l)"/>
<text class="m" x="80" y="236" font-size="24" fill="#e6e9ee" letter-spacing="4">DATA OPERATIONS SPECIALIST  <tspan fill="{RED}">//</tspan>  AUTOMATION</text>
<g class="m" font-size="26" fill="#fff">
<text class="tag" x="80" y="291">&gt; Humans decide. Machines do the doing.<tspan class="cur" fill="{RED}">_</tspan></text>
<text class="tag d2" x="80" y="291">&gt; Automate the boring. Keep the judgement calls.<tspan class="cur" fill="{RED}">_</tspan></text>
<text class="tag d3" x="80" y="291">&gt; If you can't follow it, you can't trust it.<tspan class="cur" fill="{RED}">_</tspan></text>
</g>"""
    return svg(W, 340, body)


# ---------------------------------------------------------------- headings
def heading(t):
    b = (f'<rect x="20" y="22" width="12" height="12" fill="{RED}"/>'
         f'<text class="m" x="46" y="34" font-size="20" font-weight="700" fill="{TXT}" letter-spacing="5">{esc(t)}</text>'
         f'<rect x="{46+len(t)*17}" y="28" width="{1260-(46+len(t)*17)}" height="1" fill="{LINE}"/>')
    return svg(W, 56, b)


# ---------------------------------------------------------------- about terminal
def about():
    lines = [
        ("$ ", "whoami"),
        (None, "pritam, data operations specialist"),
        None,
        ("$ ", "cat about.txt"),
        (None, "3+ years automating real operations, from a YC-backed startup"),
        (None, "to one of Ireland's biggest retailers. Now building the data"),
        (None, "engine behind Crimson Education."),
        None,
        ("$ ", "cat philosophy.txt"),
        (None, "Humans decide. Machines do the doing."),
        (None, "Automate the boring. Keep the judgement calls."),
        (None, "Nothing goes to production without a human saying yes."),
    ]
    lh, y0 = 30, 98
    h = y0 + len(lines) * lh + 12
    b = card(20, 6, 1240, h - 6, accent=False)
    b += f'<line x1="20" x2="1260" y1="52" y2="52" stroke="{LINE}"/>'
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        b += f'<circle cx="{50+i*22}" cy="29" r="6" fill="{c}" fill-opacity=".85"/>'
    b += f'<text class="m" x="640" y="34" font-size="14" fill="{MUTED}" text-anchor="middle">pritam@crimson ~ %</text>'
    for i, ln in enumerate(lines):
        y = y0 + i * lh
        if ln is None:
            continue
        p, t = ln
        if p:
            b += f'<text class="m" x="52" y="{y}" font-size="19"><tspan fill="{RED}">$ </tspan><tspan fill="#fff" font-weight="700">{esc(t)}</tspan></text>'
        else:
            b += f'<text class="m" x="52" y="{y}" font-size="19" fill="#b9c0cb">{esc(t)}</text>'
    b += f'<rect x="52" y="{y0+len(lines)*lh-18}" width="11" height="20" fill="{RED}" class="pulse"/>'
    return svg(W, h + 6, b)


# ---------------------------------------------------------------- projects
PROJECTS = [
    ("01", "Deadline Monitor",
     "Weekly check of college application deadlines against CrimsonApp and official websites.",
     ["Idempotent diff keys", "Pre-write staleness check", "Read-back verification", "Undo logs", "Tiered archiving"]),
    ("02", "Test Score Monitor",
     "Weekly SAT/ACT policy check. AI reads the facts, fixed rules decide.",
     ["Hash-based change detection", "Deterministic decision table", "2-of-3 majority vote",
      "Quote-grounded extraction", "ID-based entity matching", "Model benchmarking"]),
    ("03", "Summer Program Monitor",
     "Daily check for 2027 updates of summer programs.",
     ["Confidence-tiered routing", "Auto-apply with revert", "Resumable checkpoints",
      "Quote-grounded verification", "Tiered fetch fallback"]),
    ("04", "UMatch Database",
     "Interactive university and course database for UMatch Global, with partner data and secure counsellor access.",
     ["Server-verified Google auth", "Auto-sync deploys", "Snapshot hash detection",
      "Multi-model validation", "Video & image scraping"]),
    ("05", "Crimson Database",
     "One searchable home for universities, summer programs, competitions, majors and deadlines. Interactive explorer, deadline calendar and one global search box.",
     ["Read-only by design", "Live data, 15-min cache", "Snapshot fallback", "Server-side keys only", "One shared transform"]),
]


def project_card(x, y, w, h, p, wide=False):
    n, title, desc, logic = p
    b = card(x, y, w, h)
    b += f'<text class="m" x="{x+30}" y="{y+42}" font-size="15" fill="{RED2}" letter-spacing="3">{n}</text>'
    b += f'<text class="s" x="{x+30}" y="{y+78}" font-size="28" font-weight="700" fill="{TXT}">{esc(title)}</text>'
    dw = 46 if wide else 64
    ty = y + 108
    for ln in textwrap.wrap(desc, dw):
        b += f'<text class="s" x="{x+30}" y="{ty}" font-size="16" fill="{MUTED}">{esc(ln)}</text>'
        ty += 24
    if wide:
        b += f'<line x1="{x+520}" x2="{x+520}" y1="{y+30}" y2="{y+h-30}" stroke="{LINE}"/>'
        b += label(x + 556, y + 50, "LOGIC")
        s, _ = flow(logic, x + 556, y + 68, w - 556 - 30, "red")
    else:
        b += f'<line x1="{x+30}" x2="{x+w-30}" y1="{ty+4}" y2="{ty+4}" stroke="{LINE}"/>'
        b += label(x + 30, ty + 34, "LOGIC")
        s, _ = flow(logic, x + 30, ty + 50, w - 60, "red")
    return b + s


def projects():
    cw, gap = 610, 20
    def need(p):
        # rough height: header 108 + desc lines*24 + 60 + chip rows
        _, _, d, lg = p
        dl = len(textwrap.wrap(d, 64))
        _, end = flow(lg, 0, 0, cw - 60, "red")
        return 108 + dl * 24 + 50 + end + 30
    rows = [(PROJECTS[0], PROJECTS[1]), (PROJECTS[2], PROJECTS[3])]
    y, b = 6, ""
    for a, c in rows:
        h = max(need(a), need(c))
        b += project_card(20, y, cw, h, a) + project_card(20 + cw + gap, y, cw, h, c)
        y += h + gap
    hw = 215
    b += project_card(20, y, 1240, hw, PROJECTS[4], wide=True)
    return svg(W, y + hw + 6, b)


# ---------------------------------------------------------------- tech stack
STACK = [
    ("AI & AUTOMATION", ["Claude Code", "OpenAI", "Gemini", "Codex", "Cursor", "n8n", "Make", "Zapier", "Replit", "Lovable"]),
    ("LANGUAGES & WEB", ["Python", "TypeScript", "JavaScript", "React", "Node.js", "HTML", "CSS"]),
    ("BACKEND & PIPELINES", ["REST APIs", "Webhooks", "GitHub Actions", "Docker", "Git / GitHub", "Postman", "Google APIs", "Scrapling", "Tavily"]),
    ("DATA", ["SQL", "NoSQL", "SQLite", "Baserow", "Snowflake", "Databricks", "PySpark", "Airflow", "Supabase", "Airtable", "Power BI", "Tableau"]),
    ("CMS & COMMERCE", ["Contentful", "Algolia", "WordPress", "Shopify", "Salesforce", "HubSpot"]),
    ("DESIGN & MEDIA", ["Figma", "Adobe CC", "Remotion", "ElevenLabs", "Runway"]),
]


def stack():
    cw, gap = 400, 20
    b, y = "", 6
    for r in range(2):
        row = STACK[r * 3:(r + 1) * 3]
        ends = [flow(it, 0, 0, cw - 56, "gray", 14, 32, 9)[1] for _, it in row]
        h = 62 + max(ends) + 24
        for i, (t, it) in enumerate(row):
            x = 20 + i * (cw + gap)
            b += card(x, y, cw, h)
            b += label(x + 28, y + 40, t)
            s, _ = flow(it, x + 28, y + 62, cw - 56, "gray", 14, 32, 9)
            b += s
        y += h + gap
    return svg(W, y - gap + 6, b)


# ---------------------------------------------------------------- experience / education
EXP = [
    ("JUL 2026 - NOW", "Data Operations Specialist", "Crimson Education  /  Remote, Shanghai"),
    ("JAN 2025 - JUL 2026", "Founder's Office, Data Operations", "Weekday (YC W21)  /  Remote, San Francisco"),
    ("DEC 2023 - DEC 2024", "Tech Support Specialist", "Tesco Ireland  /  Dublin"),
    ("SEP 2023 - NOV 2023", "Business Operations Specialist", "Centra  /  Dublin"),
    ("JUN 2020 - FEB 2021", "Project Support, Data & Digital Strategy", "United Nations Volunteers  /  Remote, Yaounde"),
]


def experience():
    step, top = 100, 56
    h = top * 2 + step * (len(EXP) - 1)
    b = card(20, 6, 1240, h - 6, accent=False)
    b += f'<line x1="330" x2="330" y1="{top}" y2="{top+step*(len(EXP)-1)}" stroke="#343a44" stroke-width="2"/>'
    for i, (d, t, s) in enumerate(EXP):
        y = top + i * step
        cur = i == 0
        b += f'<text class="m" x="60" y="{y+6}" font-size="17" fill="{RED2 if cur else MUTED}" letter-spacing="2">{d}</text>'
        if cur:
            b += f'<circle cx="330" cy="{y}" r="9" fill="{RED}"/><circle class="pulse" cx="330" cy="{y}" r="17" fill="none" stroke="{RED}"/>'
        else:
            b += f'<circle cx="330" cy="{y}" r="7" fill="{BG}" stroke="#6b7480" stroke-width="2"/>'
        b += f'<text class="s" x="372" y="{y+2}" font-size="26" font-weight="700" fill="{TXT}">{esc(t)}</text>'
        b += f'<text class="m" x="372" y="{y+28}" font-size="16" fill="{MUTED}">{esc(s)}</text>'
    return svg(W, h + 6, b)


EDU = [("MASTER'S", "Information Systems", "University College Dublin, Ireland", "2024"),
       ("PG CERTIFICATE", "Data Analytics", "AIMA, India", "2023"),
       ("BACHELOR'S", "Business", "Manipal University Jaipur, India", "2022")]


def education():
    b = ""
    for i, (k, t, s, yr) in enumerate(EDU):
        x = 20 + i * 420
        b += card(x, 6, 400, 200)
        b += label(x + 30, y := 44, k)
        b += f'<text class="s" x="{x+30}" y="84" font-size="27" font-weight="700" fill="{TXT}">{esc(t)}</text>'
        b += f'<text class="s" x="{x+30}" y="114" font-size="17" fill="{MUTED}">{esc(s)}</text>'
        b += f'<text class="s" x="{x+372}" y="182" font-size="60" font-weight="800" fill="#fff" fill-opacity=".92" text-anchor="end">{yr}</text>'
    return svg(W, 212, b)


# ---------------------------------------------------------------- stats template
def stats_template():
    tiles = [("3+", "YEARS AUTOMATING OPS"), ("5", "SYSTEMS IN PRODUCTION"),
             ("{{MONTH}}", "CONTRIBUTIONS THIS MONTH"), ("{{TOTAL}}", "TOTAL CONTRIBUTIONS")]
    b = ""
    for i, (v, l) in enumerate(tiles):
        x = 20 + i * 315
        b += card(x, 10, 295, 130)
        b += f'<text class="s" x="{x+30}" y="82" font-size="58" font-weight="800" fill="{TXT}">{v}</text>'
        b += f'<text class="m" x="{x+30}" y="114" font-size="13" fill="{MUTED}" letter-spacing="2">{l}</text>'
    return svg(W, 150, b)


if __name__ == "__main__":
    files = {
        "banner-dark.svg": banner(),
        "about-dark.svg": about(),
        "projects-dark.svg": projects(),
        "stack-dark.svg": stack(),
        "experience-dark.svg": experience(),
        "education-dark.svg": education(),
        "stats-template.svg": stats_template(),
    }
    for t in ["ABOUT", "HERE AT CRIMSON", "TECH STACK", "EXPERIENCE", "EDUCATION"]:
        files["h-" + t.lower().replace(" ", "-") + ".svg"] = heading(t)
    for n, c in files.items():
        open(f"assets/{n}", "w").write(c)
        print("wrote", n)
