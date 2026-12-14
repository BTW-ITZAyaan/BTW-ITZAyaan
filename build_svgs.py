# Generates the section headers + skills board in the same transit style as your other SVGs.
# Edit SKILLS / the header list, run `python build_svgs.py`, commit the SVGs.
BG, TILE, AMBER, RED, CREAM = "#17181c", "#24262c", "#ffc43d", "#e0452c", "#f4f0e6"
MONO = "SFMono-Regular,Menlo,Consolas,monospace"
HEAD = ("<svg xmlns='http://www.w3.org/2000/svg' width='900' height='{h}' viewBox='0 0 900 {h}' "
        "font-family='Helvetica Neue,Helvetica,Arial,sans-serif'><style>"
        ".f{{animation:flip .5s ease-out both;transform-box:fill-box;transform-origin:center}}"
        "@keyframes flip{{from{{transform:scaleY(0)}}}}.bl{{animation:blink 1.4s steps(2,start) infinite}}"
        "@keyframes blink{{50%{{opacity:.2}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}"
        "</style>")

def flaps(text, x, y, delay=0.0, size=17):
    out, i = "", 0
    for ch in text.upper():
        if ch == " ":
            x += 12; continue
        out += (f"<g class='f' style='animation-delay:{delay+i*0.05:.2f}s'>"
                f"<rect x='{x}' y='{y}' width='20' height='30' rx='3' fill='{TILE}'/>"
                f"<text x='{x+10}' y='{y+21}' font-family='{MONO}' font-size='{size}' font-weight='700' "
                f"fill='{AMBER}' text-anchor='middle'>{ch}</text>"
                f"<rect x='{x}' y='{y+14.5}' width='20' height='1' fill='{BG}'/></g>")
        x += 22; i += 1
    return out

def header(name, title, tag):
    s = HEAD.format(h=64) + f"<rect width='900' height='64' rx='12' fill='{BG}'/>"
    s += f"<rect x='14' y='14' width='6' height='36' rx='3' fill='{RED}'/>" + flaps(title, 36, 17)
    s += (f"<rect x='740' y='17' width='146' height='30' rx='6' fill='{CREAM}'/>"
          f"<text x='813' y='37' font-size='13' font-weight='700' fill='{BG}' text-anchor='middle' "
          f"letter-spacing='1.5'>{tag}</text><circle cx='726' cy='32' r='5' fill='{RED}' class='bl'/>")
    open(name, "w").write(s + "</svg>")

SKILLS = [  # (line label, colour, items)  <- edit me
    ("LANGUAGES", "#3178c6", ["TypeScript", "Python", "JavaScript", "HTML", "CSS"]),
    ("FRONTEND", "#61dafb", ["React", "Next.js", "Tailwind CSS", "Vite"]),
    ("BACKEND & DATA", "#6cc24a", ["Node.js", "Express", "REST APIs", "PostgreSQL", "Streamlit", "Pandas"]),
    ("TOOLS", RED, ["Git", "GitHub", "VS Code", "Linux", "Vercel"]),
    ("NEXT STOP", AMBER, ["AI", "Automation", "System Design", "Data Structures"]),
]

def skills(name):
    rowh, top = 58, 12
    h = top * 2 + rowh * len(SKILLS) - 6
    s = HEAD.format(h=h) + f"<rect width='900' height='{h}' rx='12' fill='{BG}'/>"
    for r, (label, col, items) in enumerate(SKILLS):
        y = top + r * rowh
        s += f"<rect x='14' y='{y+6}' width='6' height='36' rx='3' fill='{col}'/>"
        s += (f"<text x='34' y='{y+20}' font-size='10' font-weight='700' fill='#8a8d96' letter-spacing='1.5'>LINE {r+1}</text>"
              f"<text x='34' y='{y+38}' font-size='13' font-weight='700' fill='{CREAM}' letter-spacing='.5'>{label.replace('&','&amp;')}</text>")
        x = 190
        for i, it in enumerate(items):
            w = int(len(it) * 8.4 + 26)
            blink = " class='bl'" if label == "NEXT STOP" and i == 0 else ""
            s += (f"<g class='f' style='animation-delay:{(r*0.15+i*0.07):.2f}s'>"
                  f"<rect x='{x}' y='{y+8}' width='{w}' height='32' rx='6' fill='{TILE}'/>"
                  f"<rect x='{x}' y='{y+8}' width='4' height='32' rx='2' fill='{col}'/>"
                  f"<text x='{x+w/2+2}' y='{y+29}' font-family='{MONO}' font-size='13' font-weight='700' "
                  f"fill='{AMBER if label=='NEXT STOP' else CREAM}' text-anchor='middle'>{it.upper()}</text></g>")
            x += w + 10
        if r < len(SKILLS) - 1:
            s += f"<rect x='34' y='{y+rowh-6}' width='832' height='1' fill='{TILE}'/>"
    open(name, "w").write(s + "</svg>")

header("header-stats.svg", "Station stats", "PLATFORM 1")
header("header-skills.svg", "Skills", "PLATFORM 2")
header("header-activity.svg", "Contribution line", "PLATFORM 3")
skills("skills.svg")
