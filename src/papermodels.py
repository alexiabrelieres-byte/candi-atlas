# Paper model kits in 3D: watch each net fold up and the parts stack into the finished temple. Executed from downloads.py (uses its CSS, brand, flags, DIST, BASE).
import shutil
P3 = os.path.join(HERE, 'paper3d')
PM = {
 'en': dict(here='/downloads/paper-models/', other='/id/downloads/model-kertas/', up='/downloads/', home='/', lang='en',
   title='Paper temples in 3D', back='← All downloads',
   lead='See how each paper model goes together before you print it. Slide or press play: the parts fold up one by one and stack into the finished temple.',
   desc='Watch the free Candi Atlas paper models of Candi Bajang Ratu, a Borobudur stupa and Prambanan’s Shiva temple fold and stack in 3D, then download the PDF to make your own.',
   kits=dict(bajang='Candi Bajang Ratu', stupa='Borobudur stupa', prambanan='Prambanan'),
   play='▶ Fold and build', flat='Unfold', range='How far the model is built', canvas='3D view of a paper temple model being folded',
   s0='Here are all the parts, cut out and lying flat.', s1='Fold along the dotted lines and glue the tabs.', s2='Glue the parts on top of each other, starting with number ①.', s3='Finished! Drag to turn it around.',
   hint='Drag to turn · pinch or scroll to zoom', nogl='Your browser can’t show the 3D view, but you can still download the PDF below.',
   dlh='Make your own', dl='Download free PDF', ed='English edition', ed2='Indonesian edition',
   dnote='10 A4 pages · print at 100% on thick paper · every part is numbered, with step-by-step instructions.',
   sizes='Finished, the models are about this tall: Bajang Ratu stands about 14 cm tall, the stupa about 10 cm and Prambanan about 12 cm.'),
 'id': dict(here='/id/downloads/model-kertas/', other='/downloads/paper-models/', up='/id/downloads/', home='/id/', lang='id',
   title='Candi kertas dalam 3D', back='← Semua unduhan',
   lead='Lihat dulu cara merakit setiap model kertas sebelum kamu mencetaknya. Geser atau tekan putar: bagian-bagiannya terlipat satu per satu, lalu tersusun menjadi candi utuh.',
   desc='Lihat model kertas gratis dari The Candi Atlas, yaitu Candi Bajang Ratu, stupa Borobudur, dan Candi Siwa di Prambanan, terlipat dan tersusun dalam 3D. Lalu unduh PDF-nya untuk membuatnya sendiri.',
   kits=dict(bajang='Candi Bajang Ratu', stupa='Stupa Borobudur', prambanan='Prambanan'),
   play='▶ Lipat dan rakit', flat='Buka lagi', range='Seberapa jauh model sudah dirakit', canvas='Tampilan 3D model candi kertas yang sedang dilipat',
   s0='Ini semua bagiannya, sudah digunting dan masih rata.', s1='Lipat di garis putus-putus, lalu lem bagian lidahnya.', s2='Tempelkan bagian-bagiannya bertumpuk, mulai dari nomor ①.', s3='Selesai! Geser untuk memutarnya.',
   hint='Geser untuk memutar · cubit atau gulir untuk memperbesar', nogl='Peramban kamu belum bisa menampilkan 3D, tapi PDF-nya tetap bisa diunduh di bawah.',
   dlh='Buat sendiri', dl='Unduh PDF gratis', ed='Edisi bahasa Indonesia', ed2='Edisi bahasa Inggris',
   dnote='10 halaman A4 · cetak 100% di kertas tebal · setiap bagian bernomor, lengkap dengan langkah-langkah pembuatannya.',
   sizes='Setelah jadi, tinggi modelnya kira-kira: Bajang Ratu tingginya sekitar 14 cm, stupa sekitar 10 cm, dan Prambanan sekitar 12 cm.'),
}
PMCSS = r'''
.stage{position:relative;height:min(72vh,640px);min-height:420px;border:3px solid var(--ink);border-radius:18px;overflow:hidden;background:#e9eee3;box-shadow:5px 5px 0 var(--ink);touch-action:none}
.stage canvas{width:100%;height:100%;display:block}
.stage .hint{position:absolute;left:12px;top:12px;background:rgba(251,251,245,.92);border:2px solid #2B2833;border-radius:999px;padding:6px 12px;font-size:13px;font-weight:700;color:#2B2833}
.stage .nogl{display:none;position:absolute;inset:0;align-items:center;justify-content:center;padding:30px;text-align:center;font-weight:700;color:#2B2833}
.stage.nogl .nogl{display:flex}.stage.nogl canvas,.stage.nogl .hint{display:none}
.kits{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 14px}
.kits button,.ctl button{font:inherit;font-weight:700;min-height:44px;padding:8px 16px;border:2px solid var(--ink);border-radius:10px;background:var(--card);color:var(--ink);box-shadow:3px 3px 0 var(--ink);cursor:pointer}
.kits button[aria-pressed=true]{background:var(--coral);color:#2B2833}
.ctl{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:16px}
.ctl input{flex:1 1 220px;accent-color:#ED6A5A;min-height:44px}
.cap{margin:12px 0 0;font-weight:700;min-height:1.6em}
.dlbox{margin:34px 0;padding:22px;border:3px solid var(--ink);border-radius:18px;background:var(--card);box-shadow:5px 5px 0 var(--ink)}
.dlbox .dls{display:flex;flex-wrap:wrap;gap:12px;margin-top:14px}
'''
def pm_page(k):
    t = PM[k]; T0 = T[k]
    en_cur = 'aria-current="true"' if k == 'en' else ''; id_cur = 'aria-current="true"' if k == 'id' else ''
    en_href = t['here'] if k == 'en' else t['other']; id_href = t['here'] if k == 'id' else t['other']
    pdfs = [('/downloads/Build-a-Candi-Paper-Models.pdf', 'Build a Candi! Paper Models', 'en'), ('/downloads/Ayo-Membuat-Candi-Model-Kertas.pdf', 'Ayo Membuat Candi! Model Kertas', 'id')]
    if k == 'id': pdfs.reverse()
    dls = ''.join(f'<a class="dl" href="{u}" download lang="{bl}">{DLICON}{t["dl"]} · {t["ed"] if i == 0 else t["ed2"]} ({mb(u.split("/")[-1])} MB)</a>' for i, (u, n, bl) in enumerate(pdfs))
    kb = ''.join(f'<button type="button" data-kit="{key}" aria-pressed="{"true" if key == "bajang" else "false"}">{nm}</button>' for key, nm in t['kits'].items())
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']} · The Candi Atlas</title>
<meta name="description" content="{html.escape(t['desc'])}">
<link rel="canonical" href="{BASE}{t['here']}">
<link rel="alternate" hreflang="en" href="{BASE}/downloads/paper-models/"><link rel="alternate" hreflang="id" href="{BASE}/id/downloads/model-kertas/">
<meta property="og:title" content="{t['title']} · The Candi Atlas"><meta property="og:description" content="{html.escape(t['desc'])}">
<meta property="og:image" content="{BASE}/downloads/models-cover-{k}.webp"><meta property="og:url" content="{BASE}{t['here']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>{CSS}{PMCSS}</style>
</head>
<body>
<div class="band" aria-hidden="true"></div>
<div class="top wrap">
  {brand.format(home=t['home'])}
  <div class="tright"><a class="back" href="{t['up']}">{t['back']}</a>
  <div class="lang" role="group" aria-label="Language / Bahasa"><a href="{en_href}" hreflang="en" lang="en" {en_cur}>{FLAG_EN}<span>EN</span><span class="sr">English</span></a><a href="{id_href}" hreflang="id" lang="id" {id_cur}>{FLAG_ID}<span>ID</span><span class="sr">Bahasa Indonesia</span></a></div></div>
</div>
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><h1>{t['title']}</h1><p>{t['lead']}</p><span class="free">{T0['free']}</span></div>
  <div class="kan"><img src="/kancil/point.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap">
  <div class="kits" role="group">{kb}</div>
  <div class="stage" id="stage"><canvas id="cv" data-dir="/downloads/paper-models/" role="img" aria-label="{t['canvas']}"></canvas><span class="hint">{t['hint']}</span><p class="nogl">{t['nogl']}</p></div>
  <div class="ctl"><button type="button" id="play">{t['play']}</button><input type="range" id="fold" min="0" max="1000" value="0" aria-label="{t['range']}"><button type="button" id="flat">{t['flat']}</button></div>
  <p class="cap" id="cap" aria-live="polite" data-s0="{t['s0']}" data-s1="{t['s1']}" data-s2="{t['s2']}" data-s3="{t['s3']}">{t['s0']}</p>
  <p>{t['sizes']}</p>
  <section class="dlbox"><h2>{t['dlh']}</h2><p>{t['dnote']}</p><div class="dls">{dls}</div></section>
</main>
<footer class="wrap">{T0['foot']}</footer>
<script type="module" src="/downloads/paper-models/fold.js"></script>
</body>
</html>
'''
D3 = os.path.join(DIST, 'downloads', 'paper-models'); os.makedirs(D3, exist_ok=True)
for f in os.listdir(P3): shutil.copy(os.path.join(P3, f), os.path.join(D3, f))
open(os.path.join(D3, 'index.html'), 'w', encoding='utf-8').write(pm_page('en'))
os.makedirs(os.path.join(DIST, 'id', 'downloads', 'model-kertas'), exist_ok=True)
open(os.path.join(DIST, 'id', 'downloads', 'model-kertas', 'index.html'), 'w', encoding='utf-8').write(pm_page('id'))
