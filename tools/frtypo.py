#!/usr/bin/env python3
"""Typographie : français = espace insécable avant « : ; ? ! » et « % », après « « », avant « » » ;
anglais = pas d'espace avant : ; ? !.

Ne touche que le texte visible des pages (balise <html lang="fr"> ou "en"), jamais les
attributs, les scripts, les styles, le JSON-LD, ni <code>/<pre>/<svg>. Idempotent.
Usage : python3 tools/frtypo.py [fichier.html ...]   (sans argument : toutes les pages)
À relancer après tools/build_home.py et tools/build_associes_main.py.
"""
import glob
import re
import sys

NB = '&nbsp;'
SKIP = ('script', 'style', 'code', 'pre', 'svg', 'textarea', 'noscript', 'title')
TOKEN = re.compile(r'(<!--[\s\S]*?-->|<[^>]+>)')
OPEN = re.compile(r'<\s*([a-zA-Z0-9]+)')
CLOSE = re.compile(r'<\s*/\s*([a-zA-Z0-9]+)')


def fix_text(t: str) -> str:
    t = re.sub(r'(?<=[^\s>]) +([:;?!»])(?=[\s<.,)\]…]|$)', NB + r'\1', t)
    t = re.sub(r'(«) +', r'\1' + NB, t)
    t = re.sub(r'(\d) +(%|€)', r'\1' + NB + r'\2', t)
    return t


def fix_text_en(t: str) -> str:
    """Anglais : pas d'espace (ni insécable) avant : ; ? !"""
    return re.sub(r'([A-Za-z0-9)\]%])(?: |&nbsp;)+([:;?!])(?=[\s<.,)\]…]|$)', r'\1\2', t)


def process(html: str, en: bool = False) -> str:
    m = re.search(r'<body\b', html)
    if not m:
        return html
    head, body = html[:m.start()], html[m.start():]
    out, stack = [], []
    for tok in TOKEN.split(body):
        if not tok:
            continue
        if tok.startswith('<'):
            mc = CLOSE.match(tok)
            mo = OPEN.match(tok)
            if mc and mc.group(1).lower() in SKIP and stack and stack[-1] == mc.group(1).lower():
                stack.pop()
            elif mo and mo.group(1).lower() in SKIP and not tok.rstrip().endswith('/>'):
                stack.append(mo.group(1).lower())
            out.append(tok)
        else:
            out.append(tok if stack else (fix_text_en(tok) if en else fix_text(tok)))
    return head + ''.join(out)


def main(paths):
    changed = 0
    for p in paths:
        s = open(p, encoding='utf-8').read()
        m = re.search(r'<html[^>]*\blang="(fr|en)', s[:400])
        if not m:
            continue
        n = process(s, m.group(1) == 'en')
        if n != s:
            open(p, 'w', encoding='utf-8').write(n)
            changed += 1
    print(f'frtypo: {changed} pages modifiées')


if __name__ == '__main__':
    args = sys.argv[1:] or sorted(glob.glob('*.html') + glob.glob('*/*.html'))
    main(args)
