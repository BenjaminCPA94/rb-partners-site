#!/usr/bin/env python3
"""Builds the US-focused pages:
  - pole-franco-americain.html / us-france-desk.html          (US–France desk, 360° support)
  - itin-numero-fiscal-americain.html / itin-us-taxpayer-number.html   (ITIN)
Shell (header, footer, entity JSON-LD) is taken from an existing page of the same language; the content is below.
Run from the repository root, then: node tools/prerender_footer.js (header + footer snapshot, needs a local server),
python3 tools/build_assets.py, python3 tools/build_sitemap.py, python3 tools/build_llms_full.py."""
import re, json, html
BASE = 'https://benjamincpa94.github.io/rb-partners-site/'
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
  title='Expert-comptable international France | Implantation — Meyvin',
  desc="Sociétés étrangères, sociétés et particuliers américains qui s’implantent en France : création de société, comptabilité, fiscalité, paie, reporting FR/EN.",
  home='index.html', intl='expert-comptable-international.html', crumb=('Accueil', 'Sociétés étrangères en France'),
  eyebrow='International · Sociétés étrangères',
  h1="Expert-comptable international : comptabilité, fiscalité et paie des sociétés étrangères en France",
  lead="Vous ouvrez une filiale, une succursale ou un bureau de liaison en France, ou vous pilotez déjà une entité française pour un groupe étranger ? Meyvin tient sa comptabilité, sa fiscalité et sa paie, et présente ses comptes à votre maison mère, en français comme en anglais.",
  cta='Parler à Rachel', cta_href='rendez-vous.html?with=rachel', mail='Écrire à Meyvin',
  svc="Expert-comptable pour sociétés étrangères en France : implantation, comptabilité, fiscalité, paie et reporting",
  blocks=[
   ('paths', 'Quel est votre projet ?', "Choisissez la situation qui ressemble à la vôtre.",
     [("Je prépare mon implantation", "Vous hésitez encore sur la structure ou le calendrier : nous comparons les options avant que vous ne vous engagiez.", ["Bureau de liaison, succursale ou filiale : laquelle choisir", "Calendrier des formalités et premiers interlocuteurs", "Obligations comptables, fiscales et sociales à prévoir"], "Parler à Rachel", "rendez-vous.html?with=rachel"),
      ("Je crée mon entité en France", "La décision est prise : nous coordonnons les étapes jusqu’à une entité opérationnelle.", ["Création de la filiale ou immatriculation de la succursale", "Numéro SIREN et immatriculation à la TVA", "Mise en place de la comptabilité et de la paie"], "Parler à Rachel", "rendez-vous.html?with=rachel"),
      ("J’ai déjà une entité en France", "Vous reprenez ou fiabilisez le suivi d’une filiale ou d’une succursale existante.", ["Comptabilité tenue au quotidien, TVA, impôt sur les sociétés", "Paie et déclarations sociales", "Reporting vers le siège, en français et en anglais"], "Parler à Rachel", "rendez-vous.html?with=rachel"),
      ("Je suis une société ou un particulier américain", "Vous avez des obligations des deux côtés de l’Atlantique : nous coordonnons la France et les États-Unis.", ["Société en France avec Meyvin", "Impôt américain, société aux États-Unis et ITIN avec notre partenaire CPA", "Une seule équipe pour les deux pays"], "Voir le pôle franco-américain", "pole-franco-americain.html")]),
   ('cards', 'Les structures possibles', "Bureau de liaison, succursale ou filiale",
     [("Bureau de liaison", "Une présence limitée, en principe, à des activités préparatoires ou de représentation : prospection, veille, relais auprès des équipes locales. Il ne réalise pas d’opérations commerciales.", "Structure légère", None, None),
      ("Succursale", "Un établissement de la société étrangère en France, sans personnalité juridique distincte. La société étrangère reste directement engagée, et les obligations françaises s’appliquent à l’établissement.", "Sans société distincte", None, None),
      ("Filiale", "Une société française distincte, détenue par la société étrangère, avec ses propres comptes, son dirigeant et ses obligations. C’est le choix le plus courant pour une activité durable.", "Société française", None, None)]),
   ('whys', 'Ce que reçoit votre maison mère', "Un interlocuteur en France, des comptes lisibles au siège.",
     [("Un interlocuteur identifié", "Un associé suit votre dossier dans la durée : vous savez qui appeler."),
      ("Des comptes aux normes françaises", "Comptabilité et déclarations conformes, avec un reporting présenté en anglais."),
      ("Un calendrier local clair", "TVA, impôt sur les sociétés, paie, déclarations sociales : les échéances sont communiquées à l’avance."),
      ("Un rythme adapté au groupe", "Clôtures, reporting mensuel ou trimestriel, réponses aux auditeurs du groupe.")]),
   ('steps', 'Comment nous travaillons', "De la première visio à la comptabilité courante",
     [('01', "Un premier échange", "Trente minutes en visio, en français ou en anglais, pour comprendre votre projet, votre groupe et votre calendrier. Sans engagement."),
      ('02', "Une proposition écrite", "Vous recevez les travaux inclus, leur fréquence et les honoraires correspondants."),
      ('03', "Mise en place et suivi", "Nous organisons les formalités puis la comptabilité, la fiscalité et la paie, avec un reporting adapté au siège.")]),
   ('cards', 'Pour aller plus loin', "Pages utiles pour votre implantation",
     [("Immatriculation à la TVA", "Quand et comment une société étrangère doit s’immatriculer à la TVA en France.", "Fiscalité", 'immatriculation-tva-france.html', "Lire la page"),
      ("Implantation en France", "Le détail de notre mission avant, pendant et après la création de l’entité française.", "Mission", 'expertises/implantation-france.html', "Lire la page"),
      ("Pôle franco-américain", "Pour les sociétés et particuliers américains : France, États-Unis et ITIN.", "États-Unis", 'pole-franco-americain.html', "Lire la page")]),
   ('faq', 'Questions fréquentes', "Questions fréquentes sur l’implantation en France"),
  ],
  faq=[("Bureau de liaison, succursale ou filiale : que choisir ?", "Cela dépend de votre activité et de votre projet. Un bureau de liaison reste limité à des activités préparatoires, une succursale n’est pas une personne morale distincte, une filiale est une société française à part entière. Nous vous aidons à cadrer le bon choix avec vos conseils juridiques."),
       ("Quelle comptabilité faut-il tenir en France ?", "Une société établie en France tient sa comptabilité selon les règles françaises et dépose ses déclarations fiscales et sociales. Nous pouvons présenter les comptes et le reporting en anglais pour votre maison mère."),
       ("Quand faut-il s’immatriculer à la TVA en France ?", "Cela dépend de la nature de votre activité et de vos opérations en France. Nous analysons votre situation avant toute démarche ; voir aussi notre page sur l’immatriculation à la TVA."),
       ("Qui s’occupe de la paie des salariés en France ?", "Nous établissons les bulletins de paie et les déclarations sociales, et nous organisons le circuit des informations avec votre équipe locale ou votre siège."),
       ("Pouvez-vous accompagner une société ou un particulier américain ?", "Oui. Meyvin s’occupe de la France ; notre partenaire, expert-comptable français titulaire du diplôme américain de CPA, s’occupe des États-Unis. Voir notre page franco-américaine et notre page ITIN."),
       ("Peut-on échanger en anglais ?", "Oui. Les échanges, les comptes présentés au siège et le reporting peuvent se faire en français ou en anglais.")],
  ctaH="Vous souhaitez discuter de votre implantation en France ?", ctaP="Un premier échange de 30 minutes, sans engagement, avec Rachel Illouz."),

 # ------------------------------------------------------------------ Foreign companies in France (EN)
 'intl_en': dict(file='international-accountant-france.html', other='expert-comptable-international.html', shell='accountant-for-smes-france.html', lang='en', locale='en_US',
  title='Accountant in France for Foreign Companies | Meyvin',
  desc="Accounting firm for foreign companies and American companies or individuals setting up in France: company creation, accounting, tax, payroll and FR/EN reporting.",
  home='french-accountant-paris.html', intl='international-accountant-france.html', crumb=('Home', 'Foreign companies in France'),
  eyebrow='International · Foreign companies',
  h1="International accountant in France: accounting, tax and payroll for foreign companies",
  lead="Are you opening a subsidiary, a branch or a liaison office in France, or already running a French entity for a foreign group? Meyvin keeps its accounting, tax and payroll and presents its accounts to your head office, in French and in English.",
  cta='Talk to Rachel', cta_href='book-a-meeting.html?with=rachel', mail='Write to Meyvin',
  svc="Accountant for foreign companies in France: set-up, accounting, tax, payroll and reporting",
  blocks=[
   ('paths', 'What is your project?', "Pick the situation that looks like yours.",
     [("I am preparing my set-up", "You are still deciding on the structure or the timing: we compare the options before you commit.", ["Liaison office, branch or subsidiary: which one", "Timeline of the formalities and first contacts", "Accounting, tax and social obligations to plan for"], "Talk to Rachel", "book-a-meeting.html?with=rachel"),
      ("I am creating my entity in France", "The decision is made: we coordinate the steps until the entity is operational.", ["Creation of the subsidiary or registration of the branch", "SIREN number and VAT registration", "Setting up accounting and payroll"], "Talk to Rachel", "book-a-meeting.html?with=rachel"),
      ("I already have an entity in France", "You are taking over or tightening the follow-up of an existing subsidiary or branch.", ["Day-to-day accounting, VAT, corporate income tax", "Payroll and social security filings", "Reporting to head office, in French and in English"], "Talk to Rachel", "book-a-meeting.html?with=rachel"),
      ("I am an American company or individual", "You have obligations on both sides of the Atlantic: we coordinate France and the United States.", ["Your company in France with Meyvin", "US tax, US company and ITIN with our CPA partner", "One team for both countries"], "See the US–France desk", "us-france-desk.html")]),
   ('cards', 'Possible structures', "Liaison office, branch or subsidiary",
     [("Liaison office", "A presence limited, in principle, to preparatory or representative activities: prospecting, market watch, relay to local teams. It does not carry out commercial transactions.", "Light structure", None, None),
      ("Branch", "An establishment of the foreign company in France, without a separate legal personality. The foreign company remains directly liable, and French obligations apply to the establishment.", "No separate company", None, None),
      ("Subsidiary", "A separate French company, owned by the foreign company, with its own accounts, its own manager and its own obligations. It is the most common choice for a lasting activity.", "French company", None, None)]),
   ('whys', 'What your head office receives', "A contact in France, accounts that make sense at head office.",
     [("An identified contact", "A partner follows your file over time: you know who to call."),
      ("Accounts under French rules", "Compliant bookkeeping and filings, with reporting presented in English."),
      ("A clear local calendar", "VAT, corporate income tax, payroll, social filings: deadlines are communicated in advance."),
      ("A pace that fits the group", "Closings, monthly or quarterly reporting, answers to the group’s auditors.")]),
   ('steps', 'How we work', "From the first video call to day-to-day accounting",
     [('01', "A first conversation", "Thirty minutes by video, in French or in English, to understand your project, your group and your timeline. No commitment."),
      ('02', "A written proposal", "You receive the work included, its frequency and the corresponding fees."),
      ('03', "Set-up and follow-up", "We organise the formalities, then accounting, tax and payroll, with reporting suited to head office.")]),
   ('cards', 'Going further', "Useful pages for your set-up in France",
     [("VAT registration", "When and how a foreign company must register for VAT in France.", "Tax", 'vat-registration-france.html', "Read the page"),
      ("Setting up in France", "The detail of our work before, during and after the creation of the French entity.", "Service", 'french-accountant-france.html', "Read the page"),
      ("US–France desk", "For American companies and individuals: France, the United States and the ITIN.", "United States", 'us-france-desk.html', "Read the page")]),
   ('faq', 'Frequently asked questions', "Frequently asked questions about setting up in France"),
  ],
  faq=[("Liaison office, branch or subsidiary: which one?", "It depends on your activity and your project. A liaison office remains limited to preparatory activities, a branch is not a separate legal entity, a subsidiary is a French company in its own right. We help you frame the right choice with your legal advisers."),
       ("Which accounting must be kept in France?", "A company established in France keeps its books under French rules and files its tax and social returns. We can present the accounts and reporting in English for your head office."),
       ("When must we register for VAT in France?", "It depends on the nature of your activity and your operations in France. We analyse your situation before any step; see also our page on VAT registration."),
       ("Who handles payroll for employees in France?", "We prepare the payslips and social filings, and organise the flow of information with your local team or your head office."),
       ("Can you support an American company or individual?", "Yes. Meyvin handles France; our partner, a French chartered accountant who also holds the US CPA qualification, handles the United States. See our US–France desk and ITIN pages."),
       ("Can we talk in English?", "Yes. Discussions, the accounts presented to head office and reporting can be in French or in English.")],
  ctaH="Would you like to discuss your set-up in France?", ctaP="A first 30-minute conversation, free of obligation, with Rachel Illouz."),

}

def esc(t): return html.escape(t, quote=False)

def build(key):
    c = PAGES[key]; k = c['lang']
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
    faq_items = c['faq']
    faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": c['svc'], "url": url, "inLanguage": c['lang'],
           "provider": {"@type": "AccountingService", "name": "Meyvin", "url": BASE}, "areaServed": [{"@type": "Country", "name": "France"}, {"@type": "Country", "name": "United States"}],
           "audience": {"@type": "Audience", "audienceType": "American companies and individuals subject to US tax"}, "description": c['desc']}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": c['crumb'][0], "item": BASE + c['home']}] + (
        [{"@type": "ListItem", "position": 2, "name": c['crumb'][1], "item": BASE + c['intl']}, {"@type": "ListItem", "position": 3, "name": c['crumb'][2], "item": url}] if len(c['crumb']) == 3
        else [{"@type": "ListItem", "position": 2, "name": c['crumb'][1], "item": url}])}
    fr_file = c['file'] if k == 'fr' else c['other']; en_file = c['file'] if k == 'en' else c['other']
    alt = f'''<link rel="alternate" hreflang="fr" href="{BASE + fr_file}">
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
    hero = f'<section class="seo-hero"><div class="container seo-hero__inner">{crumb}<p class="eyebrow">{esc(c["eyebrow"])}</p><h1>{esc(c["h1"])}</h1><p class="seo-hero__lead">{esc(c["lead"])}</p><div class="seo-hero__actions"><a class="btn btn--primary" href="{c.get("cta_href", BOOK)}" data-booking="{"rachel" if c.get("cta_href") else "general"}">{esc(c["cta"])}</a></div></div></section>'
    cta = f'<section class="expertise-cta"><div class="container"><h2>{esc(c["ctaH"])}</h2><p>{esc(c["ctaP"])}</p><a href="{BOOK}" target="_blank" rel="noopener" class="btn btn--primary" data-booking="general">{esc(c["cta"])}</a><a href="mailto:contact@meyvin-experts.com" class="btn btn--ghost">{esc(c["mail"])}</a></div></section>'
    main = f'<main id="contenu">\n{hero}\n{body}\n{cta}\n</main>\n'
    skip = '<a class="skip" href="#contenu">' + ('Skip to content' if k == 'en' else 'Aller au contenu') + '</a>'
    page = head + '<body>' + skip + '\n' + header + '\n' + main + footer + '\n<script src="js/main.js"></script>\n</body>\n</html>\n'
    open(c['file'], 'w', encoding='utf-8').write(page)
    print('written', c['file'], len(page))

for key in PAGES: build(key)
