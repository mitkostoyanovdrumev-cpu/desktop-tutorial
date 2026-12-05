"""Pack index.html into ONE self-contained file (fonts, CSS, JS, images inlined).

Run from princess-site/:  python3 tools/build_preview.py [input.html] [output.html]
Default: index.html -> preview/princess-preview.html  (open it directly in any browser)
"""
import base64, os, re, sys

MIME = {'.webp': 'image/webp', '.woff2': 'font/woff2', '.jpg': 'image/jpeg'}
MAX_W = 820  # one size per image: the largest srcset candidate up to this width

def data_uri(path):
    ext = os.path.splitext(path)[1]
    return f'data:{MIME[ext]};base64,' + base64.b64encode(open(path, 'rb').read()).decode()

SRC = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'preview/princess-preview.html'
html = open(SRC, encoding='utf-8').read()

# CSS: inline both files, turn font and background-image urls into data URIs
css = open('css/tokens.css').read() + '\n' + open('css/site.css').read()
css = re.sub(r'url\("\.\./((?:fonts|img)/[^"]+)"\)', lambda m: f'url("{data_uri(m.group(1))}")', css)
links = '<link rel="stylesheet" href="css/tokens.css">\n<link rel="stylesheet" href="css/site.css">'
assert links in html
html = html.replace(links, f'<style>\n{css}\n</style>')
html = re.sub(r'<link rel="preload"[^>]*>\n', '', html)  # everything is inline now

# JS
tag = '<script src="js/site.js" defer></script>'
assert tag in html
html = html.replace(tag, f'<script>\n{open("js/site.js").read()}\n</script>')

# Images: pick one size from each srcset, then drop srcset/sizes
def one_img(m):
    t = m.group(0)
    ss = re.search(r'srcset="([^"]+)"', t)
    if ss:
        cands = [(int(w), u) for u, w in re.findall(r'(\S+) (\d+)w', ss.group(1))]
        fit = [c for c in cands if c[0] <= MAX_W] or [min(cands)]
        t = re.sub(r'src="[^"]+"', f'src="{max(fit)[1]}"', t, count=1)
    return re.sub(r'\s(?:srcset|sizes)="[^"]*"', '', t)
html = re.sub(r'<img\b[^>]*>', one_img, html)
html = re.sub(r'src="(img/[^"]+)"', lambda m: f'src="{data_uri(m.group(1))}"', html)
html = re.sub(r'href="(img/[^"]+)"', lambda m: f'href="{data_uri(m.group(1))}"', html)
assert not re.search(r'"(?:img|fonts|css|js)/', html), 'unresolved local path'

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(html)
print(OUT, round(os.path.getsize(OUT) / 1e6, 1), 'MB')
