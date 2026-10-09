"""One-off: builds content/projects/*.json from the Readymag export (../layout) plus
hand-checked copy. Kept for reference; edit the JSON files directly from now on."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)            # website/
EXPORT = os.path.dirname(ROOT)          # READYMAG/

P = lambda *t: list(t)   # paragraphs helper

PROJECTS = [
 dict(slug="wondersphere", title="Work at Wondersphere", nav_title="Work at Wondersphere", years="2024–Present",
      overview=P("I’m currently at [Wondersphere](https://www.wondersphere.com/uk/), a London-based B Corp agency. My work here is split between two worlds: crafting premium visual identities for the English Sparkling Wine sector and leading multi-channel creative for philanthropic organizations.",
                 "From developing initial briefs and art direction to delivering final print and digital assets, I manage the full design process for our clients. Much of this work—including some AI-integrated experimental projects—is currently under NDA. If you’d like to see my agency credentials or discuss recent case studies, please [reach out](mailto:harleemollenkopf@gmail.com)."),
      services=[], role=None, agency=None, team=[]),
 dict(slug="schick", title="Schick", years="2020–2022",
      overview=P("Schick is a classic American razor brand with 100 years of history, but no unique voice. Partners & Spade completed a total brand re-haul including: logo, voice/visual identity, packaging, web, and a new campaign. This new identity and campaign repositions Schick away from the cliches of the category to celebrate individuality."),
      services=["Brand Book","Packaging","Brand Identity","Visual Identity","Brand Personality","Logo Mark","Campaign"],
      role="Junior Designer", agency="Partners & Spade",
      team=[["Creative Directors","Andy Spade & Erik Heywood"],["Managing Director","Nicole Solano"],["Creative Producer","Parker Argote"],["Project Manager","Brody Nowak"],["Lead Designer","Sean Wolcott"],["Junior Designer","Harlee Mollenkopf"],["Editor","Teva Cheema"]]),
 dict(slug="bookshop", title="Book/Shop", years="2020–2022",
      overview=P("Book/Shop, in-house to Partners & Spade, is a design minded, multidisciplinary brand offering objects, events and experiences related to books and reading. Founded by Erik Heywood in 2011 and run by a small team in the San Francisco Bay Area."),
      services=["Product Photography","Art Direction","Packaging","Email Marketing","Editorial Projects","Retail Design","Web Design","Operations"],
      role="Creative Producer & Designer", agency="Partners & Spade",
      team=[["Founder","Erik Heywood"],["Managing Director","Nicole Solano"],["Creative Producer & Designer","Harlee Mollenkopf"],["Photographer","Ryan Burns"],["Retail Associates","Kimberly Corona, Angelika Ingham"]]),
 dict(slug="rca", title="RCA Electronics", nav_title="RCA", years="2023",
      overview=P("RCA is an American electronics brand with over 100 years of history. Once a household name, RCA was known for their radio tubes, the first commercially available color television, the first broadcast television cameras to be sent to the moon, and for the celebrated RCA Studio B, home to artists like Roy Orbison, Elvis, and Dolly Parton.",
                 "By cleaning up the logo, livening brand colors, and introducing a fresh type system, Partners & Spade aims to tap into the rich design language of the company’s past while still looking towards a future of innovation."),
      inline_text={"1589": P("Created by Gene Grossman during the golden age of corporate branding, the monumental design was symbolic of the company’s vision. It so successfully captured the aura and promise of the future, it’s as strong today as it was at its creation in 1968.",
                             "With great care, Partners & Spade translated the hand designed logo into vector form, with updates to suit contemporary digital use.")},
      services=["Logo","Verbal & Visual Identity","Brand System Guidelines","Web Design Guidelines","Brand Book","Photography Guidelines"],
      role="Graphic Designer", agency="Partners & Spade",
      team=[["Creative Director","Parker Argote"],["Managing Director","Nicole Solano"],["Project Manager","Brody Nowak"],["Lead Designer","Sean Wolcott"],["Graphic Designer","Harlee Mollenkopf"],["Copywriter","Reed Nelson"]]),
 dict(slug="matefertility", title="Mate Fertility", years="2020–2021",
      overview=P("Mate Fertility represents a network of fertility specialists who are making the path to fertility less complicated, less expensive, and a lot more accessible. They do this with an always-available network of fertility centers run by experts who care, a branded experience that brings all resources under one roof, state-of-the-art treatments clearly explained and easily kept track of, and services delivered in a positive, warm environment."),
      services=["Brand Identity","Logo Mark","Web Design","Brand Book"],
      role="Junior Designer", agency="Partners & Spade",
      team=[["Creative Directors","Andy Spade & Erik Heywood"],["Managing Director","Nicole Solano"],["Art Director","Parker Argote"],["Lead Designer","Lauren Espeseth"],["Junior Designer","Harlee Mollenkopf"],["Account Associate","Angelika Ingham"],["UX Designer","Lauren Wills"],["Illustrator","Sandra Javera"]]),
 dict(slug="siia", title="Siia Cosmetics", nav_title="Siia", years="2020–2021",
      overview=P("Siia Cosmetics is an American beauty company, founded in 2019 by a small team of entrepreneurs and beauty experts with a mission to bring the highest amount of quality luxury cosmetics to the greatest number of people, because we believe in this fundamental truth: everyone deserves beauty."),
      services=["Logo Mark","Brand Identity","Web Design","Email Design","E-Comm Photography","Editorial Photography"],
      role="Junior Designer", agency="Partners & Spade",
      team=[["Creative Directors","Andy Spade & Erik Heywood"],["Managing Director","Nicole Solano"],["Art Director","Parker Argote"],["Lead Designer","Lauren Espeseth"],["Junior Designer","Harlee Mollenkopf"]]),
 dict(slug="vacancy", title="Vacancy", years="2023",
      overview=P("Vacancy was the second solo exhibition of Andy Spade’s assemblage sculptures held at Vague Gallery, in-house to Partners & Spade."),
      sections=[dict(label="Artist Statement", text=P("Everyone has a vacancy in their lives! In their families, love lives, hearts, and minds. Vacancy is my physical, aesthetic, and personal manifestation of that feeling, at least that’s what I think. It’s about loss and rebuilding, brick by brick, attempting something filling in the holes, yet never quite achieving. Try wack-a-moleish to create something from nowhere that comes from everywhere you’ve ever been in your life."))],
      services=["Exhibition Installation","Exhibition Design","Art Management","Curation","Photography","Web Design","Print Collateral"],
      role="Photographer & Graphic Designer", agency="Partners & Spade (Vague Gallery)",
      team=[["Artist","Andy Spade"],["Managing Director","Nicole Solano"],["Project Manager","Brody Nowak"],["Photographer & Graphic Designer","Harlee Mollenkopf"],["Art Handler","Tony Salas"]]),
 dict(slug="happybeing", title="Happy Being", years="2020",
      overview=P("Happy Being is a white tea supplement drink that proclaims itself “The healthiest drink on Earth.” There’s a lot of science packed into what they do. Our job was to make it friendly, clean, and modern with branding that could stand apart from other brands in the functional drink category. We created a name and an attitude that put feelings first."),
      services=["Brand Positioning","Naming","Verbal & Visual Identity","Brand System Guidelines","Website Design Guidelines","Product Photography Guidelines","Packaging","Brand Book"],
      role="Junior Designer", agency="Partners & Spade",
      team=[["Creative Directors","Andy Spade & Erik Heywood"],["Managing Director","Nicole Solano"],["Creative Producer","Parker Argote"],["Lead Designer","Lauren Espeseth"],["Junior Designer","Harlee Mollenkopf"],["Copy","Greg Fox, Reed Nelson"],["Social","Emily Hawtin, Lulu Graham"]]),
 dict(slug="sleepyjones", title="Sleepy Jones", years="2022",
      overview=P("Sleepy Jones, established in 2013 by Andy Spade, is a clothing brand featuring a collection of supremely comfortable sleepwear, loungewear, underwear, and not-quite-ready-to-wear for men and women inspired by the lifestyles of artists."),
      services=["Web Design","Email Design","Social Ads","E-Comm Photography","Editorial Photography"],
      role="Creative Producer", agency="Partners & Spade",
      team=[["Founder","Andy Spade"],["Managing Director","Nicole Solano"],["Project Manager","Brody Nowak"],["Creative Producer","Harlee Mollenkopf"],["Creative Assistant","Ryan Burns"]]),
 dict(slug="photograms", title="Photograms", overview=[], services=[], role=None, agency=None, team=[]),
 dict(slug="porcelain", title="Porcelain", overview=[], services=[], role=None, agency=None, team=[]),
 dict(slug="uncommonflowers", title="Uncommon Flowers", years="2022",
      overview=P("In his 2022 collection, “Uncommon Flowers,” Andy Spade masterfully merges the ordinary with the extraordinary through whimsical sculptures. Using vintage items like clothing, textiles, toys, and construction materials, Spade crafts intricate structures mimicking the human form, enriched with delicate flowers and cacti. Reminiscent of vanitas paintings, the sculptures portray life stages and decay, showcasing neglect-induced withering. Each piece tells a unique narrative, inviting viewers to delve into deeper exploration. Rooted in Spade’s Arizona upbringing and recent West Coast return, the found object assemblages epitomize the timeless essence of the American West, blending tradition with the contemporary.",
                 "Uncommon Flowers is the first solo exhibition by Andy Spade, held at Vague Gallery, in-house to Partners & Spade."),
      services=["Curation","Exhibition Installation","Art Management","Photography","Print Collateral"],
      role="Photographer & Graphic Designer", agency="Partners & Spade (Vague Gallery)",
      team=[["Artist","Andy Spade"],["Managing Director","Nicole Solano"],["Project Manager","Brody Nowak"],["Photographer & Graphic Designer","Harlee Mollenkopf"],["Assistant Photographer","Ryan Burns"]]),
]

def rows_for(slug, inline_text):
    L = json.load(open(os.path.join(EXPORT, 'layout', f'{slug}.json')))
    pics = sorted([e for e in L['elements'] if e['type']=='picture' and e['visibleOn']['desktop'] and e['desktop']['y'] < L['height']],
                  key=lambda e:(e['desktop']['y'], e['desktop']['x']))
    rows = []
    for e in pics:
        if rows and abs(rows[-1]['_y'] - e['desktop']['y']) < 40: rows[-1]['_items'].append(e)
        else: rows.append({'_y': e['desktop']['y'], '_items':[e]})
    out = []
    for r in rows:
        items = sorted(r['_items'], key=lambda e:e['desktop']['x'])
        imgs = [{'src': e['image'], 'crop': [round(e['crop']['x']), round(e['crop']['y']), round(e['crop']['w']), round(e['crop']['h'])], 'alt': ''} for e in items]
        if len(items) == 2: kind = 'pair'
        elif items[0]['desktop']['w'] > 900: kind = 'full'
        else: kind = 'half-left' if items[0]['desktop']['x'] < 300 else 'half-right'
        row = {'layout': kind, 'images': imgs}
        t = inline_text.get(str(r['_y']))
        if t: row['layout'] = 'image-text'; row['text'] = t
        out.append(row)
    return out

def work_thumbs():
    L = json.load(open(os.path.join(EXPORT, 'layout', 'work.json')))
    els = [e for e in L['elements'] if e['visibleOn']['desktop']]
    titles = [e for e in els if e['type']=='text' and any(b['links'] for b in e['blocks']) and e['desktop']['y']>100]
    pics = [e for e in els if e['type']=='picture']
    thumbs = {}
    for t in titles:
        url = t['blocks'][0]['links'][0]['url'].strip('/')
        p = min(pics, key=lambda p: abs(p['desktop']['x']-t['desktop']['x']) + abs(p['desktop']['y']-(t['desktop']['y']+40)))
        thumbs[url] = {'src': p['image'], 'crop': [round(v) for v in (p['crop']['x'],p['crop']['y'],p['crop']['w'],p['crop']['h'])], 'alt': ''}
    return thumbs

thumbs = work_thumbs()
order = []
for i, p in enumerate(PROJECTS):
    p = dict(p)
    p.setdefault('nav_title', p['title']); p.setdefault('years', None); p.setdefault('sections', [])
    rows = rows_for(p['slug'], p.pop('inline_text', {}))
    p['hero'] = rows[0]['images'][0] if rows and rows[0]['layout']=='full' else None
    p['rows'] = rows[1:] if p['hero'] else rows
    p['thumbnail'] = thumbs.get(p['slug']) or (p['hero'] or rows[0]['images'][0])
    n = 0
    for img in ([p['hero']] if p['hero'] else []) + [im for r in p['rows'] for im in r['images']]:
        n += 1; img['alt'] = f"{p['title']} — project image {n}"
    p['thumbnail'] = dict(p['thumbnail'], alt=f"{p['title']} — cover image")
    json.dump(p, open(os.path.join(ROOT, 'content', 'projects', f"{p['slug']}.json"), 'w'), indent=2, ensure_ascii=False)
    order.append(p['slug'])
    print(p['slug'], 'hero' if p['hero'] else 'no-hero', len(p['rows']), 'rows', 'thumb' if p['slug'] in thumbs else 'thumb=hero')
json.dump(order, open(os.path.join(ROOT, 'content', 'work-order.json'), 'w'), indent=2)
