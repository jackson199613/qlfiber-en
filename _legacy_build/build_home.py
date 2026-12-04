# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from layout import head, header, footer, w, CTA_BAND, film_block, SITE, COMPANY, MAIL, TEL, ADDR

APPS = [
 ("a-glass.html","Glass Processing","",
  "Roller sleeves, braided sleeves and woven belts that are rated 350–1100&nbsp;°C, stay lint-free and leave no marks on the glass.",
  "img/sleeve-06.webp"),
 ("a-filtration.html","Filtration &amp; Separation","",
  "Cleanable, reusable all-metal media for polymer melt, viscose and hot gas — plus chemical-free oil recovery for solvent extraction.",
  "img/fts-site-huayou.webp"),
 ("a-emi.html","EMI Shielding &amp; Anti-static","",
  "Conductivity comes from the fiber itself, not a coating, so anti-static and shielding performance survives repeated washing.",
  "img/yarn-cloth.webp"),
 ("a-specialty.html","Specialty Materials","",
  "Porous plates, burner media and damping felts where ceramics crack under thermal shock and foams lose strength.",
  "img/jlw-felt.webp"),
 ("a-automotive.html","Automotive","",
  "From glass bending mould covers and heated seats to exhaust treatment and hydraulic filtration.",
  "img/yarn-carseat.webp"),
 ("a-textiles.html","Functional Textiles &amp; Smart Wearables","",
  "Weavable, sewable, washable conductive and heating yarns that run on standard textile equipment.",
  "img/yarn-wearable.webp"),
 ("a-more.html","More Applications · Co-Development","",
  "Not on this list? Tell us your temperature, medium and target properties — we propose the fiber, the form and the alloy, and send samples.",
  "img/sem-felt-02.webp"),
]

LINES = [
 ("p-fiber.html","01","Metal Fiber &amp; Yarn","Bundle-drawn stainless steel fiber down to 2&nbsp;µm, supplied as long fiber, chopped fiber, tow, pure-metal and blended yarn.","img/pc-yarn-blend.webp"),
 ("p-felt.html","02","Sintered Felt &amp; Media","KIA3 / KIA3K / KIC4 sintered felts, 10–60&nbsp;µm absolute, 72–86% porosity, cleanable and reusable.","img/pc-media-felt.webp"),
 ("p-textile.html","03","Technical Textiles &amp; Sleeves","Rope, felt, thread, elastic and braided sleeves, tape and cloth for glass manufacturing, rated 350–1100&nbsp;°C.","img/pc-thermo-elastic.webp"),
 ("p-element.html","04","Filter Elements","Hydraulic, dust collection, air compressor and industrial fluid elements made to drawing, plus pleated metal fiber cartridges.","img/pc-mach-fluid.webp"),
 ("p-equipment.html","05","Oil Recovery Systems","Coalescing oil–water separation for hydrometallurgy — no demulsifiers, single-unit capacity up to 600&nbsp;m³/h.","img/pc-purify-tank.webp"),
]

MATRIX = [
 ("Fiber — long, chopped, tow",        1,1,1,0,1,0),
 ("Wire &amp; yarn — pure, blended, insulated", 1,1,1,-1,1,-1),
 ("Textiles — sleeve, tape, cloth, rope", 1,1,1,1,1,0),
 ("Felt — sintered, needled, damping", 0,1,1,1,0,1),
 ("Plate — porous, burner, sintered mesh", 0,1,1,1,-1,1),
 ("Filter elements",                   -1,1,1,1,-1,-1),
 ("Separation equipment",              -1,0,1,-1,-1,-1),
]
MCOLS = ["Conductive","High&nbsp;temp","Corrosion","Porous / permeable","Flexible / weavable","Damping"]

FAQ = [
 ("How fine can your fiber go, and in which alloys?",
  "Our bundle-drawing line produces stainless steel fiber down to 2&nbsp;µm. Standard alloys are 316L, 304 and 302; we also run FeCrAl, 904L, nickel-based alloys, copper and titanium. Alloy choice is driven by the service temperature and the chemistry of your medium, so tell us both and we will propose the material."),
 ("Do you have a minimum order quantity?",
  "There is no minimum order for glass-processing sleeves — we can supply by the metre so you can trial them on one furnace first. Other product lines are quoted by specification and operating conditions, and we support sampling and application testing before any volume commitment."),
 ("How do I choose between a sintered felt and a wire mesh?",
  "Sintered felt filters in depth: a graded pore structure traps contaminant throughout the thickness, so differential pressure rises slowly and service intervals are long. Woven and sintered mesh filters mainly at the surface and offers higher rigidity, which suits high pressure and frequent back-flushing. Most of our filter elements combine both — felt for the rating, mesh for the structure."),
 ("Will the conductivity of your yarn fade after washing?",
  "No. The conductor is the stainless steel fiber itself, not a metallic coating, so there is no plated layer to crack, oxidise or wear off. Blended yarns can be laundered like ordinary fabric; anti-static and shielding performance does not decline with wash cycles."),
 ("Can you make material to our drawing?",
  "Yes. Fiber diameter, fiber length, yarn count and twist, sleeve inner and outer diameter, filtration rating, thickness, porosity, element dimensions and end fittings are all specified to the application. Separation equipment is sized to the flow you need to treat."),
 ("What do you need from me to recommend a configuration?",
  "Operating temperature, the medium and its chemistry, pressure or flow, the filtration rating or resistance range you need, and what the incumbent material is and how long it lasts. With those five answers we can normally come back with a configuration and a sample plan."),
]

SCHEMA = json.dumps({
 "@context":"https://schema.org","@graph":[
  {"@type":"Organization","@id":SITE+"/#org","name":COMPANY,"alternateName":"QL Metal Fiber",
   "url":SITE+"/","logo":SITE+"/img/logo.png","foundingDate":"2002",
   "description":"Vertically integrated metal fiber manufacturer: micron-scale stainless steel fibers, yarns, technical textiles, sintered filter media, filter elements and separation equipment.",
   "address":{"@type":"PostalAddress","streetAddress":"No. 11 Huangbang Road, Dongxiao Town, Longyan Economic & Technological Development Zone","addressLocality":"Longyan","addressRegion":"Fujian","addressCountry":"CN"},
   "email":MAIL,"telephone":TEL,
   "hasCredential":["ISO 9001 certified quality management system","National High-Tech Enterprise",
                    "National Specialized, Refined, Distinctive and Innovative \"Little Giant\" Enterprise"]},
  {"@type":"WebSite","@id":SITE+"/#web","url":SITE+"/","name":"QL Metal Fiber","publisher":{"@id":SITE+"/#org"},
   "inLanguage":"en"},
  {"@type":"FAQPage","mainEntity":[
    {"@type":"Question","name":q.replace("&nbsp;"," "),
     "acceptedAnswer":{"@type":"Answer","text":a.replace("&nbsp;"," ")}} for q,a in FAQ]}
 ]}, ensure_ascii=False)


def dot(v):
    return '<span class="dot"></span>' if v == 1 else ('<span class="dot o"></span>' if v == 0 else '<span class="dot n"></span>')

app_cards = "".join(
 f'''<a class="appc rv{' d'+str(i%3) if i%3 else ''}" href="{u}">
      <div class="im"><img src="{img}" alt="{t.replace('&amp;','and')}" loading="lazy" width="800" height="600">
        {f'<span class="tag">{tag}</span>' if tag else ''}</div>
      <div class="bd"><h3>{t}</h3><p>{d}</p><span class="more">View solution<svg class="i" style="width:13px;height:13px"><use href="#i-arrow"/></svg></span></div>
     </a>''' for i,(u,t,tag,d,img) in enumerate(APPS) if u != 'a-more.html') + '''<a class="othwide rv" href="a-more.html" style="--bg:url('img/other-network.webp')">
  <div><span class="cat">MORE APPLICATIONS · CO-DEVELOPMENT</span><h3>Your industry isn't listed? It could be the next one.</h3>
  <p>In principle, metal fiber can work in almost any industry — and there are many we have not met yet. Bring us your requirement and we will look for the answer together.</p></div>
  <span class="btn btn-pri">Explore what's possible<svg class="i" style="width:13px;height:13px"><use href="#i-arrow"/></svg></span>
</a>'''

line_cards = "".join(
 f'''<a class="line rv" href="{u}"><div class="im"><img src="{img}" alt="{t.replace('&amp;','and')}" loading="lazy" width="600" height="400"></div>
      <div class="bd"><span class="n">{n}</span><h3>{t}</h3><p>{d}</p></div></a>'''
 for u,n,t,d,img in LINES)

mx_head = "".join(f"<th>{c}</th>" for c in MCOLS)
mx_rows = "".join(
 "<tr><th>" + r[0] + "</th>" + "".join(f"<td>{dot(v)}</td>" for v in r[1:]) + "</tr>" for r in MATRIX)

faq_html = "".join(
 f'''<div class="qa rv"><button type="button" aria-expanded="false"><h3>{q}</h3><span class="pm"></span></button>
     <div class="ans"><div><p>{a}</p></div></div></div>''' for q,a in FAQ)

INTRO = r"""
<div id="qlintro" aria-hidden="true" style="display:none">
  <canvas></canvas>
  <div class="qi-step"><b>01</b><em>Draw</em><span>One wire, drawn down to micron-scale fiber</span></div>
  <div class="qi-name"><span class="qi-mark"><img src="img/logo-mark.png" alt=""></span>
    <h2>QL METAL FIBER</h2></div>
  <div class="qi-sub"><p class="qi-en">FUJIAN QL METAL FIBER CO., LTD.</p><span class="qi-rule"></span><p class="qi-tag">One metal fiber, endless possibilities</p></div>
  <div class="qi-meta"><span>SINCE 2002</span><span>NEEQ 872336</span><span>NATIONAL &ldquo;LITTLE GIANT&rdquo; ENTERPRISE</span></div>
  <div class="qi-flash"></div>
  <button type="button" class="qi-skip">Skip</button>
</div>
<script src="assets/intro.js"></script>
"""

# 2026.12.01 client 6.0: full industry list from each division's profile (names only, no specific uses)
INDUSTRIES = ["Chemical fiber & polyester film", "Petrochemicals", "Chemicals", "Non-ferrous metallurgy", "New energy",
              "Environmental protection", "Edible oil", "Glass manufacturing", "Automotive", "Precision electronics",
              "Electronics & telecom", "Wire & cable", "Semiconductor packaging", "Packaging & printing",
              "High-temperature filtration", "Anti-static weaving", "Flexible signal transmission", "Specialty protection",
              "Smart wearables", "Aerospace", "Marine", "Gas turbines", "Nuclear power"]
ALL_INDS = "".join(f"<i>{x.replace('&', '&amp;')}</i>" for x in INDUSTRIES)

html = head(
 "QL Metal Fiber | Stainless Steel Fiber, Sintered Felt, Filter Elements & Oil Recovery",
 "Fujian QL Metal Fiber manufactures the full chain in-house: micron-scale stainless steel fiber from 2 µm, yarns, technical textiles, sintered filter media, filter elements and oil recovery systems. Samples and application testing before you commit.",
 "index.html",
 "metal fiber, stainless steel fiber, high temperature resistant, corrosion resistant, conductive, anti-static, EMI shielding, high porosity, cleanable and reusable, filtration rating, sintered metal fiber felt, metal filter element, oil water separation, China manufacturer",
 SCHEMA) + header("") + INTRO + f"""
<main>
<section class="hero dk">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <div class="eyebrow rv">Metal fiber, end to end</div>
        <h1 class="h-xl rv d1">When heat, chemistry or current <em>destroys</em> the material you use now, <mark>metal fiber holds.</mark></h1>
        <p class="lead rv d2">We draw stainless steel down to 2&nbsp;µm and build it into yarns, technical textiles, sintered media, filter elements and separation equipment — in our own plants, to your operating conditions.</p>
        <div class="hero-cta rv d3">
          <a class="btn btn-pri" href="applications.html">Find your application<svg><use href="#i-arrow"/></svg></a>
          <a class="btn btn-line" href="sample.html">Request a sample</a>
        </div>
      </div>
      <figure class="hero-fig rv d2" style="margin:0">
        <img src="img/pc-media-felt.webp" alt="Sintered metal fiber felt" width="1200" height="900">
        <figcaption>Sintered metal fiber felt &mdash; 10&ndash;60&nbsp;µm absolute, 72&ndash;86% porosity, cleanable</figcaption>
      </figure>
    </div>

    <div class="stats">
      <div class="stat rv"><b class="num"><span data-count="2">2</span><sup>µm</sup></b><span>Fiber diameter down to</span></div>
      <div class="stat rv d1"><b class="num"><span data-count="62">62</span><sup>pat.</sup></b><span>Granted patents, 16 of them inventions</span></div>
      <div class="stat rv d2"><b class="num"><span data-count="6">6</span><sup>std.</sup></b><span>National &amp; industry standards co-drafted</span></div>
      <div class="stat rv d3"><b class="num"><span data-count="600">600</span><sup>m³/h</sup></b><span>Oil recovery capacity per unit, up to</span></div>
    </div>
  </div>
</section>

<div class="trust"><div class="wrap">
  <span class="chip"><i></i>Established <b>2002</b></span>
  <span class="chip"><i></i>NEEQ-listed <b>872336</b></span>
  <span class="chip"><i></i><b>ISO 9001</b> quality management</span>
  <span class="chip"><i></i>National High-Tech Enterprise</span>
  <span class="chip"><i></i>National &ldquo;Little Giant&rdquo; Enterprise</span>
  <span class="chip"><i></i>In-house SEM &amp; pore-size lab</span>
</div></div>

<section class="sec">
  <div class="wrap">
    <div class="sec-h">
      <div class="eyebrow rv">Application solutions</div>
      <h2 class="h-lg rv d1">Start from your process, not our catalogue.</h2>
      <p class="lead rv d2">Buyers rarely ask what products we have. They ask whether a material will survive their furnace temperature, their solvent, their precision requirement — and for how long. So we organise everything by the conditions you run.</p>
    </div>
    <div class="ind-all rv"><span>Industries we serve</span>{ALL_INDS}</div>
    <div class="g3">{app_cards}</div>
    <p class="rv" style="margin-top:34px"><a class="tlink" href="applications.html">All application solutions, including co-development<svg class="i" style="width:14px;height:14px"><use href="#i-arrow"/></svg></a></p>
  </div>
</section>

<section class="sec alt">
  <div class="wrap">
    <div class="sec-h">
      <div class="eyebrow rv">Material capability map</div>
      <h2 class="h-lg rv d1">One material, seven forms, six properties.</h2>
      <p class="lead rv d2">Metal fiber is a platform, not a single product. The table shows which property each form is actually built for — useful when your requirement does not match a standard catalogue item.</p>
    </div>
    <div class="matrix rv"><div class="tbl-wrap"><table class="mx">
      <thead><tr><th style="text-align:left">Product form</th>{mx_head}</tr></thead>
      <tbody>{mx_rows}</tbody>
    </table></div></div>
    <div class="mx-key rv">
      <span><span class="dot"></span> Core property</span>
      <span><span class="dot o"></span> Achievable on request</span>
      <span><span class="dot n"></span> Not a primary use</span>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-h">
      <div class="eyebrow rv">Product lines</div>
      <h2 class="h-lg rv d1">From a 2&nbsp;µm filament to a 600&nbsp;m³/h skid.</h2>
      <p class="lead rv d2">Every step — drawing, sintering, spinning, weaving, element fabrication and equipment assembly — runs on our own lines, which is why specifications stay consistent batch to batch and customisation does not need a third party.</p>
    </div>
    <div class="lines">{line_cards}</div>
  </div>
</section>

<section class="sec alt">
  <div class="wrap">
    <div class="g2" style="gap:56px;align-items:start">
      <div>
        <div class="eyebrow rv">Why buyers test us first</div>
        <h2 class="h-lg rv d1" style="margin:16px 0 18px">Samples and data before you commit.</h2>
        <p class="lead rv d2">We would rather spend a sample than win an argument. Send the conditions, take the samples, run them on your own line — then decide.</p>
        <div class="cta-row rv d3">
          <a class="btn btn-dark" href="sample.html">Request a sample<svg><use href="#i-arrow"/></svg></a>
        </div>
      </div>
      <div class="rv d1">
        {''.join(f'''<div style="display:flex;gap:18px;padding:22px 0;border-top:1px solid var(--line)">
          <span class="num" style="font-size:12px;color:var(--muted-2);padding-top:4px">{i:02d}</span>
          <div><h3 class="h-md" style="font-size:18.5px;margin-bottom:7px">{t}</h3>
          <p style="color:var(--muted);font-size:14.6px;line-height:1.7">{d}</p></div></div>'''
          for i,(t,d) in enumerate([
            ("Everything made in-house","Fiber drawing, sintering, spinning, weaving, element fabrication and equipment assembly are all ours — so is the responsibility when something needs to change."),
            ("Testing you can check","In-house SEM, pore-size distribution, particle analysis and filtration rigs. We send the data with the sample, not instead of it."),
            ("Standards and patents behind it","Co-drafted 5 national and 1 industry standard; 62 granted patents including 16 inventions."),
            ("Proven at industrial scale","Sintered felt supplied to China's viscose and chemical-fibre industry; oil recovery systems running at nickel-cobalt hydrometallurgy producers, up to 600 m³/h per unit."),
          ],1))}
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-h">
      <div class="eyebrow rv">Common questions</div>
      <h2 class="h-lg rv d1">Answers before the first email.</h2>
    </div>
    <div class="rv">{faq_html}</div>
    <p class="rv" style="margin-top:30px"><a class="tlink" href="resources.html">Full FAQ and downloads<svg class="i" style="width:14px;height:14px"><use href="#i-arrow"/></svg></a></p>
  </div>
</section>

{film_block("Corporate film", "Twenty-four years, in <em>four minutes</em>", "From the drawing bench to sintered media, filter elements and the systems built around them — the plants, the laboratory and the people behind the material. English narration with bilingual subtitles.")}

{CTA_BAND}
</main>
""" + footer()

w("index.html", html)
