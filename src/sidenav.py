#!/usr/bin/env python3
"""Put the floating section menu (the side menu of the atlas) on the Downloads and About pages, EN and ID.
It is copied from the built atlas page, so labels and icons stay the same. Links to atlas sections go to the atlas page.
Safe to run again: it replaces its own earlier copy. build.py and downloads.py call it."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
A, Z = '<!-- sidenav -->', '<!-- /sidenav -->'
JS = """<script>{const fn=document.getElementById("fnav"),bt=document.getElementById("fnbtn"),
set=o=>{fn.classList.toggle("open",o);bt.setAttribute("aria-expanded",o)};bt.onclick=()=>set(!fn.classList.contains("open"));
fn.addEventListener("click",e=>{const a=e.target.closest("[data-fn=top]");if(a){e.preventDefault();set(false);scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"})}});
document.addEventListener("click",e=>{if(!e.target.closest("#fnav"))set(false)});
addEventListener("keydown",e=>{if(e.key==="Escape"&&fn.classList.contains("open")){set(false);bt.focus()}});
fn.querySelectorAll("a[href]").forEach(a=>{if(a.getAttribute("href")===location.pathname){a.classList.add("on");a.setAttribute("aria-current","page")}})}</script>"""

def block(lang):
    s = open(os.path.join(DIST, 'index.html' if lang == 'en' else 'id/index.html'), encoding='utf-8').read()
    i = s.index('<nav class="fnav"'); j = s.index('</style>', i) + len('</style>')
    b = s[i:j]; home = '/' if lang == 'en' else '/id/'
    b = re.sub(r'<a href="#([a-z][\w-]*)" data-fn="[a-z]+"', rf'<a href="{home}#\1"', b)   # atlas sections
    return f'{A}{b}{JS}{Z}'

def add(path, lang):
    f = os.path.join(DIST, path)
    if not os.path.exists(f): return
    s = open(f, encoding='utf-8').read()
    s = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
    assert s.count('</body>') == 1, f
    open(f, 'w', encoding='utf-8').write(s.replace('</body>', block(lang) + '</body>'))

PAGES = [('downloads/paper-models/index.html', 'en'), ('id/downloads/model-kertas/index.html', 'id'), ('palaces/majapahit/index.html', 'en'), ('id/istana/majapahit/index.html', 'id'), ('3d/index.html', 'en'), ('id/3d/index.html', 'id'), ('3d/muaro-jambi/index.html', 'en'), ('id/3d/muaro-jambi/index.html', 'id'), ('3d/majapahit-neighbourhood/index.html', 'en'), ('id/3d/permukiman-majapahit/index.html', 'id'), ('downloads/index.html', 'en'), ('id/downloads/index.html', 'id'), ('about/index.html', 'en'), ('id/about/index.html', 'id')]
for pre, k in (('', 'en'), ('id/', 'id')):
    d = os.path.join(DIST, pre + 'blog')
    if os.path.isdir(d):
        PAGES.append((pre + 'blog/index.html', k))
        PAGES += [(f'{pre}blog/{n}/index.html', k) for n in sorted(os.listdir(d)) if os.path.exists(os.path.join(d, n, 'index.html'))]
for pre, k in (('', 'en'), ('id/', 'id')):
    d = os.path.join(DIST, pre + 'temples')
    if os.path.isdir(d):
        PAGES.append((pre + 'temples/index.html', k))
        PAGES += [(f'{pre}temples/{n}/index.html', k) for n in sorted(os.listdir(d)) if os.path.exists(os.path.join(d, n, 'index.html'))]
for pre, k in (('', 'en'), ('id/', 'id')):
    d = os.path.join(DIST, pre + ('reliefs' if k == 'en' else 'relief'))
    if os.path.isdir(d):
        PAGES.append((d[len(DIST) + 1:] + '/index.html', k))
        PAGES += [(f"{d[len(DIST) + 1:]}/{n}/index.html", k) for n in sorted(os.listdir(d)) if os.path.exists(os.path.join(d, n, 'index.html'))]
for p, k in PAGES:
    add(p, k)
print(f'side menu added to {len(PAGES)} pages')
