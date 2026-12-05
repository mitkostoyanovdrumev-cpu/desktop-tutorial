"""Build responsive WebP images for the site from materials/photos.

Run from surpriz-site/:  python3 tools/build_images.py
"""
import json, os
from PIL import Image, ImageOps

SRC = 'materials/photos'
OUT = 'img'
os.makedirs(OUT, exist_ok=True)

# Gallery: (file, category). Original designs only.
GALLERY = [
    *[(f'wedding-{n:02d}', 'wedding') for n in (22, 5, 9, 11, 14, 17, 18, 19, 4, 15, 13)],
    *[(f'kids-{n:02d}', 'kids') for n in (22, 4, 1, 17, 3, 5, 7, 11, 15, 27)],
    *[(f'celebration-{n:02d}', 'celebration') for n in (11, 10, 1, 3, 12, 8, 2)],
    ('sculpted-01', 'sculpted'), ('sculpted-03', 'sculpted'), ('corporate-02', 'sculpted'),
    ('sculpted-07', 'sculpted'), ('corporate-04', 'sculpted'), ('sculpted-05', 'sculpted'),
    ('corporate-05', 'sculpted'), ('sculpted-04', 'sculpted'),
    *[(f'sugar-flowers-{n:02d}', 'sugar') for n in (1, 5, 2, 4, 6, 8)],
    *[(f'sugar-figurines-{n:02d}', 'sugar') for n in (3, 1, 4, 2)],
]

# Hero slides: portrait 4:5 crops; (file, horizontal centre 0..1)
HERO = [('wedding-22', .50), ('sugar-flowers-01', .52), ('kids-22', .50), ('sugar-flowers-02', .55)]

# Detail crops: (name, file, box as fractions l,t,r,b)
DETAILS = {
    'detail-peony': ('sugar-flowers-01', (.14, .12, .80, .60)),
    'detail-traveller': ('sugar-figurines-03', (.38, .02, .74, .60)),
}

def save(im, name, widths, quality=78):
    out = []
    for w in widths:
        if w > im.width: continue
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        p = f'{OUT}/{name}-{w}.webp'
        r.save(p, 'WEBP', quality=quality, method=6)
        out.append(w)
    return out

def crop_ratio(im, ratio, cx=.5, cy=.5):
    """Crop to width/height ratio around a centre point."""
    W, H = im.size
    if W / H > ratio:
        w, h = round(H * ratio), H
    else:
        w, h = W, round(W / ratio)
    l = min(max(round(cx * W - w / 2), 0), W - w)
    t = min(max(round(cy * H - h / 2), 0), H - h)
    return im.crop((l, t, l + w, t + h))

def load(f):
    return ImageOps.exif_transpose(Image.open(f'{SRC}/{f}.jpg')).convert('RGB')

manifest = {'gallery': [], 'hero': [], 'details': {}}
for f, cat in GALLERY:
    im = load(f)
    thumb = crop_ratio(im, 4 / 5, cy=.55)
    save(thumb, f'{f}-t', (400, 720))
    full = im.copy(); full.thumbnail((1600, 1600))
    save(full, f'{f}-f', (full.width,), quality=80)
    manifest['gallery'].append({'id': f, 'cat': cat, 'fw': full.width, 'fh': full.height})

for f, cx in HERO:
    im = crop_ratio(load(f), 4 / 5, cx=cx, cy=.5)
    save(im, f'hero-{f}', (560, 900, 1280), quality=80)
    manifest['hero'].append(f)

for name, (f, (l, t, r, b)) in DETAILS.items():
    im = load(f); W, H = im.size
    c = im.crop((round(l * W), round(t * H), round(r * W), round(b * H)))
    save(c, name, (600, 1000), quality=80)
    manifest['details'][name] = c.size

sf = crop_ratio(load('storefront'), 3 / 2, cy=.6)
save(sf, 'storefront', (600, 1100))

json.dump(manifest, open('tools/images.json', 'w'), indent=1)
total = sum(os.path.getsize(f'{OUT}/{x}') for x in os.listdir(OUT))
print(len(os.listdir(OUT)), 'files,', round(total / 1e6, 1), 'MB')
