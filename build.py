#!/usr/bin/env python3
"""Build harleemollenkopf.com into ./docs (served by GitHub Pages).

  python3 build.py images   # crop + resize originals from ../images (only missing files)
  python3 build.py pages    # write all HTML, sitemap, etc.
  python3 build.py          # both

Edit content in content/site.json and content/projects/*.json, then rebuild.
"""
import json, os, re, sys, html, shutil, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
EXPORT = os.path.dirname(ROOT)                 # READYMAG/ (originals live in ../images)
OUT = os.path.join(ROOT, 'docs')
SITE = json.load(open(os.path.join(ROOT, 'content', 'site.json')))
ORDER = json.load(open(os.path.join(ROOT, 'content', 'work-order.json')))
PROJECTS = [json.load(open(os.path.join(ROOT, 'content', 'projects', f'{s}.json'))) for s in ORDER]
YEAR = datetime.date.today().year

# Image sizes per role (CSS px at 1024 design width -> 1x and 2x files)
SIZES = {'full': [1000, 2000], 'half': [600, 1200], 'thumb': [480, 960]}

def img_base(img, slug):
    stem = os.path.splitext(os.path.basename(img['src']))[0]
    return f'images/{slug}/{stem}'

def img_dims(img, w):
    cx, cy, cw, ch = img['crop']
    return w, round(w * ch / cw)

def all_images():
    for p in PROJECTS:
        s = p['slug']
        if p.get('hero'): yield p['hero'], s, 'full'
        for r in p['rows']:
            role = 'full' if r['layout'] == 'full' else 'half'
            for im in r['images']: yield im, s, role
        yield p['thumbnail'], s, 'thumb'

# ---------------------------------------------------------------- images
def build_images(budget=150):
    from PIL import Image, ImageOps
    import time
    t0 = time.time(); made = 0; todo = 0
    for img, slug, role in all_images():
        base = os.path.join(OUT, img_base(img, slug))
        targets = [(w, f'{base}-{w}.webp') for w in SIZES[role]]
        hero = next((p for p in PROJECTS if p.get('hero') is img), None)
        if hero: targets.append((1200, f'{base}-og.jpg'))
        missing = [t for t in targets if not os.path.exists(t[1])]
        if not missing: continue
        todo += 1
        if time.time() - t0 > budget: continue
        src = os.path.join(EXPORT, img['src'])
        im = Image.open(src); im = ImageOps.exif_transpose(im)
        cx, cy, cw, ch = img['crop']
        if cw and ch: im = im.crop((cx, cy, min(cx + cw, im.width), min(cy + ch, im.height)))
        im = im.convert('RGB')
        os.makedirs(os.path.dirname(base), exist_ok=True)
        for w, path in missing:
            ww = min(w, im.width)
            r = im.resize((ww, round(ww * im.height / im.width)), Image.LANCZOS)
            if path.endswith('.jpg'): r.save(path, 'JPEG', quality=82, optimize=True, progressive=True)
            else: r.save(path, 'WEBP', quality=80, method=5)
        made += 1
    left = todo - made
    print(f'images: processed {made}, still to do {left}')
    return left

# ---------------------------------------------------------------- helpers
def esc(s): return html.escape(s, quote=True)
def rich(s):
    """Escape text, then turn [label](url) into links."""
    s = esc(s)
    def link(m):
        label, url = m.group(1), html.unescape(m.group(2))
        ext = url.startswith('http')
        return f'<a href="{esc(url)}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{label}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)
def strip_links(s): return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', s)

def picture(img, slug, role, sizes, eager=False, cls=''):
    base = img_base(img, slug)
    ws = SIZES[role]
    w0, h0 = img_dims(img, ws[0])
    srcset = ', '.join(f'/{base}-{w}.webp {w}w' for w in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="/{base}-{ws[0]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w0}" height="{h0}" alt="{esc(img.get("alt",""))}" {load} decoding="async">')

FULL = '(min-width: 768px) min(94vw, 1350px), 88vw'
HALF = '(min-width: 768px) min(46vw, 665px), 44vw'
THUMB = '(min-width: 768px) min(32vw, 450px), 88vw'

def head(title, desc, path, og_image=None):
    url = SITE['base_url'] + path
    og = SITE['base_url'] + '/' + og_image if og_image else None
    fonts = (f'<link rel="preconnect" href="https://use.typekit.net" crossorigin>\n<link rel="stylesheet" href="https://use.typekit.net/{SITE["adobe_fonts_kit_id"]}.css">'
             if SITE.get('adobe_fonts_kit_id') else '')
    ga = ''
    if SITE.get('google_analytics_id'):
        gid = SITE['google_analytics_id']
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>'
              f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{gid}');</script>")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
{f'<meta property="og:image" content="{og}">' if og else ''}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png">
{fonts}
<link rel="stylesheet" href="/assets/site.css">
{ga}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>'''

def header(current):
    def nav(label, href, key):
        cur = ' aria-current="page"' if current == key else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<header class="site-header wrap">
  <a class="site-name" href="/">{esc(SITE['name'])}</a>
  <nav class="site-nav" aria-label="Main">{nav('Work', '/', 'work')}{nav('Info', '/info/', 'info')}</nav>
</header>
<div class="wrap rule-wrap" role="presentation"><div class="rule"></div></div>'''

def footer():
    links = ''.join(f'<li><a href="{esc(u)}"' + (' target="_blank" rel="noopener"' if u.startswith('http') else '') + f'>{esc(l)}</a></li>' for l, u in SITE['links'])
    return f'''<footer class="site-footer wrap">
  <p class="copyright">© {esc(SITE['name'])} <span data-year>{YEAR}</span></p>
  <ul class="footer-links">{links}</ul>
</footer>
<script>document.querySelectorAll('[data-year]').forEach(function(e){{e.textContent=new Date().getFullYear()}})</script>
</body>
</html>
'''

def write(path, content):
    full = os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(content)

def og_for(p):
    return img_base(p['hero'], p['slug']) + '-og.jpg' if p.get('hero') else None

# ---------------------------------------------------------------- pages
def work_page():
    items = []
    for p in PROJECTS:
        items.append(f'''  <li class="work-item">
    <a href="/{p['slug']}/">
      <span class="work-title">{esc(p['nav_title'])}</span>
      {picture(p['thumbnail'], p['slug'], 'thumb', THUMB)}
    </a>
  </li>''')
    first_og = og_for(PROJECTS[1]) or og_for(PROJECTS[0])
    body = f'''{head(SITE['name'] + ' — Brand Designer', SITE['description'], '/', first_og)}
{header('work')}
<main id="main" class="wrap">
  <h1 class="visually-hidden">Selected work</h1>
  <ul class="work-grid">
{chr(10).join(items)}
  </ul>
</main>
{footer()}'''
    write('index.html', body)
    # Old /work/ address keeps working
    write('work/index.html', f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Work — {esc(SITE['name'])}</title>
<link rel="canonical" href="{SITE['base_url']}/"><meta http-equiv="refresh" content="0; url=/"></head>
<body><p><a href="/">Continue to Work</a></p></body></html>''')

def case_page(i, p):
    s = p['slug']
    paras = lambda ps: ''.join(f'<p>{rich(t)}</p>' for t in ps)
    parts = []
    if p.get('hero'):
        parts.append(f'<figure class="hero">{picture(p["hero"], s, "full", FULL, eager=True)}</figure>')
    years = f'<p class="years">{esc(p["years"])}</p>' if p.get('years') else ''
    parts.append(f'''<section class="intro grid">
  <div class="col-label"><h1 class="title">{esc(p['title'])}</h1>{years}</div>
  <div class="col-main">{paras(p['overview'])}</div>
</section>''' if p['overview'] else f'''<section class="intro grid">
  <div class="col-label"><h1 class="title">{esc(p['title'])}</h1>{years}</div>
</section>''')
    for sec in p.get('sections', []):
        parts.append(f'''<section class="grid text-section">
  <div class="col-label"><h2 class="label">{esc(sec['label'])}</h2></div>
  <div class="col-main">{paras(sec['text'])}</div>
</section>''')
    rows = []
    for r in p['rows']:
        L = r['layout']; ims = r['images']
        if L == 'full':
            rows.append(f'<figure class="row row-full">{picture(ims[0], s, "full", FULL)}</figure>')
        elif L == 'pair':
            rows.append('<div class="row row-pair">' + ''.join(f'<figure>{picture(im, s, "half", HALF)}</figure>' for im in ims) + '</div>')
        elif L in ('half-left', 'half-right'):
            rows.append(f'<div class="row row-pair row-{L}"><figure>{picture(ims[0], s, "half", HALF)}</figure></div>')
        elif L == 'image-text':
            rows.append(f'<div class="row row-pair row-image-text"><figure>{picture(ims[0], s, "half", HALF)}</figure><div class="row-text">{paras(r["text"])}</div></div>')
    parts.append('<div class="gallery">\n' + '\n'.join(rows) + '\n</div>')
    info = []
    if p['services']:
        half = (len(p['services']) + 1) // 2
        cols = [p['services'][:half], p['services'][half:]]
        info.append('<div class="grid info-row"><h2 class="col-label label">Services</h2>' +
                    ''.join(f'<ul class="col-{n} plain">' + ''.join(f'<li>{esc(x)}</li>' for x in c) + '</ul>' for n, c in zip(('a', 'b'), cols)) + '</div>')
    if p.get('role'):
        info.append(f'<div class="grid info-row"><h2 class="col-label label">Role</h2><p class="col-a">{esc(p["role"])}</p></div>')
    if p.get('agency'):
        info.append(f'<div class="grid info-row"><h2 class="col-label label">Agency</h2><p class="col-a">{esc(p["agency"])}</p></div>')
    if p['team']:
        rowsT = ''.join(f'<div class="team-row"><dt>{esc(r)}</dt><dd>{esc(n)}</dd></div>' for r, n in p['team'])
        info.append(f'<div class="grid info-row"><h2 class="col-label label">Team</h2><dl class="team">{rowsT}</dl></div>')
    if info:
        parts.append('<section class="info" aria-label="Project details">\n' + '\n'.join(info) + '\n</section>')
    prev_p = PROJECTS[i - 1]; next_p = PROJECTS[(i + 1) % len(PROJECTS)]
    parts.append(f'''<nav class="pager grid" aria-label="More projects">
  <a class="col-label" href="/{prev_p['slug']}/" rel="prev"><span class="pager-dir">Previous</span> {esc(prev_p['nav_title'])}</a>
  <a class="col-a" href="/{next_p['slug']}/" rel="next"><span class="pager-dir">Next</span> {esc(next_p['nav_title'])}</a>
</nav>''')
    desc = strip_links(p['overview'][0]) if p['overview'] else f"{p['title']} — a project by {SITE['name']}."
    desc = (desc[:155].rsplit(' ', 1)[0] + '…') if len(desc) > 160 else desc
    body = f'''{head(f"{p['title']} — {SITE['name']}", desc, f"/{s}/", og_for(p))}
{header(None)}
<main id="main" class="wrap case">
{chr(10).join(parts)}
</main>
{footer()}'''
    write(f'{s}/index.html', body)

def info_page():
    I = SITE['info']
    past = ''.join(f'<div class="team-row"><dt>{esc(r)}</dt><dd>{esc(d)}</dd></div>' for r, d in I['past_work'])
    body = f'''{head(f"Info — {SITE['name']}", strip_links(I['bio'][0])[:155].rsplit(' ',1)[0] + '…', '/info/')}
{header('info')}
<main id="main" class="wrap info-page">
  <h1 class="visually-hidden">Info</h1>
  <section class="grid info-section"><h2 class="col-label label">Bio</h2><div class="col-main">{''.join(f'<p>{rich(t)}</p>' for t in I['bio'])}</div></section>
  <section class="grid info-section"><h2 class="col-label label">Capabilities</h2><ul class="col-main plain">{''.join(f'<li>{esc(x)}</li>' for x in I['capabilities'])}</ul></section>
  <section class="grid info-section"><h2 class="col-label label">Past Work</h2><div class="col-main"><dl class="team past">{past}</dl><p class="cv-note">{rich(I['cv_note'])}</p></div></section>
</main>
{footer()}'''
    write('info/index.html', body)

def extras():
    write('404.html', f'''{head(f"Page not found — {SITE['name']}", 'This page could not be found.', '/404.html')}
{header(None)}
<main id="main" class="wrap notfound">
  <h1 class="title">Page not found</h1>
  <p>Sorry, that page doesn’t exist. <a href="/">See all work</a>.</p>
</main>
{footer()}''')
    urls = ['/', '/info/'] + [f"/{p['slug']}/" for p in PROJECTS]
    today = datetime.date.today().isoformat()
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          ''.join(f'  <url><loc>{SITE["base_url"]}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE["base_url"]}/sitemap.xml\n')
    write('CNAME', SITE['base_url'].split('//')[1] + '\n')
    write('.nojekyll', '')
    fav = os.path.join(EXPORT, 'reference', 'favicon.png')
    if os.path.exists(fav): shutil.copy(fav, os.path.join(OUT, 'favicon.png'))
    os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
    shutil.copy(os.path.join(ROOT, 'src', 'site.css'), os.path.join(OUT, 'assets', 'site.css'))

def build_pages():
    work_page(); info_page()
    for i, p in enumerate(PROJECTS): case_page(i, p)
    extras()
    print(f'pages: wrote {len(PROJECTS) + 3} pages')

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('images', 'all'): build_images()
    if what in ('pages', 'all'): build_pages()
