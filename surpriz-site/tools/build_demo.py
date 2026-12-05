"""Build an anonymous DEMO of the design: same site, but no shop name, address,
phone, email, social links or storefront photo, and a strip saying it is a demo.
This is the only version meant to be shared as a link before the owner agrees.

Run from surpriz-site/ after build_html.py:  python3 tools/build_demo.py
Output: demo/index.html (one self-contained file)
"""
import re, subprocess, sys

html = open('index.html', encoding='utf-8').read()

R = [
    # name and page meta
    ('<title>Бутикови торти „Сюрприз“ — торти по поръчка в София</title>',
     '<title>Демо: уебсайт за ателие за торти</title>'),
    ('Ателие за бутикови торти в Модерно предградие, София.', 'Демо на уебсайт за ателие за торти.'),
    ('aria-label="Бутикови торти „Сюрприз“ — към началото"', 'aria-label="Вашето ателие — към началото"'),
    ('<span class="brand__name">Сюрприз</span>', '<span class="brand__name">Вашето име</span>'),
    # address
    ('ул. „Адам Мицкевич“ №3а<br>ж.к. Модерно предградие, 1360 София', 'ул. „Примерна“ №1<br>София'),
    ('ул. „Адам Мицкевич“ №3а, Модерно предградие, 1360 София', 'ул. „Примерна“ №1, София'),
    ('ул. „Адам Мицкевич“ 3а, Модерно предградие', 'ул. „Примерна“ 1, София'),
    ('в Модерно предградие', 'в София'),
    # phone, email, links
    ('tel:+359896776148', '#kontakti'),
    ('089 677 6148', 'Вашият телефон'),
    ('surprisebg@abv.bg', 'info@example.com'),
    ('facebook.com/TortiSurpriz</a>', 'facebook.com/вашата-страница</a>'),
    ('https://www.facebook.com/TortiSurpriz/', '#'),
    # storefront photo shows the real shop sign: use a cake photo instead
    ('<img src="img/storefront-1100.webp" srcset="img/storefront-600.webp 600w, img/storefront-1100.webp 1100w"',
     '<img src="img/wedding-13-f-1600.webp"'),
    ('alt="Входът на ателие „Сюрприз“ на ул. „Адам Мицкевич“ 3а"', 'alt="Мини торти с лилави цветя от захар"'),
    ('Ще ни познаете по витрината с розовото кексче.', 'Тук ще бъде снимка на вашето ателие.'),
    # reviewers: initials only
    ('— Адриян, отзив в Google', '— А., отзив в Google'),
    ('Боряна <span>', 'Б. <span>'), ('Емилия <span>', 'Е. <span>'), ('Даниел <span>', 'Д. <span>'),
    ('Галя <span>', 'Г. <span>'), ('Иво <span>', 'И. <span>'), ('Гери <span>', 'Г. <span>'),
]
for a, b in R:
    if a not in html:
        sys.exit(f'not found: {a[:60]}')
    html = html.replace(a, b)
html = re.sub(r'https://www\.google\.com/maps/search/\?[^"]*', '#kontakti', html)
html = re.sub(r'<p>Концепция за нов уебсайт[^<]*</p>',
              '<p>Демо на дизайн за ателие за торти. Името, адресът и данните за контакт са примерни.</p>', html)

# demo strip at the very top
bar = ('<div class="demo-bar" role="note">Демо на дизайна · името, адресът и контактите са примерни</div>\n')
html = html.replace('<div class="topbar">', bar + '<div class="topbar">', 1)
html = html.replace('</head>', '<style>.demo-bar{background:#2B2229;color:#F3ECF5;text-align:center;'
                    'font:600 .8125rem/1.4 var(--f-text);letter-spacing:.04em;padding:8px 16px}</style>\n</head>', 1)

for bad in ['Сюрприз', 'СЮРПРИЗ', 'Мицкевич', 'Модерно', '1360', '896776148', '677 6148', 'abv.bg',
            'TortiSurpriz', 'google.com/maps', 'storefront', 'Адриян', 'Боряна', 'Емилия']:
    if bad in html:
        sys.exit(f'still in demo: {bad}')

open('demo.index.html', 'w', encoding='utf-8').write(html)
subprocess.run([sys.executable, 'tools/build_preview.py', 'demo.index.html', 'demo/index.html'], check=True)
import os; os.remove('demo.index.html')

# the CSS and JS are inlined above: drop the name from their header comments, then check the final file
out = open('demo/index.html', encoding='utf-8').read().replace('Бутикови торти „Сюрприз“ — ', '')
text = re.sub(r'data:[^"\')]+', '', out)  # ignore embedded image bytes
for bad in ['Сюрприз', 'СЮРПРИЗ', 'Мицкевич', 'Модерно', '896776148', 'abv.bg', 'TortiSurpriz']:
    if bad in text:
        sys.exit(f'still in demo: {bad}')
open('demo/index.html', 'w', encoding='utf-8').write(out)
print('demo clean')
