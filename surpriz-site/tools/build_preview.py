"""Pack index.html into ONE self-contained file (fonts, CSS, JS, images inlined).

Run from surpriz-site/:  python3 tools/build_preview.py [input.html] [output.html]
Default: index.html -> preview/surpriz-preview.html  (open it directly in any browser)
"""
import base64, os, re, sys

MIME = {'.webp': 'image/webp', '.woff2': 'font/woff2', '.jpg': 'image/jpeg'}

def data_uri(path):
    ext = os.path.splitext(path)[1]
    return f'data:{MIME[ext]};base64,' + base64.b64encode(open(path, 'rb').read()).decode()

SRC = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'preview/surpriz-preview.html'
html = open(SRC, encoding='utf-8').read()

# CSS: inline both files, turn font and background-image urls into data URIs
css = open('css/tokens.css').read() + '\n' + open('css/site.css').read()
css = re.sub(r'url\("\.\./((?:fonts|img)/[^"]+)"\)', lambda m: f'url("{data_uri(m.group(1))}")', css)
html = html.replace('<link rel="stylesheet" href="css/tokens.css">\n<link rel="stylesheet" href="css/site.css">',
                    f'<style>\n{css}\n</style>')
# drop preloads (everything is inline now)
html = re.sub(r'<link rel="preload"[^>]*>\n', '', html)

# JS
js = open('js/site.js').read()
html = html.replace('<script src="js/site.js" defer></script>', f'<script>\n{js}\n</script>')

# Images: one good size per image, no srcset
def pick(src):
    # hero 900, thumbs 720, details 1000, storefront 1100 — all already the larger variants
    return (src.replace('-560.webp', '-900.webp').replace('-1280.webp', '-900.webp')
               .replace('-t-400.webp', '-t-720.webp').replace('detail-traveller-600', 'detail-traveller-600')
               .replace('storefront-600', 'storefront-1100'))
html = re.sub(r'\s(?:srcset|sizes)="[^"]*"', '', html)
html = re.sub(r'src="(img/[^"]+)"', lambda m: f'src="{data_uri(pick(m.group(1)))}"', html)
html = re.sub(r'href="(img/[^"]+)"', lambda m: f'href="{data_uri(m.group(1))}"', html)
assert 'img/' not in html and 'fonts/' not in html and 'css/' not in html, 'unresolved local path'

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(html)
print(OUT, round(os.path.getsize(OUT) / 1e6, 1), 'MB')
