"""SEMTA illustrations, generated as small SVG files (no photos, no third-party art).

Each motif is drawn in a 200x200 box with a stroke colour `s` and an accent `a`;
`scene()` places a motif on a branded background (navy or light) with hills,
signal rings and the orange wave used across the site.
"""
import os

NAVY, NAVY2, ORANGE, BLUE = "#292f3f", "#1d2230", "#f35e19", "#186dbf"


def _sw(s, w=6):
    return f'fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'


# ------------------------------------------------------------------ motifs (200x200)
def m_water(s, a):
    return (f'<path d="M50 112q25-12 50 0t50 0v44a14 14 0 0 1-14 14H64a14 14 0 0 1-14-14z" fill="{a}" opacity=".55"/>'
            f'<rect x="50" y="42" width="100" height="128" rx="14" {_sw(s)}/>'
            f'<rect x="86" y="22" width="28" height="20" rx="5" {_sw(s)}/>'
            f'<path d="M132 18a14 14 0 0 1 14 14M132 4a28 28 0 0 1 28 28" {_sw(a, 5)}/>'
            f'<path d="M70 70h20M70 88h12" {_sw(s, 5)}/>')


def m_livestock(s, a):
    return (f'<path d="M0 178q50-42 100-12t100-14v48H0z" fill="{a}" opacity=".45"/>'
            f'<path d="M100 24c-23 0-40 17-40 40 0 29 40 66 40 66s40-37 40-66c0-23-17-40-40-40z" {_sw(s)}/>'
            f'<circle cx="100" cy="64" r="13" {_sw(s)}/>'
            f'<path d="M14 166q36-30 70-22" {_sw(a, 5)} stroke-dasharray="2 12"/>'
            f'<path d="M150 40a20 20 0 0 1 20 20M150 22a38 38 0 0 1 38 38" {_sw(a, 5)}/>')


def m_weather(s, a):
    rays = "".join(f'<path d="M{70+38*c:.0f} {64+38*d:.0f}L{70+48*c:.0f} {64+48*d:.0f}" {_sw(a, 5)}/>'
                   for c, d in [(1, 0), (-1, 0), (0, -1), (.7, -.7), (-.7, -.7), (-.7, .7)])
    return (f'<circle cx="70" cy="64" r="26" fill="{a}" opacity=".9"/>{rays}'
            f'<path d="M78 142h74a24 24 0 0 0 2-48 34 34 0 0 0-64-6 28 28 0 0 0-12 54z" fill="{NAVY}" fill-opacity=".15" {_sw(s)}/>'
            f'<path d="M92 160l-6 16M118 160l-6 16M144 160l-6 16" {_sw(s, 5)}/>')


def m_soil(s, a):
    return (f'<rect x="10" y="122" width="180" height="70" rx="8" fill="{a}" opacity=".45"/>'
            f'<path d="M20 146h40M80 146h30M130 146h50M30 170h60M110 170h60" {_sw(s, 4)} opacity=".7"/>'
            f'<path d="M84 122V68" {_sw(s)}/>'
            f'<path d="M84 92c-26 0-38-15-38-36 22 0 38 12 38 36zM84 80c22 0 36-12 36-34-22 0-36 12-36 34z" {_sw(s)}/>'
            f'<rect x="142" y="62" width="28" height="24" rx="5" {_sw(s)}/><path d="M156 86v86" {_sw(s)}/>'
            f'<path d="M168 44a14 14 0 0 1 14 14M168 28a30 30 0 0 1 30 30" {_sw(a, 5)}/>')


def m_coffee(s, a):
    berries = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{a}"/>' for x, y in
                      [(96, 112), (114, 100), (110, 122), (128, 114), (92, 132)])
    return (f'<path d="M26 182C70 142 118 96 176 22" {_sw(s)}/>'
            f'<path d="M64 146c-30-6-44-26-40-48 26 4 40 22 40 48zM104 104c-2-30 12-48 36-52 2 26-12 44-36 52zM142 64c26 8 38 28 32 50-24-6-36-26-32-50z" {_sw(s)}/>'
            f'{berries}')


def m_lake(s, a):
    return (f'<path d="M10 122q22-14 45 0t45 0 45 0 45 0M10 150q22-14 45 0t45 0 45 0 45 0M10 178q22-14 45 0t45 0 45 0 45 0" {_sw(s, 5)}/>'
            f'<path d="M80 112l20-50 20 50z" fill="{a}"/><path d="M100 62V26" {_sw(s)}/>'
            f'<path d="M112 26a12 12 0 0 1 12 12M112 12a26 26 0 0 1 26 26" {_sw(a, 5)}/>'
            f'<circle cx="100" cy="22" r="6" fill="{s}"/>')


def m_gateway(s, a):
    return (f'<path d="M14 72l40-12 8 50-40 12z" fill="{a}" opacity=".5" {_sw(s, 4)}/>'
            f'<path d="M24 86l30-9M28 100l30-9M38 66l8 49" {_sw(s, 3)}/>'
            f'<rect x="76" y="78" width="88" height="100" rx="12" {_sw(s)}/>'
            f'<path d="M144 78V30" {_sw(s)}/><circle cx="144" cy="26" r="6" fill="{s}"/>'
            f'<path d="M158 18a16 16 0 0 1 16 16M158 2a32 32 0 0 1 32 32" {_sw(a, 5)}/>'
            f'<circle cx="98" cy="102" r="6" fill="{a}"/><circle cx="118" cy="102" r="6" fill="{s}"/>'
            f'<path d="M94 140h52M94 156h34" {_sw(s, 5)}/>')


def m_training(s, a):
    return (f'<rect x="34" y="44" width="132" height="90" rx="8" {_sw(s)}/>'
            f'<path d="M14 152h172l-12 16H26z" fill="{a}" opacity=".6" {_sw(s, 5)}/>'
            f'<path d="M80 74l-16 15 16 15M120 74l16 15-16 15" {_sw(a, 6)}/><path d="M106 68l-12 44" {_sw(s, 5)}/>')


def m_chart(s, a):
    return (f'<path d="M24 20v156h160" {_sw(s)}/>'
            f'<rect x="46" y="110" width="22" height="58" rx="4" fill="{a}" opacity=".55"/>'
            f'<rect x="84" y="84" width="22" height="84" rx="4" fill="{a}" opacity=".75"/>'
            f'<rect x="122" y="60" width="22" height="108" rx="4" fill="{a}"/>'
            f'<path d="M44 96l38-26 38 12 50-52" {_sw(s)}/><circle cx="170" cy="30" r="7" fill="{s}"/>')


def m_solar(s, a):
    return (f'<circle cx="150" cy="44" r="22" fill="{a}"/>'
            f'<path d="M20 160l30-80h110l-30 80z" {_sw(s)}/>'
            f'<path d="M38 120h108M60 80l-20 80M96 80l-20 80M132 80l-20 80" {_sw(s, 4)}/>'
            f'<path d="M86 160v26M60 186h52" {_sw(s)}/>')


def m_coldchain(s, a):
    return (f'<rect x="20" y="70" width="110" height="80" rx="8" {_sw(s)}/>'
            f'<path d="M130 92h30l22 24v34h-52" {_sw(s)}/>'
            f'<circle cx="54" cy="162" r="14" fill="{a}"/><circle cx="156" cy="162" r="14" fill="{a}"/>'
            f'<path d="M75 88v40M58 98l34 20M92 98l-34 20" {_sw(s, 5)}/>'
            f'<path d="M150 40a16 16 0 0 1 16 16M150 22a34 34 0 0 1 34 34" {_sw(a, 5)}/>')


def m_people(s, a):
    out = ""
    for x, y, r, c in [(60, 70, 20, s), (140, 70, 20, s), (100, 58, 24, a)]:
        out += f'<circle cx="{x}" cy="{y}" r="{r}" {_sw(c)}/>'
    return (out + f'<path d="M24 160c0-26 16-44 36-44s36 18 36 44M104 160c0-26 16-44 36-44s36 18 36 44" {_sw(s)}/>'
            f'<path d="M60 176c0-32 18-56 40-56s40 24 40 56" fill="{a}" opacity=".5" {_sw(a)}/>')


def m_network(s, a):
    nodes = [(100, 100), (36, 40), (164, 40), (36, 160), (164, 160), (100, 22)]
    lines = "".join(f'<path d="M100 100L{x} {y}" {_sw(s, 4)}/>' for x, y in nodes[1:])
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{18 if i == 0 else 11}" fill="{a if i == 0 else s}"/>'
                   for i, (x, y) in enumerate(nodes))
    return lines + dots


def m_shield(s, a):
    return (f'<path d="M100 20l66 24v50c0 40-28 72-66 86-38-14-66-46-66-86V44z" fill="{a}" opacity=".35" {_sw(s)}/>'
            f'<path d="M70 102l22 22 40-44" {_sw(s, 8)}/>')


def m_rocket(s, a):
    return (f'<path d="M20 180l40-40 30 10 40-60 50 10" {_sw(a, 6)}/>'
            f'<path d="M120 26c26-8 46-6 54-4 2 8 4 28-4 54l-40 34-44-44z" {_sw(s)}/>'
            f'<circle cx="146" cy="56" r="10" {_sw(s, 5)}/>'
            f'<path d="M86 66l-26 4-16 22 26 2M134 110l-4 26-22 16-2-26" {_sw(s, 5)}/>'
            f'<path d="M80 122c-14 6-20 28-20 28s22-6 28-20" fill="{a}"/>')


def m_certificate(s, a):
    return (f'<rect x="20" y="30" width="160" height="116" rx="8" {_sw(s)}/>'
            f'<path d="M46 66h108M46 88h80M46 110h60" {_sw(s, 5)}/>'
            f'<circle cx="146" cy="130" r="24" fill="{a}"/><path d="M134 150l-6 34 18-10 18 10-6-34" fill="{a}"/>'
            f'<path d="M136 130l7 7 13-14" {_sw("#fff", 5)}/>')


MOTIFS = {k[2:]: v for k, v in globals().items() if k.startswith("m_")}


# ------------------------------------------------------------------ backgrounds
def _rings_group(cx, cy, color, n=5, step=34, w=3, op=.35):
    return "".join(f'<circle cx="{cx}" cy="{cy}" r="{step*(i+1)}" fill="none" stroke="{color}" stroke-width="{w}" opacity="{op*(1-i/n):.2f}"/>'
                   for i in range(n))


def scene(motif, color=ORANGE, w=640, h=360, theme="dark", uid="s", x=.62):
    """A branded illustration: gradient, hills, rings, motif."""
    dark = theme == "dark"
    bg1, bg2 = (NAVY, NAVY2) if dark else ("#fbfcfd", "#eef1f5")
    stroke = "#ffffff" if dark else NAVY
    size = min(w, h) * .62
    mx, my = w * x - size / 2, h * .46 - size / 2
    hill1 = "#323a4e" if dark else "#e3e8ee"
    hill2 = "#3a4359" if dark else "#d7dee6"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs><linearGradient id="{uid}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>
<radialGradient id="{uid}r" cx=".7" cy=".35" r=".6"><stop offset="0" stop-color="{color}" stop-opacity=".28"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
<rect width="{w}" height="{h}" fill="url(#{uid}g)"/><rect width="{w}" height="{h}" fill="url(#{uid}r)"/>
{_rings_group(w*.12, h*.2, color, 5, min(w, h)*.11, 2.5, .45)}
<path d="M0 {h*.78:.0f}Q{w*.25:.0f} {h*.62:.0f} {w*.5:.0f} {h*.74:.0f}T{w} {h*.68:.0f}V{h}H0z" fill="{hill1}"/>
<path d="M0 {h*.88:.0f}Q{w*.3:.0f} {h*.76:.0f} {w*.62:.0f} {h*.86:.0f}T{w} {h*.82:.0f}V{h}H0z" fill="{hill2}"/>
<path d="M0 {h*.95:.0f}C{w*.3:.0f} {h*.9:.0f} {w*.6:.0f} {h*1.02:.0f} {w} {h*.92:.0f}V{h}H0z" fill="{ORANGE}"/>
<g transform="translate({mx:.1f} {my:.1f}) scale({size/200:.3f})">{MOTIFS[motif](stroke, color)}</g>
</svg>
"""


def rings(color):
    """Decorative ring cluster for solution cards (inline)."""
    return (f'<svg class="rings" viewBox="0 0 200 200" aria-hidden="true">'
            f'{_rings_group(40, 100, color, 6, 26, 3, .9)}</svg>')


# ------------------------------------------------------------------ devices & diagrams
def board(label, pcb="#1f6f4a", chip="#20242e", antenna=True, extra="sensor", inner=False):
    pins = "".join(f'<rect x="{62+i*14}" y="34" width="8" height="12" rx="1.5" fill="#d9b44a"/>' for i in range(18))
    pins += "".join(f'<rect x="{62+i*14}" y="254" width="8" height="12" rx="1.5" fill="#d9b44a"/>' for i in range(18))
    holes = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#f3f4f6" stroke="#c9a640" stroke-width="3"/>'
                    for x, y in [(44, 52), (356, 52), (44, 248), (356, 248)])
    ant = ('<path d="M300 90h40v-22h-22v-16h40" fill="none" stroke="#d9b44a" stroke-width="5"/>'
           '<rect x="286" y="80" width="22" height="22" rx="3" fill="#c0c4cc"/>') if antenna else ""
    extras = {
        "sensor": '<rect x="250" y="160" width="60" height="44" rx="6" fill="#e7e9ee"/><circle cx="280" cy="182" r="12" fill="#9aa1ad"/>',
        "relay": '<rect x="236" y="150" width="88" height="60" rx="6" fill="#1d4f9a"/><path d="M252 168h56M252 186h40" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',
        "hat": '<rect x="70" y="60" width="260" height="22" rx="4" fill="#20242e"/>',
        "lora": '<rect x="244" y="150" width="70" height="56" rx="6" fill="#c0c4cc"/><path d="M256 170h46M256 186h30" stroke="#6b7280" stroke-width="5" stroke-linecap="round"/>',
    }[extra]
    body = f"""<rect x="24" y="30" width="352" height="240" rx="18" fill="{pcb}"/>
<rect x="24" y="30" width="352" height="240" rx="18" fill="none" stroke="#000" stroke-opacity=".15" stroke-width="4"/>
{holes}{pins}
<path d="M90 120h60M90 140h40v40h70M170 120v-30h80M110 200h120" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="4"/>
<rect x="140" y="100" width="76" height="76" rx="6" fill="{chip}"/>
<rect x="150" y="110" width="56" height="56" rx="4" fill="none" stroke="#fff" stroke-opacity=".15" stroke-width="3"/>
<rect x="60" y="96" width="44" height="30" rx="4" fill="#c0c4cc"/>
<circle cx="78" cy="214" r="9" fill="{ORANGE}"/><circle cx="104" cy="214" r="9" fill="#4ade80"/>
{ant}{extras}
<text x="200" y="232" text-anchor="middle" font-family="Segoe UI, Roboto, Arial, sans-serif" font-size="24" font-weight="700" fill="#fff" fill-opacity=".9">{label}</text>"""
    if inner:
        return body
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="400" height="300">\n{body}\n</svg>\n'



def e2e():
    def node(x, y, title, motif, color):
        return (f'<g transform="translate({x} {y})"><rect x="-86" y="-86" width="172" height="172" rx="34" '
                f'transform="rotate(45)" fill="{color}" opacity=".18"/>'
                f'<g transform="translate(-42 -52) scale(.42)">{MOTIFS[motif](NAVY, ORANGE)}</g>'
                f'<text y="70" text-anchor="middle" font-family="Segoe UI, Roboto, Arial, sans-serif" font-size="22" font-weight="700" fill="{NAVY}">{title}</text></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 560" width="560" height="560">
<circle cx="280" cy="280" r="150" fill="none" stroke="{ORANGE}" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>
{node(280, 108, "Gateway", "gateway", ORANGE)}
{node(108, 280, "Sensors", "soil", ORANGE)}
{node(452, 280, "Cloud", "chart", ORANGE)}
{node(280, 452, "Apps", "training", ORANGE)}
<rect x="190" y="230" width="180" height="100" rx="50" fill="{ORANGE}"/>
<text x="280" y="270" text-anchor="middle" font-family="Segoe UI, Roboto, Arial, sans-serif" font-size="18" font-weight="600" fill="#fff">TECHNOLOGY</text>
<text x="280" y="296" text-anchor="middle" font-family="Segoe UI, Roboto, Arial, sans-serif" font-size="18" font-weight="600" fill="#fff">ECOSYSTEM</text>
</svg>
"""


def dashboard():
    bars = "".join(f'<rect x="{352+i*30}" y="{300-hgt}" width="18" height="{hgt}" rx="3" fill="{ORANGE}" opacity="{.5+i*.07:.2f}"/>'
                   for i, hgt in enumerate([60, 90, 70, 120, 100, 140, 115]))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">
<rect width="800" height="500" rx="18" fill="#eef1f5"/>
<rect x="30" y="30" width="740" height="440" rx="14" fill="#fff" stroke="#dfe3e8" stroke-width="2"/>
<path d="M30 44a14 14 0 0 1 14-14h712a14 14 0 0 1 14 14v26H30z" fill="{NAVY}"/>
<circle cx="56" cy="50" r="6" fill="{ORANGE}"/><circle cx="76" cy="50" r="6" fill="#f8b48f"/><circle cx="96" cy="50" r="6" fill="#fff" opacity=".6"/>
<rect x="30" y="70" width="150" height="400" fill="#f6f7f9"/>
<rect x="50" y="96" width="110" height="14" rx="7" fill="{ORANGE}"/>
{"".join(f'<rect x="50" y="{130+i*30}" width="{90-i*8}" height="12" rx="6" fill="#c9cfd6"/>' for i in range(6))}
{"".join(f'<g><rect x="{204+i*188}" y="96" width="170" height="84" rx="10" fill="#fff" stroke="#e4e7eb" stroke-width="2"/><rect x="{220+i*188}" y="114" width="70" height="10" rx="5" fill="#c9cfd6"/><text x="{220+i*188}" y="160" font-family="Segoe UI, Roboto, Arial, sans-serif" font-size="26" font-weight="700" fill="{NAVY}">{v}</text></g>' for i, v in enumerate(["24.6°C", "38%", "12 nodes"]))}
<rect x="204" y="200" width="300" height="250" rx="10" fill="#fff" stroke="#e4e7eb" stroke-width="2"/>
<path d="M224 400l40-46 40 20 40-60 40 26 40-70 40 30" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M224 400l40-46 40 20 40-60 40 26 40-70 40 30V430H224z" fill="{BLUE}" opacity=".1"/>
<rect x="330" y="200" width="0" height="0"/>
<rect x="520" y="200" width="226" height="250" rx="10" fill="#fff" stroke="#e4e7eb" stroke-width="2"/>
<g transform="translate(-160 130)">{bars}</g>
</svg>
"""


def kit():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">
<rect width="800" height="500" rx="18" fill="#f3f5f8"/>
<rect x="60" y="300" width="680" height="150" rx="16" fill="#e3e8ee"/>
<g transform="translate(70 70) scale(1.25)">{m_solar(NAVY, ORANGE)}</g>
<g transform="translate(320 60)"><rect width="160" height="200" rx="18" fill="#fff" stroke="{NAVY}" stroke-width="6"/>
<path d="M128 0V-46" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/><circle cx="128" cy="-50" r="8" fill="{NAVY}"/>
<circle cx="40" cy="40" r="9" fill="{ORANGE}"/><circle cx="66" cy="40" r="9" fill="#4ade80"/>
<text x="80" y="120" text-anchor="middle" font-family="Segoe UI, Roboto, Arial, sans-serif" font-size="22" font-weight="700" fill="{NAVY}">SemtaGate</text></g>
<g transform="translate(520 120) scale(.55)">{board("SemtaDev", pcb="#1d4f9a", extra="lora", inner=True)}</g>
<g transform="translate(110 330)">{"".join(f'<rect x="{i*120}" y="0" width="90" height="70" rx="10" fill="#fff" stroke="{NAVY}" stroke-width="4"/><circle cx="{45+i*120}" cy="35" r="16" fill="{c}"/>' for i, c in enumerate([ORANGE, BLUE, "#4ade80", "#f8b48f", NAVY]))}</g>
</svg>
"""


def logo(fill_text="#186DBF"):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="195" height="48" viewBox="0 0 195 48" role="img" aria-label="SEMTA">
<text x="2" y="38" font-family="Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif" font-size="36" font-weight="700" letter-spacing="1" fill="{fill_text}">SEMTA</text>
<rect x="2" y="42" width="44" height="3" rx="1.5" fill="#F35E19"/>
<circle cx="134" cy="25" r="2.4" fill="#F35E19"/>
<path d="M139.5 19.5a8 8 0 0 1 0 11M144.5 14.5a15 15 0 0 1 0 21M149.5 9.5a22 22 0 0 1 0 31" fill="none" stroke="#F35E19" stroke-width="3.2" stroke-linecap="round"/>
</svg>
"""


def og():
    base = scene("gateway", ORANGE, 1200, 630, "dark", "og", x=.76)
    text = (f'<g font-family="Segoe UI, Roboto, Arial, sans-serif"><text x="80" y="250" font-size="96" font-weight="800" fill="#fff">SEMTA</text>'
            f'<text x="80" y="320" font-size="38" fill="#f48652">IoT, training &amp; digital farming</text>'
            f'<text x="80" y="370" font-size="38" fill="#fff">made in Uganda</text></g>')
    return base.replace("</svg>", text + "</svg>")


# ------------------------------------------------------------------ write everything
PAGE_ART = {
    # name: (motif, color, w, h, theme)
    "slide-platform": ("gateway", ORANGE, 800, 500, "light"),
    "slide-training": ("training", BLUE, 800, 500, "light"),
    "slide-farming": ("coffee", "#2f9e5b", 800, 500, "light"),
    "platform-hero": ("network", ORANGE, 800, 500, "light"),
    "capacity-hero": ("chart", BLUE, 800, 500, "light"),
    "research-hero": ("soil", "#2f9e5b", 800, 500, "light"),
    "about-hero": ("network", ORANGE, 800, 500, "light"),
    "gateway": ("gateway", ORANGE, 800, 600, "light"),
    "semtalab": ("training", ORANGE, 800, 600, "light"),
    "solution-lab": ("network", BLUE, 800, 600, "light"),
    "hackathon": ("people", ORANGE, 800, 600, "light"),
    "accelerate": ("rocket", ORANGE, 800, 600, "light"),
    "certificate": ("certificate", ORANGE, 800, 600, "light"),
    "farmers": ("coffee", "#2f9e5b", 800, 600, "light"),
    "partners": ("people", BLUE, 800, 600, "light"),
}

BOARDS = {
    "semtadev": dict(label="SemtaDev", pcb="#1d4f9a", extra="lora"),
    "semtaact": dict(label="SemtaAct", pcb="#b8461a", extra="relay"),
    "semtahat": dict(label="SemtaHat", pcb="#1f6f4a", extra="hat"),
    "semtasense": dict(label="SemtaSense", pcb="#2d3446", extra="sensor"),
}


def _dedupe(svg):
    """Drop fill="none" from tags that also set a real fill (motifs combine both)."""
    import re
    return re.sub(r"<[^<>]+>", lambda m: m.group(0).replace(' fill="none"', "", 1)
                  if m.group(0).count(" fill=") > 1 else m.group(0), svg)


def write_all(out, data):
    def w(rel, svg):
        svg = _dedupe(svg)
        p = os.path.join(out, "img", rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8", newline="\n").write(svg)

    for name, (motif, color, wd, ht, theme) in PAGE_ART.items():
        if motif in MOTIFS:
            w(f"art/{name}.svg", scene(motif, color, wd, ht, theme, name.replace("-", "")))
    w("art/e2e.svg", e2e())
    w("art/dashboard.svg", dashboard())
    w("art/kit.svg", kit())
    w("logo.svg", logo())
    w("logo-white.svg", logo("#ffffff"))
    w("og.svg", og())
    for slug, kw in BOARDS.items():
        w(f"boards/{slug}.svg", board(**kw))
    for coll, items in data.items():
        if coll == "boards":
            continue
        for it in items:
            w(f"covers/{coll}-{it['slug']}.svg",
              scene(it.get("motif", "network"), it.get("color", ORANGE), 640, 360, "dark", it["slug"][:8].replace("-", "")))
