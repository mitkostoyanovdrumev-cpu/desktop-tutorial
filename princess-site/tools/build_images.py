"""Build responsive WebP images for the Princess site from materials/photos.

Run from princess-site/:  python3 tools/build_images.py
Most Facebook photos are ~400 px (cut from screenshots), so they only get a 400 px
thumbnail; bigger sizes are made only when the source is big enough.
"""
import json, os
from PIL import Image, ImageOps

SRC = 'materials/photos'
OUT = 'img'
os.makedirs(OUT, exist_ok=True)

# Gallery: (file, category, crop centre y for the 4:5 thumbnail)
GALLERY = [
    # cakes made to order (Facebook)
    *[(f, 'custom', .5) for f in ('fb-custom-02-yubilei-50', 'fb-custom-01-ani-70', 'fb-custom-05-ribar',
                                 'fb-custom-03-tanya-60', 'fb-custom-06-pogacha-liya', 'fb-custom-04-zlatna-svatba')],
    # whole cakes (Facebook)
    *[(f, 'cakes', .5) for f in ('fb-cake-01-pistachio-side', 'fb-cake-04-fruit-top', 'fb-cake-06-blueberry-40',
                                'fb-cake-08-biscoff', 'fb-cake-07-coconut', 'fb-cake-05-fruit-side',
                                'fb-cake-03-pistachio-top', 'fb-cake-09-chocolate', 'fb-cake-02-pistachio-side')],
    # slices (Google)
    *[(f'cake-slice-{n:02d}', 'slices', cy) for n, cy in ((1, .55), (3, .5), (6, .5), (7, .6), (2, .5),
                                                          (4, .62), (5, .6), (9, .6), (10, .5))],
    ('fb-detail-slice-cappuccino', 'slices', .5),
    # the display case & what's in it
    *[(f'vitrine-{n:02d}', 'vitrine', .55) for n in (1, 2, 4, 3)],
    ('savoury-01', 'vitrine', .5), ('drinks-01', 'vitrine', .55), ('fb-detail-sugar-free-icecream', 'vitrine', .5),
    ('drinks-03', 'vitrine', .6),
    # parties (Facebook)
    *[(f, 'party', .5) for f in ('fb-party-01-table', 'fb-party-02-balloons', 'fb-party-03-dessert-stand')],
    # the place
    ('terrace-view-01', 'place', .55), ('interior-04', 'place', .5), ('fb-detail-interior-tables', 'place', .5),
    ('drinks-02', 'place', .5), ('interior-01', 'place', .55), ('interior-02', 'place', .5),
    ('interior-03', 'place', .45), ('fb-detail-bar-shelf', 'place', .5), ('vitrine-05', 'place', .55),
    ('fb-brand-princess-jar', 'place', .5),
]

# Hero slides, 4:5 crops: (file, centre x, centre y). The sharpest, most festive photo opens.
HERO = [('fb-custom-01-ani-70', .5, .5), ('vitrine-01', .42, .5), ('cake-slice-06', .6, .5)]

# Single images: name -> (file, ratio w/h or None for a box crop, centre or box, widths)
SINGLES = {
    # bento tiles in "Витрината": one big landscape tile and five small ones
    'tile-vitrine':  ('vitrine-02', 3 / 2, (.5, .5), (640, 1000, 1400)),
    'tile-slices':   ('cake-slice-03', 4 / 3, (.5, .5), (480, 800)),
    'tile-cakes':    ('fb-cake-01-pistachio-side', 4 / 3, (.5, .5), (400,)),
    'tile-custom':   ('fb-custom-06-pogacha-liya', 4 / 3, (.5, .38), (400,)),
    'tile-drinks':   ('drinks-01', 4 / 3, (.5, .55), (480, 800)),
    'tile-savoury':  ('savoury-01', 4 / 3, (.5, .5), (480, 800)),
    'custom-big':    ('fb-custom-02-yubilei-50', 4 / 5, (.5, .55), (600, 810)),
    'party-big':     ('fb-party-01-table', 3 / 4, (.5, .55), (600, 810)),
    'party-small-1': ('fb-party-02-balloons', 1.0, (.5, .5), (400,)),
    'party-small-2': ('fb-party-03-dessert-stand', 1.0, (.5, .5), (400,)),
    'place-terrace': ('terrace-view-01', 4 / 5, (.5, .55), (600, 810)),
    'place-hall':    ('interior-04', 4 / 3, (.5, .5), (600, 1000)),
    'place-view':    ('cake-slice-07', 1.0, (.5, .4), (400, 720)),
    'visit':         ('vitrine-04', 4 / 3, (.55, .55), (600, 1000)),
}
CUSTOM_STRIP = ['fb-custom-03-tanya-60', 'fb-custom-04-zlatna-svatba', 'fb-custom-05-ribar', 'fb-cake-06-blueberry-40']

def load(f):
    return ImageOps.exif_transpose(Image.open(f'{SRC}/{f}.jpg')).convert('RGB')

def crop_ratio(im, ratio, cx=.5, cy=.5):
    W, H = im.size
    if W / H > ratio: w, h = round(H * ratio), H
    else: w, h = W, round(W / ratio)
    l = min(max(round(cx * W - w / 2), 0), W - w)
    t = min(max(round(cy * H - h / 2), 0), H - h)
    return im.crop((l, t, l + w, t + h))

def save(im, name, widths, quality=80, min_first=True):
    """Save each width that the source can fill; the first width is always made
    (a small upscale at most) so every image has a file to point at."""
    made = []
    for n, w in enumerate(widths):
        if w > im.width * 1.02 and not (n == 0 and min_first): continue
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(f'{OUT}/{name}-{w}.webp', 'WEBP', quality=quality, method=6)
        made.append(w)
    # source sits between two sizes: also keep it at its own width so nothing is wasted
    if made and im.width >= 520 and max(made) < im.width * .94:
        im.save(f'{OUT}/{name}-{im.width}.webp', 'WEBP', quality=quality, method=6)
        made.append(im.width)
    return made

manifest = {'gallery': [], 'hero': [], 'singles': {}, 'strip': []}
for f, cat, cy in GALLERY:
    im = load(f)
    t = crop_ratio(im, 4 / 5, cy=cy)
    tw = save(t, f'{f}-t', (400, 720))
    full = im.copy(); full.thumbnail((1600, 1600))
    full.save(f'{OUT}/{f}-f.webp', 'WEBP', quality=82, method=6)
    manifest['gallery'].append({'id': f, 'cat': cat, 'tw': tw, 'fw': full.width, 'fh': full.height})

for f, cx, cy in HERO:
    im = crop_ratio(load(f), 4 / 5, cx, cy)
    ws = save(im, f'hero-{f}', (560, 800))
    manifest['hero'].append({'id': f, 'w': ws})

for name, (f, ratio, (cx, cy), widths) in SINGLES.items():
    im = crop_ratio(load(f), ratio, cx, cy)
    ws = save(im, name, widths)
    manifest['singles'][name] = {'w': ws, 'ratio': round(im.width / im.height, 4)}

for f in CUSTOM_STRIP:
    im = crop_ratio(load(f), 1.0)
    save(im, f'strip-{f}', (320,))
    manifest['strip'].append(f)

json.dump(manifest, open('tools/images.json', 'w'), indent=1)
total = sum(os.path.getsize(f'{OUT}/{x}') for x in os.listdir(OUT))
print(len(os.listdir(OUT)), 'files,', round(total / 1e6, 1), 'MB,', len(GALLERY), 'gallery photos')
