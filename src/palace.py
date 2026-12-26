"""The Majapahit palace in 3D: site/palaces/majapahit/ (EN) and site/id/istana/majapahit/ (ID). Scene code in palace_scene.js."""
import os, re, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
_bsrc = open(os.path.join(HERE, 'blog.py'), encoding='utf-8').read().split('\nmake_images()\nfor k, pre')[0]
G = {'__file__': os.path.join(HERE, 'blog.py')}
exec(_bsrc, G)
head, CSS0, U, esc, BASE, DIST = G['head'], G['CSS'], G['U'], G['esc'], G['BASE'], G['DIST']
PATH = {'en': '/palaces/majapahit/', 'id': '/id/istana/majapahit/'}
TR = {'en': '/temples/', 'id': '/id/temples/'}

# k = which part of the model; t = title; x = what it was; e = how we know (or what is guessed)
SPOTS = [
 dict(k='wall',
  en=('The red-brick wall', 'A thick, high wall of red brick ran all the way round the palace. Inside it lived the king, his family and the people who served them.', 'From the poem: Prapanca, writing in 1365, describes the red walls, thick and high. Millions of Majapahit bricks have been found at Trowulan.'),
  id=('Tembok bata merah', 'Tembok bata merah yang tebal dan tinggi mengelilingi seluruh istana. Di dalamnya tinggal raja, keluarganya, dan orang-orang yang melayani mereka.', 'Dari kakawin: Prapanca, yang menulis pada 1365, menggambarkan tembok merah yang tebal dan tinggi. Bata Majapahit ditemukan di Trowulan dalam jumlah yang sangat banyak.')),
 dict(k='gate',
  en=('The north gate', 'The main way in was a gate in the north wall, with huge doors of decorated iron. Here it is drawn as a tall roofed gate, the kind Javanese call paduraksa.', 'The iron doors and the north side come from the poem. The shape is borrowed from Bajang Ratu, a real Majapahit gate still standing at Trowulan.'),
  id=('Gerbang utara', 'Pintu masuk utama berupa gerbang di tembok sebelah utara, dengan daun pintu besi berhias yang sangat besar. Di sini gerbangnya digambar sebagai gapura beratap tinggi, yang disebut paduraksa.', 'Pintu besi dan letaknya di utara berasal dari kakawin. Bentuknya meminjam Bajang Ratu, gapura Majapahit asli yang masih berdiri di Trowulan.')),
 dict(k='field',
  en=('The great field', 'In front of the palace lay a wide open field, the wanguntur, lined with big shady trees. Ceremonies and gatherings took place here.', 'Archaeologist Agus Aris Munandar compares the wanguntur to the alun-alun, the town square that many Javanese towns still have today.'),
  id=('Tanah lapang', 'Di depan istana terbentang tanah lapang yang luas, disebut wanguntur, dengan pohon-pohon besar yang rindang di sekelilingnya. Upacara dan pertemuan diadakan di sini.', 'Arkeolog Agus Aris Munandar menyamakan wanguntur dengan alun-alun, yang masih ada di banyak kota di Jawa sampai sekarang.')),
 dict(k='guard',
  en=('The guards’ halls', 'Royal guards stayed in halls near the gate and patrolled day and night.', 'The poem mentions the guards and their halls. Their exact place and shape are guesses.'),
  id=('Balai para penjaga', 'Para pengawal raja tinggal di balai-balai dekat gerbang dan berjaga siang dan malam.', 'Kakawin menyebut para penjaga dan balai mereka. Letak dan bentuk persisnya hanya perkiraan.')),
 dict(k='shrines',
  en=('Shrines in the first courtyard', 'Just inside the north gate was a courtyard with religious buildings, where offerings were made.', 'The courtyard comes from the poem. The shrines are drawn as small stepped brick towers, like Majapahit temples at Trowulan.'),
  id=('Bangunan suci di halaman pertama', 'Begitu masuk gerbang utara, ada halaman dengan bangunan-bangunan suci, tempat persembahan dilakukan.', 'Halaman ini disebut dalam kakawin. Bangunan sucinya digambar sebagai menara bata bertingkat, seperti candi-candi Majapahit di Trowulan.')),
 dict(k='bath',
  en=('Bathing pavilions and canals', 'On one side of the courtyard, pavilions stood surrounded by canals where people bathed.', 'Translations of the poem disagree on whether this was the east or the west side. Trowulan has real water works from this time, like the bathing place of Candi Tikus and the big Segaran pool.'),
  id=('Balai pemandian dan kanal', 'Di salah satu sisi halaman berdiri balai-balai yang dikelilingi kanal, tempat orang mandi.', 'Terjemahan kakawin berbeda pendapat apakah letaknya di sisi timur atau barat. Di Trowulan ada bangunan air asli dari masa ini, seperti petirtaan Candi Tikus dan kolam besar Segaran.')),
 dict(k='bentar',
  en=('A split gate', 'Gates between the courtyards are drawn as split gates, two brick towers with an open path between them.', 'A guess based on Wringin Lawang, a real Majapahit split gate at Trowulan. Balinese temples still use gates like this.'),
  id=('Gapura bentar', 'Gerbang antarhalaman digambar sebagai gapura bentar: dua menara bata dengan jalan terbuka di tengahnya.', 'Ini perkiraan berdasarkan Wringin Lawang, gapura bentar Majapahit asli di Trowulan. Pura-pura di Bali masih memakai gapura seperti ini.')),
 dict(k='hall',
  en=('The great hall', 'Another courtyard was crowded with houses and a great hall, where people waited to be called before the king.', 'The hall is from the poem. Its two-tier tiled roof on wooden pillars is a reconstruction, based on buildings carved on Majapahit temple reliefs.'),
  id=('Balai agung', 'Halaman berikutnya penuh dengan rumah dan sebuah balai agung, tempat orang menunggu dipanggil menghadap raja.', 'Balainya disebut dalam kakawin. Atap genteng bertingkat dua di atas tiang kayu adalah rekonstruksi, berdasarkan bangunan yang terpahat di relief candi Majapahit.')),
 dict(k='king',
  en=('The king’s pavilions', 'In his own walled court, King Hayam Wuruk and his family lived in pavilions set on brick bases, with wooden pillars and roofs of terracotta tiles.', 'Excavations at Trowulan found brick foundations, stone pillar bases and many clay roof tiles and roof ornaments. The layout of the king’s court is a guess.'),
  id=('Balai-balai raja', 'Di halamannya sendiri yang bertembok, Raja Hayam Wuruk dan keluarganya tinggal di balai-balai berlantai bata, bertiang kayu, dan beratap genteng tanah liat.', 'Penggalian di Trowulan menemukan fondasi bata, umpak batu, serta banyak genteng dan hiasan atap dari tanah liat. Tata letak halaman raja hanya perkiraan.')),
 dict(k='terraces',
  en=('Servants’ houses on terraces', 'At the south end, a gate led to rows of houses built on terraces, where the palace servants lived.', 'From the poem. The houses are drawn with woven bamboo walls, since everyday walls were rarely made of brick.'),
  id=('Rumah abdi di teras bertingkat', 'Di ujung selatan, sebuah gerbang menuju deretan rumah di atas teras bertingkat, tempat tinggal para abdi istana.', 'Dari kakawin. Rumah-rumahnya digambar berdinding anyaman bambu, karena dinding rumah sehari-hari jarang terbuat dari bata.')),
 dict(k='well',
  en=('A well lined with clay rings', 'Majapahit wells were lined with stacked rings of fired clay, called jobong, to stop the sides from falling in.', 'Real jobong wells have been dug up all over Trowulan.'),
  id=('Sumur berbingkai cincin tanah liat', 'Sumur-sumur Majapahit dilapisi tumpukan cincin tanah liat bakar, disebut jobong, supaya dindingnya tidak longsor.', 'Sumur jobong asli banyak ditemukan di seluruh Trowulan.')),
 dict(k='drain',
  en=('A brick drain', 'Brick-lined drains carried rainwater away, which mattered in a city hit by heavy monsoon rains.', 'Brick channels and drains have been found in the excavations at Trowulan.'),
  id=('Saluran air dari bata', 'Saluran berlapis bata mengalirkan air hujan, penting sekali di kota yang sering diguyur hujan deras musim hujan.', 'Saluran dan selokan dari bata ditemukan dalam penggalian di Trowulan.')),
]

TXT = {
 'en': dict(seo='Majapahit Palace in 3D: An Interactive Reconstruction of the Royal Court',
  title='Step inside the Majapahit palace',
  dek='A 3D reconstruction of King Hayam Wuruk’s palace, based on a poem from 1365 and the bricks dug up at Trowulan. Spin it, zoom in and tap the numbers.',
  tag='3D reconstruction', how='Drag to turn · pinch or scroll to zoom · tap a number',
  roof='Take off the roofs', wall='Hide the walls', reset='Reset view', prev='← Previous', next='Next →',
  start='Tap a number on the model, or press Next.', evid='How we know',
  nogl='Your browser can’t show the 3D model. You can still read about every part of the palace below.',
  note_h='How much of this is real?',
  note='<p>No Majapahit palace survives. Its walls were taken apart brick by brick over the centuries, and its wooden pavilions rotted away long ago. This model puts together the two sources we have: the <b>Nagarakretagama</b>, a poem written by Mpu Prapanca in 1365 that describes the palace courtyard by courtyard, and what archaeologists have found at <b>Trowulan</b>: bricks, foundations, roof tiles, wells and drains.</p><p>The order of the courtyards follows the poem. Sizes, roof shapes and the exact position of each building are educated guesses, and scholars still debate where on the ground the palace stood. Under each part, “How we know” tells you which is which.</p>',
  parts='All the parts of the palace', sources='Sources and further reading',
  links=[('Bajang Ratu gate', '/temples/candi-bajang-ratu/'), ('Wringin Lawang gate', '/temples/gapura-wringin-lawang/'), ('Candi Tikus bathing place', '/temples/candi-tikus/')],
  more='See the real places', lic='Model, text and design: The Candi Atlas, CC BY-NC 4.0.'),
 'id': dict(seo='Istana Majapahit 3D: Rekonstruksi Interaktif Keraton Majapahit',
  title='Masuk ke dalam istana Majapahit',
  dek='Rekonstruksi 3D istana Raja Hayam Wuruk, berdasarkan kakawin tahun 1365 dan bata-bata yang digali di Trowulan. Putar, perbesar, lalu sentuh angkanya.',
  tag='Rekonstruksi 3D', how='Geser untuk memutar · cubit atau gulir untuk memperbesar · sentuh angka',
  roof='Lepas atapnya', wall='Sembunyikan tembok', reset='Kembali ke awal', prev='← Sebelumnya', next='Berikutnya →',
  start='Sentuh angka pada model, atau tekan Berikutnya.', evid='Dari mana kita tahu',
  nogl='Peramban kamu tidak bisa menampilkan model 3D. Kamu tetap bisa membaca keterangan setiap bagian istana di bawah ini.',
  note_h='Seberapa banyak yang benar-benar diketahui?',
  note='<p>Tidak ada istana Majapahit yang tersisa. Temboknya dibongkar bata demi bata selama berabad-abad, dan balai-balai kayunya sudah lama lapuk. Model ini menggabungkan dua sumber yang kita punya: <b>Nagarakretagama</b>, kakawin karya Mpu Prapanca tahun 1365 yang menggambarkan istana halaman demi halaman, dan temuan para arkeolog di <b>Trowulan</b>: bata, fondasi, genteng, sumur, dan saluran air.</p><p>Urutan halamannya mengikuti kakawin. Ukuran, bentuk atap, dan letak persis setiap bangunan adalah perkiraan yang masuk akal, dan para ahli masih berdebat di mana tepatnya istana itu berdiri. Di bawah setiap bagian, “Dari mana kita tahu” menjelaskan mana yang pasti dan mana yang perkiraan.</p>',
  parts='Semua bagian istana', sources='Sumber dan bacaan lanjutan',
  links=[('Gapura Bajang Ratu', '/id/temples/candi-bajang-ratu/'), ('Gapura Wringin Lawang', '/id/temples/gapura-wringin-lawang/'), ('Petirtaan Candi Tikus', '/id/temples/candi-tikus/')],
  more='Lihat tempat aslinya', lic='Model, teks, dan desain: The Candi Atlas, CC BY-NC 4.0.'),
}
SOURCES = [('Nagarakretagama (Wikipedia)', 'https://en.wikipedia.org/wiki/Nagarakretagama'),
           ('Trowulan (Wikipedia)', 'https://en.wikipedia.org/wiki/Trowulan'),
           ('Gomperts, Haag and Carey, The Archaeological Identification of the Majapahit Royal Palace (Journal of the Siam Society)', 'https://so06.tci-thaijo.org/index.php/pub_jss/article/download/158156/114570'),
           ('A.S. Wibowo, Nagarakertagama dan Trowulan (Berkala Arkeologi)', 'https://ejournal.brin.go.id/berkalaarkeologi/article/view/5466'),
           ('Uraian Nagarakrtagama tentang pusat kota Majapahit, with Agus Aris Munandar (Merah Putih)', 'https://www.merahputih.com/post/read/uraian-nagarakrtagama-tentang-pusat-kota-majapahit')]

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

def page(k):
    t = TXT[k]; ok = 'id' if k == 'en' else 'en'; here = PATH[k]; url = BASE + here
    spots = [dict(k=s['k'], t=s[k][0], x=s[k][1], e=s[k][2]) for s in SPOTS]
    parts = ''.join(f'<li><b>{esc(s["t"])}.</b> {esc(s["x"])}<small>{t["evid"]}: {esc(s["e"])}</small></li>' for s in spots)
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in SOURCES)
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": t['title'], "headline": t['title'], "description": t['dek'], "inLanguage": k,
          "url": url, "learningResourceType": "interactive 3D model", "datePublished": "2026-12-26", "license": "https://creativecommons.org/licenses/by-nc/4.0/",
          "author": {"@type": "Person", "name": "Alexia Brelière-Sulistyono"}, "publisher": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'},
          "about": [{"@type": "Place", "name": "Trowulan"}, {"@type": "Organization", "name": "Majapahit"}]}
    cfg = json.dumps({'t': {}, 'spots': spots}, ensure_ascii=False)
    return head(k, t['seo'], t['dek'], here, PATH[ok], '/palaces/majapahit-share.jpg', ogt=t['title']).replace('<body>', '<body>', 1) + f'''
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><p class="crumb"><a href="{U[k]['home']}">The Candi Atlas</a> › <a href="{U[k]['home']}kingdoms/">{'Kingdoms' if k == 'en' else 'Kerajaan'}</a> › Majapahit</p>
  <span class="tpill" style="background:#F2C6A0">{t['tag']}</span>
  <h1 style="margin-top:12px">{esc(t['title'])}</h1><p class="dek">{esc(t['dek'])}</p></div>
  <div class="kan"><img src="/kancil/curious.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap"><div class="pal">
  <div class="stage" id="stage"><canvas id="cv" aria-label="{esc(t['title'])}"></canvas><div id="hs"></div><span class="how">{t['how']}</span><p class="msg">{t['nogl']}</p></div>
  <div class="tools"><label><input type="checkbox" id="tRoof">{t['roof']}</label><label><input type="checkbox" id="tWall">{t['wall']}</label><button type="button" class="btn" id="reset">{t['reset']}</button></div>
  <section class="info" id="info" aria-live="polite"><div class="top"><h3>{t['start']}</h3><div class="nav"><button type="button" class="btn" id="prv">{t['prev']}</button><span id="cnt"></span><button type="button" class="btn" id="nxt">{t['next']}</button></div></div>
    <p class="tx"></p><p class="ev" data-l="{t['evid']}" hidden></p></section>
  <section class="box"><h2>{t['note_h']}</h2>{t['note']}</section>
  <section class="box"><h2>{t['parts']}</h2><ol class="plist">{parts}</ol></section>
  <section class="box"><h2>{t['more']}</h2><div class="links">{''.join(f'<a href="{u}">{esc(l)}</a>' for l, u in t['links'])}</div></section>
  <section class="box src"><h2>{t['sources']}</h2><ol>{srcs}</ol><p class="credit">{t['lic']}</p></section>
</div></main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>window.PAL={cfg};</script>
<script type="module" src="/palaces/scene.js"></script>
<footer class="wrap">{U[k]['foot']}</footer>
</body>
</html>
'''

os.makedirs(os.path.join(DIST, 'palaces'), exist_ok=True)
shutil.copy(os.path.join(HERE, 'palace_scene.js'), os.path.join(DIST, 'palaces', 'scene.js'))
for k in ('en', 'id'):
    d = os.path.join(DIST, PATH[k].strip('/')); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(k))
sm = os.path.join(DIST, 'sitemap.xml')
if os.path.exists(sm):
    s = open(sm, encoding='utf-8').read(); s = re.sub(r'<url><loc>[^<]*/(palaces|istana)/[^<]*</loc>.*?</url>\n', '', s)
    s = s.replace('</urlset>', ''.join(f'<url><loc>{BASE}{PATH[k]}</loc><lastmod>2026-12-26</lastmod></url>\n' for k in ('en', 'id')) + '</urlset>')
    open(sm, 'w', encoding='utf-8').write(s)
print('palace: Majapahit 3D page x 2 languages written')
