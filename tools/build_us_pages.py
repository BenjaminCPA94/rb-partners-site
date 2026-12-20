#!/usr/bin/env python3
"""Builds the US-focused pages:
  - pole-franco-americain.html / us-france-desk.html          (US–France desk, 360° support)
  - itin-numero-fiscal-americain.html / itin-us-taxpayer-number.html   (ITIN)
Shell (header, footer, entity JSON-LD) is taken from an existing page of the same language; the content is below.
Run from the repository root, then: node tools/prerender_footer.js (header + footer snapshot, needs a local server),
python3 tools/build_assets.py, python3 tools/build_sitemap.py, python3 tools/build_llms_full.py."""
import re, json, html
BASE = 'https://www.meyvin-experts.com/'
BOOK = 'https://bookings.cloud.microsoft/book/MEYVIN1@meyvin-experts.com/?ismsaljsauthenabled'

PAGES = {
 # ------------------------------------------------------------------ US–France desk (FR)
 'pole_fr': dict(file='pole-franco-americain.html', other='us-france-desk.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR',
  title='Pôle franco-américain : France et États-Unis à 360° — Meyvin',
  desc="Accompagnement franco-américain à 360° : IRPP américain, société aux États-Unis, ITIN avec notre partenaire CPA, et société en France avec Meyvin.",
  home='index.html', intl='expert-comptable-international.html', crumb=('Accueil', 'International', 'Pôle franco-américain'),
  eyebrow='Pôle franco-américain',
  h1="Un accompagnement franco-américain à 360°.",
  lead="Vous êtes une société ou un particulier américain installé en France, ou un entrepreneur qui a des obligations aux États-Unis ? Meyvin s’occupe de la France. Notre partenaire, expert-comptable français titulaire du diplôme américain de CPA, s’occupe des États-Unis. Nous coordonnons les deux, pour que vous n’ayez qu’une seule équipe à appeler.",
  cta='Parler à un associé', mail='Écrire à Meyvin',
  svc="Accompagnement franco-américain : fiscalité américaine, société aux États-Unis, ITIN et implantation en France",
  blocks=[
   ('intro', 'À qui nous nous adressons', "Qui accompagnons-nous ?",
     ["Un particulier américain installé à Paris reste en général soumis à l’impôt américain : il déclare ses revenus des deux côtés. Un entrepreneur qui crée une société aux États-Unis tout en dirigeant une filiale française tient deux comptabilités, avec deux calendriers fiscaux. Nous coordonnons la France et les États-Unis pour que rien ne soit oublié ni déclaré deux fois.",
      "Meyvin est un cabinet d’expertise comptable à Paris. La partie américaine est assurée par notre partenaire, expert-comptable français titulaire du diplôme américain de CPA."],
     ["Particuliers soumis à l’impôt américain", "Entrepreneurs qui créent une société aux États-Unis", "Entrepreneurs et sociétés américaines qui s’implantent en France"]),
   ('net', 'Notre réseau', "Un cabinet à Paris, un partenaire aux États-Unis",
     [('Meyvin · Paris', 'La partie française', ["Création de société en France", "Implantation et organisation de l’activité", "Comptabilité, fiscalité française et paie", "Reporting en français et en anglais"]),
      ('Notre partenaire · États-Unis', 'La partie américaine', ["Particuliers : impôt américain sur le revenu (IRPP américain, formulaire 1040)", "ITIN : numéro d’identification fiscale américain", "Création de société aux États-Unis", "Comptabilité et déclarations fiscales de la société (1120, 1120-S, 1065, 5472…)"])],
     "Les deux volets sont coordonnés entre nous : c’est un travail d’équipe, du premier échange aux déclarations annuelles.", "Coordination"),
   ('cards', 'Nos accompagnements', "Nos services franco-américains",
     [("Fiscalité américaine des particuliers", "Déclaration d’impôt sur le revenu aux États-Unis (IRPP américain, formulaire 1040, ou 1040-NR pour les non-résidents) et obligations déclaratives associées.", "Notre partenaire", None, None),
      ("Société américaine : de la création à la comptabilité", "Choix de la structure, création de la société, tenue de la comptabilité et dépôt des déclarations fédérales et d’État (1120, 1120-S, 1065, 5472… selon la structure).", "Notre partenaire", None, None),
      ("ITIN : numéro d’identification fiscale américain", "Pour les personnes qui doivent déclarer aux États-Unis sans pouvoir obtenir de numéro de Sécurité sociale : analyse du besoin, dossier, dépôt et suivi.", "Meyvin · notre partenaire", 'itin-numero-fiscal-americain.html', "Tout savoir sur l’ITIN"),
      ("Société en France : création et vie courante", "Création de la société, organisation de l’activité, puis comptabilité, fiscalité française, paie et reporting en français et en anglais.", "Meyvin", None, None)]),
   ('whys', 'Pourquoi nous', "Pourquoi nous choisir ?",
     [("Deux associés experts-comptables", "Rachel Illouz et Benjamin Haziza sont experts-comptables inscrits au tableau de l’Ordre."),
      ("Un partenaire qualifié des deux côtés", "Notre partenaire est expert-comptable français et titulaire du diplôme américain de CPA."),
      ("Français et anglais", "Les échanges se font en français ou en anglais."),
      ("Un travail d’équipe", "Particulier, société américaine, société française : les trois volets sont coordonnés entre nous.")]),
   ('steps', 'Notre façon de travailler', "Comment nous travaillons",
     [('01', "Un premier échange", "Un échange avec un associé pour comprendre votre situation, des deux côtés de l’Atlantique. Sans engagement."),
      ('02', "Une proposition écrite", "Vous recevez une proposition qui décrit les travaux, leur fréquence et les honoraires correspondants."),
      ('03', "Chacun son périmètre", "Meyvin pour la France, notre partenaire pour les États-Unis, avec une coordination d’ensemble.")]),
   ('faq', 'Questions fréquentes', "Questions fréquentes"),
  ],
  faq=[("Pouvez-vous m’accompagner à la fois en France et aux États-Unis ?", "Oui. Meyvin intervient pour la France ; notre partenaire, expert-comptable français titulaire du diplôme américain de CPA (Certified Public Accountant), intervient pour les États-Unis. Les deux volets sont coordonnés entre nous."),
       ("Qui s’occupe de mon impôt américain (IRPP américain) ?", "Notre partenaire prend en charge la déclaration d’impôt sur le revenu des personnes physiques aux États-Unis (formulaire 1040, ou 1040-NR pour les non-résidents) et les obligations déclaratives associées."),
       ("Pouvez-vous créer ma société aux États-Unis, puis la suivre ?", "Oui, avec notre partenaire : choix de la structure, création, tenue de la comptabilité, puis dépôt des déclarations fiscales annuelles fédérales et d’État (formulaires 1120, 1120-S, 1065, 5472… selon la structure)."),
       ("Qu’est-ce que l’ITIN et en ai-je besoin ?", "L’ITIN est un numéro d’identification fiscale américain à neuf chiffres, délivré par l’IRS aux personnes qui doivent en avoir un pour leurs obligations fiscales fédérales mais ne peuvent pas obtenir de numéro de Sécurité sociale. Nous vous aidons à vérifier si vous en avez besoin : voir notre page dédiée à l’ITIN."),
       ("Pouvez-vous accompagner une société ou un particulier américain qui s’implante en France ?", "Oui. Nous accompagnons la création de la société et son organisation en France : comptabilité, fiscalité et paie françaises. Les échanges se font en français ou en anglais."),
       ("Quelle structure choisir pour s’implanter en France ?", "Cela dépend de votre projet : une filiale est une société française distincte, une succursale n’est pas une personne morale distincte, et un bureau de liaison reste limité à des activités préparatoires. Nous vous aidons à cadrer le bon choix avec vos conseils juridiques."),
       ("Meyvin est-il un cabinet américain ?", "Non. Meyvin est un cabinet d’expertise comptable à Paris. La partie américaine est assurée par notre partenaire, expert-comptable français titulaire du diplôme américain de CPA."),
       ("Peut-on échanger en anglais ?", "Oui. Les échanges se font en français ou en anglais.")],
  ctaH="Vous souhaitez discuter d’un projet franco-américain ?", ctaP="Un premier échange pour comprendre votre situation, des deux côtés de l’Atlantique."),

 # ------------------------------------------------------------------ US–France desk (EN)
 'pole_en': dict(file='us-france-desk.html', other='pole-franco-americain.html', shell='accountant-for-smes-france.html', lang='en', locale='en_US',
  title='US–France Desk: End-to-End Support in France and the US — Meyvin',
  desc="End-to-end US–France support: US individual tax, US company set-up and compliance, ITIN with our CPA partner, and your French company with Meyvin.",
  home='french-accountant-paris.html', intl='international-accountant-france.html', crumb=('Home', 'International', 'US–France desk'),
  eyebrow='US–France desk',
  h1="End-to-end US–France support.",
  lead="Are you an American company or individual living in France, or an entrepreneur with obligations in the United States? Meyvin looks after France. Our partner, a French chartered accountant who also holds the US CPA qualification, looks after the United States. We coordinate the two, so that you only have one team to call.",
  cta='Talk to a partner', mail='Write to Meyvin',
  svc="US–France support: US tax, US company set-up, ITIN and setting up in France",
  blocks=[
   ('intro', 'Who we work with', "Who do we support?",
     ["An American individual living in Paris generally remains subject to US tax: income is reported on both sides. An entrepreneur who creates a US company while running a French subsidiary keeps two sets of books, with two tax calendars. We coordinate France and the United States so that nothing is missed or reported twice.",
      "Meyvin is an accounting firm in Paris. The American side is handled by our partner, a French chartered accountant who also holds the US CPA qualification."],
     ["Individuals subject to US tax", "Entrepreneurs creating a company in the United States", "American entrepreneurs and companies setting up in France"]),
   ('net', 'Our network', "A firm in Paris, a partner in the United States",
     [('Meyvin · Paris', 'The French side', ["Company creation in France", "Setting up and organising your activity", "French accounting, tax and payroll", "Reporting in French and in English"]),
      ('Our partner · United States', 'The American side', ["Individuals: US individual income tax (Form 1040)", "ITIN: US taxpayer identification number", "Company creation in the United States", "Company accounting and tax returns (1120, 1120-S, 1065, 5472…)"])],
     "The two sides are coordinated between us: it is a team effort, from the first conversation to the annual filings.", "Coordination"),
   ('cards', 'How we help', "Our US–France services",
     [("US tax for individuals", "US individual income tax return (Form 1040, or 1040-NR for non-residents) and related reporting obligations.", "Our partner", None, None),
      ("US company: from creation to compliance", "Choice of structure, company creation, bookkeeping and filing of the annual federal and state returns (1120, 1120-S, 1065, 5472… depending on the structure).", "Our partner", None, None),
      ("ITIN: US taxpayer identification number", "For people who must file in the United States but cannot obtain a Social Security number: needs assessment, application file, filing and follow-up.", "Meyvin · our partner", 'itin-us-taxpayer-number.html', "Everything about the ITIN"),
      ("French company: creation and day-to-day", "Company creation, organisation of the activity, then French accounting, tax, payroll and reporting in French and in English.", "Meyvin", None, None)]),
   ('whys', 'Why us', "Why choose us?",
     [("Two partners who are chartered accountants", "Rachel Illouz and Benjamin Haziza are chartered accountants registered with the Ordre des experts-comptables."),
      ("A partner qualified on both sides", "Our partner is a French chartered accountant who also holds the US CPA qualification."),
      ("French and English", "Discussions can be held in French or in English."),
      ("A team effort", "Individual, US company, French company: the three strands are coordinated between us.")]),
   ('steps', 'How we work', "How we work",
     [('01', "A first conversation", "A conversation with a partner to understand your situation on both sides of the Atlantic. No commitment."),
      ('02', "A written proposal", "You receive a proposal describing the work, its frequency and the corresponding fees."),
      ('03', "Each with their own scope", "Meyvin for France, our partner for the United States, with overall coordination.")]),
   ('faq', 'Frequently asked questions', "Frequently asked questions"),
  ],
  faq=[("Can you support me in France and in the United States?", "Yes. Meyvin covers France; our partner, a French chartered accountant who also holds the US CPA (Certified Public Accountant) qualification, covers the United States. The two sides are coordinated between us."),
       ("Who handles my US individual income tax?", "Our partner handles the US individual income tax return (Form 1040, or 1040-NR for non-residents) and the related reporting obligations."),
       ("Can you create my company in the United States and then look after it?", "Yes, with our partner: choice of structure, creation, bookkeeping, then the annual federal and state tax returns (Forms 1120, 1120-S, 1065, 5472… depending on the structure)."),
       ("What is an ITIN and do I need one?", "An ITIN is a nine-digit US taxpayer identification number issued by the IRS to people who need one for their federal tax obligations but cannot obtain a Social Security number. We help you check whether you need one: see our dedicated ITIN page."),
       ("Can you support an American company or individual setting up in France?", "Yes. We help create the company and organise it in France: French accounting, tax and payroll. Discussions can be held in French or in English."),
       ("Which structure should we choose to set up in France?", "It depends on your project: a subsidiary is a separate French company, a branch is not a separate legal entity, and a liaison office remains limited to preparatory activities. We help you frame the right choice with your legal advisers."),
       ("Is Meyvin an American firm?", "No. Meyvin is an accounting firm in Paris. The American side is handled by our partner, a French chartered accountant who holds the US CPA qualification."),
       ("Can we talk in English?", "Yes. Discussions can be held in French or in English.")],
  ctaH="Would you like to discuss a US–France project?", ctaP="A first conversation to understand your situation on both sides of the Atlantic."),

 # ------------------------------------------------------------------ ITIN (FR)
 'itin_fr': dict(file='itin-numero-fiscal-americain.html', other='itin-us-taxpayer-number.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR',
  title='ITIN : numéro d’identification fiscale américain — Meyvin',
  desc="ITIN : à quoi sert ce numéro fiscal américain, qui doit le demander et comment l’obtenir (formulaire W-7). Accompagnement avec Meyvin et notre partenaire CPA.",
  home='index.html', intl='expert-comptable-international.html', crumb=('Accueil', 'International', 'ITIN américain'),
  eyebrow='International · ITIN',
  h1="ITIN : votre numéro d’identification fiscale américain.",
  lead="L’ITIN (Individual Taxpayer Identification Number) permet aux personnes qui ne peuvent pas obtenir de numéro de Sécurité sociale américain de remplir leurs obligations fiscales aux États-Unis. Nous vous accompagnons de la demande à la déclaration, avec notre partenaire CPA.",
  cta='Parler à un associé', mail='Écrire à Meyvin',
  svc="Accompagnement pour l’obtention de l’ITIN (numéro d’identification fiscale américain)",
  blocks=[
   ('intro', 'Comprendre l’ITIN', "Qu’est-ce que l’ITIN ?",
     ["L’ITIN est un numéro à neuf chiffres, délivré par l’administration fiscale américaine (IRS), aux personnes qui doivent disposer d’un numéro d’identification fiscale américain sans pouvoir obtenir de numéro de Sécurité sociale (SSN).",
      "Il sert uniquement aux obligations fiscales fédérales. Il ne donne ni autorisation de travailler aux États-Unis, ni statut d’immigration."],
     ["Une personne non résidente ou résidente étrangère qui doit déposer une déclaration fédérale américaine", "Le conjoint ou une personne à charge d’un contribuable, lorsqu’il doit figurer sur une déclaration", "Un propriétaire étranger de biens ou de revenus aux États-Unis, selon sa situation"]),
   ('steps', 'Les étapes', "Comment obtient-on un ITIN ?",
     [('01', "Analyse de votre situation", "Nous vérifions que vous avez réellement besoin d’un ITIN et pour quelle déclaration."),
      ('02', "Constitution du dossier", "Formulaire W-7 et justificatifs d’identité et de statut étranger, dont le passeport."),
      ('03', "Dépôt auprès de l’IRS", "Le dossier est en général déposé avec la déclaration fédérale concernée, directement ou par l’intermédiaire d’un agent d’acceptation agréé, selon les cas.")]),
   ('cards', 'Notre accompagnement', "Nos services pour l’ITIN",
     [("Évaluer le besoin", "Nous déterminons avec vous si un ITIN est nécessaire et pour quelle déclaration.", "Meyvin · notre partenaire", None, None),
      ("Préparer et suivre la demande", "Constitution du dossier, vérification des pièces et suivi jusqu’à l’attribution du numéro.", "Notre partenaire", None, None),
      ("Déclarer aux États-Unis", "Une fois l’ITIN obtenu, déclaration d’impôt sur le revenu américain et obligations associées avec notre partenaire.", "Notre partenaire", 'pole-franco-americain.html', "Voir le pôle franco-américain")]),
   ('whys', 'Bon à savoir', "Points d’attention",
     [("Un numéro fiscal, pas un statut", "L’ITIN ne remplace pas un numéro de Sécurité sociale et n’ouvre aucun droit de séjour ou de travail."),
      ("Un numéro qui peut expirer", "Un ITIN peut expirer, notamment s’il n’a pas été utilisé sur une déclaration fédérale pendant trois années consécutives."),
      ("Des justificatifs précis", "Le dossier doit comporter les pièces exigées par l’IRS : mieux vaut les vérifier avant l’envoi."),
      ("Une démarche coordonnée avec la France", "Votre situation fiscale française et américaine est examinée ensemble.")]),
   ('faq', 'Questions fréquentes', "Questions fréquentes"),
  ],
  faq=[("Qu’est-ce qu’un ITIN ?", "L’ITIN (Individual Taxpayer Identification Number) est un numéro d’identification fiscale américain à neuf chiffres, délivré par l’IRS aux personnes qui doivent en avoir un pour leurs obligations fiscales fédérales mais ne peuvent pas obtenir de numéro de Sécurité sociale."),
       ("L’ITIN est-il équivalent au numéro de Sécurité sociale ?", "Non. L’ITIN sert uniquement aux obligations fiscales fédérales. Il ne donne pas l’autorisation de travailler aux États-Unis et ne confère aucun statut d’immigration."),
       ("Qui doit demander un ITIN ?", "Les personnes qui doivent déposer une déclaration fédérale américaine ou figurer sur une déclaration, sans pouvoir obtenir de numéro de Sécurité sociale : par exemple certains non-résidents ou résidents étrangers, conjoints et personnes à charge. Chaque situation est à analyser."),
       ("Comment demander un ITIN ?", "La demande se fait au moyen du formulaire W-7, accompagné des justificatifs d’identité et de statut étranger et, en général, de la déclaration fédérale pour laquelle le numéro est nécessaire. Le dossier peut être déposé directement auprès de l’IRS ou par l’intermédiaire d’un agent d’acceptation agréé, selon les cas."),
       ("Un ITIN expire-t-il ?", "Il peut expirer, notamment s’il n’a pas été utilisé sur une déclaration fédérale pendant trois années consécutives. Nous vous aidons à anticiper son renouvellement."),
       ("Pouvez-vous m’accompagner si je vis en France ?", "Oui. Nous échangeons en français ou en anglais et coordonnons la démarche avec notre partenaire, expert-comptable français titulaire du diplôme américain de CPA.")],
  ctaH="Vous souhaitez obtenir un ITIN ?", ctaP="Un premier échange pour vérifier si vous avez besoin d’un ITIN et préparer la démarche."),

 # ------------------------------------------------------------------ ITIN (EN)
 'itin_en': dict(file='itin-us-taxpayer-number.html', other='itin-numero-fiscal-americain.html', shell='accountant-for-smes-france.html', lang='en', locale='en_US',
  title='ITIN: Your US Individual Taxpayer Identification Number — Meyvin',
  desc="ITIN explained: what the US taxpayer number is for, who must apply and how to obtain it (Form W-7). Support from Meyvin and our CPA partner.",
  home='french-accountant-paris.html', intl='international-accountant-france.html', crumb=('Home', 'International', 'US ITIN'),
  eyebrow='International · ITIN',
  h1="ITIN: your US individual taxpayer identification number.",
  lead="The ITIN (Individual Taxpayer Identification Number) lets people who cannot obtain a US Social Security number meet their tax obligations in the United States. We support you from the application to the tax return, with our CPA partner.",
  cta='Talk to a partner', mail='Write to Meyvin',
  svc="Support to obtain an ITIN (US individual taxpayer identification number)",
  blocks=[
   ('intro', 'Understanding the ITIN', "What is an ITIN?",
     ["An ITIN is a nine-digit number issued by the US tax authority (the IRS) to people who must have a US taxpayer identification number but cannot obtain a Social Security number (SSN).",
      "It is used only for federal tax purposes. It does not authorise you to work in the United States and does not grant any immigration status."],
     ["A non-resident or resident alien who must file a US federal tax return", "The spouse or dependant of a taxpayer, when they must appear on a return", "A foreign owner of US property or US income, depending on the situation"]),
   ('steps', 'The steps', "How do you obtain an ITIN?",
     [('01', "Assessing your situation", "We check that you really need an ITIN and for which tax return."),
      ('02', "Building the file", "Form W-7 and documents proving your identity and foreign status, including your passport."),
      ('03', "Filing with the IRS", "The file is generally filed together with the relevant federal return, directly or through a certifying acceptance agent, depending on the case.")]),
   ('cards', 'How we help', "Our ITIN services",
     [("Assessing the need", "We determine with you whether an ITIN is needed and for which return.", "Meyvin · our partner", None, None),
      ("Preparing and following the application", "Building the file, checking the documents and following up until the number is issued.", "Our partner", None, None),
      ("Filing in the United States", "Once the ITIN is obtained, US income tax return and related obligations with our partner.", "Our partner", 'us-france-desk.html', "See the US–France desk")]),
   ('whys', 'Good to know', "Points to watch",
     [("A tax number, not a status", "The ITIN does not replace a Social Security number and grants no right of residence or work."),
      ("A number that can expire", "An ITIN can expire, notably if it has not been used on a federal tax return for three consecutive years."),
      ("Precise supporting documents", "The file must include the documents required by the IRS: it is best to check them before sending."),
      ("A process coordinated with France", "Your French and American tax situations are reviewed together.")]),
   ('faq', 'Frequently asked questions', "Frequently asked questions"),
  ],
  faq=[("What is an ITIN?", "The ITIN (Individual Taxpayer Identification Number) is a nine-digit US taxpayer identification number issued by the IRS to people who need one for their federal tax obligations but cannot obtain a Social Security number."),
       ("Is an ITIN the same as a Social Security number?", "No. The ITIN is used only for federal tax purposes. It does not authorise you to work in the United States and does not grant any immigration status."),
       ("Who must apply for an ITIN?", "People who must file a US federal tax return or appear on one, without being able to obtain a Social Security number: for example certain non-residents or resident aliens, spouses and dependants. Each situation needs to be assessed."),
       ("How do you apply for an ITIN?", "The application is made with Form W-7, together with documents proving identity and foreign status and, generally, the federal tax return for which the number is needed. The file can be submitted directly to the IRS or through a certifying acceptance agent, depending on the case."),
       ("Does an ITIN expire?", "It can expire, notably if it has not been used on a federal tax return for three consecutive years. We help you anticipate its renewal."),
       ("Can you help me if I live in France?", "Yes. We communicate in French or in English and coordinate the process with our partner, a French chartered accountant who also holds the US CPA qualification.")],
  ctaH="Would you like to obtain an ITIN?", ctaP="A first conversation to check whether you need an ITIN and to prepare the process."),
 # ------------------------------------------------------------------ Foreign companies in France (FR) — replaces the former page of the same URL
 'intl_fr': dict(file='expert-comptable-international.html', other='international-accountant-france.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR',
  title='Expert-comptable pour sociétés étrangères en France | Meyvin',
  desc="Cabinet d’expertise comptable à Paris pour sociétés étrangères : implantation, comptabilité, fiscalité, paie et reporting au siège, en français ou en anglais.",
  home='index.html', intl='expert-comptable-international.html', crumb=('Accueil', 'Sociétés étrangères en France'),
  eyebrow='International · Sociétés étrangères',
  h1="Votre expert-comptable en France",
  lead="Vous ouvrez une filiale, une succursale ou un bureau de liaison en France, ou vous pilotez déjà une entité française pour un groupe étranger ? Meyvin tient sa comptabilité, sa fiscalité et sa paie, et présente ses comptes à votre maison mère, en français comme en anglais.",
  cta='Prendre rendez-vous', mail='Écrire à Meyvin',
  svc="Expert-comptable pour sociétés étrangères en France : implantation, comptabilité, fiscalité, paie et reporting",
  blocks=[],  # le contenu est dans le fichier source ci-dessous
  main_file='tools/da/intl_fr_main.html', extra_css='css/meyvin-france.css',  # V3 : le <main> vient d'un fichier source ; la FAQ et son JSON-LD en sont lus
  ctaH="Vous souhaitez discuter de votre implantation en France ?", ctaP="Un premier échange de 30 minutes, sans engagement, avec Rachel Illouz."),

 # ------------------------------------------------------------------ Foreign companies in France (EN)
 'intl_en': dict(file='international-accountant-france.html', other='expert-comptable-international.html', shell='accountant-for-smes-france.html', lang='en', locale='en_US',
  title='Accountant in France for Foreign Companies | Meyvin',
  desc="Paris accounting firm for foreign companies: set-up in France, accounting, tax, payroll and reporting to head office, in English or French.",
  home='french-accountant-paris.html', intl='international-accountant-france.html', crumb=('Home', 'Foreign companies in France'),
  eyebrow='International · Foreign companies',
  h1="Your chartered accountant in France",
  lead="Are you opening a subsidiary, a branch or a liaison office in France, or already running a French entity for a foreign group? Meyvin keeps its accounting, tax and payroll and presents its accounts to your head office, in French and in English.",
  cta='Book a meeting', mail='Write to Meyvin',
  svc="Accountant for foreign companies in France: set-up, accounting, tax, payroll and reporting",
  blocks=[],  # le contenu est dans le fichier source ci-dessous
  main_file='tools/da/intl_en_main.html', extra_css='css/meyvin-france.css',  # V3 (même mise en page que la page française)
  ctaH="Would you like to discuss your set-up in France?", ctaP="A first 30-minute conversation, free of obligation, with one of the partners."),


 # ------------------------------------------------------------------ Pages locales (référencement local) : Paris 9e (FR + EN) et Joinville-le-Pont (FR)
 'paris9_fr': dict(file='expert-comptable-paris-9e.html', other='accountant-paris-9th-arrondissement.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR',
  title='Expert-comptable Paris 9e | Meyvin, rue Jules Lefebvre',
  desc="Meyvin, cabinet d’expertise comptable au 3 rue Jules Lefebvre, Paris 9e. Comptabilité, fiscalité, paie et conseil, en français ou en anglais. Rendez-vous.",
  home='index.html', intl='expert-comptable-paris.html', crumb=('Accueil', 'Expert-comptable à Paris', 'Paris 9e'),
  eyebrow='Paris 9e arrondissement',
  h1="Expert-comptable dans le 9e arrondissement de Paris",
  lead="Meyvin est présent au 3 rue Jules Lefebvre, 75009 Paris, du lundi au vendredi, de 9 h à 18 h. Rachel Illouz et Benjamin Haziza, experts-comptables inscrits au tableau de l’Ordre, suivent leurs dossiers en français ou en anglais.",
  cta='Prendre rendez-vous', mail='Écrire à Meyvin', booking='general', footer_with='',
  svc="Expert-comptable à Paris 9e : comptabilité, fiscalité, paie et conseil au dirigeant",
  area=[{"@type": "AdministrativeArea", "name": "Paris 9e arrondissement"}, {"@type": "City", "name": "Paris"}],
  audience="Chefs d’entreprise, professions libérales, PME et start-up à Paris",
  blocks=[
   ('intro', 'Le cabinet dans le 9e', "Un cabinet d’expertise comptable à Paris 9e",
     ["Meyvin est présent au 3 rue Jules Lefebvre, 75009 Paris. Le siège social du cabinet est à Joinville-le-Pont, où il est inscrit à l’Ordre des experts-comptables.",
      "Les deux associés, Rachel Illouz et Benjamin Haziza, sont experts-comptables inscrits au tableau de l’Ordre. Dès le premier rendez-vous, vous échangez avec l’associé qui suivra votre dossier."],
     ["Entrepreneurs, professions libérales et PME", "Start-up en création ou en croissance", "Sociétés étrangères qui s’implantent en France", "Entreprises qui changent d’expert-comptable"]),
   ('cards', 'Nos missions', "Ce que nous faisons pour une entreprise du 9e",
     [("Comptabilité et comptes annuels", "Tenue de la comptabilité, déclarations de TVA, comptes annuels et liasse fiscale, avec un suivi des échéances.", "Meyvin", 'expertises/comptabilite.html', 'Comptabilité et conformité'),
      ("Fiscalité et déclarations", "Déclarations fiscales de l’entreprise et suivi du calendrier, pour ne manquer aucune échéance.", "Meyvin", 'expertises/fiscalite.html', 'Fiscalité des entreprises'),
      ("Paie et obligations sociales", "Bulletins de paie, déclarations sociales et suivi RH, de la première embauche aux équipes plus larges.", "Meyvin", 'expertises/social-paie.html', 'Paie et RH'),
      ("Pilotage et conseil au dirigeant", "Tableaux de bord, suivi de trésorerie, et chiffrage des options avant une décision.", "Meyvin", 'expertises/conseil-gestion.html', 'Pilotage et reporting')]),
   ('whys', 'Pourquoi Meyvin', "Ce que vous trouvez chez Meyvin",
     [("Deux associés experts-comptables", "Rachel Illouz et Benjamin Haziza sont experts-comptables inscrits au tableau de l’Ordre."),
      ("Un associé qui suit votre dossier", "Dès le premier rendez-vous, vous échangez avec l’associé qui vous accompagnera."),
      ("Français et anglais", "Les échanges se font en français ou en anglais."),
      ("Paris 9e et Joinville-le-Pont", "Le cabinet est présent rue Jules Lefebvre, à Paris. Son siège social est à Joinville-le-Pont.")]),
   ('whys', 'Dans le 9e', "Les entreprises du 9e que nous accompagnons",
     [("Les quartiers du 9e", "Saint-Georges, Chaussée-d’Antin, Faubourg-Montmartre et Rochechouart : nous accompagnons les entreprises installées dans le 9e, des commerces aux professions libérales, agences et start-up."),
      ("Les arrondissements voisins", "Les entreprises des 2e, 8e, 10e, 17e et 18e arrondissements, voisins du 9e, peuvent aussi travailler avec le cabinet."),
      ("Sur place ou en visio", "Le cabinet reçoit au 3 rue Jules Lefebvre, entre la rue de Clichy et la rue d’Amsterdam, dans le quartier Saint-Georges, du lundi au vendredi, de 9 h à 18 h. Vous pouvez aussi échanger en visioconférence."),
      ("Les communes voisines de Paris", "Le cabinet accompagne aussi les entreprises de Levallois-Perret et de Joinville-le-Pont.")]),
   ('cards', 'Selon votre situation', "Quelle est votre situation ?",
     [("Vous créez votre entreprise", "Forme de société, formalités de création, puis comptabilité dès le premier exercice.", "Création", 'creation-entreprise-france.html', 'Créer son entreprise en France'),
      ("Vous changez d’expert-comptable", "Reprise du dossier sans perdre l’historique, les échéances ni les accès aux outils.", "Changement de cabinet", 'changer-expert-comptable.html', 'Changer d’expert-comptable'),
      ("Vous représentez une société étrangère", "Implantation en France, suivi des opérations et reporting en français ou en anglais pour votre maison mère.", "International", 'expert-comptable-international.html', 'Sociétés étrangères en France')]),
   ('faq', 'Questions fréquentes', "Questions fréquentes"),
  ],
  faq=[("Comment venir au cabinet à Paris 9e ?", "Le cabinet est au 3 rue Jules Lefebvre, 75009 Paris, entre la rue de Clichy et la rue d’Amsterdam, dans le quartier Saint-Georges. La station Liège, sur la ligne 13 du métro, dessert le quartier. Le cabinet reçoit du lundi au vendredi, de 9 h à 18 h."),
       ("Dans quels quartiers du 9e accompagnez-vous les entreprises ?", "Dans tout le 9e arrondissement : Saint-Georges, Chaussée-d’Antin, Faubourg-Montmartre et Rochechouart. Le cabinet est au 3 rue Jules Lefebvre."),
       ("Travaillez-vous avec des entreprises situées hors du 9e ?", "Oui. Le cabinet accompagne aussi les entreprises des arrondissements voisins, de Levallois-Perret et de Joinville-le-Pont. Le suivi se fait en ligne et vous pouvez rencontrer un associé à Paris 9e."),
       ("Où se trouve le cabinet à Paris ?", "Au 3 rue Jules Lefebvre, 75009 Paris. Le cabinet est présent du lundi au vendredi, de 9 h à 18 h. Son siège social est au 2 quai Pierre Brossolette, 94340 Joinville-le-Pont."),
       ("Comment se passe le premier rendez-vous ?", "Le premier échange dure 30 minutes avec l’un des associés. Vous présentez votre activité, vous posez vos questions et vous précisez ce que vous souhaitez confier au cabinet. Vous pouvez le réserver en ligne."),
       ("Faut-il être dans le 9e pour faire appel à Meyvin ?", "Non. Vous pouvez demander un rendez-vous quelle que soit l’adresse de votre entreprise. Le cabinet intervient à Paris, à Levallois-Perret, à Joinville-le-Pont et à Saint-Maur-des-Fossés."),
       ("Quels services proposez-vous ?", "La comptabilité, la fiscalité, la paie, la création d’entreprise et le conseil au dirigeant. Pour les sociétés étrangères, le cabinet assure l’implantation en France et le reporting à la maison mère."),
       ("Quels sont vos honoraires ?", "Ils dépendent du périmètre de la mission. Vous recevez une proposition écrite qui décrit les travaux, leur fréquence et les honoraires correspondants."),
       ("Peut-on échanger en anglais ?", "Oui. Les échanges se font en français ou en anglais.")],
  see=[('expert-comptable-paris.html', 'Expert-comptable à Paris : le cabinet et ses missions'), ('expert-comptable-joinville-le-pont.html', 'Expert-comptable à Joinville-le-Pont'), ('expert-comptable-levallois-perret.html', 'Expert-comptable pour les entreprises de Levallois-Perret'), ('tarif-expert-comptable.html', 'Tarifs d’un expert-comptable : ce qui détermine les honoraires'), ('les-associes.html', 'Les associés de Meyvin')],
  ctaH="Vous cherchez un expert-comptable à Paris 9e ?", ctaP="Un premier échange de 30 minutes avec l’un des associés, sans engagement."),

 'paris9_en': dict(file='accountant-paris-9th-arrondissement.html', other='expert-comptable-paris-9e.html', shell='accountant-for-smes-france.html', lang='en', locale='en_GB',
  title='Chartered accountant Paris 9th | Meyvin, rue Jules Lefebvre',
  desc="Meyvin, accounting firm at 3 rue Jules Lefebvre, Paris 9th. Accounting, tax, payroll and advisory, in French or English. Book a first conversation.",
  home='french-accountant-paris.html', intl='chartered-accountant-paris.html', crumb=('Home', 'Chartered accountant in Paris', 'Paris 9th arrondissement'),
  eyebrow='Paris 9th arrondissement',
  h1="Chartered accountant in the 9th arrondissement of Paris",
  lead="Meyvin is based at 3 rue Jules Lefebvre, 75009 Paris, Monday to Friday, 9 am to 6 pm. Rachel Illouz and Benjamin Haziza, chartered accountants registered with the French Order, follow their files in French or English.",
  cta='Book a meeting', mail='Write to Meyvin', booking='general', footer_with='',
  svc="Chartered accountant in Paris 9th: accounting, tax, payroll and advisory for business owners",
  area=[{"@type": "AdministrativeArea", "name": "Paris 9th arrondissement"}, {"@type": "City", "name": "Paris"}],
  audience="Business owners, professionals, SMEs and start-ups in Paris",
  blocks=[
   ('intro', 'The firm in the 9th', "An accounting firm in the 9th arrondissement of Paris",
     ["Meyvin is based at 3 rue Jules Lefebvre, 75009 Paris. The firm’s registered office is in Joinville-le-Pont, where it is registered with the Order of chartered accountants.",
      "The two partners, Rachel Illouz and Benjamin Haziza, are chartered accountants registered with the Order. From the first meeting, you speak with the partner who will follow your file."],
     ["Business owners, professionals and SMEs", "Start-ups being created or growing", "Foreign companies setting up in France", "Companies changing accountant"]),
   ('cards', 'What we do', "What we do for a business in the 9th",
     [("Accounting and annual accounts", "Bookkeeping, VAT returns, annual accounts and tax return pack, with every deadline followed.", "Meyvin", 'expertises/accounting-compliance-france.html', 'Accounting and compliance'),
      ("Tax and filings", "The company’s tax filings and the tax calendar, so that no deadline is missed.", "Meyvin", 'expertises/french-tax-advisory.html', 'French business tax'),
      ("Payroll and social obligations", "Payslips, social filings and HR follow-up, from a first hire to larger teams.", "Meyvin", 'expertises/payroll-hr-france.html', 'Payroll and HR'),
      ("Management and owner advice", "Dashboards, cash-flow follow-up, and the numbers behind each option before you decide.", "Meyvin", 'expertises/management-reporting-france.html', 'Management reporting')]),
   ('whys', 'Why Meyvin', "What you get with Meyvin",
     [("Two chartered-accountant partners", "Rachel Illouz and Benjamin Haziza are chartered accountants registered with the Order."),
      ("A partner who follows your file", "From the first meeting, you speak with the partner who will work with you."),
      ("French and English", "Conversations take place in French or in English."),
      ("Paris 9th and Joinville-le-Pont", "The firm is based on rue Jules Lefebvre in Paris. Its registered office is in Joinville-le-Pont.")]),
   ('whys', 'In the 9th', "The businesses in the 9th that we support",
     [("The districts of the 9th", "Saint-Georges, Chaussée-d’Antin, Faubourg-Montmartre and Rochechouart: we support businesses based in the 9th, from shops to professionals, agencies and start-ups."),
      ("Neighbouring arrondissements", "Businesses in the 2nd, 8th, 10th, 17th and 18th arrondissements, which border the 9th, can also work with the firm."),
      ("In person or online", "The firm meets clients at 3 rue Jules Lefebvre, between rue de Clichy and rue d’Amsterdam, in the Saint-Georges district, Monday to Friday, 9 am to 6 pm. You can also meet by video call."),
      ("Nearby towns", "The firm also supports businesses in Levallois-Perret and Joinville-le-Pont.")]),
   ('cards', 'Your situation', "What is your situation?",
     [("You are starting a business", "Choice of company form, formalities, then bookkeeping from the first financial year.", "Start-up", 'company-formation-france.html', 'Starting a business in France'),
      ("You are changing accountant", "Your file is taken over without losing history, deadlines or access to your tools.", "Switching firms", 'switch-accountant-france.html', 'Switching accountant'),
      ("You represent a foreign company", "Set-up in France, follow-up of operations and reporting in French or English for your parent company.", "International", 'international-accountant-france.html', 'Foreign companies in France')]),
   ('faq', 'Frequently asked questions', "Frequently asked questions"),
  ],
  faq=[("How do I get to the firm in Paris 9th?", "The firm is at 3 rue Jules Lefebvre, 75009 Paris, between rue de Clichy and rue d’Amsterdam, in the Saint-Georges district. Liège station, on metro line 13, serves the area. The firm meets clients Monday to Friday, 9 am to 6 pm."),
       ("Which districts of the 9th do you cover?", "The whole 9th arrondissement: Saint-Georges, Chaussée-d’Antin, Faubourg-Montmartre and Rochechouart. The firm is at 3 rue Jules Lefebvre."),
       ("Do you work with businesses outside the 9th?", "Yes. The firm also supports businesses in neighbouring arrondissements, in Levallois-Perret and in Joinville-le-Pont. Follow-up is online and you can meet a partner in Paris 9th."),
       ("Where is the firm in Paris?", "At 3 rue Jules Lefebvre, 75009 Paris. The firm is there Monday to Friday, 9 am to 6 pm. Its registered office is at 2 quai Pierre Brossolette, 94340 Joinville-le-Pont."),
       ("What happens at the first meeting?", "The first conversation lasts 30 minutes with one of the partners. You present your business, ask your questions and say what you would like the firm to handle. You can book it online."),
       ("Do I need to be in the 9th to work with Meyvin?", "No. You can request a meeting whatever your company’s address. The firm works with businesses in Paris, Levallois-Perret, Joinville-le-Pont and Saint-Maur-des-Fossés."),
       ("Which services do you offer?", "Accounting, tax, payroll, company formation and advice to business owners. For foreign companies, the firm handles the set-up in France and the reporting to the parent company."),
       ("What are your fees?", "They depend on the scope of the engagement. You receive a written proposal describing the work, its frequency and the corresponding fees."),
       ("Can we speak in English?", "Yes. Conversations take place in French or in English.")],
  see=[('chartered-accountant-paris.html', 'Chartered accountant in Paris: the firm and its services'), ('accountant-fees-france.html', 'Accountant fees in France: what determines the price'), ('the-partners.html', 'The partners of Meyvin')],
  ctaH="Looking for an accountant in Paris 9th?", ctaP="A first 30-minute conversation with one of the partners, free of obligation."),

 'joinville_fr': dict(file='expert-comptable-joinville-le-pont.html', other='french-accountant-paris.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR',
  title='Expert-comptable Joinville-le-Pont | Meyvin, Paris 9e',
  desc="Cabinet d’expertise comptable dont le siège est à Joinville-le-Pont, avec un bureau à Paris 9e. Comptabilité, fiscalité, paie, conseil. Rendez-vous.",
  home='index.html', intl='expert-comptable-paris.html', crumb=('Accueil', 'Expert-comptable à Paris', 'Joinville-le-Pont'),
  eyebrow='Joinville-le-Pont et Val-de-Marne',
  h1="Expert-comptable à Joinville-le-Pont",
  lead="Le siège de Meyvin est à Joinville-le-Pont, dans le Val-de-Marne. Rachel Illouz et Benjamin Haziza, experts-comptables inscrits au tableau de l’Ordre, accompagnent les entrepreneurs de Joinville-le-Pont, de Saint-Maur-des-Fossés et de Paris.",
  cta='Prendre rendez-vous', mail='Écrire à Meyvin', booking='general', footer_with='', no_alt=True,
  svc="Expert-comptable à Joinville-le-Pont : comptabilité, fiscalité, paie et conseil",
  area=[{"@type": "City", "name": "Joinville-le-Pont"}, {"@type": "City", "name": "Saint-Maur-des-Fossés"}, {"@type": "AdministrativeArea", "name": "Val-de-Marne"}, {"@type": "City", "name": "Paris"}],
  audience="Chefs d’entreprise, indépendants, professions libérales et PME du Val-de-Marne et de Paris",
  blocks=[
   ('intro', 'Le cabinet à Joinville-le-Pont', "Un cabinet d’expertise comptable installé à Joinville-le-Pont",
     ["Le siège social de Meyvin est au 2 quai Pierre Brossolette, 94340 Joinville-le-Pont. C’est là que le cabinet est immatriculé et inscrit à l’Ordre des experts-comptables.",
      "Le cabinet est aussi présent à Paris 9e, au 3 rue Jules Lefebvre, du lundi au vendredi, de 9 h à 18 h. Vous choisissez un premier échange avec l’un des deux associés."],
     ["Indépendants et professions libérales", "TPE et PME", "Entrepreneurs qui créent leur société", "Entreprises qui changent d’expert-comptable"]),
   ('cards', 'Ce que nous faisons', "Comptabilité, fiscalité, paie et conseil",
     [("TPE et PME", "Comptabilité, TVA, comptes annuels, paie et suivi des échéances, avec un associé qui connaît votre dossier.", "Meyvin", 'expert-comptable-pme.html', 'Expert-comptable pour PME'),
      ("Création d’entreprise", "Choix de la forme de société, formalités, puis comptabilité dès le premier exercice.", "Meyvin", 'creation-entreprise-france.html', 'Créer son entreprise en France'),
      ("Conseil au dirigeant", "Rémunération, trésorerie, embauche : nous chiffrons les options avant que vous vous engagiez.", "Meyvin", 'conseil-dirigeant.html', 'Conseil au dirigeant'),
      ("Changement de cabinet", "Reprise du dossier sans perdre l’historique, les échéances ni les accès aux outils.", "Meyvin", 'changer-expert-comptable.html', 'Changer d’expert-comptable')]),
   ('whys', 'Pourquoi Meyvin', "Ce que vous trouvez chez Meyvin",
     [("Un siège dans le Val-de-Marne", "Le siège social de Meyvin est à Joinville-le-Pont, au 2 quai Pierre Brossolette."),
      ("Un bureau à Paris 9e", "Le cabinet est présent au 3 rue Jules Lefebvre, du lundi au vendredi, de 9 h à 18 h."),
      ("Deux associés experts-comptables", "Rachel Illouz et Benjamin Haziza sont experts-comptables inscrits au tableau de l’Ordre."),
      ("Français et anglais", "Les échanges se font en français ou en anglais.")]),
   ('whys', 'Autour de Joinville', "Joinville-le-Pont et les communes voisines",
     [("Les communes voisines", "Nous accompagnons les entreprises de Joinville-le-Pont et des communes voisines : Nogent-sur-Marne, Champigny-sur-Marne et Saint-Maur-des-Fossés."),
      ("Le RER A", "Joinville-le-Pont est desservie par le RER A, sur la branche A2, qui relie le Val-de-Marne à Paris."),
      ("Un rendez-vous à Paris 9e", "Pour un rendez-vous en personne, le cabinet reçoit au 3 rue Jules Lefebvre, à Paris 9e, du lundi au vendredi, de 9 h à 18 h. Le quartier Saint-Georges est desservi par la station Liège, sur la ligne 13 du métro."),
      ("Un suivi en ligne", "Vos pièces et vos échanges passent par des outils en ligne. Vous pouvez aussi échanger en visioconférence.")]),
   ('faq', 'Questions fréquentes', "Questions fréquentes"),
  ],
  faq=[("Comment venir au cabinet depuis Joinville-le-Pont ?", "Le siège social est à Joinville-le-Pont, au 2 quai Pierre Brossolette. Pour un rendez-vous en personne, le cabinet reçoit à Paris 9e. Le RER A dessert Joinville-le-Pont et rejoint Paris."),
       ("Meyvin accompagne-t-il les entreprises de Nogent-sur-Marne et de Champigny-sur-Marne ?", "Oui. Le cabinet accompagne les entreprises de Joinville-le-Pont et des communes voisines, dont Nogent-sur-Marne, Champigny-sur-Marne et Saint-Maur-des-Fossés."),
       ("Où est situé le cabinet ?", "Le siège social est au 2 quai Pierre Brossolette, 94340 Joinville-le-Pont. Le cabinet est aussi présent au 3 rue Jules Lefebvre, 75009 Paris, du lundi au vendredi, de 9 h à 18 h."),
       ("Meyvin accompagne-t-il les entreprises de Saint-Maur-des-Fossés et des communes voisines ?", "Le cabinet intervient à Joinville-le-Pont, à Saint-Maur-des-Fossés, à Paris et à Levallois-Perret. Pour une autre commune, vous pouvez demander un rendez-vous."),
       ("Comment se passe le premier rendez-vous ?", "Le premier échange dure 30 minutes avec l’un des associés. Vous présentez votre activité, vous posez vos questions et vous précisez ce que vous souhaitez confier au cabinet. Vous pouvez le réserver en ligne."),
       ("Quels services proposez-vous ?", "La comptabilité, la fiscalité, la paie, la création d’entreprise et le conseil au dirigeant."),
       ("Quels sont vos honoraires ?", "Ils dépendent du périmètre de la mission. Vous recevez une proposition écrite qui décrit les travaux, leur fréquence et les honoraires correspondants."),
       ("Peut-on échanger en anglais ?", "Oui. Les échanges se font en français ou en anglais.")],
  see=[('expert-comptable-paris.html', 'Expert-comptable à Paris : le cabinet et ses missions'), ('expert-comptable-paris-9e.html', 'Expert-comptable dans le 9e arrondissement de Paris'), ('expert-comptable-levallois-perret.html', 'Expert-comptable pour les entreprises de Levallois-Perret'), ('tarif-expert-comptable.html', 'Tarifs d’un expert-comptable : ce qui détermine les honoraires'), ('les-associes.html', 'Les associés de Meyvin')],
  ctaH="Vous cherchez un expert-comptable à Joinville-le-Pont ?", ctaP="Un premier échange de 30 minutes avec l’un des associés, sans engagement."),
 'levallois_fr': dict(file='expert-comptable-levallois-perret.html', other='french-accountant-paris.html', shell='expert-comptable-pme.html', lang='fr', locale='fr_FR',
  title='Expert-comptable Levallois-Perret | Meyvin, Paris 9e',
  desc="Meyvin accompagne les entreprises de Levallois-Perret : comptabilité, fiscalité, paie et conseil, en français ou en anglais. Bureau à Paris 9e. Rendez-vous.",
  home='index.html', intl='expert-comptable-paris.html', crumb=('Accueil', 'Expert-comptable à Paris', 'Levallois-Perret'),
  eyebrow='Levallois-Perret et Hauts-de-Seine',
  h1="Expert-comptable pour les entreprises de Levallois-Perret",
  lead="Rachel Illouz et Benjamin Haziza, experts-comptables inscrits au tableau de l’Ordre, accompagnent les entreprises de Levallois-Perret et des Hauts-de-Seine. Le cabinet reçoit à Paris 9e et échange aussi en visioconférence, en français ou en anglais.",
  cta='Prendre rendez-vous', mail='Écrire à Meyvin', booking='general', footer_with='', no_alt=True,
  svc="Expert-comptable pour les entreprises de Levallois-Perret : comptabilité, fiscalité, paie et conseil",
  area=[{"@type": "City", "name": "Levallois-Perret"}, {"@type": "AdministrativeArea", "name": "Hauts-de-Seine"}, {"@type": "City", "name": "Paris"}],
  audience="Chefs d’entreprise, indépendants, professions libérales, PME et filiales de sociétés étrangères de Levallois-Perret et des Hauts-de-Seine",
  blocks=[
   ('intro', 'Le cabinet et Levallois-Perret', "Un cabinet parisien qui accompagne les entreprises de Levallois-Perret",
     ["Meyvin est un cabinet d’expertise comptable indépendant, immatriculé à Joinville-le-Pont et présent à Paris 9e, au 3 rue Jules Lefebvre, du lundi au vendredi, de 9 h à 18 h.",
      "Les entreprises de Levallois-Perret n’ont pas à se déplacer pour travailler avec le cabinet : le suivi se fait en ligne, et vous pouvez rencontrer l’un des associés à Paris 9e quand vous le souhaitez."],
     ["Indépendants et professions libérales", "TPE et PME", "Filiales et succursales de sociétés étrangères", "Entreprises qui changent d’expert-comptable"]),
   ('cards', 'Ce que nous faisons', "Comptabilité, fiscalité, paie et conseil",
     [("TPE et PME", "Comptabilité, TVA, comptes annuels, paie et suivi des échéances, avec un associé qui connaît votre dossier.", "Meyvin", 'expert-comptable-pme.html', 'Expert-comptable pour PME'),
      ("Société étrangère en France", "Implantation, comptabilité et fiscalité de la filiale, et reporting pour la maison mère, en français ou en anglais.", "Meyvin", 'expert-comptable-international.html', 'Société étrangère : implantation et suivi en France'),
      ("Conseil au dirigeant", "Rémunération, trésorerie, embauche : nous chiffrons les options avant que vous vous engagiez.", "Meyvin", 'conseil-dirigeant.html', 'Conseil au dirigeant'),
      ("Changement de cabinet", "Reprise du dossier sans perdre l’historique, les échéances ni les accès aux outils.", "Meyvin", 'changer-expert-comptable.html', 'Changer d’expert-comptable')]),
   ('whys', 'Pourquoi Meyvin', "Ce que vous trouvez chez Meyvin",
     [("Un bureau à Paris 9e", "Le cabinet est présent au 3 rue Jules Lefebvre, du lundi au vendredi, de 9 h à 18 h."),
      ("Un suivi à distance", "Vos pièces et vos échanges passent par des outils en ligne, sans déplacement obligatoire."),
      ("Deux associés experts-comptables", "Rachel Illouz et Benjamin Haziza sont experts-comptables inscrits au tableau de l’Ordre."),
      ("Français et anglais", "Les échanges se font en français ou en anglais.")]),
   ('whys', 'Autour de Levallois-Perret', "Levallois-Perret et les communes voisines",
     [("Les communes voisines", "Nous accompagnons les entreprises de Levallois-Perret et des communes voisines : Neuilly-sur-Seine, Clichy, Courbevoie et Asnières-sur-Seine, ainsi que celles du 17e arrondissement de Paris."),
      ("La ligne 3 du métro", "Levallois-Perret est desservie par la ligne 3 du métro, aux stations Louise Michel, Anatole France et Pont de Levallois–Bécon, qui rejoint Paris."),
      ("Un rendez-vous à Paris 9e", "Pour un rendez-vous en personne, le cabinet reçoit au 3 rue Jules Lefebvre, à Paris 9e, du lundi au vendredi, de 9 h à 18 h. Le quartier Saint-Georges est desservi par la station Liège, sur la ligne 13 du métro."),
      ("Un suivi en ligne", "Vos pièces et vos échanges passent par des outils en ligne. Vous pouvez aussi échanger en visioconférence.")]),
   ('faq', 'Questions fréquentes', "Questions fréquentes"),
  ],
  faq=[("Accompagnez-vous les entreprises de Neuilly-sur-Seine, Clichy et Courbevoie ?", "Oui. Le cabinet accompagne les entreprises de Levallois-Perret et des communes voisines, ainsi que celles du 17e arrondissement de Paris."),
       ("Meyvin a-t-il un bureau à Levallois-Perret ?", "Non. Le siège social est à Joinville-le-Pont et le cabinet reçoit à Paris 9e, au 3 rue Jules Lefebvre, du lundi au vendredi, de 9 h à 18 h. Les entreprises de Levallois-Perret sont suivies à distance, et vous pouvez rencontrer un associé à Paris 9e."),
       ("Comment se passe le premier rendez-vous ?", "Le premier échange dure 30 minutes avec l’un des associés. Vous présentez votre activité, vous posez vos questions et vous précisez ce que vous souhaitez confier au cabinet. Vous pouvez le réserver en ligne."),
       ("Accompagnez-vous les filiales de sociétés étrangères ?", "Oui. Le cabinet suit la comptabilité et la fiscalité de filiales et de succursales en France, et prépare le reporting pour la maison mère, en français ou en anglais."),
       ("Quels services proposez-vous ?", "La comptabilité, la fiscalité, la paie, la création d’entreprise et le conseil au dirigeant."),
       ("Quels sont vos honoraires ?", "Ils dépendent du périmètre de la mission. Vous recevez une proposition écrite qui décrit les travaux, leur fréquence et les honoraires correspondants."),
       ("Peut-on échanger en anglais ?", "Oui. Les échanges se font en français ou en anglais.")],
  see=[('expert-comptable-paris.html', 'Expert-comptable à Paris : le cabinet et ses missions'), ('expert-comptable-paris-9e.html', 'Expert-comptable dans le 9e arrondissement de Paris'), ('expert-comptable-joinville-le-pont.html', 'Expert-comptable à Joinville-le-Pont'), ('tarif-expert-comptable.html', 'Tarifs d’un expert-comptable : ce qui détermine les honoraires')],
  ctaH="Vous cherchez un expert-comptable à Levallois-Perret ?", ctaP="Un premier échange de 30 minutes avec l’un des associés, sans engagement."),

}

def esc(t): return html.escape(t, quote=False)

def build(key):
    c = PAGES[key]; k = c['lang']
    shell = open(c['shell'], encoding='utf-8').read()
    ent = re.search(r'<script type="application/ld\+json" id="rb-schema-entity">.*?</script>', shell, re.S).group(0)
    b = shell[shell.index('<body'):]
    header = re.search(r'<header.*?</header>', b, re.S).group(0)
    footer = re.search(r'<footer class="footer".*?</footer>', b, re.S).group(0)
    fw = c.get('footer_with', '')  # '' = page de rendez-vous générique (pages locales, non rattachées à un associé)
    footer = re.sub(r'(<a class="foot5__btn" href="[^"?]*)(?:\?with=(?:benjamin|rachel))?"', (r'\1?with=%s"' % fw) if fw else r'\1"', footer, count=1)  # ces pages sont celles de Rachel (comme js/final-polish.js à l'exécution)
    if k == 'fr':
        header = re.sub(r'<input type="checkbox" id="lang-switch"[^>]*>', '<input type="checkbox" aria-label="Switch to English" onchange="window.location.href=&quot;%s&quot;">' % c['other'], header)
    else:
        header = re.sub(r'onchange="window\.location\.href=&quot;[^&]*&quot;"', 'onchange="window.location.href=&quot;%s&quot;"' % c['other'], header)
    url = BASE + c['file']
    main_src = open(c['main_file'], encoding='utf-8').read().strip() if c.get('main_file') else None
    if main_src:
        # la FAQ du JSON-LD est lue dans le HTML visible : les deux ne peuvent pas diverger
        plain = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()
        faq_items = [(plain(q), plain(a)) for q, a in re.findall(r'<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>', main_src, re.S)]
        assert faq_items, 'aucune question trouvée dans ' + c['main_file']
    else:
        faq_items = c['faq']
    extra_css = ''
    if c.get('extra_css'):
        import hashlib
        extra_css = '\n<link rel="stylesheet" href="%s?v=%s">' % (c['extra_css'], hashlib.md5(open(c['extra_css'], 'rb').read()).hexdigest()[:8])
    faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": c['svc'], "url": url, "inLanguage": c['lang'],
           "provider": {"@id": BASE + "#organization"}, "areaServed": c.get('area', [{"@type": "Country", "name": "France"}, {"@type": "Country", "name": "United States"}]),
           "audience": {"@type": "Audience", "audienceType": c.get('audience', "American companies and individuals subject to US tax")}, "description": c['desc']}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": c['crumb'][0], "item": BASE + c['home']}] + (
        [{"@type": "ListItem", "position": 2, "name": c['crumb'][1], "item": BASE + c['intl']}, {"@type": "ListItem", "position": 3, "name": c['crumb'][2], "item": url}] if len(c['crumb']) == 3
        else [{"@type": "ListItem", "position": 2, "name": c['crumb'][1], "item": url}])}
    fr_file = c['file'] if k == 'fr' else c['other']; en_file = c['file'] if k == 'en' else c['other']
    alt = '' if c.get('no_alt') else f'''<link rel="alternate" hreflang="fr" href="{BASE + fr_file}">
<link rel="alternate" hreflang="en" href="{BASE + en_file}">
<link rel="alternate" hreflang="x-default" href="{BASE + fr_file}">'''
    alttxt = 'Meyvin — expertise comptable, Paris & international' if k == 'fr' else 'Meyvin — French accounting firm, Paris & international'
    head = f'''<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(c['title'])}</title>
<meta name="description" content="{html.escape(c['desc'])}">
<link rel="canonical" href="{url}">
{alt + chr(10) if alt else ''}<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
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
<link rel="preload" href="assets/fonts/dm-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/site.css?v=0">{extra_css}
<script type="application/ld+json" id="rb-schema-main">{json.dumps(svc, ensure_ascii=False, separators=(',', ':'))}</script>
<script type="application/ld+json" id="rb-schema-faq">{json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": c['lang'], "mainEntity": faq}, ensure_ascii=False, separators=(',', ':'))}</script>
{ent}
<script type="application/ld+json" id="rb-schema-breadcrumb">{json.dumps(crumbs, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
'''
    crumb_items = f'<a href="{c["home"]}">{c["crumb"][0]}</a> <span aria-hidden="true">/</span> ' + (f'<a href="{c["intl"]}">{c["crumb"][1]}</a> <span aria-hidden="true">/</span> ' if len(c['crumb']) == 3 else '') + f'<span aria-current="page">{c["crumb"][-1]}</span>'
    crumb = f'<nav class="breadcrumb da-crumb" aria-label="{"Fil d’Ariane" if k == "fr" else "Breadcrumb"}">{crumb_items}</nav>'
    sections = []
    counter = [0]
    def wrap(inner, cls=''):
        cream = counter[0] % 2 == 1; counter[0] += 1
        return f'<section class="section{" section--cream" if cream else ""}{cls}"><div class="container">{inner}</div></section>'
    head_of = lambda e, h: f'<div class="section__head"><p class="eyebrow">{esc(e)}</p><h2>{esc(h)}</h2></div>'
    for blk in c['blocks']:
        t = blk[0]
        if t == 'intro':
            _, e, h, paras, profiles = blk
            ps = ''.join(f'<p class="us-lead">{esc(p)}</p>' for p in paras)
            prof = ''.join(f'<li>{esc(x)}</li>' for x in profiles)
            sections.append(wrap(head_of(e, h) + f'<div class="us-intro"><div class="us-intro__text">{ps}</div><ul class="us-profiles">{prof}</ul></div>'))
        elif t == 'net':
            _, e, h, cols, note, conn = blk
            node = lambda tag, hh, items, cls: f'<article class="us-node {cls}"><span class="intl-publics__tag">{esc(tag)}</span><h3>{esc(hh)}</h3><ul class="us-list">{"".join(f"<li>{esc(x)}</li>" for x in items)}</ul></article>'
            net = node(*cols[0], 'us-node--fr') + f'<div class="us-link" aria-hidden="true"><span>{esc(conn)}</span></div>' + node(*cols[1], 'us-node--us')
            sections.append(wrap(head_of(e, h) + f'<div class="us-net">{net}</div><p class="us-note">{esc(note)}</p>', ' us-network'))
        elif t == 'cards':
            _, e, h, cards = blk
            def card(ti, p, who, href, lt):
                link = f' <a class="us-card__more" href="{href}">{esc(lt)} →</a>' if href else ''
                return f'<article class="us-card"><span class="us-card__who">{esc(who)}</span><h3>{esc(ti)}</h3><p>{esc(p)}{link}</p></article>'
            cls = ' us-cards--4' if len(cards) == 4 else ''
            sections.append(wrap(head_of(e, h) + f'<div class="us-cards{cls}">{"".join(card(*x) for x in cards)}</div>'))
        elif t == 'paths':
            _, e, h, items = blk
            def path(ti, p, bullets, lab, href):
                return (f'<article class="us-card us-path"><h3>{esc(ti)}</h3><p>{esc(p)}</p><ul class="us-list">' + ''.join(f'<li>{esc(x)}</li>' for x in bullets) +
                        f'</ul><p><a class="us-card__more" href="{href}">{esc(lab)} →</a></p></article>')
            sections.append(wrap(head_of(e, h) + '<div class="us-cards us-cards--4">' + ''.join(path(*x) for x in items) + '</div>'))
        elif t == 'whys':
            _, e, h, whys = blk
            sections.append(wrap(head_of(e, h) + '<div class="us-whys">' + ''.join(f'<article class="us-why"><h3>{esc(a)}</h3><p>{esc(b2)}</p></article>' for a, b2 in whys) + '</div>'))
        elif t == 'steps':
            _, e, h, steps = blk
            sections.append(wrap(head_of(e, h) + '<div class="us-steps">' + ''.join(f'<article class="us-step"><span>{nn}</span><h3>{esc(a)}</h3><p>{esc(b2)}</p></article>' for nn, a, b2 in steps) + '</div>'))
        elif t == 'faq':
            _, e, h = blk
            fh = ''.join(f'<details class="faq-item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq_items)
            sections.append(wrap(f'<div class="faq-wrap"><div class="section__head"><p class="eyebrow">{esc(e)}</p><h2>{esc(h)}</h2></div><div class="faq-list">{fh}</div></div>', ' intl-faq'))
    body = '\n'.join(sections)
    hero = f'<section class="seo-hero"><div class="container seo-hero__inner">{crumb}<p class="eyebrow">{esc(c["eyebrow"])}</p><h1>{esc(c["h1"])}</h1><p class="seo-hero__lead">{esc(c["lead"])}</p><div class="seo-hero__actions"><a class="btn btn--primary" href="{c.get("cta_href", BOOK)}" data-booking="{c.get("booking", "rachel" if c.get("cta_href") else "general")}">{esc(c["cta"])}</a></div></div></section>'
    cta = f'<section class="expertise-cta"><div class="container"><h2>{esc(c["ctaH"])}</h2><p>{esc(c["ctaP"])}</p><a href="{BOOK}" target="_blank" rel="noopener" class="btn btn--primary" data-booking="general">{esc(c["cta"])}</a><a href="mailto:contact@meyvin-experts.com" class="btn btn--ghost">{esc(c["mail"])}</a></div></section>'
    see = ''
    if c.get('see'):  # liens « pour aller plus loin » (maillage interne), même balisage que les pages éditoriales
        see = ('<section class="see-also" aria-labelledby="see-also-title"><div class="container"><h2 id="see-also-title">%s</h2><ul>' % ('Go further' if k == 'en' else 'Pour aller plus loin')
               + ''.join(f'<li><a href="{h}">{esc(t)}</a></li>' for h, t in c['see']) + '</ul></div></section>\n')
    main = (main_src + '\n') if main_src else f'<main id="contenu">\n{hero}\n{body}\n{see}{cta}\n</main>\n'
    skip = '<a class="skip" href="#contenu">' + ('Skip to content' if k == 'en' else 'Aller au contenu') + '</a>'
    page = head + '<body>' + skip + '\n' + header + '\n' + main + footer + '\n<script src="js/main.js"></script>\n</body>\n</html>\n'
    open(c['file'], 'w', encoding='utf-8').write(page)
    print('written', c['file'], len(page))

import sys
# python3 tools/build_us_pages.py            -> toutes les pages du fichier
# python3 tools/build_us_pages.py intl_fr   -> seulement la page indiquée (les autres pages ont reçu des retouches après génération)
for key in (sys.argv[1:] or PAGES): build(key)
