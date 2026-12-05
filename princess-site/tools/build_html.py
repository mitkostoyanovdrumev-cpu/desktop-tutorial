"""Assemble index.html from src/index.src.html + tools/images.json + tools/captions.json.

Run from princess-site/:  python3 tools/build_html.py
"""
import json, html

m = json.load(open('tools/images.json'))
cap = json.load(open('tools/captions.json'))
src = open('src/index.src.html', encoding='utf-8').read()
esc = html.escape

HERO_CAPTIONS = {
    'fb-custom-01-ani-70': 'Шоколадова торта по поръчка за 70-и рожден ден',
    'vitrine-01': 'Витрината: торти, макарони, сладки и тарталети',
    'cake-slice-06': 'Шоколадова торта с горски плодове и студено кафе',
}

# the moving band under the hero
BAND = ['Торти по поръчка', 'Цели торти и парчета', 'Макарони и дребни сладки', 'Прясно изцеден фреш',
        'Кафе и капучино', 'Сладолед без захар', 'Празненства', 'Тераса с гледка към Витоша']

def srcset(name, widths):
    return ', '.join(f'img/{name}-{w}.webp {w}w' for w in widths)

def single(name, alt, sizes, cls='', lazy=True, extra=''):
    s = m['singles'][name]; w = s['w']; base = w[min(1, len(w) - 1)]
    h = round(base / s['ratio'])
    c = f' class="{cls}"' if cls else ''
    load = 'loading="lazy" ' if lazy else ''
    return (f'<img{c} src="img/{name}-{base}.webp" srcset="{srcset(name, w)}" sizes="{sizes}" '
            f'width="{base}" height="{h}" alt="{esc(alt)}" {load}decoding="async"{extra}>')

# ---- hero
hero = []
for n, h in enumerate(m['hero']):
    f, ws = h['id'], h['w']; c = esc(HERO_CAPTIONS[f]); big = ws[-1]
    hero.append(
        f'<img class="slide{" is-active" if n == 0 else ""}" src="img/hero-{f}-{big}.webp" '
        f'srcset="{srcset("hero-" + f, ws)}" sizes="(min-width: 960px) 40vw, 92vw" '
        f'width="{big}" height="{round(big * 5 / 4)}" alt="{c}" data-caption="{c}" '
        f'{"fetchpriority=\"high\"" if n == 0 else "loading=\"lazy\""} decoding="async">')
h0 = m['hero'][0]
dots = ('<span class="hero__dots">' + ''.join(
    f'<button type="button" class="hero__dot{" is-active" if n == 0 else ""}" data-slide-to="{n}" '
    f'aria-label="Снимка {n + 1} от {len(m["hero"])}"{" aria-current=\"true\"" if n == 0 else ""}><span></span></button>'
    for n in range(len(m['hero']))) + '</span>')
band = '\n      '.join(f'<li>{esc(w)}<svg class="ic" aria-hidden="true"><use href="#i-spark"/></svg></li>' for w in BAND)
preload = (f'<link rel="preload" as="image" href="img/hero-{h0["id"]}-{h0["w"][-1]}.webp" '
           f'imagesrcset="{srcset("hero-" + h0["id"], h0["w"])}" imagesizes="(min-width: 960px) 40vw, 92vw">')

# ---- bento tiles in "Витрината": (image, filter, chalk tag, title, text, size)
TILES = [
    ('tile-vitrine', 'vitrine', 'всеки ден', 'Витрината', 'Цели торти, макарони, тарталети и дребни сладки — изберете на място.', 'big'),
    ('tile-slices', 'slices', 'на парче', 'Торти на парче', 'Шоколадови, плодови и кремови — с кафе или фреш.', ''),
    ('tile-cakes', 'cakes', 'цели торти', 'Цели торти', 'Фисташка с малини, плодова, шоколадова.', ''),
    ('tile-custom', 'custom', 'по поръчка', 'Торти по поръчка', 'С име, число и украса за вашия празник.', ''),
    ('tile-drinks', 'vitrine', 'фреш и кафе', 'Фреш, фрапе и кафе', 'Прясно изцеден портокал, фрапе и капучино.', ''),
    ('tile-savoury', 'vitrine', 'солено', 'Нещо солено', 'За закуска или между две кафета.', ''),
]
tiles = []
for name, flt, tag, title, text, size in TILES:
    href = '#poruchka' if flt == 'custom' else '#galeriya'
    attr = '' if flt == 'custom' else f' data-filter-link="{flt}"'
    sizes = '(min-width: 960px) 62vw, 92vw' if size == 'big' else '(min-width: 960px) 30vw, 46vw'
    cls = 'tile reveal' + (' tile--big' if size else '')
    tiles.append(
        f'<li class="{cls}"><a href="{href}"{attr}>'
        f'{single(name, "", sizes, cls="tile__img")}'
        f'<span class="chalk" aria-hidden="true">{tag}</span>'
        f'<span class="tile__body"><span class="tile__title">{title}</span>'
        f'<span class="tile__text">{text}</span></span>'
        f'<span class="tile__go" aria-hidden="true"><svg class="ic"><use href="#i-arrow"/></svg></span></a></li>')

# ---- custom cakes
custom_big = single('custom-big', 'Двуетажна торта в черно и злато с надпис „Честит юбилей“ и число 50',
                    '(min-width: 960px) 38vw, 86vw', cls='custom__big')
strip = []
for f in m['strip']:
    strip.append(f'<li><img src="img/strip-{f}-320.webp" width="320" height="320" alt="{esc(cap[f])}" loading="lazy" decoding="async"></li>')

# ---- gallery: round-robin the categories so "all" opens with variety
order = ['custom', 'cakes', 'slices', 'vitrine', 'party', 'place']
buckets = {c: [g for g in m['gallery'] if g['cat'] == c] for c in order}
mixed = []
while any(buckets.values()):
    for c in order:
        if buckets[c]: mixed.append(buckets[c].pop(0))
gal = []
for g in mixed:
    f = g['id']; c = esc(cap[f]); tw = g['tw']
    gal.append(
        f'<li class="gallery__item" data-cat="{g["cat"]}">'
        f'<a class="gallery__btn" href="img/{f}-f.webp" data-w="{g["fw"]}" data-h="{g["fh"]}" data-caption="{c}">'
        f'<span class="gallery__img"><img src="img/{f}-t-400.webp" srcset="{srcset(f + "-t", tw)}" '
        f'sizes="(min-width: 960px) 23vw, (min-width: 600px) 31vw, 46vw" width="400" height="500" alt="{c}" loading="lazy" decoding="async">'
        f'<span class="gallery__zoom" aria-hidden="true"><svg class="ic"><use href="#i-zoom"/></svg></span></span>'
        f'<span class="gallery__cap" aria-hidden="true">{c}</span></a></li>')

# ---- parties
party = (single('party-big', 'Дълга празнична маса в сладкарницата с розови етажерки със сладки', '(min-width: 960px) 34vw, 70vw', cls='party__big')
         + single('party-small-1', 'Арка от розови и лилави балони с торта', '(min-width: 960px) 16vw, 40vw', cls='party__small party__small--1')
         + single('party-small-2', 'Етажерка с целувки, тарталети и сладки', '(min-width: 960px) 16vw, 40vw', cls='party__small party__small--2'))

# ---- the place
place = (single('place-hall', 'Залата: цветни маси, сини и зелени столове и дървени сърца на стената', '(min-width: 960px) 40vw, 92vw', cls='place__a reveal reveal--img')
         + single('place-terrace', 'Остъклената тераса в слънчев ден', '(min-width: 960px) 20vw, 46vw', cls='place__b reveal reveal--img')
         + single('place-view', 'Торта и капучино на масата до прозореца, отвън се вижда Витоша', '(min-width: 960px) 20vw, 46vw', cls='place__c reveal reveal--img'))

visit = single('visit', 'Витрината и входът към остъклената тераса', '(min-width: 960px) 46vw, 92vw')

out = (src.replace('{{HERO_PRELOAD}}', preload)
          .replace('{{HERO}}', '\n        '.join(hero))
          .replace('{{HERO_DOTS}}', dots)
          .replace('{{BAND}}', band)
          .replace('{{HERO_FIRST_CAPTION}}', esc(HERO_CAPTIONS[h0['id']]))
          .replace('{{TILES}}', '\n      '.join(tiles))
          .replace('{{CUSTOM_BIG}}', custom_big)
          .replace('{{STRIP}}', '\n          '.join(strip))
          .replace('{{GALLERY}}', '\n      '.join(gal))
          .replace('{{PARTY}}', party)
          .replace('{{PLACE}}', place)
          .replace('{{VISIT}}', visit))
assert '{{' not in out
open('index.html', 'w', encoding='utf-8').write(out)
print('index.html', len(out) // 1024, 'KB,', len(gal), 'gallery items')
