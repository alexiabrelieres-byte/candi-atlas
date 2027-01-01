#!/usr/bin/env python3
"""Build The Candi Atlas: dist/index.html (English) and dist/id/index.html (Indonesian)
from the English source /home/claude/candi/index.html.

The source keeps all data in English (the site's logic reads it). The Indonesian build
fills the TR / TRG / TRK dictionaries, which the page applies to the data at start-up,
and swaps interface text in the HTML and the JavaScript.
"""
import json, os, re, shutil, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get('SRC', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'))
DIST = os.environ.get('DIST', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'site'))
BASE = os.environ.get('BASE', 'https://candi-atlas.netlify.app').rstrip('/')

exec(open(os.path.join(HERE, 'a_small.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'c_misc.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'g_id.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'kp_id.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'ui_id.py'), encoding='utf-8').read())

notes_en = open(os.path.join(HERE, 'B_notes.txt'), encoding='utf-8').read().split('\n')
notes_id = open(os.path.join(HERE, 'B_notes_id.txt'), encoding='utf-8').read().rstrip('\n').split('\n')
assert len(notes_en) == len(notes_id)
TR = {}
TR.update(A); TR.update(C)
TR.update({e: i for e, i in zip(notes_en, notes_id) if e})

src = open(SRC, encoding='utf-8').read()
cut = src.find('<script>')
assert cut > 0


def seo(lang):
    en = lang == 'en'
    url = BASE + ('/' if en else '/id/')
    title = ('The Candi Atlas: ancient Hindu-Buddhist temples of Indonesia' if en
             else 'The Candi Atlas: candi Hindu-Buddha kuno di Indonesia')
    desc = ('An interactive atlas of 122 ancient Hindu and Buddhist temples (candi) in Indonesia, from Sumatra and Java to Bali, '
            'Sumbawa and Kalimantan. Explore them by kingdom and era on a map and timeline, read about each temple, compare '
            'architectural styles and plan a trip.' if en else
            'Atlas interaktif 122 candi Hindu dan Buddha kuno di Indonesia, dari Sumatra dan Jawa hingga Bali, Sumbawa dan '
            'Kalimantan. Jelajahi menurut kerajaan dan zaman di peta dan garis waktu, baca kisah tiap candi, bandingkan gaya '
            'arsitektur dan rencanakan perjalanan.')
    ld = [{
        "@context": "https://schema.org", "@type": "WebSite", "name": "The Candi Atlas", "url": BASE + '/',
        "inLanguage": ["en", "id"], "description": desc,
        "author": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'}
    }, {
        "@context": "https://schema.org", "@type": "Dataset", "name": "The Candi Atlas" + ('' if en else ' (Bahasa Indonesia)'),
        "description": desc, "url": url, "inLanguage": lang,
        "keywords": (["candi", "Hindu temples", "Buddhist temples", "Indonesia", "Java", "Majapahit", "Borobudur", "Prambanan", "archaeology"] if en
                     else ["candi", "candi Hindu", "candi Buddha", "Indonesia", "Jawa", "Majapahit", "Borobudur", "Prambanan", "arkeologi"]),
        "spatialCoverage": {"@type": "Place", "name": "Indonesia"},
        "temporalCoverage": "0400/1527",
        "creator": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'},
        "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by-nc/4.0/", "creditText": "The Candi Atlas (thecandiatlas.org)", "dateModified": datetime.date.today().isoformat()
    }]
    return (f'<title>{title}</title>\n'
            f'<meta name="description" content="{desc}">\n'
            f'<link rel="canonical" href="{url}">\n'
            f'<link rel="alternate" hreflang="en" href="{BASE}/">\n'
            f'<link rel="alternate" hreflang="id" href="{BASE}/id/">\n'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}/">\n'
            f'<meta property="og:type" content="website">\n'
            f'<meta property="og:site_name" content="The Candi Atlas">\n'
            f'<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{desc}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{BASE}/thumbnail.jpg">\n'
            f'<meta property="og:image:width" content="1600"><meta property="og:image:height" content="1080">\n'
            f'<meta property="og:locale" content="{"en_GB" if en else "id_ID"}">\n'
            f'<meta property="og:locale:alternate" content="{"id_ID" if en else "en_GB"}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')


def set_seo(s, lang):
    a, b = s.index('<!--seo-->'), s.index('<!--/seo-->') + len('<!--/seo-->')
    return s[:a] + seo(lang) + s[b:]


def rep(s, a, b, n=None, where=''):
    c = s.count(a)
    if c == 0 or (n is not None and c != n):
        raise SystemExit(f'[{where}] expected {n or ">=1"} of {a[:90]!r}, found {c}')
    return s.replace(a, b)


# ---------- English ----------
en = set_seo(src, 'en')

# ---------- Indonesian ----------
html, js = src[:cut], src[cut:]
html = rep(html, '<html lang="en">', '<html lang="id">', 1, 'html')
html = set_seo(html, 'id')
# language switch: links point the other way, Indonesian is current
html = rep(html, '<a href="./" hreflang="en" lang="en" aria-current="true">', '<a href="../" hreflang="en" lang="en">', 1, 'lang')
html = rep(html, '<a href="id/" hreflang="id" lang="id">', '<a href="./" hreflang="id" lang="id" aria-current="true">', 1, 'lang')
for a, b in HTML_PAIRS:
    html = rep(html, a, b, None, 'html')
for a, b in JS_PAIRS:
    js = rep(js, a, b, None, 'js')
js = rep(js, 'const TR={},TRG={},TRK={};',
         'const TR=' + json.dumps(TR, ensure_ascii=False) + ',TRG=' + json.dumps(G_ID, ensure_ascii=False) +
         ',TRK=' + json.dumps(KP_ID, ensure_ascii=False) + ';', 1, 'dict')
idv = html + js

# ---------- write ----------
os.makedirs(DIST + '/id', exist_ok=True)
open(DIST + '/index.html', 'w', encoding='utf-8').write(en)
open(DIST + '/id/index.html', 'w', encoding='utf-8').write(idv)
for f in ['thumbnail.jpg', 'favicon.ico', 'favicon.svg', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png']:
    src_f = os.path.join(os.environ.get('ASSETS', DIST), f)
    if os.path.abspath(src_f) != os.path.abspath(os.path.join(DIST, f)) and os.path.exists(src_f):
        shutil.copy(src_f, DIST + '/' + f)
today = datetime.date.today().isoformat()
alt = (f'<xhtml:link rel="alternate" hreflang="en" href="{BASE}/"/>'
       f'<xhtml:link rel="alternate" hreflang="id" href="{BASE}/id/"/>'
       f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>')
open(DIST + '/sitemap.xml', 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    f'<url><loc>{BASE}/</loc><lastmod>{today}</lastmod>{alt}</url>\n'
    f'<url><loc>{BASE}/id/</loc><lastmod>{today}</lastmod>{alt}</url>\n'
    f'<url><loc>{BASE}/downloads/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/id/downloads/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/downloads/paper-models/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/id/downloads/model-kertas/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/trip/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/id/trip/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/kingdoms/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/id/kingdoms/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/styles/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/id/styles/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/glossary/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/id/glossary/</loc><lastmod>{today}</lastmod></url>\n'
    f'<url><loc>{BASE}/sinauaksara/</loc><lastmod>{today}</lastmod></url>\n</urlset>\n')
open(DIST + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
print('built', len(en), len(idv), 'BASE', BASE)
# Sinau Aksara (src/sinauaksara) is a self-contained page with its own EN/ID switch; copy it as is
shutil.copytree(os.path.join(HERE, '..', 'sinauaksara'), os.path.join(DIST, 'sinauaksara'), dirs_exist_ok=True)
exec(open(os.path.join(HERE, '..', 'downloads.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'downloads.py')})

exec(open(os.path.join(HERE, '..', 'blog.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'blog.py')})
exec(open(os.path.join(HERE, '..', 'reliefs.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'reliefs.py')})
exec(open(os.path.join(HERE, '..', 'palace.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'palace.py')})
exec(open(os.path.join(HERE, '..', 'trippage.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'trippage.py')})
exec(open(os.path.join(HERE, '..', 'prerender.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'prerender.py')})
exec(open(os.path.join(HERE, '..', 'templepages.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'templepages.py')})
exec(open(os.path.join(HERE, '..', 'heromap.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'heromap.py')})
exec(open(os.path.join(HERE, '..', 'homepage.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'homepage.py')})
exec(open(os.path.join(HERE, '..', 'sidenav.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'sidenav.py')})
exec(open(os.path.join(HERE, '..', 'counter.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'counter.py')})
exec(open(os.path.join(HERE, '..', 'updates.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, '..', 'updates.py')})
