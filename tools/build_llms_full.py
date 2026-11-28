#!/usr/bin/env python3
"""Builds llms-full.txt: the text of every indexable page (title, URL, description, headings, paragraphs, list items,
FAQ answers) in one markdown file, for language models that read a single document. Run from the repository root."""
import re, html
BASE = 'https://benjamincpa94.github.io/rb-partners-site/'
cur = open('sitemap.xml', encoding='utf-8').read()
urls = re.findall(r'<loc>([^<]+)</loc>', cur)
SKIP = ('mentions-legales', 'politique-confidentialite')
def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t); t = html.unescape(t)
    return re.sub(r'\s+', ' ', t).strip()
out = ['# Meyvin — full text of the main pages', '',
       '> Plain-text version of the pages listed in llms.txt, for language models. Each section starts with the page URL. French pages are in French, English pages in English.', '']
n = 0
for u in urls:
    f = u[len(BASE):] or 'index.html'
    if any(k in f for k in SKIP): continue
    s = open(f, encoding='utf-8').read()
    title = clean(re.search(r'<title[^>]*>(.*?)</title>', s, re.S).group(1))
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)
    m = re.search(r'<main.*?</main>', s, re.S)
    body = re.sub(r'<(script|style|nav|svg|aside)\b.*?</\1>', '', m.group(0) if m else s, flags=re.S)
    lines, seen = [], set()
    for tag, txt in re.findall(r'<(h[1-4]|p|li|summary|dt|dd|figcaption)\b[^>]*>(.*?)</\1>', body, re.S):
        t = clean(txt)
        if len(t) < 3 or t in seen: continue
        seen.add(t)
        if tag in ('h1', 'h2', 'h3', 'h4'): lines.append('\n' + '#' * (int(tag[1]) + 1) + ' ' + t)
        elif tag == 'li': lines.append('- ' + t)
        else: lines.append(t)
    out += [f'## {title}', f'URL: {u}', (f'Description: {html.unescape(desc.group(1))}' if desc else ''), ''] + lines + ['', '---', '']
    n += 1
open('llms-full.txt', 'w', encoding='utf-8').write('\n'.join(out))
print(n, 'pages')
