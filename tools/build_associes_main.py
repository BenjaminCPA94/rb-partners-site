#!/usr/bin/env python3
"""Rewrites the <main> of les-associes.html / the-partners.html (v4: short intro, one section per partner with the portrait
next to the text, practical contact details, related pages) and refreshes the meta description.
Run from the repository root: python3 tools/build_associes_main.py, then python3 tools/add_photos.py (photo of the "see also" cards).
CSS is css/cabinet.css (re-stamp its ?v= hash in the pages that link it after any change)."""
import re

BOOK = {'fr': 'rendez-vous.html', 'en': 'book-a-meeting.html'}   # + ?with=rachel | ?with=benjamin : opens that partner's own booking page

C = {
'fr': dict(
  file='les-associes.html', home='index.html', firm='les-associes.html', crumb_home='Accueil', crumb_firm='Le cabinet', crumb_here='Les associés',
  nav_label='Fil d’Ariane', h1='Les associés de Meyvin',
  lead='Rachel Illouz et Benjamin Haziza ont fondé Meyvin à Paris. Tous deux inscrits à l’Ordre des experts-comptables, ils suivent personnellement leurs clients. Dès le premier rendez-vous, vous échangez avec l’associé qui vous accompagnera.',
  persons=dict(
    rachel=dict(name='Rachel Illouz', first='Rachel', alt='Portrait de Rachel Illouz, associée expert-comptable',
      role='Associée, experte-comptable · Implantation en France et groupes internationaux',
      bio=['Avant de cofonder Meyvin, Rachel a accompagné, au sein de cabinets internationaux, des sociétés européennes, américaines et asiatiques qui s’implantaient en France.',
           'Chez Meyvin, elle travaille avec les dirigeants de filiales et leurs équipes au siège. Du choix de la structure à la première paie, elle les aide à organiser leur activité en France. Elle suit ensuite la comptabilité et la fiscalité de l’entité française et présente ses comptes à la maison mère, en français ou en anglais.',
           'Pour les entreprises et les particuliers qui ont également des obligations aux États-Unis, Rachel travaille avec le partenaire du <a href="pole-franco-americain.html">pôle franco-américain</a>, titulaire du diplôme américain de CPA.'],
      book='Prendre rendez-vous avec Rachel', li_text='Profil LinkedIn de Rachel', li='https://www.linkedin.com/in/rachel-illouz-42932b14a/',
      tel='33624126769', tel_disp='06 24 12 67 69', wa='Bonjour%20Rachel%2C%20je%20vous%20contacte%20depuis%20le%20site%20Meyvin.'),
    benjamin=dict(name='Benjamin Haziza', first='Benjamin', alt='Portrait de Benjamin Haziza, associé expert-comptable',
      role='Associé, expert-comptable · Entrepreneurs et dirigeants en France',
      bio=['Benjamin a débuté sa carrière chez Ernst &amp; Young, en audit auprès de grands comptes, avant de se tourner vers l’expertise comptable pour travailler directement avec les entrepreneurs.',
           'Chez Meyvin, il accompagne des indépendants, des professions libérales, des PME et des start-up. Ses clients le sollicitent aussi bien pour choisir la forme de leur société que pour fixer leur rémunération ou évaluer le coût d’une première embauche.',
           'Tout au long de l’année, il suit leurs comptes et leur trésorerie. Lorsqu’une décision se présente, il chiffre avec eux les différentes options.'],
      book='Prendre rendez-vous avec Benjamin', li_text='Profil LinkedIn de Benjamin', li='https://www.linkedin.com/in/benjamin-haziza-924981185/',
      tel='33761534670', tel_disp='07 61 53 46 70', wa='Bonjour%20Benjamin%2C%20je%20vous%20contacte%20depuis%20le%20site%20Meyvin.')),
  r_eyebrow='Pour aller plus loin', r_h2='Voir aussi', r_p='Trois pages pour mieux connaître le cabinet.',
  related=[('notre-approche.html', 'Notre approche', 'Quatre étapes, un même cabinet : créer, tenir, piloter, s’implanter.'),
           ('index.html#expertises', 'Nos missions', 'Six missions coordonnées par les mêmes associés.'),
           ('expert-comptable-international.html', 'Implantation en France', 'Un point d’entrée local pour les groupes étrangers.')],
  c_h2='Nous contacter', c_p='Un premier échange de 30 minutes, sans engagement, avec l’un des deux associés.', c_city='3 rue Jules Lefebvre, 75009 Paris', c_mail='E-mail',
  desc_old='Benjamin Haziza (création, indépendants, start-up) et Rachel Illouz (sociétés étrangères, implantation en France) : les deux associés de Meyvin.',
  desc_new='Rachel Illouz (implantation en France, groupes internationaux) et Benjamin Haziza (entrepreneurs et dirigeants en France) : les associés de Meyvin, à Paris.'),
'en': dict(
  file='the-partners.html', home='french-accountant-paris.html', firm='the-partners.html', crumb_home='Home', crumb_firm='The firm', crumb_here='The partners',
  nav_label='Breadcrumb', h1='The partners of Meyvin',
  lead='Rachel Illouz and Benjamin Haziza founded Meyvin in Paris. Both are registered with the Ordre des experts-comptables, and they follow their clients personally. From your first meeting, you speak with the partner who will work with you.',
  persons=dict(
    rachel=dict(name='Rachel Illouz', first='Rachel', alt='Portrait of Rachel Illouz, chartered accountant and partner',
      role='Partner, chartered accountant · Setting up in France and international groups',
      bio=['Before co-founding Meyvin, Rachel worked in international firms, supporting European, American and Asian companies setting up in France.',
           'At Meyvin, she works with the managers of subsidiaries and their teams at head office. From choosing the structure to the first payroll, she helps them organise their activity in France. She then follows the accounting and tax of the French entity and presents its accounts to the parent company, in French or in English.',
           'For companies and individuals who also have obligations in the United States, Rachel works with the partner of the <a href="us-france-desk.html">US–France desk</a>, who holds the US CPA qualification.'],
      book='Book a meeting with Rachel', li_text='Rachel on LinkedIn', li='https://www.linkedin.com/in/rachel-illouz-42932b14a/',
      tel='33624126769', tel_disp='06 24 12 67 69', wa='Hello%20Rachel%2C%20I%20am%20contacting%20you%20from%20the%20Meyvin%20website.'),
    benjamin=dict(name='Benjamin Haziza', first='Benjamin', alt='Portrait of Benjamin Haziza, chartered accountant and partner',
      role='Partner, chartered accountant · Entrepreneurs and business owners in France',
      bio=['Benjamin began his career at Ernst &amp; Young, auditing large corporate accounts, before moving into chartered accountancy to work directly with entrepreneurs.',
           'At Meyvin, he works with freelancers, liberal professionals, SMEs and start-ups. His clients turn to him to choose the legal form of their company, set their own pay or estimate the cost of a first hire.',
           'Throughout the year, he follows their accounts and cash flow. When a decision comes up, he works out the options with them in figures.'],
      book='Book a meeting with Benjamin', li_text='Benjamin on LinkedIn', li='https://www.linkedin.com/in/benjamin-haziza-924981185/',
      tel='33761534670', tel_disp='07 61 53 46 70', wa='Hello%20Benjamin%2C%20I%20am%20contacting%20you%20from%20the%20Meyvin%20website.')),
  r_eyebrow='Going further', r_h2='See also', r_p='Three pages to get to know the firm.',
  related=[('our-approach.html', 'Our approach', 'Four steps, one firm: launch, run, steer, land in France.'),
           ('french-accountant-paris.html#expertises', 'Our services', 'Six services coordinated by the same partners.'),
           ('international-accountant-france.html', 'Setting up in France', 'A local point of entry for foreign groups.')],
  c_h2='Contact us', c_p='A first 30-minute conversation, free of obligation, with one of the two partners.', c_city='3 rue Jules Lefebvre, 75009 Paris', c_mail='Email',
  desc_old='Benjamin Haziza (business creation, independents, start-ups) and Rachel Illouz (foreign companies, France market entry): Meyvin’s two partners.',
  desc_new='Rachel Illouz (setting up in France, international groups) and Benjamin Haziza (entrepreneurs and business owners in France): the partners of Meyvin, in Paris.'),
}

SVG = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'


def build(lang):
    c = C[lang]; P = c['persons']
    s = open(c['file'], encoding='utf-8').read()
    m0, m1 = s.index('<main'), s.index('</main>')
    rdv = lambda k: f'{BOOK[lang]}?with={k}'
    wa = lambda k, cls='cab-wa': f'<a class="{cls}" href="https://wa.me/{P[k]["tel"]}?text={P[k]["wa"]}" target="_blank" rel="noopener" aria-label="WhatsApp {P[k]["first"]}">{SVG}WhatsApp</a>'
    img = lambda k: (f'<img class="as-profile__img" src="assets/team/{k}.jpg" srcset="assets/team/{k}-480.jpg 480w, assets/team/{k}.jpg 900w" '
                     f'sizes="(max-width:760px) 70vw, 360px" width="900" height="900" alt="{P[k]["alt"]}" decoding="async">')
    intro = (f'<section class="as-intro"><div class="container">'
             f'<nav class="breadcrumb da-crumb" aria-label="{c["nav_label"]}"><a href="{c["home"]}">{c["crumb_home"]}</a> <span aria-hidden="true">/</span> '
             f'<a href="{c["firm"]}">{c["crumb_firm"]}</a> <span aria-hidden="true">/</span> <span aria-current="page">{c["crumb_here"]}</span></nav>'
             f'<h1>{c["h1"]}</h1><p class="as-intro__lead">{c["lead"]}</p></div></section>')
    def profile(k, mod=''):
        d = P[k]
        return (f'<section class="as-profile{mod}" id="{k}"><div class="container as-profile__grid">'
                f'<div class="as-profile__photo">{img(k)}</div>'
                f'<div class="as-profile__body"><h2>{d["name"]}</h2><p class="as-role">{d["role"]}</p>'
                f'<div class="as-bio">' + ''.join(f'<p>{x}</p>' for x in d['bio']) + '</div>'
                f'<div class="as-actions"><a class="btn btn--primary" href="{rdv(k)}" data-booking="{k}">{d["book"]}</a>'
                f'<a class="as-link" href="{d["li"]}" target="_blank" rel="noopener">{d["li_text"]} ↗</a></div></div></div></section>')
    related = (f'<section class="rb-related"><div class="container"><div class="rb-related__head"><div><p class="eyebrow">{c["r_eyebrow"]}</p><h2>{c["r_h2"]}</h2></div><p>{c["r_p"]}</p></div><div class="rb-related__grid">'
               + ''.join(f'<a class="rb-related__card" href="{h}"><small>0{i+1}</small><h3>{t}</h3><p>{p}</p></a>' for i, (h, t, p) in enumerate(c['related'])) + '</div></div></section>')
    row = lambda k: (f'<li><b>{P[k]["name"]}</b><span class="as-contact__row"><a href="tel:+{P[k]["tel"]}">{P[k]["tel_disp"]}</a>{wa(k)}</span></li>')
    contact = (f'<section class="as-contact"><div class="container as-contact__grid"><div class="as-contact__text"><h2>{c["c_h2"]}</h2><p>{c["c_p"]}</p></div>'
               f'<ul class="as-contact__list">{row("rachel")}{row("benjamin")}'
               f'<li><b>{c["c_mail"]}</b><a href="mailto:contact@meyvin-experts.com">contact@meyvin-experts.com</a></li>'
               f'<li><b>Paris</b><span>{c["c_city"]}</span></li></ul></div></section>')
    main = '<main id="contenu">\n' + '\n'.join([intro, profile('rachel'), profile('benjamin', ' as-profile--alt'), related, contact]) + '\n'
    s = s[:m0] + main + s[m1:]
    assert c['desc_old'] in s or c['desc_new'] in s, 'meta description not found'
    s = s.replace(c['desc_old'], c['desc_new'])
    # breadcrumb structured data: second item = the visible page name
    s, n = re.subn(r'("position":2,"name":")[^"]*(","item":"[^"]*' + re.escape(c['file']) + '")', lambda m: m.group(1) + c['crumb_here'] + m.group(2), s)
    assert n == 1, 'breadcrumb json-ld'
    open(c['file'], 'w', encoding='utf-8').write(s)

for l in C: build(l)
print('ok')
