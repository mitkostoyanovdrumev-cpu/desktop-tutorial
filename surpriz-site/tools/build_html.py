"""Assemble index.html from src/index.src.html + tools/images.json + tools/captions.json.

Run from surpriz-site/:  python3 tools/build_html.py
"""
import json, html, os

m = json.load(open('tools/images.json'))
cap = json.load(open('tools/captions.json'))
src = open('src/index.src.html', encoding='utf-8').read()

HERO_CAPTIONS = {
    'wedding-22': 'Сватбена торта с каскада от захарни рози',
    'sugar-flowers-01': 'Торта с божури и рози от захар',
    'kids-22': 'Тропическа торта за 10-и рожден ден',
    'sugar-flowers-02': 'Етажна торта с каскада от захарни рози',
}

hero = []
for n, f in enumerate(m['hero']):
    c = html.escape(HERO_CAPTIONS[f])
    # only list sizes that were actually made (a small source photo has no 1280 version)
    srcset = ', '.join(f'img/hero-{f}-{w}.webp {w}w' for w in (560, 900, 1280)
                       if os.path.exists(f'img/hero-{f}-{w}.webp'))
    hero.append(
        f'<img class="slide{" is-active" if n == 0 else ""}" '
        f'src="img/hero-{f}-900.webp" '
        f'srcset="{srcset}" '
        f'sizes="(min-width: 900px) 44vw, 92vw" width="900" height="1125" '
        f'alt="{c}" data-caption="{c}" '
        f'{"fetchpriority=\"high\"" if n == 0 else "loading=\"lazy\""} decoding="async">'
    )

# Round-robin the categories so "all" opens with variety; order within a category is kept.
order = ['wedding', 'kids', 'sugar', 'celebration', 'sculpted']
buckets = {c: [g for g in m['gallery'] if g['cat'] == c] for c in order}
mixed = []
while any(buckets.values()):
    for c in order:
        if buckets[c]: mixed.append(buckets[c].pop(0))

gal = []
for g in mixed:
    f = g['id']; c = html.escape(cap[f])
    gal.append(
        f'<li class="gallery__item" data-cat="{g["cat"]}">'
        f'<a class="gallery__btn" href="img/{f}-f-{g["fw"]}.webp" data-w="{g["fw"]}" data-h="{g["fh"]}" data-caption="{c}">'
        f'<span class="gallery__img"><img src="img/{f}-t-400.webp" srcset="img/{f}-t-400.webp 400w, img/{f}-t-720.webp 720w" '
        f'sizes="(min-width: 960px) 23vw, (min-width: 600px) 31vw, 46vw" width="400" height="500" alt="{c}" loading="lazy" decoding="async"></span>'
        f'<span class="gallery__cap" aria-hidden="true">{c}</span></a></li>'
    )

pw, ph = m['details']['detail-peony']; tw, th = m['details']['detail-traveller']
out = (src.replace('{{HERO}}', '\n        '.join(hero))
          .replace('{{HERO_FIRST_CAPTION}}', html.escape(HERO_CAPTIONS[m['hero'][0]]))
          .replace('{{GALLERY}}', '\n      '.join(gal))
          .replace('{{PEONY_W}}', str(pw)).replace('{{PEONY_H}}', str(ph))
          .replace('{{TRAV_W}}', str(tw)).replace('{{TRAV_H}}', str(th)))
assert '{{' not in out
open('index.html', 'w', encoding='utf-8').write(out)
print('index.html', len(out) // 1024, 'KB,', len(gal), 'gallery items')
