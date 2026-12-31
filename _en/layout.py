# -*- coding: utf-8 -*-
"""Shared page chrome for the English site: <head>, header with mega menu, footer, common blocks.

Look and feel follow the Chinese site's palette (white / light grey / QL yellow, rounded cards, pill
buttons); the structure and navigation follow what overseas B2B buyers expect.
"""
import html as H
import json
from data import LINES, INDUSTRIES
from spec import SPEC, SPEC_OV, ql_name

SITE = 'https://qlfiber-en.netlify.app'
CN_SITE = 'https://www.qlfiber.com'
EMAIL = 'hcq@jl-jiber.com'
TEL = '+86 153 5992 7344'
TEL_RAW = '+8615359927344'
TEL2 = '+86 597 2799968'
TEL2_RAW = '+865972799968'
ADDR = 'No. 11 Huangbang Road, Economic and Technological Development Zone, Dongxiao Town, Longyan, Fujian, China'
CO = 'Fujian QL Metal Fiber Co., Ltd.'
VER = '20261231a'

# English page -> Chinese counterpart (for the language switch and hreflang)
CN_MAP = {'index.html': 'index.html', 'about.html': 'about.html', 'history.html': 'history.html',
          'manufacturing.html': 'manufacturing.html', 'quality.html': 'quality.html', 'rd.html': 'rd.html',
          'lab.html': 'lab.html', 'patents.html': 'patents.html', 'news.html': 'news.html',
          'insights.html': 'insights.html', 'faq.html': 'faq.html', 'glossary.html': 'glossary.html',
          'contact.html': 'contact.html', 'sample.html': 'sample.html', 'privacy.html': 'privacy.html',
          'search.html': 'search.html', 'sitemap.html': 'sitemap.html', 'downloads.html': 'contact.html',
          'products.html': 'products.html', 'applications.html': 'applications.html'}


def esc(s):
    return H.escape(s, quote=True)


ICONS = {
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'down': '<path d="M6 9l6 6 6-6"/>',
    'file': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    'upload': '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M5 16v3a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-3"/>',
    'layers': '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/>',
    'flask': '<path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7.5 15h9"/>',
    'factory': '<path d="M3 21V10l6 4V10l6 4V6l6 3v12z"/><path d="M7 17h2M12 17h2M17 17h2"/>',
    'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    'ruler': '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    'box': '<path d="M3 7l9-4 9 4-9 4-9-4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>',
    'play': '<path d="M8 5v14l11-7z"/>',
    'download': '<path d="M12 4v12M7 11l5 5 5-5"/><path d="M5 20h14"/>',
}


def ico(name, cls='i'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


ARW = ico('arrow')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">')


def head(title, desc, page, og_img='img/mfg-fiber-web.webp', schema=None, noindex=False):
    cn = CN_MAP.get(page) or (page if page.startswith(('p-', 'a-', 'news-', 'article-')) else 'index.html')
    url = f'{SITE}/{"" if page == "index.html" else page}'
    org = {"@context": "https://schema.org", "@type": "Organization", "name": CO, "alternateName": "QL Metal Fiber",
           "url": SITE + '/', "logo": f'{SITE}/img/logo-mark.png', "email": EMAIL, "telephone": TEL,
           "address": {"@type": "PostalAddress", "streetAddress": "No. 11 Huangbang Road, Economic and Technological Development Zone, Dongxiao Town",
                       "addressLocality": "Longyan", "addressRegion": "Fujian", "addressCountry": "CN"},
           "foundingDate": "2002"}
    blocks = [org] + (schema or [])
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in blocks)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="zh-CN" href="{CN_SITE}/{cn}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="QL Metal Fiber">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="assets/en.css?v={VER}">
{ld}
</head>
<body data-page="{page}" data-cn="{CN_SITE}/{cn}">
'''


def nav_products():
    cols = ''
    for l in LINES:
        items = ''.join(f'<li><a href="{l["file"]}#{p["id"]}">{esc(p["name"])}</a></li>' for p in l['products'])
        cols += f'<div class="mm-col"><a class="mm-h" href="{l["file"]}">{esc(l["name"])}</a><ul>{items}</ul></div>'
    return f'''<div class="mega"><div class="wrap mm-grid">{cols}
  <div class="mm-side"><img src="img/mfg-fiber-web.webp" alt="" loading="lazy"><p>Not sure which product fits your process?</p>
  <a class="btn btn-y sm" href="contact.html#rfq">Ask an engineer{ARW}</a><a class="lnk" href="products.html">All products{ARW}</a></div>
</div></div>'''


def nav_apps():
    items = ''.join(f'<li><a href="{i["file"]}">{esc(i["name"])}</a></li>' for i in INDUSTRIES)
    return f'<div class="drop"><ul><li><a href="applications.html"><b>All applications</b></a></li>{items}</ul></div>'


def drop(links):
    return '<div class="drop"><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in links) + '</ul></div>'


CAPS = [("Manufacturing", "manufacturing.html"), ("Quality &amp; Certifications", "quality.html"),
        ("R&amp;D Center", "rd.html"), ("Lab &amp; Testing", "lab.html"), ("Patents &amp; Standards", "patents.html")]
COMPANY = [("About QL", "about.html"), ("History", "history.html"), ("Blog", "news.html"), ("Technical Innovation", "innovation.html")]
RES = [("Technical Articles", "insights.html"), ("FAQ", "faq.html"), ("Glossary", "glossary.html"),
       ("Downloads", "downloads.html"), ("Request a Sample", "sample.html")]

SECTION = {}
for l in LINES:
    SECTION[l['file']] = 'products'
for i in INDUSTRIES:
    SECTION[i['file']] = 'applications'
SECTION.update({'products.html': 'products', 'applications.html': 'applications'})
for _, u in CAPS:
    SECTION[u] = 'caps'
for _, u in COMPANY:
    SECTION[u] = 'company'
for _, u in RES:
    SECTION[u] = 'res'
SECTION['contact.html'] = 'contact'


def header(page):
    sec = SECTION.get(page, '')
    if page.startswith('news-'):
        sec = 'company'
    if page.startswith('article-'):
        sec = 'res'

    def it(key, label, href, menu, mega=False):
        on = ' on' if sec == key else ''
        return (f'<li class="ni{" has-mega" if mega else " has-drop"}{on}"><a class="nl" href="{href}">{label}'
                f'{ico("down", "i dn")}</a>{menu}</li>')
    cn = CN_MAP.get(page) or (page if page.startswith(('p-', 'a-', 'news-', 'article-')) else 'index.html')
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap tb">
  <span class="tb-l">{ico('shield')} ISO 9001 · 14001 · 45001 certified <span class="sep"></span> NEEQ-listed · 872336 <span class="sep hide-s"></span><span class="hide-s">Since 2002</span></span>
  <span class="tb-r"><a href="mailto:{EMAIL}">{ico('mail')}{EMAIL}</a><a class="hide-s" href="tel:{TEL_RAW}">{ico('phone')}{TEL}</a><a class="lang" href="{CN_SITE}/{cn}" lang="zh-CN" hreflang="zh-CN">{ico('globe')}中文</a></span>
</div></div>
<header id="hdr"><div class="wrap hd">
  <a class="brand" href="index.html" aria-label="QL Metal Fiber home"><img class="lmr" src="img/logo-mark-r.png" alt="QL logo" width="46" height="46"><span><b>QL Metal Fiber</b><small>{CO}</small></span></a>
  <nav class="nav" aria-label="Main"><ul class="nv">
    <li class="ni{' on' if sec == 'home' else ''}"><a class="nl" href="index.html">Home</a></li>
    {it('products', 'Products', 'products.html', nav_products(), True)}
    {it('applications', 'Applications', 'applications.html', nav_apps())}
    {it('caps', 'Capabilities', 'manufacturing.html', drop(CAPS))}
    {it('company', 'Company', 'about.html', drop(COMPANY))}
    {it('res', 'Resources', 'insights.html', drop(RES))}
    <li class="ni{' on' if sec == 'contact' else ''}"><a class="nl" href="contact.html">Contact</a></li>
  </ul></nav>
  <div class="hd-act">
    <a class="ib" href="search.html" aria-label="Search">{ico('search')}</a>
    <a class="btn btn-y sm quote" href="contact.html#rfq">Get a Quote{ARW}</a>
    <button class="ib burger" aria-label="Open menu" aria-expanded="false">{ico('menu')}</button>
  </div>
</div></header>
<div class="mnav" hidden><div class="mnav-in">
  <button class="ib mclose" aria-label="Close menu">{ico('close')}</button>
  <a class="mtop" href="index.html">Home</a>
  <details open><summary>Products</summary><a href="products.html">All products</a>{''.join(f'<a href="{l["file"]}">{esc(l["name"])}</a>' for l in LINES)}</details>
  <details><summary>Applications</summary><a href="applications.html">All applications</a>{''.join(f'<a href="{i["file"]}">{esc(i["name"])}</a>' for i in INDUSTRIES)}</details>
  <details><summary>Capabilities</summary>{''.join(f'<a href="{u}">{t}</a>' for t, u in CAPS)}</details>
  <details><summary>Company</summary>{''.join(f'<a href="{u}">{t}</a>' for t, u in COMPANY)}</details>
  <details><summary>Resources</summary>{''.join(f'<a href="{u}">{t}</a>' for t, u in RES)}</details>
  <a class="mtop" href="contact.html">Contact</a>
  <a class="btn btn-y" href="contact.html#rfq">Get a Quote{ARW}</a>
  <p class="mmeta"><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="tel:{TEL_RAW}">{TEL}</a><br><a href="{CN_SITE}/{cn}" lang="zh-CN">中文网站</a></p>
</div></div>
<main id="main">
'''


def crumbs(items):
    """items: [(label, href or None)] after Home"""
    parts = ['<a href="index.html">Home</a>'] + [(f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>') for t, h in items]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<i>/</i>'.join(parts) + '</nav>'


def crumbs_ld(items):
    el = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + '/'}]
    for n, (t, h) in enumerate(items, 2):
        e = {"@type": "ListItem", "position": n, "name": H.unescape(t)}
        if h:
            e["item"] = f'{SITE}/{h}'
        el.append(e)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": el}


def phero(eyebrow, h1, lead, crumb_items, img=None, actions=None, stats=None, cls=''):
    act = ''
    if actions:
        act = '<div class="ph-act">' + ''.join(
            f'<a class="btn {c}" href="{h}">{t}{ARW if "btn-y" in c else ""}</a>' for t, h, c in actions) + '</div>'
    st = ''
    if stats:
        st = '<dl class="ph-stats">' + ''.join(f'<div><dt>{v}</dt><dd>{k}</dd></div>' for v, k in stats) + '</dl>'
    pic = f'<div class="ph-img"><img src="{img}" alt="" fetchpriority="high"></div>' if img else ''
    return f'''<section class="phero{' has-img' if img else ''} {cls}"><div class="wrap ph-g">
  <div class="ph-t">{crumbs(crumb_items)}<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}{act}{st}</div>{pic}
</div></section>
'''


def sh(eyebrow, title, text='', cls='', link=None):
    lk = f'<a class="lnk" href="{link[1]}">{link[0]}{ARW}</a>' if link else ''
    return f'<div class="sh {cls}"><div><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>{f"<p>{text}</p>" if text else ""}</div>{lk}</div>'


def spec_html(line, p, name, intro=None):
    # 2026-12-28: short labelled segments instead of one paragraph (same as the Chinese site)
    sp = SPEC_OV.get(name) or (None if intro else SPEC.get((line['key'], p['id'])))
    if not sp:
        return f"<p>{esc(intro or p['intro'])}</p>"
    return '<div class="sp">' + ''.join(f'<div class="si"><b>{esc(t)}</b><p>{esc(x)}</p></div>' for t, x in sp) + '</div>'


def pcard(line, p, label=None, actions=True, line_tag=True, intro=None, img=None):
    name = label or p['name']
    q = H.escape(name, quote=True)
    act = ''
    if actions:
        act = (f'<div class="pc-act"><a class="btn btn-y xs" href="contact.html?product={q}#rfq">Request a quote</a>'
               f'<a class="btn btn-o xs" href="sample.html?product={q}">Sample</a></div>')
    tag = f'<a class="pc-line" href="{line["file"]}">{esc(line["name"])}</a>' if line_tag else ''
    return f'''<article class="pcard rv" id="{p['id']}" data-line="{line['key']}">
  <div class="pc-im"><img src="{img or p['img']}" alt="{esc(name)}" loading="lazy"></div>
  <div class="pc-bd">{tag}<h3 class="pn"><span class="pnw{' lg' if len(ql_name(name)) > 34 else ''}">{esc(ql_name(name))}</span></h3>{spec_html(line, p, name, intro)}{act}</div>
</article>'''


def rfq(title='Tell us your operating conditions', text=None, product_field=True, bg=True):
    text = text or ('Medium, temperature, pressure, flow and the filtration rating or electrical spec you need — '
                    'with a drawing if you have one. An engineer replies within one working day with a recommendation, '
                    'samples and a quotation.')
    opts = ''.join(f'<option>{esc(l["name"])}</option>' for l in LINES) + '<option>Not sure yet</option>'
    return f'''<section class="rfq{' rfq-bg' if bg else ''}" id="rfq"><div class="wrap rfq-g">
  <div class="rfq-t">
    <p class="eyebrow">Request a quote</p>
    <h2>{title}</h2>
    <p>{text}</p>
    <ul class="ticks"><li>{ico('check')}Reply within 1 working day</li><li>{ico('check')}Free small samples of stock items (freight collect)</li><li>{ico('check')}Made to drawing, sample tested before volume supply</li></ul>
    <div class="rfq-c"><a href="mailto:{EMAIL}">{ico('mail')}{EMAIL}</a><a href="tel:{TEL_RAW}">{ico('phone')}{TEL}</a></div>
  </div>
  <form class="form card" name="enquiry" method="POST" action="contact.html?sent=1" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data">
    <input type="hidden" name="form-name" value="enquiry"><p class="hp"><label>Leave empty <input name="bot-field"></label></p>
    <div class="f2"><label>Name *<input name="name" required autocomplete="name"></label><label>Email *<input type="email" name="email" required autocomplete="email"></label></div>
    <div class="f2"><label>Company<input name="company" autocomplete="organization"></label><label>Country<input name="country" autocomplete="country-name"></label></div>
    {f'<label>Product of interest<select name="product"><option value="">Choose a product line</option>{opts}</select></label>' if product_field else ''}
    <label>Your application *<textarea name="message" rows="4" required placeholder="Medium, temperature, pressure, flow, rating or electrical requirement, quantity…"></textarea></label>
    <label class="file">{ico('upload')}<span>Attach drawing or spec (PDF, DWG, STEP, images, max 8 MB)</span><input type="file" name="attachment" accept=".pdf,.dwg,.dxf,.step,.stp,.igs,.jpg,.jpeg,.png,.zip,.doc,.docx,.xls,.xlsx"></label>
    <button class="btn btn-y" type="submit">Send enquiry{ARW}</button>
    <p class="fnote">By sending, you agree to our <a href="privacy.html">privacy policy</a>. We never share your details.</p>
    <p class="fmsg" role="status" hidden></p>
  </form>
</div></section>
'''


def cta_band(title, text, primary=('Get a Quote', 'contact.html#rfq'), secondary=('Request a sample', 'sample.html')):
    return f'''<section class="band"><div class="wrap band-g"><div><h2>{title}</h2><p>{text}</p></div>
<div class="band-act"><a class="btn btn-ink" href="{primary[1]}">{primary[0]}{ARW}</a><a class="btn btn-o dark" href="{secondary[1]}">{secondary[0]}</a></div></div></section>
'''


def footer():
    prod = ''.join(f'<li><a href="{l["file"]}">{esc(l["name"])}</a></li>' for l in LINES)
    apps = ''.join(f'<li><a href="{i["file"]}">{esc(i["name"])}</a></li>' for i in INDUSTRIES)
    caps = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in CAPS)
    comp = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in COMPANY + RES[:3])
    return f'''</main>
<footer class="ft"><div class="wrap">
  <div class="ft-g">
    <div class="ft-b">
      <a class="brand" href="index.html"><img class="lmr" src="img/logo-mark-r.png" alt="QL logo" width="46" height="46"><span><b>QL Metal Fiber</b><small>{CO}</small></span></a>
      <p class="ft-slogan">QL Metal Fiber · Smart manufacturing for the future</p>
      <p>Metal fiber, yarn, high-temperature textiles, sintered filter media, filter elements and filtration systems — made in-house in Longyan, China, since 2002.</p>
      <ul class="ft-c"><li>{ico('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{ico('phone')}<span><a href="tel:{TEL_RAW}">{TEL}</a><br><a href="tel:{TEL2_RAW}">{TEL2}</a></span></li><li>{ico('pin')}<span>{ADDR}</span></li></ul>
    </div>
    <div><h4>Products</h4><ul>{prod}</ul></div>
    <div><h4>Applications</h4><ul>{apps}</ul></div>
    <div><h4>Capabilities</h4><ul>{caps}</ul></div>
    <div><h4>Company</h4><ul>{comp}</ul></div>
  </div>
  <div class="ft-bot"><span>© 2026 {CO} · NEEQ 872336</span><span><a href="privacy.html">Privacy</a><a href="sitemap.html">Sitemap</a><a href="{CN_SITE}/" lang="zh-CN">中文网站</a></span></div>
</div></footer>
<div class="fab"><a href="mailto:{EMAIL}" aria-label="Email us">{ico('mail')}</a><a href="contact.html#rfq" aria-label="Get a quote">{ico('chat')}</a></div>
<script src="assets/en.js?v={VER}" defer></script>
</body>
</html>
'''
