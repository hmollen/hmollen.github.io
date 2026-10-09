# harleemollenkopf.com

The portfolio site, rebuilt from scratch as plain HTML and CSS (no Readymag code).
The published site lives in `docs/`, which is what GitHub Pages serves.

## Folder guide

| Path | What it is |
|---|---|
| `content/site.json` | Name, links, Info page copy, and settings (Adobe Fonts kit, analytics). |
| `content/projects/*.json` | One file per case study: title, years, overview, services, role, agency, team, and the image rows. |
| `content/work-order.json` | Order of projects on the Work page (and next/previous links). |
| `src/site.css` | All the styling. |
| `build.py` | Generates everything in `docs/`. |
| `docs/` | The finished website. Don't edit by hand; rebuild instead. |
| `tools/import_from_readymag.py` | The one-off script that created the content files from the Readymag export. Kept for reference. |

## Making changes

1. Edit the content JSON or `src/site.css`.
2. Run `python3 build.py pages` from this folder.
3. Commit and push. GitHub Pages updates within a minute or two.

**Adding a new project:** copy an existing file in `content/projects/`, change the text and image list, add its slug to `content/work-order.json`, put the original images under `../images/<slug>/`, then run `python3 build.py` (images + pages). Image processing needs Pillow (`pip install pillow`).

**Image rows** use these layouts: `full`, `pair`, `half-left`, `half-right`, `image-text` (a half-width image with a paragraph beside it). Each image has a `crop` box `[x, y, width, height]` in the original's pixels.

**Text links** in any copy field use `[label](url)`.

## Previewing locally

From this folder: `cd docs && python3 -m http.server 8000`, then open http://localhost:8000.

## Fonts

The design uses **Neue Haas Grotesk Text Pro 55 Roman** for text and **Neue Haas Grotesk Display Pro 65 Medium** for project titles. Set up an Adobe Fonts web project (fonts.adobe.com → Web Projects) containing both, add `harleemollenkopf.com` and `localhost` as domains, then put the project ID in `content/site.json` → `adobe_fonts_kit_id` and rebuild. Until then the site uses Helvetica Neue.

## Publishing on GitHub Pages

1. Create a repository on GitHub (it can be public or private, but private Pages needs a paid plan) and push this folder.
2. In the repo: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `docs`**.
3. Custom domain: `docs/CNAME` already contains `harleemollenkopf.com`. At your domain registrar, point the domain at GitHub Pages (four A records for the bare domain plus a `www` CNAME to `<username>.github.io`; GitHub's docs list the current IP addresses), then tick **Enforce HTTPS** once the certificate is issued.
