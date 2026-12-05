"""Build an anonymous DEMO of the design: same site, but no shop name, address,
phone, email, social links or reviewer names, no photo that shows the shop's
name, and a strip saying it is a demo. This is the only version meant to be
shared as a link before the owner agrees.

Run from princess-site/ after build_html.py:  python3 tools/build_demo.py
Output: demo/index.html (one self-contained file)
"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter

html = open('index.html', encoding='utf-8').read()

NAME = 'Вашето име'
STREET = 'ул. „Примерна“ №1'

R = [
    # name and page meta
    ('<title>Сладкарница „Принцес“ — торти, кафе и торти по поръчка в Овча купел, София</title>',
     '<title>Демо: уебсайт за сладкарница</title>'),
    ('Квартална сладкарница в Овча купел 2, София:', 'Демо на уебсайт за квартална сладкарница:'),
    ('aria-label="Сладкарница „Принцес“ — към началото"', 'aria-label="Вашата сладкарница — към началото"'),
    ('<span class="brand__name">Принцес</span>', f'<span class="brand__name">{NAME}</span>'),
    ('<span class="brand__tag">сладкарница · Овча купел</span>', '<span class="brand__tag">сладкарница · София</span>'),
    ('<p class="site-footer__giant" aria-hidden="true">Принцес</p>',
     f'<p class="site-footer__giant" aria-hidden="true">{NAME}</p>'),
    ('Сладкарница · Овча купел 2, София', 'Сладкарница · София'),
    # address
    ('бул. „Президент Линкълн“ 116, Овча купел 2</p>', f'{STREET}, София</p>'),
    ('при нас на бул. „Президент Линкълн“ 116 — готова', 'при нас в сладкарницата — готова'),
    ('<figcaption>Витрината ни на бул. „Президент Линкълн“ 116</figcaption>',
     '<figcaption>Витрината и изходът към терасата</figcaption>'),
    ('бул. „Президент Линкълн“ 116<br>ж.к. Овча купел 2, 1632 София', f'{STREET}<br>София'),
    ('бул. „Президент Линкълн“ 116, ж.к. Овча купел 2, 1632 София', f'{STREET}, София'),
    # phone, email, links (the top bar on a 320px phone has room only for a short word)
    ('<p><a href="tel:+359899045001"><svg class="ic" aria-hidden="true"><use href="#i-phone"/></svg> 089 904 5001</a></p>',
     '<p><a href="#kontakti"><svg class="ic" aria-hidden="true"><use href="#i-phone"/></svg> Телефон</a></p>'),
    ('tel:+359899045001', '#kontakti'),
    ('089 904 5001', 'Вашият телефон'),
    ('princess116ltvb@gmail.com', 'info@example.com'),
    ('facebook.com/princessovchakupel</a>', 'facebook.com/вашата-страница</a>'),
    ('href="https://www.facebook.com/princessovchakupel/" target="_blank" rel="noopener"', 'href="#kontakti"'),
    ('href="https://maps.google.com/?cid=10624469208289813075" target="_blank" rel="noopener"', 'href="#kontakti"'),
    # reviews: initials only, no staff names or neighbourhood
    ('Най-добрата сладкарница в Овча купел.', 'Най-добрата сладкарница в квартала.'),
    ('което ни обслужи (Дени), беше', 'което ни обслужи, беше'),
    ('<figcaption>Петя <span>', '<figcaption>П. <span>'),
    ('<p class="quote__by">Ivy <span>', '<p class="quote__by">I. <span>'),
    ('<p class="quote__by">Валентин <span>', '<p class="quote__by">В. <span>'),
    ('<p class="quote__by">Анна <span>', '<p class="quote__by">А. <span>'),
    ('<p class="quote__by">Станимира <span>', '<p class="quote__by">С. <span>'),
]
for a, b in R:
    if a not in html:
        sys.exit(f'not found: {a[:70]}')
    html = html.replace(a, b)

n = 0
def fine(m):
    global n; n += 1
    return '<p>Демо на дизайн за квартална сладкарница. Името, адресът и данните за контакт са примерни.</p>'
html = re.sub(r'<p>Концепция за нов уебсайт[^<]*</p>', fine, html)
if n != 1:
    sys.exit('footer fine print not found')

# photos that show the shop's name: the branded jar, and table flyers with the name
# and address. They leave the demo gallery.
DROP = ['fb-brand-princess-jar', 'cake-slice-02', 'cake-slice-09', 'drinks-03', 'vitrine-05']
for d in DROP:
    pat = rf'\s*<li class="gallery__item"[^\n]*?href="img/{d}-f\.webp".*?</li>'
    html, k = re.subn(pat, '', html)
    if k != 1:
        sys.exit(f'gallery item not removed: {d}')

# the balloon photo has the name mirrored on the glass door: blur that corner
BLUR = {  # file: box (left, top, right, bottom) in its own pixels
    'party-small-1-400.webp': (4, 54, 112, 132),
    'fb-party-02-balloons-f.webp': (6, 56, 112, 132),
    'fb-party-02-balloons-t-400.webp': (0, 74, 84, 162),
}
os.makedirs('img/demo', exist_ok=True)
for f, box in BLUR.items():
    if f'img/{f}' not in html:
        sys.exit(f'not used: {f}')
    im = Image.open(f'img/{f}').convert('RGB')
    soft = im.filter(ImageFilter.GaussianBlur(9))
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius=14, fill=255)
    im.paste(soft, (0, 0), mask.filter(ImageFilter.GaussianBlur(5)))
    im.save(f'img/demo/{f}', quality=82, method=6)
    html = html.replace(f'img/{f}', f'img/demo/{f}')

# demo strip at the very top; the long name gets a smaller footer wordmark
bar = '<div class="demo-bar" role="note">Демо на дизайна · името, адресът и контактите са примерни</div>\n'
if html.count('<div class="topbar">') != 1:
    sys.exit('topbar not found')
html = html.replace('<div class="topbar">', bar + '<div class="topbar">', 1)
html = html.replace('</head>', '<style>.demo-bar{background:#2B1A16;color:#F2D79A;text-align:center;'
                    'font:600 .8125rem/1.4 var(--f-text);letter-spacing:.04em;padding:8px 16px;'
                    'border-bottom:1px solid rgba(233,199,123,.25)}'
                    '.site-footer__giant{font-size:clamp(3rem,12.5vw,10.5rem)}</style>\n</head>', 1)

BAD = ['Принцес', 'ПРИНЦЕС', 'Princess', 'princess', 'Линкълн', 'Овча', '1632', '899045001', '904 5001',
       'gmail', 'cid=', 'Петя', 'Валентин', 'Станимира', 'Дени', 'Ivy', 'Анна', 'Горна', 'Концепция']
for bad in BAD:
    if bad in html:
        sys.exit(f'still in demo: {bad}')

open('demo.index.html', 'w', encoding='utf-8').write(html)
try:
    subprocess.run([sys.executable, 'tools/build_preview.py', 'demo.index.html', 'demo/index.html'], check=True)
finally:
    os.remove('demo.index.html')

# the CSS and JS are inlined above: drop the name from their header comments, then check the final file
out = open('demo/index.html', encoding='utf-8').read().replace('Сладкарница „Принцес“ — ', '')
text = re.sub(r'data:[^"\')]+', '', out)  # ignore embedded image bytes
for bad in BAD:
    if bad in text:
        sys.exit(f'still in demo: {bad}')
open('demo/index.html', 'w', encoding='utf-8').write(out)
print('demo clean')
