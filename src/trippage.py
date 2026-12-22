#!/usr/bin/env python3
"""Write the trip planner pages, site/trip/ (EN) and site/id/trip/ (ID), from the built atlas pages.
The page is the same atlas page with class "tripmode" on <html>: only the top bar, "My trip" and the footer show.
Your trip is kept in the browser (localStorage), so it is the same on the atlas page and the trip page. build.py calls this."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
BASE = os.environ.get('BASE', 'https://thecandiatlas.org').rstrip('/')
T = {'en': dict(src='index.html', out='trip/index.html', home='/', here='/trip/', title='My trip · The Candi Atlas',
                desc='Plan a trip to the ancient temples of Indonesia: add temples from The Candi Atlas and get a driving order, day by day, with Google Maps routes.'),
     'id': dict(src='id/index.html', out='id/trip/index.html', home='/id/', here='/id/trip/', title='Perjalanan saya · The Candi Atlas',
                desc='Rencanakan perjalanan ke candi-candi kuno di Indonesia: tambahkan candi dari The Candi Atlas dan dapatkan urutan perjalanan per hari, dengan rute Google Maps.')}
def one(k):
    t = T[k]; s = open(os.path.join(DIST, t['src']), encoding='utf-8').read()
    def R(a, b, n=1):
        nonlocal s
        c = s.count(a) if isinstance(a, str) else len(re.findall(a, s))
        assert c == n or (n is None and c), (k, a, c)
        s = s.replace(a, b) if isinstance(a, str) else re.sub(a, b, s)
    R(f'<html lang="{k}">', f'<html lang="{k}" class="tripmode">')
    R(re.compile(r'<title>(?!\$)[^<]*</title>'), f'<title>{t["title"]}</title>')
    R(re.compile(r'<meta name="description" content="[^"]*">'), f'<meta name="description" content="{t["desc"]}">')
    R(re.compile(r'<meta property="og:title" content="[^"]*">'), f'<meta property="og:title" content="{t["title"]}">')
    R(re.compile(r'<meta property="og:description" content="[^"]*">'), f'<meta property="og:description" content="{t["desc"]}">', None)
    R(re.compile(r'<link rel="canonical" href="[^"]*">'), f'<link rel="canonical" href="{BASE}{t["here"]}">')
    R(re.compile(r'<meta property="og:url" content="[^"]*">'), f'<meta property="og:url" content="{BASE}{t["here"]}">')
    R(re.compile(r'(<link rel="alternate" hreflang="(?:en|x-default)" href=")[^"]*(">)'), rf'\g<1>{BASE}/trip/\2', 2)
    R(re.compile(r'(<link rel="alternate" hreflang="id" href=")[^"]*(">)'), rf'\g<1>{BASE}/id/trip/\2')
    # language switch
    R(re.compile(r'<a href="[^"]*" hreflang="en" lang="en"'), '<a href="/trip/" hreflang="en" lang="en"')
    R(re.compile(r'<a href="[^"]*" hreflang="id" lang="id"'), '<a href="/id/trip/" hreflang="id" lang="id"')
    # top menu: sections become links back to the atlas; Trip is the current page
    R(re.compile(r'<button type="button" data-go="([a-z]+)"(?: aria-current="true")?>([^<]*)</button>'), rf'<a class="mhome" href="{t["home"]}#\1">\2</a>', None)
    R(f'<a class="mtrip" href="{t["here"]}" id="tripnav">', f'<a class="mtrip" href="{t["here"]}" id="tripnav" aria-current="true">')
    # in-page links in the HTML (not the script) go to the atlas page
    parts = re.split(r'(<script\b.*?</script>)', s, flags=re.S)
    s = ''.join(x if x.startswith('<script') else re.sub(r'href="#([a-z][\w-]*)"', rf'href="{t["home"]}#\1"', x) for x in parts)
    os.makedirs(os.path.dirname(os.path.join(DIST, t['out'])), exist_ok=True)
    open(os.path.join(DIST, t['out']), 'w', encoding='utf-8').write(s)
for k in T: one(k)
print('trip pages written')
