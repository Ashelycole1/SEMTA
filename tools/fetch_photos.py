"""Download freely licensed photos from Wikimedia Commons for the site.

    python tools/fetch_photos.py            # fetch any missing photos
    python tools/fetch_photos.py --refresh  # pick and fetch all again

Each slot below has search queries tried in order. Only landscape photos under
CC0, public domain, CC BY or CC BY-SA are used. Credits (author, licence, source)
are written to src/photos.json, and the build publishes them on /credits/.
To swap a photo, delete its entry in src/photos.json (or set "file" to a specific
Commons file name, e.g. "File:Example.jpg") and run the script again.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "src", "static", "img", "photos")
DB = os.path.join(ROOT, "src", "photos.json")
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "SEMTA-site-builder/1.0 (static website build script)"}
OK_LICENSES = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+)", re.I)
BLOCK = re.compile(r"logo|map|diagram|chart|flag|coat of arms|\.svg|\.gif|\.tif", re.I)

# slot: (width, [queries])
SLOTS = {
    # home slider
    "slide-platform": (1200, ["solar panel antenna rural Africa", "solar panel Uganda", "telecommunication tower Uganda"]),
    "slide-training": (1200, ["Uganda students computer laboratory", "students computer lab Africa", "Makerere University students computers"]),
    "slide-farming": (1200, ["coffee farmers Uganda", "Uganda farmer field"]),
    # IoT edge platform
    "platform-hero": (1200, ["Arduino sensor breadboard", "electronics prototyping breadboard"]),
    "gateway": (1200, ["LoRaWAN gateway", "LoRa gateway antenna", "radio antenna rooftop"]),
    "kit": (1200, ["Arduino starter kit", "electronic components kit"]),
    "dashboard": (1200, ["laptop data visualisation", "laptop computer desk"]),
    "board-semtadev": (800, ["Arduino Uno board", "Arduino board"]),
    "board-semtaact": (800, ["relay module board", "relay board Arduino"]),
    "board-semtahat": (800, ["Raspberry Pi 4", "Raspberry Pi board"]),
    "board-semtasense": (800, ["sensor module circuit board", "printed circuit board sensor"]),
    # capacity building
    "capacity-hero": (1200, ["students workshop technology Uganda", "Uganda youth technology training"]),
    "semtalab": (1200, ["student laptop Uganda", "student using laptop Africa"]),
    "solution-lab": (1200, ["electronics laboratory students", "soldering electronics workshop"]),
    "hackathon": (1200, ["hackathon Kampala", "hackathon Africa", "hackathon participants"]),
    "accelerate": (1200, ["startup team meeting Kampala", "business meeting Uganda", "team meeting office Africa"]),
    "certificate": (1200, ["Makerere University graduation", "graduation ceremony Uganda"]),
    # research & about
    "research-hero": (1200, ["Uganda farm landscape", "Uganda agriculture field"]),
    "farmers": (1200, ["banana plantation Uganda", "matooke plantation"]),
    "partners": (1200, ["meeting Kampala workshop", "workshop participants Uganda"]),
    "about-hero": (1200, ["Kampala skyline", "Kampala city"]),
    # article covers
    "articles-lorawan-rural-uganda": (800, ["Uganda rural village landscape", "Uganda countryside hills"]),
    "articles-soil-sensors-coffee": (800, ["coffee plant cherries Uganda", "coffee cherries"]),
    "articles-iot-learning-path": (800, ["soldering circuit board student", "students electronics"]),
    "articles-lake-water-quality": (800, ["Lake Victoria Uganda", "Lake Victoria fishing boats"]),
    "articles-solar-iot-design": (800, ["solar panels Uganda", "solar panel roof Africa"]),
    "articles-two-rainy-seasons": (800, ["rain clouds Uganda", "rainy season Uganda farm"]),
    "articles-data-protection-iot": (800, ["mobile phone Uganda", "smartphone Africa"]),
    # use-case covers
    "cases-water-management": (800, ["water tank Uganda", "rainwater tank Africa"]),
    "cases-cattle-rustling": (800, ["Karamoja cattle", "cattle herd Karamoja", "Ankole cattle"]),
    "cases-weather-station": (800, ["automatic weather station", "weather station Africa"]),
    "cases-soil-quality-monitoring": (800, ["coffee farm Uganda", "Uganda farmland soil"]),
    # solution covers
    "solutions-smart-irrigation": (800, ["drip irrigation", "irrigation farm Africa"]),
    "solutions-water-monitoring": (800, ["borehole water Uganda", "water point Uganda"]),
    "solutions-livestock-tracking": (800, ["Ankole cattle", "cattle Uganda"]),
    "solutions-weather-stations": (800, ["Mount Elgon", "Sipi falls Uganda"]),
    "solutions-cold-chain": (800, ["dairy milk Uganda", "milk collection Africa"]),
    "solutions-energy-monitoring": (800, ["solar panels school Africa", "solar mini grid Africa"]),
}

# Chosen photos: slot -> start of the Commons file name. Searched by that name.
PICKS = {
    "slide-platform": "File:2021-04-24-LoRaWAN-Mast-Sylt",
    "slide-training": "File:Computers for Schools Uganda (5348564533)",
    "slide-farming": "File:Albert with coffee farmers Uganda",
    "platform-hero": "File:2021-04-17 - Umspannwerk der SH-Netz mit LoRaWAN Gateway",
    "gateway": "File:2018-08-15 - DIY LoRaWAN Gateway (1)",
    "kit": "File:ARDX - Arduino Experimentation Kit (Inside the box)",
    "dashboard": "File:Laptop on desk book stacks (Unsplash)",
    "board-semtadev": "File:Arduino Uno board",
    "board-semtaact": "File:Arduino UNO, 7, 29-09-2024",
    "board-semtahat": "File:Raspberry Pi 4 Model B - Side",
    "board-semtasense": "File:TCS230 color sensor (33446952018)",
    "capacity-hero": "File:Computers in Uganda (5348555011)",
    "semtalab": "File:Students using a computer laptop 01",
    "solution-lab": "File:Computer Science lab, at block 247 lab 293 at the University of Botswana",
    "hackathon": "File:Hackathon participants 20221112-3",
    "accelerate": "File:10 Students Collaborating On Laptop Hands On",
    "certificate": "File:University of Limpopo SWiP Project 16",
    "research-hero": "File:Coffee and banana plantation in Uganda",
    "farmers": "File:A Banana Plantation in Masaka",
    "partners": "File:Coffee farmers harvesting ready ripe coffee beans",
    "about-hero": "File:Sunrise in Kampala City",
    "articles-lorawan-rural-uganda": "File:Green mountainous landscape in Katerera Subcounty in Western Uganda.jpg",
    "articles-soil-sensors-coffee": "File:Coffee farmers harvesting coffee",
    "articles-iot-learning-path": "File:Working at the computer lab",
    "articles-lake-water-quality": "File:Ssese Islands on Lake Victoria",
    "articles-solar-iot-design": "File:Uganda (15671248150)",
    "articles-two-rainy-seasons": "File:RAIN CLOUDS IN A MOUNTAINOUS AREA OF UGANDA",
    "articles-data-protection-iot": "File:Mobile phone shop (7550611126)",
    "cases-water-management": "File:Kirwa Primary School Rainwater Tank",
    "cases-cattle-rustling": "File:Cattle at a kraal in Karamoja 06",
    "cases-weather-station": "File:Vantage Vue weather station",
    "cases-soil-quality-monitoring": "File:Coffee farmers at work",
    "solutions-smart-irrigation": "File:Drip irrigation system",
    "solutions-water-monitoring": "File:Borehole 01",
    "solutions-livestock-tracking": "File:Cattle farming in Ntungamo in Western Uganda 01",
    "solutions-weather-stations": "File:Mount Elgon.jpg",
    "solutions-cold-chain": "File:Milk bulking at Kinyogoga Dairy Cooperative",
    "solutions-energy-monitoring": "File:Innovation Africa - solar panels",
}


def api(params):
    url = API + "?" + urllib.parse.urlencode(dict(params, format="json"))
    for wait in (2, 5, 10, 20, 40):
        time.sleep(wait)  # Commons search is rate limited: go slowly and back off on errors
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40))
        except Exception:
            continue
        if "error" not in d:
            return d
    return {}


def strip(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def candidates(query, width, limit=20):
    d = api({"action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": limit,
             "gsrsearch": f"{query} filetype:bitmap", "prop": "imageinfo",
             "iiprop": "url|extmetadata|size|mime", "iiurlwidth": width})
    pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    for p in pages:
        info = (p.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata", {})
        lic = strip(meta.get("LicenseShortName", {}).get("value", ""))
        if info.get("mime") != "image/jpeg" or BLOCK.search(p["title"]) or not OK_LICENSES.match(lic):
            continue
        w, h = info.get("width", 0), info.get("height", 0)
        if w < width or w < h * 1.25:
            continue
        yield {
            "file": p["title"], "thumb": info.get("thumburl"), "source": info.get("descriptionurl"),
            "author": strip(meta.get("Artist", {}).get("value", "")) or "Unknown",
            "license": lic, "license_url": meta.get("LicenseUrl", {}).get("value", ""),
            "title": strip(meta.get("ObjectName", {}).get("value", "")) or p["title"][5:],
        }


def main():
    refresh = "--refresh" in sys.argv
    db = json.load(open(DB, encoding="utf-8")) if os.path.exists(DB) and not refresh else {}
    used = {v["file"] for v in db.values()}
    os.makedirs(OUT, exist_ok=True)
    for slot, (width, queries) in SLOTS.items():
        path = os.path.join(OUT, slot + ".jpg")
        want = PICKS.get(slot)
        if slot in db and os.path.exists(path) and (not want or db[slot]["file"].startswith(want)):
            continue
        pick = None
        if want:
            q = re.sub(r"\.jpe?g$", "", want[5:], flags=re.I)
            pick = next((c for c in candidates(q, width, 50) if c["file"].startswith(want)), None)
            if not pick:
                print("chosen photo not found:", want)
                continue
        for q in ([] if pick else queries):
            for c in candidates(q, width):
                if c["file"] not in used:
                    pick = c
                    break
            if pick:
                break
        if not pick:
            print("no photo for", slot)
            continue
        data = urllib.request.urlopen(urllib.request.Request(pick["thumb"], headers=UA), timeout=60).read()
        open(path, "wb").write(data)
        used.add(pick["file"])
        db[slot] = {k: pick[k] for k in ("file", "title", "author", "license", "license_url", "source")}
        print(f"{slot}: {pick['file']} ({pick['license']}, {len(data)//1024} KB)")
        json.dump(db, open(DB, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        time.sleep(.5)
    json.dump(db, open(DB, "w", encoding="utf-8"), indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
