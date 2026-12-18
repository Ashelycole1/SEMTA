"""Build the SEMTA static site from src/ into public/ (the folder Vercel serves).

    python tools/build.py

Pages are HTML fragments with a small front-matter header:

    ---
    title: Page title
    description: One sentence for search engines.
    nav: platform
    ---
    <section>...</section>

Inside any fragment you can use:
    {{icon:name}}            inline SVG icon (see ICONS)
    {{site:key}}             a value from SITE below
    {{list:articles:3}}      cards for the newest N articles (omit N for all)
    {{list:cases}}           use-case cards
    {{list:solutions}}       solution cards
    {{list:boards}}          development-board cards
    {{curve}}                the orange wave under a navy hero
"""
import hashlib, html, json, os, re, shutil, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art  # noqa: E402  (generated illustrations)

# ---------------------------------------------------------------- site settings
# Change contact details here; every page picks them up on the next build.
SITE = {
    "name": "SEMTA",
    "url": "https://semtaapp.vercel.app",
    "tagline": "Affordable IoT, training and digital farming solutions made in Uganda.",
    "email": "info@semta.ug",
    "phone": "+256 700 000 000",
    "phone_link": "+256700000000",
    "whatsapp": "256700000000",
    "address": ["SEMTA", "Kampala", "Uganda"],
    "hours": "Monday – Friday, 8:00 – 17:00 (EAT)",
    "map_query": "Kampala, Uganda",
    "year": str(date.today().year),
    # Add profile URLs to show icons in the footer, e.g. "x": "https://x.com/yourhandle"
    "socials": {"x": "", "facebook": "", "linkedin": "", "youtube": "", "github": ""},
}

NAV = [
    ("platform", "IoT Edge Platform", "/iot-edge-platform/", [
        ("Edge gateway", "/iot-edge-platform/#semtagate"),
        ("Dev boards", "/iot-edge-platform/#boards"),
        ("IoT Kit", "/iot-edge-platform/#kit"),
        ("Cloud Platform", "/iot-edge-platform/#semtacloud"),
    ]),
    ("capacity", "Capacity Building", "/capacity-building/", [
        ("SemtaLab", "/capacity-building/#semtalab"),
        ("Solution Lab", "/capacity-building/#solution-lab"),
        ("Innovation Acceleration", "/capacity-building/#acceleration"),
        ("Certifications", "/capacity-building/#certifications"),
    ]),
    ("research", "Research & Innovation", "/research-innovation/", [
        ("Digital Farming", "/research-innovation/#digital-farming"),
        ("Solutions", "/research-innovation/#solutions"),
        ("Use cases", "/research-innovation/#use-cases"),
    ]),
    ("media", "Media", "/media/", []),
    ("about", "About Us", "/about-us/", [
        ("About SEMTA", "/about-us/"),
        ("Careers", "/about-us/career/"),
        ("Contact", "/contact/"),
    ]),
]

# ---------------------------------------------------------------- icons (24px, stroke)
_P = {
    "arrow": '<circle cx="12" cy="12" r="9.5"/><path d="M8 12h8M12.5 8l4 4-4 4"/>',
    "arrow-right": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "school": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.6 2.7 3 6 3s6-1.4 6-3v-5M22 9v6"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    "leaf": '<path d="M4 20C4 11 10 5 20 4c-1 10-7 16-16 16z"/><path d="M4 20l9-9"/>',
    "hub": '<circle cx="12" cy="12" r="3"/><circle cx="4.5" cy="5" r="2"/><circle cx="19.5" cy="5" r="2"/><circle cx="4.5" cy="19" r="2"/><circle cx="19.5" cy="19" r="2"/><path d="M6 6.5l3.8 3.6M18 6.5l-3.8 3.6M6 17.5l3.8-3.6M18 17.5l-3.8-3.6"/>',
    "rocket": '<path d="M9 15l-3-3c1.2-4.6 4.6-8.3 9.4-9.2 1.6-.3 3.6-.2 5.3 0 .2 1.7.3 3.7 0 5.3C19.8 12.9 16.1 16.3 11.5 17.5z"/><circle cx="15" cy="9" r="1.7"/><path d="M6 12H3l2.5-3.5H9M12 18v3l3.5-2.5V15M5.5 16.5C4 18 3.5 20.5 3.5 20.5S6 20 7.5 18.5"/>',
    "search": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/><circle cx="11" cy="14" r="2.6"/><path d="M13 16l2.5 2.5"/>',
    "pin": '<path d="M12 21.5s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "phone": '<path d="M5 3h3.5l2 5-2.6 1.6a11.5 11.5 0 0 0 6.5 6.5L16 13.5l5 2V19a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    "clock": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3.5 2"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.6 3.1-6 7-6s7 2.4 7 6M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.2c2.4.7 4 2.7 4 5.8"/>',
    "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0"/><circle cx="12" cy="19.5" r="1"/>',
    "signal": '<circle cx="5" cy="19" r="1.5"/><path d="M5 13a6 6 0 0 1 6 6M5 8a11 11 0 0 1 11 11M5 3a16 16 0 0 1 16 16"/>',
    "droplet": '<path d="M12 3s6.5 7 6.5 11.5a6.5 6.5 0 0 1-13 0C5.5 10 12 3 12 3z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/>',
    "cloud": '<path d="M7 19h10a4.5 4.5 0 0 0 .6-9A6.5 6.5 0 0 0 5.2 10 4.5 4.5 0 0 0 7 19z"/>',
    "chart": '<path d="M4 4v16h16M8 16v-4M12 16V8M16 16v-6"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.6-3.4 8.3-8 9-4.6-.7-8-4.4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "battery": '<rect x="2" y="7" width="17" height="10" rx="2"/><path d="M22 10.5v3M6 10v4M9.5 10v4"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "globe": '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.6 2.8 3.8 6 3.8 9.5S14.6 18.7 12 21.5C9.4 18.7 8.2 15.5 8.2 12S9.4 5.3 12 2.5z"/>',
    "target": '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="5.5"/><circle cx="12" cy="12" r="1.5"/>',
    "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "heart": '<path d="M12 20s-8-4.9-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6.1-8 11-8 11z"/>',
    "tool": '<path d="M14.5 6.5a4 4 0 0 0 5 5l-9 9a2.1 2.1 0 0 1-3-3l9-9a4 4 0 0 1 5-5l-2.6 2.6.4 2.6 2.6.4z"/>',
    "cow": '<path d="M5 9c-1.5 0-2.5-1-2.5-2.5M19 9c1.5 0 2.5-1 2.5-2.5"/><path d="M6.5 8.5h11l-.8 6.5a4.7 4.7 0 0 1-9.4 0z"/><circle cx="10" cy="12" r=".6"/><circle cx="14" cy="12" r=".6"/><path d="M10 17.5h4"/>',
    "thermo": '<path d="M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z"/><path d="M12 9v7"/>',
    "dashboard": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 9v11M11 13h7M11 16.5h5"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "caret": '<path d="M6 9l6 6 6-6"/>',
    "x": '<path d="M4 4l16 16M20 4L4 20"/>',
    "facebook": '<path d="M14 21v-8h3l.5-3.5H14V7.5c0-1 .3-1.7 1.8-1.7H18V2.7A24 24 0 0 0 15.3 2.5C12.6 2.5 11 4 11 7v2.5H8V13h3v8"/>',
    "linkedin": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    "youtube": '<rect x="2.5" y="5.5" width="19" height="13" rx="3.5"/><path d="M10 9.5v5l4.5-2.5z"/>',
    "github": '<path d="M9 19c-4.5 1.4-4.5-2.5-6.5-3M15 22v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.3 4.3 0 0 0-.1-3.2s-1-.3-3.4 1.3a11.6 11.6 0 0 0-6.2 0C6.6 3.8 5.6 4.1 5.6 4.1a4.3 4.3 0 0 0-.1 3.2A4.6 4.6 0 0 0 4.2 10.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V22"/>',
}


def icon(name, cls="icon", label=None):
    body = _P[name]
    aria = f' role="img" aria-label="{html.escape(label)}"' if label else ' aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round"{aria}>{body}</svg>')


CURVE = ('<svg class="hero-curve" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">'
         '<path d="M0 0h1440v38C1130-8 820 82 420 70 230 64 95 50 0 30z" fill="#292f3f"/>'
         '<path d="M0 30c95 20 230 34 420 40 400 12 710-78 1020-32v14C1130 6 820 94 420 84 230 78 95 64 0 46z" fill="#f35e19"/>'
         '</svg>')

PHOTOS_DIR = os.path.join(SRC, "static", "img", "photos")


def photo(name):
    """URL of a downloaded photo for this slot, or None."""
    return f"/img/photos/{name}.jpg" if os.path.exists(os.path.join(PHOTOS_DIR, name + ".jpg")) else None


def photoize(markup):
    """Swap generated illustrations for real photos where a photo exists."""
    def sub(m):
        cls, name = m.group(1) or "", m.group(2)
        url = photo(name)
        if not url:
            return m.group(0)
        cls = (cls + " photo").strip()
        return f'<img class="{cls}" src="{url}"'
    return re.sub(r'<img (?:class="([^"]*)" )?src="/img/art/([a-z0-9-]+)\.svg"', sub, markup)


# ---------------------------------------------------------------- content loading


def read_fragment(path):
    text = open(path, encoding="utf-8").read()
    meta = {}
    if text.startswith("---"):
        head, text = text[3:].split("\n---", 1)
        for line in head.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                v = v.strip()
                if len(v) > 1 and v[0] == v[-1] == '"':
                    v = v[1:-1]
                meta[k.strip()] = v
        text = text.lstrip("\n")
    return meta, text


def load_collection(folder, url_prefix):
    items = []
    d = os.path.join(SRC, "content", folder)
    if not os.path.isdir(d):
        return items
    for f in sorted(os.listdir(d)):
        if not f.endswith(".html"):
            continue
        meta, body = read_fragment(os.path.join(d, f))
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", f[:-5])
        meta.update(slug=slug, body=body, url=f"{url_prefix}{slug}/", collection=folder)
        meta.setdefault("cover", photo(f"{folder}-{slug}") or f"/img/covers/{folder}-{slug}.svg")
        items.append(meta)
    items.sort(key=lambda m: (m.get("date", ""), m.get("order", "")), reverse=True)
    if folder in ("solutions", "boards", "cases"):
        items.sort(key=lambda m: int(m.get("order", "99")))
    return items


def nice_date(iso):
    d = date(*(int(x) for x in iso.split("-")))
    return f"{d:%B} {d.day}, {d.year}"


# ---------------------------------------------------------------- card renderers

def card(item, kind):
    meta = ""
    if item.get("date"):
        meta = f'<span class="meta"><time datetime="{item["date"]}">{nice_date(item["date"])}</time></span>'
    tag = f'<span class="tag">{html.escape(item["tag"])}</span>' if item.get("tag") else ""
    return (f'<li><a class="card {kind}" href="{item["url"]}">'
            f'<div class="media"><img src="{item["cover"]}" alt="" width="640" height="360" loading="lazy" decoding="async"></div>'
            f'<div class="content">{meta}<h3>{tag}{html.escape(item["title"])}</h3>'
            f'<p>{html.escape(item.get("summary", ""))}</p>'
            f'<span class="text-link">{icon("arrow")} Read more</span></div></a></li>')


def solution_card(item):
    color = item.get("color", "#f35e19")
    return (f'<li><a class="card solution-card" href="{item["url"]}">'
            f'<div class="badge">{art.rings(color)}<span class="mark">'
            f'<span style="color:{color}">{icon(item.get("icon", "leaf"))}</span>{html.escape(item.get("short", item["title"]))}</span></div>'
            f'<div class="content"><h3>{html.escape(item["title"])}</h3><p>{html.escape(item.get("summary", ""))}</p>'
            f'<span class="text-link">{icon("arrow")} Read more</span></div></a></li>')


def board_img(item):
    return photo(f"board-{item['slug']}") or f"/img/boards/{item['slug']}.svg"


def board_card(item):
    return (f'<li><a class="card board-card" href="{item["url"]}">'
            f'<div class="media"><img src="{board_img(item)}" alt="{html.escape(item["title"])} board" width="400" height="300" loading="lazy" decoding="async"></div>'
            f'<div class="content"><h3>{html.escape(item["title"])}</h3><p>{html.escape(item.get("summary", ""))}</p>'
            f'<span class="text-link">{icon("arrow")} Read more</span></div></a></li>')


def render_tokens(text, data):
    def sub(m):
        parts = m.group(1).split(":")
        kind = parts[0]
        if kind == "icon":
            return icon(parts[1], parts[2] if len(parts) > 2 else "icon")
        if kind == "site":
            v = SITE[parts[1]]
            return "<br>".join(v) if isinstance(v, list) else html.escape(v)
        if kind == "curve":
            return CURVE
        if kind == "list":
            coll = parts[1]
            items = data[coll][: int(parts[2])] if len(parts) > 2 else data[coll]
            if coll == "solutions":
                return '<ul class="card-grid three">' + "".join(solution_card(i) for i in items) + "</ul>"
            if coll == "boards":
                return '<ul class="card-grid">' + "".join(board_card(i) for i in items) + "</ul>"
            cls = "card-grid four" if coll == "cases" else "card-grid three"
            return f'<ul class="{cls}">' + "".join(card(i, coll) for i in items) + "</ul>"
        raise ValueError(f"unknown token {m.group(0)}")
    return re.sub(r"\{\{([a-z0-9:_-]+)\}\}", sub, text)


# ---------------------------------------------------------------- layout

def nav_html(active):
    items = []
    for key, label, href, sub in NAV:
        cls = "nav-item is-active" if key == active else "nav-item"
        cur = ' aria-current="page"' if key == active else ""
        caret = icon("caret", "caret") if sub else ""
        subm = ""
        if sub:
            subm = '<ul class="submenu">' + "".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for t, h in sub) + "</ul>"
        items.append(f'<li><a class="{cls}" href="{href}"{cur}>{html.escape(label)}{caret}</a>{subm}</li>')
    return f"""<header class="nav">
  <a class="nav-logo" href="/" aria-label="SEMTA home"><img src="/img/logo.svg" alt="SEMTA" width="195" height="48"></a>
  <input type="checkbox" id="nav-toggle" class="nav-toggle sr-only" aria-label="Open menu">
  <label for="nav-toggle" class="nav-burger" aria-hidden="true">{icon("menu", "icon open")}{icon("close", "icon close")}</label>
  <nav class="nav-links" aria-label="Main">
    <ul>{"".join(items)}</ul>
    <div class="platforms">
      <button type="button" aria-haspopup="true">{icon("hub")} Go to Platforms</button>
      <ul class="platforms-menu">
        <li><a href="/capacity-building/#semtalab">{icon("school")} SemtaLab</a></li>
        <li><a href="/iot-edge-platform/#semtacloud">{icon("dashboard")} SemtaCloud Dashboard</a></li>
      </ul>
    </div>
  </nav>
</header>"""


def footer_html():
    socials = "".join(
        f'<a href="{url}" target="_blank" rel="noopener" aria-label="SEMTA on {name.title()}">{icon(name)}</a>'
        for name, url in SITE["socials"].items() if url)
    socials = f'<div class="socials">{socials}</div>' if socials else ""
    addr = ", ".join(SITE["address"][1:])
    return f"""<footer class="footer">
  <div class="footer-grid">
    <div>
      <img class="logo" src="/img/logo-white.svg" alt="SEMTA" width="195" height="48" loading="lazy">
      <p>{html.escape(SITE["tagline"])} We help farmers, schools, start-ups and organisations across Uganda turn sensor data into better decisions.</p>
      {socials}
    </div>
    <div>
      <h4>Explore</h4>
      <ul class="footer-links">
        <li><a href="/iot-edge-platform/">IoT Edge Platform</a></li>
        <li><a href="/capacity-building/">Capacity Building</a></li>
        <li><a href="/research-innovation/">Research &amp; Innovation</a></li>
        <li><a href="/media/">Articles &amp; News</a></li>
        <li><a href="/about-us/">About Us</a></li>
        <li><a href="/about-us/career/">Careers</a></li>
      </ul>
    </div>
    <div>
      <h4>Get in touch</h4>
      <ul class="footer-contact">
        <li>{icon("pin")}<span>{html.escape(addr)}</span></li>
        <li>{icon("phone")}<a href="tel:{SITE["phone_link"]}">{html.escape(SITE["phone"])}</a></li>
        <li>{icon("mail")}<a href="mailto:{SITE["email"]}">{html.escape(SITE["email"])}</a></li>
        <li>{icon("clock")}<span>{html.escape(SITE["hours"])}</span></li>
      </ul>
      <a class="btn light" href="/contact/">Contact Us</a>
    </div>
  </div>
  <div class="footer-bottom">
    <span>&copy; {SITE["year"]} SEMTA. All rights reserved.</span>
    <nav aria-label="Legal"><a href="/imprint/">Imprint</a><a href="/privacy/">Privacy</a><a href="/credits/">Photo credits</a></nav>
  </div>
</footer>"""


def layout(meta, body, url, assets):
    title = meta.get("title", "SEMTA")
    full_title = "SEMTA — " + SITE["tagline"].rstrip(".") if url == "/" else f"{title} | SEMTA"
    desc = meta.get("description") or meta.get("summary") or SITE["tagline"]
    canonical = SITE["url"].rstrip("/") + url
    image = SITE["url"].rstrip("/") + "/img/og.png"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{"article" if meta.get("date") else "website"}">
<meta property="og:site_name" content="SEMTA">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{image}">
<meta name="theme-color" content="#292f3f">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="{assets["css"]}" as="style">
<link rel="stylesheet" href="{assets["css"]}">
<script src="{assets["js"]}" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{nav_html(meta.get("nav", ""))}
<main id="main">
{body}
</main>
{footer_html()}
</body>
</html>
"""


# ---------------------------------------------------------------- article-style pages

def article_page(item, data, crumbs):
    more = [i for i in data[item["collection"]] if i["slug"] != item["slug"]][:3]
    date_html = ""
    if item.get("date"):
        date_html = f'<span>{icon("calendar")}<time datetime="{item["date"]}">{nice_date(item["date"])}</time></span>'
    read_min = max(2, round(len(re.sub(r"<[^>]+>", " ", item["body"]).split()) / 200))
    tag = f'<span class="tag">{html.escape(item["tag"])}</span>' if item.get("tag") else ""
    crumb_html = " / ".join(f'<a href="{h}">{html.escape(t)}</a>' for t, h in crumbs)
    hero_img = item["cover"]
    if item["collection"] == "boards":
        hero_img = board_img(item)
    more_title = {"articles": "More articles", "cases": "More use cases",
                  "solutions": "Other solutions", "boards": "Other boards"}[item["collection"]]
    more_html = ""
    if more:
        if item["collection"] == "solutions":
            cards = "".join(solution_card(i) for i in more)
        elif item["collection"] == "boards":
            cards = "".join(board_card(i) for i in more)
        else:
            cards = "".join(card(i, item["collection"]) for i in more)
        more_html = (f'<section class="section more"><h2 class="section-title">{more_title}</h2>'
                     f'<ul class="card-grid three">{cards}</ul></section>')
    return f"""<article class="single">
  <nav class="breadcrumbs" aria-label="Breadcrumb">{crumb_html}</nav>
  {tag}
  <h1>{html.escape(item["title"])}</h1>
  <div class="article-meta">{date_html}<span>{icon("clock")}{read_min} min read</span></div>
  <img class="cover" src="{hero_img}" alt="" width="1280" height="720">
  {render_tokens(item["body"], data)}
</article>
{more_html}"""


# ---------------------------------------------------------------- build

def write(url, content):
    path = os.path.join(OUT, url.strip("/"), "index.html") if url != "/404/" else os.path.join(OUT, "404.html")
    if url == "/":
        path = os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(content)


def hashed_copy(rel):
    src = os.path.join(SRC, "assets", rel)
    data = open(src, "rb").read()
    h = hashlib.sha256(data).hexdigest()[:10]
    base, ext = os.path.splitext(rel)
    out_rel = f"{base}.{h}{ext}"
    os.makedirs(os.path.dirname(os.path.join(OUT, out_rel)), exist_ok=True)
    open(os.path.join(OUT, out_rel), "wb").write(minify(data.decode("utf-8"), ext).encode("utf-8"))
    return "/" + out_rel.replace("\\", "/")


def minify(text, ext):
    if ext == ".css":
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"\s*([{};,>])\s*", r"\1", text)
        text = re.sub(r":\s+", ":", text).replace(";}", "}")
    return text.strip() + "\n"


def main():
    # Empty public/ but keep the folder itself (a dev server may be running in it).
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        p = os.path.join(OUT, name)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    # static files (images, manifest, robots ...)
    shutil.copytree(os.path.join(SRC, "static"), OUT, dirs_exist_ok=True)
    assets = {"css": hashed_copy("css/style.css"), "js": hashed_copy("js/main.js")}

    data = {
        "articles": load_collection("articles", "/media/news/"),
        "cases": load_collection("cases", "/case-study/"),
        "solutions": load_collection("solutions", "/research-innovation/solutions/"),
        "boards": load_collection("boards", "/iot-edge-platform/dev-boards/"),
    }
    art.write_all(OUT, data)

    urls = []
    pages_dir = os.path.join(SRC, "pages")
    for dirpath, _, files in os.walk(pages_dir):
        for f in files:
            if not f.endswith(".html"):
                continue
            rel = os.path.relpath(os.path.join(dirpath, f), pages_dir).replace("\\", "/")[:-5]
            url = "/" if rel == "index" else "/404/" if rel == "404" else f"/{rel}/"
            meta, body = read_fragment(os.path.join(dirpath, f))
            write(url, layout(meta, photoize(render_tokens(body, data)), url, assets))
            if url != "/404/":
                urls.append(url)

    crumbs = {
        "articles": [("Home", "/"), ("Media", "/media/")],
        "cases": [("Home", "/"), ("Research & Innovation", "/research-innovation/"), ("Use cases", "/research-innovation/#use-cases")],
        "solutions": [("Home", "/"), ("Research & Innovation", "/research-innovation/"), ("Solutions", "/research-innovation/#solutions")],
        "boards": [("Home", "/"), ("IoT Edge Platform", "/iot-edge-platform/"), ("Dev boards", "/iot-edge-platform/#boards")],
    }
    nav_key = {"articles": "media", "cases": "research", "solutions": "research", "boards": "platform"}
    for coll, items in data.items():
        for it in items:
            meta = dict(it, nav=nav_key[coll])
            write(it["url"], layout(meta, article_page(it, data, crumbs[coll]), it["url"], assets))
            urls.append(it["url"])

    # photo credits (licences require attribution)
    db_path = os.path.join(SRC, "photos.json")
    if os.path.exists(db_path):
        rows = []
        for slot, c in sorted(json.load(open(db_path, encoding="utf-8")).items()):
            lic = html.escape(c["license"])
            if c.get("license_url"):
                lic = f'<a href="{html.escape(c["license_url"])}" rel="noopener">{lic}</a>'
            rows.append(f'<tr><td><img src="/img/photos/{slot}.jpg" alt="" width="120" height="80" loading="lazy" style="width:120px;height:80px;object-fit:cover;border-radius:4px"></td>'
                        f'<td><a href="{html.escape(c["source"])}" rel="noopener">{html.escape(c["title"])}</a></td>'
                        f'<td>{html.escape(c["author"])}</td><td>{lic}</td></tr>')
        body = ('<article class="single" style="max-width:64rem"><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Photo credits</nav>'
                '<h1>Photo credits</h1><p>Photos on this website come from Wikimedia Commons and are used under the free licences shown. '
                'Thank you to the photographers. Photos may have been cropped.</p>'
                '<div class="table-wrap"><table><thead><tr><th>Photo</th><th>Title</th><th>Author</th><th>Licence</th></tr></thead><tbody>'
                + "".join(rows) + "</tbody></table></div></article>")
        meta = {"title": "Photo credits", "description": "Credits and licences for photos used on the SEMTA website."}
        write("/credits/", layout(meta, body, "/credits/", assets))
        urls.append("/credits/")

    base = SITE["url"].rstrip("/")
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{base}{u}</loc></url>" for u in sorted(urls)]
    sitemap.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sitemap) + "\n")
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    print(f"built {len(urls)} pages into {os.path.relpath(OUT, ROOT)}/")


if __name__ == "__main__":
    main()
