#!/usr/bin/env python3
"""Write the "About the creator" pages: site/about/index.html (EN) and site/id/about/index.html (ID).
The text is the same as the About page of Alexia's portfolio (alexiabrelieres.framer.website/about),
with an Indonesian translation. Reuses the header and colours of the Downloadables page. build.py calls it."""
import os, html
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
BASE = os.environ.get('BASE', 'https://thecandiatlas.org').rstrip('/')
_src = open(os.path.join(HERE, 'downloads.py'), encoding='utf-8').read().split('\nDLICON')[0]
_g = {'__file__': os.path.join(HERE, 'downloads.py')}
exec(_src, _g)
BASE_CSS, brand, FLAG_EN, FLAG_ID = _g['CSS'], _g['brand'], _g['FLAG_EN'], _g['FLAG_ID']
PORTFOLIO = 'https://alexiabrelieres.framer.website/'
PHOTO = 'https://framerusercontent.com/images/CyIrPcT85mfkke78sxNpKniyo.jpeg?width=784'
CSS = BASE_CSS + r'''
.about{display:grid;grid-template-columns:minmax(220px,320px) 1fr;gap:clamp(24px,4vw,48px);align-items:start;background:var(--card);border:2px solid var(--ink);border-radius:14px;box-shadow:5px 5px 0 var(--ink);padding:clamp(20px,4vw,40px)}
@media(max-width:720px){.about{grid-template-columns:1fr}.about figure{max-width:300px}}
.about figure{margin:0}
.about figure img{width:100%;height:auto;display:block;border:2px solid #2b2833;border-radius:12px;box-shadow:4px 4px 0 #2b2833;background:#f8f5dc;aspect-ratio:392/520;object-fit:cover}
.about h2{font-size:clamp(28px,4.4vw,40px);letter-spacing:-.01em;margin-bottom:14px}
.about p{margin:0 0 16px;font-size:17px;line-height:1.65;max-width:64ch}
.links{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.links a{display:inline-flex;align-items:center;min-height:48px;padding:10px 18px;border:2px solid #2b2833;border-radius:12px;font-weight:800;text-decoration:none;box-shadow:3px 3px 0 #2b2833}
.links .cta{background:#ED6A5A;color:#2b2833}
.links .sec{background:var(--card);color:inherit}
.links a:hover{transform:translate(-1px,-1px);box-shadow:4px 4px 0 #2b2833}
.eyebrow{display:inline-block;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:6px}
'''
T = {
 'en': dict(home='/', here='/about/', other='/id/about/', back='← Back to the atlas', title='About the creator',
   lead='The Candi Atlas is made by Alexia Brelière-Sulistyono, a graphic designer and artist.',
   eyebrow='About', hi='Hi, I’m Alexia 👋', alt='Portrait of Alexia Brelière-Sulistyono',
   paras=[
    'My story starts with a bit of mystery. I was born in 1987 somewhere in Indonesia (exactly where and when is still unknown), and as a baby I was left on the steps of a hospital. From there I went to a local orphanage, where I had the great luck of meeting a Ukrainian-Australian woman who adopted me into her wonderfully mixed family.',
    'I grew up surrounded by creativity. My adoptive father is a traditional dancer and a walking encyclopedia of Javanese arts and history. My adoptive mother was deeply spiritual and always had a handicraft on the go. So it’s no surprise that I started drawing as soon as I could hold a pencil, and I never really stopped.',
    'At 17 I packed my bags for Melbourne to study Fine Art at RMIT, then went on to a Master’s in Arts Management, because I’ve always loved museums and heritage sites. I did my Master’s research at the Royal Court of Solo (Keraton Surakarta Hadiningrat) in Central Java, looking at how ancient and traditional cultures can be preserved for the generations to come.',
    'Later I went back to Indonesia to care for my adoptive mother while she was ill. While I was there, I trained as a traditional Javanese dancer. It was a beautiful way to stay connected to the culture that shaped me.',
    'My art career since then has been wonderfully varied. I’ve worked in galleries, drawn comics for an English-language newspaper in Jakarta, and taught art to children and adults. When I became a mother, I wanted something more stable, and I found it somewhere unexpected: science. The meeting of art and science fascinated me right away. Cells and bacteria are full of intricate, beautiful detail, and there’s no end to the art you can make from them.',
    'Today I live in France with my husband and daughter. I’m a graphic designer at BICO, a Swedish biotech group, and every day I find new ways to make science beautiful. 🔬✨'],
   cta='Get in touch →', work='← All work',
   foot='The Candi Atlas · made by Alexia Brelière-Sulistyono · <a href="/">thecandiatlas.org</a>',
   desc='About Alexia Brelière-Sulistyono, the graphic designer and artist who made The Candi Atlas.'),
 'id': dict(home='/id/', here='/id/about/', other='/about/', back='← Kembali ke atlas', title='Tentang pembuat',
   lead='The Candi Atlas dibuat oleh Alexia Brelière-Sulistyono, seorang desainer grafis dan seniman.',
   eyebrow='Tentang', hi='Hai, saya Alexia 👋', alt='Potret Alexia Brelière-Sulistyono',
   paras=[
    'Kisah saya dimulai dengan sedikit misteri. Saya lahir pada tahun 1987 di suatu tempat di Indonesia (di mana dan kapan tepatnya masih belum diketahui), dan ketika masih bayi saya ditinggalkan di tangga sebuah rumah sakit. Dari sana saya dibawa ke sebuah panti asuhan setempat, dan di sana saya sangat beruntung bertemu dengan seorang perempuan Ukraina-Australia yang mengadopsi saya ke dalam keluarganya yang begitu beragam.',
    'Saya tumbuh dikelilingi kreativitas. Ayah angkat saya adalah seorang penari tradisional dan ensiklopedia berjalan tentang seni dan sejarah Jawa. Ibu angkat saya sangat spiritual dan selalu sedang mengerjakan kerajinan tangan. Jadi tidak heran kalau saya mulai menggambar begitu bisa memegang pensil, dan saya tidak pernah benar-benar berhenti.',
    'Pada usia 17 tahun saya berangkat ke Melbourne untuk belajar Seni Rupa di RMIT, lalu melanjutkan ke S2 Manajemen Seni, karena saya selalu mencintai museum dan situs warisan budaya. Saya melakukan penelitian S2 di Keraton Surakarta Hadiningrat di Solo, Jawa Tengah, tentang bagaimana budaya kuno dan tradisional dapat dilestarikan untuk generasi yang akan datang.',
    'Kemudian saya kembali ke Indonesia untuk merawat ibu angkat saya yang sedang sakit. Selama di sana, saya berlatih menjadi penari tradisional Jawa. Itu cara yang indah untuk tetap terhubung dengan budaya yang membentuk diri saya.',
    'Sejak itu karier seni saya sangat beragam. Saya pernah bekerja di galeri, menggambar komik untuk sebuah surat kabar berbahasa Inggris di Jakarta, dan mengajar seni kepada anak-anak dan orang dewasa. Ketika menjadi ibu, saya menginginkan sesuatu yang lebih stabil, dan saya menemukannya di tempat yang tak terduga: sains. Pertemuan seni dan sains langsung memikat saya. Sel dan bakteri penuh dengan detail yang rumit dan indah, dan seni yang bisa dibuat darinya tidak ada habisnya.',
    'Kini saya tinggal di Prancis bersama suami dan putri saya. Saya bekerja sebagai desainer grafis di BICO, sebuah grup bioteknologi asal Swedia, dan setiap hari saya menemukan cara baru untuk membuat sains menjadi indah. 🔬✨'],
   cta='Hubungi saya →', work='← Semua karya',
   foot='The Candi Atlas · dibuat oleh Alexia Brelière-Sulistyono · <a href="/id/">thecandiatlas.org</a>',
   desc='Tentang Alexia Brelière-Sulistyono, desainer grafis dan seniman yang membuat The Candi Atlas.'),
}
def page(k):
    t = T[k]
    en_href = t['here'] if k == 'en' else t['other']; id_href = t['here'] if k == 'id' else t['other']
    en_cur = 'aria-current="true"' if k == 'en' else ''; id_cur = 'aria-current="true"' if k == 'id' else ''
    paras = ''.join(f'<p>{html.escape(p)}</p>' for p in t['paras'])
    return f'''<!doctype html>
<html lang="{k}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']} · The Candi Atlas</title>
<meta name="description" content="{html.escape(t['desc'])}">
<link rel="canonical" href="{BASE}{t['here']}">
<link rel="alternate" hreflang="en" href="{BASE}/about/"><link rel="alternate" hreflang="id" href="{BASE}/id/about/">
<meta property="og:title" content="{t['title']} · The Candi Atlas"><meta property="og:description" content="{html.escape(t['desc'])}">
<meta property="og:image" content="{PHOTO}"><meta property="og:url" content="{BASE}{t['here']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>{CSS}</style>
</head>
<body>
<div class="band" aria-hidden="true"></div>
<div class="top wrap">
  {brand.format(home=t['home'])}
  <div class="tright"><a class="back" href="{t['home']}">{t['back']}</a>
  <div class="lang" role="group" aria-label="Language / Bahasa"><a href="{en_href}" hreflang="en" lang="en" {en_cur}>{FLAG_EN}<span>EN</span><span class="sr">English</span></a><a href="{id_href}" hreflang="id" lang="id" {id_cur}>{FLAG_ID}<span>ID</span><span class="sr">Bahasa Indonesia</span></a></div></div>
</div>
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><h1>{t['title']}</h1><p>{t['lead']}</p></div>
  <div class="kan"><img src="/kancil/hello.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap">
  <article class="about">
    <figure><img src="{PHOTO}" alt="{html.escape(t['alt'])}" width="392" height="520" loading="lazy"></figure>
    <div><span class="eyebrow">{t['eyebrow']}</span><h2>{t['hi']}</h2>{paras}
      <div class="links"><a class="cta" href="{PORTFOLIO}contact" rel="noopener">{t['cta']}</a><a class="sec" href="{PORTFOLIO}#work" rel="noopener">{t['work']}</a></div>
    </div>
  </article>
</main>
<footer class="wrap">{t['foot']}</footer>
</body>
</html>
'''
for k, out in (('en', 'about/index.html'), ('id', 'id/about/index.html')):
    os.makedirs(os.path.dirname(os.path.join(DIST, out)), exist_ok=True)
    open(os.path.join(DIST, out), 'w', encoding='utf-8').write(page(k))
print('about pages written')
