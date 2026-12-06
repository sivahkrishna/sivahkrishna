#!/usr/bin/env python3
"""Builds every SVG in ../assets for the sivahkrishna GitHub profile README.

Edit the DATA section below, then run:  python3 tools/build_assets.py
Add your third project by filling the third entry in PROJECTS.
"""
import os
import textwrap
from xml.sax.saxutils import escape as esc

# ----------------------------------------------------------------- DATA
NAME = "Sivakrishna"
HANDLE = "sivahkrishna"
ROLE = "Aspiring AI/ML Engineer"
KEYWORDS = "python, machine learning, nlp, computer vision, django rest"

BIO = (
    "Artificial Intelligence & Machine Learning graduate with hands-on experience in Python, "
    "Machine Learning, NLP, Computer Vision, SQL, Django, and REST API development. I build "
    "AI-powered applications involving prediction, intelligent analysis, and backend integration. "
    "Completed a Python Django Developer internship covering REST APIs, CRUD operations, "
    "authentication, database integration, and API testing. Currently pursuing Data Science "
    "training in Python, SQL, AI/ML, and Generative AI, and seeking an entry-level AI/ML or "
    "Data Science role."
)

KV = [
    ("role", "Aspiring AI/ML Engineer"),
    ("education", "B.Sc. AI & ML, Kannur University (2023-2026)"),
    ("now", "Data Science Intern, SMEC Technologies"),
    ("focus", "Python, SQL, AI/ML, Generative AI"),
    ("seeking", "Entry-level AI/ML or Data Science role"),
]

# Third project is a blank slot. Fill name / subtitle / lines / tags to publish it.
PROJECTS = [
    {
        "name": "EDU AI",
        "sub": "AI-based college management system",
        "lines": [
            "AI-powered college management system with Admin, Faculty, and Student modules, built on Django and Flutter.",
            "AI features: content summarization, dynamic question generation, feedback sentiment analysis, student performance analysis, and descriptive answer evaluation.",
            "Automated evaluation uses NLP and cosine similarity, backed by a database-driven application.",
        ],
        "tags": ["Django", "Flutter", "NLP", "Cosine similarity", "Sentiment analysis"],
    },
    {
        "name": "AgriShield",
        "sub": "AI-based agricultural support system",
        "lines": [
            "AI-powered agricultural support system for crop recommendation and plant disease detection.",
            "Django backend with an integrated chatbot for agricultural assistance.",
            "AI-based prediction plus image-based disease detection.",
        ],
        "tags": ["Django", "Machine learning", "Image-based detection", "Chatbot"],
    },
    {
        "name": "Project 03",
        "sub": "slot reserved",
        "lines": [
            "Add a name, a one-line description and the stack here.",
            "Edit the third entry in PROJECTS inside tools/build_assets.py, then run the script again.",
        ],
        "tags": [],
        "blank": True,
    },
]

STACK = [
    ("programming", ["Python", "SQL", "JavaScript (basic)", "C"]),
    ("ai / ml", ["Machine Learning", "NLP", "Computer Vision", "Deep Learning fundamentals"]),
    ("backend / apis", ["Django", "Django REST Framework", "REST APIs", "CRUD", "JWT Authentication"]),
    ("web / mobile", ["HTML", "CSS", "Flutter", "Dart"]),
    ("database / tools", ["MySQL", "Git", "GitHub", "Postman", "VS Code", "PyCharm", "Android Studio"]),
]

EXPERIENCE = [
    {
        "role": "Data Science Intern",
        "org": "SMEC Technologies",
        "when": "Jul 2026 - Present",
        "points": [
            "Currently undergoing professional training in Data Science, AI/ML, and Generative AI.",
            "Completed training in Python programming and SQL, including programming fundamentals, data handling, database concepts, and SQL operations.",
            "Building foundational knowledge in data analytics and machine learning through structured training and practical exercises.",
        ],
    },
    {
        "role": "Python Django Developer Intern",
        "org": "Zecser Business LLP",
        "when": "Jun 2026 - Sep 2026",
        "points": [
            "Developed REST APIs and backend functionality using Python, Django, and Django REST Framework.",
            "Implemented CRUD operations, serializers, authentication, JWT-based authorization, permissions, and protected endpoints.",
            "Worked with database integration and API testing using Postman, with Git/GitHub for version control.",
        ],
    },
    {
        "role": "B.Sc. Artificial Intelligence & Machine Learning",
        "org": "Kannur University",
        "when": "2023 - 2026",
        "points": [],
    },
]

TIMELINE = [
    ("2023", ["B.Sc. AI & ML begins", "Kannur University"]),
    ("Jun 2026", ["Django internship begins", "Zecser Business LLP"]),
    ("Jul 2026", ["Data Science internship", "SMEC Technologies"]),
    ("Sep 2026", ["Django internship ends", "REST APIs, JWT, Postman"]),
    ("Now", ["Data Science training", "Python, SQL, AI/ML, GenAI"]),
]

# status: done | running | seeking
TELEMETRY = [
    ("Python programming", "SMEC Technologies training", "done"),
    ("SQL and database concepts", "SMEC Technologies training", "done"),
    ("Django REST APIs, JWT auth", "Zecser Business LLP internship", "done"),
    ("Analytics and ML foundations", "structured training, practical exercises", "running"),
    ("Generative AI", "SMEC Technologies training", "running"),
    ("Entry-level AI/ML or Data Science role", "open to opportunities", "seeking"),
]

STATUS_LINES = [
    ("open to", "entry-level AI/ML and Data Science roles"),
    ("learning", "Python, SQL, AI/ML, Generative AI"),
    ("building", "(update this line with what you are building now)"),
]

# --------------------------------------------------------------- STYLE
W = 900
BLUE = "#2563EB"
BLUE_L = "#60A5FA"
WHITE = "#FFFFFF"
MUTED = "#9CA3AF"
LINE = "#2A2A2A"
MONO = "'SFMono-Regular','JetBrains Mono',Consolas,'Liberation Mono',Menlo,monospace"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")


def svg(h, title, desc, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
        f'role="img" aria-labelledby="t d"><title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>'
        f"<style>.m{{font-family:{MONO}}}.s{{font-family:{SANS}}}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
        "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}"
        ".blink{animation:blink 1.1s steps(1) infinite}.pulse{animation:pulse 1.6s ease-in-out infinite}"
        "@media (prefers-reduced-motion:reduce){.blink,.pulse{animation:none}}</style>"
        f'<rect width="{W}" height="{h}" fill="#000000"/>{body}</svg>'
    )


def T(x, y, s, size=14, fill=WHITE, cls="m", weight=400, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" '
        f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
    )


def box(x, y, w, h, stroke=LINE, dash=False, rx=10, fill="none"):
    d = ' stroke-dasharray="6 6"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>'


def chip(x, y, label, size=12.5, stroke=LINE, fill=WHITE, h=28):
    w = round(len(label) * size * 0.6 + 22)
    return (
        box(x, y, w, h, stroke=stroke, rx=6)
        + T(x + 11, y + h / 2 + 4.5, label, size=size, fill=fill),
        w,
    )


def save(name, content):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


# -------------------------------------------------------------- HEADER
def header():
    h = 310
    b = ""
    for i, cx in enumerate((30, 50, 70)):
        b += f'<circle cx="{cx}" cy="23" r="6" fill="none" stroke="{LINE}" stroke-width="1.5"/>'
    b += T(100, 28, f"~/{HANDLE}/README.md", 13, MUTED)
    b += f'<line x1="0" y1="46" x2="{W}" y2="46" stroke="{LINE}" stroke-width="1.5"/>'
    b += T(40, 98, f"{HANDLE}@github:~$ whoami", 15, MUTED)
    b += T(40, 176, NAME, 70, WHITE, "s", 700, extra='letter-spacing="-2"')
    b += T(42, 222, ROLE, 26, BLUE_L, "s", 600)
    b += (
        f'<text x="42" y="272" class="m" font-size="15" fill="{MUTED}">&gt; {esc(KEYWORDS)} '
        f'<tspan class="blink" fill="{BLUE_L}">&#9608;</tspan></text>'
    )
    b += f'<rect x="0" y="{h-4}" width="{W}" height="4" fill="{BLUE}"/>'
    save("header-v1.svg", svg(h, f"{NAME}, {ROLE}", f"Profile header for {HANDLE}", b))


# ------------------------------------------------------------ SECTIONS
def section(n, title):
    h = 56
    b = T(40, 38, f"{n:02d}", 20, BLUE_L, "m", 700)
    b += T(80, 38, title, 22, WHITE, "s", 700)
    x0 = 80 + int(len(title) * 12.5) + 18
    b += f'<line x1="{x0}" y1="32" x2="860" y2="32" stroke="{LINE}" stroke-width="1.5"/>'
    save(f"s{n:02d}.svg", svg(h, f"{n:02d} {title}", f"Section heading: {title}", b))


# ------------------------------------------------------------- WHOAMI
def whoami():
    lines = textwrap.wrap(BIO, 98)
    top = 26
    body_h = len(lines) * 25
    kv_top = top + body_h + 18
    h = kv_top + len(KV) * 27 + 34
    b = box(20, 8, 860, h - 16)
    y = top + 26
    for ln in lines:
        b += T(48, y, ln, 15, "#E5E7EB", "s")
        y += 25
    b += f'<line x1="48" y1="{kv_top}" x2="852" y2="{kv_top}" stroke="{LINE}" stroke-width="1.5"/>'
    y = kv_top + 30
    for k, v in KV:
        b += T(48, y, k, 14, MUTED) + T(170, y, v, 14, WHITE)
        y += 27
    save("whoami.svg", svg(h, "About", BIO, b))


# ----------------------------------------------------------- ECOSYSTEM
def ecosystem():
    h = 335
    cols = [
        ("data", ["Python", "SQL", "MySQL"]),
        ("intelligence", ["Machine Learning", "NLP", "Computer Vision", "Deep Learning basics"]),
        ("backend", ["Django + DRF", "JWT auth", "Postman tests"]),
        ("interface", ["Flutter + Dart", "HTML + CSS"]),
    ]
    cw, gap = 180, 33
    b = '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">' \
        f'<path d="M0,0 L7,4 L0,8 z" fill="{BLUE_L}"/></marker></defs>'
    for i, (title, items) in enumerate(cols):
        x = 40 + i * (cw + gap)
        b += T(x, 44, title, 14, MUTED)
        y = 62
        for it in items:
            b += box(x, y, cw, 36, rx=6) + T(x + 14, y + 23, it, 12.5)
            y += 48
        if i < len(cols) - 1:
            ay = 62 + 18
            b += (
                f'<line x1="{x+cw+5}" y1="{ay}" x2="{x+cw+gap-6}" y2="{ay}" '
                f'stroke="{BLUE_L}" stroke-width="2" marker-end="url(#a)"/>'
            )
    sy = 290
    b += f'<line x1="40" y1="{sy-18}" x2="860" y2="{sy-18}" stroke="{LINE}" stroke-width="1.5"/>'
    b += T(40, sy+10, "shipped as", 14, MUTED)
    x = 150
    for p in PROJECTS:
        blank = p.get("blank")
        label = "your next project" if blank else p["name"]
        c, w = chip(x, sy - 8, label, 13, stroke=(LINE if blank else BLUE), fill=(MUTED if blank else BLUE_L), h=32)
        if blank:
            c = c.replace('stroke-width="1.5"', 'stroke-width="1.5" stroke-dasharray="5 5"', 1)
        b += c
        x += w + 14
    save("ecosystem.svg", svg(h, "System map", "How data, models, backend and apps connect across the projects", b))


# ------------------------------------------------------------ PROJECTS
def projects():
    y = 10
    b = ""
    for p in PROJECTS:
        blank = p.get("blank")
        wrapped = []
        for ln in p["lines"]:
            wrapped += textwrap.wrap(ln, 104)
        ch = 92 + len(wrapped) * 21 + (46 if p["tags"] else 14)
        b += box(40, y, 820, ch, stroke=(LINE if blank else "#3A3A3A"), dash=blank)
        if not blank:
            b += f'<rect x="40" y="{y+14}" width="4" height="30" fill="{BLUE}"/>'
        b += T(62, y + 40, p["name"], 24, MUTED if blank else WHITE, "s", 700)
        b += T(62, y + 64, p["sub"], 13, MUTED)
        ty = y + 94
        for ln in wrapped:
            b += T(62, ty, ln, 13.5, "#E5E7EB" if not blank else MUTED, "s")
            ty += 21
        tx = 62
        for tag in p["tags"]:
            c, w = chip(tx, ty + 8, tag, 12, stroke=BLUE, fill=BLUE_L, h=26)
            b += c
            tx += w + 10
        y += ch + 20
    save("projects.svg", svg(y, "Projects", "Project cards: " + ", ".join(p["name"] for p in PROJECTS), b))


# ----------------------------------------------------------- TELEMETRY
def telemetry():
    h = 120 + len(TELEMETRY) * 42
    b = box(20, 8, 860, h - 16)
    b += T(48, 42, "$ tail -f learning.log", 14, MUTED)
    b += f'<line x1="48" y1="58" x2="852" y2="58" stroke="{LINE}" stroke-width="1.5"/>'
    y = 94
    for label, detail, st in TELEMETRY:
        if st == "done":
            dot = f'<circle cx="56" cy="{y-5}" r="6" fill="{BLUE}"/>'
        elif st == "running":
            dot = f'<circle class="pulse" cx="56" cy="{y-5}" r="6" fill="{BLUE_L}"/>'
        else:
            dot = f'<circle cx="56" cy="{y-5}" r="6" fill="none" stroke="{BLUE_L}" stroke-width="1.5" stroke-dasharray="3 3"/>'
        b += dot
        b += T(78, y, label, 15, WHITE, "s", 600)
        b += T(440, y, detail, 12.5, MUTED)
        b += T(852, y, st, 13, BLUE_L if st != "done" else WHITE, anchor="end")
        y += 42
    save("telemetry.svg", svg(h, "Development telemetry", "Learning and work status: " + "; ".join(f"{a} ({c})" for a, _, c in TELEMETRY), b))


# ------------------------------------------------------------ TIMELINE
def timeline():
    h = 270
    n = len(TIMELINE)
    x0, x1 = 90, 810
    step = (x1 - x0) / (n - 1)
    ly = 135
    b = f'<line x1="40" y1="{ly}" x2="860" y2="{ly}" stroke="{LINE}" stroke-width="2"/>'
    b += f'<line x1="40" y1="{ly}" x2="{x1}" y2="{ly}" stroke="{BLUE}" stroke-width="2"/>'
    for i, (when, lines) in enumerate(TIMELINE):
        x = x0 + i * step
        last = i == n - 1
        b += f'<circle cx="{x}" cy="{ly}" r="8" fill="{BLUE_L if last else BLUE}" ' + ('class="pulse"' if last else "") + "/>"
        up = i % 2 == 0
        if up:
            b += f'<line x1="{x}" y1="{ly-10}" x2="{x}" y2="{ly-30}" stroke="{LINE}" stroke-width="1.5"/>'
            b += T(x, ly - 94, when, 15, BLUE_L, "m", 700, "middle")
            b += T(x, ly - 70, lines[0], 13, WHITE, "s", 600, "middle")
            b += T(x, ly - 50, lines[1], 12, MUTED, "m", 400, "middle")
        else:
            b += f'<line x1="{x}" y1="{ly+10}" x2="{x}" y2="{ly+30}" stroke="{LINE}" stroke-width="1.5"/>'
            b += T(x, ly + 54, when, 15, BLUE_L, "m", 700, "middle")
            b += T(x, ly + 78, lines[0], 13, WHITE, "s", 600, "middle")
            b += T(x, ly + 98, lines[1], 12, MUTED, "m", 400, "middle")
    save("timeline.svg", svg(h, "Development timeline", "Timeline: " + "; ".join(f"{a}: {l[0]}" for a, l in TIMELINE), b))


# ---------------------------------------------------------- EXPERIENCE
def experience():
    y = 10
    b = ""
    for e in EXPERIENCE:
        wrapped = []
        for p in e["points"]:
            lines = textwrap.wrap(p, 100)
            wrapped.append(lines)
        nlines = sum(len(w) for w in wrapped)
        ch = 74 + (nlines * 21 + len(wrapped) * 6 + 10 if wrapped else 0)
        b += box(40, y, 820, ch)
        b += f'<rect x="40" y="{y+14}" width="4" height="30" fill="{BLUE}"/>'
        b += T(62, y + 36, e["role"], 18, WHITE, "s", 700)
        b += T(838, y + 36, e["when"], 13, MUTED, anchor="end")
        b += T(62, y + 58, e["org"], 13, BLUE_L)
        ty = y + 90
        for pts in wrapped:
            for k, ln in enumerate(pts):
                if k == 0:
                    b += T(62, ty, "-", 13.5, BLUE_L, "m", 700)
                b += T(80, ty, ln, 13.5, "#E5E7EB", "s")
                ty += 21
            ty += 6
        y += ch + 18
    save("experience.svg", svg(y, "Professional experience and education", "; ".join(f"{e['role']}, {e['org']}, {e['when']}" for e in EXPERIENCE), b))


# --------------------------------------------------------------- STACK
def stack():
    rh = 58
    h = 20 + len(STACK) * rh
    b = ""
    y = 14
    for label, items in STACK:
        b += T(40, y + 34, label, 13, MUTED)
        x = 220
        for it in items:
            c, w = chip(x, y + 14, it, 12.5)
            b += c
            x += w + 10
        b += f'<line x1="40" y1="{y+rh-2}" x2="860" y2="{y+rh-2}" stroke="#1A1A1A" stroke-width="1"/>'
        y += rh
    save("stack.svg", svg(h, "Technical stack", "; ".join(f"{a}: {', '.join(i)}" for a, i in STACK), b))


# -------------------------------------------------------------- FOOTER
def footer():
    h = 60 + len(STATUS_LINES) * 30 + 50
    b = box(20, 8, 860, h - 16)
    b += T(48, 42, "$ status --now", 14, MUTED)
    y = 82
    for k, v in STATUS_LINES:
        b += T(48, y, k, 14, MUTED) + T(150, y, v, 14, WHITE)
        y += 30
    b += (
        f'<text x="48" y="{y+14}" class="m" font-size="14" fill="{MUTED}">{esc(HANDLE)}@github:~$ '
        f'<tspan class="blink" fill="{BLUE_L}">&#9608;</tspan></text>'
    )
    b += f'<rect x="20" y="{h-12}" width="860" height="4" fill="{BLUE}"/>'
    save("footer.svg", svg(h, "Current status", "; ".join(f"{k}: {v}" for k, v in STATUS_LINES), b))


if __name__ == "__main__":
    header()
    titles = ["whoami", "system map", "projects", "telemetry", "the route", "stack"]
    for i, t in enumerate(titles, 1):
        section(i, t)
    whoami(); ecosystem(); projects(); telemetry(); timeline(); experience(); stack(); footer()
    print("assets written to", os.path.abspath(OUT))
