"""Writes alt-text-review.html: every case study image beside its alt text, for review.
Run from the website folder: python3 tools/make_alt_review.py"""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
order = json.load(open(os.path.join(ROOT, 'content', 'work-order.json')))
sizes = {'full': 1000, 'half': 600}
sections = []; total = 0
for s in order:
    p = json.load(open(os.path.join(ROOT, 'content', 'projects', f'{s}.json')))
    items = ([('full', p['hero'])] if p.get('hero') else []) + [('full' if r['layout'] == 'full' else 'half', im) for r in p['rows'] for im in r['images']]
    cards = []
    for n, (role, im) in enumerate(items, 1):
        stem = os.path.splitext(os.path.basename(im['src']))[0]
        src = f'docs/images/{s}/{stem}-{sizes[role]}.webp'
        cards.append(f'<figure><img src="{src}" loading="lazy" alt=""><figcaption><b>{html.escape(p["nav_title"])} {n}</b>{html.escape(im["alt"])}</figcaption></figure>')
        total += 1
    sections.append(f'<section><h2>{html.escape(p["title"])} <span>{len(items)} images</span></h2><div class="grid">{"".join(cards)}</div></section>')
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Alt text review</title>
<style>
body{{margin:0;font:15px/1.45 -apple-system,"Helvetica Neue",Arial,sans-serif;color:#111;background:#f4f4f2}}
header{{padding:32px 32px 8px;max-width:1100px;margin:auto}} h1{{font-size:26px;margin:0 0 8px}} header p{{max-width:720px;color:#444;margin:6px 0}}
section{{max-width:1100px;margin:auto;padding:24px 32px}} h2{{font-size:19px;border-top:1px solid #ccc;padding-top:20px}} h2 span{{font-weight:400;color:#777;font-size:14px;margin-left:8px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}}
figure{{margin:0;background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 1px 2px rgba(0,0,0,.08)}}
img{{display:block;width:100%;aspect-ratio:16/10;object-fit:contain;background:#e9e9e6}}
figcaption{{padding:12px 14px 14px}} figcaption b{{display:block;font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:#888;margin-bottom:4px}}
</style></head><body>
<header><h1>Alt text review</h1>
<p>{total} draft image descriptions for the case study pages, written from the images themselves. They’re read aloud by screen readers and used by search engines, so they aim to say what each image shows in a sentence.</p>
<p>To change one, tell Claude the label and the new wording (for example “Schick 4: …”), or edit the <code>alt</code> fields in <code>content/projects/&lt;project&gt;.json</code> and rebuild.</p>
<p>Work-page thumbnails are left blank on purpose: each sits inside a link that already names the project.</p></header>
{"".join(sections)}
</body></html>'''
open(os.path.join(ROOT, 'alt-text-review.html'), 'w').write(page)
print('wrote alt-text-review.html with', total, 'images')
