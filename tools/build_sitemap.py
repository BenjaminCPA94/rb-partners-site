#!/usr/bin/env python3
"""Rebuilds sitemap.xml: same URL set as the current file, plus <lastmod> (date of the last commit touching the page)
and the hreflang alternates (xhtml:link) read from each page. Run from the repository root."""
import re, subprocess, html
BASE = 'https://www.meyvin-experts.com/'
cur = open('sitemap.xml', encoding='utf-8').read()
urls = re.findall(r'<loc>([^<]+)</loc>', cur)
EXTRA = ['pole-franco-americain.html', 'us-france-desk.html', 'itin-numero-fiscal-americain.html', 'itin-us-taxpayer-number.html',
         'expert-comptable-paris-9e.html', 'accountant-paris-9th-arrondissement.html', 'expert-comptable-joinville-le-pont.html', 'expert-comptable-levallois-perret.html']
urls += [BASE + e for e in EXTRA if BASE + e not in urls]
def path(u):
    p = u[len(BASE):]
    return p or 'index.html'
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for u in urls:
    f = path(u)
    s = open(f, encoding='utf-8').read()
    d = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], capture_output=True, text=True).stdout.strip()
    alts = re.findall(r'<link[^>]+hreflang="([^"]+)"[^>]+href="([^"]+)"', s) + [(a, b) for b, a in re.findall(r'<link[^>]+href="([^"]+)"[^>]+hreflang="([^"]+)"', s)]
    seen, links = set(), []
    for l, h in alts:
        if (l, h) in seen: continue
        seen.add((l, h)); links.append(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{html.escape(h)}"/>')
    out.append('  <url>\n    <loc>%s</loc>%s\n%s\n  </url>' % (u, f'\n    <lastmod>{d}</lastmod>' if d else '', '\n'.join(links)))
out.append('</urlset>\n')
open('sitemap.xml', 'w', encoding='utf-8').write('\n'.join(out))
print(len(urls), 'urls')
