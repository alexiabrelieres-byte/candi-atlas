#!/usr/bin/env python3
"""Add the GoatCounter visit counter (thecandiatlas.goatcounter.com, cookie-free) to every built page.
Safe to run again: it replaces its own earlier tag. build.py and downloads.py call it last."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
TAG = '<!-- gc --><script data-goatcounter="https://thecandiatlas.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script><!-- /gc -->'
n = 0
for root, _, files in os.walk(DIST):
    for f in files:
        if not f.endswith('.html'): continue
        p = os.path.join(root, f); s = open(p, encoding='utf-8').read()
        s2 = re.sub(r'<!-- gc -->.*?<!-- /gc -->', '', s, flags=re.S)
        if '</head>' not in s2: continue
        s2 = s2.replace('</head>', TAG + '</head>', 1)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2); n += 1
print(f'visit counter on {n} pages')
