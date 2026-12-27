# Elliott’s for Pets

Website for Elliott’s for Pets, 6744 Brockton Ave, Riverside, CA 92506, (951) 222-2137.

## View the site

Open `site/index.html` in a browser.

## Rebuild after a change

Needs Python 3.12 or newer. The `site/` folder is generated, so edit the Python, CSS and JavaScript files, not the HTML.

    python -X utf8 site.py

| File | What it holds |
|---|---|
| `site.py` | Main build script and page content |
| `build.py`, `v2.py`, `extra.py`, `feeders.py` | Homepage sections, illustrations, care tables and guides |
| `nap.py`, `menu.py` | Name, address, phone bar, footer and header menu |
| `brand.py`, `copytext.py`, `meta.py` | Headings, page copy, titles and descriptions |
| `legal.py` | Privacy, terms, disclaimer, accessibility and contact pages |
| `style.css`, `app.js` | Base styles and scripts |
| `brand/` | Logo and icon |
| `artifact.py` | Single-file preview (`preview.html`) |
| `audit.py` | Title and description check |
| `share.py` | Social sharing image (needs Playwright) |

## Before launch

- [ ] Set the domain in `meta.py` (`DOMAIN`). This turns on canonical links and the share image, points `sitemap.xml` and `robots.txt` at the domain, and removes `noindex`.
- [ ] Owner to confirm stock lists, bird and animal types, history, brands and hours.
- [ ] Owner or lawyer to review the legal pages. Update the privacy policy if analytics, forms or cookies are added.
- [ ] Add photos from the shop.
- [ ] Decide the spelling of the name: the logo and Google say “Elliotts For Pets”, the site says “Elliott’s for Pets”.
