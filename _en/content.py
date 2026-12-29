# -*- coding: utf-8 -*-
"""English-site copy that is NOT product content: industry narratives, company facts, FAQ, news.

Facts come from the client's materials as used on the Chinese site; the wording is written for overseas
buyers. Red lines for the English site (立德引擎 one-page positioning, Nov 2026): no aerospace / military
content, no naming of Chinese customers, no absolute claims ("No.1", "leading") — use verifiable facts.
"""

# ---------- industries (product lists come from the Chinese site; see data.INDUSTRIES) ----------
IND_COPY = {
    'a-filtration.html': dict(
        tile='en-filtration', hero='img/e16-filtration.webp',
        tag='High temperature, high viscosity, aggressive media — where filter paper and cloth give up.',
        short='Polymer melt and viscose filtration, process fluids, hot gas and oil removal from extraction liquors.',
        challenge=('In polymer melt and viscose filtration, filter paper and cloth cannot take the heat and pressure, '
                   'and wire mesh clogs and breaks. In solvent-extraction circuits, micron-size emulsified oil carries '
                   'over and fouls the resin and membranes downstream.'),
        approach=("Built around core components that use our sintered metal fiber felt and sintered mesh as the filter media, combined with other separation methods and QL's years of filtration engineering experience, we deliver complete engineering solutions for solid-liquid separation, oil recovery and gas dust removal."),
             approach_h="More than equipment: we solve filtration problems",
        benefits=['All-metal media that withstand heat, pressure and corrosive media',
                  'Gradient pore structure: high dirt-holding capacity and a slow pressure rise',
                  'Cleanable and regenerable — fewer change-outs, lower cost per operating hour',
                  'Purely physical oil removal; the separated oil can be recovered and reused'],
        uses=['Polymer melt and viscose filtration', 'Hydraulic, compressed-air and industrial process fluids',
              'High-temperature gas and dust removal', 'Oil removal from extraction liquors in hydrometallurgy'],
        stats=[('316L', 'standard media material'), ('20+', 'oil recovery system customers')],
        proof='Oil recovery systems are in service at leading nickel-cobalt hydrometallurgy producers in China.'),
    'a-textile.html': dict(
        tile='en-textiles', hero='img/e16-textile.webp',
        tag='Weave the metal into the garment.',
        short='Heating and signal elements for smart garments — soft, sewable and washable.',
        challenge=('Heating and signal elements in smart garments have to be soft, washable and survive constant flexing. '
                   'Ordinary metal wire is too stiff, breaks with use and makes the garment uncomfortable.'),
        approach_h="Pure metal thread you can wash",
        approach=('Metal fiber can be spun and woven like a textile fiber. QL turns it into conductive yarn, signal thread '
                  'and heating fabrics that stay breathable and anti-static. QL yarn is widely used in electrically heated '
                  'fabrics; our washable pure metal thread is supplied to heated-garment manufacturers, whose garments have been used at the Winter Olympics.'),
        benefits=['Soft and flexible — can be sewn, knitted and woven on standard equipment',
                  'Conductivity comes from the metal itself, so it survives washing',
                  'Stable resistance for low-voltage heating elements',
                  'Fiber diameter down to 2 μm for a soft hand'],
        uses=['Heated vests, scarves, gloves, shoes and socks', 'Heated cushions and blankets',
              'Signal and conductive routing in smart clothing', 'Wash-resistant RFID care labels'],
        stats=[('2 μm', 'finest fiber diameter'), ('316L', 'standard material')]),
    'a-glass.html': dict(
        tile='en-glass', hero='img/e16-glass.webp',
        tag='Every contact in the tempering furnace has to leave the glass unmarked.',
        short='Roller sleeves, rack protection, cushioning and mould covers for tempering and bending lines.',
        challenge=('Ceramic rollers in tempering furnaces, chemical-tempering racks, suction cups and bending moulds all '
                   'run hot. Conventional coverings age and shed fibers, scratching the glass and pulling down yield.'),
        approach_h="Unfazed by heat: protecting your glass along the whole line",
        approach=('QL high-temperature metal fiber products — elastic sleeving, braided sleeving, tape and cloth, rope, '
                  'felt and thread, rated 350–1100 °C — cover ceramic rollers in physical tempering furnaces, protect '
                  'racks in chemical tempering, cushion suction cups and clamps, and cover mould frames and moulds for '
                  'automotive glass bending.'),
        benefits=['Rated 350–1100 °C', 'Smooth surface that does not shed or mark the glass',
                  'Resists molten-salt corrosion in chemical tempering', 'Sized to your roller, rack and mould dimensions'],
        uses=['Physical tempering furnace roller sleeves', 'Chemical tempering rack protection',
              'Cushioning pads for glass suction cups and clamps', 'Mould-frame covering and mould cloth for automotive glass bending'],
        stats=[('350–1100 °C', 'service temperature'), ('6', 'heat-resistant cushioning materials')]),
    'a-burner.html': dict(
        tile='ind-burner-13', hero='img/ind-burner-13.webp',
        tag='Metal fiber porous media for gas burners.',
        short='FeCrAl and 310S sintered felt as porous media and surface-combustion material.',
        challenge=('Metal fiber burners usually have a sintered or knitted surface and are used for baking, drying, '
                   'heating and exhaust control. They can provide a uniform radiant area of almost any length and width.'),
        approach_h="High porosity, even resistance: a burner surface that glows evenly",
        approach=('QL supplies special-material sintered metal fiber felt in FeCrAl, 310S and other alloys as the porous '
                  'medium and surface-combustion material for gas burners, and can develop further solutions to your requirements.'),
        benefits=['Uniform, connected porosity across the whole radiant surface', 'Heat-resistant alloys: FeCrAl, 310S',
                  'Formable to the burner geometry', 'Developed with you from sample to supply'],
        uses=['Porous media for gas burners', 'Sintered metal fiber bodies for surface combustion'],
        stats=[]),
    'a-hydrogen.html': dict(
        tile='ind-h2-13', hero='img/ind-h2-13.webp',
        tag='Metal fiber current collectors for water electrolysis and flow batteries.',
        short='Nickel, titanium and copper sintered felt as porous, conductive layers.',
        challenge=('Electrolysers and flow batteries need a layer that is porous enough for gas and liquid to pass, '
                   'and conductive enough to carry current evenly.'),
        approach_h="More than felt: tailored current-collector media",
        approach=('Sintered metal fiber felt has uniform, connected pores and high porosity, together with the conductivity '
                  'of metal, so it works as a porous conductive material. QL supplies sintered felt in nickel, titanium, '
                  'copper and other special materials for gas diffusion layers in water electrolysis equipment and current '
                  'collectors in flow batteries.'),
        benefits=['High, connected porosity', 'Conductivity of metal throughout the layer',
                  'Nickel, titanium, copper and other special materials', 'Thickness and porosity matched to your cell design'],
        uses=['Gas diffusion layers for water electrolysis equipment', 'Current collectors for flow batteries'],
        stats=[]),
    'a-emi.html': dict(
        tile='ind-emi-12', hero='img/e16-emi.webp',
        tag="Shielding that doesn't wash out.",
        short='Anti-static workwear, shielding fabric and curtains, grounding and static discharge.',
        challenge=('Coated conductive fabrics lose shielding performance after repeated washing, and static building up '
                   'on production lines and in warehouses is a fire risk.'),
        approach_h="More than yarn: shielding that does not wash out",
        approach=('With QL metal fiber the conductivity comes from the metal fiber itself, not from a coating, so blended '
                  'yarn can be hand- or machine-washed without losing shielding. Woven metal fiber tape handles static '
                  'discharge and grounding on equipment.'),
        benefits=['Shielding comes from the fiber, not a coating', 'Machine-washable blended fabrics',
                  'Steel content set to the conductivity you need', 'Typical shielding above 99% in blended fabrics'],
        uses=['Anti-static workwear', 'Radiation-protective clothing and shielding curtains',
              'Communication cable shielding', 'Static discharge and equipment grounding'],
        stats=[('99%+', 'typical shielding'), ('2 μm', 'finest fiber'), ('316L', 'standard material')]),
    'a-other.html': dict(
        tile='other-network', hero='img/e17-other.webp',
        tag="Your industry isn't listed? It could be the next one.",
        short='Metal fiber is a platform material. Bring your conditions and we will develop the application with you.',
        challenge=('Metal fiber is both a metal and a fiber: it conducts, withstands heat and corrosion, can be made '
                   'porous, and can be spun and woven. In principle it can be used in many more industries than the ones listed here.'),
        approach=('You know your industry best; we know metal fiber. Tell us your conditions — even if it is only an idea — '
                  'and our R&D and engineering teams will look at material, form and process with you.'),
        benefits=[], uses=[], stats=[]),
}
OTHER_PROPS = [("Conducts electricity, heat and magnetism", "Carries current, heat and signals — for heating, shielding, anti-static and sensing."),
               ("Withstands heat and corrosion", "Stable for long periods at high temperature and in acids and alkalis; does not age easily."),
               ("Porous, high specific surface", "Sintered into felt, the pores are connected and uniform — for filtering, separating and supporting."),
               ("Soft, can be spun and woven", "Sewn, braided and knitted like a fiber — into fabrics and garments."),
               ("Sinterable and formable", "Made into felt, filter elements, discs, sleeves and shaped parts."),
               ("Combinable and customizable", "Material, fiber diameter and product form can be developed to your needs.")]
OTHER_INDUSTRIES = ["New energy", "Petrochemicals", "Non-ferrous metallurgy", "Environmental protection", "Gas combustion",
                    "Pharmaceuticals & food", "Electronics & telecommunications", "Wire & cable", "Semiconductor packaging",
                    "Packaging & printing", "Gas turbines", "Shipbuilding"]

# ---------- company facts ----------
FACTS = dict(founded='2002', neeq='872336', patents='62', standards='5 national + 1 industry', employees='200+',
             site='40 mu (approx. 2.7 ha)')

HISTORY = [
    ('2002', 'Company founded', 'Longyan Qianglong Metal Fiber Co., Ltd. is established in Longyan, Fujian, with registered capital of RMB 38 million, focusing on metal fiber products and filter media.'),
    ('2017', 'Joint-stock company and NEEQ listing', 'The company becomes Fujian QL Metal Fiber Co., Ltd. in June and lists on the National Equities Exchange and Quotations (NEEQ) in November, stock code 872336.'),
    ('2021', 'National High-Tech Enterprise', 'Recognized as a National High-Tech Enterprise, with a provincial enterprise technology center and a new-type R&D institution strengthening the R&D system.'),
    ('2023', 'Provincial "specialized and sophisticated" SME', "Selected in Fujian Province's first batch of specialized and sophisticated SMEs."),
    ('2025', 'National "Little Giant" enterprise', 'Listed by the Ministry of Industry and Information Technology in the seventh batch of national specialized and sophisticated "Little Giant" enterprises.'),
    ('2026', 'First funding round completed', 'New capital for the next stage of QL smart manufacturing. The FTS-CL600 oil removal unit is recognized as provincial first-of-its-kind major technical equipment.'),
]

PLATFORMS = [('Composite metal wire drawing', 'Our core composite drawing process produces metal fiber from 2 to 100 μm in 316L, 304, FeCrAl, nickel, titanium, copper and other materials.'),
             ('Pressing and sintering', 'Powder pressing and high-temperature vacuum sintering for multi-layer gradient-pore sintered felt, sintered mesh and parts.'),
             ('Spinning and weaving', 'Metal fiber spun and woven into yarn, sewing thread, metal fiber thread, woven tape, sleeving and fabric.'),
             ('Electrochemical materials processing', 'Materials processing and surface modification for porous materials, new energy and hydrogen.'),
             ('Precision machining', 'Machining, welding and assembly of filter cores, filter housings and complete equipment.')]

RECOGNITION = ['National specialized and sophisticated "Little Giant" enterprise (2025)', 'National High-Tech Enterprise',
               'Candidate National IP Demonstration Enterprise (2025–2027)', 'German utility model No. 20 2025 107 460 for an oil flotation tank (DPMA, 2026)', 'Fujian provincial new-type R&D institution',
               'Provincial enterprise technology center and postdoctoral innovation practice base',
               'Member, National Technical Committee on Particle Characterization, Sorting and Sieves',
               'Member, National Technical Committee for Standardization of Separation Machinery',
               'FTS-CL600 oil removal unit: provincial first-of-its-kind major technical equipment (2026)']

STANDARDS = [('GB/T 20100—2016', 'Sintered stainless steel fiber felt', 'National', '2016-02-24'),
             ('GB/T 17492—2019', 'Industrial woven wire cloth — technical requirements and testing', 'National', '2019-12-10'),
             ('GB/T 21648—2023', 'Woven wire dense mesh', 'National', '2023-09-07'),
             ('GB/T 45969—2025', 'Particle characterization — vocabulary', 'National', '2025-08-01'),
             ('GB/T 5330—2025', 'Industrial woven wire square-aperture sieve cloth', 'National', '2025-10-31'),
             ('JB/T 13511—2018', 'Test method for the filtration performance of flexible non-woven filter media for separation machinery', 'Industry', '2018-04-30')]

CERTS = [('img/cert-iso9001.webp', 'ISO 9001', 'Quality management · No. 00224Q21982R1M · valid to 2027-04-11'),
         ('img/cert-iso14001-cn.webp', 'ISO 14001', 'Environmental management · No. 00224E31380R1M · valid to 2027-04-11'),
         ('img/cert-iso45001-cn.webp', 'ISO 45001', 'Occupational health & safety · No. 00224S21241R1M · valid to 2027-04-11'),
         ('img/cert-de-utility-model.webp', 'German Utility Model', 'Oil flotation tank · No. 20 2025 107 460 · registered 2026-01-23 (DPMA)')]

PARTNERS = ['Xiamen University', 'Tongji University', 'Xiamen University of Technology', 'Jimei University', 'Minjiang University',
            'Longyan University', 'Anhui University of Science and Technology', 'Guangdong-Hong Kong-Macao Greater Bay Area Huangpu Materials Research Institute',
            'China Machinery Standards and Technology Research Institute']

# ---------- FAQ (buyer-oriented; answers from the client's product FAQ) ----------
FAQ = [
    ('Ordering, samples & lead times', [
        ('Can I get a sample before ordering?', 'Yes. Small samples of standard stock items are free; you pay the freight. Stock samples usually ship within 1–3 days. Special specifications (special widths, alloys or connections) are confirmed after review and may carry a sampling charge.'),
        ('Is there a minimum order quantity?', 'Standard items are sold by the metre or by the piece, and for regular stock specifications a few metres are enough for a trial. Special custom specifications have a minimum order length, which we confirm with the quotation.'),
        ('Can you make to our drawing or copy an imported part?', 'Yes. We customize to filtration rating, operating temperature, medium, dimensions and connections. Send a drawing or a physical sample and we can measure and replicate it — several import replacements are already in volume supply.'),
        ('How quickly will I hear back?', 'An engineer replies to every enquiry within one working day with a first recommendation. For complex liquids we can provide pilot oil-recovery equipment and send technical staff to test on site.'),
        ('Do products come with test reports?', 'Each batch ships with a release inspection report (filtration rating, bubble point, air permeability, thickness and appearance, traceable to batch number). Type test reports and third-party testing such as RoHS can be agreed on the order.'),
    ]),
    ('Filter media & elements', [
        ('Sintered felt or filter cloth — which do I need?', 'For high temperature, high viscosity or corrosive media, choose sintered metal fiber felt: it resists heat and corrosion and can be cleaned and reused. For ambient, less demanding duties filter cloth can be enough. The medium, temperature and rating decide.'),
        ('What temperature can sintered felt withstand?', 'Standard sintered metal fiber felt can be used in media up to 480 °C. Higher temperatures need heat-resistant alloy fiber such as FeCrAl — please state the operating temperature when you enquire.'),
        ('What do bubble point and air permeability mean?', 'Bubble point reflects the largest pore: the higher it is, the finer the rating. Air permeability at 200 Pa reflects throughput: the higher it is, the lower the pressure drop. The two usually trade off against each other.'),
        ('Can the media be cleaned and reused?', 'Yes. Sintered metal fiber media withstand high temperature and corrosion and can be cleaned and regenerated many times, lasting far longer than filter paper or cloth.'),
    ]),
    ('Fiber, yarn & textiles', [
        ('How fine is QL stainless steel fiber?', 'Ultra-fine stainless steel fiber can be as fine as 2 μm and is in volume production. The standard range is 4–100 μm; other sizes can be made to order.'),
        ('Will washing remove the anti-static or shielding effect?', 'No. Conductivity comes from the pure metal fiber, not from a coating, so fabrics can be hand- or machine-washed like ordinary textiles without losing anti-static or EMI shielding performance.'),
        ('Can the resistance of metal fiber thread be customized?', 'Yes. Resistance per metre is set from your working voltage and target heating power; the usual total range is 1–100 Ω.'),
        ('What temperature can the high-temperature textiles take?', '350 °C is the recommended continuous temperature; short peaks can reach 1100 °C. Long continuous use at the peak is not recommended because oxidation speeds up at high temperature in air.'),
    ]),
    ('Oil recovery & filtration systems', [
        ('What does the QL Fiber Oil Recovery System do?', 'It separates oil from water with a pre-filter and an oil-water separator, removing undissolved oil from process solutions and recovering it. It is designed for the oil pre-removal stage, ahead of deep removal by activated carbon or resin.'),
        ('What flow rates are covered?', 'The tank type suits flows up to 30 m³/h; the trough type and tank retrofits suit high-flow plants, currently up to 600 m³/h per set.'),
        ('How well does it remove oil?', 'In a 15 m³/h installation treating cobalt sulfate solution, oil removal has been stable at about 70% for three years; outlet oil content is generally 5–30 mg/L depending on the application.'),
        ('Do the oil removal components need replacing?', 'Not frequently. The core material is a surface-modified metal filter element for long-term use; some installations have run five years without replacement. Operation is simple and needs almost no dedicated staff.'),
    ]),
]
