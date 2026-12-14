#!/usr/bin/env python3
"""Adds the photo banner (under the page header) and the image tiles of the 'see also' cards to the static HTML of the inner pages.
Idempotent. Run after the generators and tools/prerender_footer.js (js/da-layout.js does the same at run time as a fallback).
Photos: royalty-free (Unsplash licence), stored in assets/photos/ as <name>-band.jpg (1400x490) and <name>-tile.jpg (640x420)."""
import re, subprocess, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PHOTO = {
 'comptabilite': 'tax', 'accounting-compliance-france': 'tax', 'tarif-expert-comptable': 'tax', 'accountant-fees-france': 'tax',
 'itin-numero-fiscal-americain': 'tax', 'itin-us-taxpayer-number': 'tax',
 'conseil-gestion': 'dashboard', 'management-reporting-france': 'dashboard',
 'social-paie': 'meeting', 'payroll-hr-france': 'meeting',
 'creation-juridique': 'signing', 'company-formation-legal-france': 'signing', 'creation-entreprise-france': 'signing', 'company-formation-france': 'signing',
 'fiscalite': 'documents', 'french-tax-advisory': 'documents', 'impot-sur-le-revenu': 'documents', 'personal-income-tax-france': 'documents', 'immatriculation-tva-france': 'documents', 'vat-registration-france': 'documents',
 'implantation-france': 'handshake', 'french-accountant-france': 'handshake', 'changer-expert-comptable': 'handshake', 'switch-accountant-france': 'handshake',
 'expert-comptable-international': 'towers', 'international-accountant-france': 'towers',
 'pole-franco-americain': 'eiffel', 'us-france-desk': 'eiffel',
 'expert-comptable-pme': 'notebooks', 'accountant-for-smes-france': 'notebooks', 'notre-approche': 'notebooks', 'our-approach': 'notebooks',
 'expert-comptable-startup': 'presenter', 'startup-accountant-france': 'presenter',
 'expert-comptable-paris': 'team-cafe', 'chartered-accountant-paris': 'team-cafe',
 'expert-comptable-pennylane': 'laptop', 'pennylane-accountant-france': 'laptop', 'facturation-electronique': 'laptop', 'e-invoicing-france': 'laptop',
 'daf-externalise': 'suit', 'outsourced-cfo-france': 'suit', 'conseil-dirigeant': 'suit', 'owner-manager-advisory-france': 'suit',
 'expert-comptable-en-ligne': 'bw-laptops', 'online-accountant-france': 'bw-laptops',
}
TILE_EXTRA = {'index': 'dashboard', 'french-accountant-paris': 'dashboard'}  # tiles only (no banner on the home pages)
BLOG = {
 'prix-transfert-reporting': 'towers', 'transfer-pricing-france': 'towers',
 'cotisations-sociales-paie': 'meeting', 'payroll-social-contributions-watch': 'meeting',
 'creer-entreprise-france': 'signing', 'starting-a-company-in-france': 'signing',
 'loi-de-finances-entreprises': 'news', 'finance-law-changes-france': 'news',
 'implantation-structure-etrangere': 'handshake', 'setting-up-foreign-structure-france': 'handshake',
 'facturation-electronique': 'laptop', 'e-invoicing-reform-france': 'laptop',
 'index': 'news', 'index-en': 'news',
}
n = 0
for f in subprocess.check_output(['git', 'ls-files', '*.html']).decode().split():
    key = os.path.basename(f)[:-5]
    isblog = f.startswith('blog/')
    PH = BLOG if isblog else PHOTO
    s = open(f, encoding='utf-8').read(); o = s
    pre = '../' if f.startswith(('expertises/', 'blog/', 'simulateurs/')) else ''
    base = pre + 'assets/photos/'
    if key in PH and 'class="page-photo"' not in s and '<main' in s:
        m = re.search(r'<main[^>]*>\s*(<section\b.*?</section>)', s, re.S)
        if m:
            band = f'\n<section class="page-photo"><div class="container"><figure><img src="{base}{PH[key]}-band.jpg" width="1400" height="490" alt="" decoding="async"></figure></div></section>'
            s = s[:m.end()] + band + s[m.end():]
    def tile(m):
        card = m.group(0)
        if 'rb-related__ph' in card: return card
        href = re.search(r'href="([^"]*)"', card).group(1)
        tgt = os.path.basename(href.split('#')[0])[:-5] if href.split('#')[0].endswith('.html') else ''
        if tgt not in PHOTO and tgt not in TILE_EXTRA: return card
        head_end = card.index('>') + 1
        card = card[:head_end - 1].replace('class="rb-related__card', 'class="rb-related__card has-photo', 1) + '>' + f'<span class="rb-related__ph"><img src="{base}{PHOTO.get(tgt) or TILE_EXTRA[tgt]}-tile.jpg" width="640" height="420" alt="" loading="lazy" decoding="async"></span>' + card[head_end:]
        return card
    if f in ('blog/index.html', 'blog/index-en.html'):
        def bcard(m):
            tag = m.group(0)
            if 'has-photo' in tag: return tag
            href = re.search(r'href="([^"]*)"', tag).group(1)
            tgt = os.path.basename(href)[:-5]
            if tgt not in BLOG: return tag
            tag = tag.replace('blog-card', 'blog-card has-photo', 1)
            return tag + f'<span class="blog-card__ph"><img src="{base}{BLOG[tgt]}-tile.jpg" width="640" height="420" alt="" loading="lazy" decoding="async"></span>'
        s = re.sub(r'<a [^>]*class="card card--link blog-card[^>]*>', bcard, s)
    s = re.sub(r'<a class="rb-related__card[^>]*>.*?</a>', tile, s, flags=re.S)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); n += 1
print('pages updated:', n)
