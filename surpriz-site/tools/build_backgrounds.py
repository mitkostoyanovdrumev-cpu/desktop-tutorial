"""Blurred cake photos used as section backgrounds (hero, craft, reviews).

Run from surpriz-site/:  python3 tools/build_backgrounds.py
The blur is baked in, so the browser only scales a small image (no CSS filter).
"""
from PIL import Image, ImageFilter, ImageOps

# output name: (source photo in materials/photos/, crop box as fractions l, t, r, b)
# Crops keep only the cakes: most photos have a grey wall that turns dull when blurred.
BACKGROUNDS = {
    'bg-hero': ('sugar-flowers-01', (0, 0, 1, 1)),
    'bg-craft': ('wedding-08', (0, .3, 1, 1)),
    'bg-reviews': ('wedding-13', (0, .3, 1, 1)),
}

for name, (src, (l, t, r, b)) in BACKGROUNDS.items():
    im = ImageOps.exif_transpose(Image.open(f'materials/photos/{src}.jpg')).convert('RGB')
    W, H = im.size
    im = im.crop((round(l * W), round(t * H), round(r * W), round(b * H)))
    im.thumbnail((900, 900))
    im = im.filter(ImageFilter.GaussianBlur(10))
    im.save(f'img/{name}.webp', 'WEBP', quality=70, method=6)
    print(name, im.size)
