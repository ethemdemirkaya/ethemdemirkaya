"""
README görsellerini üretir. Çalıştır:  python build.py
Tüm renkler, metinler ve projeler bu dosyanın en üstünden düzenlenir.
"""
import os
from xml.sax.saxutils import escape as esc

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- palette
# Her görsel iki kez üretilir: koyu (x.svg) ve açık (x-light.svg).
# README <picture> ile ziyaretçinin GitHub temasına göre birini seçer.
THEMES = {
    "dark": dict(
        BG="#0B0E14",       # kart zemini
        PANEL="#11151C",    # iç panel
        CHIP="#161B22",     # chip zemini
        LINE="#1F2630",     # kenarlıklar
        OUTLINE="#2A323D",  # banner etiketleri
        TEXT="#E6EDF3", SUB="#A8B3BF", CODE="#C9D1D9",
        MUTED="#8B949E", DIM="#5C6773",
        ACCENT="#FF7A1A",   # Rust turuncusu, tek vurgu rengi
        MINT="#7EE0B5", SKY="#7CC4FF",
        GRID="#FFFFFF", GRID_OP=".04", GLOW_OP=".22", SUFFIX="",
    ),
    "light": dict(
        BG="#FFFFFF", PANEL="#F6F8FA", CHIP="#F6F8FA", LINE="#D1D9E0", OUTLINE="#D1D9E0",
        TEXT="#1F2328", SUB="#3D444D", CODE="#1F2328",
        MUTED="#59636E", DIM="#818B98",
        ACCENT="#E8590C",   # beyazda okunsun diye biraz koyu turuncu
        MINT="#0A7F4F", SKY="#0969DA",
        GRID="#000000", GRID_OP=".035", GLOW_OP=".12", SUFFIX="-light",
    ),
}
THEME = "dark"
globals().update(THEMES[THEME])


def set_theme(name):
    global THEME
    THEME = name
    globals().update(THEMES[name])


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
    return len(t) * size * 0.52


def w_mono(t, size):
    return len(t) * size * 0.6


def frame(w, h, body, title, desc="", glow=False):
    g = ""
    if glow:
        g = (f'<radialGradient id="glow" cx="82%" cy="10%" r="65%">'
             f'<stop offset="0" stop-color="{ACCENT}" stop-opacity="{GLOW_OP}"/>'
             f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>{f'<desc>{esc(desc)}</desc>' if desc else ''}
<defs>{STYLE}
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{GRID}" stroke-opacity="{GRID_OP}"/></pattern>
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
    name = name.replace(".svg", SUFFIX + ".svg")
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
    "Git": "git", "Postman": "postman",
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
# açık temada orijinal marka renkleri; beyazda kaybolanlar koyulaştırıldı
ICON_COLOR_LIGHT = {"PHP": "#777BB4", "C#": "#68217A", "CSS": "#663399", "TypeScript": "#3178C6",
                    "Rust": "#1F2328", "Next.js": "#000000", "Tauri": "#D99A00", "Flutter": "#02569B",
                    "React": "#087EA4", "Pawn": "#A0743C", "MySQL": "#4479A1", "Bootstrap": "#7952B3",
                    "SQL Server": "#CC2927", ".NET / WinForms": "#512BD4", "Tailwind CSS": "#0891B2",
                    "Dart": "#0175C2", "JavaScript": "#E2C400"}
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


def chip(x, y, label, size=20, h=44):
    """Logolu chip. (svg, genişlik) döner."""
    if THEME == "light":
        c = ICON_COLOR_LIGHT.get(label, COLORS.get(label, MUTED))
    else:
        c = ICON_COLOR.get(label, COLORS.get(label, MUTED))
    body = icon_body(label)
    isz = round(h * 0.52)
    if body:
        mark = (f'<svg x="{x+13}" y="{y+(h-isz)/2:.1f}" width="{isz}" height="{isz}" viewBox="0 0 24 24">'
                f'<g fill="{c}">{body}</g></svg>')
        tx = x + 13 + isz + 10
    else:
        mark = f'<circle cx="{x+18}" cy="{y+h/2}" r="6" fill="{c}"/>'
        tx = x + 32
    w = (tx - x) + w_sans(label, size) + 16
    svg = (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="11" fill="{CHIP}" stroke="{LINE}"/>' + mark +
           f'<text x="{tx}" y="{y+h/2+size*0.35:.1f}" class="s" font-size="{size}" fill="{TEXT}">{esc(label)}</text>')
    return svg, w


BAR = 54  # pencere başlık çubuğu yüksekliği


def window_bar(w, filename):
    return (f'<rect width="{w}" height="{BAR}" fill="{PANEL}"/><path d="M0 {BAR}.5H{w}" stroke="{LINE}"/>'
            f'<circle cx="30" cy="{BAR/2}" r="7" fill="#FF5F57"/><circle cx="54" cy="{BAR/2}" r="7" fill="#FEBC2E"/>'
            f'<circle cx="78" cy="{BAR/2}" r="7" fill="#28C840"/>'
            f'<text x="{w/2}" y="{BAR/2+6}" text-anchor="middle" class="m" font-size="17" fill="{MUTED}">{esc(filename)}</text>')


# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 370
    chips = ["Kayseri, Türkiye", "Software Eng. @ Kayseri Univ.", "ex-Jotform intern"]
    cx, chip_svg = 64, ""
    for c in chips:
        w = 30 + w_mono(c, 15)
        chip_svg += (f'<rect x="{cx}" y="266" width="{w:.0f}" height="38" rx="19" fill="none" stroke="{OUTLINE}"/>'
                     f'<text x="{cx+15}" y="290" class="m" font-size="15" fill="{MUTED}">{esc(c)}</text>')
        cx += w + 10

    kw, st, fn, cm, tx = ACCENT, MINT, SKY, DIM, CODE
    code = [
        [("fn ", kw), ("main", fn), ("() {", tx)],
        [("    let ", kw), ("me = Dev::", tx), ("new", fn), ("(", tx), ('"ethem"', st), (");", tx)],
        [("    me.", tx), ("web", fn), ("([", tx), ('"laravel"', st), (", ", tx), ('"react"', st), ("]);", tx)],
        [("    me.", tx), ("native", fn), ("(", tx), ('"rust + tauri"', st), (");", tx)],
        [("    me.", tx), ("ship", fn), ("(); ", tx), ("// since 2017", cm)],
        [("}", tx)],
    ]
    wx, wy, ww, wh = 748, 44, 412, 282
    lines = ""
    step = 30
    for i, parts in enumerate(code):
        y = wy + 84 + i * step
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts)
        lines += (f'<text x="{wx+20}" y="{y}" class="m" font-size="14" fill="{DIM}">{i+1}</text>'
                  f'<text x="{wx+44}" y="{y}" class="m" font-size="16.5" xml:space="preserve">{spans}</text>')
    last_y = wy + 84 + 5 * step
    editor = (f'<g class="rise d2"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
              f'<circle cx="{wx+24}" cy="{wy+24}" r="6" fill="#FF5F57"/><circle cx="{wx+44}" cy="{wy+24}" r="6" fill="#FEBC2E"/>'
              f'<circle cx="{wx+64}" cy="{wy+24}" r="6" fill="#28C840"/>'
              f'<text x="{wx+ww-22}" y="{wy+29}" text-anchor="end" class="m" font-size="15" fill="{DIM}">main.rs</text>'
              f'<path d="M{wx} {wy+47.5}H{wx+ww}" stroke="{LINE}"/>{lines}'
              f'<rect class="cur" x="{wx+60}" y="{last_y-15}" width="10" height="19" fill="{ACCENT}"/></g>')

    body = f"""<rect width="6" height="{H}" fill="{ACCENT}"/>
<g class="rise">
<text x="64" y="94" class="m" font-size="18" letter-spacing="3" fill="{ACCENT}">FULL-STACK DEVELOPER</text>
<text x="61" y="176" class="s" font-size="68" font-weight="700" fill="{TEXT}">Ethem Demirkaya</text>
</g>
<g class="rise d1">
<text x="64" y="226" class="s" font-size="26" fill="{SUB}">Laravel &amp; React on the web <tspan fill="{DIM}">·</tspan> Rust on the desktop</text>
{chip_svg}
</g>
{editor}"""
    save("header.svg", frame(W, H, body, "Ethem Demirkaya — Full-stack developer",
                             "Laravel and React on the web, Rust on the desktop. Kayseri, Türkiye.", glow=True))


# ---------------------------------------------------------------- section titles
def section(num, title, note, fname):
    W, H = 1200, 88
    tw = w_sans(title, 34)
    body = (f'<text x="34" y="55" class="m" font-size="20" fill="{ACCENT}">{num}</text>'
            f'<text x="84" y="57" class="s" font-size="34" font-weight="600" fill="{TEXT}">{esc(title)}</text>'
            f'<path d="M{84+tw+28:.0f} 45.5H{W-56-w_mono(note,18):.0f}" stroke="{LINE}"/>'
            f'<text x="{W-34}" y="51" text-anchor="end" class="m" font-size="18" fill="{DIM}">{esc(note)}</text>')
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
        ("infra", ["Docker", "Cloudflare", "Git", "Postman"], ""),
    ]),
]


def stack():
    W = 1200
    y = BAR + 50
    body = ""
    for gi, (group, rows) in enumerate(STACK):
        if gi:
            body += f'<path d="M40 {y-14}.5H{W-40}" stroke="{LINE}" stroke-dasharray="4 6"/>'
            y += 28
        body += f'<text x="40" y="{y}" class="m" font-size="16" letter-spacing="3" fill="{ACCENT}">{esc(group)}</text>'
        y += 22
        for label, items, note in rows:
            body += f'<text x="40" y="{y+28}" class="m" font-size="18" fill="{MUTED}">{label}</text>'
            x = 172
            for it in items:
                s, w = chip(x, y, it)
                body += s
                x += w + 12
            if note:
                body += f'<text x="{x+12}" y="{y+28}" class="m" font-size="17" fill="{DIM}">{esc(note)}</text>'
            y += 56
        y += 22
    H = y + 6
    body = window_bar(W, "~/stack.toml") + body
    flat = ", ".join(i for _, rows in STACK for _, items, _ in rows for i in items)
    save("stack.svg", frame(W, H, body, "Tech stack", flat))


# ---------------------------------------------------------------- buttons
BUTTONS = [("website", "ethemdemirkaya.com.tr"), ("linkedin", "in/ethem-demirkaya"),
           ("email", "send a message"), ("coffee", "buy me a coffee")]
BUTTON_ICON = {"linkedin": ("linkedin", "#3B8FE0", "#0A66C2"), "email": ("gmail", "#EA4335", "#EA4335"),
               "coffee": ("buymeacoffee", "#FFDD00", "#C99A00")}


def button(key, label):
    W, H = 280, 80
    isz, ix, iy = 30, 20, 25
    if key in BUTTON_ICON:
        slug, col_dark, col_light = BUTTON_ICON[key]
        col = col_light if THEME == "light" else col_dark
        raw = open(os.path.join(ICON_DIR, slug + ".svg"), encoding="utf-8").read()
        inner = f'<g fill="{col}">{raw[raw.index("</title>") + 8: raw.rindex("</svg>")]}</g>'
    else:  # website: küre
        inner = (f'<g fill="none" stroke="{ACCENT}" stroke-width="1.8"><circle cx="12" cy="12" r="10"/>'
                 f'<ellipse cx="12" cy="12" rx="4.3" ry="10"/><path d="M2 12h20M3.6 7h16.8M3.6 17h16.8"/></g>')
    icon = f'<svg x="{ix}" y="{iy}" width="{isz}" height="{isz}" viewBox="0 0 24 24">{inner}</svg>'
    tx = ix + isz + 14
    body = (icon +
            f'<text x="{tx}" y="34" class="m" font-size="13" letter-spacing="2" fill="{ACCENT}">{key.upper()}</text>'
            f'<text x="{tx}" y="58" class="s" font-size="18" fill="{TEXT}">{esc(label)}</text>')
    save(f"btn-{key}.svg", frame(W, H, body, f"{key}: {label}"))


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 104
    body = (f'<rect y="{H-5}" width="{W}" height="5" fill="{ACCENT}"/>'
            f'<text x="40" y="58" class="m" font-size="20" fill="{MUTED}"><tspan fill="{ACCENT}">ethem@kayseri</tspan>'
            f'<tspan fill="{DIM}"> ~ $ </tspan>exit 0</text>'
            f'<rect class="cur" x="{40+w_mono("ethem@kayseri ~ $ exit 0 ", 20):.0f}" y="40" width="11" height="22" fill="{ACCENT}"/>'
            f'<text x="{W-40}" y="58" text-anchor="end" class="s" font-size="20" fill="{DIM}">thanks for stopping by</text>')
    save("footer.svg", frame(W, H, body, "Thanks for stopping by"))


def build_all():
    header()
    section("01", "About", "whoami", "sec-about.svg")
    section("02", "Stack", "what I build with", "sec-stack.svg")
    section("03", "Activity", "streak & contributions", "sec-activity.svg")
    stack()
    for b in BUTTONS:
        button(*b)
    footer()


if __name__ == "__main__":
    for t in THEMES:
        set_theme(t)
        build_all()
