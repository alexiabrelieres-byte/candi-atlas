"""The Majapahit palace in 3D: site/palaces/majapahit/ (EN) and site/id/istana/majapahit/ (ID). Scene code in palace_scene.js."""
import os, re, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
_bsrc = open(os.path.join(HERE, 'blog.py'), encoding='utf-8').read().split('\nmake_images()\nfor k, pre')[0]
G = {'__file__': os.path.join(HERE, 'blog.py')}
exec(_bsrc, G)
head, CSS0, U, esc, BASE, DIST = G['head'], G['CSS'], G['U'], G['esc'], G['BASE'], G['DIST']
PATH = {'en': '/palaces/majapahit/', 'id': '/id/istana/majapahit/'}
TR = {'en': '/temples/', 'id': '/id/temples/'}

exec(open(os.path.join(HERE, 'recon_majapahit.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'recon_more.py'), encoding='utf-8').read())
COMMON = {
 'en': dict(how='Drag to turn · pinch or scroll to zoom · tap a number', roof='Take off the roofs', wall='Hide the walls', reset='Reset view',
  prev='← Previous', next='Next →', start='Tap a number on the model, or press Next.', evid='How we know',
  nogl='Your browser can’t show the 3D model. You can still read about every part below.', note_h='How much of this is real?',
  parts='All the parts', sources='Sources and further reading', more='See the real places', tag='3D reconstruction',
  lic='Model, text and design: The Candi Atlas, CC BY-NC 4.0.',
  scan_h='The real buildings, scanned in 3D', scan_p='These are 3D scans of buildings that still stand, made from photos by other people and shown in Sketchfab’s viewer. Each one loads only when you tap it, because the files are big.',
  scan_b='Show the 3D scan', scan_by='Scan by', scan_on='on Sketchfab',
  life='<p>The people, animals, plants and carved ornaments are there to show the size of things and a little of daily life. Their exact look is our guess, based on temple reliefs and statues of the time.</p>'),
 'id': dict(how='Geser untuk memutar · cubit atau gulir untuk memperbesar · sentuh angka', roof='Lepas atapnya', wall='Sembunyikan tembok', reset='Kembali ke awal',
  prev='← Sebelumnya', next='Berikutnya →', start='Sentuh angka pada model, atau tekan Berikutnya.', evid='Dari mana kita tahu',
  nogl='Peramban kamu tidak bisa menampilkan model 3D. Kamu tetap bisa membaca keterangan setiap bagiannya di bawah ini.', note_h='Seberapa banyak yang benar-benar diketahui?',
  parts='Semua bagiannya', sources='Sumber dan bacaan lanjutan', more='Lihat tempat aslinya', tag='Rekonstruksi 3D',
  lic='Model, teks, dan desain: The Candi Atlas, CC BY-NC 4.0.',
  scan_h='Bangunan aslinya, dipindai dalam 3D', scan_p='Ini pindaian 3D dari bangunan yang masih berdiri, dibuat dari foto oleh orang lain dan ditampilkan dengan penampil Sketchfab. Setiap pindaian baru dimuat kalau kamu menyentuhnya, karena ukuran filenya besar.',
  scan_b='Tampilkan pindaian 3D', scan_by='Pindaian oleh', scan_on='di Sketchfab',
  life='<p>Orang, hewan, tanaman, dan ukiran hiasan sengaja ditambahkan supaya kamu bisa membayangkan ukurannya dan sedikit suasana sehari-hari. Rupa persisnya adalah perkiraan kami, berdasarkan relief candi dan arca dari masa itu.</p>')}
MODELS = [
 dict(key='majapahit-palace', path={'en': '/palaces/majapahit/', 'id': '/id/istana/majapahit/'}, scene='scene_majapahit_palace.js', spots=PAL_SPOTS, txt=PAL_TXT, src=PAL_SOURCES,
      kingdom='Majapahit', era={'en': '14th century · East Java', 'id': 'Abad ke-14 · Jawa Timur'}, kancil='curious'),
 dict(key='muaro-jambi', path={'en': '/3d/muaro-jambi/', 'id': '/id/3d/muaro-jambi/'}, scene='scene_muarojambi.js', spots=MJ_SPOTS, txt=MJ_TXT, src=MJ_SOURCES,
      kingdom='Melayu · Sriwijaya', era={'en': 'Mainly 9th–14th century · Jambi, Sumatra', 'id': 'Terutama abad ke-9–14 · Jambi, Sumatra'}, kancil='visit'),
 dict(key='majapahit-neighbourhood', path={'en': '/3d/majapahit-neighbourhood/', 'id': '/id/3d/permukiman-majapahit/'}, scene='scene_trowulan.js', spots=TW_SPOTS, txt=TW_TXT, src=TW_SOURCES,
      kingdom='Majapahit', era={'en': '14th century · Trowulan', 'id': 'Abad ke-14 · Trowulan'}, kancil='hello'),
]
HUB = {'en': '/3d/', 'id': '/id/3d/'}
HUBT = {'en': dict(seo='3D Reconstructions of Ancient Indonesia · The Candi Atlas', title='Ancient Indonesia in 3D', dek='Spin, zoom and explore reconstructions of a royal palace, a temple city and an everyday neighbourhood, each with notes on what is known and what is guessed.', open='Open the model →'),
        'id': dict(seo='Rekonstruksi 3D Indonesia Kuno · The Candi Atlas', title='Indonesia kuno dalam 3D', dek='Putar, perbesar, dan jelajahi rekonstruksi sebuah istana raja, kota candi, dan permukiman sehari-hari, lengkap dengan catatan mana yang pasti dan mana yang perkiraan.', open='Buka modelnya →')}
CSS = CSS0 + r'''
.pal{max-width:1080px;margin:0 auto}.pal .box p{font-size:17px;line-height:1.6;margin:0 0 12px}.pal .box p:last-child{margin:0}
.stage{position:relative;height:min(72vh,640px);min-height:420px;border:2px solid #2b2833;border-radius:14px;box-shadow:4px 4px 0 #2b2833;overflow:hidden;background:#cfe3e2;margin:0 0 14px;touch-action:none}
.stage canvas{display:block;width:100%;height:100%}
.stage .msg{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:700;padding:20px;text-align:center}
.stage.ready .msg{display:none}.stage.nogl .msg{display:flex}
#hs{position:absolute;inset:0;pointer-events:none}
.hs{position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;border:2px solid #2b2833;background:#ED6A5A;color:#2b2833;font:inherit;font-weight:800;font-size:16px;box-shadow:2px 2px 0 #2b2833;cursor:pointer;padding:0;pointer-events:auto}
.hs[aria-pressed="true"]{background:#F4F1BB;transform-origin:center;outline:3px solid #fbfbf5}
.how{position:absolute;left:12px;top:12px;background:rgba(251,251,245,.92);border:2px solid #2b2833;border-radius:999px;padding:6px 12px;font-size:13px;font-weight:700}
.tools{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:0 0 14px}
.tools label{display:flex;gap:8px;align-items:center;font-weight:700;cursor:pointer;min-height:44px}.tools input{width:22px;height:22px;accent-color:#ED6A5A}
.tools .btn{background:#9BC1BC;min-height:44px;padding:8px 16px}
.info{background:var(--card);border:2px solid #2b2833;border-radius:14px;box-shadow:4px 4px 0 #2b2833;padding:18px 20px;margin:0 0 24px}
.info .top{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}.info h3{margin:0;font-size:22px}
.info .nav{display:flex;gap:8px;align-items:center}.info .nav .btn{background:#F4F1BB;min-height:42px;padding:6px 14px}#cnt{font-weight:800;font-size:14px;opacity:.7}
.info .tx{font-size:17px;line-height:1.55;margin:10px 0 0}.info .ev{margin:12px 0 0;padding:10px 14px;border:2px dashed #2b2833;border-radius:10px;background:#fbfbf5;font-size:15px;line-height:1.5}
.info .ev::before{content:attr(data-l);display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;font-weight:800;opacity:.7}
.plist{margin:0;padding-left:22px}.plist li{margin:0 0 12px;line-height:1.5}.plist small{display:block;opacity:.8}
.links{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}.links a{font-weight:800;color:#2b2833;border:2px solid #2b2833;border-radius:999px;padding:8px 16px;background:#9BC1BC;text-decoration:none;box-shadow:2px 2px 0 #2b2833}
.credit{font-size:12px;margin:10px 0 0;color:#4a4552}
@media (max-width:620px){.tools{gap:4px 16px}.tools label{min-height:40px}.info .nav .btn{font-size:14px;padding:6px 10px;white-space:nowrap}.info .nav{width:100%;justify-content:space-between}.hs{width:30px;height:30px;font-size:14px}.how{font-size:12px;right:12px;text-align:center}.stage{height:62vh}}
'''
G['CSS'] = CSS

SCANS = {
 'bajang': dict(sid='4052c4b9dd3146cea98c5ecb693d4bd4', by='Geomatica3D', u='https://sketchfab.com/3d-models/candi-bajangratu-4052c4b9dd3146cea98c5ecb693d4bd4',
   en='Bajang Ratu: a roofed gate (paduraksa), the shape used for the palace’s north gate', id='Bajang Ratu: gapura beratap (paduraksa), bentuk yang dipakai untuk gerbang utara istana'),
 'wringin': dict(sid='c677b2cecb4a4411a01513d48cef5078', by='Geomatica3D', u='https://sketchfab.com/3d-models/gapura-wringin-lawang-c677b2cecb4a4411a01513d48cef5078',
   en='Wringin Lawang: a split gate (candi bentar), like the gates between the courtyards', id='Wringin Lawang: gapura terbelah (candi bentar), seperti gerbang di antara halaman-halaman istana'),
 'brahu': dict(sid='fe4c6954634642caaa365ceddba2dae9', by='Geomatica3D', u='https://sketchfab.com/3d-models/candi-brahu-fe4c6954634642caaa365ceddba2dae9',
   en='Candi Brahu: a tall brick temple in Trowulan that still stands today', id='Candi Brahu: candi bata yang tinggi di Trowulan, masih berdiri sampai sekarang'),
 'tikus': dict(sid='98beaa2f618945cea6e470e89c214dbd', by='Om Husnul', u='https://sketchfab.com/3d-models/candi-tikus-low-resolution-98beaa2f618945cea6e470e89c214dbd',
   en='Candi Tikus: a sunken bathing place in Trowulan, fed by brick water channels', id='Candi Tikus: petirtaan di Trowulan yang letaknya lebih rendah dari tanah sekitarnya, dialiri saluran air dari bata'),
 'kedaton': dict(sid='6e91df639a684766a9bb8c1efefc419e', by='Geomatica3D', u='https://sketchfab.com/3d-models/candi-kedaton-muaro-jambi-6e91df639a684766a9bb8c1efefc419e',
   en='Candi Kedaton: the restored temple at the heart of the widest compound in this model', id='Candi Kedaton: candi yang sudah dipugar di tengah kompleks terluas dalam model ini'),
}
SCANSET = {'majapahit-palace': ['bajang', 'wringin'], 'muaro-jambi': ['kedaton'], 'majapahit-neighbourhood': ['tikus', 'brahu']}
SCANCSS = r'''
.scans{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px;margin-top:12px}
.scan{border:2px solid #2b2833;border-radius:12px;overflow:hidden;background:#fbfbf5;box-shadow:3px 3px 0 #2b2833}
.scan .sv{aspect-ratio:4/3;background:#e9e3d2;display:flex;align-items:center;justify-content:center}
.scan .sv iframe{width:100%;height:100%;border:0;display:block}
.box .scan p{margin:10px 14px 4px;font-weight:700;line-height:1.4}.box .scan small{display:block;margin:0 14px 12px;color:#5b5766}
'''
SCANJS = "<script>document.querySelectorAll('.scan button').forEach(b=>b.onclick=()=>{const f=document.createElement('iframe');f.title=b.dataset.t;f.allow='autoplay; fullscreen; xr-spatial-tracking';f.setAttribute('allowfullscreen','');f.src='https://sketchfab.com/models/'+b.dataset.id+'/embed?autostart=1&ui_theme=dark&dnt=1';b.parentNode.replaceChildren(f);});</script>"
def scans(M, t, k):
    ids = SCANSET.get(M['key'], [])
    if not ids: return ''
    cards = ''.join(f'''<div class="scan"><div class="sv"><button type="button" class="btn" data-id="{SCANS[i]['sid']}" data-t="{esc(SCANS[i][k])}">{t['scan_b']}</button></div><p>{esc(SCANS[i][k])}</p><small>{t['scan_by']} <a href="{SCANS[i]['u']}" rel="noopener" target="_blank">{esc(SCANS[i]['by'])}</a> {t['scan_on']}</small></div>''' for i in ids)
    return f'<section class="box"><h2>{t["scan_h"]}</h2><p>{t["scan_p"]}</p><div class="scans">{cards}</div></section>' + SCANJS

def page(M, k):
    t = {**COMMON[k], **M['txt'][k]}; ok = 'id' if k == 'en' else 'en'; PATH = M['path']; here = PATH[k]; url = BASE + here
    spots = [dict(k=s['k'], t=s[k][0], x=s[k][1], e=s[k][2]) for s in M['spots']]
    parts = ''.join(f'<li><b>{esc(s["t"])}.</b> {esc(s["x"])}<small>{t["evid"]}: {esc(s["e"])}</small></li>' for s in spots)
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in M['src'])
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": t['title'], "headline": t['title'], "description": t['dek'], "inLanguage": k,
          "url": url, "learningResourceType": "interactive 3D model", "datePublished": "2026-12-26", "license": "https://creativecommons.org/licenses/by-nc/4.0/",
          "author": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'}, "publisher": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'},
          "about": [{"@type": "Organization", "name": M['kingdom']}]}
    cfg = json.dumps({'t': {}, 'spots': spots}, ensure_ascii=False)
    return head(k, t['seo'], t['dek'], here, PATH[ok], f"/3d/img/{M['key']}-share.jpg", ogt=t['title']).replace('<body>', '<body>', 1) + f'''
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><p class="crumb"><a href="{U[k]['home']}">The Candi Atlas</a> › <a href="{HUB[k]}">{HUBT[k]['title']}</a> › {esc(M['kingdom'])}</p>
  <span class="tpill" style="background:#F2C6A0">{t['tag']}</span>
  <h1 style="margin-top:12px">{esc(t['title'])}</h1><p class="dek">{esc(t['dek'])}</p></div>
  <div class="kan"><img src="/kancil/{M['kancil']}.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap"><div class="pal">
  <div class="stage" id="stage"><canvas id="cv" aria-label="{esc(t['title'])}"></canvas><div id="hs"></div><span class="how">{t['how']}</span><p class="msg">{t['nogl']}</p></div>
  <div class="tools"><label><input type="checkbox" id="tRoof">{t['roof']}</label><label><input type="checkbox" id="tWall">{t['wall']}</label><button type="button" class="btn" id="reset">{t['reset']}</button></div>
  <section class="info" id="info" aria-live="polite"><div class="top"><h3>{t['start']}</h3><div class="nav"><button type="button" class="btn" id="prv">{t['prev']}</button><span id="cnt"></span><button type="button" class="btn" id="nxt">{t['next']}</button></div></div>
    <p class="tx"></p><p class="ev" data-l="{t['evid']}" hidden></p></section>
  <section class="box"><h2>{t['note_h']}</h2>{t['note']}{t['life']}</section>
  {scans(M, t, k)}
  <section class="box"><h2>{t['parts']}</h2><ol class="plist">{parts}</ol></section>
  <section class="box"><h2>{t['more']}</h2><div class="links">{''.join(f'<a href="{u}">{esc(l)}</a>' for l, u in t['links'])}</div></section>
  <section class="box src"><h2>{t['sources']}</h2><ol>{srcs}</ol><p class="credit">{t['lic']}</p></section>
</div></main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>window.PAL={cfg};</script>
<script type="module" src="/3d/{M['scene'].replace('scene_', '')}"></script>
<footer class="wrap">{U[k]['foot']}</footer>
</body>
</html>
'''

HUBCSS = r'''
.models{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px;margin:0 0 30px}
.mc{background:var(--card);border:2px solid #2b2833;border-radius:14px;box-shadow:4px 4px 0 #2b2833;overflow:hidden;display:flex;flex-direction:column}
.mc img{display:block;width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover;border-bottom:2px solid #2b2833;background:#cfe3e2}
.mc .b{padding:16px 18px 18px;display:flex;flex-direction:column;gap:8px;flex:1}.mc h2{margin:0;font-size:21px;line-height:1.2}.mc h2 a{color:inherit;text-decoration:none}
.mc p{margin:0;font-size:15px;line-height:1.5}.mc .m{font-size:13px;font-weight:700;opacity:.7}.mc .go{margin-top:auto;font-weight:800;color:#2b2833}
'''
def hub(k):
    t = HUBT[k]; ok = 'id' if k == 'en' else 'en'
    cards = ''.join(f'''<article class="mc"><img src="/3d/img/{M['key']}-share.jpg" alt="" width="1200" height="630" loading="lazy"><div class="b"><span class="m">{esc(M['kingdom'])} · {M['era'][k]}</span>
<h2><a href="{M['path'][k]}">{esc(M['txt'][k]['title'])}</a></h2><p>{esc(M['txt'][k]['dek'])}</p><a class="go" href="{M['path'][k]}">{t['open']}</a></div></article>''' for M in MODELS)
    G['CSS'] = CSS + HUBCSS
    out = head(k, t['seo'], t['dek'], HUB[k], HUB[ok], '/3d/img/majapahit-palace-share.jpg') + f'''
<header class="hero"><div class="wrap hrow"><div class="hcard"><p class="crumb"><a href="{U[k]['home']}">The Candi Atlas</a></p>
<span class="tpill" style="background:#F2C6A0">{COMMON[k]['tag']}</span><h1 style="margin-top:12px">{t['title']}</h1><p class="dek">{esc(t['dek'])}</p></div>
<div class="kan"><img src="/kancil/point.webp" alt="Si Kancil" width="600" height="825"></div></div></header>
<main class="wrap"><div class="pal"><div class="models">{cards}</div></div></main>
<footer class="wrap">{U[k]['foot']}</footer>
</body>
</html>
'''
    G['CSS'] = CSS
    return out

os.makedirs(os.path.join(DIST, '3d', 'img'), exist_ok=True)
shutil.copy(os.path.join(HERE, 'scene_kit.js'), os.path.join(DIST, '3d', 'kit.js'))
G['CSS'] = CSS + SCANCSS
for M in MODELS:
    shutil.copy(os.path.join(HERE, M['scene']), os.path.join(DIST, '3d', M['scene'].replace('scene_', '')))
    sh = os.path.join(HERE, '3d_img', M['key'] + '-share.jpg')
    if os.path.exists(sh): shutil.copy(sh, os.path.join(DIST, '3d', 'img'))
    for k in ('en', 'id'):
        d = os.path.join(DIST, M['path'][k].strip('/')); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(M, k))
G['CSS'] = CSS
for k in ('en', 'id'):
    d = os.path.join(DIST, HUB[k].strip('/')); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(hub(k))
for f in ('scene.js', 'majapahit-share.jpg'):
    q = os.path.join(DIST, 'palaces', f)
    if os.path.exists(q): os.remove(q)
sm = os.path.join(DIST, 'sitemap.xml')
if os.path.exists(sm):
    s = open(sm, encoding='utf-8').read(); s = re.sub(r'<url><loc>[^<]*/(palaces|istana|3d)/[^<]*</loc>.*?</url>\n', '', s)
    urls = [HUB[k] for k in ('en', 'id')] + [M['path'][k] for M in MODELS for k in ('en', 'id')]
    s = s.replace('</urlset>', ''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-12-26</lastmod></url>\n' for u in urls) + '</urlset>')
    open(sm, 'w', encoding='utf-8').write(s)
print(f'3D: {len(MODELS)} models x 2 languages written, plus the hub')
