"""Clickable relief stories: site/reliefs/<slug>/ (EN) and site/id/relief/<idslug>/ (ID). Data in reliefs_data.py, photos in relief_img/."""
import os, re, json, html, datetime, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_bsrc = open(os.path.join(HERE, 'blog.py'), encoding='utf-8').read().split('\nmake_images()\nfor k, pre')[0]
G = {'__file__': os.path.join(HERE, 'blog.py')}
exec(_bsrc, G)
head, CSS0, U, esc, BASE, DIST = G['head'], G['CSS'], G['U'], G['esc'], G['BASE'], G['DIST']
sys.path.insert(0, HERE)
import importlib, reliefs_data; importlib.reload(reliefs_data)
STORIES, CR, COMMON = reliefs_data.STORIES, reliefs_data.CREDIT, reliefs_data.COMMON
for _S in STORIES:
    for _k in ('en', 'id'): _S[_k] = {**COMMON[_k], **_S[_k]}
from PIL import Image

HOME = {'en': '/reliefs/', 'id': '/id/relief/'}
path = lambda S, k: HOME[k] + (S['slug'] if k == 'en' else S['idslug']) + '/'
TAG = {'en': 'Stories in stone', 'id': 'Kisah di batu'}
tpath = lambda S, k: ('' if k == 'en' else '/id') + f"/temples/{S['temple']}/"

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
.pw.tall{max-width:560px;margin:0 auto}.pw.small{max-width:800px;margin:0 auto}
.swipe{display:none;font-size:13px;font-weight:700;margin:6px 0 0;opacity:.75}
@media (max-width:620px){.pw.wide{overflow-x:auto;-webkit-overflow-scrolling:touch;border-radius:12px}.pw.wide .pic{min-width:660px}.swipe{display:block}}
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

def images(S):
    src = os.path.join(HERE, 'relief_img'); outd = os.path.join(DIST, 'reliefs', 'img'); os.makedirs(outd, exist_ok=True)
    for p in S['panels']:
        f = os.path.join(src, p['file'] + '.jpg'); img = Image.open(f).convert('RGB'); p['size'] = img.size
        p['big'] = 800 if img.width <= 1200 else 1600  # small photos are never enlarged
        for w in ((800,) if p['big'] == 800 else (1600, 800)):
            o = os.path.join(outd, f"{p['file']}-{w}.webp")
            if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f):
                (img if img.width <= w else img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)).save(o, 'WEBP', quality=78, method=6)
    f = os.path.join(src, S['panels'][S.get('share', 0)]['file'] + '.jpg'); o = os.path.join(outd, S['slug'] + '-share.jpg')
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f):
        img = Image.open(f).convert('RGB'); W, H = img.size; cw = min(W, round(H * 1200 / 630)); ch = min(H, round(W * 630 / 1200))  # wide panels: crop the sides, never add black
        top = round((H - ch) * S.get('sharey', .5)); left = round((W - cw) * S.get('sharex', .5)); img.crop((left, top, left + cw, top + ch)).resize((1200, 630), Image.LANCZOS).save(o, 'JPEG', quality=86, optimize=True, progressive=True)

def page(S, k):
    t = S[k]; ok = 'id' if k == 'en' else 'en'; here = path(S, k); url = BASE + here; n = len(S['panels'])
    def credit(p):
        c = p.get('credit') or {**CR, 'url': S.get('credit_url', CR['url'])}
        return f'{t["photos"]}: <a href="{c["url"]}" rel="noopener" target="_blank">{c["name"]}, {c["site"]}</a> · <a href="{c["licurl"]}" rel="license noopener" target="_blank">{c["lic"]}</a>'
    scenes = ''
    for i, p in enumerate(S['panels'], 1):
        a = p[k]; w, h = p['size']; big = p['big']; W1 = min(w, 800) if big == 800 else 1600; h1 = round(h * W1 / w); tall = h > w
        sset = '' if big == 800 else f'srcset="/reliefs/img/{p["file"]}-800.webp 800w, /reliefs/img/{p["file"]}-1600.webp 1600w" sizes="(max-width:1080px) 100vw, 1000px" '
        btns = ''.join(f'<button type="button" class="hs" style="left:{s["x"]}%;top:{s["y"]}%" aria-pressed="false" data-j="{j}" aria-label="{j}. {esc(s[k][0])}">{j}</button>'
                       for j, s in enumerate(p['spots'], 1))
        notes = ''.join(f'<li id="n{i}-{j}"><b>{esc(s[k][0])}.</b> {esc(s[k][1])}</li>' for j, s in enumerate(p['spots'], 1))
        alt = f'{a["t"]}: ' + (f'relief, {S["tname"]}' if k == 'en' else f'relief {S["tname"]}')
        scenes += f'''<section class="scene{' cur' if i == 1 else ''}" id="scene-{i}" data-i="{i}" aria-labelledby="h{i}">
  <h2 id="h{i}"><span class="num">{t['scene']} {i} {t['of']} {n}</span>{esc(a['t'])}</h2>
  <p class="story">{esc(a['s'])}</p>
  <div class="pw{' wide' if w / h > 2.2 else ' tall' if tall else ' small' if big == 800 else ''}"><figure class="pic"><img src="/reliefs/img/{p['file']}-{big}.webp" {sset}width="{W1}" height="{h1}" alt="{esc(alt)}" {'fetchpriority="high"' if i == 1 else 'loading="lazy"'} decoding="async">{btns}</figure></div>{f'<p class="swipe">{t["swipe"]}</p>' if w / h > 2.2 else ''}
  <p class="credit">{credit(p)}</p>
  <div class="tip" aria-live="polite"><span class="hint">{t['how']} (1–{len(p['spots'])}).</span></div>
  <details class="notes"><summary>{t['all']}</summary><ol>{notes}</ol></details>
  <aside class="ks"><b>{t['kicker']}</b>{esc(a['k'])}</aside>
</section>'''
    dots = ''.join(f'<button type="button" data-go="{i}" aria-label="{t["scene"]} {i}">{i}</button>' for i in range(1, n + 1))
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(nm)}</a></li>' for nm, u in S['sources'])
    og = f'/reliefs/img/{S["slug"]}-share.jpg'
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t['title'], "description": t['dek'], "inLanguage": k, "url": url,
          "mainEntityOfPage": url, "datePublished": S.get("date", "2026-12-26"), "license": "https://creativecommons.org/licenses/by-nc/4.0/",
          "author": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'},
          "publisher": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'},
          "about": [{"@type": "LandmarksOrHistoricalBuildings", "name": S['tname'], "url": BASE + tpath(S, k)}],
          "image": [{"@type": "ImageObject", "contentUrl": f"{BASE}/reliefs/img/{p['file']}-{p['big']}.webp", "name": p[k]['t'], "creator": {"@type": p['credit'].get('type', 'Organization') if p.get('credit') else "Person", "name": p.get('credit', CR)['name']},
                     "creditText": f"{p.get('credit', CR)['name']}, {p.get('credit', CR)['site']}", "license": p.get('credit', CR)['licurl'], "acquireLicensePage": p.get('credit', {}).get('url') or S.get('credit_url', CR['url'])} for p in S['panels']]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "The Candi Atlas", "item": BASE + U[k]['home']},
        {"@type": "ListItem", "position": 2, "name": TAG[k], "item": BASE + HOME[k]},
        {"@type": "ListItem", "position": 3, "name": t['title'], "item": url}]}
    T = json.dumps({'prev': t['prev'], 'next': t['next']}, ensure_ascii=False)
    return head(k, t['seo'], t['dek'], here, path(S, ok), og, f'<script type="application/ld+json">{json.dumps(crumb, ensure_ascii=False)}</script>\n', ogt=t['title']).replace('<body>', '<body><script>document.documentElement.classList.add("js")</script>', 1) + f'''
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><p class="crumb"><a href="{U[k]['home']}">The Candi Atlas</a> › <a href="{HOME[k]}">{TAG[k]}</a> › <a href="{tpath(S, k)}">{esc(S['tname'])}</a></p>
  <span class="tpill" style="background:{S.get('tag', '#C9B6D9')}">{TAG[k]}</span>
  <h1 style="margin-top:12px">{esc(t['title'])}</h1><p class="dek">{esc(t['dek'])}</p></div>
  <div class="kan"><img src="/kancil/{S['kancil']}.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap"><div class="rel">
  <section class="box">{t['intro']}</section>
  <div class="stepper nojs-hide"><button type="button" class="btn" id="prev">{t['prev']}</button><div class="dots">{dots}</div><button type="button" class="btn" id="next">{t['next']}</button></div>
  {scenes}
  <section class="box"><h2>{t['end_h']}</h2>{t['end']}<div class="links">{''.join(f'<a href="{u}">{esc(l)}</a>' for l, u in t['links'])}</div></section>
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
const fromHash=()=>{const m=location.hash.match(/^#scene-(\d+)$/);return m?+m[1]:0};addEventListener("hashchange",()=>{const i=fromHash();if(i&&i!==cur)show(i,1)});show(fromHash()||1,0)})()'''

IX = {'en': dict(seo='Stories in Stone: Interactive Temple Reliefs of Indonesia', title='Stories in stone',
              dek='Tap the reliefs of Indonesia’s ancient temples and follow the stories carved on their walls, scene by scene.',
              intro='<p>The walls of many candi are covered in stories: epics, fables and tales of sailors and kings. Pick one below, tap the numbers on each photo to meet the characters, and follow the story from scene to scene.</p>',
              scenes='scenes', read='Start the story →'),
      'id': dict(seo='Kisah di Batu: Relief Candi Indonesia yang Interaktif', title='Kisah di batu',
              dek='Sentuh relief candi-candi kuno Indonesia dan ikuti cerita yang terpahat di dindingnya, adegan demi adegan.',
              intro='<p>Dinding banyak candi dipenuhi cerita: wiracarita, fabel, dan kisah para pelaut serta raja. Pilih salah satu di bawah ini, sentuh angka pada setiap foto untuk mengenal tokoh-tokohnya, lalu ikuti ceritanya dari adegan ke adegan.</p>',
              scenes='adegan', read='Mulai ceritanya →')}
IXCSS = r'''
.stories{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:20px;margin:0 0 30px}
.sc{background:var(--card);border:2px solid #2b2833;border-radius:14px;box-shadow:4px 4px 0 #2b2833;overflow:hidden;display:flex;flex-direction:column}
.sc img{display:block;width:100%;height:190px;object-fit:cover;border-bottom:2px solid #2b2833}
.sc .b{padding:16px 18px 18px;display:flex;flex-direction:column;gap:8px;flex:1}.sc h2{margin:0;font-size:21px;line-height:1.2}.sc h2 a{color:inherit;text-decoration:none}
.sc p{margin:0;font-size:15px;line-height:1.5}.sc .m{font-size:13px;font-weight:700;opacity:.7}.sc .go{margin-top:auto;font-weight:800;color:#2b2833}
'''

def index(k):
    t = IX[k]; ok = 'id' if k == 'en' else 'en'; here = HOME[k]
    cards = ''.join(f'''<article class="sc"><img src="/reliefs/img/{S['panels'][S.get('share', 0)]['file']}-800.webp" alt="" width="800" height="450" loading="lazy">
<div class="b"><span class="m">{esc(S['tname'])} · {len(S['panels'])} {t['scenes']}</span><h2><a href="{path(S, k)}">{esc(S[k]['title'])}</a></h2><p>{esc(S[k]['dek'])}</p><a class="go" href="{path(S, k)}">{t['read']}</a></div></article>''' for S in STORIES)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": t['title'], "description": t['dek'], "inLanguage": k, "url": BASE + here,
          "hasPart": [{"@type": "Article", "headline": S[k]['title'], "url": BASE + path(S, k)} for S in STORIES]}
    G['CSS'] = CSS + IXCSS
    out = head(k, t['seo'], t['dek'], here, HOME[ok], f'/reliefs/img/{STORIES[0]["slug"]}-share.jpg') + f'''
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><p class="crumb"><a href="{U[k]['home']}">The Candi Atlas</a></p>
  <h1 style="margin-top:12px">{t['title']}</h1><p class="dek">{esc(t['dek'])}</p></div>
  <div class="kan"><img src="/kancil/point.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap"><div class="rel"><section class="box">{t['intro']}</section><div class="stories">{cards}</div></div></main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<footer class="wrap">{U[k]['foot']}</footer>
</body>
</html>
'''
    G['CSS'] = CSS
    return out

for S in STORIES:
    images(S)
    for k in ('en', 'id'):
        d = os.path.join(DIST, path(S, k).strip('/')); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(S, k))
for k in ('en', 'id'):
    d = os.path.join(DIST, HOME[k].strip('/')); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(index(k))
sm = os.path.join(DIST, 'sitemap.xml')
if os.path.exists(sm):
    s = open(sm, encoding='utf-8').read(); s = re.sub(r'<url><loc>[^<]*/reliefs?/[^<]*</loc>.*?</url>\n', '', s)
    add = ''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>\n' for k in ('en', 'id') for u, d in [(HOME[k], max(S.get('date', '2026-12-26') for S in STORIES))] + [(path(S, k), S.get('date', '2026-12-26')) for S in STORIES])
    open(sm, 'w', encoding='utf-8').write(s.replace('</urlset>', add + '</urlset>'))
print(f'reliefs: {len(STORIES)} stories x 2 languages written, plus the index')
