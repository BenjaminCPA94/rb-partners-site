#!/usr/bin/env python3
"""Builds the two US-focused pages (French: pole-franco-americain.html, English: us-france-desk.html).
Shell (header, footer, entity JSON-LD) is taken from an existing page of the same language; the content is below.
Run from the repository root, then: python3 tools/da_crumbs.py (not needed: breadcrumb is written here),
node tools/prerender_footer.js (header + footer snapshot), python3 tools/build_sitemap.py, tools/build_llms_full.py."""
import re, json, html
BASE = 'https://benjamincpa94.github.io/rb-partners-site/'
BOOK = 'https://bookings.cloud.microsoft/book/MEYVIN1@meyvin-experts.com/?ismsaljsauthenabled'
PAGES = {
 'fr': dict(file='pole-franco-americain.html', other='us-france-desk.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR',
  title='Pôle franco-américain : clients américains en France — Meyvin',
  desc="Clients américains en France : création de société et implantation avec Meyvin, fiscalité américaine (IRPP) et société américaine avec notre partenaire CPA.",
  home='index.html', intl='expert-comptable-international.html', crumb=('Accueil', 'International', 'Pôle franco-américain'),
  eyebrow='Pôle franco-américain',
  h1="Franco-américain : une équipe en France, un partenaire pour les États-Unis.",
  lead="Vous avez un projet ou des obligations des deux côtés de l'Atlantique ? Meyvin vous accompagne en France, avec l'appui d'un partenaire, expert-comptable français titulaire du diplôme américain de CPA, pour la partie américaine.",
  cta='Parler à un associé', mail='Écrire à Meyvin',
  s1=('À qui nous nous adressons', "Clients américains : de la création de société à la fiscalité.",
      "Nous accueillons les clients américains qui souhaitent créer une société, s'implanter ou s'organiser en France, en français comme en anglais. Pour la partie américaine, nous travaillons avec un partenaire : un expert-comptable français, titulaire du diplôme américain de CPA (Certified Public Accountant)."),
  s2=('Qui fait quoi', "Un travail d'équipe : chacun son périmètre.",
      [('Meyvin · en France', 'La partie française', ["Création de la société en France", "Implantation et organisation de l'activité en France", "Comptabilité, fiscalité française et paie", "Reporting en français et en anglais"]),
       ('Notre partenaire · aux États-Unis', 'La partie américaine', ["Création de société aux États-Unis", "Impôt américain sur le revenu des personnes physiques (IRPP américain)"])],
      "Notre partenaire est un expert-comptable français titulaire du diplôme américain de CPA. Les deux volets sont coordonnés entre nous : c'est un travail d'équipe."),
  s3=('Notre façon de travailler', "Un premier échange, puis un cadre clair.",
      [('01', "Un premier échange", "Un échange avec un associé pour comprendre votre situation, des deux côtés de l'Atlantique. Sans engagement."),
       ('02', "Une proposition écrite", "Vous recevez une proposition qui décrit les travaux, leur fréquence et les honoraires correspondants."),
       ('03', "Chacun son périmètre", "Meyvin pour la France, notre partenaire pour les États-Unis, avec une coordination d'ensemble.")]),
  s4=('Questions fréquentes', "Franco-américain : vos questions.",
      [("Pouvez-vous accompagner un client américain qui s'implante en France ?", "Oui. Nous accompagnons la création de la société et son organisation en France : comptabilité, fiscalité et paie françaises. Les échanges se font en français ou en anglais."),
       ("Qui s'occupe de ma fiscalité américaine ?", "Notre partenaire, un expert-comptable français titulaire du diplôme américain de CPA (Certified Public Accountant), prend en charge la fiscalité américaine, notamment l'impôt américain sur le revenu des personnes physiques. Meyvin s'occupe de la partie française."),
       ("Qui crée ma société : en France, aux États-Unis ?", "En France, Meyvin crée la société et organise son fonctionnement. Aux États-Unis, la création de société est prise en charge par notre partenaire."),
       ("Meyvin est-il un cabinet américain ?", "Non. Meyvin est un cabinet d'expertise comptable à Paris. La partie américaine est assurée par notre partenaire, expert-comptable français titulaire du diplôme américain de CPA."),
       ("Peut-on échanger en anglais ?", "Oui. Les échanges se font en français ou en anglais.")]),
  ctaH="Parlons de votre projet franco-américain.", ctaP="Un premier échange pour comprendre votre situation, des deux côtés de l'Atlantique.", svc="Accompagnement franco-américain : création de société, implantation en France et fiscalité américaine",
 ),
 'en': dict(file='us-france-desk.html', other='pole-franco-americain.html', shell='accountant-for-smes-france.html', lang='en', locale='en_US',
  title='US–France Desk: American Clients in France — Meyvin',
  desc="American clients in France: company creation and set-up with Meyvin; US tax and US company creation with our partner, a French CPA.",
  home='french-accountant-paris.html', intl='international-accountant-france.html', crumb=('Home', 'International', 'US–France desk'),
  eyebrow='US–France desk',
  h1="US–France: a team in France, a partner for the United States.",
  lead="Do you have a project or obligations on both sides of the Atlantic? Meyvin supports you in France, with the help of a partner, a French chartered accountant who holds the US CPA qualification, for the American side.",
  cta='Talk to a partner', mail='Write to Meyvin',
  s1=('Who we work with', "American clients: from company creation to tax.",
      "We welcome American clients who want to create a company, set up or get organised in France, in French or in English. For the American side we work with a partner: a French chartered accountant who holds the US CPA (Certified Public Accountant) qualification."),
  s2=('Who does what', "A team effort: each with their own scope.",
      [('Meyvin · in France', 'The French side', ["Company creation in France", "Setting up and organising your activity in France", "French accounting, tax and payroll", "Reporting in French and in English"]),
       ('Our partner · in the United States', 'The American side', ["Company creation in the United States", "US individual income tax"])],
      "Our partner is a French chartered accountant who holds the US CPA qualification. The two sides are coordinated between us: it is a team effort."),
  s3=('How we work', "A first conversation, then a clear framework.",
      [('01', "A first conversation", "A conversation with a partner to understand your situation on both sides of the Atlantic. No commitment."),
       ('02', "A written proposal", "You receive a proposal describing the work, its frequency and the corresponding fees."),
       ('03', "Each with their own scope", "Meyvin for France, our partner for the United States, with overall coordination.")]),
  s4=('Frequently asked questions', "US–France: your questions.",
      [("Can you support an American client setting up in France?", "Yes. We help create the company and organise it in France: French accounting, tax and payroll. Discussions can be held in French or in English."),
       ("Who handles my US tax?", "Our partner, a French chartered accountant who also holds the US CPA (Certified Public Accountant) qualification, handles US tax, including US individual income tax. Meyvin takes care of the French side."),
       ("Who creates my company: in France, in the United States?", "In France, Meyvin creates the company and organises how it runs. In the United States, company creation is handled by our partner."),
       ("Is Meyvin an American firm?", "No. Meyvin is an accounting firm in Paris. The American side is handled by our partner, a French chartered accountant who holds the US CPA qualification."),
       ("Can we talk in English?", "Yes. Discussions can be held in French or in English.")]),
  ctaH="Let's talk about your US–France project.", ctaP="A first conversation to understand your situation on both sides of the Atlantic.", svc="US–France support: company creation, setting up in France and US tax",
 ),
}
def esc(t): return html.escape(t, quote=False)
def build(k):
    c = PAGES[k]; o = PAGES['en' if k == 'fr' else 'fr']
    shell = open(c['shell'], encoding='utf-8').read()
    ent = re.search(r'<script type="application/ld\+json" id="rb-schema-entity">.*?</script>', shell, re.S).group(0)
    b = shell[shell.index('<body'):]
    header = re.search(r'<header.*?</header>', b, re.S).group(0)
    footer = re.search(r'<footer class="footer".*?</footer>', b, re.S).group(0)
    if k == 'fr':
        header = re.sub(r'<input type="checkbox" id="lang-switch"[^>]*>', '<input type="checkbox" aria-label="Switch to English" onchange="window.location.href=&quot;%s&quot;">' % c['other'], header)
    else:
        header = re.sub(r'onchange="window\.location\.href=&quot;[^&]*&quot;"', 'onchange="window.location.href=&quot;%s&quot;"' % c['other'], header)
    url = BASE + c['file']; ourl = BASE + c['other']
    faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['s4'][2]]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": c['svc'], "url": url, "inLanguage": c['lang'],
           "provider": {"@type": "AccountingService", "name": "Meyvin", "url": BASE}, "areaServed": [{"@type": "Country", "name": "France"}, {"@type": "Country", "name": "United States"}],
           "audience": {"@type": "Audience", "audienceType": "American clients"}, "description": c['desc']}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": c['crumb'][0], "item": BASE + c['home']}, {"@type": "ListItem", "position": 2, "name": c['crumb'][1], "item": BASE + c['intl']},
        {"@type": "ListItem", "position": 3, "name": c['crumb'][2], "item": url}]}
    alt = f'''<link rel="alternate" hreflang="fr" href="{BASE + (c['file'] if k == 'fr' else c['other'])}">
<link rel="alternate" hreflang="en" href="{BASE + (c['file'] if k == 'en' else c['other'])}">
<link rel="alternate" hreflang="x-default" href="{BASE + PAGES['fr']['file']}">'''
    alttxt = 'Meyvin — expertise comptable, Paris & international' if k == 'fr' else 'Meyvin — French accounting firm, Paris & international'
    head = f'''<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(c['title'])}</title>
<meta name="description" content="{html.escape(c['desc'])}">
<link rel="canonical" href="{url}">
{alt}
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta property="og:type" content="website">
<meta property="og:locale" content="{c['locale']}">
<meta property="og:site_name" content="Meyvin">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(c['title'])}">
<meta property="og:description" content="{html.escape(c['desc'])}">
<meta property="og:image" content="{BASE}assets/og-meyvin.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alttxt}">
<meta name="twitter:image" content="{BASE}assets/og-meyvin.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/site.css?v=0">
<script type="application/ld+json" id="rb-schema-main">{json.dumps(svc, ensure_ascii=False, separators=(',', ':'))}</script>
<script type="application/ld+json" id="rb-schema-faq">{json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": c['lang'], "mainEntity": faq}, ensure_ascii=False, separators=(',', ':'))}</script>
{ent}
<script type="application/ld+json" id="rb-schema-breadcrumb">{json.dumps(crumbs, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
'''
    e1, h1s, p1 = c['s1']; e2, h2s, cols, note = c['s2']; e3, h3s, steps = c['s3']; e4, h4s, qa = c['s4']
    crumb = f'<nav class="breadcrumb da-crumb" aria-label="{"Fil d’Ariane" if k == "fr" else "Breadcrumb"}"><a href="{c["home"]}">{c["crumb"][0]}</a> <span aria-hidden="true">/</span> <a href="{c["intl"]}">{c["crumb"][1]}</a> <span aria-hidden="true">/</span> <span aria-current="page">{c["crumb"][2]}</span></nav>'
    cols_html = ''.join(f'<article><span class="intl-publics__tag">{esc(t)}</span><h3>{esc(h)}</h3><ul class="us-list">{"".join(f"<li>{esc(x)}</li>" for x in items)}</ul></article>' for t, h, items in cols)
    steps_html = ''.join(f'<article class="us-step"><span>{n}</span><h3>{esc(t)}</h3><p>{esc(p)}</p></article>' for n, t, p in steps)
    faq_html = ''.join(f'<details class="faq-item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in qa)
    main = f'''<main id="contenu">
<section class="seo-hero"><div class="container seo-hero__inner">{crumb}<p class="eyebrow">{esc(c['eyebrow'])}</p><h1>{esc(c['h1'])}</h1><p class="seo-hero__lead">{esc(c['lead'])}</p><div class="seo-hero__actions"><a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener" data-booking="general">{esc(c['cta'])}</a></div></div></section>
<section class="section"><div class="container"><div class="section__head"><p class="eyebrow">{esc(e1)}</p><h2>{esc(h1s)}</h2></div><p class="us-lead">{esc(p1)}</p></div></section>
<section class="section section--cream intl-publics"><div class="container"><div class="section__head"><p class="eyebrow">{esc(e2)}</p><h2>{esc(h2s)}</h2></div><div class="intl-publics__grid">{cols_html}</div><p class="us-note">{esc(note)}</p></div></section>
<section class="section"><div class="container"><div class="section__head"><p class="eyebrow">{esc(e3)}</p><h2>{esc(h3s)}</h2></div><div class="us-steps">{steps_html}</div></div></section>
<section class="section section--cream intl-faq"><div class="container faq-wrap"><div class="section__head"><p class="eyebrow">{esc(e4)}</p><h2>{esc(h4s)}</h2></div><div class="faq-list">{faq_html}</div></div></section>
<section class="expertise-cta"><div class="container"><h2>{esc(c['ctaH'])}</h2><p>{esc(c['ctaP'])}</p><a href="{BOOK}" target="_blank" rel="noopener" class="btn btn--primary" data-booking="general">{esc(c['cta'])}</a><a href="mailto:contact@meyvin.fr" class="btn btn--ghost">{esc(c['mail'])}</a></div></section>
</main>
'''
    page = head + '<body>\n' + header + '\n' + main + footer + '\n<script src="js/main.js"></script>\n</body>\n</html>\n'
    open(c['file'], 'w', encoding='utf-8').write(page)
    print('written', c['file'], len(page))
for k in PAGES: build(k)
