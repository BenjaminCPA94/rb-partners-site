#!/usr/bin/env python3
"""Rewrites the <main> of les-associes.html / the-partners.html (copy + layout).
Keeps the photo band and the 'Nous rencontrer' aside as they are in the page.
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
  w_p=['Meyvin est un cabinet d’expertise comptable fondé et dirigé par Rachel Illouz et Benjamin Haziza. Benjamin a débuté sa carrière chez Ernst &amp; Young, en audit ; Rachel a exercé dans des cabinets internationaux. Ils suivent eux-mêmes les dossiers de leurs clients.',
       'Deux associés, deux pôles bien distincts : Benjamin est l’associé des clients franco-français (créateurs d’entreprise, indépendants, start-up) ; Rachel est l’associée de l’implantation en France (sociétés étrangères, sociétés et particuliers américains).',
       'Vous avez un interlocuteur identifié, qui connaît votre dossier et qui vous répond.'],
  values=[('Un interlocuteur direct', 'Vous parlez à l’associé qui suit votre dossier, sans chaîne d’intermédiaires.'),
          ('Deux pôles complémentaires', 'Les clients franco-français d’un côté, l’implantation en France de l’autre.'),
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
      pole='Pôle clients franco-français',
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
         ('Client américain en France', 'Rachel Illouz, avec le pôle franco-américain', 'pole-franco-americain.html', 'Voir le pôle')],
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
  w_p=['Meyvin is an accounting firm founded and run by Rachel Illouz and Benjamin Haziza. Benjamin began his career at Ernst &amp; Young, in audit; Rachel worked in international firms. They follow their clients’ files themselves.',
       'Two partners, two clearly distinct areas: Benjamin is the partner for French-market clients (founders, self-employed professionals, start-ups); Rachel is the partner for setting up in France (foreign companies and American companies or individuals).',
       'You have an identified contact who knows your file and who answers.'],
  values=[('A direct contact', 'You speak to the partner who follows your file, with no chain of intermediaries.'),
          ('Two complementary desks', 'French-market clients on one side, setting up in France on the other.'),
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
      pole='French-market clients desk',
      promise='He supports business owners and entrepreneurs in France, from company creation to day-to-day follow-up.',
      bio='Benjamin began his career at Ernst &amp; Young, in audit for large corporate clients, before moving into chartered accountancy and support for entrepreneurs. Today he follows founders, self-employed professionals, liberal professions and start-ups, from choosing the structure to day-to-day steering: accounting, tax, payroll and cash.',
      scope_h='He supports you with',
      scope=['Setting up your company: choice of structure and formalities', 'Accounting, VAT and tax filings', 'Steering: dashboards and cash-flow monitoring', 'Your pay and that of your co-founders', 'Financial structuring of your growth', 'Payroll and social obligations, from your first hire'],
      for_h='For you if you are', tags=['A founder', 'Self-employed', 'A liberal profession', 'A start-up'],
      path=[('Ernst &amp; Young (EY)', 'Audit of large corporate clients.'), ('Chartered accountancy', 'Support for entrepreneurs, self-employed professionals and start-ups.'), ('Meyvin', 'Partner, chartered accountant registered with the Ordre des experts-comptables.')], edu='',
      title='Chartered accountant registered with the Ordre des experts-comptables', langs='French, English',
      call='Call Benjamin', tel='33761534670', wa='Hello%20Benjamin%2C%20I%20am%20contacting%20you%20from%20the%20Meyvin%20website.', li='https://www.linkedin.com/in/benjamin-haziza-924981185/')),
  f_title='Title', f_lang='Languages', f_edu='Education', path_h='Background', linkedin='LinkedIn ↗',
  m_eyebrow='Who to contact?', m_h2='Depending on your situation, a partner supports you.',
  match=[('I am starting my business', 'Your contact: Benjamin Haziza', '#benjamin', 'See profile'),
         ('Self-employed or liberal profession', 'Your contact: Benjamin Haziza', '#benjamin', 'See profile'),
         ('Growing start-up', 'Your contact: Benjamin Haziza', '#benjamin', 'See profile'),
         ('Foreign company setting up in France', 'Your contact: Rachel Illouz', '#rachel', 'See profile'),
         ('French subsidiary of a group', 'Your contact: Rachel Illouz', '#rachel', 'See profile'),
         ('American client in France', 'Rachel Illouz, with the US–France desk', 'us-france-desk.html', 'See the desk')],
  r_eyebrow='Going further', r_h2='See also', r_p='Three pages to get to know the firm.',
  related=[('our-approach.html', 'Our approach', 'Four steps, one firm: launch, run, steer, land in France.'),
           ('french-accountant-paris.html#missions', 'Our services', 'Six services coordinated by the same partners.'),
           ('international-accountant-france.html', 'Setting up in France', 'A local point of entry for foreign groups.')],
  cta_h2='Let’s talk about your project.', cta_p='A first 30-minute conversation, free of obligation, directly with the partner who will work with you.',
  desc_old='Rachel Illouz (international, France market entry) and Benjamin Haziza (start-ups, entrepreneurs, independents): the two partners of Meyvin in Paris.',
  desc_new='Benjamin Haziza (business creation, independents, start-ups) and Rachel Illouz (foreign companies, France market entry): Meyvin’s two partners.'),
}

def build(lang):
    c = C[lang]; s = open(c['file']).read()
    m0, m1 = s.index('<main'), s.index('</main>')
    old = s[m0:m1]
    svg = re.search(r'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">.*?</svg>', old, re.S).group(0)
    photo = re.search(r'<section class="cab-photo">.*?</section>', old, re.S).group(0)
    aside = re.search(r'<aside class="cab-contact">.*?</aside>', old, re.S).group(0)
    book = lambda cls='btn btn--primary', who='general': f'<a href="{BOOK}" target="_blank" rel="noopener" class="{cls}" data-booking="{who}">{c["book"]}</a>'
    hero = (f'<section class="cab-hero"><div class="container"><nav class="breadcrumb da-crumb" aria-label="{c["nav_label"]}"><a href="{c["home"]}">{c["crumb_home"]}</a> <span aria-hidden="true">/</span> '
            f'<a href="{c["firm"]}">{c["crumb_firm"]}</a> <span aria-hidden="true">/</span> <span aria-current="page">{c["crumb_here"]}</span></nav>'
            f'<p class="eyebrow">{c["eyebrow"]}</p><h1>{c["h1"]}</h1><p class="cab-hero__lead">{c["lead"]}</p>'
            f'<div class="cab-hero__actions">{book()}</div><ul class="da-assure">' + ''.join(f'<li>{x}</li>' for x in c['assure']) + '</ul></div></section>')
    welcome = (f'<section class="section cab-welcome"><div class="container cab-welcome__grid">\n<div class="cab-welcome__text"><h2>{c["w_h2"]}</h2>' + ''.join(f'<p>{p}</p>' for p in c['w_p']) + f'</div>\n{aside}\n</div></section>')
    values = ('<section class="cab-values"><div class="container"><ul>' + ''.join(f'<li><span>0{i+1}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(c['values'])) + '</ul></div></section>')
    def card(k):
        d = c['persons'][k]; first = d['name'].split()[0]
        return (f'<article class="cab-person" id="{k}">\n'
                f'<div class="cab-person__ph"><img src="assets/team/{k}.jpg" srcset="assets/team/{k}-480.jpg 480w, assets/team/{k}.jpg 900w" sizes="(max-width:760px) 100vw, 300px" width="900" height="900" loading="lazy" decoding="async" alt="{d["alt"]}"></div>\n'
                f'<div class="cab-person__body">\n<p class="cab-person__pole">{d["pole"]}</p>\n<h2>{d["name"]}</h2>\n<p class="cab-person__role">{d["role"]}</p>\n<p class="cab-person__promise">{d["promise"]}</p>\n<p class="cab-person__bio">{d["bio"]}</p>\n'
                f'<div class="cab-person__path"><h3>{c["path_h"]}</h3><ol>' + ''.join(f'<li><b>{t}</b><span>{x}</span></li>' for t, x in d['path']) + '</ol></div>\n'
                f'<div class="cab-person__cols"><div><h3>{d["scope_h"]}</h3><ul class="cab-scope">' + ''.join(f'<li>{x}</li>' for x in d['scope']) + f'</ul></div>'
                f'<div><h3>{d["for_h"]}</h3><ul class="cab-tags">' + ''.join(f'<li>{x}</li>' for x in d['tags']) + f'</ul>'
                f'<dl class="cab-facts"><div><dt>{c["f_title"]}</dt><dd>{d["title"]}</dd></div><div><dt>{c["f_lang"]}</dt><dd>{d["langs"]}</dd></div>' + (f'<div><dt>{c["f_edu"]}</dt><dd>{d["edu"]}</dd></div>' if d['edu'] else '') + f'</dl></div></div>\n'
                f'<div class="cab-actions">{book("btn btn--primary btn--sm", k)}'
                f'<a class="cab-wa" href="https://wa.me/{d["tel"]}?text={d["wa"]}" target="_blank" rel="noopener" aria-label="WhatsApp {first}">{svg}WhatsApp</a>'
                f'<a class="cab-link" href="{d["li"]}" target="_blank" rel="noopener">{c["linkedin"]}</a></div>\n</div>\n</article>')
    duo = f'<section class="section cab-duo-section"><div class="container"><div class="cab-duo">{card("rachel")}{card("benjamin")}</div></div></section>'
    match = (f'<section class="section section--cream"><div class="container"><div class="section__head"><p class="eyebrow">{c["m_eyebrow"]}</p><h2>{c["m_h2"]}</h2></div><ul class="cab-match">'
             + ''.join(f'<li><b>{b}</b><span>{sp}</span><a href="{h}">{l}</a></li>' for b, sp, h, l in c['match']) + '</ul></div></section>')
    related = (f'<section class="rb-related"><div class="container"><div class="rb-related__head"><div><p class="eyebrow">{c["r_eyebrow"]}</p><h2>{c["r_h2"]}</h2></div><p>{c["r_p"]}</p></div><div class="rb-related__grid">'
               + ''.join(f'<a class="rb-related__card" href="{h}"><small>0{i+1}</small><h3>{t}</h3><p>{p}</p></a>' for i, (h, t, p) in enumerate(c['related'])) + '</div></div></section>')
    cta = f'<section class="expertise-cta"><div class="container"><h2>{c["cta_h2"]}</h2><p>{c["cta_p"]}</p>{book()}</div></section>'
    main = '<main id="contenu">\n' + '\n'.join([hero, photo, welcome, values, duo, related, cta]) + '\n'
    s = s[:m0] + main + s[m1:]
    s = s.replace(c['desc_old'], c['desc_new'])
    open(c['file'], 'w').write(s)

for l in C: build(l)
print('ok')
