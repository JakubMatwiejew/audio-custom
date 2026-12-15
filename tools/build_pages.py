#!/usr/bin/env python3
"""Generate the Audio Custom subpages from one template.

Usage (from the repo root):  python3 tools/build_pages.py

Product pages: add or edit an entry in PRODUCTS and run the script.
Each product gets its own folder with index.html, e.g. /space-echo-re-201-panel/.
Makers and Parts pages are generated from the functions at the bottom.
The home page (index.html) is edited by hand.
"""
import html
import json
import os
import re

SITE = "https://audiocustom.pl"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400&family=Inter+Tight:wght@300;400;500;600&family=Archivo:wght@500;700;900&display=swap" rel="stylesheet">')

# ---------------------------------------------------------------- products
# status: "available" | "soon"
PRODUCTS = [
    {
        "slug": "space-echo-re-201-panel",
        "waitlist": "re201-panel",
        "brand": "Roland",
        "model": "Space Echo RE-201",
        "kind": "replacement faceplate",
        "status": "available",
        "title": "Roland Space Echo RE-201 Replacement Panel | Audio Custom",
        "description": "New metal replacement faceplate for the Roland Space Echo RE-201 tape echo, with the original layout and legends. Made in Poland, shipped worldwide.",
        "og": ("/og-space-echo-re-201-panel.jpg", 1200, 630, "New metal replacement faceplate for the Roland Space Echo RE-201 by Audio Custom"),
        "h1": "Space Echo RE&#8209;201 <em>replacement faceplate.</em>",
        "lead": "A new metal front panel for the Roland RE-201, made for units whose original panel is scratched, faded or corroded beyond saving.",
        "images": [
            ("/replacement-re201.jpg", "New metal replacement faceplate for the Roland Space Echo RE-201", 894, 901),
        ],
        "spec": [
            ("Fits", "Roland RE-201 Space Echo"),
            ("Part", "Front faceplate"),
            ("Material", "Metal"),
            ("Graphics", "Original layout, legends and colours"),
            ("Fitting", "Shipped as a panel, fitted by you or your technician"),
            ("Shipping", "Worldwide from Poland"),
        ],
        "why": [
            "The RE-201 has been on studio desks and stages since the 1970s. Its front panel takes the wear: scratches around the knobs, faded legends, corrosion and dents.",
            "Restoration can take a panel a long way, but not every panel can be saved. When the original is too far gone, a new faceplate gives the unit back the look it had when it left the factory.",
        ],
        "faq": [
            ("Will it fit my unit?", "Send us a photo of your current panel and the details from the back of the unit. We'll confirm the fit before you order."),
            ("Is fitting included?", "The panel ships on its own. Fitting it means opening the unit, so we recommend a technician if you're not comfortable doing that yourself."),
            ("Do you ship worldwide?", "Yes. About 99% of our work goes abroad. Panels are packed for long-distance transit."),
        ],
    },
    {
        "slug": "chorus-echo-re-301-panel",
        "waitlist": "re301-panel",
        "brand": "Roland",
        "model": "Chorus Echo RE-301",
        "kind": "replacement faceplate",
        "status": "available",
        "title": "Roland Chorus Echo RE-301 Replacement Panel | Audio Custom",
        "description": "New metal replacement faceplate for the Roland Chorus Echo RE-301, with the original layout, legends and green sections. Made in Poland, shipped worldwide.",
        "og": ("/og-chorus-echo-re-301-panel.jpg", 1200, 630, "New metal replacement faceplate for the Roland Chorus Echo RE-301 by Audio Custom"),
        "h1": "Chorus Echo RE&#8209;301 <em>replacement faceplate.</em>",
        "lead": "A new metal front panel for the Roland RE-301, with its black, green and brushed sections, for units whose original panel can't be restored.",
        "images": [
            ("/replacement-re301.jpg", "New metal replacement faceplate for the Roland Chorus Echo RE-301", 896, 900),
        ],
        "spec": [
            ("Fits", "Roland RE-301 Chorus Echo"),
            ("Part", "Front faceplate"),
            ("Material", "Metal"),
            ("Graphics", "Original layout, legends and colours"),
            ("Fitting", "Shipped as a panel, fitted by you or your technician"),
            ("Shipping", "Worldwide from Poland"),
        ],
        "why": [
            "The RE-301 adds chorus to the tape echo and a busier panel to go with it. Decades of use leave the legends worn and the surface scratched or corroded.",
            "When restoring the original is no longer an option, a new faceplate brings back the look of the unit without changing anything inside it.",
        ],
        "faq": [
            ("Will it fit my unit?", "Send us a photo of your current panel and the details from the back of the unit. We'll confirm the fit before you order."),
            ("Is fitting included?", "The panel ships on its own. Fitting it means opening the unit, so we recommend a technician if you're not comfortable doing that yourself."),
            ("Do you ship worldwide?", "Yes. About 99% of our work goes abroad. Panels are packed for long-distance transit."),
        ],
    },
    {
        # In progress. Everything below comes from the owner's CAD drawings (2026-12).
        # Not known yet, so shown as "to be confirmed": material grade and thickness,
        # finish, legends/graphics, fitting, price, lead time.
        "slug": "mpc2000xl-enclosure",
        "waitlist": "mpc2000xl-case",
        "brand": "Akai",
        "model": "MPC2000XL",
        "kind": "replacement enclosure",
        "status": "in-progress",
        "part_word": "enclosure",
        "title": "Akai MPC2000XL Replacement Top Panel &amp; Enclosure | Audio Custom",
        "description": "Sheet-metal replacement top panel and enclosure for the Akai MPC2000XL, for cracked, worn or missing cases. In progress: see the drawings and join the waitlist.",
        "crumb": "MPC2000XL replacement enclosure",
        "og": ("/og-mpc2000xl-enclosure.jpg", 1200, 630, "Technical drawing of the Akai MPC2000XL replacement top panel and enclosure by Audio Custom"),
        "h1": "MPC2000XL <em>replacement top panel &amp;&nbsp;enclosure.</em>",
        "lead": "A new sheet-metal replacement case for the Akai MPC2000XL: the top panel, or faceplate, with its folded side walls, for units with a cracked, worn or missing original. We're working on it now: the drawings below come from our own CAD model.",
        "thumb_labels": ["Show drawing 1: top view, side profile and rear view", "Show drawing 2: flat pattern"],
        "gallery_contain": True,
        "images": [
            ("/mpc2000xl-drawing-dimensions.png", "Technical drawing of the Akai MPC2000XL replacement enclosure: top view with cut-out dimensions, side profile and rear view", 1631, 1299),
            ("/mpc2000xl-drawing-flat-pattern.png", "Flat pattern of the Akai MPC2000XL replacement enclosure, 587.48 by 330.82 mm, before bending", 1882, 1122),
        ],
        "spec": [
            ("Fits", "Akai MPC2000XL"),
            ("Part", "Top enclosure with folded side walls, from one sheet"),
            ("Status", "In progress: CAD model and drawings done"),
            ("Material", "Sheet metal; grade and thickness to be confirmed"),
            ("Finish", "To be confirmed"),
            ("Graphics", "To be confirmed"),
            ("Fitting", "To be confirmed"),
            ("Shipping", "Worldwide from Poland"),
        ],
        "price": ("Price to be confirmed", "It depends on details we're still confirming, such as the material thickness and finish."),
        "why_heading": ("— What it is", "A new top for <em>the MPC2000XL.</em>"),
        "why": [
            "This is a clone of the MPC2000XL top enclosure: the top panel with its folded side walls, cut and bent from a single sheet of metal. The openings follow the original layout, from the display window and the 16 pads to the data wheel, knobs, buttons, slider and LEDs.",
            "It's for units whose original top is cracked, badly worn or missing. The project is in progress: we have a CAD model and the drawings below, and dimensions may still change before the first pieces are made.",
        ],
        "drawings_h2": "From our <em>CAD model.</em>",
        "drawings_intro": "These are the working drawings of our own model, shown as they are. The enclosure is in progress, so treat the numbers as current, not final. All dimensions in millimetres.",
        "drawings": [
            ("/mpc2000xl-drawing-dimensions.png", "Technical drawing of the Akai MPC2000XL replacement enclosure: top view with cut-out dimensions, side profile and rear view", 1631, 1299, "Top view, side profile and rear view"),
            ("/mpc2000xl-drawing-flat-pattern.png", "Flat pattern of the Akai MPC2000XL replacement enclosure, 587.48 by 330.82 mm, before bending", 1882, 1122, "Flat pattern · 587.48 × 330.82 mm"),
        ],
        "dims_intro": "The main dimensions as drawn on our model, in millimetres. In progress: they may still change.",
        "dims": [
            ("Top panel openings", [
                ("Pads", "16 openings, 32.6 × 32.6 (4 × 4 grid)"),
                ("Data wheel", "Ø53"),
                ("Knobs", "2 × Ø20"),
                ("Small buttons", "11.6 × 5.6"),
                ("Buttons", "14.55 × 7.5"),
                ("Large buttons", "17.5 × 13.5"),
                ("Window", "34.6 × 25.6"),
                ("Slider slot", "3 × 56"),
                ("LED holes", "Ø2"),
            ]),
            ("Enclosure", [
                ("Depth", "280"),
                ("Side profile", "91.86 and 8 at the display end, 20.2 chamfer"),
                ("Folded edges", "4"),
                ("Front flange", "17.5 and 10"),
                ("Mounting holes", "Ø5.2"),
                ("Flat pattern", "587.48 × 330.82"),
            ]),
        ],
        "process": ("— Where it stands", "From drawing to <em>your desk.</em>", [
            ("Join the waitlist", "Pick the MPC2000XL enclosure and leave your email. It takes a minute and commits you to nothing."),
            ("Price &amp; lead time", "When the price and lead time are known, we email everyone on the list."),
            ("Shipped to you", "Packed for long-distance transit and shipped worldwide from Poland."),
        ]),
        "faq": [
            ("Is it ready to order?", "Not yet. It's in progress: the CAD model and drawings are done, and the material thickness, finish, price and lead time are still to be confirmed. Join the waitlist and we'll email you when they are."),
            ("Will it fit the original MPC2000?", "No, it's drawn for the MPC2000XL. An enclosure clone for the original MPC2000 is planned: you can join the waitlist for it separately."),
            ("Do you ship worldwide?", "Yes. About 99% of our work goes abroad. Parts are packed for long-distance transit."),
        ],
        "contact_hint": "Tell us about your unit and what's wrong with the original enclosure. A photo helps.",
    },
]

# Shown in the "Other replacement panels" list on every product page.
# 4th field: waitlist product id (waitlist/config.js) for the "Join the waitlist" link.
CATALOGUE = [
    ("Roland Space Echo RE&#8209;201", "/space-echo-re-201-panel/", "available", "re201-panel"),
    ("Roland Chorus Echo RE&#8209;301", "/chorus-echo-re-301-panel/", "available", "re301-panel"),
    ("Akai MPC2000XL", "/mpc2000xl-enclosure/", "soon", "mpc2000xl-case"),
    ("Roland TR&#8209;909", None, "soon", "tr909-case"),
]

# ---------------------------------------------------------------- shared parts
DEFAULT_OG = ("/og-image.jpg", 1200, 630, "Restored Roland Jupiter-8 panel by Audio Custom")

def head(title, description, path, jsonld, og=DEFAULT_OG):
    url = SITE + path
    og_src, og_w, og_h, og_alt = og
    desc = html.escape(description)
    # Every page is part of the site and published by the business defined on the home page.
    jsonld = [{
        "@context": "https://schema.org", "@type": "WebPage", "@id": url + "#webpage",
        "url": url, "name": html.unescape(title), "description": description,
        "inLanguage": "en",
        "isPartOf": {"@id": SITE + "/#website"},
        "publisher": {"@id": SITE + "/#business"},
        "primaryImageOfPage": SITE + og_src,
        **({"breadcrumb": {"@id": url + "#breadcrumb"}} if any(j.get("@type") == "BreadcrumbList" for j in jsonld) else {}),
    }] + jsonld
    blocks = "\n".join('<script type="application/ld+json">\n' + json.dumps(j, ensure_ascii=False, indent=2) + "\n</script>" for j in jsonld)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta name="robots" content="index, follow, max-image-preview:large" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="{SITE}{og_src}" />
<meta property="og:image:width" content="{og_w}" />
<meta property="og:image:height" content="{og_h}" />
<meta property="og:image:alt" content="{html.escape(og_alt)}" />
<meta property="og:site_name" content="Audio Custom" />
<meta property="og:locale" content="en_US" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{desc}" />
<meta name="twitter:image" content="{SITE}{og_src}" />
<meta name="twitter:image:alt" content="{html.escape(og_alt)}" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
<meta name="theme-color" content="#14110f" />
{blocks}
{FONTS}
<link rel="stylesheet" href="/site.css" />
</head>
<body>
"""

NAV = open(os.path.join(ROOT, "_nav.html")).read()

def contact(heading="Have a panel that needs <em>saving?</em>", subject="Project inquiry", hint="Tell us the model, what you need and add a few photos or a sketch with dimensions."):
    subj = subject.replace(" ", "%20")
    return f"""<section class="contact" id="contact">
  <div class="contact-logo"><img src="/logo-light.png" alt="Audio Custom" width="1739" height="385" /></div>
  <div class="section-label">— Get in touch</div>
  <h2>{heading}</h2>
  <a class="contact-email" href="mailto:custom@audiocustom.pl?subject={subj}">custom@audiocustom.pl</a>
  <div class="socials">
    <button type="button" class="copy-email" data-email="custom@audiocustom.pl">Copy email address</button>
    <a href="mailto:custom@audiocustom.pl?subject={subj}">Open in your email app</a>
    <a href="https://instagram.com/audiocustompl" target="_blank" rel="noopener">Instagram DM · @audiocustompl</a>
  </div>
  <p class="contact-hint">{hint}</p>
</section>
"""

FOOT = """<footer>
  <div>© Audio Custom · 2013–2026</div>
  <div>Synthesizer restoration · Custom panels · Made by hand · <a href="/privacy/">Privacy</a></div>
</footer>
<script src="/site.js" defer></script>
</body>
</html>
"""

def crumbs(items):
    out = []
    for label, href in items:
        out.append(f'<a href="{href}">{label}</a>' if href else f"<span>{label}</span>")
    return "<div class=\"crumbs\" role=\"navigation\" aria-label=\"Breadcrumb\">" + "<span>/</span>".join(out) + "</div>"

def breadcrumb_ld(items):
    # Levels without a real page of their own (e.g. "/#replacement") are left out.
    items = [(n, h) for n, h in items if "#" not in h]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": SITE + items[-1][1] + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": html.unescape(n).replace("‑", "-"), "item": SITE + h} for i, (n, h) in enumerate(items)]}

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def faq_html(faq):
    return "\n".join(f"    <details>\n      <summary>{q}</summary>\n      <p>{a}</p>\n    </details>" for q, a in faq)

def write(path, content):
    full = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)
    print("wrote", full)

# ---------------------------------------------------------------- product page
PROCESS_DEFAULT = (
    "— How to order", "Three steps to a <em>new face.</em>", [
        ("Send photos", "Your current panel and the label on the back of the unit, so we can confirm the fit."),
        ("Price &amp; lead time", "We reply with the price of the panel, shipping to your country and when it can leave the workshop."),
        ("Shipped to you", "Packed for long-distance transit and shipped worldwide from Poland."),
    ])
PRICE_DEFAULT = ("Price on request", "Send us your unit's details and we'll quote the panel and shipping to your country.")
STATUS_PILL = {
    "available": '<span class="card-status">Available</span>',
    "soon": '<span class="card-status status-soon">Coming soon</span>',
    "in-progress": '<span class="card-status status-soon">In progress</span>',
}

def drawings_html(p):
    """Optional "Drawings" and "Key dimensions" sections (p["drawings"], p["dims"])."""
    if not p.get("drawings"):
        return ""
    figs = "\n".join(
        f'    <figure>\n      <a href="{s}" target="_blank" rel="noopener" aria-label="{html.escape(a)}: open full size">'
        f'<img src="{s}" alt="{html.escape(a)}" width="{w}" height="{h}" loading="lazy" /></a>\n'
        f'      <figcaption>{c} · <a class="text-link" href="{s}" target="_blank" rel="noopener">Open full size</a></figcaption>\n    </figure>'
        for s, a, w, h, c in p["drawings"])
    groups = []
    for title, rows in p.get("dims", []):
        items = "\n".join(f"        <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
        groups.append(f'    <div>\n      <h3>{title}</h3>\n      <dl class="spec">\n{items}\n      </dl>\n    </div>')
    dims = ""
    if groups:
        dims = f"""
<section class="dims">
  <div class="section-label">— Key dimensions</div>
  <h2>Read from <em>the drawings.</em></h2>
  <p class="section-intro">{p.get('dims_intro', '')}</p>
  <div class="dims-grid">
{chr(10).join(groups)}
  </div>
</section>
"""
    return f"""
<section class="drawings">
  <div class="section-label">— Drawings</div>
  <h2>{p.get('drawings_h2', 'Technical <em>drawings.</em>')}</h2>
  <p class="section-intro">{p.get('drawings_intro', '')}</p>
  <div class="drawing-list">
{figs}
  </div>
</section>
""" + dims

def product_page(p):
    path = f"/{p['slug']}/"
    name_plain = f"{p['brand']} {p['model']} {p['kind']}"
    status = STATUS_PILL[p["status"]]
    part = p.get("part_word", "panel")
    price, price_note = p.get("price", PRICE_DEFAULT)
    why_label, why_h2 = p.get("why_heading", ("— Why replace", "When restoration is <em>not enough.</em>"))
    proc_label, proc_h2, proc_steps = p.get("process", PROCESS_DEFAULT)
    proc_cards = "\n".join(f'    <div class="card"><div class="card-num">{i + 1:02d}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(proc_steps))
    main_src, main_alt, w, h = p["images"][0]
    gallery_cls = "product-gallery" + (" pg-contain" if p.get("gallery_contain") else "")
    thumbs = ""
    if len(p["images"]) > 1:
        thumbs = '<div class="pg-thumbs">' + "".join(
            f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-src="{s}" data-alt="{html.escape(a)}" aria-label="{html.escape(p["thumb_labels"][i]) if p.get("thumb_labels") else f"Show photo {i + 1}"}"><img src="{s}" alt="" width="{iw}" height="{ih}" loading="lazy" /></button>'
            for i, (s, a, iw, ih) in enumerate(p["images"])) + "</div>"
    spec = "\n".join(f"        <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["spec"])
    why = "\n".join(f"      <p>{t}</p>" for t in p["why"])
    rows = []
    for label, href, st, wl in CATALOGUE:
        if href == path:
            continue
        name = f'<a href="{href}">{label}</a>' if href else label
        pill = ('<span class="card-status">Available</span>' if st == "available"
                else '<span class="card-status status-soon">Coming soon</span>')
        desc = ("Metal replacement faceplate." if st == "available"
                else f'Cloned in metal for units with damaged, worn or missing originals. <a class="text-link" href="/waitlist/?product={wl}">Join the waitlist</a>')
        rows.append(f'    <div class="rep-row{" soon" if st != "available" else ""}">\n      <h3>{name}</h3>\n      <p>{desc}</p>\n      {pill}\n    </div>')
    crumb_items = [("Home", "/"), ("Replacement panels", "/#replacement"), (p.get("crumb", p["model"]).replace("-", "&#8209;"), path)]
    jsonld = [breadcrumb_ld(crumb_items), faq_ld(p["faq"])]
    # Google flags a Product without offers/review/aggregateRating as an error, so the
    # Product block is emitted only once a page has a real offer:
    # "offer": {"price": "249.00", "priceCurrency": "EUR", "availability": "InStock"}
    if p.get("offer"):
        o = p["offer"]
        jsonld.insert(0, {
            "@context": "https://schema.org", "@type": "Product",
            "name": name_plain, "description": html.unescape(p["description"]),
            "image": [SITE + i[0] for i in p["images"]],
            "brand": {"@type": "Brand", "name": "Audio Custom"},
            "isAccessoryOrSparePartFor": {"@type": "Product", "name": f"{p['brand']} {p['model']}"},
            "url": SITE + path,
            "offers": {"@type": "Offer", "url": SITE + path, "price": o["price"], "priceCurrency": o["priceCurrency"],
                       "availability": "https://schema.org/" + o["availability"],
                       "seller": {"@type": "Organization", "name": "Audio Custom"}},
        })
    return head(p["title"], p["description"], path, jsonld, og=p.get("og", DEFAULT_OG)) + NAV + f"""

<main>
<header class="product">
  <div class="{gallery_cls}">
    <div class="pg-main"><img src="{main_src}" alt="{html.escape(main_alt)}" width="{w}" height="{h}" fetchpriority="high" /></div>
    {thumbs}
  </div>
  <div class="product-info">
    {crumbs(crumb_items)}
    {status}
    <h1>{p['h1']}</h1>
    <p class="lead">{p['lead']}</p>
    <dl class="spec">
{spec}
    </dl>
    <p class="price-line">{price}<small>{price_note}</small></p>
    <div class="cta-row">
      <a href="/waitlist/?product={p['waitlist']}" class="btn btn-primary">Join the waitlist <span class="arrow">→</span></a>
      <a href="#contact" class="btn btn-ghost">Ask about this {part}</a>
    </div>
    <p class="cta-note">Join the waitlist and we'll email you when the price and lead time are known.</p>
  </div>
</header>

<section class="why">
  <div class="split">
    <div>
      <div class="section-label">{why_label}</div>
      <h2>{why_h2}</h2>
    </div>
    <div class="prose">
{why}
    </div>
  </div>
</section>
{drawings_html(p)}
<section class="process">
  <div class="section-label">{proc_label}</div>
  <h2>{proc_h2}</h2>
  <div class="card-grid cols-3-even">
{proc_cards}
  </div>
</section>

<section class="faq">
  <div class="section-label">— FAQ</div>
  <h2>Before you <em>order.</em></h2>
  <div class="faq-list">
{faq_html(p['faq'])}
  </div>
</section>

<section class="related">
  <div class="section-label">— Other replacement panels</div>
  <div class="rep-list">
{chr(10).join(rows)}
  </div>
</section>
</main>

""" + contact(heading=f"Ask about the <em>{p['model'].replace('-', '&#8209;')}</em> {part}.", subject=f"{p['model']} {part} inquiry", hint=p.get("contact_hint", "Add a photo of your current panel and the details from the back of the unit.")) + FOOT

# ---------------------------------------------------------------- makers page
MAKERS_DESC = "Custom synth front panels, module panels and sheet-metal enclosures for makers: cutting, bending, pressed-in standoffs, powder coating and printing. Prototype to series."
def makers_page():
    path = "/makers/"
    faq = [
        ("What do you need from me to quote?", "A sketch or drawing with dimensions, the quantity and the finish you have in mind. A photo of a panel you like helps too."),
        ("Is there a minimum quantity?", "No. We start with a single prototype made exactly like the series version, and produce runs from a handful of pieces to a few hundred."),
        ("What finishes are possible?", "Powder coating in the colour of your choice, with printed legends, scales and logos on the finished surface."),
        ("Do you make the electronics too?", "No. We make the parts people see and touch: panels, module panels and enclosures. The electronics stay with you."),
        ("Do you ship outside the EU?", "Yes. Most of our work goes abroad. Shipping and any import costs are agreed for each order."),
    ]
    items = [("Home", "/"), ("For makers", path)]
    desc = MAKERS_DESC
    return head("Custom Synth Panels &amp; Enclosures for Makers | Audio Custom", desc, path, [breadcrumb_ld(items), faq_ld(faq)]) + NAV + f"""

<main>
<header class="page-hero">
  {crumbs(items)}
  <h1>Synth panels &amp; enclosures, from a sketch to a <em>finished</em> product.</h1>
  <p class="lead">Building a synthesizer or a modular system? Send us a sketch with dimensions. We handle the metal: front panels, module panels and complete enclosures, from a single prototype to a production run.</p>
  <div class="cta-row">
    <a href="#contact" class="btn btn-primary">Send us your sketch <span class="arrow">→</span></a>
    <a href="#case-study" class="btn btn-ghost">Case study</a>
  </div>
</header>

<section class="makers">
  <div class="section-label">— What we do</div>
  <h2>Everything between your drawing and your <em>shelf.</em></h2>
  <div class="photo-row cols-3">
    <figure><img src="/makers-output-front.jpg" alt="Powder-coated and printed front panel for a synthesizer output module" width="900" height="1200" loading="lazy" /><figcaption>Finished front panel</figcaption></figure>
    <figure><img src="/makers-output-back.jpg" alt="Back of the same panel with pressed-in standoffs" width="900" height="1200" loading="lazy" /><figcaption>Back side · pressed-in standoffs</figcaption></figure>
    <figure><img src="/makers-expander.jpg" alt="Matching set of printed module panels for a synthesizer system" width="675" height="1200" loading="lazy" /><figcaption>Matching panels for one system</figcaption></figure>
  </div>
  <div class="card-grid cols-5">
    <div class="card"><div class="card-num">01</div><h3>Your sketch</h3><p>A drawing with dimensions is enough. A photo of a panel you like helps too.</p></div>
    <div class="card"><div class="card-num">02</div><h3>Cutting &amp; bending</h3><p>Panels and enclosure parts are cut and bent from sheet metal to your dimensions.</p></div>
    <div class="card"><div class="card-num">03</div><h3>Standoffs</h3><p>Standoffs and inserts are pressed in, ready to mount your PCBs and modules.</p></div>
    <div class="card"><div class="card-num">04</div><h3>Powder coating</h3><p>Durable powder-coated finish in the colour of your choice.</p></div>
    <div class="card"><div class="card-num">05</div><h3>Printing</h3><p>Legends, scales and logos printed on the finished surface.</p></div>
  </div>
</section>

<section class="case-study" id="case-study">
  <div class="section-label">— Case study</div>
  <h2>Miltone <em>4Exp</em>, Paris.</h2>
  <div class="case">
    <figure>
      <img src="/makers-miltone-series.jpg" alt="Four black Synthesizer Expander Module panels made for Miltone" width="1120" height="933" loading="lazy" />
      <figcaption>Expander module panels · series production</figcaption>
    </figure>
    <div>
      <p class="lead">Miltone Instruments builds the 4Exp, a hand-crafted analog synthesizer with four independent analog modules in one instrument. We make the metal around it.</p>
      <dl class="case-facts">
        <div><dt>Client</dt><dd>Miltone Instruments, Paris</dd></div>
        <div><dt>Instrument</dt><dd>4Exp analog synthesizer</dd></div>
        <div><dt>Scope</dt><dd>Front panels for every module, enclosure, lacquering</dd></div>
        <div><dt>Panels</dt><dd><span class="big-num">5</span><br/>front panels in every instrument</dd></div>
        <div><dt>Enclosure</dt><dd>We make the enclosure too: sheet-metal parts with riveted inserts on the module rails, lacquered to match the panels</dd></div>
        <div><dt>Process</dt><dd>We start with a prototype built exactly like the series version. Miltone approves every stage, from drawings and the prototype to colour and print, before we move on to the next</dd></div>
      </dl>
      <a class="text-link" href="https://miltone.fr/preorder" target="_blank" rel="noopener">See the 4Exp at miltone.fr →</a>
    </div>
  </div>
</section>

<section class="faq">
  <div class="section-label">— FAQ</div>
  <h2>Questions makers <em>ask us.</em></h2>
  <div class="faq-list">
{faq_html(faq)}
  </div>
</section>
</main>

""" + contact(heading="Send us your <em>sketch.</em>", subject="Panels / enclosures for my instrument", hint="Add a sketch with dimensions, the quantity and the finish you have in mind.") + FOOT

# ---------------------------------------------------------------- parts page
PARTS_DESC = "Discontinued knobs, data wheels, LCD housings and other parts for vintage synths and samplers, reverse engineered and reproduced with 3D printing."
def parts_page():
    path = "/parts/"
    faq = [
        ("What can you reproduce?", "Small plastic parts that are out of production: knobs, data wheels, slider caps, buttons, battery covers, brackets, feet and housings."),
        ("I don't have the original part. Can you still help?", "Often yes. We need something to measure: a matching part from another unit, or clear photos with dimensions."),
        ("Do you make one piece or a set?", "Both. One missing knob or a full set for an instrument."),
    ]
    items = [("Home", "/"), ("Parts", path)]
    desc = PARTS_DESC
    return head("3D-Printed Replacement Parts for Vintage Synths | Audio Custom", desc, path, [breadcrumb_ld(items), faq_ld(faq)]) + NAV + f"""

<main>
<header class="page-hero">
  {crumbs(items)}
  <span class="card-status status-soon">New</span>
  <h1>The knob that broke in 1987 can be <em>made again.</em></h1>
  <p class="lead">Many small parts of vintage synths and samplers have been out of production for decades. We measure an original, model it and reproduce it with 3D printing, finished to sit naturally next to the original parts.</p>
  <div class="cta-row">
    <a href="#contact" class="btn btn-primary">Ask about a part <span class="arrow">→</span></a>
  </div>
</header>

<section class="parts">
  <div class="section-label">— Recent parts</div>
  <h2>Small parts, <em>big difference.</em></h2>
  <div class="photo-row cols-2">
    <figure><img src="/parts-data-knob.jpg" alt="3D-printed replacement data wheel on an Akai MPC2000XL panel" width="892" height="902" loading="lazy" /><figcaption>Akai MPC2000XL · data wheel</figcaption></figure>
    <figure><img src="/parts-mpc60-lcd-housing.jpg" alt="3D-printed LCD housing for an Akai MPC60" width="900" height="1200" loading="lazy" /><figcaption>Akai MPC60 · LCD housing</figcaption></figure>
  </div>
  <div class="card-grid">
    <div class="card"><div class="card-num">01</div><h3>Send the part</h3><p>The broken piece, a matching part from another unit, or clear photos with measurements.</p></div>
    <div class="card"><div class="card-num">02</div><h3>We model it</h3><p>The part is measured and rebuilt as a 3D model. Broken or missing sections are reconstructed.</p></div>
    <div class="card"><div class="card-num">03</div><h3>Test print</h3><p>A first print is checked for fit against the instrument before anything else is made.</p></div>
    <div class="card"><div class="card-num">04</div><h3>Finished part</h3><p>Printed and finished in the colour of the original. One piece or a full set.</p></div>
  </div>
  <p class="note-line">Knobs, data wheels, LCD housings, slider caps, buttons, battery covers, brackets, feet. If it's missing, ask.</p>
</section>

<section class="partner-sec">
  <div class="section-label">— Our partner</div>
  <h2>Made together with <em>OctoClassic.</em></h2>
  <div class="partner">
    <div class="partner-name">OctoClassic</div>
    <div>
      <p>We produce parts together with OctoClassic, who make parts for classic cars, including parts made to order when the originals are no longer available.</p>
      <p>Same problem, different machines: an original that's no longer made, measured carefully and produced again.</p>
    </div>
  </div>
</section>

<section class="faq">
  <div class="section-label">— FAQ</div>
  <h2>About <em>parts.</em></h2>
  <div class="faq-list">
{faq_html(faq)}
  </div>
</section>
</main>

""" + contact(heading="Missing a <em>part?</em>", subject="Replacement part inquiry", hint="Tell us the instrument and the part, and add photos with measurements if you have them.") + FOOT

# ---------------------------------------------------------------- waitlist page
# Products, the Supabase URL and the anon key live in waitlist/config.js;
# the cards and checkboxes are rendered from it by waitlist/waitlist.js.
WAITLIST_DESC = "Join the Audio Custom waitlist for replacement panels and enclosure clones: Roland Space Echo RE-201, Chorus Echo RE-301, Akai MPC2000XL, MPC2000 and Roland TR-909."
def waitlist_page():
    path = "/waitlist/"
    items = [("Home", "/"), ("Waitlist", path)]
    desc = WAITLIST_DESC
    faq = [
        ("Does joining commit me to buy?", "No. It only tells us what you need. When the price and lead time are known we email you, and you decide then."),
        ("When will I hear from you?", "When the price and lead time for the products you picked are known. We don't send newsletters."),
        ("Can I ask for something that isn't on the list?", "Yes. Use the \"Something else?\" field and tell us the model and the part. Requests like these decide what we make next."),
        ("What happens to my details?", 'We use them only to contact you about the products you picked. Ask us any time and we delete them. See the <a href="/privacy/#waitlist">privacy policy</a>.'),
    ]
    return head("Waitlist: Replacement Panels &amp; Enclosure Clones | Audio Custom", desc, path, [breadcrumb_ld(items), faq_ld([(q, html.unescape(re.sub("<[^>]+>", "", a))) for q, a in faq])]) + NAV + f"""

<main>
<header class="page-hero">
  {crumbs(items)}
  <h1>Join the <em>waitlist.</em></h1>
  <p class="lead">New panels and enclosures for instruments whose originals are worn out, cracked or missing. Tell us what you need and we'll email you as soon as the price and lead time are known.</p>
  <div class="cta-row">
    <a href="#join" class="btn btn-primary">Join the waitlist <span class="arrow">→</span></a>
    <a href="#products" class="btn btn-ghost">See the products</a>
  </div>
</header>

<section class="wl-products" id="products">
  <div class="section-label">— On the bench</div>
  <h2>What we're <em>working on.</em></h2>
  <div class="wl-cards" id="wl-cards"></div>
  <noscript><p class="note-line">Space Echo RE-201 and Chorus Echo RE-301 replacement panels, Akai MPC2000XL, MPC2000 and Roland TR-909 enclosure clones. Turn on JavaScript to join, or email us at custom@audiocustom.pl.</p></noscript>
</section>

<section class="wl-join" id="join">
  <div class="split">
    <div>
      <div class="section-label">— Sign up</div>
      <h2>Tell us what you <em>need.</em></h2>
      <p class="intro">One short form. No payment, no commitment: we email you when the price and lead time are known, and you decide then.</p>
    </div>
    <div>
      <form id="waitlist-form" class="wl-form" novalidate>
        <div class="wl-field" data-field="name">
          <label for="wl-name">Name <span aria-hidden="true">*</span></label>
          <input id="wl-name" name="name" type="text" autocomplete="name" maxlength="120" required aria-describedby="wl-name-err" />
          <p class="wl-err" id="wl-name-err" data-error-for="name"></p>
        </div>
        <div class="wl-field" data-field="email">
          <label for="wl-email">Email <span aria-hidden="true">*</span></label>
          <input id="wl-email" name="email" type="email" autocomplete="email" inputmode="email" maxlength="254" required aria-describedby="wl-email-err" />
          <p class="wl-err" id="wl-email-err" data-error-for="email"></p>
        </div>
        <fieldset class="wl-field" data-field="products" aria-describedby="wl-products-err">
          <legend>Products you're interested in</legend>
          <div id="wl-products" class="wl-checks"></div>
          <p class="wl-err" id="wl-products-err" data-error-for="products"></p>
        </fieldset>
        <div class="wl-field" data-field="other_request">
          <label for="wl-other">Something else? Tell us what you need</label>
          <textarea id="wl-other" name="other_request" rows="3" maxlength="1000" aria-describedby="wl-other-hint wl-other-err"></textarea>
          <p class="wl-hint" id="wl-other-hint">Pick at least one product above, or describe what you need here.</p>
          <p class="wl-err" id="wl-other-err" data-error-for="other_request"></p>
        </div>
        <div class="wl-row">
          <div class="wl-field" data-field="country">
            <label for="wl-country">Country <span aria-hidden="true">*</span></label>
            <select id="wl-country" name="country" autocomplete="country-name" required aria-describedby="wl-country-err">
              <option value="">Choose…</option>
            </select>
            <p class="wl-err" id="wl-country-err" data-error-for="country"></p>
          </div>
          <div class="wl-field wl-qty" data-field="quantity">
            <label for="wl-quantity">Quantity</label>
            <input id="wl-quantity" name="quantity" type="number" min="1" max="100" step="1" value="1" inputmode="numeric" aria-describedby="wl-quantity-err" />
            <p class="wl-err" id="wl-quantity-err" data-error-for="quantity"></p>
          </div>
        </div>
        <div class="wl-field" data-field="notes">
          <label for="wl-notes">Notes <span class="wl-opt">(optional)</span></label>
          <textarea id="wl-notes" name="notes" rows="3" maxlength="2000" placeholder="Serial number, condition of your unit, anything we should know" aria-describedby="wl-notes-err"></textarea>
          <p class="wl-err" id="wl-notes-err" data-error-for="notes"></p>
        </div>
        <div class="wl-hp" aria-hidden="true">
          <label for="wl-website">Website</label>
          <input id="wl-website" name="website" type="text" tabindex="-1" autocomplete="off" />
        </div>
        <div class="wl-field" data-field="consent">
          <label class="wl-check wl-consent">
            <input type="checkbox" name="consent" required aria-describedby="wl-consent-err" />
            <span>I agree to be contacted by email about availability and pricing of the selected products. <a href="/privacy/#waitlist" class="text-link">Privacy policy</a> <span aria-hidden="true">*</span></span>
          </label>
          <p class="wl-err" id="wl-consent-err" data-error-for="consent"></p>
        </div>
        <p class="wl-status" id="wl-status" role="alert" hidden></p>
        <button type="submit" class="btn btn-primary">Join the waitlist</button>
      </form>
      <div class="wl-done" id="wl-done" tabindex="-1" role="status" hidden>
        <div class="section-label">— You're on the list</div>
        <p class="wl-done-msg">Thanks — we'll email you when price and lead time are known.</p>
        <a href="/" class="text-link">Back to the home page</a>
      </div>
    </div>
  </div>
</section>

<section class="faq">
  <div class="section-label">— FAQ</div>
  <h2>About the <em>waitlist.</em></h2>
  <div class="faq-list">
{faq_html(faq)}
  </div>
</section>
</main>

""" + contact(heading="Rather just <em>write to us?</em>", subject="Waitlist question", hint="Tell us the instrument and what you need.") + '<script src="/waitlist/config.js" defer></script>\n<script src="/waitlist/waitlist.js" defer></script>\n' + FOOT

# ---------------------------------------------------------------- privacy page
PRIVACY_DESC = "How Audio Custom handles personal data: email enquiries and the waitlist."
def privacy_page():
    path = "/privacy/"
    items = [("Home", "/"), ("Privacy", path)]
    desc = PRIVACY_DESC
    return head("Privacy Policy | Audio Custom", desc, path, [breadcrumb_ld(items)]) + NAV + f"""

<main>
<header class="page-hero">
  {crumbs(items)}
  <h1>Privacy <em>policy.</em></h1>
  <p class="lead">What we collect, why, and how to have it deleted. Last updated 14 December 2026.</p>
</header>

<section class="legal">
  <div class="prose">
    <h2>Who we are</h2>
    <p>Audio Custom is a synthesizer panel workshop in Poland. For anything about your data, write to <a class="text-link" href="mailto:custom@audiocustom.pl">custom@audiocustom.pl</a>.</p>

    <h2>Email enquiries</h2>
    <p>When you email us, we use your address and what you send only to answer you and to carry out your order. We keep the correspondence as long as it's needed for that and for our legal and accounting obligations.</p>

    <h2 id="waitlist">Waitlist</h2>
    <p>When you join the <a class="text-link" href="/waitlist/">waitlist</a>, we store your name, email address, country, the products you picked, the quantity and anything you write in the form, together with the time of your consent and the page you came from. We use them for one purpose: to email you about the availability and pricing of the products you selected. The legal basis is your consent.</p>
    <p>The data is stored by Supabase (database hosting), which processes it on our behalf. We don't sell it or share it with anyone else, and we don't use it for newsletters.</p>
    <p>You can withdraw your consent at any time. Email us and we'll delete your sign-up. Otherwise we delete it once the products you asked about are available and we've contacted you, or after two years at the latest.</p>

    <h2>This website</h2>
    <p>The site sets no cookies and uses no analytics. Fonts are loaded from Google Fonts, so your browser connects to Google's servers when you open a page. Our server keeps standard access logs (IP address, time, page) for security for a short period.</p>

    <h2>Your rights</h2>
    <p>You can ask for access to your data, a copy, a correction or its deletion, and you can object to or restrict its use. You also have the right to complain to a data protection authority; in Poland that's the President of the Personal Data Protection Office (UODO).</p>
  </div>
</section>
</main>

""" + contact(heading="Questions about your <em>data?</em>", subject="Privacy request", hint="Tell us what you'd like us to do with your data.") + FOOT


# ---------------------------------------------------------------- llms.txt
# Plain-text summary for AI assistants (llmstxt.org). Product lines come from PRODUCTS,
# the home page line from the meta description in index.html (edited by hand).
# Only facts already on the site: no prices or lead times that the pages don't state.
STATUS_TEXT = {"available": "available to order", "soon": "coming soon", "in-progress": "in progress"}

def plain(text):
    return html.unescape(re.sub("<[^>]+>", "", text)).replace("\u2011", "-")

def llms_txt():
    with open(os.path.join(ROOT, "index.html")) as f:
        home_desc = re.search(r'<meta name="description" content="([^"]*)"', f.read()).group(1)
    pages = [("Home", "/", home_desc)]
    for p in PRODUCTS:
        status = STATUS_TEXT[p["status"]] + ", " + p.get("price", PRICE_DEFAULT)[0].lower()
        pages.append((f"{p['brand']} {p['model']} {p['kind']}", f"/{p['slug']}/", f"{p['description']} Status: {status}."))
    planned = [n for n, url, _, _ in CATALOGUE if url is None]
    pages += [
        ("For makers", "/makers/", MAKERS_DESC),
        ("Replacement parts", "/parts/", PARTS_DESC),
        ("Waitlist", "/waitlist/", WAITLIST_DESC + (" Planned, no page yet: " + ", ".join(planned) + "." if planned else "")),
        ("Privacy policy", "/privacy/", PRIVACY_DESC),
    ]
    lines = [
        "# Audio Custom",
        "",
        "> Synthesizer panel restoration workshop in Silesia, Poland, since 2013. Restored and replacement faceplates, panels and enclosures for vintage synths and samplers, custom panels for instrument makers, reproduced out-of-production parts. About 99% of the work ships abroad.",
        "",
        "## Pages",
        *[f"- [{plain(name)}]({SITE}{path}): {plain(desc)}" for name, path, desc in pages],
        "",
        "## Ordering and contact",
        "- Available replacement panels: email photos of your current panel and the label on the back of the unit; we confirm the fit and reply with the price, shipping to your country and when it can leave the workshop.",
        "- Products in progress: join the waitlist; we email you when the price and lead time are known.",
        "- Restoration, maker panels and parts: tell us the model, what you need and add photos or a sketch with dimensions.",
        "- Email: custom@audiocustom.pl · Instagram: @audiocustompl · Ships worldwide from Poland.",
    ]
    return "\n".join(lines) + "\n"

def write_llms():
    full = os.path.join(ROOT, "llms.txt")
    with open(full, "w") as f:
        f.write(llms_txt())
    print("wrote", full)


if __name__ == "__main__":
    for p in PRODUCTS:
        write(f"/{p['slug']}/", product_page(p))
    write("/makers/", makers_page())
    write("/parts/", parts_page())
    write("/waitlist/", waitlist_page())
    write("/privacy/", privacy_page())
    write_llms()
