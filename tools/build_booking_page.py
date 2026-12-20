#!/usr/bin/env python3
"""Builds the booking pages (French: rendez-vous.html, English: book-a-meeting.html).
Every "book a meeting" button of the site leads here. The page shows ONE shared planning (Microsoft Bookings calendar of the
MEYVIN mailbox, SHARED below) in an iframe: the visitor picks a slot and either partner takes the appointment (staff selection
is left on "any employee"). No partner choice and no topic question on the site.
Run from the repository root, then: python3 tools/build_assets.py."""
import re, html, json
BASE = 'https://www.meyvin-experts.com/'
SHARED = 'https://bookings.cloud.microsoft/book/MEYVIN1@meyvin-experts.com/?ismsaljsauthenabled'
PAGES = {
 'fr': dict(file='rendez-vous.html', other='book-a-meeting.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR', home='index.html',
  title='Prendre rendez-vous — Meyvin', desc='Réservez un premier échange de 30 minutes, sans engagement, avec l’un des deux associés experts-comptables de Meyvin.',
  crumb='Prendre rendez-vous', eyebrow='Premier échange', h1='Prendre rendez-vous',
  lead='Un premier échange de 30 minutes, sans engagement, en visioconférence. Choisissez un créneau : selon votre projet, l’un des deux associés vous répond.',
  frame_title='Planning de réservation Meyvin',
  facts=['30 minutes, sans engagement', 'En visioconférence (Teams)', 'Confirmation par e-mail'],
  aside_h='Comment ça se passe', aside_p='Vous choisissez un créneau et vous indiquez en quelques mots votre projet. Un associé vous répond et vous confirme le rendez-vous par e-mail.',
  help='Une question avant de réserver ?', fallback='Le planning ne s’affiche pas ?', fallback_link='Ouvrir la page de réservation', host='Le planning est hébergé par Microsoft Bookings.', nojs='Accéder à la page de réservation'),
 'en': dict(file='book-a-meeting.html', other='rendez-vous.html', shell='accountant-for-smes-france.html', lang='en', locale='en_US', home='french-accountant-paris.html',
  title='Book a meeting — Meyvin', desc='Book a free first 30-minute conversation with one of the two chartered-accountant partners of Meyvin.',
  crumb='Book a meeting', eyebrow='First conversation', h1='Book a meeting',
  lead='A first 30-minute video conversation, free of obligation. Pick a time: depending on your project, one of the two partners will take it.',
  frame_title='Meyvin booking calendar',
  facts=['30 minutes, free of obligation', 'By video call (Teams)', 'Confirmation by email'],
  aside_h='How it works', aside_p='You pick a time and tell us briefly about your project. A partner takes your request and confirms the meeting by email.',
  help='A question before booking?', fallback='The calendar does not show?', fallback_link='Open the booking page', host='The calendar is hosted by Microsoft Bookings.', nojs='Open the booking page'),
}
def esc(t): return html.escape(t, quote=False)

def build(k):
    c = PAGES[k]
    shell = open(c['shell'], encoding='utf-8').read()
    ent = re.search(r'<script type="application/ld\+json" id="rb-schema-entity">.*?</script>', shell, re.S).group(0)
    b = shell[shell.index('<body'):]
    header = re.search(r'<header.*?</header>', b, re.S).group(0)
    footer = re.search(r'<footer class="footer".*?</footer>', b, re.S).group(0)
    if k == 'fr':
        header = re.sub(r'<input type="checkbox" id="lang-switch"[^>]*>', '<input type="checkbox" aria-label="Switch to English" onchange="window.location.href=&quot;%s&quot;">' % c['other'], header)
    else:
        header = re.sub(r'onchange="window\.location\.href=&quot;[^&]*&quot;"', 'onchange="window.location.href=&quot;%s&quot;"' % c['other'], header)
    url = BASE + c['file']
    fr_file = c['file'] if k == 'fr' else c['other']; en_file = c['file'] if k == 'en' else c['other']
    head = f'''<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(c['title'])}</title>
<meta name="description" content="{html.escape(c['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr" href="{BASE + fr_file}">
<link rel="alternate" hreflang="en" href="{BASE + en_file}">
<link rel="alternate" hreflang="x-default" href="{BASE + fr_file}">
<meta name="robots" content="noindex,follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="{c['locale']}">
<meta property="og:site_name" content="Meyvin">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(c['title'])}">
<meta property="og:description" content="{html.escape(c['desc'])}">
<meta property="og:image" content="{BASE}assets/og-meyvin.jpg">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/site.css?v=0">
{ent}
</head>
'''
    crumb = f'<nav class="breadcrumb da-crumb" aria-label="{"Fil d’Ariane" if k == "fr" else "Breadcrumb"}"><a href="{c["home"]}">{"Accueil" if k == "fr" else "Home"}</a> <span aria-hidden="true">/</span> <span aria-current="page">{esc(c["crumb"])}</span></nav>'
    hero = f'<section class="seo-hero"><div class="container seo-hero__inner">{crumb}<p class="eyebrow">{esc(c["eyebrow"])}</p><h1>{esc(c["h1"])}</h1><p class="seo-hero__lead">{esc(c["lead"])}</p></div></section>'
    facts = ''.join(f'<li>{esc(x)}</li>' for x in c['facts'])
    body = (f'<section class="section"><div class="container"><div class="rdv-embed" id="rdv">'
            f'<div class="rdv-embed__frame"><iframe class="rdv-frame" src="{SHARED}" title="{esc(c["frame_title"])}" referrerpolicy="strict-origin-when-cross-origin" allow=""></iframe></div>'
            f'<aside class="rdv-aside"><h2>{esc(c["aside_h"])}</h2><p>{esc(c["aside_p"])}</p><ul class="rdv-facts">{facts}</ul>'
            f'<p class="rdv-help">{esc(c["help"])} <a href="mailto:contact@meyvin-experts.com">contact@meyvin-experts.com</a> · <a href="tel:+33761534670">07 61 53 46 70</a></p>'
            f'<p class="rdv-fallback">{esc(c["fallback"])} <a href="{SHARED}" target="_blank" rel="noopener">{esc(c["fallback_link"])} ↗</a></p>'
            f'<p class="rdv-host">{esc(c["host"])}</p></aside>'
            f'<noscript><p><a class="btn btn--primary" href="{SHARED}">{esc(c["nojs"])}</a></p></noscript></div></div></section>')
    page = head + '<body><a class="skip" href="#contenu">' + ('Skip to content' if k == 'en' else 'Aller au contenu') + '</a>\n' + header + f'\n<main id="contenu">\n{hero}\n{body}\n</main>\n' + footer + '\n<script src="js/main.js"></script>\n</body>\n</html>\n'
    open(c['file'], 'w', encoding='utf-8').write(page)
    print('written', c['file'], len(page))

for k in PAGES: build(k)
