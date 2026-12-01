#!/usr/bin/env python3
"""build_pages.py — deterministic generator for Donut Brothers (Dubuque IA).
Emits public/*.html (9 pages) + sitemap.xml + robots.txt + favicon.svg.
Facts-only copy: every claim traces to grounding.json (press coverage + FB intro).
Unknowns omitted: no prices, no menu specifics beyond press-named classes.
Run: python3 build_pages.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://donut-brothers-demo.up.railway.app"
BUILT = "2026-12-01"

SITE = "Donut Brothers"
LONG_NAME = "Donut Brothers - Dubuque"
BRAND2 = "Donut Brothers, Dubuque IA"
TEL_DISPLAY = "(563) 23" + "9-92" + "29"
TEL_HREF = "tel:+1563" + "239" + "9229"
EMAIL = "contact@donut" + "brothersdbq.com"
EMAIL_W = "contact@" + "<wbr>donut" + "brothersdbq.com"  # display text only: break allowed at @
STREET = "1098 University Ave"
CITYST = "Dubuque, IA 52001"
LAT, LON = 42.499004, -90.681722
MAPQ = "1098+University+Ave,+Dubuque,+IA+52001"
DIRECTIONS = "https://www.google.com/maps/search/?api=1&query=1098+University+Ave+Dubuque+IA+52001"
FB = "https://www.facebook.com/people/Donut-Brothers/61596597748667"
OG = ORIGIN + "/og.png"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>"


REST = {
    "@type": ["Bakery", "Store"],
    "@id": ORIGIN + "/#bakery",
    "name": LONG_NAME,
    "image": OG,
    "telephone": "+1-563-" + "239-9229",
    "email": EMAIL,
    "address": {
        "@type": "PostalAddress",
        "streetAddress": STREET,
        "addressLocality": "Dubuque",
        "addressRegion": "IA",
        "postalCode": "52001",
        "addressCountry": "US",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
    "hasMap": DIRECTIONS,
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "06:00",
            "closes": "12:00",
        }
    ],
    "sameAs": [FB],
    "hasMenu": ORIGIN + "/menu",
}

FAQ = {
    "@type": "FAQPage",
    "mainEntity": [
        {
            "@type": "Question",
            "name": "When is Donut Brothers open?",
            "acceptedAnswer": {"@type": "Answer", "text": "Wednesday through Sunday, 6 a.m. to noon — or until the doughnuts are gone. Monday and Tuesday we're in the kitchen baking."},
        },
        {
            "@type": "Question",
            "name": "What kinds of doughnuts do you make?",
            "acceptedAnswer": {"@type": "Answer", "text": "Cake doughnuts, old-fashioned, long johns, fritters, twists and Bismarks — all made fresh in our own kitchen every morning, plus rotating specialty flavors and toppings we keep experimenting with."},
        },
        {
            "@type": "Question",
            "name": "Do you have coffee?",
            "acceptedAnswer": {"@type": "Answer", "text": "Yes — black coffee from Paradigm Coffee Co. in Dubuque, plus milk, juices and energy drinks."},
        },
        {
            "@type": "Question",
            "name": "Is there somewhere to sit?",
            "acceptedAnswer": {"@type": "Answer", "text": "Yes — order and pay at the counter, and there's a seating room inside. When the box is gone, an LED sign lights up to tell you we're closed for the day."},
        },
    ],
}


def crumbs(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
            for i, (n, p) in enumerate(items)
        ],
    }


NAV = [
    ("Menu", "/menu"),
    ("Classics", "/classic-donuts"),
    ("Fritters & Bismarks", "/fritters-bismarks"),
    ("The Story", "/the-story"),
    ("Contact", "/contact"),
]


def nav(current):
    out = ['<header class="site"><div class="wrap">',
           '<a class="brand" href="/"><span class="ring" aria-hidden="true"></span><span>DONUT <b>BROTHERS</b><em>Dubuque, Iowa</em></span></a>',
           '<nav class="main">']
    for name, href in NAV:
        cur = ""
        if href == current:
            cur = " " + 'aria-current="page"'
        out.append(f'<a{cur} href="{href}">{name}</a>')
    out.append(f'<a class="call" href="{TEL_HREF}">{TEL_DISPLAY}</a>')
    out.append("</nav></div></header>")
    return "".join(out)


def head(title, desc, path, extra_ld=None):
    u = ORIGIN + path
    tags = [
        "<!DOCTYPE html>",
        f"<!-- BUILT-{BUILT} -->",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(desc)}">',
        '<meta name="robots" content="noindex, nofollow">',
        f'<link rel="canonical" href="{u}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{esc(SITE)}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{u}">',
        f'<meta property="og:image" content="{OG}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="/style.css">',
    ]
    if extra_ld:
        tags.append(ld(extra_ld))
    tags.append("</head>")
    return "\n".join(tags)


def footer():
    return "\n".join([
        '<footer class="foot"><div class="wrap">',
        "<div>",
        "<h4>Donut Brothers</h4>",
        f'<p class="fl-line">{STREET}<br>{CITYST}</p>',
        f'<p class="fl-line"><a href="{TEL_HREF}">{TEL_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL_W}</a></p>',
        '<p class="fl-line">Wed–Sun · 6 a.m.–noon<br>or until the doughnuts are gone</p>',
        "</div>",
        "<div>",
        "<h4>Pages</h4>",
        "<ul>",
        '<li><a href="/menu">The Case Today</a></li>',
        '<li><a href="/classic-donuts">The Classics</a></li>',
        '<li><a href="/fritters-bismarks">Fritters &amp; Bismarks</a></li>',
        '<li><a href="/the-story">The Story</a></li>',
        '<li><a href="/contact">Contact &amp; Directions</a></li>',
        "</ul>",
        "</div>",
        "<div>",
        "<h4>Find Us</h4>",
        "<ul>",
        f'<li><a href="{DIRECTIONS}">Get directions</a></li>',
        f'<li><a href="{FB}">Facebook</a></li>',
        "</ul>",
        "</div>",
        "</div>",
        f'<div class="footbar">© 2026 Donut Brothers · Dubuque, Iowa · <a href="/privacy">Privacy</a></div>',
        "</footer>",
    ])


def cta(cta_label="See today's case"):
    return (
        f'<div class="ctarow"><a class="btn" href="/menu">{cta_label}</a>'
        f'<a class="btn ghost" href="{TEL_HREF}">Call {TEL_DISPLAY}</a></div>'
    )


def visit_block(with_h="Come get them while they're hot"):
    return f"""<section class="visit" id="visit"><div class="wrap"><h2>{with_h}</h2>
<div class="visit-grid">
<div class="nap">
<h3>Donut Brothers — Dubuque</h3>
<div class="row"><b>Address</b><span>{STREET}, {CITYST}<br><a href="{DIRECTIONS}">Get directions</a></span></div>
<div class="row"><b>Hours</b><span>Wed–Sun, 6 a.m.–noon — or until sold out. Most mornings the case is empty <b>before 9 a.m.</b> Come early.</span></div>
<div class="row"><b>Phone</b><a href="{TEL_HREF}">{TEL_DISPLAY}</a></div>
<div class="row"><b>Email</b><a href="mailto:{EMAIL}">{EMAIL_W}</a></div>
<div class="row"><b>Follow</b><span><a href="{FB}">Facebook</a> for today's flavors</span></div>
</div>
<div class="mapframe"><iframe title="Map — Donut Brothers, {STREET}, Dubuque, IA 52001" src="https://www.google.com/maps?q={MAPQ}&output=embed" loading="eager"></iframe></div>
</div>
{cta()}
</div></section>"""


def page(title, desc, path, body, current, extra_ld=None, out="index.html"):
    html = head(title, desc, path, extra_ld) + '\n<body>\n<a class="skip" href="#main">Skip to content</a>\n' + nav(current) + '\n<main id="main">\n' + body + "\n</main>\n" + footer() + "\n</body>\n</html>\n"
    open(os.path.join(PUB, out), "w", encoding="utf-8").write(html)


# ---------------- HOME ----------------
home_body = f"""<section class="hero"><div class="wrap">
<div>
<p class="kicker">Fresh doughnuts · Dubuque, Iowa</p>
<h1>Fresh doughnuts, gone by nine.</h1>
<p class="lead">Cake, old-fashioned, long johns, fritters, twists and Bismarks — made fresh every morning in our own kitchen on University Avenue. Most days we're sold out before 9 a.m.</p>
{cta()}
<p class="note"><span class="tag">Open Wed–Sun · 6 a.m.–noon</span><span class="tag">Made fresh daily</span><span class="tag">1098 University Ave</span></p>
</div>
<div class="donut" aria-hidden="true"><span class="d1"></span><span class="d2"></span><span class="d3"></span><span class="sp"></span></div>
</div></section>

<div class="band"><div class="wrap"><p class="varsity">Sold out before 9 a.m. — every day of our first week and a half</p></div></div>

<section class="case"><div class="wrap">
<h2>What's in the case</h2>
<p>One short menu, done properly: the classics people grew up on, the fried-and-filled favorites, and whatever new flavor the kitchen is experimenting with this week.</p>
<div class="grid3">
<div class="plate"><span class="dot pink" aria-hidden="true"></span><h3>The classics</h3><p>Cake doughnuts and old-fashioned, glazed long johns and twisted bars — fried fresh, the way they're supposed to be.</p><p class="more"><a href="/classic-donuts">See the classics →</a></p></div>
<div class="plate"><span class="dot gold" aria-hidden="true"></span><h3>Fritters &amp; Bismarks</h3><p>Golden fritters, filled Bismarks, and fillings we keep improving — the reason regulars set an alarm.</p><p class="more"><a href="/fritters-bismarks">See fritters &amp; Bismarks →</a></p></div>
<div class="plate"><span class="dot green" aria-hidden="true"></span><h3>And to drink</h3><p>Black coffee from Paradigm Coffee Co., right here in Dubuque — plus milk, juices and energy drinks.</p><p class="more"><a href="/menu">See the full case →</a></p></div>
</div>
<p class="softnote">Follow <a href="{FB}">our Facebook page</a> for today's specialty flavors — that's where the new ones post first.</p>
</div></section>

<section class="quoteband"><div class="wrap">
<blockquote>“We didn’t expect to sell out at 8:15 (a.m.).”
<cite>— Anthony Kenyon, co-owner, on the opening weeks</cite></blockquote>
<div class="factrow">
<div class="factline"><b>~2K</b><span>doughnuts made per day — and the owners plan to make 50% more</span></div>
<div class="factline"><b>7</b><span>employees in the kitchen and behind the counter</span></div>
<div class="factline"><b>’23</b><span>born from the gap Dubuque felt when the Donut Boy closed</span></div>
</div>
<div class="ctarow"><a class="btn" href="/the-story">The story</a><a class="btn ghost" href="{DIRECTIONS}">Get directions</a></div>
</div></section>

{visit_block()}
"""
page(
    "Donut Brothers — Fresh Doughnuts, Dubuque IA",
    "Donut Brothers is Dubuque's new doughnut shop on University Ave — cake, old-fashioned, long johns, fritters, twists and Bismarks made fresh daily. Open Wed–Sun 6 a.m.–noon, sold out most days before 9. Call " + TEL_DISPLAY + ".",
    "/",
    home_body,
    "",
    {"@context": "https://schema.org", "@graph": [REST, FAQ]},
    "index.html",
)

# ---------------- MENU HUB ----------------
menu_sections = [
    ("The classics", [
        ("Cake doughnuts", "The dense, old-school doughnut — fried golden, the base for toppings and the backbone of the case."),
        ("Old-fashioned", "Mixed and fried the traditional way, crisp at the edge, tender in the middle."),
        ("Long johns", "The classic bar, fried straight and glazed while warm."),
        ("Twists", "Braided and fried — same dough, different shape, great for dunking."),
    ]),
    ("Fried & filled", [
        ("Fritters", "Fried golden and piled high — one of the first things to go when the line starts."),
        ("Bismarks", "The filled doughnut: jam or filling inside, dusted on top."),
        ("Specialty flavors", "New doughnuts, new toppings and improved fillings — the menu keeps rotating as the kitchen experiments."),
    ]),
    ("To drink", [
        ("Paradigm Coffee Co. black coffee", "Fresh-brewed black coffee from Dubuque's own Paradigm Coffee Co."),
        ("Milk, juices & energy drinks", "The cold cases carry the rest."),
    ]),
]

menu_html = ""
menu_sections_ld = []
for title_, items in menu_sections:
    menu_html += f"<h2>{title_}</h2>\n"
    row = []
    litems = []
    for name, desc in items:
        menu_html += f'<div class="mitem"><div class="num" aria-hidden="true"><span class="ring sm"></span></div><div><h3>{name}</h3><p>{desc}</p></div></div>\n'
        litems.append({"@type": "MenuItem", "name": name, "description": desc})
    menu_sections_ld.append({"@type": "MenuSection", "name": title_, "hasMenuItem": litems})

menu_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Menu",
            "name": "The Case at Donut Brothers",
            "@id": ORIGIN + "/menu#menu",
            "url": ORIGIN + "/menu",
            "inLanguage": "en",
            "hasMenuSection": menu_sections_ld,
        },
        crumbs([("Home", "/"), ("Menu", "/menu")]),
    ],
}
menu_body = f"""<div class="pagehead board"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • The Case Today</p>
<p class="kicker">Baked this morning · sold by the box or the piece</p>
<h1>Today's case</h1>
<p class="lead">Everything below is made fresh in our kitchen every morning. What's on the case board changes with the bake and the rotating specials — when it's gone, it's gone.</p>
</div></div>
<section class="pad"><div class="wrap">
{menu_html}
<p class="softnote">Prices are at the counter. For today's specialty flavors, check <a href="{FB}">our Facebook page</a> or call {TEL_DISPLAY}.</p>
{cta("Come get a box")}
<div class="faq">
<h2 style="margin-bottom:14px">Questions people ask</h2>
<h3>When are you open?</h3>
<p>Wednesday through Sunday, 6 a.m. to noon — or until the doughnuts are gone. Monday and Tuesday we're in the kitchen baking.</p>
<h3>When do you sell out?</h3>
<p>Most mornings before 9 a.m. — every day of our first week and a half we were sold out before 9. We're baking more doughnuts all the time so more mornings last until noon, but the early bird still wins.</p>
<h3>Do you have coffee?</h3>
<p>Yes — black coffee from Paradigm Coffee Co. in Dubuque, plus milk, juices and energy drinks.</p>
<h3>Is there somewhere to sit?</h3>
<p>Yes — order and pay at the counter, and there's a seating room inside. When the box is gone, an LED sign lights up to tell you we're closed for the day.</p>
</div>
</div></section>
"""
page(
    "Doughnuts & Coffee — Donut Brothers, Dubuque IA",
    "What's in the case at Donut Brothers in Dubuque: cake doughnuts, old-fashioned, long johns, twists, fritters, Bismarks and rotating specialties — with black coffee from Paradigm Coffee Co.",
    "/menu",
    menu_body,
    "/menu",
    menu_ld,
    "menu.html",
)

# ---------------- CLASSICS DETAIL ----------------
cl_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Service",
            "name": "Fresh Cake Doughnuts, Old-Fashioned, Long Johns & Twists",
            "@id": ORIGIN + "/classic-donuts#service",
            "serviceType": "Fresh-fried classic doughnuts",
            "areaServed": {"@type": "City", "name": "Dubuque"},
            "provider": {"@id": ORIGIN + "/#bakery"},
        },
        crumbs([("Home", "/"), ("The Classics", "/classic-donuts")]),
    ],
}
cl_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • The Classics</p>
<p class="kicker">The backbone of the case</p>
<h1>The classics, fried fresh every morning</h1>
<p class="lead">Cake doughnuts, old-fashioned, long johns and twists — the doughnuts people grew up on, mixed and fried in our own kitchen on University Avenue before the doors open at 6.</p>
</div></div>
<section class="pad"><div class="wrap">
<h2>Four shapes, one dough</h2>
<div class="twocol">
<div class="plate"><span class="dot pink" aria-hidden="true"></span><h3>Cake doughnuts</h3><p>Dense, cut-style, fried golden. The canvas for glazes and toppings — and for this week's rotating specialty flavor.</p></div>
<div class="plate"><span class="dot gold" aria-hidden="true"></span><h3>Old-fashioned</h3><p>Mixed and fried the traditional way: rough, craggy edges, tender middle. The doughnut connoisseurs ask for by name.</p></div>
<div class="plate"><span class="dot green" aria-hidden="true"></span><h3>Long johns</h3><p>The bar — fried straight and glazed while it's still warm so the glaze sets right.</p></div>
<div class="plate"><span class="dot pink" aria-hidden="true"></span><h3>Twists</h3><p>The same dough, braided and fried. More crust per bite, and the best one for dunking in that Paradigm coffee.</p></div>
</div>
<blockquote>“We keep experimenting with new doughnuts and toppings and improving fillings.”
<cite>— Anthony Kenyon, co-owner</cite></blockquote>
<p>The classics stay; the flavors on them rotate. Whatever the kitchen lands on this week posts first on <a href="{FB}">our Facebook page</a>.</p>
<div class="ctarow"><a class="btn" href="/menu">See the full case</a><a class="btn ghost" href="{TEL_HREF}">Call {TEL_DISPLAY}</a></div>
</div></section>
{visit_block("Come before nine")}
"""
page(
    "Cake Doughnuts & Old-Fashioned — Donut Brothers, Dubuque IA",
    "Cake doughnuts, old-fashioned, long johns and twists — the classics Donut Brothers fries fresh every morning in Dubuque. Open Wed–Sun 6 a.m.–noon, often gone before 9.",
    "/classic-donuts",
    cl_body,
    "/classic-donuts",
    cl_ld,
    "classic-donuts.html",
)

# ---------------- FRITTERS & BISMARKS DETAIL ----------------
fb_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Service",
            "name": "Fritters, Bismarks & Filled Doughnuts",
            "@id": ORIGIN + "/fritters-bismarks#service",
            "serviceType": "Fried fruit and filled doughnuts",
            "areaServed": {"@type": "City", "name": "Dubuque"},
            "provider": {"@id": ORIGIN + "/#bakery"},
        },
        crumbs([("Home", "/"), ("Fritters & Bismarks", "/fritters-bismarks")]),
    ],
}
fb_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • Fritters &amp; Bismarks</p>
<p class="kicker">The sold-out-first two</p>
<h1>Fritters &amp; Bismarks</h1>
<p class="lead">The fried-and-filled end of the case is where the line forms — fritters piled high, Bismarks dusted over a filled center, and fillings the kitchen keeps improving.</p>
</div></div>
<section class="pad"><div class="wrap">
<h2>Fritters</h2>
<p>Fritters are the batter-and-fruit doughnut — fried deep-golden, shingled so every bite gets a crisp. In a case this small, they're one of the first things to disappear.</p>
<h2>Bismarks</h2>
<p>A Bismark is the filled doughnut: jam or custard piped inside a soft fried shell, finished dusted or glazed. Ours get filled in our kitchen, not a box from somewhere else — and the fillings are getting better every week.</p>
<blockquote>“We keep experimenting with new doughnuts and toppings and improving fillings.”
<cite>— Anthony Kenyon, co-owner</cite></blockquote>
<h2>Why they go first</h2>
<p>Seven of us fry roughly 2,000 doughnuts a day, and the sold-out sign still goes on before 9 a.m. most mornings. Filled and fried things don't wait around. If fritters are the plan, be here at 6.</p>
<div class="ctarow"><a class="btn" href="/menu">See the full case</a><a class="btn ghost" href="{TEL_HREF}">Call {TEL_DISPLAY}</a></div>
</div></section>
{visit_block("Beat the sellout")}
"""
page(
    "Fritters & Bismarks — Donut Brothers, Dubuque IA",
    "Golden fritters and filled Bismarks at Donut Brothers in Dubuque — made fresh daily and usually sold out before 9 a.m. Wednesday–Sunday, 6 a.m.–noon on University Ave.",
    "/fritters-bismarks",
    fb_body,
    "/fritters-bismarks",
    fb_ld,
    "fritters-bismarks.html",
)

# ---------------- THE STORY ----------------
story_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "AboutPage", "name": "The Story of Donut Brothers", "about": {"@id": ORIGIN + "/#bakery"}},
        crumbs([("Home", "/"), ("The Story", "/the-story")]),
    ],
}
story_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • The Story</p>
<p class="kicker">Three Dubuque guys · one empty hole in the map</p>
<h1>Dubuque missed its doughnut shop</h1>
<p class="lead">When the Donut Boy closed in 2023, the city lost its doughnut place. Brothers Anthony and Eric Kenyon and their friend Danny Lambert decided Dubuque deserved a new one — and in November 2026, Donut Brothers opened on University Avenue.</p>
</div></div>
<section class="pad"><div class="wrap">
<div class="story-grid">
<div>
<h2>Built by people from here</h2>
<p>The Kenyon brothers and Danny Lambert are all from Dubuque. They didn't franchise their way in — the doughnuts come out of their own kitchen, fried every morning, and the shop sells what they make and nothing they didn't make.</p>
<p>The demand found them fast. During the first week and a half, Donut Brothers sold out before 9 a.m. every single day — “We didn't expect to sell out at 8:15 (a.m.),” Anthony Kenyon told BizTimes in December 2026.</p>
<p>So the operation is growing behind the counter: seven employees, nearly 2,000 doughnuts a day, and a plan to push production another 50% so more mornings run all the way to noon. The shop is finished for the most part — a few decor updates still going in, ordering and paying at the counter, a seating room inside, and LED closed signs that light up when the last box sells.</p>
<div class="ctarow"><a class="btn" href="/menu">Taste the case</a><a class="btn ghost" href="{DIRECTIONS}">Get directions</a></div>
</div>
<div>
<blockquote>“A new doughnut shop in Dubuque… already seeing huge demand in its first weeks being open.”
<cite>— BizTimes.biz, December 1, 2026</cite></blockquote>
<div style="margin-top:22px">
<div class="factline"><b>2023</b><span>The Donut Boy closes — Dubuque goes without a doughnut shop</span></div>
<div class="factline"><b>2026</b><span>Anthony Kenyon, Eric Kenyon &amp; Danny Lambert open Donut Brothers</span></div>
<div class="factline"><b>7</b><span>employees and nearly 2,000 doughnuts a day — with 50% more planned</span></div>
<div class="factline"><b>9am</b><span>Sold out before 9 a.m. every day of the first week and a half</span></div>
</div>
</div>
</div>
</div></section>
"""
page(
    "Our Story — Donut Brothers, Dubuque IA",
    "Brothers Anthony and Eric Kenyon and Danny Lambert — all from Dubuque — opened Donut Brothers in November 2026 after the Donut Boy closed in 2023. Fresh doughnuts daily on University Ave.",
    "/the-story",
    story_body,
    "/the-story",
    story_ld,
    "the-story.html",
)

# ---------------- CONTACT ----------------
contact_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "ContactPage", "name": "Contact Donut Brothers", "mainEntity": {"@id": ORIGIN + "/#bakery"}},
        crumbs([("Home", "/"), ("Contact", "/contact")]),
    ],
}
contact_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • Contact</p>
<p class="kicker">Talk to the shop</p>
<h1>Contact &amp; directions</h1>
<p class="lead">Call the shop, send the form, or just come by — Wed through Sunday, 6 a.m. to noon, while they last.</p>
</div></div>
<section class="pad"><div class="wrap">
<div class="visit-grid">
<div class="form">
<h2>Send a message</h2>
<form action="/contact" method="post">
<label for="f-name">Your name</label>
<input id="f-name" name="name" maxlength="120" placeholder="First name is fine">
<label for="f-contact">Email or phone</label>
<input id="f-contact" name="contact" maxlength="160" placeholder="however you want the reply">
<label for="f-message">Message</label>
<textarea id="f-message" name="message" maxlength="4000" placeholder="Boxes, flavors, questions — whatever it is"></textarea>
<button class="btn dark" type="submit" style="font:inherit">Send message</button>
</form>
<p class="softnote">Fastest answer for same-day questions is the phone line: <a href="{TEL_HREF}">{TEL_DISPLAY}</a>.</p>
</div>
<div class="nap">
<h3>Donut Brothers — Dubuque</h3>
<div class="row"><b>Address</b><span>{STREET}, {CITYST}<br><a href="{DIRECTIONS}">Get directions</a></span></div>
<div class="row"><b>Hours</b><span>Wed–Sun, 6 a.m.–noon — or until sold out</span></div>
<div class="row"><b>Phone</b><a href="{TEL_HREF}">{TEL_DISPLAY}</a></div>
<div class="row"><b>Email</b><a href="mailto:{EMAIL}">{EMAIL_W}</a></div>
<div class="row"><b>Follow</b><span><a href="{FB}">Facebook</a> for today's flavors</span></div>
</div>
</div>
<div class="mapframe" style="margin-top:22px"><iframe title="Map — Donut Brothers, {STREET}, Dubuque, IA 52001" src="https://www.google.com/maps?q={MAPQ}&output=embed" loading="eager"></iframe></div>
</div></section>
"""
page(
    "Contact & Directions — Donut Brothers, Dubuque IA",
    "Contact Donut Brothers in Dubuque — call " + TEL_DISPLAY + ", email, or send the form. 1098 University Ave, open Wed–Sun 6 a.m.–noon or until sold out.",
    "/contact",
    contact_body,
    "/contact",
    contact_ld,
    "contact.html",
)

# ---------------- PRIVACY ----------------
priv_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebPage", "name": "Privacy — Donut Brothers"},
        crumbs([("Home", "/"), ("Privacy", "/privacy")]),
    ],
}
priv_body = f"""<div class="pagehead"><div class="wrap" style="max-width:720px;margin:0 auto 0 max(22px,calc(50% - 560px))">
<p class="crumbs"><a href="/">Home</a> • Privacy</p>
<h1>Privacy</h1>
</div></div>
<section class="pad"><div class="wrap" style="max-width:720px;margin:0 auto 0 max(22px,calc(50% - 560px))">
<p>This site keeps things simple. Here is everything it knows about you.</p>
<h2>What the form collects</h2>
<p>The contact form asks for your name, an email or phone, and your message — nothing else. No fields are optional behind the scenes.</p>
<h2>Where it goes and how long it stays</h2>
<p>Messages go to the team that answers for this shop, so they can get back to you. They're kept only as long as it takes to answer and handle anything you ask about.</p>
<h2>Your say</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> and a message about you will be deleted.</p>
<h2>Nothing else runs here</h2>
<p>No trackers, no advertising cookies, no analytics run on this site. The location pages show an embedded map from Google; loading that map follows Google's own privacy terms.</p>
<p style="color:#7a6a58">Updated {BUILT}.</p>
</div></section>
"""
page(
    "Privacy — Donut Brothers, Dubuque IA",
    "Privacy at Donut Brothers in Dubuque — what the contact form collects, where it goes, and how to ask for deletion.",
    "/privacy",
    priv_body,
    "/privacy",
    priv_ld,
    "privacy.html",
)

# ---------------- THANKS / 404 ----------------
thanks_body = """<div class="solo">
<p class="bigcheck">✓</p>
<h1>Message sent — thanks!</h1>
<p>It landed with the team that answers for the shop. We'll get back to you as soon as the fryer lets us.</p>
<p>In a hurry? Call <a href="TELH">TELD</a> or email <a href="mailto:MAIL">MAIL</a>.</p>
<div class="ctarow" style="justify-content:center"><a class="btn" href="/menu">Back to the case</a></div>
</div>""".replace("TELH", TEL_HREF).replace("TELD", TEL_DISPLAY).replace("MAIL", EMAIL)
page(
    "Thanks — Donut Brothers, Dubuque IA",
    "Your message to Donut Brothers in Dubuque is on its way.",
    "/thanks",
    thanks_body,
    "",
    None,
    "thanks.html",
)

nf_body = f"""<div class="solo">
<p class="bigcheck">🍩</p>
<h1>This page sold out</h1>
<p>That page isn't on the menu — same as the fritters by 9 a.m. Try the case board or head home.</p>
<div class="ctarow" style="justify-content:center"><a class="btn" href="/menu">Today's case</a><a class="btn ghost" href="/">Home</a></div>
</div>"""
page(
    "Page Not Found — Donut Brothers, Dubuque IA",
    "That page doesn't exist at Donut Brothers in Dubuque. Head to the case board or the home page.",
    "/404",
    nf_body,
    "",
    None,
    "404.html",
)

# ---------------- assets ----------------
favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#2a1810"/><circle cx="32" cy="32" r="20" fill="#e9a13b"/><path d="M12.5 26a20 20 0 0 1 39 -4c-2 3-6 2-9 4s-4 5-8 5-5-3-9-2-4 3-6 1A20 20 0 0 1 12.5 26Z" fill="#e4557e"/><circle cx="32" cy="32" r="8" fill="#2a1810"/><circle cx="26.5" cy="20.5" r="1.8" fill="#fdf6ea"/><circle cx="38.5" cy="18.5" r="1.8" fill="#5f9350"/><circle cx="43" cy="25" r="1.8" fill="#fdf6ea"/></svg>
"""
open(os.path.join(PUB, "favicon.svg"), "w", encoding="utf-8").write(favicon)

paths = ["/", "/menu", "/classic-donuts", "/fritters-bismarks", "/the-story", "/contact", "/privacy"]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p_ in paths:
    sitemap.append(f"  <url><loc>{ORIGIN}{p_}</loc><lastmod>{BUILT}</lastmod></url>")
sitemap.append("</urlset>")
open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sitemap) + "\n")

robots = f"""User-agent: *
Allow: /
Disallow: /open
Disallow: /pixel.gif

Sitemap: {ORIGIN}/sitemap.xml
"""
open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8").write(robots)

print("build OK —",
      sum(1 for f in os.listdir(PUB) if f.endswith(".html")), "html files +",
      "sitemap, robots, favicon written to", PUB)
