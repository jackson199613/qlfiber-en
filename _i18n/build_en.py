"""Build the English site from the Chinese site's pages.

Content parity is the rule (client, 2026-12-04): every English page is generated from the Chinese page with
the same structure, and every Chinese text segment is replaced through the dictionary in _i18n/zh_en*.json.
Look and feel are the English site's own: en.css is loaded last and overrides typography, colour and layout.

Usage:  python3 _i18n/build_en.py [path-to-chinese-repo]
Missing translations are listed in _i18n/missing.json and the build stops with a non-zero exit code.
"""
import re, glob, json, sys, os, shutil, html as H

CN = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/qianglun'
EN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CN_HOST, EN_HOST = 'https://qianglun.netlify.app', 'https://qlfiber-en.netlify.app'
CJK = re.compile(r'[　-〿一-鿿＀-￯]')

D = {}
for f in sorted(glob.glob(f'{EN}/_i18n/zh_en*.json')):
    D.update(json.load(open(f, encoding='utf8')))
missing = {}


def tr(t, where):
    """Translate one segment; keep surrounding whitespace."""
    core = t.strip()
    if not core or not CJK.search(core):
        return t
    if core in D:
        lead = t[:len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
        return lead + D[core] + trail
    missing.setdefault(core, where)
    return t


TOKEN = re.compile(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', re.S)
ATTR = re.compile(r'''(\s(?:alt|title|placeholder|content|aria-label|value|data-q|data-title|data-tag|data-v)=")([^"]*)(")''')
JSSTR = re.compile(r"'((?:[^'\\\n]|\\.)*[一-鿿](?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*[一-鿿](?:[^\"\\\n]|\\.)*)\"|`([^`]*[一-鿿][^`]*)`")


def tr_js(code, where):
    def one(m):
        q = "'" if m.group(1) is not None else ('"' if m.group(2) is not None else '`')
        t = m.group(1) if m.group(1) is not None else (m.group(2) if m.group(2) is not None else m.group(3))
        parts = re.split(r'(<[^>]+>|\$\{[^}]*\})', t)
        out = []
        for pt in parts:
            if pt.startswith('<') or pt.startswith('${'):
                out.append(pt)
            else:
                e = tr(pt, where)
                if q == "'": e = e.replace("\\'", "'").replace("'", "\\'")
                elif q == '"': e = e.replace('\\"', '"').replace('"', '\\"')
                out.append(e)
        return q + ''.join(out) + q
    return JSSTR.sub(one, code)


CMT = re.compile(r'/\*[^*]*\*+(?:[^/*][^*]*\*+)*/|(?<![:\'"\\])//[^\n]*')
POST = {'< 龙岩市实施“银发人才工程”行动方案 (试行)> 的通知》文件精神开展。':
        '"Longyan Action Plan for the Silver-Haired Talent Program (Trial)".',
        "k+'：'+v": "k+': '+v",
        '<h2>合作<em>研发</em></h2>': '<h2>Joint <em>R&amp;D</em></h2>',
        '强纶<em>最新动态</em>': 'Latest news <em>from QL</em>',
        '把<em>应用场景</em>告诉我们，<br>让工程师为您推荐合适的产品':
        'Tell us <em>your application</em>,<br>and our engineers will recommend the right product',
        '<td><b>大</b>，梯度孔提供深层纳污空间，升压慢、更换周期长</td>':
        '<td><b>Large</b>: gradient pores provide deep dirt-holding space, so pressure rises slowly and change intervals are long</td>'}


def drop_cjk_comments(code):
    """Remove /* */ and // comments that contain Chinese (build notes, not content)."""
    return CMT.sub(lambda m: '' if CJK.search(m.group(0)) else m.group(0), code)


FILTER_PAGES = set()


def tr_attr(name, val, where):
    # data-tag holds a space-separated list of filter tags; English tags contain spaces, so use '|'
    if 'data-tag' in name and CJK.search(val) and where in FILTER_PAGES:
        return '|'.join(tr(t, where) for t in val.split())
    return tr(val, where)


def tr_html(src, where):
    for k, v in POST.items():
        src = src.replace(k, v)
    if 'data-v="all"' in src:
        FILTER_PAGES.add(where)
    out = []          # list of [kind, text, translated]
    for tok in TOKEN.split(src):
        if not tok:
            continue
        if tok.startswith('<!--'):
            out.append(['c', tok if not CJK.search(tok) else '', False])     # drop Chinese build comments
        elif tok.startswith('<script'):
            out.append(['s', tr_js(drop_cjk_comments(tok), where), False])
        elif tok.startswith('<style'):
            out.append(['s', drop_cjk_comments(tok), False])
        elif tok.startswith('<'):
            out.append(['t', ATTR.sub(lambda m: m.group(1) + H.escape(tr_attr(m.group(1), H.unescape(m.group(2)), where), quote=True) + m.group(3), tok), False])
        else:
            raw = H.unescape(tok)
            if CJK.search(raw):
                out.append(['x', H.escape(tr(raw, where), quote=False), True])
            else:
                out.append(['x', tok, False])
    # Chinese needs no spaces between adjacent pieces (e.g. "一根纤维<br>到..."); English does.
    texts = [i for i, o in enumerate(out) if o[0] == 'x' and o[1].strip()]
    for a, b in zip(texts, texts[1:]):
        A, B = out[a], out[b]
        if not (A[2] or B[2]):
            continue
        if any(out[k][0] == 's' or re.match(r'</?(p|div|li|h\d|td|th|tr|ul|ol|dt|dd|section|article|header|footer|nav|option|button|figcaption|label)\b', out[k][1], re.I) for k in range(a + 1, b)):
            continue
        if A[1][-1:].isspace() or B[1][:1].isspace():
            continue
        if re.search(r'[A-Za-z0-9,;:!?)\]"%]$', A[1]) and re.match(r'[A-Za-z0-9("&]', B[1]):
            A[1] += ' '
    return ''.join(o[1] for o in out)


FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300..800'
         '&family=Fraunces:opsz,wght@9..144,300..700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')
FONTMAP = [('"Noto Serif SC","Songti SC",serif', '"Fraunces",Georgia,serif'), ('"Noto Serif SC"', '"Fraunces"'),
           ("'Noto Serif SC'", "'Fraunces'"), ('"Barlow Condensed"', '"Inter"'), ('"Barlow"', '"Inter"'),
           ('"Cormorant Garamond"', '"Fraunces"'), ('"Noto Sans SC"', '"Inter"'),
           ('var(--mono,ui-monospace,monospace)', '"JetBrains Mono",ui-monospace,monospace')]


def en_fonts(s):
    for a, b in FONTMAP:
        s = s.replace(a, b)
    return s


def en_chrome(s, page):
    s = s.replace('<html lang="zh-CN">', '<html lang="en">')
    s = s.replace(CN_HOST, EN_HOST)
    # phone numbers in international format for overseas visitors
    s = s.replace('tel:15359927344', 'tel:+8615359927344').replace('tel:05972799968', 'tel:+865972799968')
    s = re.sub(r'>(\s*)153 5992 7344', r'>\1+86 153 5992 7344', s).replace('>0597-2799968<', '>+86 597 2799968<')
    s = re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Noto[^"]*" rel="stylesheet">', FONTS, s)
    if 'en.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="en.css">\n</head>', 1)
    # language switch: English link on the Chinese site becomes a link back to the same Chinese page
    s = re.sub(r'<a href="https://qlfiber-en\.netlify\.app/"[^>]*class="en">[^<]*</a>',
               f'<a href="{CN_HOST}/{page}" class="en" lang="zh-CN" hreflang="zh-CN">中文</a>', s)
    s = s.replace(f'href="{EN_HOST}/" target="_blank" rel="noopener" class="en"', f'href="{CN_HOST}/{page}" class="en"')
    # hreflang alternates
    if 'hreflang="zh-CN" href=' not in s:
        alt = (f'<link rel="alternate" hreflang="en" href="{EN_HOST}/{page}">\n'
               f'<link rel="alternate" hreflang="zh-CN" href="{CN_HOST}/{page}">\n')
        s = s.replace('<link rel="canonical"', alt + '<link rel="canonical"', 1)
    return s


def main():
    pages = sorted(os.path.basename(f) for f in glob.glob(f'{CN}/*.html'))
    built = []
    for f in pages:
        src = open(f'{CN}/{f}', encoding='utf8').read()
        s = tr_html(src, f)
        s = en_fonts(en_chrome(s, f))
        open(f'{EN}/{f}', 'w', encoding='utf8').write(s)
        built.append(f)
    # shared assets: CSS as is, JS translated
    for a in ('site.css', 'page.css', 'theme-v4.css', 'v5.css', 'home.css'):
        open(f'{EN}/{a}', 'w', encoding='utf8').write(en_fonts(drop_cjk_comments(open(f'{CN}/{a}', encoding='utf8').read())))
    for a in ('site.js', 'intro.js'):
        js = open(f'{CN}/{a}', encoding='utf8').read()
        js = js.replace("'qlIntro7'", "'qlEnIntro8'")
        # intro: the fiber traces the English name; canvas text must match the HTML heading (weight, no hair spaces)
        js = js.replace("name.split('').join(String.fromCharCode(8202))", "name").replace("'900 ' + fs", "'560 ' + fs").replace("'900 60px \"Noto Serif SC\"'", "'560 60px \"Fraunces\"'").replace("tag.split(' ')", "tag.split('|')")
        open(f'{EN}/{a}', 'w', encoding='utf8').write(en_fonts(tr_js(drop_cjk_comments(js), a)))
    # images and other static files used by the Chinese site
    for d in ('img', 'video'):
        if os.path.isdir(f'{CN}/{d}'):
            shutil.copytree(f'{CN}/{d}', f'{EN}/{d}', dirs_exist_ok=True)
    for x in ['favicon.svg', 'favicon.ico'] + [os.path.basename(w) for w in glob.glob(f'{CN}/*.webp')]:
        if os.path.exists(f'{CN}/{x}'):
            shutil.copy(f'{CN}/{x}', f'{EN}/{x}')
    # sitemap.xml with the English host
    sm = open(f'{CN}/sitemap.xml', encoding='utf8').read().replace(CN_HOST, EN_HOST)
    open(f'{EN}/sitemap.xml', 'w', encoding='utf8').write(sm)
    json.dump(missing, open(f'{EN}/_i18n/missing.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    print(f'{len(built)} pages built; {len(missing)} segments missing a translation')
    left = [f for f in built if CJK.search(re.sub(r'<a [^>]*class="en"[^>]*>中文</a>|hreflang="zh-CN"', '', open(f'{EN}/{f}', encoding='utf8').read()))]
    print('pages still containing Chinese:', len(left), left)
    for a in ('site.js', 'intro.js', 'site.css', 'page.css', 'theme-v4.css', 'v5.css', 'home.css'):
        if CJK.search(open(f'{EN}/{a}', encoding='utf8').read()): print('  Chinese left in', a)
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
