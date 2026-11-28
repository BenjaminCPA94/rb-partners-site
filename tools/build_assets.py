#!/usr/bin/env python3
"""Groups the eight shared stylesheets of the inner pages into one file (css/site.css, same order, so the cascade is
unchanged), lightly minified, and points every inner page at it with a content-hash version in the URL.
Run from the repository root after any change to those stylesheets:  python3 tools/build_assets.py"""
import re, glob, hashlib
ORDER = ['styles', 'site-upgrade', 'final-polish', 'final-polish-hotfix', 'mission-polish', 'seo-enhance', 'international-enhance', 'da-site']
def mini(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{};,])\s*', r'\1', css)
    return css.replace(';}', '}').strip()
bundle = '\n'.join(mini(open(f'css/{n}.css', encoding='utf-8').read()) for n in ORDER) + '\n'
open('css/site.css', 'w', encoding='utf-8').write(bundle)
h = hashlib.md5(bundle.encode()).hexdigest()[:8]
seq = re.compile(r'(<link rel="stylesheet" href="((?:\.\./)?)css/styles\.css">\s*)' + ''.join(r'<link rel="stylesheet" href="(?:\.\./)?css/%s\.css">\s*' % n for n in ORDER[1:]))
n = 0
for f in glob.glob('*.html') + glob.glob('*/*.html'):
    if f.startswith('tools/'): continue
    s = open(f, encoding='utf-8').read(); o = s
    s = seq.sub(lambda m: f'<link rel="stylesheet" href="{m.group(2)}css/site.css?v={h}">\n', s)
    s = re.sub(r'css/site\.css\?v=\w+', f'css/site.css?v={h}', s)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print(f'css/site.css {len(bundle)//1024} Ko (v={h}), pages updated: {n}')
