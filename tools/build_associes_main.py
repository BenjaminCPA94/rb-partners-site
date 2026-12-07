#!/usr/bin/env python3
"""Rewrites the <main> of les-associes.html / the-partners.html (copy + layout, v3: portraits hero, poles band, one profile section per partner, contact block).
Run: python3 tools/build_associes_main.py  (then tools/build_assets.py is not needed: CSS is css/cabinet.css)."""
import re

BOOK = 'https://bookings.cloud.microsoft/book/MEYVIN1@meyvin-experts.com/?ismsaljsauthenabled'

C = {
'fr': dict(
  file='les-associes.html', home='index.html', firm='les-associes.html', crumb_home='Accueil', crumb_firm='Le cabinet', crumb_here='Les associés',
  nav_label='Fil d’Ariane', eyebrow='Le cabinet',
  h1='Rachel Illouz et Benjamin Haziza, associés experts-comptables.',
  lead='Deux pôles : <b>Benjamin</b> accompagne les entrepreneurs franco-français ; <b>Rachel</b> accompagne l’implantation en France des sociétés étrangères et des sociétés ou particuliers américains. Vous échangez <b>directement</b> avec l’associé qui suit votre dossier, en <b>français ou en anglais</b>.',
  book='Réserver un premier échange',
  assure=['Experts-comptables inscrits à l’Ordre', 'Français & anglais', 'Un interlocuteur dédié'],
  w_h2='Le cabinet',
  w_p=['Meyvin est un cabinet d’expertise comptable fondé et dirigé par Rachel Illouz et Benjamin Haziza. Benjamin a débuté sa carrière chez Ernst &amp; Young, en audit ; Rachel a exercé dans des cabinets internationaux. Ils suivent eux-mêmes chaque dossier.',
       'Deux associés, deux pôles bien distincts : Benjamin est l’associé des entrepreneurs et dirigeants en France (créateurs d’entreprise, indépendants, start-up) ; Rachel est l’associée de l’implantation en France (sociétés étrangères, sociétés et particuliers américains).',
       'Vous avez un interlocuteur identifié, qui connaît votre dossier et qui vous répond.'],
  values=[('Un interlocuteur direct', 'Vous parlez à l’associé qui suit votre dossier, sans chaîne d’intermédiaires.'),
          ('Deux pôles complémentaires', 'Les entrepreneurs en France d’un côté, l’implantation en France de l’autre.'),
          ('Français &amp; anglais', 'Échanges et reporting en français ou en anglais, y compris avec votre siège à l’étranger.'),
          ('Des outils connectés', 'Pennylane et Silae : une comptabilité à jour tout au long de l’année.')],
  persons=dict(
    rachel=dict(name='Rachel Illouz', role='Associée · Expert-comptable', alt='Portrait de Rachel Illouz, associée',
      pole='Pôle international · Implantation en France',
      promise='Elle accompagne les sociétés et les particuliers étrangers qui s’installent en France.',
      bio='Rachel a exercé dans des cabinets internationaux, auprès de sociétés européennes, américaines et asiatiques qui s’implantaient en France. Elle connaît les questions d’une maison mère : quelle structure choisir, qui fait quoi sur place, comment rendre compte de la filiale au siège. Elle est votre interlocutrice pour la comptabilité, la fiscalité et la paie de votre entité française, en français comme en anglais.',
      scope_h='Elle vous accompagne sur',
      scope=['Votre implantation : filiale, succursale ou bureau de liaison', 'Comptabilité, fiscalité et TVA de votre entité française', 'Paie et obligations sociales des équipes en France', 'Reporting vers le siège, en français et en anglais', 'Coordination avec vos équipes et conseils à l’étranger', 'Les sociétés et particuliers américains : implantation en France, avec le <a href="pole-franco-americain.html">pôle franco-américain</a>'],
      for_h='Pour vous si vous êtes', tags=['Société étrangère', 'Filiale d’un groupe', 'Bureau de liaison', 'Société ou particulier américain'],
      path=[('Cabinets d’expertise comptable internationaux', 'Accompagnement de sociétés européennes, américaines et asiatiques qui s’implantent et se développent en France.'), ('Meyvin', 'Associée, expert-comptable inscrite au tableau de l’Ordre.')], edu='ENOES, l’école de l’expertise comptable et de l’audit',
      title='Expert-comptable inscrite au tableau de l’Ordre', langs='Français, anglais',
      call='Appeler Rachel', tel='33624126769', wa='Bonjour%20Rachel%2C%20je%20vous%20contacte%20depuis%20le%20site%20Meyvin.', li='https://www.linkedin.com/in/rachel-illouz-42932b14a/'),
    benjamin=dict(name='Benjamin Haziza', role='Associé · Expert-comptable', alt='Portrait de Benjamin Haziza, associé',
      pole='Pôle franco-français',
      promise='Il accompagne les dirigeants et entrepreneurs en France, de la création de la société au suivi quotidien.',
      bio='Benjamin a débuté chez Ernst &amp; Young, en audit auprès de grands comptes, avant de se tourner vers l’expertise comptable et l’accompagnement des entrepreneurs. Il suit aujourd’hui des créateurs d’entreprise, des indépendants, des professions libérales et des start-up, du choix de la structure jusqu’au pilotage au quotidien : comptabilité, fiscalité, paie et trésorerie.',
      scope_h='Il vous accompagne sur',
      scope=['La création de votre société : choix de la structure et formalités', 'Comptabilité, TVA et déclarations fiscales', 'Pilotage : tableaux de bord et suivi de trésorerie', 'Votre rémunération et celle de vos associés', 'La structuration financière de votre croissance', 'La paie et les obligations sociales, dès la première embauche'],
      for_h='Pour vous si vous êtes', tags=['Créateur d’entreprise', 'Indépendant', 'Profession libérale', 'Start-up'],
      path=[('Ernst &amp; Young (EY)', 'Audit de grands comptes.'), ('Expertise comptable', 'Accompagnement d’entrepreneurs, d’indépendants et de start-up.'), ('Meyvin', 'Associé, expert-comptable inscrit au tableau de l’Ordre.')], edu='',
      title='Expert-comptable inscrit au tableau de l’Ordre', langs='Français, anglais',
      call='Appeler Benjamin', tel='33761534670', wa='Bonjour%20Benjamin%2C%20je%20vous%20contacte%20depuis%20le%20site%20Meyvin.', li='https://www.linkedin.com/in/benjamin-haziza-924981185/')),
  f_title='Titre', f_lang='Langues', f_edu='Formation', path_h='Parcours', linkedin='LinkedIn ↗',
  m_eyebrow='Qui contacter ?', m_h2='Selon votre situation, un associé vous accompagne.',
  match=[('Je crée mon entreprise', 'Votre interlocuteur : Benjamin Haziza', '#benjamin', 'Voir le profil'),
         ('Indépendant ou profession libérale', 'Votre interlocuteur : Benjamin Haziza', '#benjamin', 'Voir le profil'),
         ('Start-up en croissance', 'Votre interlocuteur : Benjamin Haziza', '#benjamin', 'Voir le profil'),
         ('Société étrangère qui s’implante en France', 'Votre interlocutrice : Rachel Illouz', '#rachel', 'Voir le profil'),
         ('Filiale française d’un groupe', 'Votre interlocutrice : Rachel Illouz', '#rachel', 'Voir le profil'),
         ('Société ou particulier américain en France', 'Rachel Illouz, avec le pôle franco-américain', 'pole-franco-americain.html', 'Voir le pôle')],
  r_eyebrow='Pour aller plus loin', r_h2='Voir aussi', r_p='Trois pages pour mieux connaître le cabinet.',
  related=[('notre-approche.html', 'Notre approche', 'Quatre étapes, un même cabinet : créer, tenir, piloter, s’implanter.'),
           ('index.html#missions', 'Nos missions', 'Six missions coordonnées par les mêmes associés.'),
           ('expert-comptable-international.html', 'Implantation en France', 'Un point d’entrée local pour les groupes étrangers.')],
  cta_h2='Parlons de votre projet.', cta_p='Un premier échange de 30 minutes, sans engagement, directement avec l’associé qui vous accompagnera.',
  desc_old='Rachel Illouz (international, implantation en France) et Benjamin Haziza (start-up, entrepreneurs, indépendants) : les deux associés du cabinet Meyvin à Paris.',
  desc_new='Benjamin Haziza (création, indépendants, start-up) et Rachel Illouz (sociétés étrangères, implantation en France) : les deux associés de Meyvin.'),
'en': dict(
  file='the-partners.html', home='french-accountant-paris.html', firm='the-partners.html', crumb_home='Home', crumb_firm='The firm', crumb_here='The partners',
  nav_label='Breadcrumb', eyebrow='The firm',
  h1='Rachel Illouz and Benjamin Haziza, partners and chartered accountants.',
  lead='Two desks: <b>Benjamin</b> supports French entrepreneurs; <b>Rachel</b> supports foreign companies and American companies or individuals setting up in France. You deal <b>directly</b> with the partner who follows your file, in <b>French or in English</b>.',
  book='Book a first conversation',
  assure=['Chartered accountants registered with the Ordre', 'French & English', 'A dedicated contact'],
  w_h2='The firm',
  w_p=['Meyvin is an accounting firm founded and run by Rachel Illouz and Benjamin Haziza. Benjamin began his career at Ernst &amp; Young, in audit; Rachel worked in international firms. They follow each file themselves.',
       'Two partners, two clearly distinct areas: Benjamin is the partner for business owners in France (founders, self-employed professionals, start-ups); Rachel is the partner for setting up in France (foreign companies and American companies or individuals).',
       'You have an identified contact who knows your file and who answers.'],
  values=[('A direct contact', 'You speak to the partner who follows your file, with no chain of intermediaries.'),
          ('Two complementary desks', 'Business owners in France on one side, setting up in France on the other.'),
          ('French &amp; English', 'Conversations and reporting in French or in English, including with your head office abroad.'),
          ('Connected tools', 'Pennylane and Silae: accounting kept up to date throughout the year.')],
  persons=dict(
    rachel=dict(name='Rachel Illouz', role='Partner · Chartered accountant', alt='Portrait of Rachel Illouz, partner',
      pole='International desk · Setting up in France',
      promise='She supports foreign companies and individuals settling in France.',
      bio='Rachel worked in international firms, with European, American and Asian companies setting up in France. She knows the questions a parent company asks: which structure to choose, who does what on the ground, how to report the subsidiary back to head office. She is your contact for the accounting, tax and payroll of your French entity, in French and in English.',
      scope_h='She supports you with',
      scope=['Your set-up: subsidiary, branch or liaison office', 'Accounting, tax and VAT for your French entity', 'Payroll and social obligations for your teams in France', 'Reporting to head office, in French and in English', 'Coordination with your teams and advisers abroad', 'American companies and individuals: setting up in France, with the <a href="us-france-desk.html">US–France desk</a>'],
      for_h='For you if you are', tags=['A foreign company', 'A group subsidiary', 'A liaison office', 'An American company or individual'],
      path=[('International accounting firms', 'Support for European, American and Asian companies setting up and growing in France.'), ('Meyvin', 'Partner, chartered accountant registered with the Ordre des experts-comptables.')], edu='ENOES, the school of chartered accountancy and audit',
      title='Chartered accountant registered with the Ordre des experts-comptables', langs='French, English',
      call='Call Rachel', tel='33624126769', wa='Hello%20Rachel%2C%20I%20am%20contacting%20you%20from%20the%20Meyvin%20website.', li='https://www.linkedin.com/in/rachel-illouz-42932b14a/'),
    benjamin=dict(name='Benjamin Haziza', role='Partner · Chartered accountant', alt='Portrait of Benjamin Haziza, partner',
      pole='French-market desk',
      promise='He supports business owners and entrepreneurs in France, from company creation to day-to-day follow-up.',
      bio='Benjamin began his career at Ernst &amp; Young, in audit of large corporations, before moving into chartered accountancy and support for entrepreneurs. Today he follows founders, self-employed professionals, liberal professions and start-ups, from choosing the structure to day-to-day steering: accounting, tax, payroll and cash.',
      scope_h='He supports you with',
      scope=['Setting up your company: choice of structure and formalities', 'Accounting, VAT and tax filings', 'Steering: dashboards and cash-flow monitoring', 'Your pay and that of your co-founders', 'Financial structuring of your growth', 'Payroll and social obligations, from your first hire'],
      for_h='For you if you are', tags=['A founder', 'Self-employed', 'A liberal profession', 'A start-up'],
      path=[('Ernst &amp; Young (EY)', 'Audit of large corporations.'), ('Chartered accountancy', 'Support for entrepreneurs, self-employed professionals and start-ups.'), ('Meyvin', 'Partner, chartered accountant registered with the Ordre des experts-comptables.')], edu='',
      title='Chartered accountant registered with the Ordre des experts-comptables', langs='French, English',
      call='Call Benjamin', tel='33761534670', wa='Hello%20Benjamin%2C%20I%20am%20contacting%20you%20from%20the%20Meyvin%20website.', li='https://www.linkedin.com/in/benjamin-haziza-924981185/')),
  f_title='Title', f_lang='Languages', f_edu='Education', path_h='Background', linkedin='LinkedIn ↗',
  m_eyebrow='Who to contact?', m_h2='Depending on your situation, a partner supports you.',
  match=[('I am starting my business', 'Your contact: Benjamin Haziza', '#benjamin', 'See profile'),
         ('Self-employed or liberal profession', 'Your contact: Benjamin Haziza', '#benjamin', 'See profile'),
         ('Growing start-up', 'Your contact: Benjamin Haziza', '#benjamin', 'See profile'),
         ('Foreign company setting up in France', 'Your contact: Rachel Illouz', '#rachel', 'See profile'),
         ('French subsidiary of a group', 'Your contact: Rachel Illouz', '#rachel', 'See profile'),
         ('American company or individual in France', 'Rachel Illouz, with the US–France desk', 'us-france-desk.html', 'See the desk')],
  r_eyebrow='Going further', r_h2='See also', r_p='Three pages to get to know the firm.',
  related=[('our-approach.html', 'Our approach', 'Four steps, one firm: launch, run, steer, land in France.'),
           ('french-accountant-paris.html#missions', 'Our services', 'Six services coordinated by the same partners.'),
           ('international-accountant-france.html', 'Setting up in France', 'A local point of entry for foreign groups.')],
  cta_h2='Let’s talk about your project.', cta_p='A first 30-minute conversation, free of obligation, directly with the partner who will work with you.',
  desc_old='Rachel Illouz (international, France market entry) and Benjamin Haziza (start-ups, entrepreneurs, independents): the two partners of Meyvin in Paris.',
  desc_new='Benjamin Haziza (business creation, independents, start-ups) and Rachel Illouz (foreign companies, France market entry): Meyvin’s two partners.'),
}


SVG = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'

EXTRA = {
'fr': dict(
  poles_h2='Fondé et dirigé par ses deux associés.', see='Voir le profil ↗', values_h2='Notre façon de travailler',
  meet_h2='Nous rencontrer', meet_p='Un premier échange de 30 minutes, sans engagement, avec l’un des deux associés.', city='3 rue Jules Lefebvre, 75009 Paris', mail='E-mail',
  pers=dict(rachel=dict(pole_desc='Sociétés étrangères, sociétés et particuliers américains : l’implantation et le suivi en France.', tel_disp='06 24 12 67 69'),
            benjamin=dict(pole_desc='Créateurs d’entreprise, indépendants, start-up : de la création de la société au suivi quotidien.', tel_disp='07 61 53 46 70'))),
'en': dict(
  poles_h2='Founded and run by its two partners.', see='See profile ↗', values_h2='How we work',
  meet_h2='Meet us', meet_p='A first 30-minute conversation, free of obligation, with one of the two partners.', city='3 rue Jules Lefebvre, 75009 Paris', mail='Email',
  pers=dict(rachel=dict(pole_desc='Foreign companies, American companies and individuals: setting up and running in France.', tel_disp='06 24 12 67 69'),
            benjamin=dict(pole_desc='Founders, self-employed professionals, start-ups: from creating the company to day-to-day follow-up.', tel_disp='07 61 53 46 70'))),
}
for _l, _e in EXTRA.items():
    _pers = _e.pop('pers')
    C[_l].update(_e)
    for _k, _v in _pers.items(): C[_l]['persons'][_k].update(_v)


PROFILE_IMG_CLASS = ' class="as-profile__img"'


def build(lang):
    c = C[lang]; P = c['persons']
    s = open(c['file'], encoding='utf-8').read()
    m0, m1 = s.index('<main'), s.index('</main>')
    book = lambda cls='btn btn--primary', who='general': f'<a href="{BOOK}" target="_blank" rel="noopener" class="{cls}" data-booking="{who}">{c["book"]}</a>'
    wa = lambda k, cls='cab-wa': f'<a class="{cls}" href="https://wa.me/{P[k]["tel"]}?text={P[k]["wa"]}" target="_blank" rel="noopener" aria-label="WhatsApp {P[k]["name"].split()[0]}">{SVG}WhatsApp</a>'
    img = lambda k, sizes, cls='': f'<img{cls} src="assets/team/{k}.jpg" srcset="assets/team/{k}-480.jpg 480w, assets/team/{k}.jpg 900w" sizes="{sizes}" width="900" height="900" alt="{P[k]["alt"]}" decoding="async">'
    face = lambda k, mod='': (f'<a class="as-face{mod}" href="#{k}">{img(k, "(max-width:900px) 45vw, 300px")}'
                              f'<span class="as-face__cap"><b>{P[k]["name"]}</b><small>{P[k]["role"]}</small></span></a>')
    h1 = c['h1'].replace('experts-comptables', '<span class="nb">experts-comptables</span>')
    hero = (f'<section class="as-hero"><div class="container as-hero__grid"><div class="as-hero__text">'
            f'<nav class="breadcrumb da-crumb" aria-label="{c["nav_label"]}"><a href="{c["home"]}">{c["crumb_home"]}</a> <span aria-hidden="true">/</span> '
            f'<a href="{c["firm"]}">{c["crumb_firm"]}</a> <span aria-hidden="true">/</span> <span aria-current="page">{c["crumb_here"]}</span></nav>'
            f'<p class="eyebrow">{c["eyebrow"]}</p><h1>{h1}</h1><p class="as-hero__lead">{c["lead"]}</p>'
            f'<div class="as-hero__actions">{book()}</div><ul class="da-assure">' + ''.join(f'<li>{x}</li>' for x in c['assure']) + '</ul></div>'
            f'<div class="as-hero__faces">{face("rachel")}{face("benjamin", " as-face--low")}</div></div></section>')
    pole = lambda k: (f'<a class="as-pole" href="#{k}"><small>{P[k]["pole"]}</small><b>{P[k]["name"]}</b><p>{P[k]["pole_desc"]}</p><span>{c["see"]}</span></a>')
    poles = (f'<section class="as-poles"><div class="container as-poles__grid"><div class="as-poles__intro"><p class="eyebrow eyebrow--light">{c["w_h2"]}</p><h2>{c["poles_h2"]}</h2>'
             f'<p>{c["w_p"][0]}</p><p>{c["w_p"][2]}</p></div><div class="as-poles__cards">{pole("rachel")}{pole("benjamin")}</div></div></section>')
    def profile(k, mod=''):
        d = P[k]
        facts = [(c['f_title'], d['title']), (c['f_lang'], d['langs'])] + ([(c['f_edu'], d['edu'])] if d['edu'] else [])
        return (f'<section class="as-profile{mod}" id="{k}"><div class="container as-profile__grid">'
                f'<div class="as-profile__side">{img(k, "(max-width:900px) 80vw, 340px", PROFILE_IMG_CLASS)}<div class="as-profile__links">{book("btn btn--primary", k)}{wa(k)}<a class="as-link" href="{d["li"]}" target="_blank" rel="noopener">{c["linkedin"]}</a></div></div>'
                f'<div class="as-profile__main"><p class="as-label">{d["pole"]}</p><h2>{d["name"]}</h2><p class="as-role">{d["role"]}</p><p class="as-promise">{d["promise"]}</p><p class="as-bio">{d["bio"]}</p>'
                f'<dl class="as-facts">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts) + '</dl>'
                f'<div class="as-cols"><div><h3>{c["path_h"]}</h3><ol class="as-path">' + ''.join(f'<li><b>{t}</b><span>{x}</span></li>' for t, x in d['path']) + '</ol></div>'
                f'<div><h3>{d["scope_h"]}</h3><ul class="as-scope">' + ''.join(f'<li>{x}</li>' for x in d['scope']) + '</ul></div></div>'
                f'<p class="as-for"><span>{d["for_h"]}</span>' + ' · '.join(d['tags']) + '</p></div></div></section>')
    values = (f'<section class="cab-values as-values"><div class="container"><h2>{c["values_h2"]}</h2><ul>' + ''.join(f'<li><span>0{i+1}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(c['values'])) + '</ul></div></section>')
    mcard = lambda k: (f'<div class="as-meet__card"><img src="assets/team/{k}-480.jpg" width="480" height="480" alt="" loading="lazy" decoding="async"><div><b>{P[k]["name"]}</b>'
                       f'<div class="as-meet__row"><a href="tel:+{P[k]["tel"]}">{P[k]["tel_disp"]}</a>{wa(k)}</div></div></div>')
    meet = (f'<section class="as-meet"><div class="container as-meet__grid"><div class="as-meet__text"><h2>{c["meet_h2"]}</h2><p>{c["meet_p"]}</p><p class="as-meet__city">{c["city"]}</p>{book()}'
            f'<p class="as-meet__mail">{c["mail"]} <a href="mailto:contact@meyvin-experts.com">contact@meyvin-experts.com</a></p></div><div class="as-meet__cards">{mcard("rachel")}{mcard("benjamin")}</div></div></section>')
    related = (f'<section class="rb-related"><div class="container"><div class="rb-related__head"><div><p class="eyebrow">{c["r_eyebrow"]}</p><h2>{c["r_h2"]}</h2></div><p>{c["r_p"]}</p></div><div class="rb-related__grid">'
               + ''.join(f'<a class="rb-related__card" href="{h}"><small>0{i+1}</small><h3>{t}</h3><p>{p}</p></a>' for i, (h, t, p) in enumerate(c['related'])) + '</div></div></section>')
    cta = f'<section class="expertise-cta"><div class="container"><h2>{c["cta_h2"]}</h2><p>{c["cta_p"]}</p>{book()}</div></section>'
    main = '<main id="contenu">\n' + '\n'.join([hero, poles, profile('rachel'), profile('benjamin', ' as-profile--alt as-profile--flip'), values, meet, related, cta]) + '\n'
    s = s[:m0] + main + s[m1:]
    s = s.replace(c['desc_old'], c['desc_new'])
    open(c['file'], 'w', encoding='utf-8').write(s)

for l in C: build(l)
print('ok')
