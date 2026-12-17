# SEMTA website

The website of **SEMTA**: affordable IoT, training and digital farming solutions made in Uganda.

It is a fast static site: plain HTML, one small stylesheet, one small script and photos. There are no frameworks, web fonts, trackers or third-party scripts.

## Project layout

```
src/
  pages/            one HTML fragment per page (index, about-us, contact, ...)
  content/
    articles/       Media articles  -> /media/news/<slug>/
    cases/          use cases       -> /case-study/<slug>/
    solutions/      solutions       -> /research-innovation/solutions/<slug>/
    boards/         dev boards      -> /iot-edge-platform/dev-boards/<slug>/
  assets/css, js/   stylesheet and script (fingerprinted at build time)
  static/           copied as-is (favicon, social image, manifest, photos)
  photos.json       credits for every photo (author, licence, source)
tools/
  build.py          builds src/ into public/
  art.py            generates the logo, diagram and fallback SVG illustrations
  fetch_photos.py   downloads the chosen free-licence photos from Wikimedia Commons
  check_links.py    reports broken internal links
public/             the built site, the folder Vercel serves (committed)
vercel.json         Vercel settings: output folder, clean URLs, caching, redirects
```

## Edit and preview

Requires Python 3.9 or later. Nothing else needs installing.

```
python tools/build.py        # rebuild public/
python tools/check_links.py  # make sure nothing is broken
serve.cmd                    # Windows: build and open http://127.0.0.1:8000/
```

- **Contact details** (phone, e-mail, address, hours, WhatsApp, social links) live in the `SITE` block at the top of `tools/build.py`. Change them once, rebuild, and every page updates.
- **New article:** add `src/content/articles/YYYY-MM-DD-some-title.html` with a front-matter header (`title`, `date`, `summary`, `tag`, `motif`, `color`). The cover image, Media listing and homepage cards update on the next build.
- **Photos** come from Wikimedia Commons under free licences (CC0, public domain, CC BY, CC BY-SA). Their authors and licences are listed on the generated `/credits/` page, which the licences require: keep it. To change a photo, edit its entry in `PICKS` in `tools/fetch_photos.py`, delete the old `.jpg` and its entry in `src/photos.json`, and run `python tools/fetch_photos.py`. To use your own photo, save it as `src/static/img/photos/<slot>.jpg` and remove that slot from `src/photos.json`.
- **Fallback illustrations** are drawn in `tools/art.py`. They are used wherever no photo exists. Available motifs: water, livestock, weather, soil, coffee, lake, gateway, training, chart, solar, coldchain, people, network, shield, rocket, certificate.

Always run `python tools/build.py` and commit `public/` together with your source changes.

## Deploy on Vercel

1. Import this GitHub repository in Vercel.
2. Leave the framework preset as **Other**. `vercel.json` already sets the output folder to `public` and skips the build step.
3. Deploy. Every push to `main` redeploys.

When you have the final domain, change `url` in the `SITE` block of `tools/build.py` and rebuild. The sitemap and social previews use it.

## Before going live

- Replace the placeholder phone number (`+256 700 000 000`), e-mail (`info@semta.ug`) and address in `SITE` with SEMTA's real details.
- Add social media links in `SITE["socials"]` to show them in the footer.
- Review the articles, use cases and product descriptions, and adjust them to SEMTA's actual offer.
- Product photos (gateway, boards, kit) are generic stock photos of similar hardware. Replace them with photos of SEMTA's own products when you have them.
