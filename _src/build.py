#!/usr/bin/env python3
"""Generates the static pages from content.py. Run from the repo root:  python3 _src/build.py"""
import html, json, os, re, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from content import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
WA_PATH = 'M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2Zm0 2a8 8 0 0 1 6.9 12l-.3.5.7 2.6-2.7-.7-.5.3A8 8 0 1 1 12 4Zm-3.1 3.9c-.2 0-.5 0-.7.3-.3.3-1 1-1 2.4s1 2.8 1.2 3 1.8 2.8 4.4 3.9c2.2.9 2.6.7 3.1.7.5-.1 1.6-.6 1.8-1.3.2-.6.2-1.2.2-1.3-.1-.2-.3-.3-.6-.4l-1.8-.9c-.3-.1-.5-.1-.7.1l-.7.9c-.1.2-.3.2-.5.1-.7-.3-1.5-.8-2.1-1.5-.6-.6-1-1.3-1.2-1.7-.1-.2 0-.4.1-.5l.5-.6c.1-.2.2-.4.1-.6l-.9-2.1c-.1-.3-.4-.4-.6-.4Z'

def icon(name, size=None):
    if name == "wa":
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>'
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
ARROW = icon("arrow")
WA_URL = f"https://wa.me/{SITE['whatsapp']}"

NAV = [("/services/", "Services"), ("/industries/", "Industries"), ("/projects/", "Projects"), ("/about/", "About"), ("/contact/", "Contact")]

def header(active):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="Capital Group — home"><img src="/assets/img/logo.webp" alt="Capital Group" width="460" height="96"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Menu"><span></span></button>
    <nav class="primary-nav" id="primary-nav" aria-label="Main">{links}<a class="btn btn-primary nav-cta-mobile" href="/contact/">Request a quote</a></nav>
    <a class="btn btn-navy header-cta" href="/contact/">Request a quote</a>
  </div>
</header>'''

def footer():
    svc = "".join(f'<li><a href="/services/#{s["id"]}">{E(s["title"])}</a></li>' for s in SERVICES[:6])
    year = datetime.date.today().year
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <img src="/assets/img/logo-light.webp" alt="Capital Group" width="460" height="96" loading="lazy">
      <p>{E(SITE["legal"])}. {E(SITE["tagline"])}</p>
    </div>
    <div><h2>Company</h2><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
    <div><h2>Services</h2><ul>{svc}<li><a href="/services/">All services</a></li></ul></div>
    <div><h2>Talk to us</h2><ul>
      <li><a href="{WA_URL}" rel="noopener">WhatsApp {SITE["whatsapp_display"]}</a></li>
      <li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li>
      <li><a href="/contact/">Request a quote</a></li></ul></div>
  </div>
  <div class="wrap footer-base"><span>© {year} {E(SITE["legal"])}</span><span>Engineering reliable technology for business growth</span></div>
</footer>'''

ORG_LD = {
    "@context": "https://schema.org", "@type": "ProfessionalService",
    "name": SITE["legal"], "alternateName": "Capital Group", "url": SITE["url"] + "/",
    "logo": SITE["url"] + "/assets/img/logo.png", "image": SITE["url"] + "/assets/img/og-image.jpg",
    "email": SITE["email"], "telephone": "+" + SITE["whatsapp"],
    "description": "Enterprise IT infrastructure, data centre, cloud, networking and managed IT services in Lesotho.",
    "areaServed": ["Lesotho", "Southern Africa", "West Africa"],
    "knowsAbout": [s["title"] for s in SERVICES],
}

def page(path, title, desc, active, body, extra_head="", scripts="", ld=None):
    url = SITE["url"] + path
    full_title = title if path == "/" else f"{title} | Capital Group Lesotho"
    lds = [ORG_LD] + ([ld] if ld else [])
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0A2A55">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Capital Group Lesotho">
<meta property="og:title" content="{E(full_title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE["url"]}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VERSION}">
{extra_head}{ld_html}
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/site.js?v={VERSION}" defer></script>
{scripts}
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)
    return path

def page_hero(crumb, label, h1, lede):
    return f'''<section class="page-hero on-dark"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>{crumb}</span></nav>
  <h1>{h1}</h1><p class="lede">{lede}</p>
</div></section>'''

def cta_band(h="Have a project in mind?", p="Tell us what you need. We'll come back with a clear recommendation and a quote, usually within one working day."):
    return f'''<section class="section-tight"><div class="wrap"><div class="cta-band on-dark reveal">
  <div><h2>{h}</h2><p>{p}</p></div>
  <div class="actions"><a class="btn btn-primary" href="/contact/">Request a quote {ARROW}</a><a class="btn btn-line" href="{WA_URL}" rel="noopener">{icon("wa")} WhatsApp us</a></div>
</div></div></section>'''

def partner_marquee():
    items = "".join(f'<li><img src="/assets/brands/{f}" alt="{n}" width="90" height="28" loading="lazy"{" class=\"photo-logo\"" if f.endswith(".jpg") else ""}></li>' for n, f in PARTNERS)
    dup = items.replace('alt="', 'aria-hidden="true" alt="')
    return f'<div class="marquee" aria-label="Technology partners"><ul>{items}{dup.replace("<li>", "<li aria-hidden=\"true\">")}</ul></div>'

# ---------------- HOME ----------------
def home():
    tiles = "".join(f'''<a class="card svc-tile reveal" href="/services/#{s["id"]}">
  <div class="top"><span class="icon">{icon(s["icon"])}</span><span class="unit">{i+1:02d}</span></div>
  <h3>{E(s["title"])}</h3><p>{E(s["summary"])}</p><span class="go">Learn more →</span></a>''' for i, s in enumerate(SERVICES))
    why = "".join(f'<li><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for t, d in WHY)
    featured = [p for p in PROJECTS if p["client"] in ("Lesotho Electricity Company", "Sierra Leone Commercial Bank", "Ghana Judiciary Service")]
    proj = "".join(project_card(p) for p in featured)
    inds = "".join(f'<a class="card reveal" href="/industries/#{d["id"]}" style="flex-direction:row;gap:16px;align-items:flex-start"><span class="icon">{icon(d["icon"])}</span><div><h3 style="font-size:17px;margin-bottom:4px">{E(d["title"])}</h3><p style="font-size:14.5px">{E(d["text"])}</p></div></a>' for d in INDUSTRIES)
    body = f'''
<section class="hero on-dark">
  <div class="hero-media"><img src="/assets/img/datacentre.webp" alt="" width="1060" height="522" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <span class="label">IT infrastructure · Lesotho</span>
        <h1>Infrastructure that keeps your business <em>running.</em></h1>
        <p class="lede">We design, build and support data centres, networks, cloud platforms and end-user IT for government, finance, utilities and growing businesses.</p>
        <div class="hero-actions"><a class="btn btn-primary" href="/contact/">Request a quote {ARROW}</a><a class="btn btn-line" href="/services/">Explore services</a></div>
      </div>
      <aside class="status-panel" aria-label="Service level commitments">
        <header><span>Service levels</span><span class="live">Committed</span></header>
        <dl>
          <div><dt>Emergency response</dt><dd>≤ 1 hr</dd></div>
          <div><dt>Emergency resolution</dt><dd>≤ 4 hrs</dd></div>
          <div><dt>Standard response</dt><dd>1–2 hrs</dd></div>
          <div><dt>Support cover</dt><dd>24/7/365</dd></div>
        </dl>
      </aside>
    </div>
    <div class="hero-stats">
      <div><b>12</b><span>Service lines</span></div>
      <div><b>5</b><span>Countries delivered in</span></div>
      <div><b>3</b><span>Cloud platforms: Azure, AWS, GCP</span></div>
      <div><b>19</b><span>Technology partners</span></div>
    </div>
  </div>
</section>

<section class="section-tight section-white" style="border-top:0"><div class="wrap">{partner_marquee()}</div></section>

<section class="section"><div class="wrap">
  <div class="section-head split"><div class="stack"><span class="label">What we do</span><h2>Twelve disciplines. One accountable partner.</h2></div>
  <p class="lede">Everything your technology needs, from the first floor plan to the next support call, delivered by one team that owns the outcome.</p></div>
  <div class="grid g4 svc-grid">{tiles}</div>
</div></section>

<section class="section on-dark"><div class="wrap split">
  <div class="stack">
    <span class="label">Why Capital Group</span>
    <h2>Enterprise-grade infrastructure for organisations of every size.</h2>
    <p class="lede">We start with your business, not our product list. Every engagement begins with structured analysis of what is slowing you down, then we design around it.</p>
    <p><a class="btn btn-line mt-1" href="/about/">About us {ARROW}</a></p>
  </div>
  <ol class="numbered">{why}</ol>
</div></section>

<section class="section"><div class="wrap">
  <div class="row-between" style="margin-bottom:40px"><div class="stack"><span class="label">Selected projects</span><h2>Delivered where downtime isn't an option.</h2></div><a class="link-arrow" href="/projects/">All projects →</a></div>
  <div class="grid g3">{proj}</div>
</div></section>

<section class="section section-white"><div class="wrap">
  <div class="section-head"><span class="label">Industries</span><h2>Trusted across critical sectors.</h2></div>
  <div class="grid g3">{inds}</div>
</div></section>

{cta_band()}
'''
    return page("/", "Capital Group Lesotho — IT Infrastructure, Cloud & Managed Services",
                "Capital Group Lesotho designs, builds and supports data centres, networks, cloud and managed IT for government, finance, utilities and businesses.",
                "/", body)

def project_card(p, filterable=False):
    attr = f' data-sector="{slug(p["sector"])}"' if filterable else ""
    date = f'<span>{E(p["date"])}</span>' if p["date"] else ""
    return f'''<article class="card project reveal"{attr}><div class="meta"><span class="country">{E(p["country"])}</span>{date}</div>
<h3>{E(p["client"])}</h3><p>{E(p["text"])}</p><span class="tag">{E(p["sector"])}</span></article>'''

# ---------------- SERVICES ----------------
def services():
    toc = "".join(f'<li><a href="#{s["id"]}"><span class="unit">{i+1:02d}</span>{E(s["title"])}</a></li>' for i, s in enumerate(SERVICES))
    blocks = ""
    for i, s in enumerate(SERVICES):
        groups = "".join(f'<div><h4>{E(g)}</h4><ul class="ticks">{"".join(f"<li>{E(x)}</li>" for x in items)}</ul></div>' for g, items in s["groups"])
        blocks += f'''<article class="svc" id="{s["id"]}"><div class="svc-head"><span class="icon">{icon(s["icon"])}</span><div><span class="unit">SERVICE {i+1:02d}</span><h2>{E(s["title"])}</h2><p>{E(s["summary"])}</p></div></div>
<div class="svc-groups">{groups}</div></article>'''
    sla = "".join(f'<tr><td><span class="chip {c}">{E(n)}</span></td><td class="num">{r}</td><td class="num">{res}</td></tr>' for c, n, r, res in SLA)
    delivery = "".join(f'<div class="card reveal"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in DELIVERY)
    body = page_hero("Services", "Services", "A full infrastructure stack, under one provider.",
                     "From the physical data centre floor to multi-cloud and the laptop on your desk. Choose a service for the detail.") + f'''
<section class="section"><div class="wrap svc-layout">
  <aside class="svc-toc" aria-label="Services"><p class="label">On this page</p><ol>{toc}</ol></aside>
  <div>{blocks}</div>
</div></section>
<section class="section section-white" id="sla"><div class="wrap">
  <div class="section-head split"><div class="stack"><span class="label">Service levels</span><h2>Commitments in writing.</h2></div><p class="lede">Response and resolution targets by incident priority, reported to you every month.</p></div>
  <div class="table-wrap reveal"><table><thead><tr><th scope="col">Priority</th><th scope="col">Response</th><th scope="col">Resolution</th></tr></thead><tbody>{sla}</tbody></table></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="label">How we deliver</span><h2>Beyond installation.</h2></div>
  <div class="grid g3">{delivery}</div>
</div></section>
{cta_band()}'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": s["title"], "description": s["summary"], "url": f'{SITE["url"]}/services/#{s["id"]}', "provider": {"@type": "Organization", "name": SITE["legal"]}}}
        for i, s in enumerate(SERVICES)]}
    return page("/services/", "IT Services", "Data centre, cloud, virtualisation, networking, storage, power, CCTV, software, consultancy and managed IT services from Capital Group Lesotho.",
                "/services/", body, ld=ld)

# ---------------- INDUSTRIES ----------------
def industries():
    blocks = ""
    for d in INDUSTRIES:
        projs = "".join(f"<li>{E(p)}</li>" for p in d["projects"])
        blocks += f'''<article class="card reveal" id="{d["id"]}" style="scroll-margin-top:100px"><span class="icon">{icon(d["icon"])}</span>
<h3 class="mt-2">{E(d["title"])}</h3><p>{E(d["text"])}</p>
<p class="unit mt-2" style="margin-bottom:10px">Clients include</p><ul class="ticks">{projs}</ul></article>'''
    body = page_hero("Industries", "Industries", "Trusted across critical sectors.",
                     "Systems that collect national revenue, run courts, keep the lights on and move money. We build for environments where failure is expensive.") + f'''
<section class="section"><div class="wrap"><div class="grid g3">{blocks}</div></div></section>
{cta_band("Working in one of these sectors?", "We've likely solved a version of your problem before. Tell us about it.")}'''
    return page("/industries/", "Industries", "IT infrastructure for government, financial services, energy and utilities, mining, education and SMMEs.", "/industries/", body)

# ---------------- PROJECTS ----------------
def projects():
    sectors = []
    for p in PROJECTS:
        if p["sector"] not in sectors: sectors.append(p["sector"])
    btns = '<button type="button" aria-pressed="true" data-filter="all">All</button>' + "".join(f'<button type="button" aria-pressed="false" data-filter="{slug(s)}">{E(s)}</button>' for s in sectors)
    cards = "".join(project_card(p, True) for p in PROJECTS)
    body = page_hero("Projects", "Projects", "Our track record.",
                     "A selection of infrastructure and virtualisation projects delivered by our team across Lesotho, Ghana, Togo, Sierra Leone and the UK.") + f'''
<section class="section"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter by sector">{btns}</div>
  <p class="muted" id="filter-count" aria-live="polite" style="margin-bottom:18px;font-size:14.5px">{len(PROJECTS)} projects</p>
  <div class="grid g3" id="project-grid">{cards}</div>
</div></section>
{cta_band()}'''
    return page("/projects/", "Projects", "Selected infrastructure, virtualisation and data centre projects delivered for clients in Lesotho, Ghana, Togo, Sierra Leone and the UK.", "/projects/", body)

# ---------------- ABOUT ----------------
def about():
    vals = "".join(f'<div class="value reveal"><span class="unit">{i+1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(VALUES))
    why = "".join(f'<li><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for t, d in WHY)
    logos = "".join(f'<li><img src="/assets/brands/{f}" alt="{n}" width="90" height="30" loading="lazy"{" class=\"photo-logo\"" if f.endswith(".jpg") else ""}></li>' for n, f in PARTNERS)
    body = page_hero("About", "About", "Built so every business gets enterprise-grade IT.",
                     "Capital Group of Companies Lesotho is an IT solutions provider specialising in infrastructure, data centres, cloud, networking, security and managed support.") + f'''
<section class="section"><div class="wrap split">
  <div class="stack">
    <span class="label">Who we are</span>
    <h2>Real outcomes, not one-size-fits-all technology.</h2>
    <p class="lede">We serve small and medium enterprises, public institutions and large corporates, in Lesotho and internationally.</p>
    <p class="muted">Our team has delivered infrastructure, virtualisation and communications projects for government agencies, banks, utilities and private companies across five countries. Every engagement starts with understanding the business, then designing the technology around it.</p>
  </div>
  <figure class="photo reveal" style="margin:0"><img src="/assets/img/datacentre-2.webp" alt="Server racks in a data centre aisle" width="1024" height="504" loading="lazy"><figcaption>Designed in from the floor up</figcaption></figure>
</div></section>

<section class="section section-white"><div class="wrap">
  <div class="grid g2">
    <div class="card reveal" style="background:var(--paper)"><span class="label">Vision</span><p class="mt-1" style="font-size:18px;color:var(--ink)">To be a reliable, competitive partner that helps customers reach their goals through open, honest and dependable technology, leading with integrity and taking on complex challenges.</p></div>
    <div class="card reveal" style="background:var(--paper)"><span class="label">Mission</span><p class="mt-1" style="font-size:18px;color:var(--ink)">To deliver accurate, reliable IT solutions that exceed expectations, in the shortest sensible turnaround, without compromising quality or ethics.</p></div>
  </div>
  <div class="section-head mt-3" style="margin-bottom:32px"><span class="label">Values</span><h2>What we hold ourselves to.</h2></div>
  <div class="grid g3" style="gap:36px 28px">{vals}</div>
</div></section>

<section class="section on-dark"><div class="wrap split" style="align-items:start">
  <div class="stack"><span class="label">Why choose us</span><h2>One provider, the full stack, and the record to prove it.</h2><p class="lede">A young, motivated organisation that keeps investing in new skills to stay current.</p></div>
  <ol class="numbered">{why}</ol>
</div></section>

<section class="section" id="partners"><div class="wrap">
  <div class="section-head split"><div class="stack"><span class="label">Technology partners</span><h2>Backed by the brands you already trust.</h2></div><p class="lede">We supply, integrate and support equipment and software from the industry's leading vendors.</p></div>
  <ul class="logos reveal">{logos}</ul>
</div></section>
{cta_band()}'''
    return page("/about/", "About Us", "About Capital Group of Companies Lesotho: our vision, mission, values, team track record and technology partners.", "/about/", body)

# ---------------- CONTACT ----------------
def contact():
    areas = "".join(f'<label class="choice"><input type="checkbox" name="areas" value="{E(a)}"><span>{E(a)}</span></label>' for a, _ in ENQUIRY_AREAS)
    sugg = json.dumps({a: s for a, s in ENQUIRY_AREAS})
    ts = SITE["turnstile_sitekey"]
    ts_widget = f'<div class="cf-turnstile mt-2" data-sitekey="{E(ts)}"></div>' if ts else ""
    ts_script = '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>' if ts else ""
    sel = lambda name, opts: "".join(f'<option>{E(o)}</option>' for o in opts)
    body = page_hero("Contact", "Contact", "Tell us what's next.",
                     "Three short steps. We'll review your needs and reply with a recommendation and next steps, usually within one working day.") + f'''
<section class="section"><div class="wrap contact-layout">
  <div class="form-card">
    <noscript><p>The enquiry form needs JavaScript. Please <a href="mailto:{SITE["email"]}">email us</a> or <a href="{WA_URL}">message us on WhatsApp</a>.</p></noscript>
    <form id="enquiry" novalidate data-whatsapp="{SITE["whatsapp"]}" data-email="{SITE["email"]}">
      <ol class="steps" aria-label="Progress"><li data-progress="0" aria-current="step">Your needs</li><li data-progress="1">Your details</li><li data-progress="2">Review &amp; send</li></ol>

      <fieldset data-step="0">
        <legend tabindex="-1">What can we help with?</legend>
        <p class="hint">Pick one or more. Not sure? Choose “Not sure yet”.</p>
        <div class="choices">{areas}</div>
        <p class="form-err" id="areas-err" hidden>Choose at least one area to continue.</p>
        <div id="suggest-wrap" class="mt-3" hidden>
          <p style="font-weight:650;margin-bottom:4px">Possible starting points</p>
          <p class="hint" style="margin-bottom:14px">Tick any that fit.</p>
          <div class="choices" id="suggestions"></div>
        </div>
        <div class="field mt-3"><label for="f-goal">What would you like to achieve? <small>(optional)</small></label>
          <textarea id="f-goal" name="goal" maxlength="2000" placeholder="e.g. Our server room overheats and backups are manual. We want a reliable setup for 40 staff."></textarea></div>
      </fieldset>

      <fieldset data-step="1" hidden>
        <legend tabindex="-1">How do we reach you?</legend>
        <p class="hint">Name, phone and email are required. Everything else helps us prepare.</p>
        <div class="fields">
          <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" autocomplete="name" required maxlength="120"></div>
          <div class="field"><label for="f-org">Organisation <small>(optional)</small></label><input id="f-org" name="organisation" autocomplete="organization" maxlength="160"></div>
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required maxlength="200"></div>
          <div class="field"><label for="f-phone">Phone</label>
            <div class="phone-row"><select id="f-country" name="country" aria-label="Country calling code"><option value="LS">Lesotho (+266)</option></select>
            <input id="f-phone" name="phone" type="tel" autocomplete="tel-national" required maxlength="30"></div>
            <span class="help" id="phone-help"></span></div>
          <div class="field"><label for="f-size">People or devices to support</label><select id="f-size" name="size">{sel("size", ["Not sure yet", "1–10", "11–50", "51–200", "201–500", "More than 500"])}</select></div>
          <div class="field"><label for="f-timing">When do you want to start?</label><select id="f-timing" name="timing">{sel("timing", ["Just exploring", "As soon as possible", "Within 1 month", "Within 3 months", "Within 6 months", "Flexible"])}</select></div>
          <div class="field"><label for="f-location">Project location <small>(optional)</small></label><input id="f-location" name="location" maxlength="160" placeholder="e.g. Maseru"></div>
          <div class="field"><label for="f-budget">Budget <small>(optional)</small></label><input id="f-budget" name="budget" maxlength="80"></div>
        </div>
        <div class="hp" aria-hidden="true"><label for="f-website">Website</label><input id="f-website" name="website" tabindex="-1" autocomplete="off"></div>
      </fieldset>

      <fieldset data-step="2" hidden>
        <legend tabindex="-1">Review your enquiry</legend>
        <p class="hint">Check the details, then send. Our team receives it straight away.</p>
        <dl class="review" id="review"></dl>
        <p class="disclaimer">This is a starting point for a consultation, not a quotation. We'll only use your details to respond to this enquiry.</p>
        {ts_widget}
        <p class="form-err" id="send-err" role="alert" hidden></p>
      </fieldset>

      <div class="form-nav">
        <button class="btn btn-line" type="button" id="back" hidden>← Back</button>
        <span></span>
        <button class="btn btn-navy" type="submit" id="next">Continue {ARROW}</button>
      </div>
    </form>
    <div id="result" hidden></div>
  </div>

  <aside class="side">
    <div class="card"><h3>Prefer to talk now?</h3>
      <a class="channel" href="{WA_URL}" rel="noopener"><span class="icon">{icon("wa")}</span><span><b>WhatsApp</b><small>{SITE["whatsapp_display"]}</small></span></a>
      <a class="channel" href="mailto:{SITE["email"]}"><span class="icon">{icon("mail")}</span><span><b>Email</b><small>{SITE["email"]}</small></span></a>
    </div>
    <div class="card" style="background:var(--navy-900);color:#fff;border-color:var(--navy-900)"><span class="label" style="color:var(--teal)">What happens next</span>
      <ol class="numbered mt-1 on-dark" style="background:transparent">
        <li><div><p style="color:rgba(255,255,255,.85)">We review your brief and reply within one working day.</p></div></li>
        <li><div><p style="color:rgba(255,255,255,.85)">A short consultation to understand your setup.</p></div></li>
        <li><div><p style="color:rgba(255,255,255,.85)">A written recommendation and quote.</p></div></li>
      </ol>
    </div>
  </aside>
</div></section>'''
    scripts = f'<script>window.ENQUIRY_SUGGESTIONS={sugg}</script><script src="/assets/js/libphonenumber-min.js" defer></script><script src="/assets/js/enquiry.js?v={VERSION}" defer></script>{ts_script}'
    return page("/contact/", "Contact & Quote Request", "Request a quote from Capital Group Lesotho for data centre, cloud, networking, security or managed IT services. WhatsApp and email also available.",
                "/contact/", body, scripts=scripts)

def notfound():
    body = page_hero("Not found", "404", "That page has moved.", "The site has been reorganised. Try one of these instead.") + f'''
<section class="section"><div class="wrap"><div class="grid g3">{"".join(f'<a class="card" href="{h}"><h3>{t}</h3><span class="go link-arrow">Go →</span></a>' for h, t in [("/", "Home")] + NAV)}</div></div></section>'''
    page("/404.html", "Page not found", "Page not found.", "", body)

VERSION = datetime.date.today().strftime("%Y%m%d")
if __name__ == "__main__":
    paths = [home(), services(), industries(), projects(), about(), contact()]
    notfound()
    today = datetime.date.today().isoformat()
    sm = "".join(f"<url><loc>{SITE['url']}{p}</loc><lastmod>{today}</lastmod></url>" for p in paths)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    print("Built", len(paths) + 1, "pages")
