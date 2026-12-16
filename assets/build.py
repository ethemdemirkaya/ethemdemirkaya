"""
README görsellerini üretir. Çalıştır:  python build.py
Tüm renkler, metinler ve projeler bu dosyanın en üstünden düzenlenir.
"""
import os
from xml.sax.saxutils import escape as esc

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- palette
BG = "#0B0E14"       # kart zemini
PANEL = "#11151C"    # iç panel
CHIP = "#161B22"     # chip zemini
LINE = "#1F2630"     # kenarlıklar
TEXT = "#E6EDF3"
MUTED = "#8B949E"
DIM = "#5C6773"
ACCENT = "#FF7A1A"   # Rust turuncusu, tek vurgu rengi
MINT = "#7EE0B5"
SKY = "#7CC4FF"

SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Inter,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono',SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace"

# GitHub linguist renkleri (koyu zeminde okunmayanlar biraz açıldı)
COLORS = {
    "PHP": "#4F5D95", "JavaScript": "#F1E05A", "TypeScript": "#3178C6", "Rust": "#DEA584",
    "C#": "#178600", "Dart": "#00B4AB", "SQL": "#E38C00", "Pawn": "#DBB284", "C++": "#F34B7D",
    "HTML": "#E34C26", "CSS": "#663399", "SCSS": "#C6538C", "Python": "#3572A5",
    "Laravel": "#FF2D20", "React": "#61DAFB", "Next.js": "#FFFFFF", "Tailwind CSS": "#38BDF8",
    "Vite": "#646CFF", "Bootstrap": "#7952B3", "Tauri": "#FFC131", "Svelte": "#FF3E00",
    ".NET / WinForms": "#7B61FF", "Flutter": "#54C5F8", "MySQL": "#5B9BD5",
    "SQL Server": "#CC2927", "Docker": "#2496ED", "Cloudflare": "#F38020", "Git": "#F05032",
    "Postman": "#FF6C37", "VS Code": "#3EA6FF", "Visual Studio": "#A77BDB", "Gemini": "#8AB4F8",
    "WebSocket": "#7EE0B5", "ONNX": "#A0A0A0",
}

STYLE = f"""<style>
.s{{font-family:{SANS}}} .m{{font-family:{MONO}}}
.cur{{animation:blink 1.1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
.rise{{animation:rise .8s ease-out both}} .d1{{animation-delay:.15s}} .d2{{animation-delay:.3s}}
@keyframes rise{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
</style>"""


def w_sans(t, size):
    return len(t) * size * 0.5


def w_mono(t, size):
    return len(t) * size * 0.6


def frame(w, h, body, title, desc="", glow=False):
    g = ""
    if glow:
        g = (f'<radialGradient id="glow" cx="82%" cy="10%" r="65%">'
             f'<stop offset="0" stop-color="{ACCENT}" stop-opacity=".22"/>'
             f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>{f'<desc>{esc(desc)}</desc>' if desc else ''}
<defs>{STYLE}
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#FFFFFF" stroke-opacity=".04"/></pattern>
<clipPath id="clip"><rect width="{w}" height="{h}" rx="16"/></clipPath>{g}
</defs>
<g clip-path="url(#clip)">
<rect width="{w}" height="{h}" fill="{BG}"/>
<rect width="{w}" height="{h}" fill="url(#grid)"/>
{'<rect width="%d" height="%d" fill="url(#glow)"/>' % (w, h) if glow else ''}
{body}
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="{LINE}"/>
</svg>
"""


def save(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", name)


# ---------------------------------------------------------------- icons
# Logolar: Simple Icons (CC0), assets/icons/*.svg. Pawn ve SQL için logo yok, elle çizildi.
ICON_DIR = os.path.join(OUT, "icons")
ICON_SLUG = {
    "PHP": "php", "JavaScript": "javascript", "TypeScript": "typescript", "Rust": "rust",
    "C#": "csharp", "Dart": "dart", "C++": "cplusplus", "HTML": "html5", "CSS": "css",
    "SCSS": "sass", "Laravel": "laravel", "React": "react", "Next.js": "nextdotjs",
    "Tailwind CSS": "tailwindcss", "Vite": "vite", "Bootstrap": "bootstrap", "Tauri": "tauri",
    "Svelte": "svelte", ".NET / WinForms": "dotnet", "Flutter": "flutter", "MySQL": "mysql",
    "SQL Server": "microsoftsqlserver", "Docker": "docker", "Cloudflare": "cloudflare",
    "Git": "git", "Postman": "postman", "VS Code": "visualstudiocode",
    "Visual Studio": "visualstudio",
}
CUSTOM_ICONS = {
    # satranç piyonu: Pawn dili adını buradan alır
    "Pawn": '<circle cx="12" cy="5.5" r="3.5"/><path d="M8.6 10.5h6.8l1.6 8H7z"/><rect x="5" y="19.5" width="14" height="3" rx="1"/>',
    # veritabanı silindiri
    "SQL": '<ellipse cx="12" cy="4.8" rx="8" ry="3"/><path d="M4 7.6v4.1c0 1.7 3.6 3 8 3s8-1.3 8-3V7.6c0 1.7-3.6 3-8 3s-8-1.3-8-3zm0 6.6v4.9c0 1.7 3.6 3 8 3s8-1.3 8-3v-4.9c0 1.7-3.6 3-8 3s-8-1.3-8-3z"/>',
}
# koyu zeminde okunsun diye bazı marka renkleri açıldı
ICON_COLOR = {"PHP": "#8892BF", "C#": "#A179DC", "CSS": "#9B6BDB", "TypeScript": "#4A9BEA",
              "MySQL": "#6FB1E3", "Bootstrap": "#9B7BE0", "SQL Server": "#E8534A", ".NET / WinForms": "#9B87FF"}
_icon_cache = {}


def icon_body(label):
    if label in CUSTOM_ICONS:
        return CUSTOM_ICONS[label]
    slug = ICON_SLUG.get(label)
    if not slug:
        return None
    if slug not in _icon_cache:
        raw = open(os.path.join(ICON_DIR, slug + ".svg"), encoding="utf-8").read()
        _icon_cache[slug] = raw[raw.index("</title>") + 8: raw.rindex("</svg>")]
    return _icon_cache[slug]


def chip(x, y, label, size=15, h=34):
    """Logolu chip. (svg, genişlik) döner."""
    c = ICON_COLOR.get(label, COLORS.get(label, MUTED))
    body = icon_body(label)
    isz = round(h * 0.53)
    if body:
        mark = (f'<svg x="{x+12}" y="{y+(h-isz)/2:.1f}" width="{isz}" height="{isz}" viewBox="0 0 24 24">'
                f'<g fill="{c}">{body}</g></svg>')
        tx = x + 12 + isz + 9
    else:
        mark = f'<circle cx="{x+16}" cy="{y+h/2}" r="5" fill="{c}"/>'
        tx = x + 27
    w = (tx - x) + w_sans(label, size) + 14
    svg = (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="9" fill="{CHIP}" stroke="{LINE}"/>' + mark +
           f'<text x="{tx}" y="{y+h/2+size*0.35:.1f}" class="s" font-size="{size}" fill="{TEXT}">{esc(label)}</text>')
    return svg, w


def window_bar(w, filename):
    return (f'<rect width="{w}" height="44" fill="{PANEL}"/><path d="M0 44.5H{w}" stroke="{LINE}"/>'
            f'<circle cx="26" cy="22" r="6" fill="#FF5F57"/><circle cx="46" cy="22" r="6" fill="#FEBC2E"/>'
            f'<circle cx="66" cy="22" r="6" fill="#28C840"/>'
            f'<text x="{w/2}" y="27" text-anchor="middle" class="m" font-size="13" fill="{MUTED}">{esc(filename)}</text>')


# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 340
    chips = ["Kayseri, Türkiye", "Software Eng. @ Kayseri Univ.", "ex-Jotform intern"]
    cx, chip_svg = 64, ""
    for c in chips:
        w = 26 + w_mono(c, 13)
        chip_svg += (f'<rect x="{cx}" y="244" width="{w:.0f}" height="32" rx="16" fill="none" stroke="#2A323D"/>'
                     f'<text x="{cx+13}" y="265" class="m" font-size="13" fill="{MUTED}">{esc(c)}</text>')
        cx += w + 10

    kw, st, fn, cm, tx = ACCENT, MINT, SKY, DIM, "#C9D1D9"
    code = [
        [("fn ", kw), ("main", fn), ("() {", tx)],
        [("    let ", kw), ("me = Dev::", tx), ("new", fn), ("(", tx), ('"ethem"', st), (");", tx)],
        [("    me.", tx), ("web", fn), ("([", tx), ('"laravel"', st), (", ", tx), ('"react"', st), ("]);", tx)],
        [("    me.", tx), ("native", fn), ("(", tx), ('"rust + tauri"', st), (");", tx)],
        [("    me.", tx), ("ship", fn), ("(); ", tx), ("// since 2017", cm)],
        [("}", tx)],
    ]
    wx, wy, ww, wh = 760, 52, 380, 236
    lines = ""
    for i, parts in enumerate(code):
        y = wy + 74 + i * 25
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts)
        lines += (f'<text x="{wx+22}" y="{y}" class="m" font-size="12" fill="{DIM}">{i+1}</text>'
                  f'<text x="{wx+46}" y="{y}" class="m" font-size="13.5" xml:space="preserve">{spans}</text>')
    last_y = wy + 74 + 5 * 25
    editor = (f'<g class="rise d2"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
              f'<circle cx="{wx+22}" cy="{wy+22}" r="5" fill="#FF5F57"/><circle cx="{wx+40}" cy="{wy+22}" r="5" fill="#FEBC2E"/>'
              f'<circle cx="{wx+58}" cy="{wy+22}" r="5" fill="#28C840"/>'
              f'<text x="{wx+ww-22}" y="{wy+26}" text-anchor="end" class="m" font-size="12" fill="{DIM}">main.rs</text>'
              f'<path d="M{wx} {wy+42.5}H{wx+ww}" stroke="{LINE}"/>{lines}'
              f'<rect class="cur" x="{wx+58}" y="{last_y-13}" width="8" height="16" fill="{ACCENT}"/></g>')

    body = f"""<rect width="5" height="{H}" fill="{ACCENT}"/>
<g class="rise">
<text x="64" y="90" class="m" font-size="14" letter-spacing="3" fill="{ACCENT}">FULL-STACK DEVELOPER</text>
<text x="62" y="166" class="s" font-size="64" font-weight="700" fill="{TEXT}">Ethem Demirkaya</text>
</g>
<g class="rise d1">
<text x="64" y="210" class="s" font-size="22" fill="#A8B3BF">Laravel &amp; React on the web <tspan fill="{DIM}">·</tspan> Rust on the desktop</text>
{chip_svg}
</g>
{editor}"""
    save("header.svg", frame(W, H, body, "Ethem Demirkaya — Full-stack developer",
                             "Laravel and React on the web, Rust on the desktop. Kayseri, Türkiye.", glow=True))


# ---------------------------------------------------------------- section titles
def section(num, title, note, fname):
    W, H = 1200, 72
    tw = w_sans(title, 26)
    body = (f'<text x="32" y="45" class="m" font-size="15" fill="{ACCENT}">{num}</text>'
            f'<text x="72" y="46" class="s" font-size="26" font-weight="600" fill="{TEXT}">{esc(title)}</text>'
            f'<path d="M{72+tw+24:.0f} 37.5H{W-40-w_mono(note,13):.0f}" stroke="{LINE}"/>'
            f'<text x="{W-32}" y="42" text-anchor="end" class="m" font-size="13" fill="{DIM}">{esc(note)}</text>')
    save(fname, frame(W, H, body, f"{num} {title}"))


# ---------------------------------------------------------------- stack
STACK = [
    ("LANGUAGES", [
        ("main", ["PHP", "JavaScript", "TypeScript", "Rust"], ""),
        ("also", ["C#", "Dart", "SQL"], ""),
        ("roots", ["Pawn", "C++"], "# where it started: CS 1.6 servers, 2017"),
        ("markup", ["HTML", "CSS", "SCSS"], ""),
    ]),
    ("FRAMEWORKS & TOOLS", [
        ("web", ["Laravel", "React", "Next.js", "Tailwind CSS", "Vite", "Bootstrap"], ""),
        ("desktop", ["Tauri", "Svelte", ".NET / WinForms"], ""),
        ("mobile", ["Flutter"], ""),
        ("data", ["MySQL", "SQL Server"], ""),
        ("infra", ["Docker", "Cloudflare", "Git", "Postman", "VS Code", "Visual Studio"], ""),
    ]),
]


def stack():
    W = 1200
    y = 44 + 40
    body = ""
    for gi, (group, rows) in enumerate(STACK):
        if gi:
            body += f'<path d="M40 {y-10}.5H{W-40}" stroke="{LINE}" stroke-dasharray="3 5"/>'
            y += 22
        body += f'<text x="40" y="{y}" class="m" font-size="12" letter-spacing="2.5" fill="{ACCENT}">{esc(group)}</text>'
        y += 18
        for label, items, note in rows:
            body += f'<text x="40" y="{y+22}" class="m" font-size="14" fill="{MUTED}">{label}</text>'
            x = 160
            for it in items:
                s, w = chip(x, y, it)
                body += s
                x += w + 10
            if note:
                body += f'<text x="{x+10}" y="{y+22}" class="m" font-size="13" fill="{DIM}">{esc(note)}</text>'
            y += 46
        y += 18
    H = y + 6
    body = window_bar(W, "~/stack.toml") + body
    flat = ", ".join(i for _, rows in STACK for _, items, _ in rows for i in items)
    save("stack.svg", frame(W, H, body, "Tech stack", flat))


# ---------------------------------------------------------------- buttons
BUTTONS = [("website", "ethemdemirkaya.com.tr"), ("linkedin", "in/ethem-demirkaya"),
           ("email", "send a message"), ("coffee", "buy me a coffee")]


def button(key, label):
    W, H = 280, 64
    body = (f'<text x="22" y="28" class="m" font-size="11" letter-spacing="2" fill="{ACCENT}">{key.upper()}</text>'
            f'<text x="22" y="48" class="s" font-size="15" fill="{TEXT}">{esc(label)}</text>'
            f'<text x="{W-22}" y="40" text-anchor="end" class="s" font-size="18" fill="{DIM}">↗</text>')
    save(f"btn-{key}.svg", frame(W, H, body, f"{key}: {label}"))


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 96
    body = (f'<rect y="{H-4}" width="{W}" height="4" fill="{ACCENT}"/>'
            f'<text x="40" y="54" class="m" font-size="15" fill="{MUTED}"><tspan fill="{ACCENT}">ethem@kayseri</tspan>'
            f'<tspan fill="{DIM}"> ~ $ </tspan>exit 0</text>'
            f'<rect class="cur" x="{40+w_mono("ethem@kayseri ~ $ exit 0 ", 15):.0f}" y="40" width="9" height="18" fill="{ACCENT}"/>'
            f'<text x="{W-40}" y="54" text-anchor="end" class="s" font-size="15" fill="{DIM}">thanks for stopping by</text>')
    save("footer.svg", frame(W, H, body, "Thanks for stopping by"))


if __name__ == "__main__":
    header()
    section("01", "About", "whoami", "sec-about.svg")
    section("02", "Stack", "what I build with", "sec-stack.svg")
    section("03", "Activity", "streak & contributions", "sec-activity.svg")
    stack()
    for b in BUTTONS:
        button(*b)
    footer()
