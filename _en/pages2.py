# -*- coding: utf-8 -*-
"""Company, capabilities, resources, news, contact and utility pages."""
import html as H
import json
import re
from pages import put, idx, PAGES, INDEX, faq_html, faq_ld, film, FAQD
from data import LINES, INDUSTRIES
from layout import (head, header, footer, phero, sh, rfq, cta_band, crumbs_ld, ico, esc, ARW, SITE,
                    EMAIL, TEL, TEL_RAW, TEL2, TEL2_RAW, ADDR, CO, CAPS, COMPANY, RES)
import content as C
from news_en import NEWS


def subtabs(items, cur):
    return '<div class="tabs" style="margin-bottom:0">' + ''.join(
        f'<a class="{"on" if u == cur else ""}" href="{u}">{t}</a>' for t, u in items) + '</div>'


def tabsec(items, cur):
    return f'<section class="sec tight" style="padding:26px 0 0"><div class="wrap">{subtabs(items, cur)}</div></section>'


# ------------------------------------------------------------------ COMPANY
def about():
    plats = ''.join(f'<div class="box rv"><span class="num-l">{n:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for n, (t, d) in enumerate(C.PLATFORMS, 1))
    html = head('About QL Metal Fiber | Fujian QL Metal Fiber Co., Ltd. — Metal Fiber Manufacturer since 2002',
                'Fujian QL Metal Fiber Co., Ltd. was founded in 2002 in Longyan, China, and is listed on NEEQ (872336). '
                'A national "Little Giant" and High-Tech Enterprise making metal fiber, yarn, textiles, sintered felt, filter elements and filtration systems.',
                'about.html', og_img='img/about-aerial-v4.webp', schema=[crumbs_ld([('Company', None), ('About QL', None)])]) + header('about.html') + phero(
        'Company', 'A metal fiber company that makes the <mark>whole chain</mark>',
        'Founded in 2002 in Longyan, Fujian, and listed on NEEQ since 2017, QL develops and manufactures functional metal fiber and the products made from it — from the fiber itself to the filtration systems built around it.',
        [('Company', None), ('About QL', None)], img='img/about-aerial-v4.webp',
        stats=[('2002', 'Founded'), ('872336', 'NEEQ stock code'), ('200+', 'Employees'), ('62', 'Granted patents')]) + tabsec(COMPANY, 'about.html') + f'''
<section class="sec"><div class="wrap split">
  <div class="sp-t rv">
    <p class="eyebrow">Who we are</p>
    <h2>R&amp;D, manufacturing, sales and technical service under one roof</h2>
    <p>QL is a National High-Tech Enterprise and a national specialized and sophisticated “Little Giant” enterprise. Our in-house composite drawing process turns metal into fiber fine and flexible enough to be spun, woven and sintered — bridging the metal and textile industries.</p>
    <p>Today we offer filtration and separation equipment, filter elements and machined parts, sintered metal fiber felt, metal fiber and yarn, and high-temperature metal fiber products, combining conductivity, high-temperature resistance, flexibility, cut resistance, shielding, vibration damping, high porosity, pressure resistance and corrosion resistance. They are widely used in smart wearables, petrochemicals, hydrometallurgy, new-energy batteries, chemical fiber, hydrogen energy, burners, environmental protection and food processing.</p>
    <p>Our work is organised around six areas: filtration and separation, functional textiles and smart wearables, glass manufacturing, porous media for burners, water electrolysis hydrogen and flow battery current collectors, and EMI shielding and anti-static.</p>
  </div>
  <div class="sp-im mosaic rv"><img src="img/about-showroom.webp" alt="Institute showroom" loading="lazy"><img src="img/about-hall-v3.webp" alt="Institute lobby" loading="lazy"><img src="img/team-yarn2026.webp" alt="QL team" loading="lazy"></div>
</div></section>
<section class="sec gray"><div class="wrap">
  {sh('How we are organised', 'Five manufacturing and research platforms', 'The QL New Materials Innovation Institute brings five complementary platforms together, so new processes move from the lab to volume production quickly.')}
  <div class="cols3">{plats}<a class="box y rv" href="manufacturing.html"><span class="num-l">MORE</span><h3>See our manufacturing</h3><p>Equipment, process chain and what it means for your lead times.</p></a></div>
</div></section>
<section class="sec"><div class="wrap split rev">
  <div class="sp-im rv" style="aspect-ratio:16/9">{film()}</div>
  <div class="sp-t rv"><p class="eyebrow">Corporate film</p><h2>Twenty-four years in four minutes</h2><p>The plants, the laboratory and the people behind QL metal fiber.</p>
  <p class="note" style="margin-top:16px">Our business philosophy: coordinated innovation, joint entrepreneurship and shared benefits.</p></div>
</div></section>
<section class="sec gray"><div class="wrap cols2">
  <div class="rv"><p class="eyebrow">Recognition</p><h2 style="margin-bottom:20px">Recognized for technology and IP</h2><ul class="ticks">{''.join(f'<li>{ico("check")}{esc(r)}</li>' for r in C.RECOGNITION)}</ul></div>
  <div class="rv"><p class="eyebrow">Company details</p><h2 style="margin-bottom:20px">At a glance</h2>
  <table class="tbl"><tbody>
    <tr><th>Legal name</th><td>{CO}</td></tr>
    <tr><th>Founded</th><td>December 2002, Longyan, Fujian, China</td></tr>
    <tr><th>Listing</th><td>National Equities Exchange and Quotations (NEEQ), stock code 872336, since 2017</td></tr>
    <tr><th>Registered capital</th><td>RMB 42.75 million</td></tr>
    <tr><th>Site</th><td>{C.FACTS['site']} of own industrial land; 200+ employees</td></tr>
    <tr><th>Management systems</th><td>ISO 9001 · ISO 14001 · ISO 45001</td></tr>
    <tr><th>Address</th><td>{ADDR}</td></tr>
  </tbody></table></div>
</div></section>
''' + cta_band('Visit our plant in Longyan', 'Buyers are welcome to visit the plants and the institute — original certificates and patent documents can be viewed on site.',
               ('Arrange a visit', 'contact.html?product=Factory%20visit#rfq'), ('Contact', 'contact.html')) + footer()
    put('about.html', html)
    idx('about.html', 'About QL Metal Fiber', 'Founded 2002, NEEQ 872336, national Little Giant and High-Tech Enterprise.', 'Company')


def history():
    items = ''.join(f'<li class="rv"><time>{y}</time><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for y, t, d in C.HISTORY)
    html = head('History | QL Metal Fiber since 2002', 'Milestones of Fujian QL Metal Fiber Co., Ltd.: founded 2002, NEEQ listing 2017, National High-Tech Enterprise, national "Little Giant" enterprise 2025.',
                'history.html', og_img='img/campus-gate-bright.webp', schema=[crumbs_ld([('Company', 'about.html'), ('History', None)])]) + header('history.html') + phero(
        'Company · History', 'From one drawing machine to a <mark>complete industrial chain</mark>',
        'In more than twenty years QL has grown from a single metal fiber product to yarn and fabrics, sintered filter media, filter components and complete filtration equipment.',
        [('Company', 'about.html'), ('History', None)], img='img/campus-gate-bright.webp') + tabsec(COMPANY, 'history.html') + f'''
<section class="sec"><div class="wrap"><ol class="tl">{items}</ol></div></section>
''' + cta_band('Twenty-four years of metal fiber, one conversation away', 'Tell us about your application.') + footer()
    put('history.html', html)
    idx('history.html', 'History', 'Milestones since 2002.', 'Company')


# ------------------------------------------------------------------ CAPABILITIES
def manufacturing():
    gal = [('mfg-draw-line', 'Fiber drawing line'), ('mfg-sinter-01', 'Vacuum sintering furnace'), ('mfg-loom-02', 'Wire mesh weaving'),
           ('mfg-laser-cut', 'Laser cutting'), ('mfg-lathe', 'CNC turning'), ('mfg-press', 'Stamping'), ('mfg-weld', 'Welding and assembly'),
           ('mfg-warehouse-rack', 'Finished goods storage')]
    galh = ''.join(f'<figure class="rv"><img src="img/{f}.webp" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for f, t in gal)
    plats = ''.join(f'<div class="box rv"><span class="num-l">{n:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for n, (t, d) in enumerate(C.PLATFORMS, 1))
    html = head('Manufacturing | Metal Fiber Drawing, Sintering, Weaving & Filter Element Production — QL Metal Fiber',
                'QL makes every key step in-house: composite drawing of 2–100 μm metal fiber, carding, spinning and weaving, web forming, vacuum sintering, pleating, machining, welding, pressure testing and final inspection.',
                'manufacturing.html', og_img='img/mfg-draw-line.webp', schema=[crumbs_ld([('Capabilities', None), ('Manufacturing', None)])]) + header('manufacturing.html') + phero(
        'Capabilities · Manufacturing', 'From metal rod to <mark>2 μm fiber</mark> — and everything after it',
        'Our core process is composite drawing: metal rod drawn step by step into fine wire and then into micron-scale fiber, which we twist, spin, weave or sinter into yarn, fabric, felt and filter components.',
        [('Capabilities', None), ('Manufacturing', None)], img='img/mfg-draw-line.webp',
        stats=[('2–100 μm', 'Fiber diameter range'), ('5', 'Production & research platforms'), ('200+', 'Employees')]) + tabsec(CAPS, 'manufacturing.html') + f'''
<section class="sec"><div class="wrap">
  {sh('Process chain', 'All key steps in our own plants')}
  <div class="steps">
    <div class="step rv"><b>1</b><h3>Composite drawing</h3><p>Rod to wire to fiber, 2–100 μm, in 316L, 304, FeCrAl, Ni, Ti, Cu.</p></div>
    <div class="step rv"><b>2</b><h3>Carding &amp; web forming</h3><p>Fiber into sliver or non-woven web.</p></div>
    <div class="step rv"><b>3</b><h3>Spinning, weaving, sintering</h3><p>Yarn, thread, sleeving, cloth — or vacuum-sintered felt.</p></div>
    <div class="step rv"><b>4</b><h3>Pleating &amp; machining</h3><p>Elements, cores, housings and parts made to drawing.</p></div>
    <div class="step rv"><b>5</b><h3>Testing &amp; release</h3><p>Pressure, sealing and filtration tests; release report per batch.</p></div>
  </div>
</div></section>
<section class="sec gray"><div class="wrap">{sh('Platforms', 'Five production and research platforms')}<div class="cols3">{plats}</div></div></section>
<section class="sec"><div class="wrap">{sh('Plant & equipment', 'From drawing lines to welding bays', 'All photos are from our own plants.')}<div class="gal">{galh}</div></div></section>
<section class="sec gray"><div class="wrap">
  {sh('What it means for you', 'Why in-house matters to a buyer', cls='c')}
  <div class="feats">
    <div class="feat rv"><span class="ic">{ico('shield')}</span><h3>Consistent precision</h3><p>One process chain, one set of controls, from fiber to finished element.</p></div>
    <div class="feat rv"><span class="ic">{ico('box')}</span><h3>Controllable lead times</h3><p>No waiting on outside suppliers for media, cores or machining.</p></div>
    <div class="feat rv"><span class="ic">{ico('ruler')}</span><h3>Customization as routine</h3><p>Rating, temperature, medium, size and connections set to your spec.</p></div>
    <div class="feat rv"><span class="ic">{ico('flask')}</span><h3>Trials on your site</h3><p>For complex liquids we provide pilot equipment free of charge and send technical staff to test on site.</p></div>
  </div>
</div></section>
''' + rfq() + footer()
    put('manufacturing.html', html)
    idx('manufacturing.html', 'Manufacturing', 'Composite drawing, sintering, weaving and filter element production in-house.', 'Capabilities')


def quality():
    certs = ''.join(f'<figure class="cert rv"><img src="{im}" alt="{t} certificate" loading="lazy"><figcaption><b>{t}</b><br><span>{d}</span></figcaption></figure>' for im, t, d in C.CERTS)
    tests = ['Absolute filtration rating', 'Filtration efficiency', 'Porosity', 'Initial and mean bubble point pressure', 'Air permeability (200 Pa)',
             'Thickness', 'Areal density', 'Pressure and sealing tests (filter components)', 'Third-party reports such as RoHS by agreement']
    html = head('Quality & Certifications | ISO 9001, 14001, 45001 — QL Metal Fiber',
                'Four inspection gates, batch traceability and a release report with every shipment. ISO 9001, ISO 14001 and ISO 45001 certified; national "Little Giant" and High-Tech Enterprise.',
                'quality.html', og_img='img/cert-iso9001.webp', schema=[crumbs_ld([('Capabilities', None), ('Quality & Certifications', None)])]) + header('quality.html') + phero(
        'Capabilities · Quality', 'Quality that shows on <mark>your production line</mark>',
        'Incoming inspection, process control and final inspection under an ISO 9001 system, running alongside ISO 14001 and ISO 45001.',
        [('Capabilities', None), ('Quality &amp; Certifications', None)], img='img/mfg-qc-office.webp') + tabsec(CAPS, 'quality.html') + f'''
<section class="sec"><div class="wrap">
  {sh('Inspection', 'Four inspection gates')}
  <div class="cols4">
    <div class="box rv"><span class="num-l">01 · INCOMING · IQC</span><h3>Raw materials</h3><p>Sampled on arrival for grade, wire diameter, chemical composition and mechanical properties; alloy samples retained.</p></div>
    <div class="box rv"><span class="num-l">02 · IN PROCESS · IPQC/PQC</span><h3>Process control</h3><p>Control points at drawing, sliver forming, web laying, sintering, pleating and welding, with traceable process records.</p></div>
    <div class="box rv"><span class="num-l">03 · FINISHED PRODUCT · FQC</span><h3>Finished-product inspection</h3><p>Each model tested for rating, bubble point, air permeability, thickness and appearance; components pressure- and seal-tested.</p></div>
    <div class="box rv"><span class="num-l">04 · OUTGOING · OQC</span><h3>Outgoing inspection</h3><p>The last check before dispatch: order, quantity, packaging, labels, model, batch, shipping documents and transport protection are verified.</p></div>
  </div>
  <div class="cols2 mt-l">
    <div class="rv"><h2 style="font-size:26px;margin-bottom:16px">What we can report</h2><div class="chips">{''.join(f'<span>{t}</span>' for t in tests)}</div></div>
    <div class="box y rv"><h3>Batch traceability</h3><p>Every batch has its own number, with process parameters, inspection data and the release report matched one to one — so if something happens on your line, the cause can be traced quickly.</p></div>
  </div>
</div></section>
<section class="sec gray"><div class="wrap">
  {sh('Certificates', 'Management system certification', 'Scope: design, production and after-sales service of metal fiber and metal wire, high-temperature metal membrane filter media, multi-layer sintered metal mesh and metal filter components (filter elements, filters).')}
  <div class="certs">{certs}<div class="recog rv"><h3>Recognition</h3><ul>{''.join(f'<li>{esc(r)}</li>' for r in C.RECOGNITION)}</ul></div></div>
</div></section>
<section class="sec"><div class="wrap">{sh('Standards', 'Standards we helped write', link=('Patents & standards', 'patents.html'))}{standards_table()}</div></section>
''' + cta_band('Need documents for supplier approval?', 'Certificates, test reports and inspection records are available on request.', ('Request documents', 'downloads.html'), ('Contact', 'contact.html')) + footer()
    put('quality.html', html)
    idx('quality.html', 'Quality & Certifications', 'ISO 9001, 14001, 45001; three inspection gates; batch traceability.', 'Capabilities')


def standards_table():
    rows = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in C.STANDARDS)
    return f'<div class="tscroll rv"><table class="tbl"><thead><tr><th>Standard</th><th>Title</th><th>Type</th><th>Published</th></tr></thead><tbody>{rows}</tbody></table></div>'


def rd():
    dirs = [('Ultra-fine metal fiber production', 'Our own bundle drawing process draws metal into micron-scale fiber — fine, uniform and high in specific surface area. Every product starts here.', 'p-yarn.html', 'Metal Fiber & Yarn', 'mfg-fiber-web'),
            ('Sintering and forming', 'Non-woven laying, layering and vacuum sintering create a gradient pore structure that balances filtration rating and dirt-holding capacity.', 'p-felt.html', 'Sintered Metal Fiber Felt', 'mfg-sinter-03'),
            ('Filter components and equipment', 'From filter elements and discs to oil recovery systems: turning media into products and complete equipment that fit your plant.', 'p-equipment.html', 'Filtration & Separation Equipment', 'fts-scene-03'),
            ('Conductive and heating applications', 'Using the conductivity, heat resistance and weavability of metal fiber to develop conductive thread, insulated wire and functional fabrics.', 'p-fabric.html', 'High-Temperature Metal Fiber Products', 'yarn-heatpad')]
    cards = ''.join(f'''<a class="lcard rv" style="grid-column:span 3" href="{u}"><span class="im"><img src="img/{im}.webp" alt="" loading="lazy"></span><span class="bd"><span class="n">0{n}</span><h3>{t}</h3><p>{d}</p><span class="lnk">{ln}{ARW}</span></span></a>''' for n, (t, d, u, ln, im) in enumerate(dirs, 1))
    html = head('R&D Center | QL New Materials Innovation Institute — QL Metal Fiber',
                'The QL New Materials Innovation Institute is a provincial new-type R&D institution working on ultra-fine fiber, sintering, filter components and conductive and heating applications, with university partners.',
                'rd.html', og_img='img/lab-wide-02.webp', schema=[crumbs_ld([('Capabilities', None), ('R&D Center', None)])]) + header('rd.html') + phero(
        'Capabilities · R&amp;D', 'Finer, more uniform, <mark>more durable</mark> fiber',
        'Through the QL New Materials Innovation Institute we work across the whole chain — from fiber and sintering to filter components and filtration equipment.',
        [('Capabilities', None), ('R&amp;D Center', None)], img='img/e16-rd.webp',
        stats=[('3', 'Provincial R&D platforms'), ('12%+', 'R&D spend as share of revenue'), ('62', 'Granted patents')]) + tabsec(CAPS, 'rd.html') + f'''
<section class="sec"><div class="wrap split">
  <div class="sp-t rv"><p class="eyebrow">QL New Materials Innovation Institute</p><h2>R&amp;D that starts on the shop floor</h2>
  <p>Located in the New Materials Innovation and Entrepreneurship Park of the Longyan High-Tech Zone, the institute is our core platform for materials research, process development and application validation. Working hand in hand with the plants, it shortens the path from lab to line — and feedback from customer sites comes back to R&amp;D faster.</p>
  <ul class="ticks"><li>{ico('check')}Provincial new-type R&amp;D institution</li><li>{ico('check')}Provincial enterprise technology center</li><li>{ico('check')}Provincial postdoctoral innovation practice base</li><li>{ico('check')}Materials and application labs, instrumental analysis area and electron microscope room</li></ul>
  <div class="hero-act"><a class="btn btn-o" href="lab.html">Lab &amp; testing</a><a class="btn btn-o" href="patents.html">Patents &amp; standards</a></div></div>
  <div class="sp-im rv"><img src="img/about-showroom.webp" alt="Institute showroom" loading="lazy"></div>
</div></section>
<section class="sec gray"><div class="wrap">{sh('Technology directions', 'Four directions, each tied to a product line')}<div class="lines">{cards}</div></div></section>
<section class="sec"><div class="wrap cols2">
  <div class="rv"><p class="eyebrow">Partnerships</p><h2 style="margin-bottom:18px">Industry-university research</h2><p>Long-term cooperation with universities and research institutes — joint projects, shared platforms and practice bases.</p><div class="chips" style="margin-top:18px">{''.join(f'<span>{p}</span>' for p in C.PARTNERS)}</div></div>
  <div class="rv"><p class="eyebrow">Work with us</p><h2 style="margin-bottom:18px">Joint development</h2>
  <div class="cols3" style="grid-template-columns:1fr;gap:12px">
    <div class="box"><h3>Sample trials</h3><p>Samples for your application so you can verify performance.</p></div>
    <div class="box"><h3>Non-standard customization</h3><p>Media, components and products to your dimensions, connections and service conditions.</p></div>
    <div class="box"><h3>Joint development</h3><p>Materials and process development with customers or universities for new applications.</p></div></div></div>
</div></section>
''' + rfq(title='Bring us a materials problem') + footer()
    put('rd.html', html)
    idx('rd.html', 'R&D Center', 'QL New Materials Innovation Institute, technology directions, university partners.', 'Capabilities')


def lab():
    eq = [('eq-sem', 'Scanning electron microscope with EDS', 'Shows fiber diameter, bonding and sinter necks directly; EDS identifies elemental composition.'),
          ('eq-afs', 'Atomic fluorescence spectrometer GGX-810', 'Metal element content for material identification, impurity control and incoming checks.'),
          ('eq-sem-col', 'SEM column and detectors', 'Secondary-electron and backscatter modes for surface morphology and compositional contrast.')]
    eqh = ''.join(f'<div class="box rv" style="padding:0;overflow:hidden"><img src="img/{f}.webp" alt="{t}" loading="lazy" style="aspect-ratio:4/3;object-fit:cover;width:100%"><div style="padding:20px 22px"><h3>{t}</h3><p>{d}</p></div></div>' for f, t, d in eq)
    gal = [('sem-felt-01', 'Sintered felt under SEM'), ('sem-mesh-01', 'Wire mesh under SEM'), ('lab-op-01', 'Operating instruments'), ('lab-chem-01', 'Fume hood and sample preparation'),
           ('lab-op-02', 'Loading an SEM sample'), ('lab-chem-03', 'Materials laboratory'), ('sem-felt-02', 'Fiber bonding under SEM'), ('lab-wide-01', 'Instrumental analysis area')]
    galh = ''.join(f'<figure class="rv"><img src="img/{f}.webp" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for f, t in gal)
    html = head('Lab & Testing | SEM, EDS, Filtration Testing and Test Reports — QL Metal Fiber',
                'QL laboratory and testing: SEM with EDS, atomic fluorescence spectrometry, filtration application trials, release inspection reports, type tests and third-party testing.',
                'lab.html', og_img='img/lab-op-01.webp', schema=[crumbs_ld([('Capabilities', None), ('Lab & Testing', None)])]) + header('lab.html') + phero(
        'Capabilities · Lab &amp; testing', 'Specifications are <mark>measured</mark>, not written down',
        'Professional test instruments and a complete materials analysis system — for filtration application trials, solution design and performance analysis in service.',
        [('Capabilities', None), ('Lab &amp; Testing', None)], img='img/lab-op-01.webp') + tabsec(CAPS, 'lab.html') + f'''
<section class="sec"><div class="wrap">{sh('Equipment', 'Analytical equipment we own')}<div class="cols3">{eqh}</div></div></section>
<section class="sec gray"><div class="wrap cols2">
  <div class="rv"><p class="eyebrow">Reports</p><h2 style="margin-bottom:18px">Report types</h2>
  <ul class="ticks"><li>{ico('check')}<span><b>Release inspection report</b> — ships with the goods: rating, bubble point, air permeability, thickness and appearance, traceable to batch.</span></li>
  <li>{ico('check')}<span><b>Type test report</b> — full performance verification for a new model or process.</span></li>
  <li>{ico('check')}<span><b>Third-party testing</b> — by an independent body when you or your market require it.</span></li></ul></div>
  <div class="box y rv"><h3>Filtration application trials</h3><p>We run filtration trials, design filtration solutions and analyse performance in use. For complex applications we provide pilot equipment and send technical staff to test on site. Complex problems are tackled with Tianjin University, Shanghai Research Institute of Chemical Industry, Central South University, Xiamen University, Tongji University and others.</p></div>
</div></section>
<section class="sec"><div class="wrap">{sh('Inside the lab', 'Laboratory and SEM images', 'All photos are real.')}<div class="gal">{galh}</div></div></section>
''' + rfq(title='Send us a sample to test') + footer()
    put('lab.html', html)
    idx('lab.html', 'Lab & Testing', 'SEM, EDS, filtration trials and test reports.', 'Capabilities')


def patents():
    html = head('Patents & Standards | 62 Patents, 5 National and 1 Industry Standard — QL Metal Fiber',
                'QL Metal Fiber holds 62 patents granted by CNIPA and has co-drafted 5 national standards and 1 industry standard, including GB/T 20100—2016 for sintered stainless steel fiber felt.',
                'patents.html', og_img='img/about-showroom.webp', schema=[crumbs_ld([('Capabilities', None), ('Patents & Standards', None)])]) + header('patents.html') + phero(
        'Capabilities · Patents &amp; standards', '62 patents, <mark>6 standards</mark>',
        'As a member of the national committee on particle characterization, sorting and sieves, QL not only makes products — it helps define how the industry measures them.',
        [('Capabilities', None), ('Patents &amp; Standards', None)], img='img/e16-patents.webp',
        stats=[('62', 'Patents granted by CNIPA'), ('5', 'National standards co-drafted'), ('1', 'Industry standard co-drafted')]) + tabsec(CAPS, 'patents.html') + f'''
<section class="sec"><div class="wrap">
  {sh('Standards', 'Standards we co-drafted')}{standards_table()}
  <p class="note mt-l">Chairman and chief engineer Huang Chaoqiang is among the principal drafters of all of the above. QL is a member of the 8th National Technical Committee for Standardization of Separation Machinery and the 6th National Technical Committee on Particle Characterization, Sorting and Sieves.</p>
</div></section>
<section class="sec gray"><div class="wrap cols3">
  <div class="box rv"><span class="num-l">PATENTS</span><h3>62 granted patents</h3><p>Covering metal fiber production, sintered filter media, filter components and filtration equipment.</p></div>
  <div class="box rv"><span class="num-l">IP</span><h3>Candidate National IP Demonstration Enterprise</h3><p>Selected by the China National Intellectual Property Administration for 2025–2027.</p></div>
  <div class="box rv"><span class="num-l">ON SITE</span><h3>Original documents</h3><p>Patent certificates and certification documents can be viewed during a visit.</p></div>
</div></section>
''' + cta_band('Looking for a technology partner?', 'Talk to our engineers about co-development, licensing questions or custom materials.', ('Contact R&D', 'contact.html#rfq'), ('R&D center', 'rd.html')) + footer()
    put('patents.html', html)
    idx('patents.html', 'Patents & Standards', '62 patents; GB/T 20100, GB/T 17492, GB/T 21648, GB/T 45969, GB/T 5330, JB/T 13511.', 'Capabilities')


# ------------------------------------------------------------------ NEWS & ARTICLES
def news_pages():
    first = NEWS[0]
    big = f'''<article class="ncard big rv"><a class="im" href="{first['slug']}.html"><img src="{first['img']}" alt="" loading="lazy"></a><div class="bd">
<div class="meta"><b>{first['cat']}</b><time>{first['date']}</time></div><h3><a href="{first['slug']}.html">{esc(first['title'])}</a></h3><p>{esc(first['sum'])}</p><a class="lnk" href="{first['slug']}.html">Read{ARW}</a></div></article>'''
    cards = ''.join(f'''<article class="ncard rv"><a class="im" href="{n['slug']}.html"><img src="{n['img']}" alt="" loading="lazy"></a><div class="bd">
<div class="meta"><b>{n['cat']}</b><time>{n['date']}</time></div><h3><a href="{n['slug']}.html">{esc(n['title'])}</a></h3><p>{esc(n['sum'])}</p><a class="lnk" href="{n['slug']}.html">Read{ARW}</a></div></article>''' for n in NEWS[1:])
    html = head('News | QL Metal Fiber', 'Company news, events and recognition from Fujian QL Metal Fiber Co., Ltd.', 'news.html',
                og_img=first['img'], schema=[crumbs_ld([('Company', 'about.html'), ('News', None)])]) + header('news.html') + phero(
        'Company · News', 'News from QL', 'Products, events, recognition and what is new in the lab.', [('Company', 'about.html'), ('News', None)]) + tabsec(COMPANY, 'news.html') + f'''
<section class="sec"><div class="wrap"><div class="ngrid">{big}{cards}</div>
<p class="note mt-l">Looking for technical reading? See our <a class="lnk" href="insights.html">technical articles{ARW}</a></p></div></section>
''' + footer()
    put('news.html', html)
    idx('news.html', 'News', 'Company news and events.', 'Company')
    for k, n in enumerate(NEWS):
        body = ''
        for p in n['body']:
            body += f'<h2>{p[3:]}</h2>' if p.startswith('## ') else f'<p>{p}</p>'
        gal = ''.join(f'<figure><img src="{g}" alt="{esc(c)}" loading="lazy"><figcaption>{esc(c)}</figcaption></figure>' for g, c in n['gal'])
        prev_n = NEWS[k + 1] if k + 1 < len(NEWS) else None
        next_n = NEWS[k - 1] if k > 0 else None
        more = ''.join(f'<li><a href="{m["slug"]}.html" style="font-size:14.5px">{esc(m["title"])}</a></li>' for m in [x for x in NEWS if x is not n][:4])
        nav = '<div class="cols2 mt-l">' + (f'<a class="box" href="{prev_n["slug"]}.html"><span class="num-l">← OLDER</span><h3 style="font-size:16px">{esc(prev_n["title"])}</h3></a>' if prev_n else '<span></span>') + \
              (f'<a class="box" href="{next_n["slug"]}.html"><span class="num-l">NEWER →</span><h3 style="font-size:16px">{esc(next_n["title"])}</h3></a>' if next_n else '') + '</div>'
        ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": n['title'], "datePublished": n['date'],
              "image": [f'{SITE}/{n["img"]}'], "publisher": {"@type": "Organization", "name": CO, "logo": {"@type": "ImageObject", "url": f'{SITE}/img/logo-mark.png'}},
              "description": n['sum']}
        html = head(f'{n["title"]} | QL Metal Fiber News', n['sum'], f'{n["slug"]}.html', og_img=n['img'],
                    schema=[crumbs_ld([('News', 'news.html'), (n['title'], None)]), ld]) + header(f'{n["slug"]}.html') + f'''
<section class="phero"><div class="wrap ph-g"><div class="ph-t">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><i>/</i><a href="news.html">News</a><i>/</i><span aria-current="page">{n['cat']}</span></nav>
<p class="eyebrow">{n['cat']}</p><h1 style="font-size:clamp(28px,3.2vw,42px)">{esc(n['title'])}</h1><div class="art-meta"><time>{n['date']}</time><span>Fujian QL Metal Fiber Co., Ltd.</span></div></div></div></section>
<section class="sec"><div class="wrap art">
  <article class="prose"><figure><img src="{n['img']}" alt="" ></figure><p class="lead" style="font-size:18px">{esc(n['sum'])}</p>{body}{f'<div class="gal g3" style="grid-template-columns:repeat(2,1fr);margin-top:26px">{gal}</div>' if gal else ''}{nav}</article>
  <aside class="art-side"><div class="box y"><h3>Talk to an engineer</h3><p>Questions about the products in this story?</p><p style="margin-top:14px"><a class="btn btn-y sm" href="contact.html#rfq">Get a Quote{ARW}</a></p></div>
  <div class="box"><h3>More news</h3><ul class="ticks" style="margin-top:10px">{more}</ul></div></aside>
</div></section>
''' + footer()
        put(f'{n["slug"]}.html', html)
        idx(f'{n["slug"]}.html', n['title'], n['sum'], 'News')


ARTS = [('article-1', 'Selection', 'Sintered felt or filter cloth? Four deciding conditions', 'How to choose between sintered metal fiber felt and filter cloth by temperature, corrosiveness, rating and regeneration — with a quick reference table.', 'img/sem-felt-01.webp'),
        ('article-2', 'Comparison', 'Why bubble point and air permeability always trade off', 'What the two datasheet numbers mean, shown with measured KIA3 series data, and how to use them in selection.', 'img/micro-network.webp'),
        ('article-6', 'Principles', "Why the shielding of metal fiber doesn't wash out", 'Coating versus intrinsic conductivity, and what the blend ratio decides in anti-static and shielding fabrics.', 'img/micro-drawing.webp'),
        ('article-8', 'Comparison', 'Sintered metal fiber felt vs. metal wire mesh', 'Depth versus surface filtration, dirt-holding capacity, strength and backwashing compared — and how the two work together.', 'img/media-05.webp')]


def article_body(slug):
    s = open(f'/tmp/conv/{slug}.html', encoding='utf8').read()
    i = s.find('<figure class="art-fig'); j = s.find('<div class="art-foot')
    seg = s[i:j]
    seg = seg.replace(' rv"', '"').replace('class="tbl-wrap"', 'class="tscroll"')
    seg = re.sub(r'<a href="selector.html">[^<]*</a>\s*', '', seg)
    seg = seg.replace('use the to get an initial direction, and', 'send them to us, and').replace('Give us the four parameters (medium, temperature, pressure and rating), use the ', 'Give us the four parameters (medium, temperature, pressure and rating) ')
    seg = seg.replace('contact.html#inq', 'contact.html#rfq').replace('<figure class="art-fig">', '<figure>')
    seg = re.sub(r'</div>\s*$', '', seg.strip())
    return seg


def insights():
    cards = ''.join(f'''<article class="ncard rv"><a class="im" href="{a}.html"><img src="{im}" alt="" loading="lazy"></a><div class="bd"><div class="meta"><b>{c}</b></div>
<h3><a href="{a}.html">{esc(t)}</a></h3><p>{esc(d)}</p><a class="lnk" href="{a}.html">Read{ARW}</a></div></article>''' for a, c, t, d, im in ARTS)
    html = head('Technical Articles | Filtration Media Selection and Metal Fiber Know-how — QL Metal Fiber',
                'Practical articles by QL engineers on choosing filter media, reading bubble point and air permeability, wash-resistant shielding, and sintered felt versus wire mesh.',
                'insights.html', og_img='img/sem-felt-01.webp', schema=[crumbs_ld([('Resources', None), ('Technical Articles', None)])]) + header('insights.html') + phero(
        'Resources · Technical articles', 'Written by engineers, <mark>for engineers</mark>',
        'The questions buyers actually meet in selection, commissioning and operation — and how we answer them.',
        [('Resources', None), ('Technical Articles', None)]) + tabsec(RES, 'insights.html') + f'''
<section class="sec"><div class="wrap"><div class="ngrid n2">{cards}</div></div></section>
''' + cta_band('Have a selection question?', 'Send us your conditions and an engineer will answer within one working day.') + footer()
    put('insights.html', html)
    idx('insights.html', 'Technical Articles', 'Filter media selection and metal fiber know-how.', 'Resources')
    for k, (a, c, t, d, im) in enumerate(ARTS):
        body = article_body(a)
        date = re.search(r'<span class="num">(\d{4}-\d\d-\d\d)</span>', open(f'/tmp/conv/{a}.html', encoding='utf8').read())
        date = date.group(1) if date else '2026-10-28'
        ld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": t, "datePublished": date, "description": d,
              "author": {"@type": "Organization", "name": "QL technical team"}, "publisher": {"@type": "Organization", "name": CO}}
        other = ''.join(f'<li><a href="{x[0]}.html" style="font-size:14.5px">{esc(x[2])}</a></li>' for x in ARTS if x[0] != a)
        html = head(f'{t} | QL Metal Fiber', d, f'{a}.html', og_img=im, schema=[crumbs_ld([('Technical Articles', 'insights.html'), (t, None)]), ld]) + header(f'{a}.html') + f'''
<section class="phero"><div class="wrap ph-g"><div class="ph-t">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><i>/</i><a href="insights.html">Technical Articles</a><i>/</i><span aria-current="page">{c}</span></nav>
<p class="eyebrow">{c} · technical article</p><h1 style="font-size:clamp(28px,3.2vw,42px)">{esc(t)}</h1><div class="art-meta"><time>{date}</time><span>QL technical team</span></div></div></div></section>
<section class="sec"><div class="wrap art">
  <article class="prose">{body}</article>
  <aside class="art-side"><div class="box y"><h3>Ask an engineer</h3><p>Send your medium, temperature, pressure and rating — we reply within one working day.</p><p style="margin-top:14px"><a class="btn btn-y sm" href="contact.html#rfq">Get a Quote{ARW}</a></p></div>
  <div class="box"><h3>More articles</h3><ul class="ticks" style="margin-top:10px">{other}</ul></div></aside>
</div></section>
''' + footer()
        put(f'{a}.html', html)
        idx(f'{a}.html', t, d, 'Technical article')


def faq():
    groups = ''
    nav = ''
    alls = []
    for n, (g, items) in enumerate(C.FAQ):
        gid = f'g{n+1}'
        nav += f'<a href="#{gid}">{esc(g)}</a>'
        groups += f'<div class="faq-grp" id="{gid}"><h2>{esc(g)}</h2>{faq_html(items)}</div>'
        alls += items
        for q, a in items:
            idx(f'faq.html#{gid}', q, a, 'FAQ')
    html = head('FAQ | Samples, MOQ, Filter Media, Metal Fiber Yarn and Oil Recovery Systems — QL Metal Fiber',
                'Answers to buyers’ common questions: samples and minimum orders, custom manufacturing, test reports, sintered felt selection, metal fiber yarn and the QL oil recovery system.',
                'faq.html', schema=[crumbs_ld([('Resources', None), ('FAQ', None)]), faq_ld(alls)]) + header('faq.html') + phero(
        'Resources · FAQ', 'Frequently asked questions', "Straight answers to what buyers ask us most. Don't see yours? Ask an engineer.",
        [('Resources', None), ('FAQ', None)], actions=[('Ask an engineer', 'contact.html#rfq', 'btn-y')]) + tabsec(RES, 'faq.html') + f'''
<section class="sec"><div class="wrap faq-side"><nav class="faq-nav" aria-label="FAQ topics">{nav}</nav><div>{groups}</div></div></section>
''' + rfq(title='Still have a question?') + footer()
    put('faq.html', html)


def glossary():
    s = open('/tmp/conv/glossary.html', encoding='utf8').read()
    m = re.search(r'"@type":"DefinedTermSet".*?"hasDefinedTerm":(\[.*?\])\}</script>', s, re.S)
    terms = json.loads(m.group(1))
    for t in terms:  # English-site red line: no aerospace references
        t['description'] = re.sub(r'\s*[^.]*aerospace[^.]*\.', '', t['description']).strip()
    items = ''.join(f'<div class="box rv" id="t{n}"><h3>{esc(t["name"])}</h3><p>{esc(t["description"])}</p></div>' for n, t in enumerate(terms))
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Metal fiber and filtration terms",
          "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t['name'], "description": t['description']} for t in terms]}
    html = head('Glossary | Filtration Rating, Porosity, Bubble Point and More — QL Metal Fiber',
                'Metal fiber and filtration terms explained: filtration rating, porosity, air permeability, bubble point, dirt-holding capacity, gradient pore structure, coalescence and more.',
                'glossary.html', schema=[crumbs_ld([('Resources', None), ('Glossary', None)]), ld]) + header('glossary.html') + phero(
        'Resources · Glossary', 'The words on a datasheet, <mark>explained</mark>',
        'Misunderstandings in selection often come from reading the same parameter differently. This is how QL defines the terms in our datasheets and proposals.',
        [('Resources', None), ('Glossary', None)]) + tabsec(RES, 'glossary.html') + f'''
<section class="sec"><div class="wrap cols2">{items}</div></section>
''' + cta_band("Can't find the term you need?", 'Ask an engineer — we reply within one working day.') + footer()
    put('glossary.html', html)
    for n, t in enumerate(terms):
        idx(f'glossary.html#t{n}', t['name'], t['description'], 'Glossary')


def downloads():
    docs = [('Company profile', 'Who we are, capabilities, certifications — PDF', 'Company profile'),
            ('Filtration & separation equipment brochure', 'QL Filtration System, Fiber Oil Recovery System, Gas Dust Removal System', 'Filtration & separation equipment brochure'),
            ('Filter elements catalogue', 'Hydraulic, dust collector, air compressor and industrial fluid elements', 'Filter elements catalogue'),
            ('Sintered metal fiber felt datasheet', 'Ratings, bubble point, air permeability, thickness', 'Sintered metal fiber felt datasheet'),
            ('Metal fiber & yarn catalogue', 'Fiber, thread, yarn, insulated wire, tape and fabric', 'Metal fiber & yarn catalogue'),
            ('High-temperature metal fiber products for glass', 'Rope, felt, elastic and braided sleeving, tape and cloth', 'High-temperature products catalogue'),
            ('ISO 9001 / 14001 / 45001 certificates', 'Management system certificates', 'ISO certificates'),
            ('RoHS test report — metal fiber thread', 'Third-party test report', 'RoHS test report (metal fiber thread)')]
    items = ''.join(f'<div class="dl-i rv"><span class="ic">{ico("file")}</span><div><h3>{t}</h3><p>{d}</p></div><a class="btn btn-o xs" href="contact.html?doc={H.escape(q, quote=True)}#rfq">{ico("download")}Request</a></div>' for t, d, q in docs)
    html = head('Downloads | Brochures, Datasheets and Certificates — QL Metal Fiber',
                'Request QL Metal Fiber brochures, datasheets, catalogues, ISO certificates and test reports. Sent by email within one working day.',
                'downloads.html', schema=[crumbs_ld([('Resources', None), ('Downloads', None)])]) + header('downloads.html') + phero(
        'Resources · Downloads', 'Brochures, datasheets <mark>&amp; certificates</mark>',
        'Choose a document and we will email the current version — usually within one working day, together with any datasheet you need for your application.',
        [('Resources', None), ('Downloads', None)]) + tabsec(RES, 'downloads.html') + f'''
<section class="sec"><div class="wrap"><div class="dl">{items}</div><p class="note mt-l">Documents are sent on request so that you always receive the latest revision and an engineer can add the data relevant to your application.</p></div></section>
''' + rfq(title='Request documents') + footer()
    put('downloads.html', html)
    idx('downloads.html', 'Downloads', 'Brochures, datasheets, certificates and test reports.', 'Resources')


# ------------------------------------------------------------------ CONTACT
def contact():
    map_q = 'Huangbang Road, Dongxiao, Longyan, Fujian, China'
    html = head('Contact QL Metal Fiber | Request a Quote', f'Contact {CO}: email {EMAIL}, phone {TEL}. Send your operating conditions or drawing and an engineer replies within one working day.',
                'contact.html', schema=[crumbs_ld([('Contact', None)])]) + header('contact.html') + phero(
        'Contact', 'Send us your conditions — <mark>we reply within one working day</mark>',
        'Sales and technical questions go to the same team of engineers. Attach a drawing or spec sheet if you have one.',
        [('Contact', None)]) + f'''
<section class="sec tight"><div class="wrap cols3">
  <div class="box rv"><span class="num-l">EMAIL</span><h3><a href="mailto:{EMAIL}">{EMAIL}</a></h3><p>Sales, technical and document requests.</p></div>
  <div class="box rv"><span class="num-l">PHONE</span><h3><a href="tel:{TEL_RAW}">{TEL}</a></h3><p>Sales & technical · switchboard <a href="tel:{TEL2_RAW}">{TEL2}</a>. The mobile number is also our WeChat ID.</p></div>
  <div class="box rv"><span class="num-l">ADDRESS</span><h3>Longyan, Fujian, China</h3><p>{ADDR}</p></div>
</div></section>
''' + rfq(title='Request a quote', bg=True) + f'''
<section class="sec"><div class="wrap split">
  <div class="sp-t rv"><p class="eyebrow">Visit us</p><h2>Plant and institute in Longyan</h2><p>Buyers are welcome to visit our plants and the QL New Materials Innovation Institute. Tell us your dates and we will arrange the visit and pick-up.</p>
  <ul class="ticks"><li>{ico('check')}Nearest airport: Longyan Guanzhishan Airport (LCX); Xiamen (XMN) by high-speed rail</li><li>{ico('check')}Original certificates and patent documents available on site</li></ul></div>
  <div class="sp-im rv" style="aspect-ratio:4/3"><iframe title="Map: QL Metal Fiber, Longyan" src="https://www.google.com/maps?q={H.escape(map_q)}&amp;output=embed" style="border:0;width:100%;height:100%" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>
''' + footer()
    put('contact.html', html)
    idx('contact.html', 'Contact', f'{EMAIL} · {TEL} · {ADDR}', 'Contact')


def sample():
    html = head('Request a Sample | Free Samples of Stock Items — QL Metal Fiber',
                'Free small samples of standard stock items (freight collect), usually shipped within 1–3 days. Tell us the product, specification and application.',
                'sample.html', schema=[crumbs_ld([('Request a Sample', None)])]) + header('sample.html') + phero(
        'Samples', 'Test it on <mark>your own line</mark> first',
        'Free small samples of standard stock items (freight collect), usually shipped within 1–3 days. For complex applications we can send technical staff to test on site.',
        [('Request a Sample', None)], img='img/media-01.webp') + f'''
<section class="sec"><div class="wrap rfq-g">
  <div class="rfq-t">
    <p class="eyebrow">Sample policy</p><h2>How samples work</h2>
    <ul class="ticks"><li>{ico('check')}<span><b>Stock items:</b> free small samples, you pay the freight.</span></li><li>{ico('check')}<span><b>Shipping:</b> stock samples usually ship in 1–3 days; for custom samples we confirm the lead time.</span></li>
    <li>{ico('check')}<span><b>Custom specifications</b> (special widths, alloys, connections) are reviewed first and may carry a sampling charge.</span></li>
    <li>{ico('check')}<span><b>On-site trials:</b> for complex liquids we can provide pilot oil recovery equipment free of charge and send technical staff.</span></li></ul>
    <p class="note">Tip: send the model of the media you use now, or your connection dimensions, and we can ship a directly comparable specification.</p>
  </div>
  <form class="form card" name="sample" method="POST" action="sample.html?sent=1" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data">
    <input type="hidden" name="form-name" value="sample"><p class="hp"><label>Leave empty <input name="bot-field"></label></p>
    <div class="f2"><label>Name *<input name="name" required autocomplete="name"></label><label>Email *<input type="email" name="email" required autocomplete="email"></label></div>
    <div class="f2"><label>Company *<input name="company" required autocomplete="organization"></label><label>Phone / WhatsApp<input name="phone" autocomplete="tel"></label></div>
    <div class="f2"><label>Product *<input name="product" required placeholder="e.g. Sintered Metal Fiber Felt"></label><label>Specification / model<input name="spec" placeholder="e.g. 25 μm, or your current model"></label></div>
    <label>Application<textarea name="message" rows="3" placeholder="Medium, temperature, pressure, rating — and what you want to verify"></textarea></label>
    <label>Shipping address *<textarea name="address" rows="2" required placeholder="Company, recipient, full address, country"></textarea></label>
    <label class="file">{ico('upload')}<span>Attach drawing or spec (optional, max 8 MB)</span><input type="file" name="attachment"></label>
    <button class="btn btn-y" type="submit">Request sample{ARW}</button>
    <p class="fnote">We will confirm the specification and shipping method by email. <a href="privacy.html">Privacy policy</a>.</p>
    <p class="fmsg" role="status" hidden></p>
  </form>
</div></section>
''' + footer()
    put('sample.html', html)
    idx('sample.html', 'Request a sample', 'Free small samples of stock items, shipped in 1–3 days.', 'Contact')


def privacy():
    html = head('Privacy Policy | QL Metal Fiber', 'How QL Metal Fiber collects, uses and stores information submitted through this website.', 'privacy.html',
                schema=[crumbs_ld([('Privacy Policy', None)])]) + header('privacy.html') + phero('Legal', 'Privacy policy', 'This policy applies to visits to this website and to forms submitted on it.', [('Privacy Policy', None)]) + f'''
<section class="sec"><div class="wrap prose">
<h2>What we collect</h2><p>When you send an enquiry, a sample request or a document request, we collect the details you choose to give — such as your name, email, phone, company, country, operating conditions and shipping address — and any file you attach.</p>
<p>To understand how the site is used we may use web analytics that record anonymous information such as the referring page, pages viewed, time on page and approximate region. These figures are used only for business analysis.</p>
<h2>How we use it</h2><p>Only to answer your enquiry, prepare quotations and samples, send documents, provide technical support and improve this website. We do not sell or rent your information or pass it to third parties unrelated to your enquiry.</p>
<h2>Storage</h2><p>Messages and enquiries are visible only to QL staff and are never shown on the public site. They are forwarded to our designated mailbox and kept for order traceability and after-sales service.</p>
<h2>Cookies</h2><p>The site may use cookies or similar technologies to remember preferences and for statistics. You can refuse cookies in your browser; some features may then work less well.</p>
<h2>Your rights</h2><p>You can ask us to access, correct or delete the personal information we hold about you by writing to <a href="mailto:{EMAIL}">{EMAIL}</a>. We act promptly once we have verified your identity.</p>
<h2 id="legal">Legal notice</h2><p>Unless stated otherwise, the text, images, charts, video and design of this website are the property of {CO} and may not be copied or used commercially without written permission. “强纶” and “QL” are trademarks or trade names of the company. Product data and application advice are for reference; final selection is confirmed by both parties’ engineers, and the order and technical agreement prevail. Specifications may change without notice. Company information on this site is not investment advice; the company’s official disclosures are published on NEEQ.</p>
<h2>Contact</h2><p>{CO}, {ADDR}. Phone {TEL} / {TEL2}. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><p>Last updated: December 2026.</p>
</div></section>
''' + footer()
    put('privacy.html', html)


def search():
    html = head('Search | QL Metal Fiber', 'Search QL Metal Fiber products, applications, technical articles and FAQs.', 'search.html', noindex=False) + header('search.html') + phero(
        'Search', 'Search the site', 'Products, applications, technical questions — for example “bubble point”, “oil recovery”, “2 μm” or “sleeving”.', [('Search', None)]) + f'''
<section class="sec"><div class="wrap">
  <form class="search-box" role="search" onsubmit="return false"><input id="sq" type="search" placeholder="Type a keyword…" aria-label="Search" autofocus></form>
  <p id="scount" style="margin-top:16px;color:var(--muted)"></p><ul class="sr" id="sres"></ul>
</div></section>
<script>window.QL_INDEX=__INDEX__;</script>
''' + footer()
    put('search.html', html)


def sitemap_page():
    groups = [('Products', [('Products', 'products.html')] + [(l['name'], l['file']) for l in LINES]),
              ('Applications', [('Applications', 'applications.html')] + [(i['name'], i['file']) for i in INDUSTRIES]),
              ('Capabilities', [(H.unescape(t), u) for t, u in CAPS]), ('Company', [(H.unescape(t), u) for t, u in COMPANY] + [(n['title'], n['slug'] + '.html') for n in NEWS]),
              ('Resources', [(H.unescape(t), u) for t, u in RES] + [(a[2], a[0] + '.html') for a in ARTS]),
              ('Contact & legal', [('Contact', 'contact.html'), ('Search', 'search.html'), ('Privacy policy', 'privacy.html')])]
    cols = ''.join(f'<div class="box"><h3>{g}</h3><ul class="ticks" style="margin-top:12px">' + ''.join(f'<li><a href="{u}" style="font-size:14.5px">{esc(t)}</a></li>' for t, u in items) + '</ul></div>' for g, items in groups)
    html = head('Sitemap | QL Metal Fiber', 'All pages on the QL Metal Fiber website.', 'sitemap.html') + header('sitemap.html') + phero('Sitemap', 'Every page at a glance', '', [('Sitemap', None)]) + f'''
<section class="sec"><div class="wrap cols3">{cols}</div></section>''' + footer()
    put('sitemap.html', html)


def notfound():
    html = head('Page not found | QL Metal Fiber', 'The page you are looking for does not exist or has moved.', '404.html', noindex=True) + header('404.html') + phero(
        '404', "We couldn't find that page", 'The link may be out of date. One of these will probably help.', [('Page not found', None)],
        actions=[('Browse products', 'products.html', 'btn-y'), ('Applications', 'applications.html', 'btn-o'), ('Contact', 'contact.html', 'btn-o')]) + footer()
    put('404.html', html)
