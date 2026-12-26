"""Clickable relief stories: site/reliefs/<slug>/ (EN) and site/id/relief/<idslug>/ (ID). Data in reliefs_data.py, photos in relief_img/."""
import os, re, json, html, datetime, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_bsrc = open(os.path.join(HERE, 'blog.py'), encoding='utf-8').read().split('\nmake_images()\nfor k, pre')[0]
G = {'__file__': os.path.join(HERE, 'blog.py')}
exec(_bsrc, G)
head, CSS0, U, esc, BASE, DIST = G['head'], G['CSS'], G['U'], G['esc'], G['BASE'], G['DIST']
sys.path.insert(0, HERE)
import importlib, reliefs_data; importlib.reload(reliefs_data)
S, CR = reliefs_data.STORY, reliefs_data.CREDIT
from PIL import Image

PATH = {'en': f"/reliefs/{S['slug']}/", 'id': f"/id/relief/{S['idslug']}/"}
TAG = {'en': 'Stories in stone', 'id': 'Kisah di batu'}
TEMPLE = {'en': '/temples/prambanan/', 'id': '/id/temples/prambanan/'}
RORO = {'en': '/blog/roro-jonggrang-prambanan/', 'id': '/id/blog/legenda-roro-jonggrang-prambanan/'}

CSS = CSS0.replace('.art{max-width:760px;margin:0 auto}', '.art{max-width:760px;margin:0 auto}.rel{max-width:1040px;margin:0 auto}') + r'''
.rel .box p{font-size:17px;line-height:1.6;margin:0 0 12px}.rel .box p:last-child{margin-bottom:0}
.stepper{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:0 0 14px}
.stepper .btn{background:#F4F1BB;min-height:44px;padding:8px 16px}.stepper .btn[disabled]{opacity:.4;cursor:default}
.dots{display:flex;gap:8px}.dots button{width:34px;height:34px;border-radius:50%;border:2px solid #2b2833;background:#fbfbf5;font:inherit;font-weight:800;cursor:pointer}
.dots button[aria-current="step"]{background:#ED6A5A;box-shadow:2px 2px 0 #2b2833}
.scene{background:var(--card);border:2px solid #2b2833;border-radius:14px;box-shadow:4px 4px 0 #2b2833;padding:20px 22px;margin-bottom:24px}
.scene h2{margin:0 0 6px}.scene .num{display:block;font-size:13px;letter-spacing:.1em;text-transform:uppercase;font-weight:800;opacity:.7}
.scene .story{font-size:17px;line-height:1.6;margin:0 0 16px}
.pic{position:relative;margin:0}.pic img{display:block;width:100%;height:auto;border:2px solid #2b2833;border-radius:12px;background:#3a3a3a}
.hs{position:absolute;transform:translate(-50%,-50%);width:40px;height:40px;border-radius:50%;border:2px solid #2b2833;background:#ED6A5A;color:#2b2833;font:inherit;font-weight:800;font-size:17px;box-shadow:2px 2px 0 #2b2833;cursor:pointer;padding:0;transition:transform .15s}
.hs::after{content:"";position:absolute;inset:-6px;border-radius:50%;border:3px solid #ED6A5A;opacity:0;animation:ping 2.4s ease-out infinite}
.hs:hover,.hs:focus-visible{transform:translate(-50%,-50%) scale(1.12)}.hs[aria-pressed="true"]{background:#F4F1BB}.hs[aria-pressed="true"]::after{animation:none}
@keyframes ping{0%{opacity:.9;transform:scale(.8)}70%,100%{opacity:0;transform:scale(1.5)}}
@media (prefers-reduced-motion:reduce){.hs::after{animation:none}}
@media (max-width:620px){.dots{order:-1;width:100%;justify-content:center}.stepper .btn{flex:1;font-size:15px;padding:8px 10px}.hs{width:30px;height:30px;font-size:14px}.scene{padding:16px 14px}}
.credit{font-size:12px;margin:8px 0 0;color:#4a4552}.credit a{color:inherit}
.tip{margin:14px 0 0;padding:14px 16px;border:2px dashed #2b2833;border-radius:12px;background:#fbfbf5;min-height:58px;font-size:16px;line-height:1.5}
.tip b{display:block}.tip .hint{opacity:.75}
.notes{margin:14px 0 0}.notes summary{cursor:pointer;font-weight:800}.notes ol{margin:10px 0 0;padding-left:22px}.notes li{margin:0 0 8px;line-height:1.5}.notes li.on{background:#F4F1BB;border-radius:6px}
.rel .ks{display:block;margin:18px 0 0;padding:16px 18px 16px 76px;background:#F4F1BB;color:#2b2833;border:2px solid #2b2833;border-radius:14px;box-shadow:3px 3px 0 #2b2833;font-size:16px;line-height:1.55;position:relative;min-height:84px}
.rel .ks::before{content:"";position:absolute;left:10px;top:12px;width:58px;height:58px;background:url(/kancil/wow.webp) center/contain no-repeat}
.rel .ks b{display:block;font-size:13px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:2px}
.js .scene{display:none}.js .scene.cur{display:block}.nojs-hide{display:none}.js .nojs-hide{display:flex}
.links{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.links a{font-weight:800;color:#2b2833;border:2px solid #2b2833;border-radius:999px;padding:8px 16px;background:#9BC1BC;text-decoration:none;box-shadow:2px 2px 0 #2b2833}
'''

G['CSS'] = CSS  # head() reads CSS from the blog's namespace

def images():
    src = os.path.join(HERE, 'relief_img'); outd = os.path.join(DIST, 'reliefs', 'img'); os.makedirs(outd, exist_ok=True)
    for p in S['panels']:
        f = os.path.join(src, p['file'] + '.jpg'); img = Image.open(f).convert('RGB'); p['size'] = img.size
        for w in (1600, 800):
            o = os.path.join(outd, f"{p['file']}-{w}.webp")
            if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f):
                img.resize((w, round(img.height * w / img.width)), Image.LANCZOS).save(o, 'WEBP', quality=78, method=6)
    f = os.path.join(src, S['panels'][2]['file'] + '.jpg'); o = os.path.join(outd, S['slug'] + '-share.jpg')
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f):
        img = Image.open(f).convert('RGB'); W, H = img.size; ch = round(W * 630 / 1200)
        img.crop((0, max(0, (H - ch) // 2), W, max(0, (H - ch) // 2) + ch)).resize((1200, 630), Image.LANCZOS).save(o, 'JPEG', quality=86, optimize=True, progressive=True)

def page(k):
    t = S[k]; ok = 'id' if k == 'en' else 'en'; here = PATH[k]; url = BASE + here; n = len(S['panels'])
    cred = f'{t["photos"]}: <a href="{CR["url"]}" rel="noopener" target="_blank">{CR["name"]}, {CR["site"]}</a> · <a href="{CR["licurl"]}" rel="license noopener" target="_blank">{CR["lic"]}</a>'
    scenes = ''
    for i, p in enumerate(S['panels'], 1):
        a = p[k]; w, h = p['size']; h1 = round(h * 1600 / w)
        btns = ''.join(f'<button type="button" class="hs" style="left:{s["x"]}%;top:{s["y"]}%" aria-pressed="false" data-j="{j}" aria-label="{j}. {esc(s[k][0])}">{j}</button>'
                       for j, s in enumerate(p['spots'], 1))
        notes = ''.join(f'<li id="n{i}-{j}"><b>{esc(s[k][0])}.</b> {esc(s[k][1])}</li>' for j, s in enumerate(p['spots'], 1))
        alt = f'{a["t"]}: ' + ('Ramayana relief, Shiva temple, Prambanan' if k == 'en' else 'relief Ramayana, Candi Siwa, Prambanan')
        scenes += f'''<section class="scene{' cur' if i == 1 else ''}" id="scene-{i}" data-i="{i}" aria-labelledby="h{i}">
  <h2 id="h{i}"><span class="num">{t['scene']} {i} {t['of']} {n}</span>{esc(a['t'])}</h2>
  <p class="story">{esc(a['s'])}</p>
  <figure class="pic"><img src="/reliefs/img/{p['file']}-1600.webp" srcset="/reliefs/img/{p['file']}-800.webp 800w, /reliefs/img/{p['file']}-1600.webp 1600w" sizes="(max-width:1080px) 100vw, 1000px" width="1600" height="{h1}" alt="{esc(alt)}" {'fetchpriority="high"' if i == 1 else 'loading="lazy"'} decoding="async">{btns}</figure>
  <p class="credit">{cred}</p>
  <div class="tip" aria-live="polite"><span class="hint">{t['how']} (1–{len(p['spots'])}).</span></div>
  <details class="notes"><summary>{t['all']}</summary><ol>{notes}</ol></details>
  <aside class="ks"><b>{t['kicker']}</b>{esc(a['k'])}</aside>
</section>'''
    dots = ''.join(f'<button type="button" data-go="{i}" aria-label="{t["scene"]} {i}">{i}</button>' for i in range(1, n + 1))
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(nm)}</a></li>' for nm, u in S['sources'])
    og = f'/reliefs/img/{S["slug"]}-share.jpg'
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t['title'], "description": t['dek'], "inLanguage": k, "url": url,
          "mainEntityOfPage": url, "datePublished": "2026-12-26", "license": "https://creativecommons.org/licenses/by-nc/4.0/",
          "author": {"@type": "Person", "name": "Alexia Brelière-Sulistyono", "url": BASE + ('/about/' if k == 'en' else '/id/about/')},
          "publisher": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'},
          "about": [{"@type": "LandmarksOrHistoricalBuildings", "name": "Prambanan", "url": BASE + TEMPLE[k]}, {"@type": "CreativeWork", "name": "Ramayana"}],
          "image": [{"@type": "ImageObject", "contentUrl": f"{BASE}/reliefs/img/{p['file']}-1600.webp", "name": p[k]['t'], "creator": {"@type": "Person", "name": CR['name']},
                     "creditText": f"{CR['name']}, {CR['site']}", "license": CR['licurl'], "acquireLicensePage": CR['url']} for p in S['panels']]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "The Candi Atlas", "item": BASE + U[k]['home']},
        {"@type": "ListItem", "position": 2, "name": "Prambanan", "item": BASE + TEMPLE[k]},
        {"@type": "ListItem", "position": 3, "name": t['title'], "item": url}]}
    T = json.dumps({'prev': t['prev'], 'next': t['next']}, ensure_ascii=False)
    return head(k, t['seo'], t['dek'], here, PATH[ok], og, f'<script type="application/ld+json">{json.dumps(crumb, ensure_ascii=False)}</script>\n', ogt=t['title']).replace('<body>', '<body><script>document.documentElement.classList.add("js")</script>', 1) + f'''
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><p class="crumb"><a href="{U[k]['home']}">The Candi Atlas</a> › <a href="{TEMPLE[k]}">Prambanan</a></p>
  <span class="tpill" style="background:#C9B6D9">{TAG[k]}</span>
  <h1 style="margin-top:12px">{esc(t['title'])}</h1><p class="dek">{esc(t['dek'])}</p></div>
  <div class="kan"><img src="/kancil/{S['kancil']}.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap"><div class="rel">
  <section class="box">{t['intro']}</section>
  <div class="stepper nojs-hide"><button type="button" class="btn" id="prev">{t['prev']}</button><div class="dots">{dots}</div><button type="button" class="btn" id="next">{t['next']}</button></div>
  {scenes}
  <section class="box"><h2>{t['end_h']}</h2>{t['end']}<div class="links"><a href="{TEMPLE[k]}">{t['visit']}</a><a href="{RORO[k]}">{t['roro']}</a></div></section>
  <section class="box src"><h2>{t['sources']}</h2><ol>{srcs}</ol><p class="credit">{t['lic_note']}</p></section>
</div></main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>{JS}</script>
<footer class="wrap">{U[k]['foot']}</footer>
</body>
</html>
'''

JS = r'''(()=>{const sc=[...document.querySelectorAll(".scene")],N=sc.length,dots=[...document.querySelectorAll(".dots button")],pv=document.getElementById("prev"),nx=document.getElementById("next");let cur=1;
function show(i,scroll){cur=Math.min(N,Math.max(1,i));sc.forEach(s=>s.classList.toggle("cur",+s.dataset.i===cur));dots.forEach((d,j)=>j+1===cur?d.setAttribute("aria-current","step"):d.removeAttribute("aria-current"));
pv.disabled=cur===1;nx.disabled=cur===N;history.replaceState(null,"","#scene-"+cur);if(scroll)pv.parentElement.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth",block:"start"})}
pv.onclick=()=>show(cur-1,1);nx.onclick=()=>show(cur+1,1);dots.forEach(d=>d.onclick=()=>show(+d.dataset.go,1));
sc.forEach(s=>{const tip=s.querySelector(".tip"),bs=[...s.querySelectorAll(".hs")],li=[...s.querySelectorAll(".notes li")];
bs.forEach(b=>b.onclick=()=>{const j=+b.dataset.j,l=li[j-1];bs.forEach(x=>x.setAttribute("aria-pressed",x===b));li.forEach(x=>x.classList.toggle("on",x===l));
tip.replaceChildren();const n=l.querySelector("b").cloneNode(true),t=document.createElement("span");n.textContent=n.textContent.replace(/\.$/,"");t.textContent=l.textContent.slice(l.querySelector("b").textContent.length).trim();tip.append(n,t)})});
document.addEventListener("keydown",e=>{if(e.target.closest("input,textarea,select,summary"))return;if(e.key==="ArrowRight")show(cur+1,0);if(e.key==="ArrowLeft")show(cur-1,0)});
const m=location.hash.match(/^#scene-(\d+)$/);show(m?+m[1]:1,0)})()'''

images()
for k in ('en', 'id'):
    d = os.path.join(DIST, PATH[k].strip('/')); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(k))
sm = os.path.join(DIST, 'sitemap.xml')
if os.path.exists(sm):
    s = open(sm, encoding='utf-8').read(); s = re.sub(r'<url><loc>[^<]*/reliefs?/[^<]*</loc>.*?</url>\n', '', s)
    add = ''.join(f'<url><loc>{BASE}{PATH[k]}</loc><lastmod>2026-12-26</lastmod></url>\n' for k in ('en', 'id'))
    open(sm, 'w', encoding='utf-8').write(s.replace('</urlset>', add + '</urlset>'))
print('reliefs: 1 story x 2 languages written')
