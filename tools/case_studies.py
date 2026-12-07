"""Generates work/<slug>.html case-study pages from the data below.
Run: python3 tools/case_studies.py"""
import html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape

P = [
 dict(slug="youmna", name="Youmna", tag="Website · Research to UI · Arabic & English", color="#1C2B1E", concept=False,
  summary="A website for Youmna, a service that pairs busy founders, investors and leaders with a dedicated Right Hand, backed by AI, built from user research up.",
  meta=[("Client","Youmna"),("Industry","Executive support, AI-assisted"),("Platform","Responsive website, desktop to mobile"),("My role","UX researcher and UI designer"),("Year","2026"),("Delivered","Research, personas, journeys, competitor review, design system, UI, prototype")],
  challenge="Youmna offers something people find hard to picture: a dedicated person who takes work off a leader's plate, with AI that flags what needs attention. Visitors arrive unsure what they could hand over, whether they can trust someone with their inbox and calendar, and how it would work day to day. The site had to answer all three before asking anyone to sign up.",
  approach="I started with research: interviews turned into personas for founders, investors and leaders, a journey for each, and a review of more than ten competitors, from AI assistants to talent marketplaces. Each finding was mapped to a website decision. Then I wireframed, built a design system, and designed the site with a page for each audience and a short guided form that helps people find their Right Hand, on desktop, iPad and mobile.",
  steps=["Interviews, personas and user journeys","Competitor review turned into website decisions","Wireframes and a design system","Homepage, how it works and audience pages","Guided 'Find your Right Hand' form, responsive layouts"],
  gallery=[("web",["home"],"The homepage: the promise, a day with your Right Hand, a page per audience, how it works, and trust."),("web2",["f1","f3"],"The 'Find your Right Hand' form asks one question per step, starting with experience and moving to priorities."),("wide",["f6"],"The thank-you step tells people exactly what happens next."),("phones",["m-home","m-menu","m-form"],"The same site on mobile: home, menu and the form.")],
  extra=[("wide","comp","From benchmarks to website decisions: what each competitor does well, and what the site should take from it."),("tall","persona","One of the research personas: a founder whose support needs change around launches."),("tall","journey","Her journey with Youmna, from first visit to deciding if it's working.")],
  decisions=[("Research before pixels","Every section on the homepage traces back to a persona need or a competitor gap, so nothing is there just to fill space."),("One question per step","The form asks one thing at a time and explains why, so a busy leader can finish it in about a minute."),("Trust, said plainly","Boundaries, privacy and access get their own section, because handing over an inbox is the biggest worry people raised.")],
  outcome="Research, a design system and a full website design for desktop, iPad and mobile, with the Arabic version in progress."),
 dict(slug="twe", name="Twe", tag="Mobile app · Careers for students", color="#F5B700", concept=False,
  summary="A social career app where students find jobs, internships and scholarships, apply in a few taps, and follow the companies and groups that matter to them.",
  meta=[("Industry","Careers & education"),("Platform","iOS & Android"),("My role","UX/UI designer"),("Users","Students, companies and sponsors"),("Delivered","Onboarding, full app UI, prototype")],
  challenge="Students hear about opportunities in scattered places: social feeds, group chats, university boards. Twe brings them into one app that feels as familiar as a social network, while giving companies and sponsors a simple way to post jobs and scholarships and see who applied.",
  approach="I designed two sides of the same app. Students get a social home feed, a Discover tab for jobs and scholarships with quick filters, saved and applied lists, and a dashboard that shows who viewed their profile. Companies and sponsors get pages, groups, and a step-by-step flow to create an opportunity. A bright yellow keeps the main action obvious on every screen.",
  steps=["Onboarding for students","Social home feed and company pages","Discover jobs and scholarships, with filters","Easy apply with saved CVs and portfolios","Dashboard, job history, groups and sponsor flows"],
  gallery=[("phones",["home","discover","job","apply"],"The home feed, Discover with jobs and scholarships, an opportunity page, and applying with a saved profile."),("phones",["dash","applied","saved","filter"],"A dashboard of profile views and applications, job history, saved opportunities, and filters."),("phones",["create","page","groups"],"For sponsors and companies: creating a scholarship, a company page, and groups.")],
  extra=[("wide","onboarding","Onboarding: match with jobs, find scholarships, and show your skills.")],
  decisions=[("Apply with what you have","Easy Apply lets students pick one of their saved profiles, each with its CV and portfolio, instead of filling a form every time."),("Social, but for careers","Stories, a feed and company pages make the app feel familiar, so students come back for more than one search."),("Proof that it's working","The dashboard shows profile views and applications this week, so students can see their effort paying off.")],
  outcome="A complete mobile app design for students, companies and sponsors, from onboarding to applying and managing opportunities."),
 dict(slug="delivery", name="Delivery App", tag="Mobile app · UAE", color="#8E4FB5", concept=False,
  summary="An Arabic-first delivery app for Dubai that lets people send anything across the city, or have a courier shop for them.",
  meta=[("Client","Startup in the UAE, via Upwork"),("Industry","Delivery & logistics"),("Platform","iOS & Android"),("My role","UX/UI designer, end to end"),("Year","2022"),("Delivered","Wireframes, UI, driver app, illustrations, social posts")],
  challenge="The client wanted one app for two everyday jobs: sending a parcel from A to B, and asking someone to buy and bring something. Their users are Arabic speakers in Dubai who order on the move, so every step had to work right-to-left, one-handed, and with the least typing possible.",
  approach="I mapped both flows before touching UI: request, pickup and drop-off on a map, price estimate, matching a courier, live tracking and rating. Then I wireframed the customer app and a separate driver side, tested the order flow on paper with the client, and moved to a friendly visual language with custom illustrations.",
  steps=["Flow mapping for 'send anything' and 'shop for me'","Low-fi wireframes for customer and driver apps","Visual design system: colour, type, components","High-fidelity UI in Arabic (RTL)","Onboarding illustrations and launch social posts"],
  gallery=[("phones",["home","send","orders","onboarding"],"Home with the two core services, a map-first request screen, order history with clear status colours, and onboarding.")],
  extra=[("wide","mock2","Presentation shots used for the client's launch posts.")],
  decisions=[("Two services, one home","The home screen leads with two big cards, 'We shop for you' and 'We deliver your item', so people start the right flow in one tap."),("Map first, typing last","Pickup and drop-off are set on the map with search as a fallback, and the estimated distance and price show before the order is placed."),("Status you can read at a glance","Orders use colour plus words (delivered, cancelled, active), so status is clear without relying on colour alone.")],
  outcome="A complete customer and driver app in Arabic, a component-based style guide, and a set of illustrations and posts the client used for launch."),
 dict(slug="kinas", name="Kinas", tag="Mobile app · Arabic & English", color="#1E7A3E", concept=False,
  summary="A bilingual app that turns planting trees and volunteering into something people can track, share and compete on.",
  meta=[("Client","Kinas, environmental initiative"),("Industry","Environment & volunteering"),("Platform","iOS & Android"),("My role","UX/UI designer, brand to UI"),("Language","Arabic and English"),("Delivered","Brand identity, wireframes, UI in two languages"),("Year","2023")],
  challenge="Kinas plants trees and runs volunteer programmes. They wanted people to see the trees they planted, request volunteer hours, and stay motivated over time. The app had to feel at home in Arabic and English, and be simple enough for first-time volunteers.",
  approach="I started with the brand: a green, earthy palette, tints for UI states and an icon set. From there I designed the core loop: scan a tree's QR code, see its details, log it to your profile, and climb the leaderboard. Every screen was built in English and then mirrored properly for Arabic.",
  steps=["Brand identity: logo use, palette, tints, iconography","User flows for onboarding, QR scan, volunteering","Wireframes for all core screens","High-fidelity UI in English","Full Arabic RTL version"],
  gallery=[("phones",["onboarding","home","qr","packages"],"Onboarding with the mission, the leaderboard home, QR scanning, and a tree's detail page."),("phones",["home2","profile"],"The Arabic home and the profile with volunteer-hour requests.")],
  extra=[],
  decisions=[("A reason to come back","A leaderboard of trees planted gives volunteers a simple, social goal on the home screen."),("Scan, don't search","Each tree has a QR code, so people reach its page in one step instead of searching a list."),("Real RTL, not a flip","The Arabic version was laid out on its own, with icons, numbers and navigation order checked for right-to-left reading.")],
  outcome="A brand system and a complete bilingual app design, ready for development in Arabic and English."),
 dict(slug="dukkanah", name="Dukkanah", tag="E-commerce · Responsive web", color="#2F4A3E", concept=False,
  summary="An online marketplace for artisanal, heritage-inspired products from the region, with customisable items and a fast checkout.",
  meta=[("Client","Dukkanah, UAE"),("Industry","E-commerce"),("Platform","Responsive website"),("My role","UX/UI designer"),("Delivered","Wireframes, UI, design system, account area"),("Year","2023")],
  challenge="Dukkanah sells handmade and heritage-inspired pieces, many of which can be customised. The store had to show craft and story like a boutique, while still letting people filter, compare and check out as quickly as a big marketplace.",
  approach="I wireframed the full shopping journey first: home, category, product, cart, a three-step checkout and the account area. Once the client approved the structure, I built a small design system (buttons, tags, labels, product cards) and designed every page on top of it.",
  steps=["Information architecture and approved wireframes","Design system: buttons, tags, labels, cards","Home, shop and product pages","Cart and three-step checkout","Account, orders, wishlist and empty states"],
  gallery=[("web",["home"],"Homepage: story-led hero, shop by category, and featured collections."),("web2",["shop","product"],"Shop grid with filters, and a product page with options, customisation and reviews."),("web",["checkout"],"Checkout in three clear steps, with saved locations and a live order summary.")],
  extra=[("wide","ds","The design system the store is built from.")],
  decisions=[("Three steps to pay","Shipping, payment and review, with progress always visible, so buyers know how far they are from done."),("Customisable at a glance","Products that can be personalised carry a 'Customizable' tag on the card, before the buyer opens the page."),("Built from components","A shared set of buttons, tags and cards kept dozens of pages consistent and quick for developers to build.")],
  outcome="A full responsive store design with its own component library, covering browsing, buying and the account area."),
 dict(slug="gifting", name="Gifting App", tag="Mobile app · Social gifting", color="#E94F97", concept=False,
  summary="A social gifting app where friends follow each other's occasions, build wish lists and split the cost of a gift.",
  meta=[("Industry","Social & e-commerce"),("Platform","iOS & Android"),("My role","UX/UI designer"),("Delivered","Wireframes, in-app UI, share and cash-fund flows")],
  challenge="Group gifts usually mean a chat thread, a spreadsheet and someone chasing payments. The client wanted an app that knows the occasions coming up, suggests gifts, and lets friends chip in without awkward money talk, including friends who don't have the app yet.",
  approach="I designed three connected flows: the in-app experience (events, calendar, marketplace, wish lists), sharing a gift outside the app, and adding money to a cash fund from a shared link. Splitting a gift got the most iteration: pay as you go, split equally, or set custom shares.",
  steps=["Wireframes for the full app","Events, calendar and contacts","Marketplace and product pages","Split-payment and cash-fund flows","Out-of-app share and pay flows"],
  gallery=[("phones",["home","market","split","calendar","detail"],"Home with upcoming events and cash funds, marketplace by occasion, splitting a gift, the shared calendar, and a friend's wish-list item.")],
  extra=[],
  decisions=[("Occasions drive everything","The home screen starts with friends' upcoming events, so the app tells you what's coming instead of waiting for you to remember."),("Three ways to split","Pay as you go, split equally or custom shares, with each person's amount visible on a slider."),("Works without the app","Friends can open a shared link and add to a gift or cash fund without signing up first.")],
  outcome="A complete app design with in-app, share and cash-fund flows, ready for development."),
 dict(slug="salis", name="Salis", tag="Website · Education", color="#F08A64", concept=False,
  summary="A warm, parent-friendly website for an Arabic school that teaches children through play.",
  meta=[("Client","Salis, via Upwork"),("Industry","Education"),("Platform","Responsive website"),("My role","UI designer"),("Year","2022"),("Delivered","Website UI in English and Arabic")],
  challenge="Salis teaches Arabic to children with a playful method. The site had to reassure parents, explain how the classes work, and make the first step, a free placement test, obvious and easy.",
  approach="I designed five pages around a parent's questions: Why Salis, Our Story, How to get started, and Contact. A soft coral and teal palette, real classroom photos and rounded shapes keep it friendly, while each page ends with a clear next step.",
  steps=["Page structure around parents' questions","Visual direction and component styles","Home, Why Salis, Our Story","Get Started journey and Contact","Arabic version of the pages"],
  gallery=[("web",["home"],"Homepage: the promise, why parents choose Salis, the method, and testimonials."),("web2",["why","start"],"Why Salis and the four-step Get Started page that leads to a free placement test.")],
  extra=[],
  decisions=[("Lead with the free test","'Book a placement test' is the first step on the Get Started page, so trying Salis costs a parent nothing."),("Show the classroom","Real photos of children learning do more for trust than illustrations or stock images."),("Answer before they ask","Fees, schedule and what happens after registering are on the page, not hidden behind a contact form.")],
  outcome="A five-page website in English with an Arabic version, designed for parents to understand the school and sign up."),
 dict(slug="aqar-bot", name="Aqar bot", tag="Mobile app & dashboard · Arabic", color="#34B233", concept=False,
  summary="A chat-first real-estate assistant for Saudi Arabia that connects buyers and sellers with licensed brokers, plus the dashboard that runs it.",
  meta=[("Industry","Real estate"),("Market","Saudi Arabia"),("Platform","iOS & Android, web dashboard"),("My role","UX/UI designer"),("Language","Arabic RTL"),("Delivered","Brand, mobile UI, admin dashboard"),("Year","2023")],
  challenge="Listing or finding a property usually means long forms and phone calls with brokers you don't know. Aqar bot wanted people to just say what they need, sell, buy or something else, and get matched with licensed brokers through a guided chat. The team behind it also needed one place to watch offers, requests, brokers and customers.",
  approach="I designed the app around a single conversation: three big choices on the welcome screen, a phone number and code to sign in, and a bot that asks the next question instead of showing a form. Brokers get their own side: a menu for their listings and a list of interest areas they can manage. On the web, I designed an Arabic admin dashboard with counts for each part of the business and a detail table for each.",
  steps=["Brand mark and green palette","Chat-first flow for selling and buying","Phone and code sign-in","Broker menu and areas of interest","Admin dashboard: overview, tables, reports"],
  gallery=[("phones",["splash","home","phone","otp"],"Welcome, the three starting choices in chat, and sign-in by phone and code."),("phones",["menu","interests"],"The broker's menu and the areas they cover."),("wide",["dash1"],"Dashboard overview: offers, requests, deals, customers and brokers, with activity over time.")],
  extra=[("wide","dash2","A detail table with filters, built for long lists of records."),("wide","dash3","Reports view with trends for each part of the business.")],
  decisions=[("Talk, don't fill in","Every flow starts as a chat with a few clear choices, so a seller never faces a long form on the first screen."),("Sign in with a phone","A phone number and a four-digit code is how people already sign in to apps in Saudi Arabia, so there's no password to forget."),("One overview for the team","The dashboard opens with a count for each part of the business, and every card leads to its full table.")],
  outcome="A complete Arabic app design for customers and brokers, and an admin dashboard for the team that runs it."),
 dict(slug="nojeeb", name="Nojeeb", tag="Mobile app & brand · Education", color="#1F3350", concept=False,
  summary="A homework-help app where students ask a question and get a verified answer from a real teacher, in text or video.",
  meta=[("Industry","Education"),("Platform","iOS & Android"),("My role","Brand and UX/UI designer"),("Users","Students and teachers"),("Delivered","Logo and brand guide, app UI for both sides")],
  challenge="Students want help fast, but they also want to trust the answer. Nojeeb pays teachers per answer, so the app had to make asking easy for students, make answering worth it for teachers, and keep coins, prices and earnings clear on both sides.",
  approach="I started with the brand: a mark built on a clear grid, its variations and colour rules. Then I designed the student flow from asking to rating: write the question, pick the subject and topic, choose a text or video answer, read it, and say whether it helped. Teachers get a question bank by subject and an earnings screen with what's available, pending and paid out.",
  steps=["Logo, construction grid, variations and colour rules","Onboarding and home","Ask a question: subject, topic, answer format","Answer, follow-up and rating","Question bank, coins and teacher earnings"],
  gallery=[("phones",["onb","home","add","format"],"Onboarding, the home screen, asking a question, and choosing a text or video answer."),("phones",["answered","rating","bank"],"Reading the answer, rating it, and the teacher's question bank by subject."),("phones",["coins","earn"],"Buying coins, and the teacher's earnings with every transaction listed.")],
  extra=[("wide","logo","The primary logo."),("wide","construction","The grid the mark is built on."),("wide","variations","Logo variations for different sizes and backgrounds."),("wide","colors","Rules for using the logo on colour.")],
  decisions=[("Price shown on the button","'Send question, 5 coins' puts the cost on the action itself, so nobody is surprised after they tap."),("Text or video, with the trade-off","Each answer format shows how long it takes, so students pick between speed and detail knowingly."),("Did this help?","Every answer ends with 'Yes, it's clear' or 'I still need help', which opens a follow-up instead of a dead end.")],
  outcome="A brand guide and a complete app design for students and teachers, covering asking, answering, payments and earnings."),
 dict(slug="pulse-iot", name="Pulse IoT", tag="IoT platform · Web & mobile · Design system", color="#1F2A44", concept=False,
  summary="A platform that lets engineers watch corrosion inside bridges, ports and tunnels in real time, on the web and on mobile, built on its own design system.",
  meta=[("Client","Pulse IoT Technologies, Dubai"),("Industry","IoT, infrastructure monitoring"),("Platform","Web app, mobile app"),("My role","Product designer, UX to UI"),("Delivered","Web and mobile app, design system in light and dark")],
  challenge="Pulse puts sensors inside concrete that report how fast the steel is corroding. The people reading that data are engineers and asset owners who look after many structures at once. They need to see what's wrong and where in a glance, set their own alert rules, and follow each alert until someone has dealt with it.",
  approach="I organised the product around the questions an engineer asks every morning: how are my structures doing, where is the problem, which sensor is it, and who is handling it. That became the dashboard, the map and heat chart, the device pages, and the alerts report. I designed the web app first, then the mobile version for checks on site, and built both from a design system with every component in light and dark.",
  steps=["Sign up, login and a three-step 'add device' setup","Dashboard: check-in summary, readings chart, heat chart","Map of every sensor with a live detail panel","Devices, events and alert reports with notes and owners","Mobile app and a design system in light and dark"],
  gallery=[("wide",["dash"],"The dashboard: devices, users and active alerts up top, then corrosion readings over time, a heat chart by time of day, and the latest readings."),("wide",["mapx"],"Every sensor on the map. Picking one opens its reading and latest notifications without leaving the map."),("web2",["devlist","devinfo"],"Devices with online and offline counts, and a device page with hardware and firmware details."),("web2",["events","reports"],"Events, where users set their own alert rules, and the alerts report with status, notes and actions."),("phones",["m-dash","m-map","m-devlist","m-reports","m-device"],"The mobile app for checks on site: dashboard, map, devices, alerts and a single device.")],
  extra=[("tall","adddev","Adding a sensor in three steps, with sensible defaults for readings and limits."),("wide","login","Login, with the product's promise on the right."),("wide","ds","The design system: colours, buttons, alerts and inputs."),("wide","themes","Every component in light and dark."),("wide","table","The data table, the component the platform leans on most.")],
  decisions=[("Status in the first row","The dashboard opens with devices online, users, and active alerts with a 'More details' button, so problems show before any chart."),("Map with context","Picking a sensor on the map opens its chart and latest notifications in a side panel, so users don't lose their place."),("Alerts that get closed","Each alert can be acknowledged, assigned to a user and given notes, so the team knows who is on it and what was done.")],
  outcome="A complete web and mobile product design, from sign-up to alert reports, and the design system the team builds new screens from."),
 dict(slug="metro-defits", name="Metro Defits", tag="Website redesign · Concept", color="#1B1F3C", concept=True,
  summary="A homepage redesign for a Melbourne strip-out contractor, built around getting a quote and showing proof of work.",
  meta=[("Type","Redesign concept"),("Industry","Construction services, Australia"),("Platform","Responsive website"),("My role","UX/UI design and HTML build"),("Delivered","Homepage design, desktop and mobile, built in HTML/CSS")],
  challenge="Builders and property managers who need a strip-out want three things fast: can you do my job, where have you done it, and how do I get a quote. The brief also came from an SEO specialist, so the page had to hit target keywords without reading like a keyword list.",
  approach="I put a short quote form in the first screen, beside a clear promise, then ordered the page by the questions a buyer asks: reviews, services, the work in action, projects across Melbourne, equipment, why choose us and certifications. I built it as a working HTML page with desktop and mobile layouts and several brand-colour variants.",
  steps=["Read the SEO brief and map keywords to sections","Section order by buyer questions","Desktop and mobile design","HTML/CSS build with a working form layout","Colour variants checked for contrast"],
  gallery=[("web",["home"],"The full homepage on desktop."),("phones",["mob0","mob1","mob2"],"The same page on mobile.")],
  extra=[],
  decisions=[("Quote in the first screen","The form sits beside the headline, so a ready buyer never has to scroll to ask for a price."),("Proof before pitch","Reviews and real project types come straight after the hero, before the long list of services."),("SEO that still reads well","The title, H1 and section headings carry the keywords, and the body copy is written for people.")],
  outcome="A redesign concept delivered as a working HTML homepage, with desktop and mobile layouts and PDF exports.", note="Concept work. Photos are licensed stand-ins, and reviews and figures are placeholders."),
 dict(slug="qeema-voice", name="Qeema Voice", tag="Website redesign · Concept · Arabic", color="#F2A21B", concept=True,
  summary="A redesign proposal for an Arabic voice-over marketplace, making it faster to hear, compare and book the right voice.",
  meta=[("Type","Redesign concept"),("Industry","Voice-over & audio"),("Platform","Responsive website, Arabic RTL"),("My role","UX/UI design and HTML build"),("Delivered","Homepage design, built in HTML/CSS")],
  challenge="People come to a voice-over marketplace to hear voices, not to read about them. The goal was a homepage where a visitor can pick a dialect, play a sample and start booking in seconds, while also introducing a new text-to-speech studio.",
  approach="I designed an Arabic-first page with a live voice player in the hero: tabs for human voices and the TTS studio, dialect chips (Saudi, Egyptian, Emirati, Levantine, Modern Standard), and a sample you can play straight away. Trust signals, services, pricing and FAQs follow in the order a buyer needs them.",
  steps=["Review the current site and the client's change list","Arabic-first information architecture","Hero player and dialect filters","Full homepage design, desktop and mobile","HTML/CSS build"],
  gallery=[("web",["home"],"The full homepage on desktop."),("phones",["mob0","mob1","mob2"],"The mobile layout, right-to-left.")],
  extra=[],
  decisions=[("Hear it in the hero","A playable sample and dialect filters in the first screen turn browsing into listening."),("Two products, one entry","Human voices and the TTS studio sit side by side as tabs, so neither hides the other."),("Built for Arabic","Typography, layout and number formatting were designed right-to-left from the start.")],
  outcome="A redesign proposal delivered as a working HTML homepage.", note="Concept work, not the live site."),
]

AUDIT = dict(slug="ux-audit", name="Children's clinic UX audit", tag="UX audit · Healthcare · UAE", color="#1B1F27", concept=False,
  summary="An evidence-backed audit of a children's therapy clinic website in Dubai, with a ranked fix list and a redesign brief.",
  meta=[("Client","Children's therapy clinic, Dubai (name withheld)"),("Industry","Healthcare"),("Platform","Website, desktop and mobile"),("My role","UX auditor"),("Year","2026"),("Delivered","Audit report, presentation, redesign brief")])

def nav(depth):
    r = "../" * depth
    return f'''<header class="nav" id="top">
    <div class="wrap nav__inner">
      <a href="{r}index.html" class="brand" aria-label="Ahmed El Ghul, home">
        <span class="brand__mark"><img src="{r}assets/logo-mark-dark.svg" width="36" height="30" alt=""><span class="tooltip" role="tooltip">UX/UI Product Designer</span></span>
        <span class="brand__name">Ahmed El Ghul</span>
      </a>
      <nav aria-label="Main"><ul class="nav__links">
        <li><a href="{r}index.html#about">About</a></li><li><a href="{r}index.html#work">Work</a></li>
        <li><a href="{r}index.html#services">Services</a></li><li><a href="{r}index.html#testimonials">Testimonials</a></li>
      </ul></nav>
      <a href="#contact" class="btn btn--dark btn--sm">Let's talk</a>
    </div>
  </header>'''

def head(title, desc, depth=1):
    r = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)} · Ahmed El Ghul</title>
  <meta name="description" content="{e(desc)}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Ahmed El Ghul">
  <meta property="og:title" content="{e(title)} · Ahmed El Ghul">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://ahmedelghuluxui-bot.github.io/Personal-Branding-/assets/og.png?v=2">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{r}favicon.ico?v=2" sizes="48x48">
  <link rel="icon" type="image/svg+xml" href="{r}assets/favicon.svg?v=2">
  <link rel="icon" type="image/png" sizes="32x32" href="{r}assets/favicon-32.png?v=2">
  <link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png?v=2">
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Tajawal:wght@500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{r}styles.css">
</head>
<body class="cs-page">
  <a class="skip" href="#main">Skip to content</a>
  {nav(depth)}'''

CONTACT = '''<section class="contact" id="contact">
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
        <form class="form" id="contact-form" action="https://formsubmit.co/ahmedelghuluxui@gmail.com" method="POST" novalidate>
          <div class="form__head"><h3>Tell me about your project</h3><p><svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg> Takes about a minute</p></div>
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
          <button class="btn btn--dark btn--lg btn--full" type="submit">Send message <svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/></svg></button>
          <p class="form__status" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>'''

FOOT = '''  <footer class="footer">
    <div class="wrap">
      <div class="footer__top">
        <div class="footer__brand">
          <img src="../assets/logo-mark-light.svg" width="56" height="46" alt="">
          <p class="footer__slogan">Complex ideas.<br>Simple screens.</p>
        </div>
        <nav class="footer__cols" aria-label="Footer">
          <div><p class="label">Site</p><ul><li><a href="../index.html#work">Work</a></li><li><a href="../index.html#about">About</a></li><li><a href="../index.html#services">Services</a></li><li><a href="../index.html#contact">Contact</a></li></ul></div>
          <div><p class="label">Connect</p><ul><li><a href="https://www.linkedin.com/in/ahmed-elghuluxuidesigner" rel="noopener">LinkedIn</a></li><li><a href="https://www.behance.net/ahmedghul" rel="noopener">Behance</a></li><li><a href="https://dribbble.com/ahmedelghuluxui" rel="noopener">Dribbble</a></li><li><a href="https://wa.me/970597741745?text=Hi%20Ahmed%2C%20I%20saw%20your%20portfolio%20and%20I%27d%20like%20to%20talk%20about%20a%20project." rel="noopener">WhatsApp</a></li><li><a href="mailto:ahmedelghuluxui@gmail.com">Email</a></li></ul></div>
          <div><p class="label">Hire me on</p><ul><li><a href="https://www.upwork.com/freelancers/~01b77cf8005a976f45" rel="noopener">Upwork</a></li><li><a href="https://www.fiverr.com/s/Emdkvmq" rel="noopener">Fiverr</a></li></ul></div>
        </nav>
      </div>
      <div class="footer__bottom">
        <p>© <span id="year">2026</span> Ahmed El Ghul</p>
        <p class="footer__time">Gaza <span id="gaza-time">--:--</span></p>
        <a href="#top" class="totop"><svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg> Back to top</a>
      </div>
    </div>
  </footer>
  <script src="../main.js"></script>
</body>
</html>
'''

def img(slug, n, alt, cls=""):
    return f'<img src="../assets/work/{slug}/{n}.webp" alt="{e(alt)}" loading="lazy" class="{cls}">'

def gallery_block(p, kind, names, caption):
    s = p["slug"]
    if kind == "phones":
        items = "".join(f'<li class="phone">{img(s,n,p["name"]+" screen")}</li>' for n in names)
        body = f'<ul class="phones phones--{len(names)}">{items}</ul>'
    elif kind == "web":
        body = f'<div class="browser"><span class="browser__bar" aria-hidden="true"><i></i><i></i><i></i><span>Scroll to see the full page</span></span><div class="browser__view" tabindex="0" role="region" aria-label="{e(p["name"])} full page, scrollable">{img(s,names[0],p["name"]+" page design")}</div></div>'
    elif kind == "web2":
        body = '<div class="browser-pair">' + "".join(f'<div class="browser"><span class="browser__bar" aria-hidden="true"><i></i><i></i><i></i></span><div class="browser__view browser__view--short" tabindex="0" role="region" aria-label="{e(p["name"])} page, scrollable">{img(s,n,p["name"]+" page design")}</div></div>' for n in names) + '</div>'
    elif kind == "wide":
        body = f'<div class="plate">{img(s,names[0],caption)}</div>'
    elif kind == "tall":
        body = f'<div class="plate plate--tall">{img(s,names[0],caption)}</div>'
    return f'<figure class="cs-fig">{body}<figcaption>{e(caption)}</figcaption></figure>'

def meta_html(meta):
    return "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in meta)

def page(p, nxt):
    s = p["slug"]
    gal = "".join(gallery_block(p, k, n, c) for k, n, c in p["gallery"])
    gal += "".join(gallery_block(p, k, [n], c) for k, n, c in p["extra"])
    steps = "".join(f"<li>{e(x)}</li>" for x in p["steps"])
    dec = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in p["decisions"])
    badge = '<span class="badge badge--dark">Concept</span>' if p["concept"] else ""
    note = f'<p class="cs-note">{e(p["note"])}</p>' if p.get("note") else ""
    return head(p["name"], p["summary"]) + f'''
  <main id="main" style="--c:{p["color"]}">
    <section class="cs-hero wrap">
      <a class="back" href="../index.html#work"><span aria-hidden="true">←</span> All work</a>
      <p class="label">{e(p["tag"])}</p>
      <h1>{e(p["name"])} {badge}</h1>
      <p class="cs-hero__lead">{e(p["summary"])}</p>
      <dl class="cs-meta">{meta_html(p["meta"])}</dl>
    </section>
    <div class="cs-cover wrap"><img src="../assets/work/{s}/cover.webp" alt="{e(p["name"])} key screens" width="1600" height="1200"></div>

    <section class="cs-section wrap cs-two">
      <div><p class="label">The challenge</p><p class="cs-big">{e(p["challenge"])}</p></div>
      <div><p class="label">My approach</p><p>{e(p["approach"])}</p><ol class="cs-steps">{steps}</ol></div>
    </section>

    <section class="cs-section cs-gallery" aria-label="Screens">
      <div class="wrap">{gal}</div>
    </section>

    <section class="cs-section wrap">
      <p class="label">Key decisions</p>
      <ul class="cs-decisions">{dec}</ul>
    </section>

    <section class="cs-section wrap cs-outcome">
      <p class="label">What I delivered</p>
      <p class="cs-big">{e(p["outcome"])}</p>
      {note}
    </section>

    <nav class="cs-next wrap" aria-label="Next project">
      <a href="{nxt["slug"]}.html" class="cs-next__link" style="--c:{nxt["color"]}">
        <span class="label">Next project</span>
        <span class="cs-next__name">{e(nxt["name"])} <span aria-hidden="true">→</span></span>
        <span class="cs-next__tag">{e(nxt["tag"])}</span>
      </a>
    </nav>
    {CONTACT}
  </main>
  {FOOT}'''

def audit_page(nxt):
    p = AUDIT
    findings = [("Critical","No way to book online; the only path was a phone call in office hours."),("Critical","Placeholder 'Lorem ipsum' posts live and indexed by Google on a healthcare site."),("Critical","On mobile, the hero text overlapped its button and the first tap-to-call link sat 8,705 px down the page."),("Major","No named clinicians, credentials or licence numbers anywhere."),("Major","Six core services hidden in a carousel, with no description of who each one helps."),("Accessibility","32 of 103 text elements failed WCAG colour contrast; brand yellow measured 1.50:1 on white.")]
    f = "".join(f'<li><span class="sev sev--{k.lower()}">{e(k)}</span><p>{e(t)}</p></li>' for k, t in findings)
    stats = [("18","issues found"),("4","critical"),("3","WCAG 2.2 failures"),("35","pages swept")]
    st = "".join(f'<div class="audit-stat"><span>{a}</span><p>{e(b)}</p></div>' for a, b in stats)
    brief = [("Booking","A 'Book a consultation' flow on every page, with click-to-call, WhatsApp, hours and response time."),("Trust","A team page with names, qualifications and licence numbers, and verified reviews."),("Mobile","A mobile-first layout with a sticky Call, WhatsApp and Book bar, 16 px text and 44 px targets."),("Accessibility","Colour rules for the brand palette, labelled forms, one H1 per page and alt text.")]
    b = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in brief)
    method = ["Every finding backed by a screenshot from the live site or a measured value","Desktop 1536 px and mobile 390 px, at true width","WCAG 2.2 AA, Nielsen's 10 heuristics, healthcare trust and conversion practice","Contrast, tap targets, labels, headings and load times measured with scripts, not estimated","A link sweep of all 35 internal pages"]
    m = "".join(f"<li>{e(x)}</li>" for x in method)
    return head(p["name"], p["summary"]) + f'''
  <main id="main" style="--c:{p["color"]}">
    <section class="cs-hero wrap">
      <a class="back" href="../index.html#work"><span aria-hidden="true">←</span> All work</a>
      <p class="label">{e(p["tag"])}</p>
      <h1>{e(p["name"])}</h1>
      <p class="cs-hero__lead">{e(p["summary"])}</p>
      <dl class="cs-meta">{meta_html(p["meta"])}</dl>
    </section>
    <div class="wrap"><div class="audit-cover">{st}</div></div>

    <section class="cs-section wrap cs-two">
      <div><p class="label">The challenge</p><p class="cs-big">The clinic's site has one job: help a worried parent find the right service and book a first appointment. It wasn't doing that, and the team wanted to know why, and whether to patch it or start again.</p></div>
      <div><p class="label">How I audited it</p><ol class="cs-steps">{m}</ol></div>
    </section>

    <section class="cs-section wrap">
      <p class="label">What I found</p>
      <h2 class="cs-h2">Six of the eighteen findings</h2>
      <ul class="findings">{f}</ul>
    </section>

    <section class="cs-section wrap">
      <p class="label">Recommendation</p>
      <p class="cs-big">Fix the urgent trust issues this week, then redesign and rebuild on a lighter, secure foundation. The problems were structural, so patching each one would cost close to a rebuild and still leave the risk.</p>
      <ul class="cs-decisions">{b}</ul>
    </section>

    <section class="cs-section wrap cs-outcome">
      <p class="label">What I delivered</p>
      <p class="cs-big">A written audit, a presentation for the clinic's owners, a ranked list of quick fixes, a redesign brief and a phased plan with the metrics to track.</p>
      <p class="cs-note">Client name withheld. Shared with details that identify the clinic removed.</p>
    </section>

    <nav class="cs-next wrap" aria-label="Next project">
      <a href="{nxt["slug"]}.html" class="cs-next__link" style="--c:{nxt["color"]}">
        <span class="label">Next project</span>
        <span class="cs-next__name">{e(nxt["name"])} <span aria-hidden="true">→</span></span>
        <span class="cs-next__tag">{e(nxt["tag"])}</span>
      </a>
    </nav>
    {CONTACT}
  </main>
  {FOOT}'''

ORDER = ['youmna', 'ux-audit', 'metro-defits', 'qeema-voice', 'nojeeb', 'pulse-iot', 'aqar-bot', 'twe', 'dukkanah', 'kinas', 'gifting', 'delivery', 'salis']  # newest first
_by = {p["slug"]: p for p in P + [AUDIT]}
ALL = [_by[k] for k in ORDER]
for i, p in enumerate(ALL):
    nxt = ALL[(i + 1) % len(ALL)]
    out = audit_page(nxt) if p is AUDIT else page(p, nxt)
    with open(os.path.join(ROOT, "work", p["slug"] + ".html"), "w") as fh:
        fh.write(out)
print("wrote", len(ALL), "pages")
