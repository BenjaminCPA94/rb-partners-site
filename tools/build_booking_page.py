#!/usr/bin/env python3
"""Builds the booking pages (French: rendez-vous.html, English: book-a-meeting.html).
Every "book a meeting" button of the site leads here. The visitor picks a topic; the page then opens the matching partner's own
Microsoft Bookings page ("Réservations avec moi"), so the appointment lands in that partner's own calendar.
>>> The two personal booking links are set in LINKS below (script block of each page, generated from this file). <<<
While both are empty, the page forwards straight to the shared MEYVIN booking page (previous behaviour).
Run from the repository root, then: node tools/prerender_footer.js (needs a local server), python3 tools/build_assets.py."""
import re, html, json
BASE = 'https://benjamincpa94.github.io/rb-partners-site/'
SHARED = 'https://bookings.cloud.microsoft/book/MEYVIN1@meyvin-experts.com/?ismsaljsauthenabled'
LINKS = {'rachel': 'https://bookings.cloud.microsoft/bookwithme/user/cda4501f869e49fd9e12843e14503456@meyvin-experts.com/meetingtype/sy2dImtcaUqzu7Q2yk7_GA2?anonymous&ismsaljsauthenabled', 'benjamin': 'https://bookings.cloud.microsoft/bookwithme/user/76097a79c137416f80fff3340477264d@meyvin-experts.com/meetingtype/gTXh3zuDS0ycWsHJGiYOKw2?anonymous&ismsaljsauthenabled'}   # <-- paste each partner's personal booking link here (the 30-minute meeting)

PAGES = {
 'fr': dict(file='rendez-vous.html', other='book-a-meeting.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR', home='index.html',
  title='Prendre rendez-vous — Meyvin', desc='Réservez un premier échange de 30 minutes, sans engagement, avec Rachel Illouz ou Benjamin Haziza, associés experts-comptables de Meyvin.',
  crumb='Prendre rendez-vous', eyebrow='Premier échange', h1='Prendre rendez-vous',
  lead='Un premier échange de 30 minutes, sans engagement, en visioconférence. Indiquez votre sujet : nous vous orientons vers l’associé le mieux placé pour vous répondre.',
  h2='Quel est votre sujet ?',
  topics=[('rachel', 'Société étrangère qui s’implante en France'), ('rachel', 'Filiale d’un groupe international'), ('rachel', 'Société ou particulier américain : impôt américain, ITIN, société aux États-Unis'), ('rachel', 'Je souhaite échanger en anglais'),
          ('benjamin', 'Création d’entreprise'), ('benjamin', 'Indépendant ou profession libérale'), ('benjamin', 'Start-up'), ('benjamin', 'PME : comptabilité, fiscalité, paie'), ('benjamin', 'Autre question')],
  ui=dict(with_='Rendez-vous avec', facts=['30 minutes', 'En visio (Teams)', 'Confirmation par e-mail'], go='Voir les créneaux disponibles', note='La page de réservation s’ouvre dans un nouvel onglet. Une fois le créneau choisi, vous recevez une confirmation par e-mail.',
          noslot='Aucun créneau ne convient ?', see='Voir les disponibilités de', can_f='elle peut prendre ce premier échange.', can_m='il peut prendre ce premier échange.', or_='Ou contactez', direct='directement', call='téléphone', back='Changer de sujet', nojs='Accéder à la page de réservation'),
  names=dict(rachel='Rachel Illouz', benjamin='Benjamin Haziza'),
  pole=dict(rachel='Pôle international · Implantation en France', benjamin='Entrepreneurs et dirigeants en France'),
  role=dict(rachel='Associée · Experte-comptable', benjamin='Associé · Expert-comptable'), h2_eyebrow='Étape 1'),
 'en': dict(file='book-a-meeting.html', other='rendez-vous.html', shell='accountant-for-smes-france.html', lang='en', locale='en_US', home='french-accountant-paris.html',
  title='Book a meeting — Meyvin', desc='Book a free first 30-minute conversation with Rachel Illouz or Benjamin Haziza, the chartered-accountant partners of Meyvin.',
  crumb='Book a meeting', eyebrow='First conversation', h1='Book a meeting',
  lead='A first 30-minute video conversation, free of obligation. Tell us your topic: we direct you to the partner best placed to answer.',
  h2='What is your topic?',
  topics=[('rachel', 'Foreign company setting up in France'), ('rachel', 'Subsidiary of an international group'), ('rachel', 'American company or individual: US tax, ITIN, US company'),
          ('benjamin', 'Starting a company in France'), ('benjamin', 'Self-employed or liberal profession'), ('benjamin', 'Start-up'), ('benjamin', 'SME: accounting, tax, payroll'), ('rachel', 'Other question')],
  ui=dict(with_='Meeting with', facts=['30 minutes', 'By video call (Teams)', 'Confirmation by email'], go='See available times', note='The booking page opens in a new tab. Once you have chosen a time, you receive a confirmation by email.',
          noslot='No time that suits you?', see='See the availability of', can_f='she can take this first conversation.', can_m='he can take this first conversation.', or_='Or contact', direct='directly', call='call', back='Change topic', nojs='Open the booking page'),
  names=dict(rachel='Rachel Illouz', benjamin='Benjamin Haziza'),
  pole=dict(rachel='International desk · Setting up in France', benjamin='Entrepreneurs and business owners in France'),
  role=dict(rachel='Partner · Chartered accountant', benjamin='Partner · Chartered accountant'), h2_eyebrow='Step 1'),
}
TEL = {'rachel': '33624126769', 'benjamin': '33761534670'}
def esc(t): return html.escape(t, quote=False)

def build(k):
    c = PAGES[k]; ui = c['ui']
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
    def card(who):
        tl = ''.join(f'<button type="button" class="rdv-topic" data-who="{w}">{esc(t)}</button>' for w, t in c['topics'] if w == who)
        return (f'<article class="rdv-card"><div class="rdv-card__head"><img src="assets/team/{who}-480.jpg" width="480" height="480" alt="" loading="lazy" decoding="async">'
                f'<div><p class="rdv-card__pole">{esc(c["pole"][who])}</p><h2>{esc(c["names"][who])}</h2><p class="rdv-card__role">{esc(c["role"][who])}</p></div></div>'
                f'<div class="rdv-topics">{tl}</div></article>')
    facts = ''.join(f'<li>{esc(x)}</li>' for x in c['ui']['facts'])
    body = (f'<section class="section"><div class="container"><div class="rdv" id="rdv"><div class="rdv-choose"><div class="section__head"><p class="eyebrow">{esc(c["h2_eyebrow"])}</p><h2>{esc(c["h2"])}</h2></div>'
            f'<div class="rdv-cards">{card("rachel")}{card("benjamin")}</div><ul class="rdv-facts">{facts}</ul></div>'
            f'<div class="rdv-panel" id="rdv-panel" hidden></div>'
            f'<noscript><p><a class="btn btn--primary" href="{SHARED}">{esc(ui["nojs"])}</a></p></noscript></div></div></section>')
    cfg = json.dumps({'links': LINKS, 'shared': SHARED, 'names': c['names'], 'tel': TEL, 'ui': ui, 'lang': k}, ensure_ascii=False)
    script = '''<script>
(function () {
  var C = %s;
  var L = C.links, rl = L.rachel || C.shared, bl = L.benjamin || C.shared;
  // Personal links not set up yet: forward straight to the shared booking page.
  if (rl === bl) { location.replace(rl); return; }
  var panel = document.getElementById('rdv-panel'), choose = document.querySelector('.rdv-choose'), U = C.ui;
  function first(n) { return n.split(' ')[0]; }
  function show(who) {
    var other = who === 'rachel' ? 'benjamin' : 'rachel', url = who === 'rachel' ? rl : bl, tel = C.tel[who];
    var otherF = other === 'rachel' ? U.can_f : U.can_m;
    panel.innerHTML = '<div class="rdv-panel__ph"><img src="assets/team/' + who + '-480.jpg" width="480" height="480" alt="' + C.names[who] + '"></div><div class="rdv-panel__body"><h2>' + U.with_ + ' ' + C.names[who] + '</h2><ul>' + U.facts.map(function (f) { return '<li>' + f + '</li>'; }).join('') + '</ul>' +
      '<a class="btn btn--primary" href="' + url + '" target="_blank" rel="noopener">' + U.go + ' ↗</a><p class="rdv-note">' + U.note + '</p>' +
      '<p class="rdv-alt">' + U.noslot + ' <button type="button" data-who="' + other + '">' + U.see + ' ' + first(C.names[other]) + '</button> : ' + otherF + ' ' + U.or_ + ' ' + first(C.names[who]) + ' ' + U.direct + ' : ' +
      '<a href="tel:+' + tel + '">' + U.call + '</a> · <a href="https://wa.me/' + tel + '" target="_blank" rel="noopener">WhatsApp</a>.</p>' +
      '<p><button type="button" class="rdv-back">' + U.back + '</button></p></div>';
    panel.hidden = false; choose.hidden = true; panel.scrollIntoView({ block: 'nearest' });
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-who]'); if (t) { show(t.getAttribute('data-who')); return; }
    if (e.target.closest('.rdv-back')) { panel.hidden = true; choose.hidden = false; }
  });
  var q = new URLSearchParams(location.search).get('with');
  if (q === 'rachel' || q === 'benjamin') show(q);
})();
</script>''' % cfg
    page = head + '<body><a class="skip" href="#contenu">' + ('Skip to content' if k == 'en' else 'Aller au contenu') + '</a>\n' + header + f'\n<main id="contenu">\n{hero}\n{body}\n</main>\n' + footer + '\n<script src="js/main.js"></script>\n' + script + '\n</body>\n</html>\n'
    open(c['file'], 'w', encoding='utf-8').write(page)
    print('written', c['file'], len(page))

for k in PAGES: build(k)
