"""Builds one SEO page per suburb (site/areas/<slug>/index.html), the areas hub (site/areas/index.html),
the area links on the home page and sitemap.xml.

Run from the project folder:   python tools/build_areas.py
Edit suburb content in tools/areas_data.py. When Charles confirms a real project in a suburb, add
real_photos=["kitchen-07", ...] to that suburb's entry: those photos are then captioned with the suburb.
Optional per-suburb "title" and "description" keys replace the default <title> and meta description.
Also builds the privacy policy page (site/privacy/index.html) and the service pages (tools/services_data.py).
"""
import hashlib, html, json, math, os, re, sys
from datetime import date
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from areas_data import AREAS, REGIONS, WORKSHOP  # noqa: E402
from areas_local import LOCAL
from areas_text import EXTRA_FAQS  # extra suburb-specific FAQs (SEO session)
from services_data import SERVICES  # /<service>/ and /areas/<suburb>/<service>/ (SEO session)

SITE = os.path.join(HERE, "..", "site")
DOMAIN = "https://sharplinerenovation.co.za"   # TODO: real domain
BRAND = "Sharpline Renovation & Woodworks"
PHONE = "+27 67 617 7735"
TEL = "+27676177735"
PRIVACY_UPDATED = "22 November 2026"   # change when the privacy policy text changes
E = html.escape
# changes whenever styles.css changes, so browsers never show a new page with an old saved style file
CSS_V = hashlib.md5(open(os.path.join(SITE, "styles.css"), "rb").read().replace(b"\r\n", b"\n")).hexdigest()[:8]

PHOTO_POOLS = {
    "pool":      ["outdoor-01", "outdoor-02"],
    "heritage":  ["doors-03", "doors-21", "doors-11", "doors-04", "doors-12", "kitchen-20", "doors-16", "wardrobe-03"],
    "compact":   ["kitchen-27", "kitchen-09", "kitchen-31", "kitchen-11", "kitchen-28", "kitchen-13", "kitchen-19", "wardrobe-06"],
    "family":    ["kitchen-01", "kitchen-25", "kitchen-02", "kitchen-26", "kitchen-04", "kitchen-30", "kitchen-07", "kitchen-29",
                  "kitchen-14", "kitchen-05", "doors-02", "wardrobe-02", "wardrobe-04", "doors-10"],
    "coastal":   ["doors-01", "doors-19", "kitchen-24", "doors-06", "doors-08"],
    "rental":    ["kitchen-21", "kitchen-17", "wardrobe-09", "kitchen-12", "wardrobe-10", "kitchen-27"],
    "apartment": ["kitchen-15", "kitchen-24", "wardrobe-05", "kitchen-10", "wardrobe-11", "tv-04"],
}


def km(a, b):
    (la1, lo1), (la2, lo2) = a, b
    r = 6371
    p1, p2 = math.radians(la1), math.radians(la2)
    d = math.sin(math.radians(la2 - la1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lo2 - lo1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(d))


def road(a):
    k = max(1.0, km(WORKSHOP, (a["lat"], a["lon"])) * 1.35)
    mins = max(5, int(round((k / 28 * 60 + 3) / 5.0) * 5))
    return round(k), mins


def captions_from_home():
    t = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    caps = {}
    for name, cap in re.findall(r'img/([a-z]+-\d+)-sm\.jpg".*?<figcaption class="mono">(.*?)(?: <span>|</figcaption>)', t):
        caps[name] = html.unescape(cap)
    return caps


def pick_photos(area, i):
    """Real photos from that suburb first (captioned with the suburb), then example photos to fill rows of three (min 6)."""
    real = list(area.get("real_photos", []))[:9]
    slots = max(6, -(-len(real) // 3) * 3)  # fill rows of three
    chosen, pools = list(real), [PHOTO_POOLS[p] for p in area["profile"]]
    k = 0
    while len(chosen) < slots and k < 60:
        pool = pools[k % len(pools)]
        cand = pool[(i + k // len(pools)) % len(pool)] if pool is not PHOTO_POOLS["pool"] else pool[(k // len(pools)) % len(pool)]
        if cand not in chosen:
            chosen.append(cand)
        k += 1
    return chosen, real


def header(root):
    return f'''<a class="sr-only" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{root}" aria-label="{E(BRAND)} home">
      <span class="logo-word">SHARPLINE</span>
      <span class="saw" aria-hidden="true"></span>
      <small>RENOVATION &amp; WOODWORKS</small>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Main">
      <a href="{root}#services">Services</a>
      <a href="{root}#work">Our work</a>
      <a href="{root}areas/">Areas</a>
      <a href="{root}#about">Who we are</a>
      <a class="nav-cta" href="#" data-wa-area>Quote 24/7</a>
    </nav>
  </div>
</header>'''


def footer(root):
    return f'''<footer class="site-footer">
  <div class="wrap">
    <p class="footer-big" aria-hidden="true">Sharpline</p>
    <span class="saw" aria-hidden="true"></span>
    <div class="footer-grid mono">
      <span>© <span id="year">{date.today().year}</span> {E(BRAND)} · 4 7th Ave, Maitland, Cape Town, 7405</span>
      <span><a href="{root}areas/">Areas we serve</a> · Anywhere in South Africa · <a href="{root}privacy/">Privacy</a></span>
      <span><a href="tel:{TEL}">{PHONE}</a> · <a href="https://maps.app.goo.gl/niwRVW97kVKSbcyAA" target="_blank" rel="noopener">★ Google reviews</a> · <a href="#top">Back to top ↑</a></span>
    </div>
  </div>
</footer>
<nav class="mobile-bar" aria-label="Quick contact">
  <a href="tel:{TEL}">{PHONE}</a>
  <a href="{root}#contact">Quote</a>
</nav>
<a class="wa-float" href="#" data-wa-area aria-label="Chat on WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Z"/></svg></a>
<script src="{root}area.js"></script>
<script src="{root}analytics.js"></script>'''


def head(title, desc, canonical, root, ld):
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#1b1a18">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="en_ZA">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Unbounded:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css?v={CSS_V}">
<script type="application/ld+json">
{json.dumps(ld, indent=1, ensure_ascii=False)}
</script>
</head>'''


def business_ld(area_name=None):
    d = {
        "@type": "HomeAndConstructionBusiness", "@id": f"{DOMAIN}/#business", "name": BRAND,
        "url": f"{DOMAIN}/", "telephone": TEL, "image": f"{DOMAIN}/img/kitchen-01.jpg",
        "sameAs": ["https://maps.app.goo.gl/niwRVW97kVKSbcyAA"],
        "address": {"@type": "PostalAddress", "streetAddress": "4 7th Ave",
                    "addressLocality": "Maitland, Cape Town", "postalCode": "7405", "addressRegion": "Western Cape", "addressCountry": "ZA"},
    }
    if area_name:
        d["areaServed"] = {"@type": "Place", "name": f"{area_name}, Cape Town"}
    return d


def service_links(root, area=None, current=None):
    """One line of links to the service pages; on a suburb page it points to that suburb's own service page if there is one."""
    out = []
    for s, v in SERVICES.items():
        if s == current:
            continue
        own = area in v["pages"] and area is not None
        url = f"{root}areas/{area}/{s}/" if own else f"{root}{s}/"
        text = v["label"] + (f" in {next(x['name'] for x in AREAS if x['slug'] == area)}" if own else "")
        out.append(f'<a href="{url}">{E(text)}</a>')
    return " · ".join(out)


def area_page(a, i, caps, nearby):
    root = "../../"
    name, slug = a["name"], a["slug"]
    dist, mins = road(a)
    far = a.get("far", False)
    photos, real = pick_photos(a, i)
    # optional per-suburb overrides in areas_data.py ("title", "description"), e.g. set by the SEO review
    # Written for clicks in Google (2026-12-12): the search words people use ("renovations <suburb>", "carpenter <suburb>")
    # first, a short brand, and concrete reasons to click. Per-suburb "title"/"description" in areas_data.py still win.
    title = a.get("title") or f"Renovations & Carpenter in {name} | Sharpline"
    outdoor = "pool" in a["profile"] or "coastal" in a["profile"]
    desc = a.get("description") or (
        f"Custom furniture, kitchens and carpentry projects in {name}, built in our Cape Town workshop. "
        "Scope and price agreed upfront. WhatsApp us your project." if far else
        f"Kitchens, cupboards, doors and {'decks' if outdoor else 'floors'} in {name}. Free site visit, written fixed-price quote, "
        f"workshop {mins} min away in Maitland. WhatsApp us photos.")
    canonical = f"{DOMAIN}/areas/{slug}/"
    local = LOCAL[slug]
    faqs = [a["faq"], *local["faqs"], *EXTRA_FAQS.get(slug, [])]
    ld = {"@context": "https://schema.org", "@graph": [
        business_ld(name),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"},
            {"@type": "ListItem", "position": 2, "name": "Areas", "item": f"{DOMAIN}/areas/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": canonical}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faqs]},
    ]}
    figs = []
    for p in photos:
        w, h = Image.open(os.path.join(SITE, "img", f"{p}-sm.jpg")).size
        cap = caps.get(p, "Our work")
        is_real = p in real
        label = f"{cap} · {name}" if is_real else cap
        alt = f"{cap}, {'in ' + name + ', ' if is_real else ''}by {BRAND}"
        cls = ' class="real"' if is_real else ""
        figs.append(f'<figure{cls}><img src="{root}img/{p}-sm.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E(alt)}"><figcaption class="mono">{E(label)}</figcaption></figure>')
    if real and len(real) >= len(photos):
        gallery_title, gallery_note = f"Our work in {name}", ""
    elif real:
        gallery_title = f"Our work in {name}"
        gallery_note = f"<p class=\"area-note\">{E(name)} first, then more of our work.</p>"
    else:
        gallery_title = "Examples of our work"
        gallery_note = "<p class=\"area-note\">From our projects across Cape Town.</p>"
    nb = "".join(f'<li><a href="../{n["slug"]}/">{E(n["name"])}</a></li>' for n in nearby)
    jobs = "".join(f"<li>{E(j)}</li>" for j in a["jobs"])
    low = lambda j: j[0].lower() + j[1:] if len(j) > 1 and j[1].islower() else j
    js = [low(j) for j in a["jobs"]]
    jobs_text = ", ".join(js[:-1]) + (", and " if len(js) > 2 else " and ") + js[-1] if len(js) > 1 else js[0]
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(ans)}</p></details>" for q, ans in faqs)

    return f'''{head(title, desc, canonical, root, ld)}
<body data-area="{E(name)}">
{header(root)}
<main id="main">
<section class="area-hero">
  <div class="wrap">
    <nav class="crumbs mono" aria-label="Breadcrumb"><a href="{root}">Home</a> / <a href="../">Areas</a> / <span>{E(name)}</span></nav>
    <span class="hero-kicker mono">Carpenter · Joiner · Renovations — {E(name)}, Cape Town</span>
    <h1>Renovation &amp; woodworks in <span class="hl">{E(name)}</span></h1>
    <p class="area-lede">{E(a["homes"])} We're often asked for {E(jobs_text)}.</p>
    <div class="hero-actions">
      <a class="btn btn--wa" href="#" data-wa-area>Get a quote in {E(name)}</a>
      <a class="btn btn--ghost" href="tel:{TEL}">Call {PHONE}</a>
    </div>
  </div>
</section>
<div class="saw saw--band" aria-hidden="true"></div>

<section class="sec work">
  <div class="wrap">
    <h2 class="sec-title">{gallery_title}</h2>
    {gallery_note}
    <div class="area-gallery">{"".join(figs)}</div>
    <p style="margin-top:22px"><a class="btn" href="{root}#work" style="background:var(--sawdust);color:var(--ink)">See all our projects</a></p>
  </div>
</section>

<section class="sec area-local">
  <div class="wrap">
    <h2 class="sec-title">Working in {E(name)}</h2>
    <p>{E(local["text"])}</p>
    <p class="area-svc mono">{service_links(root, slug)}</p>
  </div>
</section>

<section class="sec">
  <div class="wrap area-two">
    <div>
      <h2 class="sec-title">Questions from {E(name)}</h2>
      <div class="faq">{faq_html}</div>
    </div>
    <div>
      <div class="advice">
        <h3>Not sure? Ask Charles.</h3>
        <a class="btn btn--wa" href="#" data-wa-area>Send Charles a photo</a>
      </div>
      <div class="areas" style="margin-top:28px">
        <h3 class="mono">Also near {E(name)}</h3>
        <ul class="mono">{nb}</ul>
        <p class="areas-all"><a href="../">All areas →</a></p>
      </div>
    </div>
  </div>
</section>
</main>
{footer(root)}
</body>
</html>
'''


def full_captions():
    """photo name -> (caption, confirmed suburb or None), from the home page gallery."""
    t = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    out = {}
    for name, cap, place in re.findall(r'img/([a-z]+-\d+)-sm\.jpg".*?<figcaption class="mono">(.*?)(?: <span>· (.*?)</span>)?</figcaption>', t):
        out[name] = (html.unescape(cap), html.unescape(place) or None)
    return out


def service_url(svc, slug):
    return f"{DOMAIN}/areas/{slug}/{svc}/" if slug else f"{DOMAIN}/{svc}/"


def service_page(svc, slug, caps):
    v = SERVICES[svc]
    k, label_, area_name = v["pages"][slug], v["label"], {x["slug"]: x["name"] for x in AREAS}
    a = next((x for x in AREAS if x["slug"] == slug), None)
    name = a["name"] if a else "Cape Town"
    root = "../../../" if a else "../"
    canonical = service_url(svc, slug)
    crumbs = [("Home", f"{DOMAIN}/", root)]
    if a:
        crumbs += [("Areas", f"{DOMAIN}/areas/", "../../"), (name, f"{DOMAIN}/areas/{slug}/", "../")]
    crumb_html = " / ".join(f'<a href="{h}">{E(n)}</a>' for n, _, h in crumbs) + f" / <span>{E(label_)}</span>"
    items = [(n, u) for n, u, _ in crumbs] + [(label_, canonical)]
    ld = {"@context": "https://schema.org", "@graph": [
        business_ld(a["name"] if a else None),
        {"@type": "Service", "name": f"{v['h1']} {name}", "serviceType": v["kind"], "url": canonical,
         "provider": {"@id": f"{DOMAIN}/#business"},
         "areaServed": {"@type": "Place", "name": f"{name}, Cape Town" if a else name}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in k["faqs"]]},
    ]}
    figs = ""
    for p in k["photos"]:
        w, h = Image.open(os.path.join(SITE, "img", f"{p}-sm.jpg")).size
        cap, place = caps[p]
        label = f"{cap} · {place}" if place else cap
        alt = f"{cap}, {'in ' + place + ', ' if place else ''}by {BRAND}"
        figs += (f'<figure><img src="{root}img/{p}-sm.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" '
                 f'alt="{E(alt)}"><figcaption class="mono">{E(label)}</figcaption></figure>')
    points = "".join(f"<li><h3>{E(n)}</h3><p>{E(d)}</p></li>" for n, d in k["points"])
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(ans)}</p></details>" for q, ans in k["faqs"])
    note = k.get("note", "From our projects across Cape Town.")
    others = [s for s in v["pages"] if s and s != slug]
    if a:
        side_title = "More from us"
        side = (f'<li><a href="{root}{svc}/">All about our {E(label_.lower())}</a></li><li><a href="../">Other work in {E(name)}</a></li>'
                + "".join(f'<li><a href="../../{s}/{svc}/">{E(label_)} in {E(area_name[s])}</a></li>' for s in others))
    else:
        side_title = f"{label_} by area" if others else "Where we've done this"
        done = [x for x in AREAS if x["slug"] not in others and any(p.startswith(v["own"]) for p in x.get("real_photos", []))]
        side = ("".join(f'<li><a href="../areas/{s}/{svc}/">{E(area_name[s])}</a></li>' for s in others)
                + "".join(f'<li><a href="../areas/{x["slug"]}/">{E(x["name"])}</a></li>' for x in done))
    side_box = (f'<div class="areas" style="margin-top:28px"><h3 class="mono">{E(side_title)}</h3>'
                f'<ul class="mono">{side}</ul></div>') if side else ""
    return f'''{head(k["title"], k["description"], canonical, root, ld)}
<body class="service" data-area="{E(name)}">
{header(root)}
<main id="main">
<section class="area-hero">
  <div class="wrap">
    <nav class="crumbs mono" aria-label="Breadcrumb">{crumb_html}</nav>
    <h1>{E(v["h1"])} <span class="hl">{E(name)}</span></h1>
    <p class="area-lede">{E(k["lede"])}</p>
    <div class="hero-actions">
      <a class="btn btn--wa" href="#" data-wa-area>{E(v["cta"])}</a>
      <a class="btn btn--ghost" href="tel:{TEL}">Call {PHONE}</a>
    </div>
  </div>
</section>
<div class="saw saw--band" aria-hidden="true"></div>

<section class="sec work">
  <div class="wrap">
    <h2 class="sec-title">{E(v["gallery"])}</h2>
    <p class="area-note">{E(note)}</p>
    <div class="area-gallery">{figs}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2 class="sec-title">{E(k["heading"])}</h2>
    <ul class="area-services">{points}</ul>
    <p class="area-svc mono" style="margin-top:22px"><a href="{root}#prices">How it works: from first photo to fixed price →</a></p>
    <p class="area-svc mono">Also: {service_links(root, slug, svc)}</p>
  </div>
</section>

<section class="sec">
  <div class="wrap area-two">
    <div>
      <h2 class="sec-title">{E(v["questions"])}</h2>
      <div class="faq">{faq_html}</div>
    </div>
    <div>
      <div class="advice">
        <h3>Not sure? Ask Charles.</h3>
        <a class="btn btn--wa" href="#" data-wa-area>{E(v["photo_cta"])}</a>
      </div>
      {side_box}
    </div>
  </div>
</section>
</main>
{footer(root)}
</body>
</html>
'''


def hub_page():
    root = "../"
    title = "Carpenter & Renovations Across Cape Town | Sharpline"
    desc = ("Carpentry and renovations across Cape Town from our Maitland workshop. Pick your suburb: kitchens, cupboards, "
            "doors, floors. Free site visit, fixed-price quote.")
    groups = ""
    for ri, rname in enumerate(REGIONS):
        items = "".join(f'<li><a href="{x["slug"]}/"><b>{E(x["name"])}</b><span>{"Projects outside the Western Cape" if x.get("far") else f"~{road(x)[1]} min from the workshop"}</span></a></li>'
                        for x in AREAS if x["region"] == ri)
        groups += f'<h2 class="sec-title hub-region">{E(rname)}</h2><ul class="hub-list">{items}</ul>'
    ld = {"@context": "https://schema.org", "@graph": [business_ld()]}
    return f'''{head(title, desc, f"{DOMAIN}/areas/", root, ld)}
<body data-area="Cape Town">
{header(root)}
<main id="main">
<section class="area-hero">
  <div class="wrap">
    <nav class="crumbs mono" aria-label="Breadcrumb"><a href="{root}">Home</a> / <span>Areas</span></nav>
    <span class="hero-kicker mono">Carpentry &amp; renovations — anywhere in South Africa</span>
    <h1>Areas we <span class="hl">serve</span></h1>
    <p class="area-lede">We're based in Maitland, Cape Town, and we take on projects <b>anywhere in South Africa</b>. The areas below are examples of where we've worked recently, not a complete list. Pick one to see what we do there, or just send us your project wherever you are.</p>
  </div>
</section>
<div class="saw saw--band" aria-hidden="true"></div>
<section class="sec"><div class="wrap">{groups}
<div class="nationwide">
  <h2>Not in Cape Town? We still work with you.</h2>
  <p>These are examples of recent work areas only. We serve clients across the Western Cape and the rest of South Africa. Send us photos and your location on WhatsApp and we'll tell you how we can help.</p>
  <a class="btn btn--wa" href="#" data-wa-area>Ask about your area</a>
</div>
</div></section>
</main>
{footer(root)}
</body>
</html>
'''


def privacy_page():
    root = "../"
    title = f"Privacy policy | {BRAND}"
    desc = f"How {BRAND} collects, uses and protects your personal information under POPIA, and how we use Google Analytics cookies."
    ld = {"@context": "https://schema.org", "@graph": [business_ld()]}
    return f'''{head(title, desc, f"{DOMAIN}/privacy/", root, ld)}
<body data-area="Cape Town">
{header(root)}
<main id="main">
<section class="area-hero">
  <div class="wrap">
    <nav class="crumbs mono" aria-label="Breadcrumb"><a href="{root}">Home</a> / <span>Privacy</span></nav>
    <h1>Privacy <span class="hl">policy</span></h1>
    <p class="area-lede">How we handle your personal information, in plain language, as required by the Protection of Personal Information Act (POPIA).</p>
  </div>
</section>
<div class="saw saw--band" aria-hidden="true"></div>
<section class="sec">
  <div class="wrap legal">
    <p class="updated mono">Last updated: {PRIVACY_UPDATED}</p>

    <h2>Who we are</h2>
    <p>{E(BRAND)}, 4 7th Ave, Maitland, Cape Town, 7405. Our Information Officer is the owner, Charles Zeka. Contact us on WhatsApp or by phone: <a href="tel:{TEL}">{PHONE}</a>.</p>

    <h2>What we collect</h2>
    <ul>
      <li><b>What you send us.</b> When you WhatsApp us, call us or use the quote form, we receive what you share: usually your name, phone number, suburb, project details and photos of the space.</li>
      <li><b>Website statistics.</b> Google Analytics records how the site is used: pages viewed, the type of device and browser, your approximate area (city level) and how you found us (for example a Google search). It also counts clicks on our WhatsApp and phone buttons and quote form sends. We do not see your name or phone number in these statistics.</li>
    </ul>
    <p>The quote form does not store your details on this website. It opens WhatsApp with your message ready, and you choose to send it.</p>

    <h2>Why we use it</h2>
    <ul>
      <li>To reply to you, visit, measure, quote and do the work you ask for.</li>
      <li>To keep records we need for our business and for tax.</li>
      <li>To understand which pages help people, so we can improve the website.</li>
    </ul>
    <p>We never sell your information, and we do not use it for advertising.</p>

    <h2>Who else handles it</h2>
    <ul>
      <li><b>WhatsApp (Meta)</b>, when you message us on WhatsApp.</li>
      <li><b>Google</b>, for Google Analytics statistics.</li>
      <li><b>GitHub</b>, which hosts this website and keeps normal server logs.</li>
    </ul>
    <p>These companies may store data outside South Africa, under their own privacy and security rules.</p>

    <h2>Cookies</h2>
    <p>We only use Google Analytics cookies (named <code>_ga</code> and <code>_ga_…</code>) to count visits. We do not use advertising cookies. You can turn statistics off for this browser with the button below; Google may then still receive a basic, cookie-free signal that a page was viewed.</p>
    <p><a class="btn btn--ghost" href="#" data-analytics-optout>Turn off statistics</a></p>

    <h2>How long we keep it</h2>
    <p>We keep quote and project details for as long as we need them for the job and for our business and tax records. Google Analytics statistics are deleted automatically after 14 months.</p>

    <h2>Your rights</h2>
    <p>You can ask us what personal information we hold about you, and ask us to correct or delete it. You can also object to how we use it. Just contact us on WhatsApp or by phone. If you are not happy with our answer, you can complain to the Information Regulator of South Africa: <a href="https://inforegulator.org.za" rel="noopener">inforegulator.org.za</a>.</p>

    <h2>Security</h2>
    <p>We take reasonable steps to keep your information safe and only share it with the people who need it to do your job.</p>
  </div>
</section>
</main>
{footer(root)}
</body>
</html>
'''


def main():
    caps = captions_from_home()
    for i, a in enumerate(AREAS):
        others = sorted((x for x in AREAS if x is not a), key=lambda x: km((a["lat"], a["lon"]), (x["lat"], x["lon"])))[:5]
        d = os.path.join(SITE, "areas", a["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(area_page(a, i, caps, others))
    open(os.path.join(SITE, "areas", "index.html"), "w", encoding="utf-8").write(hub_page())
    os.makedirs(os.path.join(SITE, "privacy"), exist_ok=True)
    open(os.path.join(SITE, "privacy", "index.html"), "w", encoding="utf-8").write(privacy_page())

    fcaps = full_captions()
    services = [(svc, slug) for svc, v in SERVICES.items() for slug in v["pages"]]
    for svc, slug in services:
        d = os.path.join(SITE, "areas", slug, svc) if slug else os.path.join(SITE, svc)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(service_page(svc, slug, fcaps))

    # home page: area links
    hp = os.path.join(SITE, "index.html")
    t = open(hp, encoding="utf-8").read()
    half = (len(AREAS) + 1) // 2  # show half the list until "Show all" is clicked
    links = "".join(f'<li{" class=" + chr(34) + "more" + chr(34) if k >= half else ""}><a href="areas/{x["slug"]}/">{E(x["name"])}</a></li>'
                    for k, x in enumerate(AREAS))
    box = ('<div class="areas">\n        <h3 class="mono">Recent work areas</h3>\n'
           '        <p class="areas-intro">We work anywhere in South Africa. These are examples of areas where we\'ve worked recently.</p>\n'
           f'        <ul class="mono">{links}</ul>\n'
           f'        <button class="areas-toggle mono" type="button" data-areas-toggle data-count="{len(AREAS)}" aria-expanded="false">Show all {len(AREAS)} areas ↓</button>\n'
           '        <p class="areas-all"><a href="areas/">All areas we serve →</a></p>\n      </div>')
    t, n = re.subn(r'<div class="areas">.*?</ul>\s*(?:<button class="areas-toggle.*?</button>\s*)?(?:<p class="areas-all">.*?</p>\s*)?</div>',
                   lambda m: box, t, count=1, flags=re.S)
    assert n == 1
    if 'href="areas/">Areas</a>' not in t:
        t = t.replace('<a href="#about">Who we are</a>', '<a href="areas/">Areas</a>\n      <a href="#about">Who we are</a>', 1)
    open(hp, "w", encoding="utf-8").write(t)

    # sitemap
    today = date.today().isoformat()
    urls = [f"{DOMAIN}/", f"{DOMAIN}/areas/"] + [f"{DOMAIN}/areas/{a['slug']}/" for a in AREAS] + [service_url(*s) for s in services]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    print(f"built {len(AREAS)} area pages + hub + {len(services)} service pages; sitemap has {len(urls)} URLs")


if __name__ == "__main__":
    main()
