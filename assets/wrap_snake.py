"""
snk'nin ürettiği yılan SVG'sini README'nin koyu kart tasarımına yerleştirir.

  python wrap_snake.py <snk-ciktisi.svg> <cikti.svg> [--recolor]

--recolor: snk'yi özel renklerle çalıştıramadığında (örn. lokal önizleme)
           yeşil paleti turuncu palete çevirir. Workflow'da gerekmez.
"""
import re
import sys

BG, PANEL, LINE = "#0B0E14", "#11151C", "#1F2630"
MUTED, DIM, ACCENT = "#8B949E", "#5C6773", "#FF7A1A"
MONO = "'JetBrains Mono',SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace"

# boş hücre -> en yoğun gün (turuncu tonlar), yılan açık renk
PALETTE = {"--ce": "#161B22", "--c0": "#161B22", "--c1": "#3A2414", "--c2": "#6B3512",
           "--c3": "#B5530F", "--c4": "#FF7A1A", "--cs": "#E6EDF3", "--cb": "#0B0E14"}


def main():
    src, dst = sys.argv[1], sys.argv[2]
    raw = open(src, encoding="utf-8").read()
    raw = raw[raw.index("<svg"):]

    if "--recolor" in sys.argv:
        for var, col in PALETTE.items():
            raw = re.sub(rf"{var}:[^;}}]+", f"{var}:{col}", raw, count=1)

    vb = re.search(r'viewBox="([^"]+)"', raw).group(1)
    vx, vy, vw, vh = (float(v) for v in vb.split())

    W = 1200
    pad = 40
    inner_w = W - pad * 2
    inner_h = vh * inner_w / vw
    top = 54 + 18
    H = round(top + inner_h + 10)

    # kök <svg> etiketini konumlanmış iç içe svg'ye çevir
    open_tag = raw[:raw.index(">") + 1]
    new_tag = re.sub(r'\s(width|height|xmlns)="[^"]*"', "", open_tag)
    new_tag = new_tag.replace("<svg", f'<svg x="{pad}" y="{top}" width="{inner_w}" height="{inner_h:.0f}"', 1)
    inner = new_tag + raw[len(open_tag):]

    legend = ""
    lx = W - pad - 5 * 22 - 52
    legend += f'<text x="{lx - 10}" y="33" text-anchor="end" font-family="{MONO}" font-size="16" fill="{DIM}">less</text>'
    for i, c in enumerate(["#161B22", "#3A2414", "#6B3512", "#B5530F", "#FF7A1A"]):
        legend += f'<rect x="{lx + i * 22}" y="18" width="17" height="17" rx="3" fill="{c}"/>'
    legend += f'<text x="{lx + 5 * 22 + 6}" y="33" font-family="{MONO}" font-size="16" fill="{DIM}">more</text>'

    out = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Contribution graph eaten by a snake">
<title>Contribution graph eaten by a snake</title>
<defs><clipPath id="wclip"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>
<g clip-path="url(#wclip)">
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect width="{W}" height="54" fill="{PANEL}"/><path d="M0 54.5H{W}" stroke="{LINE}"/>
<circle cx="30" cy="27" r="7" fill="#FF5F57"/><circle cx="54" cy="27" r="7" fill="#FEBC2E"/><circle cx="78" cy="27" r="7" fill="#28C840"/>
<text x="104" y="33" font-family="{MONO}" font-size="17" fill="{MUTED}">~/snake.rs <tspan fill="{DIM}">— eating a year of commits</tspan></text>
{legend}
{inner}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{LINE}"/>
</svg>
"""
    open(dst, "w", encoding="utf-8").write(out)
    print("wrote", dst)


if __name__ == "__main__":
    main()
