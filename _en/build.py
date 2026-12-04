# -*- coding: utf-8 -*-
"""Build the English site: python3 _en/build.py

Product content is read from the Chinese site's build data (see data.py), so run this after every change
to Chinese products or industry product lists.
"""
import glob, json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data
data.check()
import pages, pages2
from pages import PAGES, INDEX
from layout import SITE

EN = data.EN
CN = data.CN

# ---- intro animation (same as the Chinese site, English name) ----
css = open(f'{CN}/home.css', encoding='utf8').read().splitlines()
intro_css = [l for l in css if l.startswith(('html.qi-lock', '#qlintro', '@keyframes qi')) or l.startswith('@media(max-width:600px){#qlintro')]
intro_css = '\n'.join(intro_css).replace('"Noto Serif SC","Songti SC",serif', 'Inter,Arial,sans-serif').replace('"Noto Serif SC"', 'Inter').replace('"Barlow Condensed"', 'Inter')
base = open(f'{EN}/assets/en.css', encoding='utf8').read().split('/* intro (generated) */')[0].rstrip()
open(f'{EN}/assets/en.css', 'w', encoding='utf8').write(base + '\n\n/* intro (generated) */\n' + intro_css +
    '\n#qlintro h2{font-family:Inter,Arial,sans-serif!important;font-weight:750!important;letter-spacing:-.01em!important}\n#qlintro .qi-step em{font-family:Inter,Arial,sans-serif!important;letter-spacing:0!important}\n')
js = open(f'{EN}/intro.js', encoding='utf8').read() if os.path.exists(f'{EN}/intro.js') else open(f'{EN}/assets/intro.js', encoding='utf8').read()
js = js.replace('Math.min(62, W / 15)', 'Math.min(52, W < 560 ? W / 13 : W / 26)').replace("'560 ' + fs", "'750 ' + fs").replace("'560 60px \"Fraunces\"'", "'750 60px Inter'").replace('"Fraunces"', 'Inter')
open(f'{EN}/assets/intro.js', 'w', encoding='utf8').write(js)

# ---- pages ----
pages.home(); pages.products()
for l in data.LINES:
    pages.line_page(l)
pages.applications()
for i in data.INDUSTRIES:
    pages.industry_page(i)
for f in ('about', 'history', 'manufacturing', 'quality', 'rd', 'lab', 'patents', 'news_pages', 'insights', 'faq', 'glossary',
          'downloads', 'contact', 'sample', 'privacy', 'sitemap_page', 'notfound'):
    getattr(pages2, f)()
pages2.search()
PAGES['search.html'] = PAGES['search.html'].replace('__INDEX__', json.dumps(INDEX, ensure_ascii=False))

# remove pages from the previous version, then write
for f in glob.glob(f'{EN}/*.html'):
    os.remove(f)
for name, html in PAGES.items():
    open(f'{EN}/{name}', 'w', encoding='utf8').write(html)
for old in ('site.css', 'page.css', 'theme-v4.css', 'v5.css', 'home.css', 'site.js', 'intro.js', 'en.css'):
    if os.path.exists(f'{EN}/{old}'):
        os.remove(f'{EN}/{old}')

# ---- images: same files as the Chinese site ----
os.makedirs(f'{EN}/img', exist_ok=True)
shutil.copytree(f'{CN}/img', f'{EN}/img', dirs_exist_ok=True)

# ---- sitemap.xml ----
urls = ''.join(f'<url><loc>{SITE}/{"" if n == "index.html" else n}</loc><changefreq>monthly</changefreq><priority>{"1.0" if n == "index.html" else "0.8" if n.startswith(("p-", "a-", "products", "applications")) else "0.6"}</priority></url>'
               for n in sorted(PAGES) if n not in ('404.html', 'search.html'))
open(f'{EN}/sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')

# ---- checks ----
bad = []
for name, html in PAGES.items():
    for h in re.findall(r'(?:href|src)="([^"#?:]+?)(?:[?#][^"]*)?"', html):
        if h.startswith(('http', 'mailto', 'tel', 'data:', '//')):
            continue
        if not os.path.exists(f'{EN}/{h}'):
            bad.append((name, h))
print('pages:', len(PAGES), '| search entries:', len(INDEX))
print('broken links:', sorted(set(bad))[:30] if bad else 0)
cjk = [n for n, h in PAGES.items() if re.search(r'[一-鿿]', re.sub(r'<a[^>]*lang="zh-CN"[^>]*>.*?</a>|强纶', '', h, flags=re.S))]
print('pages with Chinese text (besides the 中文 link):', cjk)
red = [(n, m) for n, h in PAGES.items() for m in re.findall(r'(?i)aerospace|aviation|military|launch vehicle|long march|AECC|first in China|No\. ?1(?!\d)|world-leading|leading position', h)]
print('red-line words:', red[:20] if red else 0)

# ---- llms.txt (generated from the same data) ----
lines = '\n'.join(f'- {l["name"]}: ' + ', '.join(p['name'] for p in l['products']) + f' — {SITE}/{l["file"]}' for l in data.LINES)
inds = '\n'.join(f'- {i["name"]} — {SITE}/{i["file"]}' for i in data.INDUSTRIES)
open(f'{EN}/llms.txt', 'w', encoding='utf8').write(f'''# Fujian QL Metal Fiber Co., Ltd. (QL Metal Fiber)

> Metal fiber manufacturer founded in 2002 in Longyan, Fujian, China; listed on NEEQ (stock code 872336). National High-Tech Enterprise and national specialized and sophisticated "Little Giant" enterprise. Makes metal fiber and yarn, high-temperature metal fiber products, sintered metal fiber felt, filter elements and filtration & separation equipment in-house.

## Key facts
- Founded December 2002; NEEQ listing 2017 (872336)
- 62 granted patents; co-drafted 5 national standards and 1 industry standard (GB/T 20100, GB/T 17492, GB/T 21648, GB/T 45969, GB/T 5330, JB/T 13511)
- ISO 9001, ISO 14001 and ISO 45001 certified
- QL New Materials Innovation Institute: provincial new-type R&D institution
- Address: No. 11 Huangbang Road, Economic and Technological Development Zone, Dongxiao Town, Longyan, Fujian, China
- Email: hcq@jl-jiber.com · Phone: +86 153 5992 7344 / +86 597 2799968

## Product lines
{lines}

## Applications
{inds}

## Main pages
- Products: {SITE}/products.html
- Applications: {SITE}/applications.html
- Manufacturing: {SITE}/manufacturing.html
- Quality & Certifications: {SITE}/quality.html
- R&D Center: {SITE}/rd.html
- FAQ: {SITE}/faq.html
- Contact / Request a quote: {SITE}/contact.html

Chinese website: https://qianglun.netlify.app/
''')
