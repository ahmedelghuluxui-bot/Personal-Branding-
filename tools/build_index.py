"""Generates index.html. Edit the data lists below, then run: python3 tools/build_index.py"""
import html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape

WHATSAPP = "https://wa.me/970597741745?text=" + "Hi%20Ahmed%2C%20I%20saw%20your%20portfolio%20and%20I%27d%20like%20to%20talk%20about%20a%20project."
EMAIL = "ahmedelghuluxui@gmail.com"
# Swap for a Calendly / Google Calendar booking link when ready
BOOKING = "https://calendly.com/ahmedelghuluxui/new-meeting"

# (slug, name, one-liner, category, tags, concept). Newest first.
WORK = [
    ("youmna", "Youmna", "A Right Hand for busy founders and leaders", "web", ["Website", "UX research"], False),
    ("ux-audit", "Children's clinic UX audit", "18 findings · WCAG 2.2 · Dubai", "audit", ["Audit", "Healthcare"], False),
    ("metro-defits", "Metro Defits", "Strip-out contractor, Melbourne", "web", ["Website", "HTML build"], True),
    ("qeema-voice", "Qeema Voice", "Arabic voice-over marketplace", "web", ["Website", "Arabic RTL"], True),
    ("nojeeb", "Nojeeb", "Homework help from real teachers", "mobile", ["Mobile", "Brand"], False),
    ("pulse-iot", "Pulse IoT", "Live corrosion monitoring for bridges and ports", "web", ["Web & mobile", "Design system"], False),
    ("aqar-bot", "Aqar bot", "Buy or sell property by chatting", "mobile", ["Mobile & dashboard", "Arabic RTL"], False),
    ("twe", "Twe", "Jobs and scholarships for students", "mobile", ["Mobile", "Social"], False),
    ("dukkanah", "Dukkanah", "An online home for handmade goods", "web", ["Responsive web", "Design system"], False),
    ("kinas", "Kinas", "Plant trees and join volunteer events", "mobile", ["Mobile", "Arabic & English"], False),
    ("gifting", "Gifting App", "Group gifts, split in a few taps", "mobile", ["Mobile", "Payments"], False),
    ("delivery", "Delivery App", "Send anything across Dubai, in Arabic", "mobile", ["iOS & Android", "Arabic RTL"], False),
    ("salis", "Salis", "Website for an Arabic school for kids", "web", ["Website", "Education"], False),
]

FEATURED = {"youmna", "pulse-iot", "nojeeb", "twe"}

# Shots: smaller pieces that are not full case studies (slug, title, line, tags)
SHOTS = [
    ("roadz-onboarding", "Roadz · Onboarding", "Roadside-assistance app onboarding", ["Mobile", "Illustration"]),
]

# Clients: (name, logo file or None for a wordmark, css class)
CLIENTS = [
    ("OTO", "oto.svg", "logo--tall"), ("Dukkanah", "dukkanah.svg", ""), ("Bondai", "bondai.png", "logo--mark"),
    ("Kinas", "kinas.svg", ""), ("Youmna", "youmna.png", ""), ("Rafraf", "rafraf.png", "logo--tall"),
    ("Salis", "salis.png", "logo--tall"), ("Panda Voice-over", "panda.png", "logo--tall"), ("Denaj", "denaj.svg", ""),
    ("Metro Defits", "metro-defits.png", "logo--mark"), ("Qeema Voice", "qeema.png", ""),
    ("UX Waves", "uxwaves.png", "logo--tall"),
    ("Aqar bot", "aqar.png", ""), ("Nojeeb", "nojeeb.svg", "logo--tall"), ("Pulse IoT", "pulse.svg", "logo--mark"),
]

SERVICES = [
    ("phone", "Mobile apps", ["iOS & Android", "Flows", "Prototypes"]),
    ("browser", "Websites", ["Landing pages", "E-commerce", "Responsive"]),
    ("chart", "SaaS dashboards", ["Data-heavy UI", "Admin panels"]),
    ("search", "UX audits", ["Heuristics", "WCAG 2.2", "Fix list"]),
    ("grid", "Design systems", ["Components", "Tokens", "Docs"]),
    ("check", "Testing & design QA", ["Usability tests", "Build review"]),
]

PROCESS = [
    ("search", "Understand", "Goals, users, competitors"),
    ("flow", "Structure", "Flows & wireframes"),
    ("pen", "Design", "UI & prototypes"),
    ("check", "Test", "Real users, real fixes"),
    ("send", "Hand off", "Specs & design QA"),
]

ICONS = {
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "browser": '<rect x="2.5" y="4" width="19" height="16" rx="2.5"/><path d="M2.5 8.5h19M6 6.3h.01M8.5 6.3h.01"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/>',
    "grid": '<rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.7 2.7L16.5 9.5"/>',
    "flow": '<rect x="2.5" y="3" width="7" height="5" rx="1.5"/><rect x="14.5" y="16" width="7" height="5" rx="1.5"/><path d="M6 8v4.5a2 2 0 0 0 2 2h8a2 2 0 0 1 2 2V16"/>',
    "pen": '<path d="m15 4 5 5L9 20H4v-5z"/><path d="m13 6 5 5"/>',
    "send": '<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',
    "wa": '<path d="M3.5 20.5 5 16a8.5 8.5 0 1 1 3 3z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 .9a5 5 0 0 1-2.8-2.8l.9-1-1-2z"/>',
    "mail": '<rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="m3 6 9 7 9-7"/>',
    "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V17M8 7.2v.01M12 17v-4a2.5 2.5 0 0 1 5 0v4M12 10.5V17"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "cal": '<rect x="3" y="4.5" width="18" height="16.5" rx="2.5"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4M8 14h.01M12 14h.01M16 14h.01M8 17.5h.01M12 17.5h.01"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
}
def icon(name, size=24):
    return f'<svg class="ico" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def work_cards(full=False):
    out = []
    for i, (slug, name, sub, cat, tags, concept) in enumerate(WORK):
        badge = ' <span class="badge">Concept</span>' if concept else ""
        if slug == "ux-audit":
            cover = '<div class="cover cover--audit" aria-hidden="true"><span class="au-big">18<small>findings</small></span><span class="au"><i></i><i></i><i></i></span></div>'
        else:
            cover = f'<div class="cover cover--img"><img src="assets/work/{slug}/cover.webp" alt="" loading="lazy" width="1600" height="1200"></div>'
        t = "".join(f"<li>{e(x)}</li>" for x in tags)
        feat = slug in FEATURED
        hid = "" if (full or feat) else " is-hidden"
        out.append(f'''<li class="card{hid}" data-cat="{cat}"{' data-featured="1"' if feat else ''}>
          <a href="work/{slug}.html" class="card__link">
            {cover}
            <div class="card__meta"><h3>{e(name)}{badge}</h3><p>{e(sub)}</p></div>
            <ul class="tags">{t}</ul>
          </a>
        </li>''')
    return "\n        ".join(out)

def shot_cards(full=False):
    out = []
    for slug, title, line, tags in SHOTS:
        t = "".join(f"<li>{e(x)}</li>" for x in tags)
        feat = slug in FEATURED
        hid = "" if (full or feat) else " is-hidden"
        out.append(f'''<li class="card card--shot{hid}" data-cat="shots"{' data-featured="1"' if feat else ''}>
          <button type="button" class="card__link shot" data-full="assets/shots/{slug}.webp" data-title="{e(title)}">
            <div class="cover cover--img"><img src="assets/shots/{slug}.webp" alt="" loading="lazy" width="1600" height="1200"></div>
            <div class="card__meta"><h3>{e(title)}</h3><p>{e(line)}</p></div>
            <ul class="tags">{t}</ul>
          </button>
        </li>''')
    return "\n        ".join(out)

def client_items():
    out = []
    for name, logo, cls in CLIENTS:
        if logo:
            out.append(f'<li class="client {cls}"><img src="assets/clients/{logo}" alt="{e(name)}" loading="lazy"></li>')
        else:
            label = "قيمة فويس" if "wm--ar" in cls else name
            out.append(f'<li class="client {cls}" lang="{"ar" if "wm--ar" in cls else "en"}"><span>{e(label)}</span></li>')
    return "".join(out)

def services():
    return "".join(f'''<li class="svc"><span class="svc__ico">{icon(ic, 26)}</span><h3>{e(t)}</h3><ul class="svc__tags">{"".join(f"<li>{e(x)}</li>" for x in tags)}</ul></li>''' for ic, t, tags in SERVICES)

def process():
    return "".join(f'''<li class="step{' step--test' if t=='Test' else ''}" style="--i:{i}"><span class="step__ico">{icon(ic, 24)}</span><span class="step__num">0{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>''' for i, (ic, t, d) in enumerate(PROCESS))

# (quote, project, rating, date, platform, who)
REVIEWS = [
    ("We came to Ahmed after a bad experience with another designer. Ahmed quickly understood our needs, from a content point of view and an artistic point of view. He was able to quickly pick up where we left off, and deliver a clean, easy to navigate and professional design. He was an excellent communicator, very collaborative and was able to deliver results in a short time-frame. I strongly recommend Ahmed for designing your website!", "Website UI/UX design · France", "5.0", "2026", "fiverr", None),
    ("Ahmad delivered a top-notch design with great attention to detail, despite his challenging situation. He exceeded my expectations, and I highly recommend him for any design work.", "Mobile design in Figma", "5.0", "Oct 2024", "upwork", None),
    ("We hired him to do a Figma design for us. His attention to detail was excellent, and the delivery was on time. We couldn\u2019t be happier with the results.", "Website UI/UX design · Australia", "5.0", "2026", "fiverr", None),
    ("Ahmed and his team were very professional and they were on time and wonderfully helpful, I asked for something but they exceeded the requirements in an amazing way, they gave me a very nice design and I am very satisfied with it. We will definitely have another job", "Mobile app UX redesign", "5.0", "Feb 2022", "upwork", None),
    ("Ahmed's work in website design was brilliant! I was worried about paying over budget but he went above and beyond to exceed expectations. Working with him was easy and we'll definitely be back for more! Thank you.", "Website UI/UX design · France", "5.0", "2025", "fiverr", None),
    ("Ahmed was incredibly responsive and efficient in incorporating feedback into the designs. His remarkable design skills and deep understanding of the job ensured the final product exceeded expectations.", "Food discovery app", "4.7", "Jul 2024", "upwork", None),
    ("Ahmed E. was hired by my company to help with the creation of E-commerce sales channels. He was very reliable, responsive, supportive, and a problem solver. I would hire him again, and I highly recommend him.", "E-commerce sales channels", "5.0", "Jun 2021", "upwork", "Montasser A."),
    ("He was so helpful and attentive to every detail that is making the work become as perfect as I wanted it", "App design · Saudi Arabia", "5.0", "2025", "fiverr", None),
    ("Throughout the project, Ahmad was an excellent communicator and collaborator. He took the time to understand our requirements and provided valuable feedback to ensure that the final product met our…", "Social media app (iOS & Android) & website", "5.0", "Mar 2023", "upwork", None),
    ("Happy with deliverables quality on time Not the last time I will work with Ahmed", "App design · Saudi Arabia", "5.0", "2024", "fiverr", None),
    ("He designs for me an e-commerce website, and he was committed to the time and delivered with very high quality and on time.", "E-commerce website", "5.0", "Apr 2021", "upwork", "Maher A."),
    ("The received work was perfect and completed the work before the time without any delay. cooperative and understanding of what to do, I highly recommend for all UI/UX related services", "Website UI/UX design · Saudi Arabia", "5.0", "2022", "fiverr", None),
    ("Ahmed and his team were very responsive when the project needs multiple edits, they are focused on doing their best to help a client.", "Gifting app UI/UX", "4.4", "Jul 2022", "upwork", None),
    ("Thank you so much! Great and speedy communication!", "App design · United States", "5.0", "2023", "fiverr", None),
    ("Ahmed was excellent and completed the job perfectly.", "Web designer", "5.0", "May 2023", "upwork", None),
    ("Thank u ahmad for your kindness and great work", "UI/UX for an Arabic app", "5.0", "Mar 2024", "upwork", None),
]

def stars(r):
    full = int(float(r) + 0.25)
    return "★" * full + '<span class="stars__off">' + "★" * (5 - full) + "</span>"

def reviews():
    """Spotlight review that rotates, plus a list of all reviews to pick from."""
    avg = sum(float(r[2]) for r in REVIEWS) / len(REVIEWS)
    n = len(REVIEWS)
    items = []
    for i, (q, proj, r, d, plat, who) in enumerate(REVIEWS):
        name = who or "Verified client"
        meta = f"{proj} · {d}"
        on = ' is-on" aria-current="true' if i == 0 else ''
        items.append(f'''<li><button type="button" class="rv-item{on}" data-i="{i}" data-q="{e(q)}" data-name="{e(name)}" data-meta="{e(meta)}" data-plat="{plat}" data-r="{r}"><span class="rv-item__q">&ldquo;{e(q)}&rdquo;</span><span class="rv-item__who">{e(name)} · {e(proj)}</span></button></li>''')
    q, proj, r, d, plat, who = REVIEWS[0]
    long = " rv-q--long" if len(q) > 230 else ""
    return f'''<div class="rv" id="reviews">
          <figure class="rv-spot" aria-live="polite">
            <div class="rv-spot__top"><span class="platform-tag platform-tag--{plat}">{plat.title()}</span><span class="rv-count"><b>01</b> / {n:02d}</span></div>
            <div class="rv-body">
              <blockquote class="rv-q{long}">&ldquo;{e(q)}&rdquo;</blockquote>
              <figcaption class="rv-who"><span><b>{e(who or "Verified client")}</b><span>{e(proj)} · {e(d)}</span></span><span class="rv-stars" aria-label="{r} out of 5"><span class="stars" aria-hidden="true">{stars(r)}</span> {r}</span></figcaption>
            </div>
            <div class="rv-ctrl"><button type="button" class="rv-btn" data-dir="-1" aria-label="Previous review">{icon("arrow", 18)}</button><button type="button" class="rv-btn" data-dir="1" aria-label="Next review">{icon("arrow", 18)}</button><span class="rv-bar" aria-hidden="true"><i></i></span></div>
          </figure>
          <div class="rv-side">
            <div class="rv-score"><b>{avg:.1f}</b><span><span class="stars" aria-hidden="true">★★★★★</span><span>Average across {n} reviews on Upwork and Fiverr</span></span></div>
            <ol class="rv-list" aria-label="All reviews">{"".join(items)}</ol>
          </div>
        </div>'''

KEY = '''<svg class="key" viewBox="-10 -10 150 150" aria-hidden="true">
            <rect class="key__ring" x="4.5" y="4.5" width="91" height="91" rx="30" pathLength="1"/>
            <g class="key__btn"><rect x="16" y="16" width="68" height="68" rx="21" fill="#16202B"/>
            <path transform="translate(30 33.6) scale(.136)" d="M0 240.4L140.3 0H206.3L263.3 96.5H204.5L174.3 45.3L138.5 106.9H269.2L293.8 147.6V240.4H146.3V189.9H239.2V153.5H112L61.5 240.4H0Z" fill="#F4F1EB"/></g>
            <g class="key__cur"><path d="M3 2L3 19L7.6 14.8L10.6 21.6L13.6 20.3L10.7 13.6L17 13.6Z" transform="translate(71.4 72.6) scale(1.984)" fill="#FF5A36" stroke="#F6F4EF" stroke-width="1.6" stroke-linejoin="round"/></g>
          </svg>'''

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ahmed El Ghul · UX/UI Product Designer</title>
  <meta name="description" content="Ahmed El Ghul is a UX/UI product designer who designs and tests mobile apps, websites and SaaS dashboards for teams in Saudi Arabia, the UAE, the US and Europe.">
  <meta property="og:title" content="Ahmed El Ghul · UX/UI Product Designer">
  <meta property="og:description" content="Complex ideas. Simple screens. Product design for mobile apps, websites and SaaS dashboards.">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Ahmed El Ghul">
  <meta property="og:url" content="https://ahmedelghuluxui-bot.github.io/Personal-Branding-/">
  <meta property="og:image" content="https://ahmedelghuluxui-bot.github.io/Personal-Branding-/assets/og.png?v=2">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="https://ahmedelghuluxui-bot.github.io/Personal-Branding-/assets/og.png?v=2">
  <link rel="icon" href="favicon.ico?v=2" sizes="48x48">
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg?v=2">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png?v=2">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png?v=2">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Instrument+Serif&family=Tajawal:wght@500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <header class="nav" id="top">
    <div class="wrap nav__inner">
      <a href="#top" class="brand" aria-label="Ahmed El Ghul, UX/UI Product Designer, back to top">
        <span class="brand__mark"><img src="assets/logo-mark-dark.svg" width="36" height="30" alt=""><span class="tooltip" role="tooltip">UX/UI Product Designer</span></span>
        <span class="brand__name">Ahmed El Ghul</span>
      </a>
      <nav aria-label="Main">
        <ul class="nav__links">
          <li><a href="#work">Work</a></li>
          <li><a href="#about">About</a></li>
          <li><a href="#services">Services</a></li>
          <li><a href="#testimonials">Testimonials</a></li>
        </ul>
      </nav>
      <a href="#contact" class="btn btn--dark btn--sm">Let's talk</a>
    </div>
  </header>

  <main id="main">

    <section class="hero wrap">
      <div class="hero__copy">
        <p class="eyebrow"><span class="dot" aria-hidden="true"></span>Now booking projects for January</p>
        <h1 class="hero__title">Complex ideas.<br><span class="hl">Simple screens<i>.</i></span></h1>
        <p class="hero__lead">I design apps, websites and dashboards that users get on the first try, and developers can build without guessing.</p>
        <div class="hero__ctas">
          <a href="#contact" class="btn btn--blue btn--lg">Start your project {icon("arrow", 20)}</a>
          <a href="{BOOKING}" class="btn btn--ghost btn--lg" rel="noopener">{icon("cal", 20)} Book a meeting</a>
        </div>
      </div>
      <div class="hero__art" aria-hidden="true">
        <div class="stage">
          <span class="chip chip--1">Research</span>
          <span class="chip chip--2">Prototype</span>
          <span class="chip chip--3">{icon("check", 16)} Tested</span>
          {KEY}
          <span class="stage__tip">UX/UI Product Designer</span>
        </div>
      </div>
    </section>

    <section class="clients" aria-label="Teams I've designed for">
      <div class="marquee">
        <ul class="marquee__track">{client_items()}</ul>
        <ul class="marquee__track" aria-hidden="true">{client_items()}</ul>
      </div>
    </section>

    <section class="impact wrap" aria-label="In numbers">
      <div class="impact__head">
        <p class="label">Why teams hire me</p>
        <p class="impact__statement">Six years of untangling complex products, so <em>your users don't have to.</em></p>
      </div>
      <ul class="impact__grid">
        <li class="metric"><span class="metric__num" data-count="6" data-suffix="+">6+</span><span class="metric__txt"><b>Years</b> designing apps, websites and dashboards</span></li>
        <li class="metric"><span class="metric__num" data-count="13">13</span><span class="metric__txt"><b>Brands</b> I've designed for, from startups to scale-ups</span></li>
        <li class="metric metric--lang"><span class="metric__num">AR<i>/</i>EN</span><span class="metric__txt"><b>Bilingual</b> interfaces, right-to-left and left-to-right</span></li>
      </ul>
    </section>

    <section class="section wrap" id="work">
      <div class="section__head section__head--row">
        <div>
          <p class="label">Selected work</p>
          <h2>Selected projects</h2>
        </div>
        <div class="filters" role="group" aria-label="Filter projects">
          <button type="button" class="filter is-on" aria-pressed="true" data-filter="all">All</button>
          <button type="button" class="filter" aria-pressed="false" data-filter="mobile">Mobile</button>
          <button type="button" class="filter" aria-pressed="false" data-filter="web">Web</button>
          <button type="button" class="filter" aria-pressed="false" data-filter="audit">Audit</button>
          <button type="button" class="filter" aria-pressed="false" data-filter="shots">Shots</button>
        </div>
      </div>
      <ul class="work">
        {work_cards()}
        {shot_cards()}
      </ul>
      <div class="work__more"><a href="work.html" class="btn btn--dark btn--lg">Show all work {icon("arrow", 20)}</a></div>
    </section>

    <section class="section wrap" id="about">
      <div class="section__head">
        <p class="label">About</p>
        <h2>Judge my work,<br>not my location.</h2>
      </div>
      <div class="about-grid">
        <div class="ab ab--intro">
          <p class="ab__big">I'm Ahmed, a product designer in Gaza, Palestine, working with teams around the world.</p>
          <p class="ab__route">Gaza <span>{icon("arrow", 28)}</span> Remote</p>
        </div>
        <div class="ab ab--eng">
          <span class="ab__ico">{icon("grid", 28)}</span>
          <h3>Engineer first</h3>
          <p>A Computer & Communication Engineering degree means my designs respect how things get built.</p>
        </div>
        <div class="ab ab--test">
          <span class="ab__ico">{icon("check", 28)}</span>
          <h3>Tested before handoff</h3>
          <p>Every flow is checked before a developer sees it.</p>
        </div>
        <div class="ab ab--tools">
          <h3>Tools</h3>
          <ul class="pills"><li>Figma</li><li>Figma Make</li><li>Claude Design</li><li>Photoshop</li><li>Illustrator</li></ul>
        </div>
        <div class="ab ab--lang">
          <p class="ab__ar" lang="ar" dir="rtl">عربي</p>
          <p class="ab__en">English</p>
          <p class="ab__cap">Arabic and English, right from the first screen</p>
        </div>
      </div>
    </section>

    <section class="section section--dark" id="services">
      <div class="wrap">
        <div class="section__head section__head--row">
          <div>
            <p class="label">Services</p>
            <h2>How I can help</h2>
          </div>
          <a href="#contact" class="btn btn--orange">Get a quote {icon("arrow", 18)}</a>
        </div>
        <ul class="services">{services()}</ul>
      </div>
    </section>

    <section class="section wrap" id="process">
      <div class="section__head">
        <p class="label">How I work</p>
        <h2>Five steps, no surprises.</h2>
      </div>
      <ol class="process">{process()}</ol>
    </section>

    <section class="section section--tint" id="testimonials">
      <div class="wrap">
        <div class="section__head section__head--row">
          <div>
            <p class="label">Testimonials</p>
            <h2>In my clients' words</h2>
          </div>
        </div>
        {reviews()}
      </div>
    </section>

    <section class="contact" id="contact">
      <div class="wrap contact__inner">
        <div class="contact__left">
          <p class="avail"><span class="dot" aria-hidden="true"></span>Available for new projects</p>
          <h2>Got an idea?<br>Let's design it right.</h2>
          <p class="contact__lead">Tell me a little about it. I reply within 24 hours.</p>
          <ol class="next">
            <li><span>1</span>You share the idea</li>
            <li><span>2</span>We agree on scope</li>
            <li><span>3</span>You get a clear quote</li>
          </ol>
        </div>
        <form class="form" id="contact-form" action="https://formsubmit.co/{EMAIL}" method="POST" novalidate>
          <div class="form__head"><h3>Tell me about your project</h3><p>{icon("clock", 18)} Takes about a minute</p></div>
          <input type="hidden" name="_subject" value="New project inquiry from your portfolio">
          <input type="hidden" name="_template" value="table">
          <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
          <fieldset class="chips">
            <legend>What do you need?</legend>
            <label><input type="radio" name="project_type" value="Mobile app" checked><span>Mobile app</span></label>
            <label><input type="radio" name="project_type" value="Website"><span>Website</span></label>
            <label><input type="radio" name="project_type" value="Dashboard"><span>Dashboard</span></label>
            <label><input type="radio" name="project_type" value="UX audit"><span>UX audit</span></label>
          </fieldset>
          <div class="form__row">
            <label class="field"><span>Your name</span><input type="text" name="name" autocomplete="name" required></label>
            <label class="field"><span>Email</span><input type="email" name="email" autocomplete="email" required></label>
          </div>
          <label class="field"><span>A few lines about it</span><textarea name="message" rows="4" required></textarea></label>
          <button class="btn btn--dark btn--lg btn--full" type="submit">Send message {icon("send", 18)}</button>
          <p class="form__status" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap">
      <div class="footer__top">
        <div class="footer__brand">
          <img src="assets/logo-mark-light.svg" width="56" height="46" alt="">
          <p class="footer__slogan">Complex ideas.<br>Simple screens.</p>
        </div>
        <nav class="footer__cols" aria-label="Footer">
          <div><p class="label">Site</p><ul><li><a href="#work">Work</a></li><li><a href="#about">About</a></li><li><a href="#services">Services</a></li><li><a href="#contact">Contact</a></li></ul></div>
          <div><p class="label">Connect</p><ul><li><a href="https://www.linkedin.com/in/ahmed-elghuluxuidesigner" rel="noopener">LinkedIn</a></li><li><a href="https://www.behance.net/ahmedghul" rel="noopener">Behance</a></li><li><a href="https://dribbble.com/ahmedelghuluxui" rel="noopener">Dribbble</a></li><li><a href="{WHATSAPP}" rel="noopener">WhatsApp</a></li><li><a href="mailto:{EMAIL}">Email</a></li></ul></div>
          <div><p class="label">Hire me on</p><ul><li><a href="https://www.upwork.com/freelancers/~01b77cf8005a976f45" rel="noopener">Upwork</a></li><li><a href="https://www.fiverr.com/s/Emdkvmq" rel="noopener">Fiverr</a></li></ul></div>
        </nav>
      </div>
      <div class="footer__bottom">
        <p>© <span id="year">2026</span> Ahmed El Ghul</p>
        <p class="footer__time">Gaza <span id="gaza-time">--:--</span></p>
        <a href="#top" class="totop">{icon("up", 18)} Back to top</a>
      </div>
    </div>
  </footer>

  <dialog class="lightbox" id="lightbox" aria-label="Shot preview">
    <button type="button" class="lightbox__close" aria-label="Close">&times;</button>
    <img src="" alt="">
    <p class="lightbox__title"></p>
  </dialog>
  <script src="main.js"></script>
</body>
</html>
'''

with open(os.path.join(ROOT, "index.html"), "w") as fh:
    fh.write(PAGE)
print("wrote index.html")

# ---- work.html: every project and shot, with the same filters ----
import re as _re
head = PAGE[:PAGE.index('<main id="main">')]
tail = PAGE[PAGE.index('    <section class="contact" id="contact">'):]
ws = PAGE[PAGE.index('    <section class="section wrap" id="work">'):PAGE.index('    <section class="section wrap" id="about">')]
ws = ws.replace(work_cards(), work_cards(True)).replace(shot_cards(), shot_cards(True))
ws = _re.sub(r'\s*<div class="work__more">.*?</div>', '', ws, flags=_re.S)
ws = ws.replace('<p class="label">Selected work</p>', f'<p class="label"><a href="index.html" class="back">{icon("arrow", 16)} Home</a></p>')
ws = ws.replace('<h2>Selected projects</h2>', f'<h1 class="work-title">All work</h1><p class="work-sub">{len(WORK)} case studies and {len(SHOTS)} shots.</p>')
WP = head + '<main id="main">\n' + ws + tail
WP = WP.replace('<body>', '<body data-page="work">', 1)
WP = WP.replace('<title>Ahmed El Ghul · UX/UI Product Designer</title>', '<title>All work · Ahmed El Ghul</title>')
WP = _re.sub(r'href="#(?!contact|top|main)([a-z]+)"', r'href="index.html#\1"', WP)
with open(os.path.join(ROOT, "work.html"), "w") as fh:
    fh.write(WP)
print("wrote work.html")
