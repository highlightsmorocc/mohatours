# -*- coding: utf-8 -*-
"""Static site generator for Mohatours (GitHub Pages). Run: python3 build.py"""
import json, os, html, datetime
from content import *

SITE = "https://highlightsmorocc.github.io/mohatours"   # change when a custom domain is added
BASE = "/mohatours/"                                    # becomes "/" with a custom domain
OUT = os.path.join(os.path.dirname(__file__), "site")
TODAY = datetime.date.today().isoformat()
LANGS = ["en", "es"]

PAGES = {
    "home": {"en": "", "es": "es/"},
    "tours": {"en": "tours/", "es": "es/tours/"},
    "about": {"en": "about/", "es": "es/sobre-nosotros/"},
    "faq": {"en": "faq/", "es": "es/preguntas-frecuentes/"},
    "contact": {"en": "contact/", "es": "es/contacto/"},
    "thanks": {"en": "thanks/", "es": "es/gracias/"},
}
for t in TOURS:
    PAGES["tour-" + t["key"]] = {"en": "tours/%s/" % t["slug"]["en"], "es": "es/tours/%s/" % t["slug"]["es"]}

e = html.escape
def url(key, lang): return BASE + PAGES[key][lang]
def abs_url(key, lang): return SITE + "/" + PAGES[key][lang]
def img(name): return BASE + "assets/img/" + name
def wa_link(lang): return "https://wa.me/%s?text=%s" % (WA, e(T[lang]["wa_msg"]).replace(" ", "%20"))

# ---------------------------------------------------------------- icons
I = {
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M10 17h10"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
 "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM7 19v1M17 19v1"/><circle cx="7.5" cy="13.5" r=".5"/><circle cx="16.5" cy="13.5" r=".5"/></svg>',
 "tent": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 20L12 4l9 16zM12 4v16M9 20l3-6 3 6"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
 "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 0 0 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 "logo": '<svg viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E3C27A"/><stop offset="1" stop-color="#9C6B30"/></linearGradient></defs><circle cx="20" cy="20" r="19" fill="none" stroke="url(#lg)" stroke-width="1.5"/><circle cx="25" cy="14" r="4" fill="url(#lg)"/><path d="M5 27c5-6 9-7 15-3s10 3 15-2v6a19 19 0 0 1-30 0z" fill="url(#lg)"/></svg>',
}

# ---------------------------------------------------------------- shared JSON-LD
def agency_ld(lang):
    return {
        "@context": "https://schema.org", "@type": "TravelAgency", "@id": SITE + "/#agency",
        "name": BRAND, "url": SITE + "/", "logo": SITE + "/assets/img/og-image.webp", "image": SITE + "/assets/img/og-image.webp",
        "telephone": "+" + WA, "priceRange": "$$",
        "description": T[lang]["f_about"],
        "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressCountry": "MA"},
        "areaServed": {"@type": "Country", "name": "Morocco"},
        "availableLanguage": ["English", "Spanish", "French", "Arabic"],
        "contactPoint": {"@type": "ContactPoint", "telephone": "+" + WA, "contactType": "reservations", "availableLanguage": ["English", "Spanish"]},
    }

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def faq_ld(lang, faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

# ---------------------------------------------------------------- layout
def head(lang, key, title, desc, ld, og_img="og-image.webp"):
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (l, abs_url(key, l)) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s">' % abs_url(key, "en")
    lds = "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{abs_url(key, lang)}">
{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{abs_url(key, lang)}"><meta property="og:image" content="{SITE}/assets/img/{og_img}">
<meta property="og:locale" content="{'en_US' if lang == 'en' else 'es_ES'}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}/assets/img/{og_img}">
<meta name="theme-color" content="#0E0700">
<link rel="icon" href="{BASE}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{BASE}assets/css/style.css">
{lds}
</head>
<body>
<a class="skip" href="#main">{T[lang]["skip"]}</a>
'''

def header(lang, key, solid=False):
    t = T[lang]
    cur = "tours" if key.startswith("tour-") else key
    items = "".join('<li><a href="%s"%s>%s</a></li>' % (url(k, lang), ' aria-current="page"' if k == cur else "", n) for k, n in t["nav"])
    langs = "".join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (url(key, l), l, l, ' aria-current="true"' if l == lang else "", l.upper()) for l in LANGS)
    return f'''<header class="site-header{' solid' if solid else ''}">
<div class="wrap nav">
<a class="logo" href="{url('home', lang)}" aria-label="{BRAND}">{I['logo']}<span>Moha<b>tours</b></span></a>
<nav aria-label="Main"><ul class="menu" id="menu">{items}</ul></nav>
<div class="nav-right">
<div class="lang" aria-label="Language">{langs}</div>
<a class="btn btn-gold nav-cta" href="{wa_link(lang)}" target="_blank" rel="noopener">{I['wa']}{t['book'].split(' ')[0]}</a>
<button class="burger" aria-controls="menu" aria-expanded="false" aria-label="{t['menu']}">{I['menu']}</button>
</div>
</div>
</header>
'''

def footer(lang):
    t = T[lang]
    pages = "".join('<li><a href="%s">%s</a></li>' % (url(k, lang), n) for k, n in t["nav"])
    tours = "".join('<li><a href="%s">%s</a></li>' % (url("tour-" + x["key"], lang), x["title"][lang]) for x in TOURS[:4])
    year = datetime.date.today().year
    return f'''<footer class="site-footer">
<div class="wrap">
<div class="f-grid">
<div><a class="logo" href="{url('home', lang)}">{I['logo']}<span>Moha<b>tours</b></span></a><p class="mt">{t['f_about']}</p></div>
<div><h3>{t['f_pages']}</h3><ul>{pages}</ul></div>
<div><h3>{t['f_tours']}</h3><ul>{tours}</ul></div>
<div><h3>{t['f_contact']}</h3><ul>
<li><a href="{wa_link(lang)}" target="_blank" rel="noopener">WhatsApp: {WA_DISPLAY}</a></li>
<li><a href="tel:+{WA}">{WA_DISPLAY}</a></li>
<li>{CITY}, Morocco</li></ul>
<a class="btn btn-gold mt" href="{wa_link(lang)}" target="_blank" rel="noopener">{I['wa']}{t['book']}</a></div>
</div>
<div class="f-bottom"><span>© {year} {BRAND}. {t['f_rights']}</span><span><a href="{url('home', 'en')}" hreflang="en">English</a> · <a href="{url('home', 'es')}" hreflang="es">Español</a></span></div>
</div>
</footer>
<a class="wa" href="{wa_link(lang)}" target="_blank" rel="noopener" aria-label="WhatsApp">{I['wa']}</a>
<script src="{BASE}assets/js/main.js" defer></script>
</body>
</html>
'''

def page_hero(lang, title, lead, crumbs, image="hero.webp", alt=""):
    cr = "".join(('<a href="%s">%s</a><span>/</span>' % (u, n)) for n, u in crumbs[:-1]) + crumbs[-1][0]
    return f'''<section class="hero short">
<div class="hero-bg"><img src="{img(image)}" alt="{e(alt)}" width="1920" height="1080" fetchpriority="high"></div>
<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><h1>{e(title)}</h1><p class="lead">{e(lead)}</p></div>
</section>
'''

def tour_card(t, lang, alt_prefix=""):
    tt = T[lang]
    d = t["days"]
    dur = "%d %s" % (d, tt["day"] if d == 1 else tt["days"])
    return f'''<article class="card reveal">
<div class="card-img"><img src="{img(t['img'])}" alt="{e(t['title'][lang])}" width="900" height="1100" loading="lazy"><span class="tag">{t['tag'][lang]}</span></div>
<div class="card-body">
<div class="meta"><span>{I['clock']}{dur}</span><span>{I['pin']}{e(t['route'][lang].split(' · ')[0])}</span></div>
<h3><a class="stretched" href="{url('tour-' + t['key'], lang)}">{e(t['title'][lang])}</a></h3>
<p>{e(t['card'][lang])}</p>
<div class="card-foot"><span>{tt['price_req']}</span><span class="go">{tt['view']} {I['arrow']}</span></div>
</div>
</article>'''

def faq_block(faqs, two=False):
    return '<div class="faq%s">%s</div>' % (" two" if two else "", "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (e(q), e(a)) for q, a in faqs))

def write(key, lang, content):
    path = os.path.join(OUT, PAGES[key][lang], "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# ---------------------------------------------------------------- HOME
HOME = {
 "en": {
  "title": "Mohatours | Private Morocco Desert Tours from Marrakech",
  "desc": "Private Morocco tours from Marrakech: Merzouga and Zagora desert trips, Atlas Mountains and day excursions with local drivers. Book on WhatsApp.",
  "pill": "Private tours · Local drivers", "h1": "Explore the Magic of the Moroccan Sahara",
  "lead": "Private desert trips, Atlas Mountains and day excursions from Marrakech, organised by a local team that knows every road.",
  "f1": "Pickup at your riad or hotel, any day of the year.", "f2": "Nights in Berber camps under the desert stars.",
  "d_eyebrow": "Top destinations",
  "x_h": "Experience a New Adventure in Morocco", "x_p": "We design private trips around you: your dates, your pace, your interests. You travel with an experienced local driver in a comfortable air-conditioned vehicle.",
  "x1": ("Safe travelling", "Licensed vehicles, experienced drivers and 24/7 WhatsApp support during your trip."),
  "x2": ("Fair, clear prices", "A written quote before you book, with everything included spelled out."),
  "x3": ("Comfortable stays", "Hand-picked riads, kasbah hotels and desert camps."),
  "badge": ("Merzouga", "Sunset camel ride in Erg Chebbi"),
  "band_h": "Discover Majestic Dunes, Kasbahs and Berber Culture", "band_p": "From the High Atlas to the Sahara, every route crosses villages, oases and landscapes you will never forget.", "band_b": "See all tours",
  "strip": [("Desert", "Merzouga"), ("Desert", "Zagora"), ("Mountains", "Atlas"), ("Coast", "Essaouira"), ("Nature", "Ouzoud")],
  "t_eyebrow": "Our tours", "t_h": "Find the Best Morocco Tour for You", "t_p": "Multi-day desert routes and day trips from Marrakech. All private, all adaptable.",
  "q_h": "Everything You Need to Know Before Your Trip", "q_p": "Quick answers to the questions travellers ask us most.", "q_b": "All questions",
  "c_h": "Ready for Your Morocco Adventure?", "c_p": "Tell us your dates and how many travellers. We reply on WhatsApp with a private itinerary and price.",
  "alt_hero": "Golden Sahara dunes at sunset near Merzouga, Morocco", "alt_exp": "Travellers walking in the Moroccan desert", "alt_wide": "Berber desert camp at night under the stars", "alt_cta": "Sunset over the dunes of the Moroccan Sahara",
 },
 "es": {
  "title": "Mohatours | Tours privados por el desierto de Marruecos",
  "desc": "Tours privados por Marruecos desde Marrakech: desierto de Merzouga y Zagora, montañas del Atlas y excursiones con conductores locales. Reserva por WhatsApp.",
  "pill": "Tours privados · Conductores locales", "h1": "Descubre la magia del Sáhara marroquí",
  "lead": "Viajes privados al desierto, montañas del Atlas y excursiones de un día desde Marrakech, organizados por un equipo local que conoce cada carretera.",
  "f1": "Recogida en tu riad u hotel, cualquier día del año.", "f2": "Noches en campamentos bereberes bajo las estrellas.",
  "d_eyebrow": "Destinos estrella",
  "x_h": "Vive una nueva aventura en Marruecos", "x_p": "Diseñamos viajes privados a tu medida: tus fechas, tu ritmo, tus intereses. Viajas con un conductor local experimentado en un vehículo cómodo con aire acondicionado.",
  "x1": ("Viaje seguro", "Vehículos con licencia, conductores con experiencia y asistencia por WhatsApp 24/7 durante el viaje."),
  "x2": ("Precios claros y justos", "Presupuesto por escrito antes de reservar, con todo lo incluido detallado."),
  "x3": ("Alojamientos con encanto", "Riads, hoteles kasbah y campamentos en el desierto seleccionados."),
  "badge": ("Merzouga", "Paseo en camello al atardecer en Erg Chebbi"),
  "band_h": "Descubre dunas, kasbahs y la cultura bereber", "band_p": "Del Alto Atlas al Sáhara, cada ruta atraviesa pueblos, oasis y paisajes que nunca olvidarás.", "band_b": "Ver todos los tours",
  "strip": [("Desierto", "Merzouga"), ("Desierto", "Zagora"), ("Montaña", "Atlas"), ("Costa", "Essaouira"), ("Naturaleza", "Ouzoud")],
  "t_eyebrow": "Nuestros tours", "t_h": "Encuentra tu tour ideal por Marruecos", "t_p": "Rutas de varios días por el desierto y excursiones desde Marrakech. Todas privadas y adaptables.",
  "q_h": "Todo lo que necesitas saber antes de viajar", "q_p": "Respuestas rápidas a las preguntas que más nos hacen.", "q_b": "Todas las preguntas",
  "c_h": "¿Listo para tu aventura en Marruecos?", "c_p": "Dinos tus fechas y cuántos viajeros sois. Te respondemos por WhatsApp con un itinerario privado y el precio.",
  "alt_hero": "Dunas doradas del Sáhara al atardecer cerca de Merzouga, Marruecos", "alt_exp": "Viajeros caminando por el desierto de Marruecos", "alt_wide": "Campamento bereber en el desierto de noche bajo las estrellas", "alt_cta": "Atardecer sobre las dunas del Sáhara marroquí",
 },
}

def build_home(lang):
    h, t = HOME[lang], T[lang]
    by = {x["key"]: x for x in TOURS}
    def tile(cls, k, sub):
        x = by[k]
        return f'''<a class="tile {cls} reveal" href="{url('tour-' + k, lang)}"><img src="{img(x['img'])}" alt="{e(x['title'][lang])}" width="900" height="1100" loading="lazy"><div class="tile-body"><div><h3>{e(sub)}</h3><small>{e(x['route'][lang])}</small></div><span class="arrow">{I['arrow']}</span></div></a>'''
    strip_keys = ["merzouga", "zagora", "ourika", "essaouira", "ouzoud"]
    strip = "".join('<a href="%s"><small>%s</small><span>%s</span></a>' % (url("tour-" + k, lang), s[0], s[1]) for k, s in zip(strip_keys, h["strip"]))
    ld = [agency_ld(lang), {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE + "/", "inLanguage": lang},
          faq_ld(lang, FAQ[lang][:4]),
          {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": abs_url("tour-" + x["key"], lang), "name": x["title"][lang]} for i, x in enumerate(TOURS)]}]
    out = head(lang, "home", h["title"], h["desc"], ld) + header(lang, "home") + f'''<main id="main">
<section class="hero">
<div class="hero-bg"><img src="{img('hero.webp')}" alt="{e(h['alt_hero'])}" width="1920" height="1080" fetchpriority="high"></div>
<div class="wrap">
<span class="pill">{h['pill']}</span>
<h1>{h['h1']}</h1>
<p class="lead">{h['lead']}</p>
<div class="hero-actions"><a class="btn btn-gold" href="{url('tours', lang)}">{t['plan']} {I['arrow']}</a><a class="btn btn-ghost" href="{wa_link(lang)}" target="_blank" rel="noopener">{I['wa']}WhatsApp</a></div>
<div class="hero-facts"><div class="fact"><span class="ic">{I['car']}</span>{h['f1']}</div><div class="fact"><span class="ic">{I['tent']}</span>{h['f2']}</div></div>
</div>
</section>

<section class="section">
<div class="wrap">
<span class="eyebrow">{h['d_eyebrow']}</span>
<div class="bento">
{tile('b1', 'merzouga', 'Merzouga')}
{tile('b2', 'ourika', 'Ourika')}
{tile('b3', 'essaouira', 'Essaouira')}
{tile('b4', 'zagora', 'Zagora')}
</div>
</div>
</section>

<section class="section sand">
<div class="wrap split">
<div class="reveal">
<span class="eyebrow">{BRAND}</span>
<h2>{h['x_h']}</h2>
<p class="lead">{h['x_p']}</p>
<ul class="feats">
<li><span class="ic">{I['shield']}</span><div><h3>{h['x1'][0]}</h3><p>{h['x1'][1]}</p></div></li>
<li><span class="ic">{I['star']}</span><div><h3>{h['x2'][0]}</h3><p>{h['x2'][1]}</p></div></li>
<li><span class="ic">{I['tent']}</span><div><h3>{h['x3'][0]}</h3><p>{h['x3'][1]}</p></div></li>
</ul>
</div>
<div class="media reveal"><img src="{img('experience.webp')}" alt="{e(h['alt_exp'])}" width="1200" height="900" loading="lazy"><div class="badge"><strong>{h['badge'][0]}</strong>{h['badge'][1]}</div></div>
</div>
</section>

<section class="section dark">
<div class="wrap band">
<h2>{h['band_h']}</h2>
<div><p>{h['band_p']}</p><a class="btn btn-gold" href="{url('tours', lang)}">{h['band_b']} {I['arrow']}</a></div>
</div>
</section>
<nav class="strip" aria-label="Destinations"><img src="{img('cta.webp')}" alt="" width="1920" height="900" loading="lazy">{strip}</nav>

<section class="section">
<div class="wrap">
<div class="head-c"><span class="eyebrow">{h['t_eyebrow']}</span><h2>{h['t_h']}</h2><p class="lead">{h['t_p']}</p></div>
<div class="cards">{''.join(tour_card(x, lang) for x in TOURS)}</div>
</div>
</section>

<section class="section dark">
<div class="wrap">
<div class="band" style="margin-bottom:2.5rem"><h2>{h['q_h']}</h2><div><p>{h['q_p']}</p><a class="btn btn-ghost" href="{url('faq', lang)}">{h['q_b']} {I['arrow']}</a></div></div>
{faq_block(FAQ[lang][:4], two=True)}
<div class="wide reveal"><img src="{img('camp-night.webp')}" alt="{e(h['alt_wide'])}" width="1600" height="900" loading="lazy"></div>
</div>
</section>

<section class="cta">
<img src="{img('cta.webp')}" alt="{e(h['alt_cta'])}" width="1920" height="900" loading="lazy">
<div class="wrap reveal"><h2>{h['c_h']}</h2><p class="lead">{h['c_p']}</p><a class="btn btn-gold" href="{wa_link(lang)}" target="_blank" rel="noopener">{I['wa']}{t['book']}</a></div>
</section>
</main>
''' + footer(lang)
    write("home", lang, out)

# ---------------------------------------------------------------- TOURS LIST
TL = {
 "en": {"title": "Morocco Tours from Marrakech | Desert & Day Trips – Mohatours", "desc": "All Mohatours private tours: 2 and 3-day Sahara desert trips to Merzouga and Zagora, Fes to Marrakech, and day trips to Ourika, Essaouira and Ouzoud.",
        "h1": "Private Morocco Tours", "lead": "Choose a ready-made route or ask us for a tailor-made trip. Every tour is private, with pickup at your accommodation.",
        "m_h": "Sahara desert tours", "d_h": "Day trips from Marrakech"},
 "es": {"title": "Tours por Marruecos desde Marrakech | Desierto y excursiones", "desc": "Todos los tours privados de Mohatours: viajes de 2 y 3 días al desierto de Merzouga y Zagora, Fez–Marrakech y excursiones a Ourika, Essaouira y Ouzoud.",
        "h1": "Tours privados por Marruecos", "lead": "Elige una ruta o pídenos un viaje a medida. Todos los tours son privados, con recogida en tu alojamiento.",
        "m_h": "Tours por el desierto del Sáhara", "d_h": "Excursiones de un día desde Marrakech"},
}

def build_tours(lang):
    c, t = TL[lang], T[lang]
    cr = [(t["home_crumb"], abs_url("home", lang)), ("Tours", abs_url("tours", lang))]
    ld = [agency_ld(lang), crumbs_ld(cr),
          {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": abs_url("tour-" + x["key"], lang), "name": x["title"][lang]} for i, x in enumerate(TOURS)]}]
    multi = [x for x in TOURS if x["days"] > 1]; day = [x for x in TOURS if x["days"] == 1]
    out = head(lang, "tours", c["title"], c["desc"], ld) + header(lang, "tours") + "<main id=\"main\">" + \
        page_hero(lang, c["h1"], c["lead"], [(t["home_crumb"], url("home", lang)), ("Tours", "")], "hero.webp", HOME[lang]["alt_hero"]) + f'''
<section class="section"><div class="wrap">
<h2>{c['m_h']}</h2><div class="cards mt">{''.join(tour_card(x, lang) for x in multi)}</div>
<h2 style="margin-top:4rem">{c['d_h']}</h2><div class="cards mt">{''.join(tour_card(x, lang) for x in day)}</div>
</div></section>
''' + cta_simple(lang) + "</main>" + footer(lang)
    write("tours", lang, out)

def cta_simple(lang):
    h, t = HOME[lang], T[lang]
    return f'''<section class="cta"><img src="{img('cta.webp')}" alt="{e(h['alt_cta'])}" width="1920" height="900" loading="lazy">
<div class="wrap reveal"><h2>{h['c_h']}</h2><p class="lead">{h['c_p']}</p><a class="btn btn-gold" href="{wa_link(lang)}" target="_blank" rel="noopener">{I['wa']}{t['book']}</a></div></section>'''

# ---------------------------------------------------------------- TOUR DETAIL
TD = {
 "en": {"dur": "Duration", "start": "Start", "type": "Type", "route": "Route", "itin": "Itinerary", "day": "Day", "inc": "Included", "exc": "Not included",
        "faq": "Questions about this tour", "aside_h": "Book this tour", "aside_p": "Send us your dates and number of travellers. We reply with availability and a private price.",
        "aside_l": ["Private tour, flexible dates", "No payment to request a quote", "Reply on WhatsApp in a few hours"], "other": "Other tours you may like",
        "start_v": "Your riad / hotel", "type_v": "Private"},
 "es": {"dur": "Duración", "start": "Salida", "type": "Tipo", "route": "Ruta", "itin": "Itinerario", "day": "Día", "inc": "Incluye", "exc": "No incluye",
        "faq": "Preguntas sobre este tour", "aside_h": "Reserva este tour", "aside_p": "Envíanos tus fechas y el número de viajeros. Te respondemos con disponibilidad y precio privado.",
        "aside_l": ["Tour privado, fechas flexibles", "Sin pago para pedir presupuesto", "Respuesta por WhatsApp en pocas horas"], "other": "Otros tours que te pueden gustar",
        "start_v": "Tu riad / hotel", "type_v": "Privado"},
}

def build_tour(x, lang):
    c, t = TD[lang], T[lang]
    key = "tour-" + x["key"]
    title = x["title"][lang]
    d = x["days"]
    dur = "%d %s" % (d, t["day"] if d == 1 else t["days"])
    seo_title = (title + " | Mohatours")
    desc = x["answer"][lang]
    desc = desc if len(desc) <= 160 else desc[:desc.rfind(" ", 0, 155)].rstrip(",.:;") + "…"
    cr = [(t["home_crumb"], abs_url("home", lang)), ("Tours", abs_url("tours", lang)), (title, abs_url(key, lang))]
    tfaq = [FAQ[lang][0], FAQ[lang][1], FAQ[lang][2], FAQ[lang][4]]
    trip = {"@context": "https://schema.org", "@type": "TouristTrip", "name": title, "description": x["answer"][lang],
            "url": abs_url(key, lang), "image": SITE + "/assets/img/" + x["img"], "inLanguage": lang,
            "touristType": "Private", "provider": {"@id": SITE + "/#agency"},
            "itinerary": {"@type": "ItemList", "numberOfItems": len(x["itin"][lang]),
                          "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "TouristAttraction", "name": s[0], "description": s[1]}} for i, s in enumerate(x["itin"][lang])]},
            "offers": {"@type": "Offer", "availability": "https://schema.org/InStock", "url": abs_url(key, lang), "seller": {"@id": SITE + "/#agency"}}}
    ld = [agency_ld(lang), trip, crumbs_ld(cr), faq_ld(lang, tfaq)]
    inc = INCLUDED[lang] + (INCLUDED_MULTI[lang] if d > 1 else [])
    itin = "".join('<li><span class="n">%s</span><h3>%s %d: %s</h3><p>%s</p></li>' % (str(i + 1).zfill(2), c["day"], i + 1, e(s[0]), e(s[1])) if d > 1
                   else '<li><span class="n">%s</span><h3>%s</h3><p>%s</p></li>' % (str(i + 1).zfill(2), e(s[0]), e(s[1])) for i, s in enumerate(x["itin"][lang]))
    others = [o for o in TOURS if o["key"] != x["key"]][:3]
    wa_tour = "https://wa.me/%s?text=%s" % (WA, (("Hello Mohatours, I am interested in: " if lang == "en" else "Hola Mohatours, me interesa: ") + title).replace(" ", "%20"))
    out = head(lang, key, seo_title, desc, ld, x["img"]) + header(lang, key) + "<main id=\"main\">" + \
        page_hero(lang, title, x["route"][lang], [(t["home_crumb"], url("home", lang)), ("Tours", url("tours", lang)), (title, "")], x["img"], title) + f'''
<section class="section"><div class="wrap tour-layout">
<article class="prose">
<div class="quick">
<div><small>{c['dur']}</small><strong>{dur}</strong></div>
<div><small>{c['start']}</small><strong>{c['start_v']}</strong></div>
<div><small>{c['type']}</small><strong>{c['type_v']}</strong></div>
<div><small>{T[lang]['price_req'].split(' ')[0]}</small><strong>{T[lang]['price_req'].split(' ', 1)[1].capitalize()}</strong></div>
</div>
<p class="answer">{e(x['answer'][lang])}</p>
<h2>{c['itin']}</h2>
<ol class="timeline">{itin}</ol>
<div class="incl"><div><h2>{c['inc']}</h2><ul>{''.join('<li>%s</li>' % e(i) for i in inc)}</ul></div>
<div class="no"><h2>{c['exc']}</h2><ul>{''.join('<li>%s</li>' % e(i) for i in EXCLUDED[lang])}</ul></div></div>
<h2>{c['faq']}</h2>
{faq_block(tfaq)}
</article>
<aside class="aside" aria-label="{c['aside_h']}">
<h2>{c['aside_h']}</h2><p>{c['aside_p']}</p>
<ul>{''.join('<li>%s</li>' % i for i in c['aside_l'])}</ul>
<a class="btn btn-gold" href="{wa_tour}" target="_blank" rel="noopener">{I['wa']}{t['book']}</a>
<a class="btn btn-ghost" href="{url('contact', lang)}">{t['plan']}</a>
</aside>
</div></section>
<section class="section sand"><div class="wrap"><h2>{c['other']}</h2><div class="cards mt">{''.join(tour_card(o, lang) for o in others)}</div></div></section>
</main>''' + footer(lang)
    write(key, lang, out)

# ---------------------------------------------------------------- ABOUT
AB = {
 "en": {"title": "About Mohatours | Local Morocco Tour Agency in Marrakech", "desc": "Mohatours is a local travel team based in Marrakech organising private desert tours, Atlas trips and day excursions across Morocco.",
        "h1": "About Mohatours", "lead": "A local team from Marrakech sharing the Morocco we grew up in.",
        "h2": "Begin a New Experience Exploring Morocco", "p1": "Mohatours was born in Marrakech with a simple idea: show travellers the real Morocco, from the souks of the medina to the silence of the Sahara, with the care of a local host.",
        "p2": "We organise private tours only. That means your own vehicle and driver, flexible timings and an itinerary that adapts to you, whether it is your first trip to Morocco or your fifth.",
        "s": [("100%", "Private tours"), ("6+", "Ready-made routes"), ("24/7", "WhatsApp support"), ("EN · ES", "Languages")],
        "why": "Why travel with us", "alt": "Kasbah and palm grove in southern Morocco"},
 "es": {"title": "Sobre Mohatours | Agencia local de tours en Marrakech", "desc": "Mohatours es un equipo local de Marrakech que organiza tours privados al desierto, excursiones al Atlas y viajes por todo Marruecos.",
        "h1": "Sobre Mohatours", "lead": "Un equipo local de Marrakech que comparte el Marruecos en el que crecimos.",
        "h2": "Empieza una nueva experiencia descubriendo Marruecos", "p1": "Mohatours nació en Marrakech con una idea sencilla: mostrar a los viajeros el Marruecos auténtico, de los zocos de la medina al silencio del Sáhara, con el cuidado de un anfitrión local.",
        "p2": "Solo organizamos tours privados: tu propio vehículo y conductor, horarios flexibles y un itinerario que se adapta a ti, sea tu primer viaje a Marruecos o el quinto.",
        "s": [("100%", "Tours privados"), ("6+", "Rutas listas"), ("24/7", "Asistencia por WhatsApp"), ("ES · EN", "Idiomas")],
        "why": "Por qué viajar con nosotros", "alt": "Kasbah y palmeral en el sur de Marruecos"},
}

def build_about(lang):
    c, t, h = AB[lang], T[lang], HOME[lang]
    cr = [(t["home_crumb"], abs_url("home", lang)), (c["h1"], abs_url("about", lang))]
    ld = [agency_ld(lang), crumbs_ld(cr), {"@context": "https://schema.org", "@type": "AboutPage", "name": c["h1"], "url": abs_url("about", lang), "about": {"@id": SITE + "/#agency"}}]
    stats = "".join('<div class="stat"><strong>%s</strong><span>%s</span></div>' % s for s in c["s"])
    out = head(lang, "about", c["title"], c["desc"], ld) + header(lang, "about") + "<main id=\"main\">" + \
        page_hero(lang, c["h1"], c["lead"], [(t["home_crumb"], url("home", lang)), (c["h1"], "")], "about.webp", c["alt"]) + f'''
<section class="section"><div class="wrap split">
<div class="reveal"><span class="eyebrow">{BRAND}</span><h2>{c['h2']}</h2><p class="lead">{c['p1']}</p><p>{c['p2']}</p>
<div class="hero-actions mt"><a class="btn btn-dark" href="{url('tours', lang)}">Tours {I['arrow']}</a><a class="btn btn-line" href="{url('contact', lang)}">{t['plan']}</a></div></div>
<div class="media reveal"><img src="{img('about.webp')}" alt="{e(c['alt'])}" width="1200" height="900" loading="lazy"></div>
</div></section>
<section class="section dark"><div class="wrap"><h2>{c['why']}</h2><div class="stats">{stats}</div></div></section>
<section class="section sand"><div class="wrap split rev">
<div class="reveal"><h2>{h['x_h']}</h2><p class="lead">{h['x_p']}</p>
<ul class="feats">
<li><span class="ic">{I['shield']}</span><div><h3>{h['x1'][0]}</h3><p>{h['x1'][1]}</p></div></li>
<li><span class="ic">{I['star']}</span><div><h3>{h['x2'][0]}</h3><p>{h['x2'][1]}</p></div></li>
<li><span class="ic">{I['tent']}</span><div><h3>{h['x3'][0]}</h3><p>{h['x3'][1]}</p></div></li>
</ul></div>
<div class="media reveal"><img src="{img('experience.webp')}" alt="{e(h['alt_exp'])}" width="1200" height="900" loading="lazy"></div>
</div></section>
''' + cta_simple(lang) + "</main>" + footer(lang)
    write("about", lang, out)

# ---------------------------------------------------------------- FAQ PAGE
FQ = {
 "en": {"title": "Morocco Desert Tour FAQ | Prices, Season, Booking – Mohatours", "desc": "Answers about Mohatours private tours: prices, pickup, best season for the Sahara, custom itineraries and how to book on WhatsApp.",
        "h1": "Frequently Asked Questions", "lead": "Everything you need to know before booking your Morocco tour."},
 "es": {"title": "Preguntas frecuentes sobre tours al desierto de Marruecos", "desc": "Respuestas sobre los tours privados de Mohatours: precios, recogida, mejor época para el Sáhara, itinerarios a medida y cómo reservar por WhatsApp.",
        "h1": "Preguntas frecuentes", "lead": "Todo lo que necesitas saber antes de reservar tu tour por Marruecos."},
}

def build_faq(lang):
    c, t = FQ[lang], T[lang]
    cr = [(t["home_crumb"], abs_url("home", lang)), (c["h1"], abs_url("faq", lang))]
    ld = [agency_ld(lang), crumbs_ld(cr), faq_ld(lang, FAQ[lang])]
    out = head(lang, "faq", c["title"], c["desc"], ld) + header(lang, "faq") + "<main id=\"main\">" + \
        page_hero(lang, c["h1"], c["lead"], [(t["home_crumb"], url("home", lang)), (c["h1"], "")], "camp-night.webp", HOME[lang]["alt_wide"]) + f'''
<section class="section"><div class="wrap" style="max-width:860px">{faq_block(FAQ[lang])}</div></section>
''' + cta_simple(lang) + "</main>" + footer(lang)
    write("faq", lang, out)

# ---------------------------------------------------------------- CONTACT
CT = {
 "en": {"title": "Contact Mohatours | Book a Private Morocco Tour", "desc": "Contact Mohatours on WhatsApp to book a private desert tour or day trip from Marrakech. Send your dates and get a quote in a few hours.",
        "h1": "Contact & Booking", "lead": "Tell us about your trip. We answer on WhatsApp, usually within a few hours.",
        "f_h": "Request your private tour", "name": "Full name", "dates": "Travel date", "people": "Travellers", "tour": "Tour", "custom": "Tailor-made trip", "msg": "Message",
        "send": "Send via WhatsApp", "intro": "Hello Mohatours, new booking request:", "wa": "WhatsApp", "wa_s": "Fastest reply", "call": "Phone", "loc": "Based in", "nat": "Nationality"},
 "es": {"title": "Contacto Mohatours | Reserva tu tour privado por Marruecos", "desc": "Contacta con Mohatours por WhatsApp para reservar un tour privado al desierto o una excursión desde Marrakech. Envía tus fechas y recibe presupuesto.",
        "h1": "Contacto y reservas", "lead": "Cuéntanos tu viaje. Respondemos por WhatsApp, normalmente en pocas horas.",
        "f_h": "Solicita tu tour privado", "name": "Nombre completo", "dates": "Fecha del viaje", "people": "Viajeros", "tour": "Tour", "custom": "Viaje a medida", "msg": "Mensaje",
        "send": "Enviar por WhatsApp", "intro": "Hola Mohatours, nueva solicitud de reserva:", "wa": "WhatsApp", "wa_s": "Respuesta más rápida", "call": "Teléfono", "loc": "Estamos en", "nat": "Nacionalidad"},
}

def build_contact(lang):
    c, t = CT[lang], T[lang]
    cr = [(t["home_crumb"], abs_url("home", lang)), (c["h1"], abs_url("contact", lang))]
    ld = [agency_ld(lang), crumbs_ld(cr), {"@context": "https://schema.org", "@type": "ContactPage", "name": c["h1"], "url": abs_url("contact", lang), "about": {"@id": SITE + "/#agency"}}]
    opts = "".join('<option>%s</option>' % e(x["title"][lang]) for x in TOURS) + '<option>%s</option>' % c["custom"]
    out = head(lang, "contact", c["title"], c["desc"], ld) + header(lang, "contact") + "<main id=\"main\">" + \
        page_hero(lang, c["h1"], c["lead"], [(t["home_crumb"], url("home", lang)), (c["h1"], "")], "hero.webp", HOME[lang]["alt_hero"]) + f'''
<section class="section sand"><div class="wrap split">
<div class="reveal">
<h2>{c['f_h']}</h2>
<div class="contact-cards mt">
<a href="{wa_link(lang)}" target="_blank" rel="noopener"><span class="ic">{I['wa']}</span><span><strong>{c['wa']}: {WA_DISPLAY}</strong><small>{c['wa_s']}</small></span></a>
<a href="tel:+{WA}"><span class="ic">{I['user']}</span><span><strong>{c['call']}</strong><small>{WA_DISPLAY}</small></span></a>
<div><span class="ic">{I['pin']}</span><span><strong>{c['loc']}</strong><small>{CITY}, Morocco</small></span></div>
</div>
</div>
<form class="form reveal" data-wa="{WA}" data-intro="{e(c['intro'])}" data-thanks="{url('thanks', lang)}">
<div class="row"><label>{c['name']}<input data-label="{c['name']}" name="name" required autocomplete="name"></label>
<label>{c['nat']}<input data-label="{c['nat']}" name="country" autocomplete="country-name"></label></div>
<div class="row"><label>{c['dates']}<input data-label="{c['dates']}" type="date" name="date" required></label>
<label>{c['people']}<input data-label="{c['people']}" type="number" min="1" max="30" value="2" name="people" required></label></div>
<label>{c['tour']}<select data-label="{c['tour']}" name="tour">{opts}</select></label>
<label>{c['msg']}<textarea data-label="{c['msg']}" name="message"></textarea></label>
<label class="hp" aria-hidden="true">Website<input tabindex="-1" autocomplete="off" name="website"></label>
<button class="btn btn-gold" type="submit">{I['wa']}{c['send']}</button>
</form>
</div></section>
</main>''' + footer(lang)
    write("contact", lang, out)

# ---------------------------------------------------------------- THANKS + 404
def build_thanks(lang):
    t = T[lang]
    h1 = "Thank you!" if lang == "en" else "¡Gracias!"
    lead = "Your message is ready in WhatsApp. Press send and we will reply soon." if lang == "en" else "Tu mensaje está listo en WhatsApp. Pulsa enviar y te responderemos pronto."
    out = head(lang, "thanks", h1 + " | Mohatours", lead, [agency_ld(lang)]).replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"') + \
        header(lang, "thanks") + "<main id=\"main\">" + page_hero(lang, h1, lead, [(t["home_crumb"], url("home", lang)), (h1, "")]) + \
        f'<section class="section center"><a class="btn btn-dark" href="{url("tours", lang)}">Tours {I["arrow"]}</a></section></main>' + footer(lang)
    write("thanks", lang, out)

def build_404():
    lang = "en"; t = T[lang]
    out = head(lang, "home", "Page not found | Mohatours", "This page does not exist.", []).replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="x-canonical"') + header(lang, "home") + \
        f'''<main id="main"><section class="hero short"><div class="hero-bg"><img src="{img('camp-night.webp')}" alt="" width="1600" height="900"></div>
<div class="wrap"><h1>404 – Lost in the dunes</h1><p class="lead">This page does not exist. / Esta página no existe.</p>
<div class="hero-actions"><a class="btn btn-gold" href="{url('home','en')}">Home {I['arrow']}</a><a class="btn btn-ghost" href="{url('home','es')}">Inicio</a></div></div></section></main>''' + footer(lang)
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f: f.write(out)

# ---------------------------------------------------------------- sitemap / robots / llms
def build_meta():
    urls = []
    for key in PAGES:
        if key == "thanks": continue
        alts = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, abs_url(key, l)) for l in LANGS) + \
               '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % abs_url(key, "en")
        for l in LANGS:
            pr = "1.0" if key == "home" else ("0.9" if key.startswith("tour") else "0.7")
            urls.append("<url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority>%s</url>" % (abs_url(key, l), TODAY, pr, alts))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Google-Extended", "ClaudeBot", "Claude-SearchBot", "Applebot-Extended", "Bingbot", "Googlebot"]
    rb = "User-agent: *\nAllow: /\n\n" + "".join("User-agent: %s\nAllow: /\n\n" % b for b in bots) + "Sitemap: %s/sitemap.xml\n" % SITE
    open(os.path.join(OUT, "robots.txt"), "w").write(rb)
    ll = ["# Mohatours", "", "> Mohatours is a local travel agency based in Marrakech, Morocco, offering private Sahara desert tours (Merzouga, Zagora), a Fes to Marrakech desert route and day trips to the Ourika Valley, Essaouira and the Ouzoud waterfalls. All tours are private with pickup at the traveller's riad or hotel. Bookings via WhatsApp %s. Languages: English and Spanish." % WA_DISPLAY, "",
          "## Key pages (English)", "- [Home](%s)" % abs_url("home", "en"), "- [All tours](%s)" % abs_url("tours", "en")]
    ll += ["- [%s](%s): %s" % (x["title"]["en"], abs_url("tour-" + x["key"], "en"), x["card"]["en"]) for x in TOURS]
    ll += ["- [About](%s)" % abs_url("about", "en"), "- [FAQ](%s)" % abs_url("faq", "en"), "- [Contact](%s)" % abs_url("contact", "en"), "",
           "## Páginas clave (Español)", "- [Inicio](%s)" % abs_url("home", "es"), "- [Tours](%s)" % abs_url("tours", "es")]
    ll += ["- [%s](%s): %s" % (x["title"]["es"], abs_url("tour-" + x["key"], "es"), x["card"]["es"]) for x in TOURS]
    ll += ["- [Preguntas frecuentes](%s)" % abs_url("faq", "es"), "- [Contacto](%s)" % abs_url("contact", "es"), ""]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(ll))
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    fav = I["logo"].replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"').replace('fill="none" stroke', 'fill="#0E0700" stroke')
    open(os.path.join(OUT, "assets/img/favicon.svg"), "w").write(fav)

if __name__ == "__main__":
    for l in LANGS:
        build_home(l); build_tours(l); build_about(l); build_faq(l); build_contact(l); build_thanks(l)
        for x in TOURS: build_tour(x, l)
    build_404(); build_meta()
    print("built", sum(len(f) for _, _, f in os.walk(OUT)), "files")
