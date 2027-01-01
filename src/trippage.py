#!/usr/bin/env python3
"""Write the trip planner pages, site/trip/ (EN) and site/id/trip/ (ID), from the built atlas pages.
The page is the same atlas page with class "tripmode" on <html>: only the top bar, "My trip" and the footer show.
Your trip is kept in the browser (localStorage), so it is the same on the atlas page and the trip page. build.py calls this."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
BASE = os.environ.get('BASE', 'https://thecandiatlas.org').rstrip('/')
PAGES = {}
PAGES['trip'] = {'en': dict(src='index.html', out='trip/index.html', home='/', here='/trip/', title='My trip · The Candi Atlas',
                desc='Plan a trip to the ancient temples of Indonesia: add temples from The Candi Atlas and get a driving order, day by day, with Google Maps routes.'),
     'id': dict(src='id/index.html', out='id/trip/index.html', home='/id/', here='/id/trip/', title='Perjalanan saya · The Candi Atlas',
                desc='Rencanakan perjalanan ke candi-candi kuno di Indonesia: tambahkan candi dari The Candi Atlas dan dapatkan urutan perjalanan per hari, dengan rute Google Maps.')}
PAGES['kingdoms'] = {'en': dict(src='index.html', out='kingdoms/index.html', home='/', here='/kingdoms/', title='Kingdoms and dynasties of ancient Indonesia · The Candi Atlas',
                desc='The kingdoms and dynasties behind the temples of Indonesia, from Kutai around 400 to the end of Majapahit: their stories, rulers, records and temples.'),
     'id': dict(src='id/index.html', out='id/kingdoms/index.html', home='/id/', here='/id/kingdoms/', title='Kerajaan dan wangsa Nusantara kuno · The Candi Atlas',
                desc='Kerajaan dan wangsa di balik candi-candi Indonesia, dari Kutai sekitar tahun 400 hingga akhir Majapahit: kisah, raja, sumber sejarah, dan candinya.')}
PAGES['styles'] = {'en': dict(src='index.html', out='styles/index.html', home='/', here='/styles/', title='How to tell the temple styles apart · The Candi Atlas',
                desc='How the ancient temples of Indonesia differ by period and island: compare two styles side by side, then test yourself with the style quiz.'),
     'id': dict(src='id/index.html', out='id/styles/index.html', home='/id/', here='/id/styles/', title='Cara membedakan gaya candi · The Candi Atlas',
                desc='Kenali perbedaan candi-candi kuno di Indonesia menurut zaman dan pulau: bandingkan dua gaya berdampingan, lalu uji dirimu dengan kuis gaya.')}
PAGES['glossary'] = {'en': dict(src='index.html', out='glossary/index.html', home='/', here='/glossary/', title='Glossary of temple words · The Candi Atlas',
                desc='Words used across The Candi Atlas, from temple parts to gods and royal titles, explained simply.'),
     'id': dict(src='id/index.html', out='id/glossary/index.html', home='/id/', here='/id/glossary/', title='Glosarium istilah candi · The Candi Atlas',
                desc='Istilah yang dipakai di The Candi Atlas, dari bagian candi hingga nama dewa dan gelar raja, dijelaskan dengan sederhana.')}
MODE = {'trip': 'tripmode', 'kingdoms': 'kingsmode', 'styles': 'stylesmode', 'glossary': 'glossmode'}
NAV = {'trip': ('<a class="mtrip" href="{h}" id="tripnav">', '<a class="mtrip" href="{h}" id="tripnav" aria-current="true">'),
       'kingdoms': ('<a class="msub" href="{h}" id="kingsnav">', '<a class="msub" href="{h}" id="kingsnav" aria-current="true">'),
       'styles': ('<a class="msub" href="{h}" id="stylesnav">', '<a class="msub" href="{h}" id="stylesnav" aria-current="true">'),
       'glossary': None}
def one(name, k):
    t = PAGES[name][k]; s = open(os.path.join(DIST, t['src']), encoding='utf-8').read()
    def R(a, b, n=1):
        nonlocal s
        c = s.count(a) if isinstance(a, str) else len(re.findall(a, s))
        assert c == n or (n is None and c), (k, a, c)
        s = s.replace(a, b) if isinstance(a, str) else re.sub(a, b, s)
    R(f'<html lang="{k}">', f'<html lang="{k}" class="{MODE[name]} subpage">')
    R(re.compile(r'<title>(?!\$)[^<]*</title>'), f'<title>{t["title"]}</title>')
    R(re.compile(r'<meta name="description" content="[^"]*">'), f'<meta name="description" content="{t["desc"]}">')
    R(re.compile(r'<meta property="og:title" content="[^"]*">'), f'<meta property="og:title" content="{t["title"]}">')
    R(re.compile(r'<meta property="og:description" content="[^"]*">'), f'<meta property="og:description" content="{t["desc"]}">', None)
    R(re.compile(r'<link rel="canonical" href="[^"]*">'), f'<link rel="canonical" href="{BASE}{t["here"]}">')
    R(re.compile(r'<meta property="og:url" content="[^"]*">'), f'<meta property="og:url" content="{BASE}{t["here"]}">')
    R(re.compile(r'(<link rel="alternate" hreflang="(?:en|x-default)" href=")[^"]*(">)'), rf'\g<1>{BASE}/{name}/\2', 2)
    R(re.compile(r'(<link rel="alternate" hreflang="id" href=")[^"]*(">)'), rf'\g<1>{BASE}/id/{name}/\2')
    # language switch
    R(re.compile(r'<a href="[^"]*" hreflang="en" lang="en"'), f'<a href="/{name}/" hreflang="en" lang="en"')
    R(re.compile(r'<a href="[^"]*" hreflang="id" lang="id"'), f'<a href="/id/{name}/" hreflang="id" lang="id"')
    # top menu: sections become links back to the atlas; Trip is the current page
    R(re.compile(r'<button type="button" data-go="([a-z]+)"(?: aria-current="true")?>([^<]*)</button>'), rf'<a class="mhome" href="{t["home"]}temples/#\1">\2</a>', None)
    if NAV[name]: R(NAV[name][0].format(h=t["here"]), NAV[name][1].format(h=t["here"]))
    R(re.compile(r'(<a class="brand" href=")#east-java'), rf'\g<1>{t["home"]}')
    # in-page links in the HTML (not the script) go to the atlas page
    parts = re.split(r'(<script\b.*?</script>)', s, flags=re.S)
    s = ''.join(x if x.startswith('<script') else re.sub(r'href="#([a-z][\w-]*)"', rf'href="{t["home"]}temples/#\1"', x) for x in parts)
    os.makedirs(os.path.dirname(os.path.join(DIST, t['out'])), exist_ok=True)
    open(os.path.join(DIST, t['out']), 'w', encoding='utf-8').write(s)
for name in PAGES:
    for k in PAGES[name]: one(name, k)
print('trip, styles and glossary pages written')
