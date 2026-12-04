"""Extract every Chinese text segment from the Chinese site's built pages, in reading order, with block context."""
import re, glob, json, sys, html as H
from html.parser import HTMLParser
CN = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/qianglun'
CJK = re.compile(r'[　-〿一-鿿＀-￯]')
BLOCK = {'p','li','h1','h2','h3','h4','h5','td','th','figcaption','dd','dt','label','button','option','a','span','div','title','summary','blockquote'}
JSSTR = re.compile(r"'((?:[^'\\\n]|\\.)*[一-鿿](?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*[一-鿿](?:[^\"\\\n]|\\.)*)\"|`([^`]*[一-鿿][^`]*)`")
ATTRS = ('alt','title','placeholder','content','aria-label','value','data-q','data-title','data-tag')
order = []; seen = {}
def add(t, ctx, f):
    t = t.strip()
    if not t or not CJK.search(t): return
    if t not in seen:
        seen[t] = len(order); order.append({'zh': t, 'ctx': ctx[:220] if ctx and ctx != t else '', 'page': f})
class P(HTMLParser):
    def __init__(s, f):
        super().__init__(convert_charrefs=True); s.f = f; s.stack = []; s.script = None; s.buf = []
    def handle_starttag(s, tag, attrs):
        if tag in ('script', 'style'): s.script = tag; return
        for k, v in attrs:
            if v and k in ATTRS: add(v, '', s.f)
        if tag in BLOCK: s.stack.append([tag, []])
    def handle_endtag(s, tag):
        if tag in ('script', 'style'): s.script = None; return
        if tag in BLOCK and s.stack:
            t, parts = s.stack.pop()
            ctx = ''.join(x for x, _ in parts)
            for x, _ in parts: add(x, ctx, s.f)
            if s.stack: s.stack[-1][1].extend(parts)
    def handle_data(s, d):
        if s.script == 'script':
            for m in JSSTR.finditer(d):
                t = m.group(1) or m.group(2) or m.group(3)
                if '<' in t:   # html inside a js string: split into text pieces
                    for piece in re.split(r'<[^>]+>|\$\{[^}]*\}', t): add(piece, re.sub('<[^>]+>', '', t), s.f + '#js')
                else:
                    for piece in re.split(r'\$\{[^}]*\}', t): add(piece, '', s.f + '#js')
            return
        if s.script: return
        if s.stack: s.stack[-1][1].append((d, None))
        else: add(d, '', s.f)
PRI = ['index.html','about.html','history.html','manufacturing.html','quality.html','honors.html','products.html','p-equipment.html','p-element.html','p-felt.html','p-yarn.html','p-fabric.html',
       'applications.html','a-filtration.html','a-textile.html','a-glass.html','a-burner.html','a-hydrogen.html','a-emi.html','a-other.html',
       'rd.html','lab.html','testing.html','patents.html','coop.html','achievements.html','selector.html','insights.html','faq.html','glossary.html',
       'news.html','contact.html','sample.html','jobs.html','job-detail.html','privacy.html','search.html','sitemap.html','404.html']
files = PRI + sorted(f.split('/')[-1] for f in glob.glob(CN + '/news-*.html')) + sorted(f.split('/')[-1] for f in glob.glob(CN + '/article-*.html'))
extra = sorted(set(f.split('/')[-1] for f in glob.glob(CN + '/*.html')) - set(files))
for f in files + extra:
    p = P(f); p.feed(open(f'{CN}/{f}', encoding='utf8').read())
# site.js / intro.js strings
for js in ('site.js', 'intro.js'):
    d = open(f'{CN}/{js}', encoding='utf8').read()
    for m in JSSTR.finditer(d):
        t = m.group(1) or m.group(2) or m.group(3)
        for piece in re.split(r'<[^>]+>|\$\{[^}]*\}', t): add(piece, '', js)
json.dump(order, open('/home/claude/qlfiber-en/_i18n/segments.json', 'w'), ensure_ascii=False, indent=0)
print(len(order), 'segments', sum(len(o['zh']) for o in order), 'chars; extra pages:', extra)
