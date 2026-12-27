#!/usr/bin/env python3
"""Write the blog: site/blog/ (EN) and site/id/blog/ (ID), one page per article, a list page grouped by topic,
share images (site/blog/og/) and netlify/lib/blogposts.mts (the article list the comment functions accept).
Articles live in src/blog_posts.py. Reuses the header and colours of the Downloadables page. build.py calls it."""
import os, re, html, json, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
BASE = os.environ.get('BASE', 'https://thecandiatlas.org').rstrip('/')
sys.path.insert(0, HERE)
import importlib, blog_posts; importlib.reload(blog_posts)
TOPICS, POSTS = blog_posts.TOPICS, blog_posts.POSTS
IMAGES = getattr(blog_posts, 'IMAGES', {})
TOP = {t[0]: t for t in TOPICS}

_src = open(os.path.join(HERE, 'downloads.py'), encoding='utf-8').read().split('\nDLICON')[0]
_g = {'__file__': os.path.join(HERE, 'downloads.py')}
exec(_src, _g)
BASE_CSS, brand, FLAG_EN, FLAG_ID = _g['CSS'], _g['brand'], _g['FLAG_EN'], _g['FLAG_ID']
esc = lambda s: html.escape(s, quote=True)

MONTHS_ID = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
def fdate(d, k):
    y, m, dd = map(int, d.split('-'))
    return f'{dd} {datetime.date(y, m, dd).strftime("%B")} {y}' if k == 'en' else f'{dd} {MONTHS_ID[m - 1]} {y}'
def words(h): return len(re.sub(r'<[^>]+>', ' ', h).split())
def mins(h): return max(2, round(words(h) / 200))

U = {
 'en': dict(home='/', blog='/blog/', back='← Back to the atlas', title='Blog', crumb='Blog',
    lead='Stories, myths and surprises from the world of the candi, for curious grown-ups. Written in English and Indonesian.',
    all='All topics', read='min read', by='By Alexia Brelière-Sulistyono', more='Read the story →', sources='Sources and further reading',
    share='Share this story', copy='Copy link', copied='Link copied!', native='Share…', email='Email',
    comments='Comments', cempty='No comments yet. Be the first to share your thoughts!', cname='Your name or nickname',
    ctext='Your comment', csend='Post comment', csending='Posting…', cthanks='Thank you! Your comment is now on the page.',
    cerr='Sorry, that didn’t work. Please try again in a moment.', cslow='You’ve posted a lot in a short time. Please wait a few minutes.',
    cconsent='I agree that my name and comment will be shown publicly on this page.',
    cnote='Be kind and stay on topic. No email or account needed. Comments appear straight away; anyone can report one, and a reported comment is hidden until it’s checked.',
    report='Report', rwhy='Why are you reporting this comment?', rsend='Send report', rdone='Thanks. This comment is hidden until we check it.',
    reasons=[('offensive', 'Offensive or hateful'), ('spam', 'Spam or advertising'), ('personal', 'Shares someone’s personal details'), ('other', 'Something else')],
    loading='Loading comments…', keep='More stories', tbl='Topics',
    foot='The Candi Atlas · made by Alexia Brelière-Sulistyono · <a href="/">thecandiatlas.org</a>',
    desc='The Candi Atlas blog: stories, myths, travel tips and big questions about the ancient temples of Indonesia.'),
 'id': dict(home='/id/', blog='/id/blog/', back='← Kembali ke atlas', title='Blog', crumb='Blog',
    lead='Cerita, mitos, dan kejutan seputar dunia candi, untuk pembaca dewasa yang penasaran. Ditulis dalam bahasa Indonesia dan Inggris.',
    all='Semua topik', read='menit baca', by='Oleh Alexia Brelière-Sulistyono', more='Baca ceritanya →', sources='Sumber dan bacaan lanjutan',
    share='Bagikan cerita ini', copy='Salin tautan', copied='Tautan tersalin!', native='Bagikan…', email='Email',
    comments='Komentar', cempty='Belum ada komentar. Jadilah yang pertama berbagi pendapat!', cname='Nama atau nama panggilanmu',
    ctext='Komentarmu', csend='Kirim komentar', csending='Mengirim…', cthanks='Terima kasih! Komentarmu sudah tampil di halaman ini.',
    cerr='Maaf, ada yang tidak beres. Coba lagi sebentar lagi, ya.', cslow='Kamu sudah mengirim cukup banyak dalam waktu singkat. Tunggu beberapa menit, ya.',
    cconsent='Saya setuju nama dan komentar saya ditampilkan untuk umum di halaman ini.',
    cnote='Tetap sopan dan sesuai topik. Tidak perlu email atau akun. Komentar langsung tampil; siapa pun bisa melaporkan komentar, dan komentar yang dilaporkan disembunyikan sampai kami periksa.',
    report='Laporkan', rwhy='Kenapa kamu melaporkan komentar ini?', rsend='Kirim laporan', rdone='Terima kasih. Komentar ini disembunyikan sampai kami periksa.',
    reasons=[('offensive', 'Kasar atau penuh kebencian'), ('spam', 'Spam atau iklan'), ('personal', 'Membagikan data pribadi orang lain'), ('other', 'Alasan lain')],
    loading='Memuat komentar…', keep='Cerita lainnya', tbl='Topik',
    foot='The Candi Atlas · dibuat oleh Alexia Brelière-Sulistyono · <a href="/id/">thecandiatlas.org</a>',
    desc='Blog The Candi Atlas: cerita, mitos, tips jalan-jalan, dan pertanyaan besar seputar candi kuno di Indonesia.'),
}
UPD = {'en': 'Updated', 'id': 'Diperbarui'}
def tname(key, k): t = TOP[key]; return t[1] if k == 'en' else t[2]
def purl(p, k): return U[k]['blog'] + (p['slug'] if k == 'en' else p.get('idslug', p['slug'])) + '/'
LINKS = blog_posts.LINKS

def linkify(body, k):
    """Link the first mention of each temple in paragraphs and list items to its atlas page."""
    pre = '/temples/' if k == 'en' else '/id/temples/'
    parts = re.split(r'(<[^>]+>)', body); done = set(); stack = []
    for i, part in enumerate(parts):
        if part.startswith('<'):
            m = re.match(r'<(/?)(\w+)', part)
            if m:
                tag = m.group(2).lower()
                if m.group(1): 
                    if tag in stack: stack.remove(tag)
                elif tag in ('a', 'h2', 'h3', 'aside', 'b'): stack.append(tag)
            continue
        if stack: continue
        spans = []
        for phrase, slug in sorted(LINKS, key=lambda x: -len(x[0])):
            if slug in done: continue
            for m in re.finditer(r'(?<![\w-])' + re.escape(phrase) + r'(?![\w-])', part):
                if all(m.end() <= x or m.start() >= y for x, y, _ in spans):
                    spans.append((m.start(), m.end(), slug)); done.add(slug); break
        for x, y, slug in sorted(spans, reverse=True):
            part = part[:x] + f'<a href="{pre}{slug}/">{part[x:y]}</a>' + part[y:]
        parts[i] = part
    return ''.join(parts)

CSS = BASE_CSS + r'''
.pc .ph.phw{position:relative;height:180px;padding:12px 14px;align-items:flex-start}.pc .ph.phw img.phi{position:absolute;left:0;top:0;width:100%;height:100%;max-width:none;object-fit:cover;margin:0;filter:none}.pc .ph.phw .tpill{position:relative;z-index:1}
.afig{margin:0 0 28px}.abody .afig{margin:30px 0}
.afig img{display:block;width:100%;height:auto;border:2px solid #2b2833;border-radius:14px;box-shadow:3px 3px 0 #2b2833;background:#efe9d8}
.afig figcaption{font-size:14px;line-height:1.45;margin-top:10px;color:#4a4552}.afig figcaption small{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;opacity:.8;margin-top:2px}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 28px}
.chip{font:inherit;font-weight:800;font-size:15px;min-height:44px;padding:8px 16px;border:2px solid #2b2833;border-radius:999px;background:var(--card);color:inherit;cursor:pointer;box-shadow:2px 2px 0 #2b2833;display:inline-flex;align-items:center;gap:8px}
.chip .dot{width:12px;height:12px;border-radius:50%;border:1.5px solid #2b2833;flex:none}
.chip small{font-weight:700;opacity:.7}
.chip[aria-pressed=true]{background:#2b2833;color:#fbfbf5}
.tsec{margin:0 0 40px}.tsec[hidden]{display:none}
.tsec>h2{display:flex;align-items:center;gap:12px;font-size:clamp(24px,3.4vw,32px);margin:0 0 16px}
.tsec>h2 .dot{width:18px;height:18px;border-radius:50%;border:2px solid #2b2833}
.posts{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}
.pc{position:relative;display:flex;flex-direction:column;background:var(--card);border:2px solid #2b2833;border-radius:14px;box-shadow:5px 5px 0 #2b2833;overflow:hidden}
.pc .ph{display:flex;align-items:flex-end;justify-content:space-between;gap:10px;height:120px;padding:12px 14px;border-bottom:2px solid #2b2833}
.pc .ph img{height:108px;width:auto;margin-bottom:-12px;filter:drop-shadow(2px 2px 0 rgba(43,40,51,.25))}
.tpill{display:inline-block;padding:4px 12px;border:2px solid #2b2833;border-radius:999px;font-weight:800;font-size:13px;color:#2b2833;letter-spacing:.02em}
.pc .pb{padding:16px 18px 18px;display:flex;flex-direction:column;gap:8px;flex:1}
.pc h3{font-size:21px;line-height:1.18}
.pc h3 a{text-decoration:none}.pc h3 a::after{content:"";position:absolute;inset:0}
.pc p{margin:0;color:var(--soft);font-size:15px;line-height:1.5}
.pc .meta{margin-top:auto;font-size:13px;font-weight:700;color:var(--soft)}
.pc:hover{transform:translate(-1px,-1px);box-shadow:6px 6px 0 #2b2833}
.pc:focus-within{outline:3px solid var(--coral);outline-offset:3px}
.crumb{font-size:14px;font-weight:700;margin:0 0 10px}.crumb a{color:inherit}
.art{max-width:760px;margin:0 auto}
.abody{background:var(--card);border:2px solid #2b2833;border-radius:14px;box-shadow:5px 5px 0 #2b2833;padding:clamp(20px,4.5vw,44px);margin-bottom:28px}
.abody p,.abody li{font-size:18px;line-height:1.7}
.abody p{margin:0 0 18px}
.abody h2{font-size:clamp(23px,3.2vw,28px);margin:34px 0 12px;line-height:1.2}
.abody ul{padding-left:22px;margin:0 0 18px}.abody li{margin-bottom:8px}
.abody .ks{display:block;margin:26px 0;padding:16px 18px 16px 76px;background:#F4F1BB;color:#2b2833;border:2px solid #2b2833;border-radius:14px;box-shadow:3px 3px 0 #2b2833;font-size:17px;line-height:1.55;position:relative;min-height:84px}
.abody .ks::before{content:"";position:absolute;left:10px;top:12px;width:58px;height:58px;background:url(/kancil/wow.webp) center/contain no-repeat}
.abody .ks b{display:block;font-size:13px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:2px}
.ameta{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:14px;font-weight:700;color:#5D576B;margin-top:14px}
.dek{font-size:clamp(17px,2.2vw,20px);line-height:1.5;margin:12px 0 0}
.box{background:var(--card);border:2px solid #2b2833;border-radius:14px;box-shadow:4px 4px 0 #2b2833;padding:20px 22px;margin-bottom:24px}
.box h2{font-size:22px;margin:0 0 12px}
.src ol{margin:0;padding-left:20px}.src li{margin:0 0 6px;font-size:15px}.src a{word-break:break-word}
.sh{display:flex;flex-wrap:wrap;gap:10px}
.sh a,.sh button{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 14px;border:2px solid #2b2833;border-radius:999px;background:var(--card);color:inherit;font:inherit;font-weight:800;font-size:14px;text-decoration:none;cursor:pointer;box-shadow:2px 2px 0 #2b2833}
.sh a:hover,.sh button:hover{background:#F4F1BB;color:#2b2833}
.sh svg{width:18px;height:18px;flex:none}
.sh .nat[hidden]{display:none}
.shmsg{min-height:1.4em;margin:10px 0 0;font-weight:700;font-size:14px}
.cl{list-style:none;margin:0 0 18px;padding:0;display:grid;gap:12px}
.cl li{border:2px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--bg)}
.cl .who{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px;margin-bottom:4px}
.cl .who b{font-size:16px}.cl .who time{font-size:13px;color:var(--soft)}
.cl .tx{white-space:pre-line;overflow-wrap:anywhere;font-size:16px;line-height:1.55}
.cl .rp{margin-left:auto;font:inherit;font-size:13px;font-weight:700;background:none;border:0;color:var(--soft);text-decoration:underline;cursor:pointer;min-height:32px}
.rf{margin-top:10px;display:grid;gap:8px}.rf select{font:inherit;min-height:40px;border:2px solid #2b2833;border-radius:8px;padding:4px 8px;background:var(--card);color:inherit}
.cform{display:grid;gap:12px}
.cform label{font-weight:700;font-size:15px;display:grid;gap:6px}
.cform input[type=text],.cform textarea{font:inherit;font-size:16px;border:2px solid #2b2833;border-radius:10px;padding:10px 12px;background:var(--card);color:inherit;width:100%}
.cform textarea{min-height:120px;resize:vertical}
.cform .ck{display:flex;gap:10px;align-items:flex-start;font-weight:600}.cform .ck input{width:22px;height:22px;margin-top:2px;flex:none}
.cform .hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.btn{justify-self:start;font:inherit;font-weight:800;min-height:48px;padding:10px 20px;border:2px solid #2b2833;border-radius:999px;background:#ED6A5A;color:#2b2833;box-shadow:3px 3px 0 #2b2833;cursor:pointer}
.btn:disabled{opacity:.6;cursor:wait}
.cnote{font-size:14px;color:var(--soft);margin:0;border:0;padding:0;background:none}
.cmsg{font-weight:700;min-height:1.4em;margin:0}
.count{font-size:15px;color:var(--soft);font-weight:700;margin-left:6px}
@media(max-width:560px){.abody p,.abody li{font-size:17px}}
'''

ICON = {
 'fb': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.5 1.49-3.89 3.78-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56V12h2.78l-.44 2.89h-2.34v6.99A10 10 0 0 0 22 12z"/></svg>',
 'x': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.75 3h3.07l-6.7 7.66L22 21h-6.17l-4.83-6.32L5.47 21H2.4l7.17-8.2L2 3h6.33l4.37 5.78zm-1.08 16.18h1.7L7.4 4.73H5.58z"/></svg>',
 'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3 .78.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.25-.12-1.46-.72-1.69-.8-.23-.08-.39-.12-.56.12-.16.25-.64.8-.78.96-.14.17-.29.19-.53.06a6.7 6.7 0 0 1-3.3-2.9c-.25-.43.25-.4.71-1.33.08-.16.04-.3-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.41-.56-.42h-.48a.92.92 0 0 0-.66.31 2.8 2.8 0 0 0-.87 2.07 4.85 4.85 0 0 0 1.02 2.58 11.1 11.1 0 0 0 4.24 3.75c1.58.68 2.2.74 2.99.62.48-.07 1.46-.6 1.67-1.18.2-.58.2-1.07.14-1.18-.06-.1-.22-.16-.47-.28z"/></svg>',
 'li': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05a3.75 3.75 0 0 1 3.37-1.85c3.6 0 4.27 2.37 4.27 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56zM22.22 0H1.77A1.75 1.75 0 0 0 0 1.73v20.54A1.75 1.75 0 0 0 1.77 24h20.45A1.76 1.76 0 0 0 24 22.27V1.73A1.76 1.76 0 0 0 22.22 0z"/></svg>',
 'pi': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.64 19.31c-.09-.79-.17-2 .03-2.86l1.18-5s-.3-.6-.3-1.49c0-1.4.81-2.44 1.82-2.44.86 0 1.27.64 1.27 1.41 0 .86-.55 2.15-.83 3.34-.24 1 .5 1.81 1.48 1.81 1.78 0 3.15-1.88 3.15-4.59 0-2.4-1.72-4.08-4.18-4.08-2.85 0-4.52 2.13-4.52 4.34 0 .86.33 1.78.74 2.28.08.1.09.19.07.29l-.28 1.13c-.04.18-.15.22-.33.13-1.25-.58-2.03-2.4-2.03-3.87 0-3.15 2.29-6.04 6.6-6.04 3.46 0 6.16 2.47 6.16 5.77 0 3.44-2.17 6.21-5.18 6.21-1.01 0-1.96-.53-2.29-1.15l-.62 2.38c-.23.87-.84 1.96-1.25 2.62A10 10 0 1 0 12 2z"/></svg>',
 'em': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 'cp': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1"/><path d="M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1"/></svg>',
 'sh': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 14v6h14v-6"/></svg>',
}

def head(k, title, desc, here, other, og, extra='', ogt=''):
    t = U[k]
    en_href = here if k == 'en' else other; id_href = here if k == 'id' else other
    return f'''<!doctype html>
<html lang="{k}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}{here}">
<link rel="alternate" hreflang="en" href="{BASE}{en_href}"><link rel="alternate" hreflang="id" href="{BASE}{id_href}">
<meta property="og:type" content="{'article' if extra else 'website'}"><meta property="og:site_name" content="The Candi Atlas">
<meta property="og:title" content="{esc(ogt or title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{BASE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{BASE}{here}"><meta property="og:locale" content="{'en_GB' if k == 'en' else 'id_ID'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="The Candi Atlas blog" href="{BASE}{t['blog']}feed.xml">
{extra}<style>{CSS}</style>
</head>
<body>
<div class="band" aria-hidden="true"></div>
<div class="top wrap">
  {brand.format(home=t['home'])}
  <div class="tright"><a class="back" href="{t['home']}">{t['back']}</a>
  <div class="lang" role="group" aria-label="Language / Bahasa"><a href="{en_href}" hreflang="en" lang="en" {'aria-current="true"' if k == 'en' else ''}>{FLAG_EN}<span>EN</span><span class="sr">English</span></a><a href="{id_href}" hreflang="id" lang="id" {'aria-current="true"' if k == 'id' else ''}>{FLAG_ID}<span>ID</span><span class="sr">Bahasa Indonesia</span></a></div></div>
</div>'''

SEE = {'roro-jonggrang-prambanan': {
  'en': '<section class="box"><h2>See the real stones</h2><p>The Ramayana is carved all around the Shiva temple at Prambanan. Tap the reliefs and follow the story: <a href="/reliefs/ramayana-prambanan/" style="font-weight:800;color:inherit">The Ramayana in stone →</a></p></section>',
  'id': '<section class="box"><h2>Lihat batunya langsung</h2><p>Kisah Ramayana terpahat mengelilingi Candi Siwa di Prambanan. Sentuh reliefnya dan ikuti ceritanya: <a href="/id/relief/ramayana-prambanan/" style="font-weight:800;color:inherit">Ramayana di dinding batu →</a></p></section>'}}
ILBL = {'en': 'Illustration · The Candi Atlas', 'id': 'Ilustrasi · The Candi Atlas'}
PLBL = {'en': 'Photo', 'id': 'Foto'}
def make_images():
    """Web copies of the article pictures: <name>-1536.webp, -768.webp and a 1200x630 share picture."""
    from PIL import Image
    src = os.path.join(HERE, 'blog_img'); outd = os.path.join(DIST, 'blog', 'img'); os.makedirs(outd, exist_ok=True)
    for slug, im in IMAGES.items():
        for d in [im['hero']] + im.get('inside', []):
            f = os.path.join(src, d['file'] + '.png'); img = Image.open(f).convert('RGB'); d['size'] = img.size
            for w in (1536, 768):
                o = os.path.join(outd, f"{d['file']}-{w}.webp")
                if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f):
                    r = img if img.width <= w else img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
                    r.save(o, 'WEBP', quality=80, method=6)
        f = os.path.join(src, im['hero']['file'] + '.png'); o = os.path.join(outd, im['hero']['file'] + '-share.jpg')
        if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f):
            img = Image.open(f).convert('RGB'); W, H = img.size; ch = round(W * 630 / 1200)
            if ch > H: cw = round(H * 1200 / 630); img = img.crop(((W - cw) // 2, 0, (W - cw) // 2 + cw, H))
            else: y = round((H - ch) * im['hero'].get('focus', .5)); img = img.crop((0, y, W, y + ch))
            img.resize((1200, 630), Image.LANCZOS).save(o, 'JPEG', quality=86, optimize=True, progressive=True)

def figure(d, k, hero=False):
    w, h = d['size']; w1 = min(w, 1536); h1 = round(h * w1 / w)
    srcset = f"/blog/img/{d['file']}-768.webp 768w, /blog/img/{d['file']}-1536.webp {w1}w"
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    cap = d.get('c' + k, '')
    small = f' style="max-width:{w1}px;margin:0 auto"' if w1 < 700 else ' style="max-width:540px;margin-left:auto;margin-right:auto"' if h > w else ''
    return (f'<figure class="afig"{small}><img src="/blog/img/{d["file"]}-1536.webp" srcset="{srcset}" sizes="(max-width:800px) 100vw, 760px" '
            f'width="{w1}" height="{h1}" alt="{esc(d[k])}" {load} decoding="async">'
            f'<figcaption>{esc(cap)}<small>{PLBL[k] if d.get("label") == "photo" else ILBL[k]}</small></figcaption></figure>')

def place_inside(body, slug, k):
    for d in sorted(IMAGES.get(slug, {}).get('inside', []), key=lambda d: -d['before']):
        pos = [m.start() for m in re.finditer(r'<h2[ >]', body)]
        at = pos[d['before']] if d['before'] < len(pos) else len(body)
        body = body[:at] + figure(d, k) + '\n' + body[at:]
    return body

def focus(p):
    y = IMAGES[p['slug']]['hero'].get('focus')
    return '' if y is None else f' style="object-position:50% {round(y * 100)}%"'

def card(p, k):
    a = p[k]; col = TOP[p['topic']][3]
    return (f'<article class="pc"><div class="ph{" phw" if p["slug"] in IMAGES else ""}" style="background:{col}"><span class="tpill" style="background:#fbfbf5">{esc(tname(p["topic"], k))}</span>'
            + (f'<img class="phi" src="/blog/img/{IMAGES[p["slug"]]["hero"]["file"]}-768.webp" alt="" width="768" height="512" loading="lazy"{focus(p)}>' if p['slug'] in IMAGES else f'<img src="/kancil/{p["kancil"]}.webp" alt="" width="120" height="120" loading="lazy">') + '</div>'
            f'<div class="pb"><h3><a href="{purl(p, k)}">{esc(a["title"])}</a></h3><p>{esc(a["dek"])}</p>'
            f'<span class="meta">{fdate(p["date"], k)} · {mins(a["body"])} {U[k]["read"]}</span></div></article>')

def index(k):
    t = U[k]; other = U['id' if k == 'en' else 'en']['blog']
    counts = {key: sum(p['topic'] == key for p in POSTS) for key, *_ in TOPICS}
    chips = f'<button type="button" class="chip" data-t="all" aria-pressed="true">{t["all"]} <small>{len(POSTS)}</small></button>' + ''.join(
        f'<button type="button" class="chip" data-t="{key}" aria-pressed="false"><span class="dot" style="background:{col}"></span>{esc(en if k == "en" else idn)} <small>{counts[key]}</small></button>'
        for key, en, idn, col in TOPICS if counts[key])
    secs = ''
    for key, en, idn, col in TOPICS:
        ps = sorted([p for p in POSTS if p['topic'] == key], key=lambda p: (p['date'], POSTS.index(p)), reverse=True)
        if not ps: continue
        secs += f'<section class="tsec" id="{key}" data-t="{key}"><h2><span class="dot" style="background:{col}"></span>{esc(en if k == "en" else idn)}</h2><div class="posts">{"".join(card(p, k) for p in ps)}</div></section>'
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "The Candi Atlas blog", "url": BASE + t['blog'], "inLanguage": k,
          "blogPost": [{"@type": "BlogPosting", "headline": p[k]['title'], "url": BASE + purl(p, k), "datePublished": p['date']} for p in POSTS]}
    js = '''<script>{const cs=[...document.querySelectorAll(".chip")],ss=[...document.querySelectorAll(".tsec")];
function show(t){cs.forEach(c=>c.setAttribute("aria-pressed",c.dataset.t===t));ss.forEach(s=>s.hidden=t!=="all"&&s.dataset.t!==t)}
cs.forEach(c=>c.onclick=()=>{show(c.dataset.t);history.replaceState(null,"",c.dataset.t==="all"?location.pathname:"#"+c.dataset.t)});
const h=location.hash.slice(1);if(cs.some(c=>c.dataset.t===h))show(h)}</script>'''
    return head(k, t['title'] + ' · The Candi Atlas', t['desc'], t['blog'], other, f'/blog/og/blog-{k}.png') + f'''
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><h1>{t['title']}</h1><p>{t['lead']}</p></div>
  <div class="kan"><img src="/kancil/point.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap">
  <div class="chips" role="group" aria-label="{t['tbl']}">{chips}</div>
  {secs}
</main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{js}
<footer class="wrap">{t['foot']}</footer>
</body>
</html>
'''

def article(p, k):
    t = U[k]; a = p[k]; ok = 'id' if k == 'en' else 'en'
    here, other = purl(p, k), purl(p, ok)
    col = TOP[p['topic']][3]
    url = BASE + here
    im = IMAGES.get(p['slug'])
    og = f'/blog/img/{im["hero"]["file"]}-share.jpg' if im else f'/blog/og/{p["slug"]}-{k}.png'
    q = lambda s: html.escape(__import__('urllib.parse').parse.quote(s, safe=''))
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in a['sources'])
    share = (f'<a href="https://www.facebook.com/sharer/sharer.php?u={q(url)}" target="_blank" rel="noopener">{ICON["fb"]}Facebook</a>'
             f'<a href="https://wa.me/?text={q(a["title"] + " " + url)}" target="_blank" rel="noopener">{ICON["wa"]}WhatsApp</a>'
             f'<a href="https://twitter.com/intent/tweet?url={q(url)}&amp;text={q(a["title"])}" target="_blank" rel="noopener">{ICON["x"]}X</a>'
             f'<a href="https://www.pinterest.com/pin/create/button/?url={q(url)}&amp;media={q(BASE + og)}&amp;description={q(a["title"])}" target="_blank" rel="noopener">{ICON["pi"]}Pinterest</a>'
             f'<a href="https://www.linkedin.com/sharing/share-offsite/?url={q(url)}" target="_blank" rel="noopener">{ICON["li"]}LinkedIn</a>'
             f'<a href="mailto:?subject={q(a["title"])}&amp;body={q(a["dek"] + " " + url)}">{ICON["em"]}{t["email"]}</a>'
             f'<button type="button" class="cpy">{ICON["cp"]}{t["copy"]}</button>'
             f'<button type="button" class="nat" hidden>{ICON["sh"]}{t["native"]}</button>')
    others = [x for x in POSTS if x['slug'] != p['slug']]
    others = sorted(others, key=lambda x: (x['topic'] != p['topic'], x['date']))[:3]
    reasons = ''.join(f'<option value="{v}">{esc(l)}</option>' for v, l in t['reasons'])
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a['title'], "description": a['dek'], "inLanguage": k,
          "datePublished": p['date'], "dateModified": p.get('updated', p['date']), "image": ([BASE + f'/blog/img/{im["hero"]["file"]}-1536.webp', BASE + og] if im else BASE + og), "url": url, "mainEntityOfPage": url,
          "author": {"@type": "Person", "name": "Alexia Brelière-Sulistyono", "url": BASE + ('/about/' if k == 'en' else '/id/about/')},
          "publisher": {"@type": "Organization", "name": "The Candi Atlas", "url": BASE + '/'},
          "license": "https://creativecommons.org/licenses/by-nc/4.0/", "articleSection": tname(p['topic'], k)}
    cfg = json.dumps(dict(post=p['slug'], lang=k, url=url, title=a['title'], t={x: t[x] for x in
        ('cempty', 'csending', 'csend', 'cthanks', 'cerr', 'cslow', 'report', 'rwhy', 'rsend', 'rdone', 'copied')}, reasons=t['reasons']), ensure_ascii=False)
    upd = p.get('updated', p['date'])
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "The Candi Atlas", "item": BASE + t['home']},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + t['blog']},
        {"@type": "ListItem", "position": 3, "name": tname(p['topic'], k), "item": BASE + t['blog'] + '#' + p['topic']},
        {"@type": "ListItem", "position": 4, "name": a['title'], "item": url}]}
    return head(k, a.get('seo', a['title']), a['dek'], here, other, og,
                f'<meta property="article:published_time" content="{p["date"]}"><meta property="article:modified_time" content="{upd}"><meta property="article:section" content="{esc(tname(p["topic"], k))}">\n'
                f'<script type="application/ld+json">{json.dumps(crumb, ensure_ascii=False)}</script>\n', ogt=a['title']) + f'''
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><p class="crumb"><a href="{t['blog']}">{t['crumb']}</a> › <a href="{t['blog']}#{p['topic']}">{esc(tname(p['topic'], k))}</a></p>
  <span class="tpill" style="background:{col}">{esc(tname(p['topic'], k))}</span>
  <h1 style="margin-top:12px">{esc(a['title'])}</h1><p class="dek">{esc(a['dek'])}</p>
  <div class="ameta"><span>{t['by']}</span><span>{fdate(p['date'], k)}</span>{f'<span>{UPD[k]} {fdate(upd, k)}</span>' if upd != p['date'] else ''}<span>{mins(a['body'])} {t['read']}</span></div></div>
  <div class="kan"><img src="/kancil/{p['kancil']}.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap"><div class="art">
  {figure(im['hero'], k, True) if im else ''}<article class="abody">{place_inside(linkify(a['body'].strip(), k), p['slug'], k)}</article>
  {SEE.get(p['slug'], {}).get(k, '')}<section class="box src"><h2>{t['sources']}</h2><ol>{srcs}</ol></section>
  <section class="box" aria-labelledby="shh"><h2 id="shh">{t['share']}</h2><div class="sh">{share}</div><p class="shmsg" role="status"></p></section>
  <section class="box" id="comments" aria-labelledby="cmh"><h2 id="cmh">{t['comments']}<span class="count" id="ccount"></span></h2>
    <ul class="cl" id="clist"><li class="cnote">{t['loading']}</li></ul>
    <form class="cform" id="cform" novalidate>
      <label>{t['cname']}<input type="text" name="name" maxlength="60" required autocomplete="nickname"></label>
      <label>{t['ctext']}<textarea name="text" maxlength="1500" required></textarea></label>
      <div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <label class="ck"><input type="checkbox" name="consent" value="yes" required><span>{t['cconsent']}</span></label>
      <p class="cnote">{t['cnote']}</p>
      <button class="btn" type="submit">{t['csend']}</button>
      <p class="cmsg" id="cmsg" role="status" aria-live="polite"></p>
    </form>
  </section>
</div>
  <section class="tsec"><h2>{t['keep']}</h2><div class="posts">{''.join(card(x, k) for x in others)}</div></section>
</main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>window.BLOG={cfg};</script>
<script>{JS}</script>
<footer class="wrap">{t['foot']}</footer>
</body>
</html>
'''

JS = r'''(()=>{const B=window.BLOG,T=B.t,$=s=>document.querySelector(s);
const msg=$(".shmsg");$(".cpy").onclick=async()=>{try{await navigator.clipboard.writeText(B.url);msg.textContent=T.copied}catch(e){prompt("",B.url)}};
const nat=$(".nat");if(navigator.share){nat.hidden=false;nat.onclick=()=>navigator.share({title:B.title,url:B.url}).catch(()=>{})}
const list=$("#clist"),cnt=$("#ccount"),loc=B.lang==="id"?"id-ID":"en-GB";
function item(c){const li=document.createElement("li"),w=document.createElement("div"),b=document.createElement("b"),tm=document.createElement("time"),r=document.createElement("button"),tx=document.createElement("div");
w.className="who";b.textContent=c.name;tm.dateTime=c.created;tm.textContent=new Date(c.created).toLocaleDateString(loc,{day:"numeric",month:"long",year:"numeric"});
r.type="button";r.className="rp";r.textContent=T.report;tx.className="tx";tx.textContent=c.text;w.append(b,tm,r);li.append(w,tx);
r.onclick=()=>{if(li.querySelector(".rf"))return;const f=document.createElement("form"),l=document.createElement("label"),s=document.createElement("select"),bt=document.createElement("button");
f.className="rf";l.textContent=T.rwhy;B.reasons.forEach(([v,t])=>{const o=document.createElement("option");o.value=v;o.textContent=t;s.append(o)});l.append(s);bt.className="btn";bt.type="submit";bt.textContent=T.rsend;f.append(l,bt);li.append(f);
f.onsubmit=async e=>{e.preventDefault();bt.disabled=true;try{await fetch("/api/comments/report",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({post:B.post,id:c.id,reason:s.value})})}catch(e){}
li.replaceChildren();const p=document.createElement("p");p.className="cnote";p.textContent=T.rdone;li.append(p)}};return li}
function count(){const n=list.querySelectorAll("li .tx").length;cnt.textContent=n?"("+n+")":""}
function empty(){list.replaceChildren();const p=document.createElement("li");p.className="cnote";p.textContent=T.cempty;list.append(p)}
fetch("/api/comments/list?post="+encodeURIComponent(B.post)).then(r=>r.ok?r.json():[]).then(a=>{if(!a.length)return empty();list.replaceChildren(...a.map(item));count()}).catch(empty);
const f=$("#cform"),E=f.elements,m=$("#cmsg"),btn=f.querySelector("button[type=submit]");
f.onsubmit=async e=>{e.preventDefault();m.textContent="";if(!f.reportValidity())return;btn.disabled=true;btn.textContent=T.csending;
try{const r=await fetch("/api/comments",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({post:B.post,lang:B.lang,name:E.name.value,text:E.text.value,website:E.website.value,consent:E.consent.checked?"yes":""})});
if(r.status===429){m.textContent=T.cslow}else{const j=await r.json().catch(()=>({}));if(!r.ok||!j.ok)throw 0;
if(j.comment){if(!list.querySelector(".tx"))list.replaceChildren();list.append(item(j.comment));count()}E.text.value="";m.textContent=T.cthanks}}catch(e){m.textContent=T.cerr}
btn.disabled=false;btn.textContent=T.csend}})()'''

# ---------- share images (1200x630) ----------
def og_images():
    from PIL import Image, ImageDraw, ImageFont
    FD = '/usr/share/fonts/opentype/inter/'
    F = lambda w, s: ImageFont.truetype(FD + w, s)
    outd = os.path.join(DIST, 'blog', 'og'); os.makedirs(outd, exist_ok=True)
    def wrap(txt, font, maxw):
        ws, ls, cur = txt.split(), [], ''
        for w in ws:
            tt = (cur + ' ' + w).strip()
            if font.getlength(tt) <= maxw: cur = tt
            else: ls.append(cur); cur = w
        return ls + [cur]
    def make(path, pill, pillcol, title, kan, foot):
        im = Image.new('RGB', (1200, 630), '#E6EBE0'); d = ImageDraw.Draw(im)
        # kawung band
        d.rectangle((0, 0, 1200, 26), fill='#F4F1BB')
        for x in range(0, 1200, 26):
            d.ellipse((x + 4, 4, x + 22, 22), outline='#ED6A5A', width=3)
        d.line((0, 26, 1200, 26), fill='#2b2833', width=3)
        d.rounded_rectangle((58, 72, 1142, 560), 28, fill='#2b2833')
        d.rounded_rectangle((48, 62, 1132, 550), 28, fill='#fbfbf5', outline='#2b2833', width=4)
        fp = F('Inter-ExtraBold.otf', 28); pw = fp.getlength(pill)
        d.rounded_rectangle((92, 104, 92 + pw + 44, 156), 26, fill=pillcol, outline='#2b2833', width=3)
        d.text((114, 112), pill, font=fp, fill='#2b2833')
        size = 64
        while True:
            ft = F('Inter-ExtraBold.otf', size); ls = wrap(title, ft, 720)
            if len(ls) <= 4 or size < 44: break
            size -= 4
        y = 186
        for l in ls[:5]:
            d.text((92, y), l, font=ft, fill='#2b2833'); y += int(size * 1.12)
        d.text((92, 498), foot, font=F('Inter-Bold.otf', 26), fill='#5D576B')
        k = Image.open(os.path.join(DIST, 'kancil', kan + '.webp')).convert('RGBA')
        k.thumbnail((330, 420)); im.paste(k, (1150 - k.width - 20, 560 - k.height - 10), k)
        im.save(path, optimize=False)
    for p in POSTS:
        for k in ('en', 'id'):
            make(os.path.join(outd, f'{p["slug"]}-{k}.png'), tname(p['topic'], k), TOP[p['topic']][3], p[k]['title'], p['kancil'],
                 'thecandiatlas.org · Blog' if k == 'en' else 'thecandiatlas.org/id · Blog')
    make(os.path.join(outd, 'blog-en.png'), 'Blog', '#ED6A5A', 'Stories, myths and surprises from the ancient temples of Indonesia', 'point', 'thecandiatlas.org/blog')
    make(os.path.join(outd, 'blog-id.png'), 'Blog', '#ED6A5A', 'Cerita, mitos, dan kejutan dari candi-candi kuno Indonesia', 'point', 'thecandiatlas.org/id/blog')

def feed(k):
    t = U[k]; items = ''
    for p in sorted(POSTS, key=lambda p: p['date'], reverse=True):
        d = datetime.date(*map(int, p['date'].split('-')))
        items += (f'<item><title>{esc(p[k]["title"])}</title><link>{BASE}{purl(p, k)}</link><guid>{BASE}{purl(p, k)}</guid>'
                  f'<pubDate>{d.strftime("%a, %d %b %Y")} 08:00:00 +0000</pubDate><description>{esc(p[k]["dek"])}</description></item>')
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>The Candi Atlas blog</title><link>{BASE}{t["blog"]}</link>'
            f'<description>{esc(t["desc"])}</description><language>{k}</language>{items}</channel></rss>\n')

make_images()
for k, pre in (('en', ''), ('id', 'id/')):
    d = os.path.join(DIST, pre + 'blog'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(index(k))
    open(os.path.join(d, 'feed.xml'), 'w', encoding='utf-8').write(feed(k))
    for p in POSTS:
        name = p['slug'] if k == 'en' else p.get('idslug', p['slug'])
        os.makedirs(os.path.join(d, name), exist_ok=True)
        open(os.path.join(d, name, 'index.html'), 'w', encoding='utf-8').write(article(p, k))
og_images()

import shutil
red = []
for p in POSTS:
    if p.get('idslug') and p['idslug'] != p['slug']:
        old = os.path.join(DIST, 'id', 'blog', p['slug'])
        if os.path.isdir(old): shutil.rmtree(old)
        red.append(f"/id/blog/{p['slug']}/  /id/blog/{p['idslug']}/  301")
        red.append(f"/id/blog/{p['slug']}  /id/blog/{p['idslug']}/  301")
rf = os.path.join(DIST, '_redirects')
keep = [l for l in (open(rf, encoding='utf-8').read().splitlines() if os.path.exists(rf) else []) if not l.startswith('/id/blog/')]
open(rf, 'w', encoding='utf-8').write('\n'.join(keep + red) + '\n')

# the article list the comment functions accept
lib = os.path.join(HERE, '..', 'netlify', 'lib', 'blogposts.mts')
open(lib, 'w', encoding='utf-8').write('// Written by src/blog.py: blog articles that accept comments (slug -> English title).\n'
    'export const POSTS: Record<string, string> = ' + json.dumps({p['slug']: p['en']['title'] for p in POSTS}, ensure_ascii=False, indent=1) + ';\n')

# sitemap
sm = os.path.join(DIST, 'sitemap.xml')
if os.path.exists(sm):
    s = open(sm, encoding='utf-8').read(); s = re.sub(r'<url><loc>[^<]*/blog/[^<]*</loc>.*?</url>\n', '', s)
    today = datetime.date.today().isoformat(); add = ''
    for k in ('en', 'id'):
        add += f'<url><loc>{BASE}{U[k]["blog"]}</loc><lastmod>{today}</lastmod></url>\n'
        add += ''.join(f'<url><loc>{BASE}{purl(p, k)}</loc><lastmod>{p["date"]}</lastmod></url>\n' for p in POSTS)
    open(sm, 'w', encoding='utf-8').write(s.replace('</urlset>', add + '</urlset>'))
print(f'blog: {len(POSTS)} articles x 2 languages written')
