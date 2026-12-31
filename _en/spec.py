# 2026-12-28: product descriptions as short labelled segments, matching the Chinese site (client request).
# Text is split from the existing one-paragraph intros; nothing new is claimed.
SPEC = {
 ('purify', 'tank'): [
    ('Conventional pre-treatment × precision metal fiber filtration', 'Built on conventional pre-treatment and combined with precision metal fiber filtration, it reliably retains fine particles in low-solids liquids and helps deliver a high-purity filtrate.'),
    ('Several regeneration methods', 'Supports several regeneration methods, balancing stable filtration with economical operation.'),
    ('Suited to difficult media', 'For polishing filtration of filter-press filtrate, melt filtration, oil-solid mixtures and solid-liquid separation of highly viscous media.')],
 ('purify', 'trough'): [
    ('Pre-filter + oil-water separator', 'Made up of a pre-filter and an oil-water separator.'),
    ('Coalescing fibers capture oil for reuse', 'Special coalescing fibers capture fine oil droplets, which keep growing on the fiber surface and then rise quickly, separating oil from water; the separated oil can be recovered and reused.'),
    ('Tank type and trough type', 'The tank-type system suits low-flow applications; the liftable trough-type system serves high-flow applications, with a compact footprint and lower investment.'),
    ('Existing tanks can be retrofitted', "Customers' existing tanks can also be retrofitted, greatly reducing investment and getting into production quickly.")],
 ('purify', 'gas'): [
    ('In-house metal fiber filter media', 'Built around metal fiber filter media developed in-house, mainly for high-temperature flue gas cleaning.'),
    ('Heat-resistant, low resistance, pulse-jet cleanable', 'Compared with conventional filter bags it withstands higher temperatures, has good air permeability, low operating resistance and a stable filtration rating, and efficiently captures dust and aerosols; the filter elements are strong and support pulse-jet cleaning.'),
    ('For high-temperature process gas', 'High-temperature process flue gas dust removal and process gas cleaning in metallurgy, lithium batteries, chemicals and other industries.')],
 ('machining', 'hydraulic'): [
    ('Made to drawing', "Made to drawing and process documents in QL's filter element workshop."),
    ('Whole process in-house', 'Media cutting, pleating, forming, bonding, end-cap assembly and seal pressure testing.'),
    ('Tested before shipment', 'Sealing, pressure resistance and flow tests before shipment.')],
 ('machining', 'dust'): [
    ('Custom-made in our workshop', "Custom-made in QL's filter element workshop."),
    ('Dedicated equipment', 'Equipped with media pleating machines, sealing equipment and filter element leak test benches.'),
    ('From one-offs to volume orders', 'For one-off prototypes, small batches and volume orders.')],
 ('machining', 'air'): [
    ('Whole process in-house', "Media cutting, pleating, forming, bonding, end-cap assembly and seal pressure testing, all done in QL's filter element workshop."),
    ('Made to order', 'Made to customer requirements.')],
 ('machining', 'fluid'): [
    ('Made for your operating conditions', 'Made to suit the operating conditions; production strictly follows drawings and process documents.'),
    ('Four inspection gates', 'Incoming, in-process, finished-product and outgoing inspection keep quality consistent.')],
 ('machining', 'parts'): [
    ('Turning, milling, drilling, grinding and CNC', 'Carbon steel, stainless steel and other metal blanks are turned, milled, drilled, ground and CNC-machined.'),
    ('Filter cores and metal components', 'Filter cores and other matching metal components.'),
    ('Dimensional and geometric tolerances', 'Dimensional and geometric tolerances are controlled throughout machining.')],
 ('media', 'felt'): [
    ('Short fibers sintered into felt', 'A non-woven filter medium made by high-temperature sintering of randomly laid short metal fibers, which fuse together.'),
    ('Uniform connected pores, good permeability', 'Made from ultra-fine metal fiber, it forms an interconnected, uniform pore structure with high porosity and good permeability, and it can be made in very large sizes.'),
    ('For hot, viscous fluids', 'An ideal filter material for high-temperature, high-viscosity fluid filtration.')],
 ('media', 'composite'): [
    ('Fiber felt + wire mesh support layer', 'Metal fiber felt with a metal wire mesh support layer added as needed to increase structural strength.'),
    ('Adjustable structure', 'Fiber diameter, mesh structure and layer arrangement can be adjusted flexibly.'),
    ('Heat-resistant, corrosion-resistant, damping', 'Combines the heat resistance and corrosion resistance of metal fiber with vibration damping and cushioning.')],
 ('media', 'alloy'): [
    ('Special alloys beyond stainless steel', 'Besides mainstream stainless steel, sintered felt is available in a range of special alloys.'),
    ('Monel, Inconel, Hastelloy and more', 'Monel 400, Inconel 600 (nickel-based alloy) and Hastelloy C276, along with FeCrAl and pure nickel.'),
    ('For corrosive and oxidizing environments', 'For corrosive, high-temperature oxidizing and other harsh environments.')],
 ('yarn', 'fiber'): [
    ('Drawn as fine as cotton', 'Made by drawing stainless steel or other metal wire into fiber as fine as cotton.'),
    ('Metal performance, textile flexibility', 'Keeps the strength, electrical and thermal conductivity and heat resistance of the metal while gaining the flexibility and high specific surface area of a textile fiber.'),
    ('Fabrics, non-wovens and porous materials', 'Can be made into all kinds of woven and non-woven fabrics; chopped metal fiber can also be used in porous materials such as sintered felt and sintered plate.')],
 ('yarn', 'thread'): [
    ('Twisted stainless steel filaments', 'A metal fiber conductive thread made by twisting one or more stainless steel fiber filaments.'),
    ('Soft, fold-resistant, lasting conductivity', 'Soft, fold-resistant and heat-resistant, with lasting, stable conductivity and anti-static performance and high strength.'),
    ('Conductive fabric and sewing thread', 'Can be woven into conductive fabric or used as conductive sewing thread.')],
 ('yarn', 'spun'): [
    ('Spun from metal fiber sliver', 'Spun from metal fiber sliver.'),
    ('Metal performance, weavable like yarn', 'Keeps the heat resistance, corrosion resistance and conductivity of the metal while being flexible and weavable like a textile yarn.'),
    ('Core material for pure metal fiber fabric', 'The core raw material for knitted or woven pure metal fiber fabric; it can also serve as the conductive fabric base for wearable smart garments.')],
 ('yarn', 'coat'): [
    ('Metal fiber thread core + insulating coating', 'A metal fiber thread core with an outer insulating coating.'),
    ('Keeps conductivity and heat resistance', 'Keeps the conductivity, heat resistance, corrosion resistance, stable resistivity, high strength and soft, fold-resistant character of metal fiber thread.'),
    ('Insulated, more durable', 'Adds insulation protection, making the thread more abrasion-resistant and durable.')],
 ('yarn', 'tape'): [
    ('Dissipates static, helps prevent fires', 'Dissipates static effectively and helps prevent fires caused by static.'),
    ('Heat-resistant, flame-retardant, acid- and alkali-resistant', 'Heat-resistant, flame-retardant, abrasion-resistant and resistant to acids and alkalis; soft, with good cushioning and drape.')],
 ('yarn', 'cloth'): [
    ('Strong, heat-resistant, thermally conductive', 'Smooth surface, high tensile and cutting strength, a high melting point, low electrical resistance and good thermal conductivity; heat-resistant, soft, durable, breathable and stretchable.'),
    ('High-temperature cushioning for the glass industry', 'A high-temperature cushioning material for the glass industry.'),
    ('Plain weave and twill', 'Available in plain weave and twill.')],
 ('thermo', 'rope'): [
    ('High-strength specialty rope', 'A high-strength specialty rope.'),
    ('Heat-, corrosion- and abrasion-resistant', 'Heat-resistant, corrosion-resistant, abrasion-resistant, smooth-surfaced, high in tensile strength, soft and fold-resistant.'),
    ('Mold covering, anti-static, sealing', 'Can be used as a heat-resistant covering for glass forming molds, and also as anti-static rope and high-temperature sealing rope.')],
 ('thermo', 'elastic'): [
    ('Highly elastic tubular protection', 'A highly elastic, heat-resistant tubular protective material.'),
    ('Heat-resistant, elastic, low shedding', 'Heat-resistant, corrosion-resistant, abrasion-resistant, elastic, aging-resistant and flexible; does not shed fibers easily and has a smooth surface.'),
    ('Thermal protection and cushioning', 'Provides thermal protection and mechanical cushioning for workpieces and equipment at high temperature.')],
 ('thermo', 'braid'): [
    ('Tubular heat-resistant protection', 'A tubular heat-resistant protective material.'),
    ('Heat-resistant, aging-resistant, anti-static', 'Heat-resistant, corrosion-resistant, abrasion-resistant, aging-resistant and flexible; does not shed fibers easily and is anti-static.'),
    ('Thermal protection and cushioning', 'Provides thermal protection and mechanical cushioning for workpieces and equipment at high temperature.')],
}
# per-page overrides (same product shown with a page-specific description)
SPEC_OV = {
 'Special-Material Sintered Felt (FeCrAl, 310S)': [
    ('FeCrAl, 310S and other special materials', 'Sintered metal fiber felt in FeCrAl, 310S and other special materials.'),
    ('For high-temperature oxidizing environments', 'For high-temperature oxidizing environments, used as the porous medium and surface-combustion material in gas burners.')],
 'Special-Material Sintered Felt (nickel, titanium, copper felt)': [
    ('Nickel, titanium, copper and other special materials', 'Sintered metal fiber felt in nickel, titanium, copper and other special materials.'),
    ('Uniform pores, metallic conductivity', 'Uniform connected pores, high porosity and metallic conductivity.'),
    ('Diffusion layers and current collectors', 'Used as gas diffusion layers in hydrogen production equipment and as current collectors in flow batteries.')],
}


def ql_name(name):
    """Unified product name: every product carries the QL prefix (Chinese site: 强纶·XXX)."""
    return name if name.startswith('QL ') else 'QL ' + name
