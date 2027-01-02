#!/usr/bin/env python3
"""The "Latest updates" panel on the two home pages, just under "Follow The Candi Atlas".
Blog articles (blog_posts.py) and relief stories (reliefs_data.py) join by themselves, with their own date.
Downloads, 3D models and other new pages: add one line at the TOP of OTHER, with the publishing day.
Called at the very end of src/i18n/build.py."""
import os, sys, html, datetime
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
import blog_posts as B, reliefs_data as R

# date, type (dl / 3d / page), link EN, link ID, title EN, title ID, picture (in site/, {k} = en or id), PDFs it covers
OTHER = [
 ('2027-01-02', 'dl', '/downloads/#phone', '/id/downloads/#phone', 'Five watercolour phone wallpapers: Borobudur, Prambanan, Bali, Trowulan and Singosari', 'Lima wallpaper ponsel bergaya cat air: Borobudur, Prambanan, Bali, Trowulan, dan Singosari', 'downloads/phone-wallpapers/thumb-update.webp', []),
 ('2027-01-01', 'dl', '/downloads/#ebooks', '/id/downloads/#ebooks', 'Dancing in Stone: a new ebook about the dancers and musicians on Java’s temple walls', 'Tarian di Dinding Candi: e-book baru tentang penari dan pemain musik di dinding candi Jawa', 'downloads/cover5-{k}.webp', ['Dancing-in', 'Tarian-di']),
 ('2027-01-01', 'dl', '/downloads/#wallpapers', '/id/downloads/#wallpapers', 'Seven desktop wallpapers: Trowulan, Bali, Muara Takus, Kalimantan and all of Indonesia', 'Tujuh wallpaper desktop: Trowulan, Bali, Muara Takus, Kalimantan, dan seluruh Indonesia', 'downloads/wallpapers/thumb-trowulan-light.webp', []),
 ('2027-01-01', 'dl', '/downloads/#ebooks', '/id/downloads/#ebooks', 'Queens of Majapahit: a new ebook about Gayatri, Tribhuwana and the other royal women', 'Para Ratu Majapahit: e-book baru tentang Gayatri, Tribhuwana, dan para perempuan istana lainnya', 'downloads/cover4-{k}.webp', ['Queens-of', 'Para-Ratu']),
 ('2026-12-28', 'dl', '/downloads/#posters', '/id/downloads/#posters', 'Three Majapahit posters: the giant ship, daily life and clothes', 'Tiga poster Majapahit: kapal jung, kehidupan sehari-hari, dan pakaian', 'downloads/daily-life-thumb-{k}.webp', ['Jung-Jawa', 'Daily-Life', 'Kehidupan-Sehari', 'What-People-Wore', 'Pakaian-Orang']),
 ('2026-12-27', 'dl', '/downloads/#mini', '/id/downloads/#mini', 'Taken: how the gods of Java’s temples were lost, and how some came home', 'Yang Hilang dari Candi: bagaimana arca-arca di Jawa lenyap, dan sebagian pulang', 'downloads/mini-taken-{k}.webp', ['Taken', 'Yang-Hilang']),
 ('2026-12-27', 'dl', '/downloads/#posters', '/id/downloads/#posters', 'Two posters: the Rajasa family tree and the kings of Sriwijaya', 'Dua poster: silsilah wangsa Rajasa dan raja-raja Sriwijaya', 'downloads/rajasa-thumb-{k}.webp', ['Rajasa', 'Silsilah', 'Kings-of-Sriwijaya', 'Raja-Raja']),
 ('2026-12-27', 'dl', '/downloads/#mini', '/id/downloads/#mini', 'Three mini books: reading a temple, a day in Trowulan, who’s who in stone', 'Tiga buku mini: membaca candi, sehari di Trowulan, kenalan dengan arca', 'downloads/mini-who-{k}.webp', ['How-to-Read', 'Cara-Membaca', 'One-Day-in', 'Sehari-di', 'Whos-Who', 'Kenalan']),
 ('2026-12-26', '3d', '/3d/', '/id/3d/', 'Walk around ancient Java and Sumatra in 3D', 'Jelajahi Jawa dan Sumatra kuno dalam 3D', 'blog/img/lost-palace-1-768.webp', []),
 ('2026-12-26', 'dl', '/downloads/#activity', '/id/downloads/#activity', 'Build Your Own Kingdom, an activity book for ages 8 to 12', 'Ayo Bangun Kerajaanmu!, buku aktivitas untuk usia 8–12 tahun', 'downloads/kingdom-cover-{k}.webp', ['Build-Your-Own', 'Ayo-Bangun']),
 ('2026-12-26', 'dl', '/downloads/#craft', '/id/downloads/#craft', 'Eight temple bookmarks to cut and fold', 'Delapan pembatas buku candi untuk digunting dan dilipat', 'downloads/bookmarks-cover-{k}.webp', ['Candi-Atlas-Bookmarks', 'Candi-Atlas-Pembatas']),
]
# downloads from before this panel existed
OLD = ['Ancient-Temples', 'Ayo-Membuat', 'Bagaimana', 'Build-a-Candi', 'Candi-Candi', 'Candi-Word', 'Colour-the', 'How-the-Temples', 'Kancil', 'Kartu-Kata', 'Kisah-di', 'Mewarnai', 'Peta-', 'Stories-in', 'Temples-of', 'Trowulan-Maj', 'Poster-Jung']
# close-up for pictures that are hard to read when small
CROP = {'o-daily-life-thumb-' + k: (40, 90, 440, 490) for k in ('en', 'id')}
SHOW, PER_TYPE, MORE = 6, 2, 10
MON = 'Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember'.split()
T = {'en': dict(h='Latest updates', p='What’s new on the website, newest first.', more='Show more updates', blog='Blog', relief='Relief story', dl='Free download', d3='3D', page='New page',
                all=[('/blog/', 'All articles'), ('/reliefs/', 'All relief stories'), ('/downloads/', 'All downloads')]),
     'id': dict(h='Yang baru di situs ini', p='Semua yang baru ditambahkan, mulai dari yang paling baru.', more='Lihat pembaruan lainnya', blog='Blog', relief='Cerita relief', dl='Unduhan gratis', d3='3D', page='Halaman baru',
                all=[('/id/blog/', 'Semua artikel'), ('/id/relief/', 'Semua cerita relief'), ('/id/downloads/', 'Semua unduhan')])}
esc = lambda s: html.escape(s, quote=True)
def fd(d, k):
    y, m, n = map(int, d.split('-')); return f'{n} {datetime.date(y, m, n):%B} {y}' if k == 'en' else f'{n} {MON[m-1]} {y}'
def items(k):
    """newest first; on the same day: relief stories, articles, then the rest"""
    a = []
    for i, s in enumerate(R.STORIES):
        if os.path.exists(os.path.join(DIST, 'reliefs', s['slug'], 'index.html')):
            a.append((s.get('date', '2026-12-26'), 2, i, 'relief', f"/reliefs/{s['slug']}/" if k == 'en' else f"/id/relief/{s['idslug']}/", s[k]['title'], f"reliefs/img/{s['slug']}-share.jpg", 'r-' + s['slug']))
    for i, p in enumerate(B.POSTS):
        im = B.IMAGES.get(p['slug'])
        a.append((p['date'], 1, i, 'blog', f"/blog/{p['slug']}/" if k == 'en' else f"/id/blog/{p['idslug']}/", p[k]['title'], f"blog/img/{im['hero']['file']}-768.webp" if im else f"kancil/{p['kancil']}.webp", 'b-' + p['slug']))
    for i, o in enumerate(OTHER):
        pic = o[6].format(k=k); a.append((o[0], 0, -i, {'3d': 'd3'}.get(o[1], o[1]), o[2 if k == 'en' else 3], o[4 if k == 'en' else 5], pic, 'o-' + os.path.splitext(os.path.basename(pic))[0]))
    return sorted(a, key=lambda x: x[:3], reverse=True)
def thumb(src, name):
    od = os.path.join(DIST, 'updates'); os.makedirs(od, exist_ok=True); o = os.path.join(od, name + '.webp'); im = Image.open(os.path.join(DIST, src))
    if im.mode != 'RGB': im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, '#F4F1BB'); bg.alpha_composite(im); im = bg.convert('RGB')
    if name in CROP: im = im.crop(CROP[name])
    tall = im.height > im.width * 1.1
    ImageOps.fit(im, (288, 288), Image.LANCZOS, centering=(.5, 0 if tall else .5)).save(o, quality=80); return f'/updates/{name}.webp'
CSS = '''<style>#insta.igsec{padding:clamp(36px,4.5vw,64px) 0 clamp(20px,2vw,28px)}.upsec{padding:0 0 clamp(36px,4.5vw,64px)}.upbox{background:var(--card);border:2px solid var(--ink);border-left:10px solid #9BC1BC;border-radius:14px;padding:14px 16px 16px;box-shadow:3px 3px 0 var(--ink)}.upbox h2{font-size:18px;margin:0 0 2px}.upbox>p{margin:0 0 12px;color:var(--soft);font-size:14px}
.upl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.upl a{display:flex;gap:12px;align-items:center;height:100%;padding:8px;border:2px solid var(--ink);border-radius:12px;color:inherit;text-decoration:none;background:var(--bg)}.upl a:hover{background:var(--cream);color:#2b2833}.upl a:hover small{color:#3d3848}
.upl img{flex:none;width:88px;height:88px;object-fit:cover;border:2px solid var(--ink);border-radius:8px;display:block;background:var(--line)}.upl span{min-width:0}.upl small{display:block;font-size:12.5px;line-height:1.35;color:var(--soft)}.upl small b{color:var(--ink)}.upl a:hover small b{color:#2b2833}.upl strong{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;margin-top:3px;font-size:14.5px;line-height:1.28}
.upm{margin-top:12px}.upm summary{display:inline-flex;align-items:center;min-height:44px;cursor:pointer;font-weight:700;font-size:14.5px;text-decoration:underline;text-underline-offset:3px}.upm ul{list-style:none;margin:4px 0 0;padding:0}.upm li{border-top:1px solid var(--line)}.upm li a{display:block;padding:10px 0;color:inherit;text-decoration:none;font-size:14.5px;line-height:1.35}.upm li a:hover{text-decoration:underline}.upm li small{display:block;color:var(--soft);font-size:12.5px}.upm .upx{display:none}
.upa{display:flex;flex-wrap:wrap;gap:4px 20px;margin-top:4px}.upa a{display:inline-flex;align-items:center;min-height:44px;color:inherit;font-weight:700;font-size:14.5px}
@media(max-width:1000px){.upl{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:700px){.upl{grid-template-columns:minmax(0,1fr);gap:10px}.upl li:nth-child(n+5){display:none}.upm .upx{display:block}.upl img{width:80px;height:80px}}</style>'''
def panel(k):
    t, al, n, top = T[k], items(k), {}, []
    for x in al:
        g = 'dl' if x[3] not in ('blog', 'relief') else x[3]
        if len(top) < SHOW and n.get(g, 0) < PER_TYPE: top.append(x); n[g] = n.get(g, 0) + 1
    rest = [x for x in al if x not in top][:MORE]
    lab = lambda x: f'<small><b>{t[x[3]]}</b> · <time datetime="{x[0]}">{fd(x[0], k)}</time></small>'
    cards = ''.join(f'<li><a href="{x[4]}"><img src="{thumb(x[6], x[7])}" alt="" width="88" height="88" loading="lazy"><span>{lab(x)}<strong>{esc(x[5])}</strong></span></a></li>' for x in top)
    line = lambda x, c='': f'<li{c}><a href="{x[4]}">{lab(x)}{esc(x[5])}</a></li>'
    more = ''.join(line(x, ' class="upx"') for x in top[4:]) + ''.join(map(line, rest))
    return (f'<!--updates-->{CSS}<section class="upsec" id="updates"><div class="wrap"><div class="upbox"><h2>{t["h"]}</h2><p>{t["p"]}</p><ul class="upl">{cards}</ul>'
            f'<details class="upm"><summary>{t["more"]}</summary><ul>{more}</ul></details><nav class="upa" aria-label="{t["h"]}">{"".join(f"<a href={chr(34)}{u}{chr(34)}>{w}</a>" for u, w in t["all"])}</nav></div></div></section><!--/updates-->')
import shutil; shutil.rmtree(os.path.join(DIST, 'updates'), ignore_errors=True)
for k, f in (('en', 'index.html'), ('id', 'id/index.html')):
    p = os.path.join(DIST, f); s = open(p, encoding='utf-8').read(); assert '<!--updates-->' not in s
    i = s.index('<section class="src'); j = s.index('</section>', i) + len('</section>')
    open(p, 'w', encoding='utf-8').write(s[:j] + '\n' + panel(k) + s[j:])
known = OLD + [n for o in OTHER for n in o[7]]
new = [f for f in sorted(os.listdir(os.path.join(DIST, 'downloads'))) if f.endswith('.pdf') and not f.startswith(tuple(known))]
if new: print('LATEST UPDATES: add these new downloads to OTHER in src/updates.py:', ', '.join(new))
print('latest updates panel written')
