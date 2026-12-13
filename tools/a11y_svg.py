#!/usr/bin/env python3
"""Accessibilité : marque comme décoratives (aria-hidden, focusable=false) les petites icônes SVG
(viewBox ≤ 64) qui n'ont ni nom, ni rôle, ni <title>. Idempotent.
Usage : python3 tools/a11y_svg.py   (à relancer après les scripts de génération)"""
import glob
import re

def fix(html):
    i = html.find('<body')
    if i < 0:
        return html
    head, body = html[:i], html[i:]
    def sub(m):
        a = m.group(1)
        if re.search(r'aria-hidden|aria-label|aria-labelledby|role=', a):
            return m.group(0)
        if re.match(r'\s*<title', body[m.end():m.end() + 40]):
            return m.group(0)
        vb = re.search(r'viewBox="([\d.\s-]+)"', a)
        if not vb:
            return m.group(0)
        v = [float(x) for x in vb.group(1).split()]
        if len(v) < 4 or max(v[2], v[3]) > 64:
            return m.group(0)
        extra = ' aria-hidden="true"' + ('' if 'focusable=' in a else ' focusable="false"')
        return '<svg' + a + extra + '>'
    return head + re.sub(r'<svg\b([^>]*)>', sub, body)

n = 0
for f in sorted(glob.glob('*.html') + glob.glob('*/*.html')):
    if f.startswith('tools/'):
        continue
    s = open(f, encoding='utf-8').read()
    t = fix(s)
    if t != s:
        open(f, 'w', encoding='utf-8').write(t)
        n += 1
print(f'a11y_svg: {n} pages modifiées')
