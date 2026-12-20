#!/usr/bin/env python3
"""Builds the two home pages (French index.html, English french-accountant-paris.html) from
tools/da/home.css + tools/da/home.body.tpl (the French source).

The SEO head (title, description, canonical, hreflang, Open Graph) of each page is kept as it is in the
repository; the structured data blocks are kept too, except the FAQ block (there is no FAQ on the page any more).
The English page is the French body with its texts replaced through the table below: every text node must be
in the table (or in SAME), otherwise the build stops and lists what is missing.

Run from the repository root:  python3 tools/build_home.py
"""
import re, subprocess

def git_show(path):
    try:
        return subprocess.check_output(['git', 'show', f'HEAD:{path}']).decode('utf-8')
    except subprocess.CalledProcessError:
        return open(path, encoding='utf-8').read()

css = open('tools/da/home.css', encoding='utf-8').read()
body_fr = open('tools/da/home.body.tpl', encoding='utf-8').read()

def head_of(src):
    marks = [m for m in ('<script>/* Rideau', '<link rel="preload" href="assets/fonts/dm-sans-latin-wght-normal.woff2"') if m in src]
    i = min(src.index(m) for m in marks)             # everything before the page's own fonts/styles: meta, SEO, language redirect
    head = src[:i]
    head = re.sub(r'<html lang="(\w+)"[^>]*>', r'<html lang="\1">', head, count=1)
    ld = ''.join(m.group(0) + '\n' for m in re.finditer(r'<script type="application/ld\+json" id="rb-schema-(?:main|entity)">.*?</script>', src, re.S))
    return head, ld

SRC = {'fr': git_show('index.html'), 'en': git_show('french-accountant-paris.html')}

# ---------- English ----------
TXT = {
 'Aller au contenu': 'Skip to content', 'Accueil': 'Home',
 # --- accueil (textes v4)
 'Cabinet d’expertise comptable · Paris': 'Accounting firm · Paris', 'MEYVIN': 'MEYVIN', 'Votre partenaire comptable à chaque étape': 'Your accounting partner at every stage', 'de votre développement': 'of your growth',
 'Installé à Paris 9e, avec son siège à Joinville-le-Pont, Meyvin accompagne les dirigeants, indépendants, PME et start-up : comptabilité, fiscalité, paie et conseil. L’accompagnement international couvre aussi les sociétés étrangères qui s’implantent en France. Vous échangez en français ou en anglais.': 'Based in the 9th arrondissement of Paris, with its registered office in Joinville-le-Pont, Meyvin supports business owners, freelancers, SMEs and start-ups: accounting, tax, payroll and advisory. International support also covers foreign companies setting up in France. You can work with us in English or in French.',
 'Premier échange de 30 minutes en visioconférence, sans engagement.': 'A first 30-minute video call, with no obligation.',
 # --- accueil v2 : texte du hero
 'Vous créez ou dirigez une entreprise en France ?': 'Do you start or run a business in France?',
 'suit votre dossier.': 'remains your main point of contact.',
 'Vous représentez une société étrangère qui s’implante en France ?': 'Do you represent a foreign company setting up in France?',
 'vous accompagne, en français ou en anglais.': 'supports you, in French or English.',
 'Rencontrer les associés': 'Meet the partners',
 'Nos expertises françaises': 'Our French expertise', 'Nos expertises internationales': 'Our international expertise',
 'Vous changez d’expert-comptable ?': 'Switching accountants?', 'Voir comment se passe la reprise de votre dossier': 'See how we take over your file',
 'Quel est votre projet ?': 'How can we help your business in France?',
 'Créer mon entreprise': 'Start my business', 'Confier la comptabilité de ma PME': 'Outsource my SME’s accounting', 'Structurer et suivre ma start-up': 'Structure and monitor my start-up',
 'Changer d’expert-comptable': 'Switch accountants', 'Lettre de mission, préavis, échanges avec votre ancien cabinet : nous organisons la reprise de votre dossier sans trou dans vos déclarations.': 'Engagement letter, notice period, exchanges with your previous firm: we organise the handover of your file so no filing is missed.',
 'Implanter ma société en France': 'Set up my company in France', 'Gérer mes obligations en France et aux États-Unis': 'Manage my obligations in France and the US',
 'Choix de la structure, comptabilité et fiscalité dès le départ.': 'Choice of structure, accounting and tax from day one.',
 # --- accueil : « Quel est votre projet ? » revu
 'Choix de la structure, formalités, comptabilité et fiscalité dès le départ.': 'Choice of structure, formalities, accounting and tax from day one.',
 'Comptabilité, TVA, impôt sur les sociétés, paie et trésorerie, avec un point régulier sur vos chiffres.': 'Accounting, VAT, corporate income tax, payroll and cash, with a regular review of your figures.',
 'Structurer et suivre ma start‑up ou ma société en croissance': 'Plan cash flow and report to investors',
 'Structure, comptabilité, paie, trésorerie et reporting pour vos investisseurs et vos banques.': 'Structure, accounting, payroll, cash and reporting for your investors and banks.',
 'Filiale, succursale ou bureau de liaison : comptabilité, fiscalité, paie et comptes présentés à votre maison mère.': 'Subsidiary, branch or liaison office: accounting, tax, payroll and accounts presented to your parent company.',
 'Accompagnement 360° de vos obligations entre la France et les États-Unis': '360° support for your obligations between France and the United States',
 'Comptabilité, TVA, impôt sur les sociétés, paie et trésorerie.': 'Accounting, VAT, corporate income tax, payroll and cash.',
 'Structure, comptabilité, paie, trésorerie et reporting pour vos investisseurs.': 'Structure, accounting, payroll, cash and reporting for your investors.',
 'Filiale, succursale ou bureau de liaison : comptabilité, fiscalité et paie.': 'Subsidiary, branch or liaison office: accounting, tax and payroll.',
 'La France avec Meyvin, les États-Unis avec notre partenaire titulaire du diplôme américain de CPA.': 'France with Meyvin, the United States with our partner who holds the US CPA qualification.',
 'Deux associés qui connaissent votre dossier': 'Two partners who know your business',
 'Rachel Illouz accompagne les entreprises étrangères qui s’implantent en France. Benjamin Haziza conseille les entrepreneurs et dirigeants qui y développent leur activité.':
   'Rachel Illouz supports foreign companies setting up in France. Benjamin Haziza advises the entrepreneurs and business owners who grow their business there.',
 'Nos domaines d’expertise': 'Our areas of expertise',
 '03 / International': '03 / International', 'Implanter et gérer votre société en France': 'Set up and run your company in France',
 'Société étrangère : notre accompagnement de votre implantation et du suivi de vos opérations en France': 'Foreign company: our support for your set-up and the ongoing management of your operations in France',
 'Accompagnement 360° : notre expertise franco-américaine au service de vos projets': '360° support: our US–France expertise for your projects',
 'Vous êtes une entreprise étrangère souhaitant développer votre activité en France, créer une filiale, ouvrir une succursale ou établir un bureau de liaison ?':
   'Are you a foreign company looking to grow your business in France, set up a subsidiary, open a branch or establish a liaison office?',
 'Meyvin vous accompagne à chaque étape de votre implantation, du choix de la structure juridique à la gestion quotidienne de vos obligations comptables, fiscales et sociales. Nous assurons également le reporting financier auprès de votre maison mère, en français ou en anglais, pour faciliter le pilotage de votre activité en France.':
   'Meyvin supports you at every stage of your set-up, from choosing the legal structure to the day-to-day management of your accounting, tax and payroll obligations. We also prepare the financial reporting for your head office, in French or in English, to make it easier to steer your business in France.',
 'Vous êtes une entreprise américaine souhaitant vous implanter en France ou un particulier américain résidant ou envisageant de vous installer en France ?':
   'Are you an American company planning to set up in France, or an American individual living in France or planning to move there?',
 'Meyvin vous accompagne dans vos démarches comptables, fiscales et administratives. Avec notre partenaire français, Certified Public Accountant (CPA) aux États-Unis, nous vous proposons un accompagnement coordonné pour répondre à vos obligations des deux côtés de l’Atlantique.':
   'Meyvin supports you with your accounting, tax and administrative procedures. With our French partner, a Certified Public Accountant (CPA) in the United States, we offer coordinated support so that you can meet your obligations on both sides of the Atlantic.',
 'Implanter votre société en France': 'Set up your company in France', 'Découvrir notre expertise franco-américaine': 'Discover our US–France expertise',
 'Prenez 30 minutes avec l’un des associés pour présenter votre activité, poser vos questions et préciser ce que vous souhaitez confier au cabinet.':
   'Take 30 minutes with one of the partners to present your business, ask your questions and set out what you would like to entrust to the firm.',
 'Rachel a développé son expertise au sein de cabinets internationaux, où elle a accompagné des entreprises européennes, américaines et asiatiques dans leur implantation et leur développement en France.': 'Rachel built her expertise within international accounting firms, supporting European, US and Asian companies with their establishment and development in France.',
 'Benjamin a débuté sa carrière chez Ernst & Young (EY) en audit auprès de grands comptes, avant de s’orienter vers l’expertise comptable et l’accompagnement entrepreneurial.': 'Benjamin began his career at Ernst & Young (EY), auditing large corporate accounts, before moving into public accounting and entrepreneurial advisory.',

 'Cabinet d’expertise comptable à Paris. Deux associés, un interlocuteur dédié, en français comme en anglais.': 'Accounting firm in Paris. Two partners, one dedicated contact, in French and in English.',
 'Meyvin · R.C.S. Créteil 134&nbsp;110&nbsp;683 · Experts-comptables inscrits au tableau de l’': 'Meyvin · Créteil Trade Register 134\u00a0110\u00a0683 · Chartered accountants registered with the ', 'Associée · Experte-comptable': 'Partner · Chartered accountant', 'Associé · Expert-comptable': 'Partner · Chartered accountant',
 'Expertises': 'Expertise', 'Implantation en France': 'Setting up in France', 'Réserver un échange →': 'Book a call →', 'Pages utiles': 'Useful pages',
 'Expert-comptable Paris': 'Accountant in Paris', 'Expert-comptable PME': 'Accountant for SMEs', 'Expert-comptable start-up': 'Start-up accountant', 'Expert-comptable Pennylane': 'Pennylane accountant',
 'Expert-comptable en ligne': 'Online accountant', 'DAF externalisé': 'Outsourced CFO', 'Immatriculation TVA': 'VAT registration', 'Guide de l’implantation': 'Market-entry guide', 'Retour en haut ↑': 'Back to top ↑',

 '01 / Le cabinet': '01 / The firm', '02 / Nos expertises': '02 / Our expertise','Sociétés étrangères en France': 'Foreign companies in France', 'Pôle franco-américain': 'US–France desk', 'ITIN américain': 'US ITIN',

 'Le cabinet': 'The firm', 'Les associés': 'The partners', 'Notre approche': 'Our approach',
 'Nos expertises': 'Our expertise', 'Conformité & comptabilité': 'Compliance & accounting', 'Pilotage & reporting': 'Management & reporting',
 'Social & RH': 'Payroll & HR', 'Juridique & création': 'Legal & company formation', 'Conseil au dirigeant': 'Owner-manager advisory',
 'Facturation électronique': 'E-invoicing', 'Ressources': 'Resources', 'Blog': 'Blog', 'Simulateurs': 'Calculators',
 'Tarifs d’un expert-comptable': 'Accountant fees', 'Changer d’expert-comptable': 'Switching accountants', 'Expert-comptable en ligne': 'Online accountant',
 'Parlons de votre projet': 'Let’s talk about your project','en France': 'in France',
 'Prendre rendez-vous': 'Book a call', 'Un associé.': 'One partner.', 'Pas un numéro de dossier.': 'Not a file number.',
 'Ancrés à Paris. Ouverts sur le monde.': 'Rooted in Paris. Open to the world.',
 'Un lien direct avec les associés': 'A direct line to the partners', 'Un accompagnement FR / EN': 'French / English support',
 'Des outils connectés': 'Connected tools', 'Pilotage et conseil': 'Management and advisory',
 '01 / Nos expertises': '01 / Our expertise',
 'Tout ce qui fait la vie administrative et financière d’une entreprise, réuni dans un seul cabinet.':
   'Everything that makes up the administrative and financial life of a business, in a single firm.',
 'Comptabilité & fiscalité': 'Accounting & tax', 'Comptabilité et fiscalité courantes': 'Day-to-day accounting and tax',
 'Tenue de la comptabilité, déclarations de TVA, acomptes d’impôt sur les sociétés, comptes annuels et liasse fiscale.':
   'Bookkeeping, VAT returns, corporate income tax instalments, annual accounts and tax return package.',
 'Découvrir': 'Discover',
 'Suivi de trésorerie, tableaux de bord, budget et prévisionnel, commentés avec vous lors de rendez-vous réguliers.':
   'Cash monitoring, dashboards, budget and forecast, reviewed with you in regular meetings.',
 'Social & ressources humaines': 'Payroll & human resources', 'Bulletins de paie, déclarations sociales, contrats de travail et formalités d’embauche.':
   'Payslips, social security filings, employment contracts and hiring formalities.',
 'Choix de la forme juridique, création de la société, approbation annuelle des comptes et formalités courantes.':
   'Choice of legal form, company creation, annual approval of the accounts and ongoing formalities.',
 'Rémunération du dirigeant, dividendes, holding : des décisions chiffrées avant d’être prises.':
   'Owner-manager pay, dividends, holding company: decisions worked out in numbers before they are made.',
 'Choix de la plateforme, paramétrage et organisation de vos flux de facturation pour la réforme.':
   'Choosing the platform, setting it up and organising your invoice flows for the reform.',
 '02 / Le cabinet': '02 / The firm',
 'Rencontrez vos associés': 'Meet your partners', 'Associée': 'Partner', 'Associé': 'Partner',
 'Sociétés étrangères & américaines': 'Foreign & American companies', 'Dirigeants & entrepreneurs en France': 'Business owners & entrepreneurs in France',
 '04 / Pour y voir plus clair': '04 / For a clearer view', 'Les bonnes questions.': 'The right questions.', 'Sans le jargon.': 'Without the jargon.',
 'Toutes nos ressources': 'All our resources', 'Guide pratique / 01': 'Practical guide / 01', 'Combien coûte un expert-comptable ?': 'How much does an accountant cost?',
 'Vie de l’entreprise / 02': 'Company life / 02', 'Changer de cabinet, sans repartir de zéro.': 'Switching firms, without starting over.',
 'Outils / 03': 'Tools / 03', 'Vos premiers calculs, en quelques clics.': 'Your first calculations, in a few clicks.', 'Explorer': 'Explore',
 'Réserver un premier échange': 'Book a first conversation', 'Ou écrivez à': 'Or write to', 'Rachel :': 'Rachel:', '· Benjamin :': '· Benjamin:',
 'Indépendants d’esprit. Partenaires de votre avenir.': 'Independent in spirit. Partners in your future.', 'Tout en haut ↑': 'Back to top ↑',
 'Meyvin · Expertise comptable à Paris': 'Meyvin · French accounting in Paris', 'Mentions légales': 'Legal notice', 'Confidentialité': 'Privacy',
}
SAME = {'Ordre des', 'experts-comptables', 'Benjamin Haziza', 'Rachel Illouz', 'International', 'Ordre des experts-comptables', 'Contact', 'WhatsApp', 'Rachel · 06 24 12 67 69', 'Benjamin · 07 61 53 46 70', 'Paris, France', 'RI', 'BH', 'M', 'Meyvin', 'meyvin', 'Rachel Illouz', 'Benjamin Haziza', 'contact@meyvin-experts.com', '©', '2026', '↗', '/', '.', 'FR', 'EN', 'International ↗', '48°51′ N — 2°21′ E', '01', '02', '03', '04', '05', '06', '−', '+'}
ATTR = {
 'Rachel Illouz et Benjamin Haziza, associés du cabinet Meyvin': 'Rachel Illouz and Benjamin Haziza, partners of Meyvin',
 'Portrait de Rachel Illouz': 'Portrait of Rachel Illouz', 'Portrait de Benjamin Haziza': 'Portrait of Benjamin Haziza',
 'La tour Eiffel et la Seine, à Paris': 'The Eiffel Tower and the Seine, in Paris', 'Les gratte-ciel de New York': 'The skyscrapers of New York',
 'Meyvin, accueil': 'Meyvin, home', 'Navigation principale': 'Main navigation', 'Ouvrir le menu': 'Open the menu', 'Pied de page': 'Footer',
 'Meyvin dans l’annuaire de l’Ordre des experts-comptables (nouvel onglet)': 'Meyvin in the Ordre des experts-comptables directory (opens in a new tab)', 'Rachel Illouz sur LinkedIn': 'Rachel Illouz on LinkedIn', 'Benjamin Haziza sur LinkedIn': 'Benjamin Haziza on LinkedIn', 'Meyvin, haut de page': 'Meyvin, top of page',
 'Façade et balcons d’un immeuble haussmannien à Paris, en noir et blanc': 'Facade and balconies of a Haussmann-style building in Paris, in black and white',
}
HREF = [  # French page -> its English counterpart
 ('pole-franco-americain.html', 'us-france-desk.html'), ('itin-numero-fiscal-americain.html', 'itin-us-taxpayer-number.html'), ('creation-entreprise-france.html', 'company-formation-france.html'), ('rendez-vous.html', 'book-a-meeting.html'),
 ('expert-comptable-paris.html', 'chartered-accountant-paris.html'), ('expert-comptable-pme.html', 'accountant-for-smes-france.html'), ('expert-comptable-startup.html', 'startup-accountant-france.html'), ('expert-comptable-pennylane.html', 'pennylane-accountant-france.html'), ('daf-externalise.html', 'outsourced-cfo-france.html'), ('immatriculation-tva-france.html', 'vat-registration-france.html'), ('expertises/implantation-france.html', 'french-accountant-france.html'), ('mentions-legales.html', 'mentions-legales.html'),
 ('expert-comptable-international.html#clients-americains', 'international-accountant-france.html#us-clients'),
 ('index.html', 'french-accountant-paris.html'), ('les-associes.html#rachel', 'the-partners.html#rachel'), ('les-associes.html#benjamin', 'the-partners.html#benjamin'), ('les-associes.html', 'the-partners.html'), ('notre-approche.html', 'our-approach.html'),
 ('expertises/comptabilite.html', 'expertises/accounting-compliance-france.html'), ('expertises/conseil-gestion.html', 'expertises/management-reporting-france.html'),
 ('expertises/social-paie.html', 'expertises/payroll-hr-france.html'), ('expertises/creation-juridique.html', 'expertises/company-formation-legal-france.html'),
 ('conseil-dirigeant.html', 'owner-manager-advisory-france.html'), ('facturation-electronique.html', 'e-invoicing-france.html'),
 ('expert-comptable-international.html', 'international-accountant-france.html'), ('tarif-expert-comptable.html', 'accountant-fees-france.html'),
 ('changer-expert-comptable.html', 'switch-accountant-france.html'), ('expert-comptable-en-ligne.html', 'online-accountant-france.html'),
 ('blog/index.html', 'blog/index-en.html'), ('simulateurs/index.html', 'simulateurs/index-en.html'),
]

FR_ADDR = '<span class="foot5__addr">Siège&nbsp;: 2 quai Pierre Brossolette<br>94340 Joinville-le-Pont<br>Paris&nbsp;: 3 rue Jules Lefebvre, 75009<br>Du lundi au vendredi, de&nbsp;9&nbsp;h&nbsp;à&nbsp;18&nbsp;h</span>'
EN_ADDR = '<span class="foot5__addr">Registered office: 2 quai Pierre Brossolette<br>94340 Joinville-le-Pont<br>Paris: 3 rue Jules Lefebvre, 75009<br>Monday to Friday, 9&nbsp;am to 6&nbsp;pm</span>'

EN_PLACES = '<p class="contact__alt contact__places">Office in the 9th arrondissement of Paris, registered office in Joinville-le-Pont<br><a href="accountant-paris-9th-arrondissement.html">Paris 9th</a></p>'

def to_english(b):
    b = b.replace(FR_ADDR, '<!--ADDR-->')
    b = re.sub(r'<p class="contact__alt contact__places">.*?</p>', '<!--PLACES-->', b, flags=re.S)
    missing = []
    def text(m):
        raw = m.group(1)
        t = raw.strip()
        k = t.replace('&amp;', '&')
        if not t or k in SAME or not re.search(r'[A-Za-zÀ-ÿ]', t): return m.group(0)
        if k in TXT: return '>' + raw.replace(t, TXT[k].replace('&', '&amp;')) + '<'
        missing.append(t); return m.group(0)
    # only the page markup: scripts are left untouched
    parts = re.split(r'(<script.*?</script>)', b, flags=re.S)
    out = []
    for p in parts:
        if p.startswith('<script'): out.append(p); continue
        p = re.sub(r'>([^<>]+)<', text, p)
        for k, v in ATTR.items():
            p = p.replace(f'"{k}"', f'"{v}"')
        for fr, en in HREF:
            p = p.replace(f'href="{fr}"', f'href="{en}"')
        out.append(p)
    assert not missing, sorted(set(missing))
    s = ''.join(out)
    s = s.replace('<!--ADDR-->', EN_ADDR)
    s = s.replace('<!--PLACES-->', EN_PLACES)
    s = s.replace('<span class="lang"><b>FR</b> / <a href="french-accountant-paris.html" hreflang="en" lang="en">EN</a></span>',
                  '<span class="lang"><a href="index.html?lang=fr" hreflang="fr" lang="fr">FR</a> / <b>EN</b></span>')
    s = s.replace('<html lang="fr">', '<html lang="en">')
    return s

def page(lang, body):
    head, ld = head_of(SRC[lang])
    return (head + '<link rel="preload" href="assets/fonts/dm-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="preload" href="assets/paris-hero-poster.jpg" as="image" fetchpriority="high">\n<link rel="stylesheet" href="css/fonts.css">\n<style>\n' + css + '</style>\n' + ld + '</head>\n<body>\n' + body + '</body>\n</html>\n')

fr = page('fr', body_fr)
en = page('en', to_english(body_fr))
open('index.html', 'w', encoding='utf-8').write(fr)
open('french-accountant-paris.html', 'w', encoding='utf-8').write(en)
print('index.html', len(fr), '| french-accountant-paris.html', len(en))
