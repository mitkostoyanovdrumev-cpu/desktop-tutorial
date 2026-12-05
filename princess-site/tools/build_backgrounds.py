"""Blurred photos used behind the dark sections (hero, custom cakes, reviews).

Run from princess-site/:  python3 tools/build_backgrounds.py
The blur is baked in, so the browser only scales a small image.
"""
from PIL import Image, ImageFilter, ImageOps

# output name: (photo in materials/photos/, crop box as fractions l, t, r, b)
BACKGROUNDS = {
    'bg-hero': ('fb-custom-01-ani-70', (0, 0, 1, 1)),        # gold lights behind the birthday cake
    'bg-custom': ('fb-custom-02-yubilei-50', (0, .3, 1, 1)), # the black and gold jubilee cake
    'bg-reviews': ('terrace-view-01', (0, 0, 1, .75)),       # sunny glass terrace
}

for name, (src, (l, t, r, b)) in BACKGROUNDS.items():
    im = ImageOps.exif_transpose(Image.open(f'materials/photos/{src}.jpg')).convert('RGB')
    W, H = im.size
    im = im.crop((round(l * W), round(t * H), round(r * W), round(b * H)))
    im.thumbnail((900, 900))
    im = im.filter(ImageFilter.GaussianBlur(10))
    im.save(f'img/{name}.webp', 'WEBP', quality=70, method=6)
    print(name, im.size)
