#!/usr/bin/env python3
"""Split the built atlas page in two, EN and ID. Called by build.py after templepages.py, before sidenav.py.
- site/temples/ : the Temples page. The whole interactive atlas (map, kingdoms, search, temple cards, Beyond the candi)
  with the list of all temples by region underneath (taken from the page templepages.py just wrote).
- site/index.html : the light front page: top bar, hero, sources and footer, without the atlas script.
  Old links such as /#t-borobudur, /#east-java or /#kingdom-majapahit are sent on to the right page."""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
BASE = os.environ.get('BASE', 'https://thecandiatlas.org').rstrip('/')
T = {'en': dict(src='index.html', home='/', h1='Temples', title='Temples of ancient Indonesia: map, timeline and all 122 sites · The Candi Atlas',
                desc='Explore the ancient Hindu and Buddhist temples of Indonesia on an interactive map and timeline. Search by kingdom, deity, century or material, then open any temple.',
                all='All temples by region', lede='Every temple and ancient site has its own page, with its history, a drawing and how to visit it.', figs='Mapped by kingdom and era.'),
     'id': dict(src='id/index.html', home='/id/', h1='Candi', title='Candi kuno di Indonesia: peta, garis waktu, dan 122 situs · The Candi Atlas',
                desc='Jelajahi candi Hindu dan Buddha kuno di Indonesia lewat peta interaktif dan garis waktu. Cari menurut kerajaan, dewa, abad, atau bahan, lalu buka halaman tiap candi.',
                all='Semua candi menurut daerah', lede='Setiap candi dan situs punya halaman sendiri, lengkap dengan kisahnya, gambar, dan cara berkunjung.', figs='Peta candi menurut kerajaan dan zamannya.')}
CSS = '''<style>.athead{padding-block:clamp(22px,4vw,40px) 4px}.athead h1{font-size:clamp(34px,5.4vw,54px);letter-spacing:-.015em;line-height:1.05;margin:0 0 8px}.athead p{margin:0;max-width:64ch;font-size:17px;line-height:1.5}.athead p b{color:#a83a2b}:root[data-theme=dark] .athead p b{color:#F3A79C}@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .athead p b{color:#F3A79C}}
html.atlasmode #insta{display:none}.azl{padding-block:10px 56px}.azl>h2{font-size:clamp(26px,4vw,34px);margin:0 0 6px}.azl>p{margin:0 0 24px;max-width:62ch}.azl>p{margin-bottom:16px}.azl .reg{border-top:2px solid var(--line)}.azl .reg:last-child{border-bottom:2px solid var(--line)}.azl summary{display:flex;align-items:center;gap:12px;min-height:56px;padding:8px 2px;cursor:pointer;list-style:none}.azl summary::-webkit-details-marker{display:none}.azl summary::before{content:"+";flex:none;width:30px;height:30px;border:2px solid var(--ink);border-radius:50%;background:#ED6A5A;color:#2b2833;display:grid;place-items:center;font-weight:800;font-size:20px;line-height:1}.azl [open]>summary::before{content:"–"}.azl summary h3{font-size:19px;margin:0;line-height:1.2}.azl summary span{margin-left:auto;color:var(--soft);font-size:14px;white-space:nowrap}.azl .tl{padding-bottom:20px!important}
.azl .tl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}.azl .tl a{display:block;background:var(--card);border:2px solid var(--ink);border-radius:12px;padding:10px 14px;text-decoration:none;color:inherit;font-weight:800;box-shadow:3px 3px 0 var(--ink)}.azl .tl a:hover{background:var(--cream);color:#2b2833}.azl .tl small{display:block;font-weight:600;color:var(--soft);font-size:13px;margin-top:2px}.azl .tl a:hover small{color:#3d3848}</style>'''
# the map of Indonesia behind the hero (pictures made by heromap.py). --p = screen pixels per degree; the point 118 E, 2.5 S sits at --mx, --my
HEROMAP = """<style>.hero .kanhero::after{content:none}.hero{background:#4C8DBE;position:relative;overflow:hidden;--p:calc(100vw/47);--mx:calc(50% - var(--p)*1.7);--my:0px}.hero .wrap{position:relative;z-index:1}
.heromap{position:absolute;left:var(--mx);top:var(--my);width:calc(var(--p)*110);max-width:none;height:calc(var(--p)*70);transform:translate(-52.727%,-39.286%);z-index:0;pointer-events:none}
@media(max-width:1099.9px){.hero .hrow{flex-direction:column;align-items:stretch;padding-bottom:0}.hero .hcard{align-self:flex-start}.hero .kanhero{align-self:flex-end;margin:calc(var(--p)*13) 0 4px;width:clamp(120px,20vw,190px)}.hero .heromap{top:auto;bottom:calc(clamp(120px,20vw,190px)*1.375 + var(--p)*4.6);transform:translate(-52.727%,60.714%)}}
@media(min-width:1100px){.hero{--w:min(100vw,2100px);--c:clamp(460px,36vw,600px);--r:calc((100vw - var(--w))/2 + 20px + var(--c));--p:min(calc((100vw - var(--r) - 16px)/45.5),40px);--mx:calc((100vw + var(--r))/2 - var(--p)*1.7);--my:calc(var(--p)*7 + 136px)}.hero .wrap{max-width:2100px;padding-block:64px}.hero .hcard{flex:none;width:var(--c)}.hero h1{font-size:clamp(40px,3.5vw,56px)}.hero .kanhero{margin-bottom:-60px;margin-right:calc((var(--w) - 100vw)/2);width:clamp(190px,17vw,290px)}}
.hmv i{position:absolute;width:0;height:0;animation:hsail var(--s) linear var(--d) infinite}.hmv b,.hmv u{display:block;text-decoration:none}.hmv svg{display:block;width:100%;overflow:visible}
.hmv .hb b{width:max(16px,calc(var(--p)*1.25));margin:calc(max(16px,var(--p)*1.25)/-2);animation:hturn var(--s) linear var(--d) infinite}.hmv .hb u{animation:hbob 4s ease-in-out infinite alternate;transform-origin:50% 75%}
.hmv .hp{animation-name:hfly;z-index:1}.hmv .hp b{position:absolute;width:max(20px,calc(var(--p)*1.5));left:calc(max(20px,var(--p)*1.5)/-2);top:calc(max(20px,var(--p)*1.5)/-2);transform:rotate(var(--r))}.hmv .hp .sh{filter:brightness(0);opacity:.2;margin:calc(var(--p)*.9) 0 0 calc(var(--p)*.35)}
@keyframes hsail{50%{transform:translate(calc(var(--p)*var(--dx)),calc(var(--p)*var(--dy)))}}@keyframes hfly{to{transform:translate(calc(var(--p)*var(--dx)),calc(var(--p)*var(--dy)))}}
@keyframes hturn{0%,49.6%{transform:scaleX(var(--f))}50.4%,99.2%{transform:scaleX(calc(var(--f)*-1))}100%{transform:scaleX(var(--f))}}@keyframes hbob{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}
.hmv.off *{animation-play-state:paused}@media(prefers-reduced-motion:reduce){.hmv *{animation-play-state:paused!important}}</style>"""
# the boats and aeroplanes rest while the hero is off screen
HMVJS = '<script>if("IntersectionObserver" in window)new IntersectionObserver(e=>document.querySelector(".hmv").classList.toggle("off",!e[0].isIntersecting)).observe(document.querySelector("header.hero"))</script>'
MAPALT = {'en': 'Illustrated map of Indonesia with a little temple for each of the {n} ancient sites in the atlas', 'id': 'Peta bergambar Indonesia dengan candi kecil untuk masing-masing dari {n} situs kuno di atlas ini'}
# sent before anything is drawn
OLDLINKS = '''<script>{const h=location.hash,b=location.pathname.startsWith("/id/")?"/id/":"/",q=location.search;if(/^#(t-.+|explore|list|beyond|sumatra|west-java|central-java|east-java|bali|nusa-tenggara|kalimantan)$/.test(h))location.replace(b+"temples/"+q+h);else if(h.startsWith("#kingdom-"))location.replace(b+"kingdoms/"+q+h);else if(/^#(kingdoms|styles|glossary|trip)$/.test(h))location.replace(b+h.slice(1)+"/"+q)}</script>'''
read = lambda p: open(os.path.join(DIST, p), encoding='utf-8').read()
def write(p, s): open(os.path.join(DIST, p), 'w', encoding='utf-8').write(s)
def sub(s, a, b, n=1):
    r, c = re.subn(a, lambda m: b(m) if callable(b) else b, s, flags=re.S); assert c == n or (n is None and c), (a, c); return r
def figures():
    """the counts in the hero ("122 sites, 7 regions..."), worked out by the atlas script"""
    try: from playwright.sync_api import sync_playwright
    except ImportError: return {}
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.route('**/*', lambda r: r.abort())
        for k, t in T.items(): pg.set_content(read(t['src']), wait_until='domcontentloaded'); out[k] = pg.evaluate("document.getElementById('figs').innerHTML")
        b.close()
    return out
FIG = figures()
MAP = {'__file__': os.path.join(HERE, 'heromap.py')}; exec(open(MAP['__file__'], encoding='utf-8').read(), MAP)   # draws the map behind the hero
def ld(s, keep, url):
    def f(m):
        d = [x for x in json.loads(m[1]) if x['@type'] == keep]; d[0]['url'] = url; return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    return sub(s, r'<script type="application/ld\+json">(.*?)</script>', f)
def atlas(k, s, t):
    az = re.findall(r'<section class="reg" id="[a-z]+">(.*?)</section>', read(('' if k == 'en' else 'id/') + 'temples/index.html'), re.S); assert len(az) == 7
    az = ''.join(re.sub(r'<h2>(.*?)</h2><p>(.*?)</p>', r'<summary><h3>\1</h3><span>\2</span></summary>', '<details class="reg">' + a + '</details>') for a in az)
    s = sub(s, rf'<html lang="{k}">', f'<html lang="{k}" class="atlasmode">')
    s = sub(s, r'<title>(?!\$)[^<]*</title>', f'<title>{t["title"]}</title>')
    s = sub(s, r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["desc"]}">')
    s = sub(s, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t["title"]}">')
    s = sub(s, r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{t["desc"]}">')
    here = BASE + t['home'] + 'temples/'
    s = sub(s, r'(<link rel="canonical" href=")[^"]*', lambda m: m[1] + here)
    s = sub(s, r'(<meta property="og:url" content=")[^"]*', lambda m: m[1] + here)
    s = sub(s, r'(<link rel="alternate" hreflang="(?:en|x-default)" href=")[^"]*', lambda m: m[1] + BASE + '/temples/', 2)
    s = sub(s, r'(<link rel="alternate" hreflang="id" href=")[^"]*', lambda m: m[1] + BASE + '/id/temples/')
    s = ld(s, 'Dataset', here)
    s = sub(s, r'<a href="[^"]*" hreflang="en" lang="en"', '<a href="/temples/" hreflang="en" lang="en"')
    s = sub(s, r'<a href="[^"]*" hreflang="id" lang="id"', '<a href="/id/temples/" hreflang="id" lang="id"')
    s = sub(s, r'(<a class="brand" href=")#east-java', lambda m: m[1] + t['home'])
    # the hero and the sources give way to a short heading; the empty "src" section is the anchor of the social links script
    s = sub(s, r'<header class="hero">.*?</header>', f'{CSS}<header class="athead wrap"><h1>{t["h1"]}</h1><p id="figs">{FIG.get(k, t["figs"])}</p></header>')
    s = sub(s, r'<section class="src".*?</section>', '<section class="src" hidden></section>')
    s = sub(s, r'<footer id="about">', f'<section class="wrap azl" id="all-temples"><h2>{t["all"]}</h2><p>{t["lede"]}</p>{az}</section>\n<footer id="about">')
    return s
def front(k, s, t):
    i = s.index('<section class="wrap" id="explore">'); j = s.index('<footer id="about">'); e = s.index('</footer>', j) + len('</footer>')
    mid = s[i:j]; css = ''.join(re.findall(r'<style>.*?</style>', mid, re.S))
    nav = re.search(r'<nav class="fnav".*?</nav>', mid, re.S)[0]
    nav = re.sub(r'<a href="#([a-z][\w-]*)" data-fn="[a-z]+"', rf'<a href="{t["home"]}temples/#\1"', nav)
    nst = mid[mid.index('<nav class="fnav"'):]; nst = nst[nst.index('<style>'):nst.index('</style>') + 8]; css = css.replace(nst, '')
    social = s[s.index('<!-- The Candi Atlas: Instagram link -->'):]
    menu = re.search(r'\{const mt=\$\("mtog"\).*?\n', s)[0].strip()
    njs = re.search(r'^JS = """(.*?)"""', open(os.path.join(HERE, 'sidenav.py'), encoding='utf-8').read(), re.S | re.M)[1]
    top = s[:i]
    top = sub(top, r'<button type="button" data-go="([a-z]+)"(?: aria-current="true")?>([^<]*)</button>', lambda m: f'<a class="mhome" href="{t["home"]}temples/#{m[1]}">{m[2]}</a>', 2)
    top = sub(top, r'(<a class="mhome" href="[^"]*" id="homenav")', lambda m: m[1] + ' aria-current="true"')
    top = sub(top, r'(<a class="brand" href=")#east-java', lambda m: m[1] + t['home'])
    n = open(os.path.join(DIST, 'img', 'hero-map.svg'), encoding='utf-8').read().count('href="#k"'); assert n > 100
    top = sub(top, r'<header class="hero">', f'{HEROMAP}<header class="hero"><picture><source media="(max-width:1699.9px)" srcset="/img/hero-map-s.svg"><img class="heromap" src="/img/hero-map.svg" alt="{MAPALT[k].format(n=n)}" width="4400" height="2800"></picture>' + MAP['moving']())
    if k in FIG: top = sub(top, r'(<p id="figs">).*?</p>', lambda m: m[1] + FIG[k] + '</p>')
    top = sub(top, r'(<meta charset="?utf-8"?>)', lambda m: m[1] + OLDLINKS)
    top = ld(top, 'WebSite', BASE + '/')
    # sidenav.py copies the side menu from here to the other pages: nav, then its style
    njs = njs.replace('</script>', ';{const fn=document.getElementById("fnav"),u=()=>fn.classList.toggle("hide",scrollY<document.querySelector("header.hero").offsetHeight*.6);addEventListener("scroll",u,{passive:true});addEventListener("resize",u);fn.style.transition="none";u();fn.offsetWidth;fn.style.transition=""}</script>')
    return top + HMVJS + css + '\n' + s[j:e] + '\n' + nav + '\n' + nst + njs + f'\n<script>{{const $=i=>document.getElementById(i);{menu}}}</script>\n' + social
for k, t in T.items():
    s = read(t['src']); a, f = atlas(k, s, t), front(k, s, t)
    write(('' if k == 'en' else 'id/') + 'temples/index.html', a); write(t['src'], f)
    print(f'{k}: front page {len(f)//1000} kB, Temples page {len(a)//1000} kB')
