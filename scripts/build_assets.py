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
    b = t(L - 4, 150, "PRITAM LASKAR", size=112, weight=900, ls=-4)
    b += f'<rect x="{L+3}" y="168" width="22" height="22" fill="{RED}" opacity="0"/>'
    b += (f'<text class="m" x="{L}" y="196" font-size="17" fill="{MUTED}" letter-spacing="2">'
          f'DATA OPERATIONS SPECIALIST <tspan fill="{RED}">/</tspan> CRIMSON EDUCATION <tspan fill="{RED}">/</tspan> REMOTE, SHANGHAI</text>')
    b += hr(226)
    tags = ["Humans decide. Machines do the doing.", "Automate the boring. Keep the judgement calls.",
            "If you can't follow it, you can't trust it."]
    for i, s_ in enumerate(tags):
        cls = ["tag", "tag d2", "tag d3"][i]
        b += (f'<text class="m {cls}" x="{L}" y="268" font-size="20" fill="{TXT}"><tspan fill="{RED}">&gt; </tspan>{esc(s_)}'
              f'<tspan class="cur" fill="{RED}">_</tspan></text>')
    return svg(300, b)


# ------------------------------------------------------------------ stats
def stats_template():
    tiles = [("3+", "YEARS AUTOMATING OPS"), ("5", "SYSTEMS IN PRODUCTION"),
             ("{{MONTH}}", "CONTRIBUTIONS / MONTH"), ("{{TOTAL}}", "CONTRIBUTIONS / TOTAL")]
    b = hr(0)
    cw = (R - L) / 4
    for i, (v, l) in enumerate(tiles):
        x = L + i * cw
        if i:
            b += f'<rect x="{x-1}" y="24" width="1" height="82" fill="{RULE}"/>'
        px = x + (28 if i else 0)
        b += t(px, 74, v, size=48, weight=800, ls=-1.5) + t(px, 98, l, "m", 12, MUTED, 600, ls=2)
        b += f'<rect x="{px}" y="26" width="20" height="3" fill="{RED}"/>'
    return svg(130, b + hr(129))


# ------------------------------------------------------------------ section heading
def heading(n, title):
    b = hr(0) + t(L, 56, n, "m", 16, RED, 700, ls=2) + t(L + 48, 60, title.upper(), size=30, weight=800, ls=-0.5)
    return svg(84, b)


# ------------------------------------------------------------------ about
def about():
    b = ""
    lines = textwrap.wrap("3+ years automating real operations, from a YC-backed startup to one of "
                          "Ireland's biggest retailers. Now building the data engine behind Crimson Education.", 44)
    for i, ln in enumerate(lines):
        b += t(L, 40 + i * 34, ln, size=23, weight=600)
    for i, s_ in enumerate(["Humans decide. Machines do the doing.",
                            "Automate the boring. Keep the judgement calls.",
                            "Nothing goes to production without a human saying yes."]):
        y = 36 + i * 38
        b += t(720, y, f"0{i+1}", "m", 13, RED, 700) + t(756, y, s_, size=16, weight=500)
    return svg(40 + len(lines) * 34 + 20, b)


# ------------------------------------------------------------------ projects (tile grid)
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
    ("05", "Crimson Database", "One searchable home for universities, summer programs, competitions, majors and deadlines.",
     ["Read-only by design", "Live data, 15-min cache", "Snapshot fallback", "Server-side keys only", "One shared transform"]),
]
FS, TH = 13, 28


def tags(items, x0, y0, maxw):
    out, x, y = "", x0, y0
    for it in items:
        w = round(len(it) * FS * 0.6 + 22)
        if x + w > x0 + maxw and x > x0:
            x, y = x0, y + TH + 8
        out += (f'<rect x="{x}.5" y="{y}.5" width="{w}" height="{TH}" fill="none" stroke="#3b3b40"/>'
                f'<text class="m" x="{x+w/2}" y="{y+TH/2+4.5}" font-size="{FS}" fill="{TXT}" text-anchor="middle">{esc(it)}</text>')
        x += w + 8
    return out, y + TH


def tile(x, y, w, h, p):
    n, title, desc, logic = p
    b = f'<rect x="{x}.5" y="{y}.5" width="{w}" height="{h}" fill="none" stroke="{RULE}"/>'
    b += f'<rect x="{x}" y="{y}" width="{w+1}" height="3" fill="{RED}"/>'
    b += t(x + 22, y + 40, n, "m", 13, RED, 700, ls=2)
    if n == "05":
        b += f'<rect x="{x+w-72}" y="{y+24}" width="50" height="18" fill="{RED}"/>' + t(x + w - 47, y + 37, "LATEST", "m", 10, BG, 800, "middle", 2)
    b += t(x + 22, y + 74, title, size=24, weight=800, ls=-0.5)
    cy = y + 100
    for ln in textwrap.wrap(desc, int((w - 44) / 7.6)):
        b += t(x + 22, cy, ln, size=14, fill=MUTED); cy += 20
    b += lab(x + 22, cy + 22, "LOGIC", RED)
    s_, end = tags(logic, x + 22, cy + 36, w - 44)
    return b + s_, end - y + 22


def projects():
    gap, y, b = 20, 0, ""
    for row, cols in [(PROJECTS[:3], 3), (PROJECTS[3:], 2)]:
        w = int((R - L - gap * (cols - 1)) / cols)
        hs = [tile(0, 0, w, 0, p)[1] for p in row]
        h = max(hs)
        for i, p in enumerate(row):
            b += tile(L + i * (w + gap), y, w, h, p)[0]
        y += h + gap
    return svg(y - gap + 1, b)


# ------------------------------------------------------------------ stack (2-col table)
STACK = [
    ("AI & AUTOMATION", ["Claude Code", "OpenAI", "Gemini", "Codex", "Cursor", "n8n", "Make", "Zapier", "Replit", "Lovable"]),
    ("LANGUAGES & WEB", ["Python", "TypeScript", "JavaScript", "React", "Node.js", "HTML", "CSS"]),
    ("BACKEND & PIPELINES", ["REST APIs", "Webhooks", "GitHub Actions", "Docker", "Git / GitHub", "Postman", "Google APIs", "Scrapling", "Tavily"]),
    ("DATA", ["SQL", "NoSQL", "SQLite", "Baserow", "Snowflake", "Databricks", "PySpark", "Airflow", "Supabase", "Airtable", "Power BI", "Tableau"]),
    ("CMS & COMMERCE", ["Contentful", "Algolia", "WordPress", "Shopify", "Salesforce", "HubSpot"]),
    ("DESIGN & MEDIA", ["Figma", "Adobe CC", "Remotion", "ElevenLabs", "Runway"]),
]


def wrap_items(items, maxw, cw=10.2, sep=34):
    lines, cur, w = [], [], 0
    for it in items:
        iw = len(it) * cw + sep
        if cur and w + iw > maxw:
            lines.append(cur); cur, w = [], 0
        cur.append(it); w += iw
    return lines + [cur]


def stack():
    colw, b, y = 560, "", 0
    for r in range(3):
        cells = STACK[r * 2:(r + 1) * 2]
        wr = [wrap_items(it, colw) for _, it in cells]
        h = 44 + max(len(x) for x in wr) * 28 + 16
        b += hr(y)
        for c, ((cat, _), lines) in enumerate(zip(cells, wr)):
            x = L + c * 600
            b += lab(x, y + 34, cat, RED)
            for i, ln in enumerate(lines):
                sep = f'<tspan fill="{MUTED}">  /  </tspan>'
                tail = f'<tspan fill="{MUTED}"> /</tspan>' if i < len(lines) - 1 else ""
                b += (f'<text class="s" x="{x}" y="{y+64+i*28}" font-size="18" font-weight="600" fill="{TXT}">'
                      f'{sep.join(esc(v) for v in ln)}{tail}</text>')
        y += h
    return svg(y, b + hr(y - 1))


# ------------------------------------------------------------------ experience
EXP = [
    ("JUL 2026 - NOW", "Data Operations Specialist", "Crimson Education, Remote Shanghai"),
    ("JAN 2025 - JUL 2026", "Founder's Office, Data Operations", "Weekday (YC W21), Remote San Francisco"),
    ("DEC 2023 - DEC 2024", "Tech Support Specialist", "Tesco Ireland, Dublin"),
    ("SEP 2023 - NOV 2023", "Business Operations Specialist", "Centra, Dublin"),
    ("JUN 2020 - FEB 2021", "Project Support, Data & Digital Strategy", "United Nations Volunteers, Remote Yaounde"),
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


if __name__ == "__main__":
    files = {"hero.svg": hero(), "about.svg": about(), "projects.svg": projects(), "stack.svg": stack(),
             "experience.svg": experience(), "education.svg": education(), "stats-template.svg": stats_template()}
    for i, tt in enumerate(["About", "Here at Crimson", "Tech Stack", "Experience", "Education"], 1):
        files["sec-" + tt.lower().replace(" ", "-") + ".svg"] = heading(f"0{i}", tt)
    for n, c in files.items():
        open(f"assets/{n}", "w").write(c)
