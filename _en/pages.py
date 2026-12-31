# -*- coding: utf-8 -*-
"""All English pages."""
import html as H
import json
import re
from data import LINES, INDUSTRIES, IBY, PBY, D
from layout import (head, header, footer, phero, sh, pcard, rfq, cta_band, crumbs_ld, ico, esc, ARW, SITE,
                    EMAIL, TEL, TEL_RAW, TEL2, TEL2_RAW, ADDR, CO)
import content as C
from news_en import NEWS

PAGES = {}   # filename -> html
INDEX = []   # site search index


def put(name, html):
    PAGES[name] = html


def idx(u, t, d, c, k=''):
    INDEX.append(dict(u=u, t=H.unescape(re.sub('<[^>]+>', '', t)), d=H.unescape(re.sub('<[^>]+>', '', d))[:180], c=c, k=k))


def lines_for_industry(i):
    keys = []
    for k, _, _ in i['prods']:
        if k not in keys:
            keys.append(k)
    return keys


def industries_for_line(key):
    return [i for i in INDUSTRIES if any(k == key for k, _, _ in i['prods'])]


KW_EN = {
    "purify": ["Solid-liquid separation", "Gas-solid separation", "Oil-water separation", "Oil recovery", "Hot flue-gas dust removal"],
    "machining": ["Metal filter elements", "Heat resistant", "Corrosion resistant", "Cleanable & regenerable", "Made to drawing"],
    "media": ["Heat resistant", "Corrosion resistant", "High porosity", "High dirt-holding capacity", "Cleanable & regenerable"],
    "yarn": ["Stainless steel fiber", "Conductive", "Anti-static", "EMI shielding", "Heat resistant", "Washable", "Flex resistant"],
    "thermo": ["Heat resistant", "Corrosion resistant", "Wear resistant", "Anti-static", "Soft, no shedding", "Glass tempering"],
}
# 2026.12.07 CN 12.0 item 7: AI renders replaced by real photos from the client materials
LINE_IMG = {"purify": "img/e16-equipment.webp", "machining": "img/art-pleat-12.webp", "media": "img/media-05.webp",
            "yarn": "img/e16-yarn.webp", "thermo": "img/e16-fabric.webp"}
LINE_FAQ = {"purify": "Oil recovery & filtration systems", "machining": "Filter media & elements", "media": "Filter media & elements",
            "yarn": "Fiber, yarn & textiles", "thermo": "Fiber, yarn & textiles"}
FAQD = dict(C.FAQ)


def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>' for q, a in items) + '</div>'


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def film(poster='img/film-poster-2026.webp'):
    return (f'<div class="film" data-src="video/film-en-2026-1080p.mp4" data-poster="{poster}"><img src="{poster}" alt="QL corporate film" loading="lazy">'
            f'<button class="play" type="button" aria-label="Play the corporate film"><span>{ico("play")}</span>Watch the 4-minute film</button></div>')


# ------------------------------------------------------------------ HOME
INTRO_REMOVED_20261221 = '''<div id="qlintro" aria-hidden="true" style="display:none">
  <canvas></canvas>
  <div class="qi-step"><b>01</b><em>Drawing</em><span>One metal wire, drawn into micron-scale fiber</span></div>
  <div class="qi-name"><span class="qi-mark"><img src="img/logo-mark.png" alt=""></span>
    <h2><span class="w">Fujian QL </span><span class="w">Metal Fiber Co., Ltd.</span></h2></div>
  <div class="qi-sub"><p class="qi-en">METAL FIBER · YARN · FILTER MEDIA · FILTRATION SYSTEMS</p><span class="qi-rule"></span><p class="qi-tag">The endless possibilities of one metal fiber</p></div>
  <div class="qi-meta"><span>SINCE 2002</span><span>NEEQ 872336</span><span>National "Little Giant" enterprise</span></div>
  <div class="qi-flash"></div>
  <button type="button" class="qi-skip">Skip</button>
</div>
<script src="assets/intro.js"></script>
'''
# 2026.12.21 客户要求：去掉首页开场动画
INTRO = ''


def home():
    lcards = ''
    for n, l in enumerate(LINES, 1):
        chips = ''.join(f'<a href="{l["file"]}#{p["id"]}">{esc(p["name"].replace("QL ", ""))}</a>' for p in l['products'])
        lcards += f'''<article class="lcard rv"><a class="im" href="{l['file']}"><img src="{l['products'][0]['img'] if l['key'] != 'yarn' else 'img/pc-yarn-thread-v14.webp'}" alt="{esc(l['name'])}" loading="lazy"></a>
<div class="bd"><span class="n">{n:02d} · {len(l['products'])} PRODUCTS</span><h3><a href="{l['file']}">{esc(l['name'])}</a></h3><p>{esc(l['desc'])}</p>
<div class="chips">{chips}</div><a class="lnk" href="{l['file']}">View the range{ARW}</a></div></article>'''
    tiles = ''
    for i in INDUSTRIES:
        c = C.IND_COPY[i['file']]
        if i['file'] == 'a-other.html':
            tiles += f'<a class="itile more rv" href="{i["file"]}"><h3>Your industry?</h3><p>{esc(c["short"])}</p><span class="go">{ARW}</span></a>'
        else:
            tiles += f'<a class="itile rv" href="{i["file"]}"><img src="img/{c["tile"]}.webp" alt="" loading="lazy"><h3>{esc(i["name"])}</h3><p>{esc(c["short"])}</p><span class="go">{ARW}</span></a>'
    news = ''.join(f'''<article class="ncard rv"><a class="im" href="{n['slug']}.html"><img src="{n['img']}" alt="" loading="lazy"></a><div class="bd">
<div class="meta"><b>{n['cat']}</b><time>{n['date']}</time></div><h3><a href="{n['slug']}.html">{esc(n['title'])}</a></h3><a class="lnk" href="{n['slug']}.html">Read{ARW}</a></div></article>''' for n in NEWS[:3])
    faq_items = FAQD['Ordering, samples & lead times'][:4] + FAQD['Filter media & elements'][:1] + FAQD['Fiber, yarn & textiles'][1:2]
    html = head('QL Metal Fiber | Metal Fiber, Sintered Felt, Filter Elements & Filtration Systems Manufacturer',
                'Fujian QL Metal Fiber Co., Ltd. makes metal fiber and yarn, high-temperature metal fiber textiles, sintered metal fiber felt, '
                'filter elements and filtration & oil recovery systems in-house since 2002. Samples and engineering support for overseas buyers.',
                'index.html', og_img='img/mfg-loom-01.webp', schema=[faq_ld(faq_items)]) + INTRO + header('index.html') + f'''
<section class="hero"><div class="wrap hero-g">
  <div>
    <p class="eyebrow">QL Metal Fiber · Smart manufacturing for the future</p>
    <h1>Metal fiber that holds up where <mark>heat, corrosion</mark> and fine filtration meet</h1>
    <p class="lead">From micron-scale stainless steel fiber to yarn, high-temperature textiles, sintered filter media, filter elements and filtration systems — made in our own plants in Longyan, China. We have taken part in drafting several Chinese national and industry standards, and our products are sold worldwide.</p>
    <ul class="ticks"><li>{ico('check')}Five product lines, 20 products, one supplier</li><li>{ico('check')}Made to your drawing and operating conditions</li><li>{ico('check')}Samples and lab testing before you commit</li></ul>
    <div class="hero-act"><a class="btn btn-y" href="contact.html#rfq">Get a Quote{ARW}</a><a class="btn btn-o" href="products.html">Browse products</a></div>
  </div>
  <div class="hero-pic">
    <div class="main"><img src="img/hero-products-v1.webp" alt="QL product range: filtration systems, filter elements, sintered metal fiber felt, metal fiber thread, woven tape and high-temperature sleeving" fetchpriority="high"></div>
    <div class="float f1"><img src="img/pc-media-felt-v14.webp" alt=""><div><b>2 μm</b><span>finest fiber in volume production</span></div></div>
    <div class="float f2"><img src="img/pc-purify-trough.webp" alt=""><div><b>600 m³/h</b><span>oil recovery per system</span></div></div>
  </div>
</div></section>

<section class="trust"><div class="wrap trust-g">
  <div><b>2002</b><span>Founded in Longyan, Fujian</span></div>
  <div><b>872336</b><span>Listed on NEEQ</span></div>
  <div><b>62</b><span>Granted patents</span></div>
  <div><b>5 + 1</b><span>National and industry standards co-drafted</span></div>
  <div><b>ISO</b><span>9001 · 14001 · 45001 certified</span></div>
  <div><b>“Little Giant”</b><span>National specialized and sophisticated enterprise</span></div>
</div></section>

<section class="sec"><div class="wrap">
  {sh('Products', 'Five product lines, <mark>one chain</mark>', 'Everything starts with fiber we draw ourselves. What changes is the form it takes — and the form is chosen from your operating conditions.', link=('All products', 'products.html'))}
  <div class="lines">{lcards}</div>
</div></section>

<section class="sec gray"><div class="wrap">
  {sh('Applications', 'Start from your industry', 'Pick the industry closest to yours to see the problem we solve there and the products that solve it.', link=('All applications', 'applications.html'))}
  <div class="inds">{tiles}</div>
</div></section>

<section class="sec"><div class="wrap">
  {sh('Why QL', 'What you get from a vertically integrated maker', cls='c')}
  <div class="feats">
    <div class="feat rv"><span class="ic">{ico('layers')}</span><h3>Fiber to finished product</h3><p>Drawing, spinning, weaving, sintering, pleating, machining and assembly in our own plants — consistent quality and lead times you can plan on.</p></div>
    <div class="feat rv"><span class="ic">{ico('ruler')}</span><h3>Made to your spec</h3><p>Filtration rating, temperature, medium, size and connections set to your drawing. Imported parts measured and replicated.</p></div>
    <div class="feat rv"><span class="ic">{ico('flask')}</span><h3>Tested before you buy</h3><p>Free stock samples, in-house SEM and filtration testing, and pilot equipment on site for complex liquids.</p></div>
    <div class="feat rv"><span class="ic">{ico('shield')}</span><h3>Documented quality</h3><p>ISO 9001 system, four inspection gates and a release report with every batch, traceable to process data.</p></div>
  </div>
</div></section>

<section class="sec wash"><div class="wrap">
  {sh('How we work', 'From your conditions to volume supply', 'The same five steps whether you need a few metres of sleeving or a 600 m³/h oil recovery system.')}
  <div class="steps">
    <div class="step rv"><b>1</b><h3>Share your conditions</h3><p>Medium, temperature, pressure, flow, rating — and a drawing if you have one.</p></div>
    <div class="step rv"><b>2</b><h3>Selection</h3><p>An engineer proposes one or two options within one working day.</p></div>
    <div class="step rv"><b>3</b><h3>Samples &amp; testing</h3><p>Samples tested in our lab and on your line.</p></div>
    <div class="step rv"><b>4</b><h3>Small-batch validation</h3><p>A first batch to qualify the product in production.</p></div>
    <div class="step rv"><b>5</b><h3>Volume supply</h3><p>Batch-traceable supply with a release report.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap split">
  <div class="sp-im mosaic rv"><img src="img/mfg-draw-line.webp" alt="Metal fiber drawing line" loading="lazy"><img src="img/mfg-sinter-wide.webp" alt="Vacuum sintering furnace" loading="lazy"><img src="img/lab-wide-02.webp" alt="QL laboratory" loading="lazy"></div>
  <div class="sp-t rv">
    <p class="eyebrow">Manufacturing &amp; R&amp;D</p>
    <h2>Five production platforms and our own materials institute</h2>
    <p>Composite wire drawing, pressing and vacuum sintering, spinning and weaving, electrochemical materials processing and precision machining — backed by the QL New Materials Innovation Institute, a provincial new-type R&amp;D institution with SEM and filtration testing.</p>
    <ul class="ticks"><li>{ico('check')}Fiber from 2 to 100 μm in 316L, 304, FeCrAl, nickel, titanium and copper</li><li>{ico('check')}62 granted patents; 5 national and 1 industry standard co-drafted</li><li>{ico('check')}R&amp;D partnerships with Xiamen University, Tongji University and others</li></ul>
    <div class="hero-act"><a class="btn btn-o" href="manufacturing.html">Manufacturing</a><a class="btn btn-o" href="rd.html">R&amp;D center</a></div>
  </div>
</div></section>

<section class="sec gray"><div class="wrap">
  {sh('Quality & recognition', 'Certified systems, recognized technology', link=('Quality & certifications', 'quality.html'))}
  <div class="certs c4">{''.join(f'<figure class="cert rv"><img src="{im}" alt="{t} certificate" loading="lazy"><figcaption><b>{t}</b><br><span>{d}</span></figcaption></figure>' for im, t, d in C.CERTS)}
  <div class="recog rv"><h3>Recognition</h3><ul>{''.join(f'<li>{esc(r)}</li>' for r in C.RECOGNITION[:6])}</ul></div></div>
</div></section>

<section class="sec"><div class="wrap split rev">
  <div class="sp-im rv" style="aspect-ratio:16/9">{film()}</div>
  <div class="sp-t rv"><p class="eyebrow">Corporate film</p><h2>Twenty-four years in four minutes</h2><p>From the drawing bench to sintered media, filter elements and the systems built around them — the plants, the laboratory and the people behind the material.</p><a class="lnk" href="about.html">About QL{ARW}</a></div>
</div></section>

<section class="sec gray"><div class="wrap">
  {sh('News', 'Latest from QL', link=('All news', 'news.html'))}
  <div class="ngrid">{news}</div>
</div></section>

<section class="sec"><div class="wrap faq-side">
  <div>{sh('FAQ', 'Questions buyers ask first')}<p>Can't find your question? <a class="lnk" href="contact.html#rfq">Ask an engineer{ARW}</a></p><p style="margin-top:14px"><a class="lnk" href="faq.html">All FAQs{ARW}</a></p></div>
  {faq_html(faq_items)}
</div></section>
''' + rfq() + footer()
    put('index.html', html)
    idx('index.html', 'QL Metal Fiber — Home', 'Metal fiber, yarn, high-temperature textiles, sintered felt, filter elements and filtration systems.', 'Page')


# ------------------------------------------------------------------ PRODUCTS
def products():
    tabs = f'<button class="on" data-v="all" aria-pressed="true">All products <small>{sum(len(l["products"]) for l in LINES)}</small></button>' + ''.join(
        f'<button data-v="{l["key"]}" aria-pressed="false">{esc(l["short"])} <small>{len(l["products"])}</small></button>' for l in LINES)
    cards = ''.join(pcard(l, p) for l in LINES for p in l['products'])
    lines = ''.join(f'<a class="box rv" href="{l["file"]}"><span class="num-l">{n:02d}</span><h3>{esc(l["name"])}</h3><p>{esc(l["desc"])}</p></a>' for n, l in enumerate(LINES, 1))
    items = [{"@type": "ListItem", "position": n, "url": f'{SITE}/{l["file"]}#{p["id"]}', "name": p['name']}
             for n, (l, p) in enumerate([(l, p) for l in LINES for p in l['products']], 1)]
    html = head('Products | Metal Fiber, Yarn, Sintered Felt, Filter Elements & Filtration Systems — QL Metal Fiber',
                'All QL Metal Fiber products: filtration & separation equipment, filter elements and machined parts, sintered metal fiber felt, '
                'metal fiber and yarn, and high-temperature metal fiber products. Request a quote or a sample online.',
                'products.html', og_img='img/yarn-real-set.webp',
                schema=[crumbs_ld([('Products', None)]), {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": items}]) + header('products.html') + phero(
        'Products', 'Five product lines, <mark>20 products</mark>',
        'Every product starts as metal fiber drawn in our own plant. Filter by product line below, or tell us your operating conditions and we will recommend the right product.',
        [('Products', None)], img='img/e16-products.webp',
        actions=[('Get a Quote', 'contact.html#rfq', 'btn-y'), ('Request a sample', 'sample.html', 'btn-o')]) + f'''
<section class="sec"><div class="wrap">
  <div class="tabs" data-filter="#plist" role="toolbar" aria-label="Filter by product line">{tabs}</div>
  <div class="pgrid" id="plist">{cards}</div>
</div></section>
<section class="sec gray"><div class="wrap">
  {sh('Product lines', 'Browse by product line')}
  <div class="cols3">{lines}<a class="box y rv" href="contact.html#rfq"><span class="num-l">Custom</span><h3>Don't see your part?</h3><p>We make filter elements, media and textiles to drawing. Send your drawing or a sample.</p></a></div>
</div></section>
''' + rfq() + footer()
    put('products.html', html)
    idx('products.html', 'All products', 'Filtration equipment, filter elements, sintered felt, metal fiber & yarn, high-temperature metal fiber products.', 'Products')


def line_page(l):
    cards = ''.join(pcard(l, p, line_tag=False) for p in l['products'])
    inds = industries_for_line(l['key'])
    ind_chips = ''.join(f'<a href="{i["file"]}">{esc(i["name"])}</a>' for i in inds)
    faqs = FAQD[LINE_FAQ[l['key']]] + FAQD['Ordering, samples & lead times'][:2]
    sub = ''.join(f'<a href="#{p["id"]}">{esc(p["name"])}</a>' for p in l['products'])
    others = ''.join(f'<a class="box rv" href="{o["file"]}"><h3>{esc(o["name"])}</h3><p>{esc(o["desc"])}</p></a>' for o in LINES if o is not l)
    prod_ld = [{"@context": "https://schema.org", "@type": "Product", "name": p['name'], "description": p['intro'],
                "image": f'{SITE}/{p["img"]}', "brand": {"@type": "Brand", "name": "QL"}, "category": l['name'],
                "manufacturer": {"@type": "Organization", "name": CO}} for p in l['products']]
    html = head(f'{l["name"]} | ' + ', '.join(p['name'] for p in l['products'])[:90] + ' — QL Metal Fiber',
                f'{l["desc"]} Products: ' + ', '.join(p['name'] for p in l['products']) + '. Request a quote or a sample.',
                l['file'], og_img=l['products'][0]['img'],
                schema=[crumbs_ld([('Products', 'products.html'), (l['name'], None)]), faq_ld(faqs)] + prod_ld) + header(l['file']) + phero(
        f'Product line · {len(l["products"])} products', esc(l['name']), esc(l['desc']),
        [('Products', 'products.html'), (esc(l['name']), None)], img=LINE_IMG[l['key']],
        actions=[('Get a Quote', f'contact.html?product={H.escape(l["name"], quote=True)}#rfq', 'btn-y'), ('Request a sample', 'sample.html', 'btn-o')]) + f'''
<nav class="subnav" aria-label="On this page"><div class="wrap">{sub}<a href="#apps">Applications</a><a href="#faq">FAQ</a><a class="cta" href="#rfq">Get a Quote</a></div></nav>
<section class="sec"><div class="wrap">
  <div class="pgrid">{cards}</div>
</div></section>
<section class="sec gray" id="apps"><div class="wrap cols2">
  <div class="rv"><p class="eyebrow">Key properties</p><h2>What this line is chosen for</h2><div class="chips" style="margin-top:18px">{''.join(f'<span>{k}</span>' for k in KW_EN[l['key']])}</div></div>
  <div class="rv"><p class="eyebrow">Applications</p><h2>Where it is used</h2><div class="chips" style="margin-top:18px">{ind_chips}</div><p style="margin-top:16px">Open an industry to see the problem we solve there and the full product combination.</p></div>
</div></section>
<section class="sec"><div class="wrap">
  {sh('Ordering', 'How to order', cls='')}
  <div class="steps">
    <div class="step rv"><b>1</b><h3>Send conditions or a drawing</h3><p>Medium, temperature, pressure, rating, dimensions or electrical spec.</p></div>
    <div class="step rv"><b>2</b><h3>Recommendation &amp; quote</h3><p>Within one working day.</p></div>
    <div class="step rv"><b>3</b><h3>Sample</h3><p>Free for stock items; freight collect; ships in 1–3 days.</p></div>
    <div class="step rv"><b>4</b><h3>Trial order</h3><p>Validate in your process.</p></div>
    <div class="step rv"><b>5</b><h3>Volume supply</h3><p>With a release report per batch.</p></div>
  </div>
</div></section>
<section class="sec gray" id="faq"><div class="wrap faq-side">
  <div>{sh('FAQ', 'Common questions')}<a class="lnk" href="faq.html">All FAQs{ARW}</a></div>{faq_html(faqs)}
</div></section>
<section class="sec"><div class="wrap">{sh('More products', 'Other product lines', link=('All products', 'products.html'))}<div class="cols4">{others}</div></div></section>
''' + rfq(product_field=True) + footer()
    put(l['file'], html)
    idx(l['file'], l['name'], l['desc'], 'Product line')
    for p in l['products']:
        idx(f'{l["file"]}#{p["id"]}', p['name'], p['intro'], l['name'])


# ------------------------------------------------------------------ APPLICATIONS
def applications():
    tiles = ''
    for i in INDUSTRIES:
        c = C.IND_COPY[i['file']]
        if i['file'] == 'a-other.html':
            tiles += f'<a class="itile more rv" href="{i["file"]}"><h3>{esc(i["name"])}</h3><p>{esc(c["short"])}</p><span class="go">{ARW}</span></a>'
        else:
            tiles += f'<a class="itile rv" href="{i["file"]}"><img src="img/{c["tile"]}.webp" alt="" loading="lazy"><h3>{esc(i["name"])}</h3><p>{esc(c["short"])}</p><span class="go">{ARW}</span></a>'
    head_row = ''.join(f'<th class="c"><a href="{l["file"]}">{esc(l["short"])}</a></th>' for l in LINES)
    rows = ''
    for i in INDUSTRIES:
        ks = lines_for_industry(i)
        rows += f'<tr><td><a href="{i["file"]}">{esc(i["name"])}</a></td>' + ''.join(
            f'<td class="c">{"<span class=dot></span>" if l["key"] in ks else ""}</td>' for l in LINES) + '</tr>'
    html = head('Applications | Filtration, Smart Textiles, Glass, Burners, Hydrogen, EMI Shielding — QL Metal Fiber',
                'Metal fiber applications: filtration & separation, functional textiles & smart wearables, glass manufacturing, porous media for burners, '
                'water electrolysis & flow battery current collectors, EMI shielding & anti-static, and co-developed applications.',
                'applications.html', og_img='img/en-glass.webp', schema=[crumbs_ld([('Applications', None)])]) + header('applications.html') + phero(
        'Applications', 'Start from your process, <mark>not our catalogue</mark>',
        'Six industries where QL metal fiber is in daily use — plus an open door for the ones we have not met yet. Each page sets out the problem, our approach and the products that solve it.',
        [('Applications', None)], img='img/en-glass.webp', actions=[('Discuss your application', 'contact.html#rfq', 'btn-y')]) + f'''
<section class="sec"><div class="wrap"><div class="inds">{tiles}</div></div></section>
<section class="sec gray"><div class="wrap">
  {sh('Product map', 'Which product line serves which industry', 'The same product lists as on each industry page.')}
  <div class="tscroll rv"><table class="tbl matrix"><thead><tr><th>Industry</th>{head_row}</tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
''' + cta_band("Your industry isn't listed?", 'Metal fiber is a platform material. Tell us your conditions and we will look at material, form and process with you.',
               ('Talk to an engineer', 'contact.html#rfq'), ('Other applications', 'a-other.html')) + footer()
    put('applications.html', html)
    idx('applications.html', 'Applications', 'Industries served by QL metal fiber products.', 'Applications')


def industry_page(i):
    c = C.IND_COPY[i['file']]
    if i['file'] == 'a-other.html':
        return other_page(i, c)
    cards = ''
    for k, pid, label in i['prods']:
        l, p = PBY[(k, pid)]
        cards += pcard(l, p, label=label, **i['over'].get((k, pid), {}))
    stats = [(v, k) for v, k in c['stats']]
    others = ''.join(f'<a href="{o["file"]}">{esc(o["name"])}</a>' for o in INDUSTRIES if o is not i)
    uses = ''.join(f'<li>{ico("check")}{esc(u)}</li>' for u in c['uses'])
    bens = ''.join(f'<li>{ico("check")}{esc(b)}</li>' for b in c['benefits'])
    names = ', '.join((lab or PBY[(k, pid)][1]['name']) for k, pid, lab in i['prods'])
    proof = f'<p class="note" style="margin-top:18px">{esc(c["proof"])}</p>' if c.get('proof') else ''
    html = head(f'{i["name"]} | Metal Fiber Solutions — QL Metal Fiber',
                f'{c["tag"]} {c["short"]} Products: {names}.'[:300], i['file'], og_img=c['hero'],
                schema=[crumbs_ld([('Applications', 'applications.html'), (i['name'], None)])]) + header(i['file']) + phero(
        'Application', esc(i['name']), esc(c['tag']), [('Applications', 'applications.html'), (esc(i['name']), None)], img=c['hero'],
        actions=[('Get a Quote', f'contact.html?product={H.escape(i["name"], quote=True)}#rfq', 'btn-y'), ('Request a sample', 'sample.html', 'btn-o')],
        stats=stats or None) + f'''
<section class="sec"><div class="wrap"><div class="cols2">
  <div class="box rv"><span class="num-l">THE CHALLENGE</span><h3>What goes wrong today</h3><p>{esc(c['challenge'])}</p></div>
  <div class="box y rv"><span class="num-l">OUR APPROACH</span><h3>{esc(c.get('approach_h', 'How QL solves it'))}</h3><p>{esc(c['approach'])}</p></div>
</div>
{f'<div class="cols2 mt-l"><div class="rv"><h2 style="font-size:26px;margin-bottom:16px">Why it works</h2><ul class="ticks">{bens}</ul></div><div class="rv"><h2 style="font-size:26px;margin-bottom:16px">Typical uses</h2><ul class="ticks">{uses}</ul>{proof}</div></div>' if bens else ''}
</div></section>
<section class="sec gray"><div class="wrap">
  {sh('Recommended products', f'Products for {esc(i["name"].lower()) if i["file"] != "a-emi.html" else "EMI shielding &amp; anti-static"}', 'Ask for a sample of any of them, or send your conditions and we will choose for you.')}
  <div class="pgrid">{cards}</div>
</div></section>
<section class="sec tight"><div class="wrap"><p class="eyebrow">Other applications</p><div class="chips">{others}<a href="applications.html">All applications</a></div></div></section>
''' + rfq(title=f'Discuss your {i["name"].lower() if i["file"] != "a-emi.html" else "EMI shielding or anti-static"} application') + footer()
    put(i['file'], html)
    idx(i['file'], i['name'], c['tag'] + ' ' + c['short'], 'Application')


def other_page(i, c):
    props = ''.join(f'<div class="feat rv"><span class="ic">{ico("layers")}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in C.OTHER_PROPS)
    cards = ''.join(pcard(PBY[(k, pid)][0], PBY[(k, pid)][1], label=lab) for k, pid, lab in i['prods'])
    html = head('Other Applications & Co-Development | QL Metal Fiber',
                "Metal fiber conducts, withstands heat and corrosion, can be made porous and can be spun and woven. Your industry isn't listed? Bring your conditions and develop the application with QL.",
                i['file'], og_img='img/other-network.webp', schema=[crumbs_ld([('Applications', 'applications.html'), ('Other Applications', None)])]) + header(i['file']) + phero(
        'Other applications · co-development', "Your industry isn't listed? <mark>It could be the next one.</mark>", esc(c['challenge']),
        [('Applications', 'applications.html'), ('Other Applications', None)], img='img/e17-other.webp',
        actions=[('Tell us your idea', 'contact.html#rfq', 'btn-y')]) + f'''
<section class="sec"><div class="wrap">
  {sh('Why metal fiber', 'One fiber, the properties of metal and textile', 'Combine these properties and the possible uses go far beyond the industries we list.')}
  <div class="feats f3">{props}</div>
</div></section>
<section class="sec gray"><div class="wrap cols2">
  <div class="rv"><p class="eyebrow">Industries we hear from</p><h2>Already asked about in</h2><div class="chips" style="margin-top:18px">{''.join(f'<span>{x}</span>' for x in C.OTHER_INDUSTRIES)}</div></div>
  <div class="rv"><p class="eyebrow">Co-development</p><h2>How we develop it with you</h2>
  <div class="steps" style="grid-template-columns:1fr;gap:20px;margin-top:22px"><div class="step" style="display:grid;grid-template-columns:48px 1fr;gap:0 18px;padding:0"><b style="grid-row:span 2;margin:0">1</b><h3>Tell us your conditions</h3><p>Your industry, the environment and the problem to solve.</p></div>
  <div class="step" style="display:grid;grid-template-columns:48px 1fr;gap:0 18px;padding:0"><b style="grid-row:span 2;margin:0">2</b><h3>Assess feasibility together</h3><p>Our R&amp;D and engineering teams look at material, form and process.</p></div>
  <div class="step" style="display:grid;grid-template-columns:48px 1fr;gap:0 18px;padding:0"><b style="grid-row:span 2;margin:0">3</b><h3>Turn the idea into a product</h3><p>From material selection to product form, step by step with you.</p></div></div></div>
</div></section>
<section class="sec"><div class="wrap">{sh('Starting materials', 'Where new applications usually start', 'Metal fiber, sintered felt, yarn and fabric are the basic forms most new applications grow from.')}<div class="pgrid">{cards}</div></div></section>
''' + rfq(title='Tell us your idea') + footer()
    put(i['file'], html)
    idx(i['file'], i['name'], c['tag'], 'Application')
