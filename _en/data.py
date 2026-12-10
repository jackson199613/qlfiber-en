# -*- coding: utf-8 -*-
"""Product and industry data for the English site, taken from the Chinese site's own build data.

Rule from the client (2026-12-04): product content on the English site must be identical to the
Chinese site — same product lines, same products, same descriptions, same industry → product mapping.
So nothing here is retyped: product lines, product names, descriptions and the industry product lists are
read from the Chinese build modules (_build/divisions.py, build_divisions_data.py, build_apps.py) and
translated segment by segment through the dictionary in _i18n/zh_en*.json. If the Chinese site changes a
product, the build stops and lists the new Chinese text that still needs an English version.
"""
import glob, json, os, re, sys

CN = '/home/claude/qianglun'
EN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(f'{CN}/_build')

D = {}
for f in sorted(glob.glob(f'{EN}/_i18n/zh_en*.json')):
    D.update(json.load(open(f, encoding='utf8')))
MISSING = []


def t(zh):
    zh = zh.strip()
    if zh in D:
        return D[zh]
    MISSING.append(zh)
    return zh


from divisions import DIVS                      # noqa: E402
from build_divisions_data import INTRO, CAT_DESC  # noqa: E402

# Short English line names used in navigation (the full names come from the Chinese category names)
SHORT = {"purify": "Filtration Systems", "machining": "Filter Elements", "media": "Sintered Felt",
         "yarn": "Fiber & Yarn", "thermo": "High-Temp Textiles"}
LINE_HERO = {"purify": "img/fts-site-02.webp", "machining": "img/hero-jl-pleat.webp", "media": "img/hero-jl-mesh.webp",
             "yarn": "img/yarn-fabric.webp", "thermo": "img/tg-belt.webp"}

LINES = []
for d in DIVS:
    LINES.append(dict(
        key=d['key'], file=d['file'], zh=d['cat'], name=t(d['cat']), short=SHORT[d['key']],
        desc=t(CAT_DESC[d['key']]), cover=d.get('cover', ''), hero=LINE_HERO[d['key']],
        products=[dict(id=p['id'], zh=p['name'], name=t(p['name']), img=p['img'],
                       intro=t(INTRO[(d['key'], p['id'])])) for p in d['products']]))
PBY = {(l['key'], p['id']): (l, p) for l in LINES for p in l['products']}


def _load_industries():
    """Execute only the data part of the Chinese build_apps.py (it writes pages further down)."""
    src = open(f'{CN}/_build/build_apps.py', encoding='utf8').read()
    cut = src.index('# 2026.12.04 甲方11.0 第3条')
    ns = {'__file__': f'{CN}/_build/build_apps.py'}
    code = src[:cut]
    code = code.replace('from layout import', '#').replace('from common import', '#').replace('sys.path.insert', '(lambda *a: None)')
    exec(compile(code, 'build_apps_data', 'exec'), ns)
    return ns['IND']


INDUSTRIES = []
for i in _load_industries():
    INDUSTRIES.append(dict(
        file=i['f'], zh=i['zh'], name=t(i['zh']), en_upper=i['en'],
        prods=[(k[0], k[1], t(k[2]) if len(k) > 2 else None) for k in i['prods']],
        over={(k[0], k[1]): dict(intro=t(k[3]) if len(k) > 3 else None, img=k[4] if len(k) > 4 else None) for k in i['prods']},
        img=i['img'], hero=i.get('hero') or i['img']))
IBY = {i['file']: i for i in INDUSTRIES}


def check():
    if MISSING:
        print('Chinese product text without an English version:')
        for m in dict.fromkeys(MISSING):
            print('   ', m)
        raise SystemExit(1)
