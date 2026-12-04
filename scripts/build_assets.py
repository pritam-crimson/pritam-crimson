"""Generate the flat dark SVG assets used by README.md.

Run from the repo root:  python3 scripts/build_assets.py
stats.svg is produced from stats-template.svg by update_stats.py (do not hand-edit).
"""
from html import escape as esc
import textwrap

W, BG, RULE = 1280, "#0b0b0c", "#2a2a2d"
RED, TXT, MUTED = "#ff3b30", "#f5f5f4", "#8a8a90"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "'Helvetica Neue',-apple-system,'Segoe UI',Arial,sans-serif"
L, R = 60, 1220  # content margins

STYLE = f"""<style>.m{{font-family:{MONO}}}.s{{font-family:{SANS}}}
.cur{{animation:b 1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
.tag{{opacity:0;animation:c 12s infinite}}.d2{{animation-delay:4s}}.d3{{animation-delay:8s}}
@keyframes c{{0%{{opacity:0}}3%{{opacity:1}}30%{{opacity:1}}33%{{opacity:0}}100%{{opacity:0}}}}</style>"""


def svg(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f'{STYLE}<rect width="{W}" height="{h}" fill="{BG}"/>{body}</svg>')


def hr(y, x1=L, x2=R, c=RULE):
    return f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="1" fill="{c}"/>'


def t(x, y, s, cls="s", size=18, fill=TXT, weight=400, anchor="start", ls=0, extra=""):
    return (f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" {extra}>{esc(s)}</text>')


def lab(x, y, s, fill=MUTED, anchor="start"):
    return t(x, y, s, "m", 13, fill, 600, anchor, 3)


# ------------------------------------------------------------------ hero
def hero():
    b = lab(L, 52, "PROFILE") + lab(R, 52, "2026", anchor="end") + hr(72)
    b += t(L - 6, 214, "PRITAM", size=150, weight=900, ls=-5)
    b += (f'<text class="s" x="{L-6}" y="346" font-size="150" font-weight="900" letter-spacing="-5" fill="{TXT}">LASKAR'
          f'<tspan fill="{RED}">.</tspan></text>')
    facts = [("ROLE", "Data Operations Specialist"), ("AT", "Crimson Education"), ("BASE", "Remote, Shanghai")]
    for i, (k, v) in enumerate(facts):
        y = 130 + i * 74
        b += hr(y - 28, 900, R) + lab(900, y, k, RED) + t(900, y + 28, v, size=22, weight=600)
    b += hr(386)
    tags = ["Humans decide. Machines do the doing.", "Automate the boring. Keep the judgement calls.",
            "If you can't follow it, you can't trust it."]
    for i, s in enumerate(tags):
        cls = ["tag", "tag d2", "tag d3"][i]
        b += (f'<text class="m {cls}" x="{L}" y="430" font-size="22" fill="{TXT}"><tspan fill="{RED}">&gt; </tspan>{esc(s)}'
              f'<tspan class="cur" fill="{RED}">_</tspan></text>')
    return svg(470, b)


# ------------------------------------------------------------------ stats
def stats_template():
    tiles = [("3+", "YEARS AUTOMATING OPS"), ("5", "SYSTEMS IN PRODUCTION"),
             ("{{MONTH}}", "CONTRIBUTIONS THIS MONTH"), ("{{TOTAL}}", "TOTAL CONTRIBUTIONS")]
    b = hr(0)
    cw = (R - L) / 4
    for i, (v, l) in enumerate(tiles):
        x = L + i * cw
        if i:
            b += f'<rect x="{x-1}" y="30" width="1" height="110" fill="{RULE}"/>'
        px = x + (28 if i else 0)
        b += f'<rect x="{px}" y="34" width="28" height="4" fill="{RED}"/>'
        b += t(px, 104, v, size=64, weight=800, ls=-2) + t(px, 132, l, "m", 12, MUTED, 600, ls=2)
    return svg(176, b + hr(175))


# ------------------------------------------------------------------ section heading
def heading(n, title):
    b = hr(0) + t(L, 78, n, "m", 18, RED, 700, ls=2)
    b += t(L + 64, 82, title.upper(), size=46, weight=800, ls=-1)
    return svg(120, b)


# ------------------------------------------------------------------ about
def about():
    b = lab(L, 64, "WHO") + lab(720, 64, "PHILOSOPHY")
    lines = textwrap.wrap("3+ years automating real operations, from a YC-backed startup to one of "
                          "Ireland's biggest retailers. Now building the data engine behind Crimson Education.", 40)
    for i, ln in enumerate(lines):
        b += t(L, 120 + i * 44, ln, size=31, weight=600, ls=-0.5)
    for i, s in enumerate(["Humans decide. Machines do the doing.",
                           "Automate the boring. Keep the judgement calls.",
                           "Nothing goes to production without a human saying yes."]):
        y = 112 + i * 56
        b += t(720, y, f"0{i+1}", "m", 14, RED, 700) + t(762, y + 1, s, size=17, weight=500)
        b += hr(y + 22, 720, R)
    return svg(340, b + hr(339))


# ------------------------------------------------------------------ projects
PROJECTS = [
    ("01", "Deadline Monitor", "Weekly check of college application deadlines against CrimsonApp and official websites.",
     ["Idempotent diff keys", "Pre-write staleness check", "Read-back verification", "Undo logs", "Tiered archiving"]),
    ("02", "Test Score Monitor", "Weekly SAT/ACT policy check. AI reads the facts, fixed rules decide.",
     ["Hash-based change detection", "Deterministic decision table", "2-of-3 majority vote",
      "Quote-grounded extraction", "ID-based entity matching", "Model benchmarking"]),
    ("03", "Summer Program Monitor", "Daily check for 2027 updates of summer programs.",
     ["Confidence-tiered routing", "Auto-apply with revert", "Resumable checkpoints",
      "Quote-grounded verification", "Tiered fetch fallback"]),
    ("04", "UMatch Database", "Interactive university and course database for UMatch Global, with partner data and secure counsellor access.",
     ["Server-verified Google auth", "Auto-sync deploys", "Snapshot hash detection",
      "Multi-model validation", "Video & image scraping"]),
    ("05", "Crimson Database", "One searchable home for universities, summer programs, competitions, majors and deadlines. Explorer, deadline calendar and global search.",
     ["Read-only by design", "Live data, 15-min cache", "Snapshot fallback", "Server-side keys only", "One shared transform"]),
]


def projects():
    b, y = "", 0
    for n, title, desc, logic in PROJECTS:
        d = textwrap.wrap(desc, 46)
        h = max(104 + len(d) * 26, 86 + len(logic) * 32) + 24
        b += hr(y)
        b += t(L, y + 66, n, "m", 18, RED, 700, ls=2)
        if n == "05":
            b += f'<rect x="{L+140}" y="{y+14}" width="64" height="20" fill="{RED}"/>' + t(L + 172, y + 28, "LATEST", "m", 12, BG, 800, "middle", 2)
        b += t(L + 140, y + 70, title, size=34, weight=800, ls=-1)
        for i, ln in enumerate(d):
            b += t(L + 140, y + 106 + i * 26, ln, size=17, fill=MUTED)
        b += lab(760, y + 44, "LOGIC", RED)
        for i, s in enumerate(logic):
            b += t(760, y + 84 + i * 32, "+", "m", 17, RED, 700) + t(784, y + 84 + i * 32, s, "m", 17, TXT)
        y += h
    return svg(y, b + hr(y - 1))


# ------------------------------------------------------------------ stack
STACK = [
    ("AI & AUTOMATION", ["Claude Code", "OpenAI", "Gemini", "Codex", "Cursor", "n8n", "Make", "Zapier", "Replit", "Lovable"]),
    ("LANGUAGES & WEB", ["Python", "TypeScript", "JavaScript", "React", "Node.js", "HTML", "CSS"]),
    ("BACKEND & PIPELINES", ["REST APIs", "Webhooks", "GitHub Actions", "Docker", "Git / GitHub", "Postman", "Google APIs", "Scrapling", "Tavily"]),
    ("DATA", ["SQL", "NoSQL", "SQLite", "Baserow", "Snowflake", "Databricks", "PySpark", "Airflow", "Supabase", "Airtable", "Power BI", "Tableau"]),
    ("CMS & COMMERCE", ["Contentful", "Algolia", "WordPress", "Shopify", "Salesforce", "HubSpot"]),
    ("DESIGN & MEDIA", ["Figma", "Adobe CC", "Remotion", "ElevenLabs", "Runway"]),
]


def stack():
    b, y, x0, maxw = "", 0, 380, R - 380
    for cat, items in STACK:
        lines, cur, w = [], [], 0
        for it in items:
            iw = len(it) * 13.4 + 40
            if cur and w + iw > maxw:
                lines.append(cur); cur, w = [], 0
            cur.append(it); w += iw
        lines.append(cur)
        h = 40 + len(lines) * 40 + 20
        b += hr(y) + lab(L, y + 52, cat, RED)
        for i, ln in enumerate(lines):
            parts = f'<tspan fill="{MUTED}">  /  </tspan>'.join(esc(s) for s in ln)
            tail = f'<tspan fill="{MUTED}">  /</tspan>' if i < len(lines) - 1 else ""
            b += f'<text class="s" x="{x0}" y="{y+54+i*40}" font-size="25" font-weight="600" fill="{TXT}" letter-spacing="-0.3">{parts}{tail}</text>'
        y += h
    return svg(y, b + hr(y - 1))


# ------------------------------------------------------------------ experience
EXP = [
    ("JUL 2026 - NOW", "Data Operations Specialist", "Crimson Education  /  Remote, Shanghai"),
    ("JAN 2025 - JUL 2026", "Founder's Office, Data Operations", "Weekday (YC W21)  /  Remote, San Francisco"),
    ("DEC 2023 - DEC 2024", "Tech Support Specialist", "Tesco Ireland  /  Dublin"),
    ("SEP 2023 - NOV 2023", "Business Operations Specialist", "Centra  /  Dublin"),
    ("JUN 2020 - FEB 2021", "Project Support, Data & Digital Strategy", "United Nations Volunteers  /  Remote, Yaounde"),
]


def experience():
    b, y = "", 0
    for i, (d, role, org) in enumerate(EXP):
        b += hr(y)
        b += t(L, y + 58, d, "m", 15, RED if i == 0 else MUTED, 600, ls=1)
        b += t(380, y + 52, role, size=30, weight=800, ls=-0.5) + t(380, y + 82, org, "m", 16, MUTED)
        if i == 0:
            b += f'<rect x="{R-62}" y="{y+36}" width="62" height="24" fill="{RED}"/>' + t(R - 31, y + 53, "NOW", "m", 13, BG, 800, "middle", 3)
        y += 108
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
            b += f'<rect x="{x-28}" y="30" width="1" height="250" fill="{RULE}"/>'
        b += lab(x, 62, k, RED) + t(x, 112, deg, size=31, weight=800, ls=-0.5) + t(x, 142, sc, size=16, fill=MUTED)
        b += (f'<text class="s" x="{x-4}" y="262" font-size="112" font-weight="900" fill="none" stroke="{TXT}" '
              f'stroke-width="1.5" letter-spacing="-3">{yr}</text>')
    return svg(310, b + hr(309))


def footer():
    b = t(L, 52, "Nothing goes to production without a human saying yes.", "m", 15, MUTED)
    b += f'<rect x="{R-14}" y="39" width="14" height="14" fill="{RED}"/>'
    return svg(100, b)


if __name__ == "__main__":
    files = {"hero.svg": hero(), "about.svg": about(), "projects.svg": projects(), "stack.svg": stack(),
             "experience.svg": experience(), "education.svg": education(), "footer.svg": footer(),
             "stats-template.svg": stats_template()}
    for i, tt in enumerate(["About", "Here at Crimson", "Tech Stack", "Experience", "Education"], 1):
        files["sec-" + tt.lower().replace(" ", "-") + ".svg"] = heading(f"0{i}", tt)
    for n, c in files.items():
        open(f"assets/{n}", "w").write(c)
