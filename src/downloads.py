#!/usr/bin/env python3
"""Write the Downloadables pages: site/downloads/index.html (EN) and site/id/downloads/index.html (ID).
Reuses the colours and header of src/index.html. Run after src/i18n/build.py (build.py calls it)."""
import os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
BASE = os.environ.get('BASE', 'https://thecandiatlas.org').rstrip('/')
src = open(os.path.join(HERE, 'index.html'), encoding='utf-8').read()
lines = src.split('\n')
root_css = '\n'.join(lines[12:17])  # :root vars, kawung patterns, theme lines
brand = re.search(r'<a class="brand".*?</a>', src, re.S).group(0).replace('href="#east-java"', 'href="{home}"')
FLAG_EN = re.search(r'<a href="./" hreflang="en"[^>]*>(<svg.*?</svg>)', src, re.S).group(1)
FLAG_ID = re.search(r'<a href="id/" hreflang="id"[^>]*>(<svg.*?</svg>)', src, re.S).group(1)

CSS = root_css + r'''
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Helvetica Neue",Helvetica,Arial,sans-serif}
h1,h2,h3{line-height:1.08;margin:0;font-weight:700}
a{color:inherit}
:focus-visible{outline:3px solid var(--coral);outline-offset:2px}
.wrap{max-width:1100px;margin:0 auto;padding:0 20px}
.band{height:18px;background:var(--kawung) 0 0/36px 36px}
.top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;padding-block:16px}
.brand{display:flex;align-items:center;gap:12px;color:var(--ink);text-decoration:none}
.brand .mark{width:40px;height:40px;color:var(--dusk)}
:root[data-theme=dark] .brand .mark{color:#E6EBE0}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .brand .mark{color:#E6EBE0}}
.brand b{font-size:22px;letter-spacing:-.01em}
.tright{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.back{display:inline-flex;align-items:center;min-height:44px;padding:8px 14px;border:2px solid var(--ink);border-radius:10px;background:var(--card);box-shadow:3px 3px 0 var(--ink);font-weight:700;text-decoration:none}
.lang{display:flex;gap:6px}
.lang a{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:6px 10px;border:2px solid var(--ink);border-radius:10px;color:inherit;text-decoration:none;font-weight:700;font-size:13px}
.lang a[aria-current=true]{background:var(--cream);color:#2b2833;box-shadow:3px 3px 0 var(--ink)}
.lang svg{width:28px;height:14px;border:1px solid #2b2833;border-radius:2px;display:block}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (max-width:520px){.lang a span:not(.sr){display:none}.lang a{padding:6px 8px}}
.hero{background:var(--kawung2) 0 0/40px 40px;border-block:2px solid #2b2833}
.hrow{display:flex;gap:28px;align-items:flex-end;padding-block:clamp(36px,6vw,72px) 0}
.hcard{flex:1 1 auto;align-self:center;background:#f8f5dc;color:#2b2833;border:2px solid #2b2833;border-radius:14px;box-shadow:6px 6px 0 #2b2833;padding:clamp(22px,4vw,36px);max-width:640px;margin-bottom:clamp(36px,6vw,72px)}
.hcard h1{font-size:clamp(34px,6vw,54px);letter-spacing:-.015em}
.hcard p{font-size:17px;margin:14px 0 0;max-width:52ch}
.free{display:inline-block;margin-top:16px;background:#ED6A5A;color:#2b2833;border:2px solid #2b2833;border-radius:999px;padding:6px 14px;font-weight:800;letter-spacing:.06em;font-size:13px;text-transform:uppercase}
.kan{flex:none;width:clamp(170px,24vw,260px);display:flex;flex-direction:column;align-items:center;gap:10px}
.bubble{background:#fff;color:#2b2833;border:2px solid #2b2833;border-radius:16px;padding:12px 16px;font-weight:800;font-size:17px;line-height:1.3;text-align:center;box-shadow:3px 3px 0 #2b2833;position:relative}
.bubble::after{content:"";position:absolute;left:50%;bottom:-11px;width:18px;height:18px;background:#fff;border-right:2px solid #2b2833;border-bottom:2px solid #2b2833;transform:translateX(-50%) rotate(45deg)}
.kan img{width:100%;height:auto;display:block}
@media(max-width:640px){.hrow{flex-direction:column;align-items:stretch}.kan{align-self:flex-end;width:170px}.hcard{margin-bottom:0}}
main.wrap{padding-block:44px 60px}
main h2.h2c{margin-top:44px}
.books.maps{grid-template-columns:1fr}
.book.map{grid-template-columns:minmax(240px,380px) 1fr}
@media(max-width:620px){.book.map{grid-template-columns:1fr}.book.map img{max-width:100%}}
.dls{display:flex;flex-wrap:wrap;gap:10px}
main h2{font-size:clamp(26px,4vw,34px);margin-bottom:20px}
.books{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,430px),1fr));gap:24px}
.book{background:var(--card);border:2px solid var(--ink);border-radius:14px;box-shadow:5px 5px 0 var(--ink);padding:20px;display:grid;grid-template-columns:150px minmax(0,1fr);gap:18px;align-items:start}
.book:not(.map)>div{align-self:stretch;display:flex;flex-direction:column;align-items:flex-start}
.book:not(.map) .meta{margin-bottom:14px}
.book:not(.map) .dl{margin-top:auto}
.book .dl.alt{margin-top:10px;background:#F4F1BB}
@media(max-width:420px){.book{grid-template-columns:minmax(0,1fr)}.book img{max-width:200px}}
.book img{width:100%;height:auto;border:2px solid #2b2833;border-radius:6px;display:block;background:#fff}
.book h3{font-size:22px}
.tag{display:inline-block;margin:8px 0 6px;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--soft)}
.book p{margin:6px 0 0;font-size:15px}
.meta{font-size:14px;color:var(--soft)}
.dl{display:inline-flex;align-items:center;gap:8px;margin-top:14px;min-height:48px;padding:10px 18px;border:2px solid #2b2833;border-radius:12px;background:#ED6A5A;color:#2b2833;font-weight:800;font-size:16px;text-decoration:none;box-shadow:3px 3px 0 #2b2833}
.dl:hover{transform:translate(-1px,-1px);box-shadow:4px 4px 0 #2b2833}
.dl svg{width:20px;height:20px;flex:none}
.note{margin-top:32px;background:var(--card);border:2px dashed var(--ink);border-radius:14px;padding:18px 20px;font-size:15px}
.note b{display:block;margin-bottom:4px}
.filt{display:grid;gap:16px;margin:0 0 36px}.filt b{display:block;margin-bottom:10px;font-size:16px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{font-family:inherit;font-weight:800;font-size:15px;line-height:1.2;min-height:44px;padding:8px 16px;border:2px solid #2b2833;border-radius:99px;background:#fbfbf5;color:#2b2833;box-shadow:2px 2px 0 #2b2833;cursor:pointer}
.chip small{font-size:12px;opacity:.75;margin-left:3px}.chip[aria-pressed=true]{background:#2b2833;color:#fbfbf5}
.chip:focus-visible{outline:3px solid #ED6A5A;outline-offset:2px}
.dsec+.dsec{margin-top:44px}.dsec[hidden],.dsec [hidden]{display:none!important}.dsec .books+.books{margin-top:22px}
footer.wrap{border-top:2px solid var(--line);padding-block:22px 40px;font-size:14px;color:var(--soft)}
'''

DLICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11 M7 10l5 5 5-5 M5 20h14"/></svg>'

# mini books: (EN pdf, EN title, EN text, ID pdf, ID title, ID text, cover name, pages)
MINI = [
 ('How-to-Read-a-Temple', 'How to Read a Temple', 'A pocket guide for your next visit: how to tell a Hindu temple from a Buddhist one, what the faces above the door mean, which way to walk to follow the reliefs, and 12 things to find.',
  'Cara-Membaca-Candi', 'Cara Membaca Candi', 'Panduan saku untuk dibawa ke candi: cara membedakan candi Hindu dan Buddha, arti wajah di atas pintu, arah berjalan untuk mengikuti cerita relief, dan 12 hal yang bisa dicari.', 'read', 8),
 ('One-Day-in-Trowulan', 'One Day in Trowulan', 'A day trip through the old Majapahit capital: a map, a timetable, six stops from Wringin Lawang to Candi Tikus, and tips on tickets and getting there.',
  'Sehari-di-Trowulan', 'Sehari di Trowulan', 'Jalan-jalan sehari di bekas ibu kota Majapahit: peta, jadwal, enam tempat dari Wringin Lawang sampai Candi Tikus, serta info tiket dan cara ke sana.', 'trowulan-day', 6),
 ('Whos-Who-in-Stone', 'Who’s Who in Stone', 'Be a statue detective: recognise Shiva, Vishnu, Durga, Ganesha and Prajnaparamita by what they hold. With a quiz at the end.',
  'Kenalan-dengan-Arca-Candi', 'Kenalan dengan Arca Candi', 'Jadilah detektif arca: kenali Siwa, Wisnu, Durga, Ganesha, dan Prajnaparamita dari benda yang mereka pegang. Ada kuisnya juga di halaman terakhir.', 'who', 8),
 ('Taken', 'Taken', 'How the gods of Java’s temples were lost, and how some came home: a governor’s garden, a gift to a king, night thefts and the art market. A serious read for adults, with sources.',
  'Yang-Hilang-dari-Candi', 'Yang Hilang dari Candi', 'Bagaimana arca-arca di Jawa lenyap, dan bagaimana sebagian akhirnya pulang: taman sang gubernur, hadiah untuk raja, pencurian malam hari, sampai pasar barang seni. Bacaan serius untuk orang dewasa, lengkap dengan sumbernya.', 'taken', 16),
]
T = {
 'en': dict(lang='en', home='/', here='/downloads/', other='/id/downloads/', title='Downloadables', back='← Home',
   lead='Free ebooks, mini books, an activity book, colouring books, word cards, paper crafts, posters, maps and desktop and phone wallpapers from The Candi Atlas. Read them on your phone or tablet, print them for class, and share them with friends and teachers.',
   free='Free for everyone', bubble='Knowledge should be free for all!',
   h2='Ebooks', tagE='English edition', tagI='Indonesian edition',
   descE='An illustrated guide to the temples of Majapahit, with Si Kancil: kings and queens, the brick city of Trowulan, stories on the walls, mountain shrines, a timeline and eight detective tasks.',
   descI='The same book in Bahasa Indonesia, with Indonesian maps and comic panels.',
   meta='45 pages · PDF · {mb} MB', dl='Download free PDF',
   desc2E='How were the temples built? Volcanic stone, fired brick, joints that lock without glue, and the people behind the stones, with Si Kancil, myth-busters and thirteen things to try.',
   desc2I='The same book in Bahasa Indonesia.', meta2='52 pages · PDF · {mb} MB',
   desc3E='Become a time detective with Si Kancil: how archaeologists find, dig, study, rebuild and protect Indonesia’s lost places, with real discoveries from Liyangan, Candi Kedulan, Leang Karampuang and Wonoboyo, and activity pages to try at home.',
   desc3I='The same book in Bahasa Indonesia.', meta3='35 pages · PDF · {mb} MB',
   desc4E='Everybody knows Gajah Mada. Now meet the women he worked for: Gayatri, Tribhuwana, Rajadewi, Suhita and Dyah Pitaloka, with Si Kancil, a family tree, detective tasks and labels that tell you what we know and what is only a story.',
   desc4I='The same book in Bahasa Indonesia.', meta4='40 pages · PDF · {mb} MB',
   desc5E='How did people dance in Java 1,100 years ago? Ask the walls of Prambanan and Borobudur, a village show from the year 904 and a king who went on stage. With Si Kancil, three dance poses to try and labels that tell you how sure we are.',
   desc5I='The same book in Bahasa Indonesia.', meta5='36 pages · PDF · {mb} MB',
   h2n='Mini books', leadN='Short and phone-sized: read one on the way to the temple.', metaN='{n} pages · A5 PDF · {mb} MB',
   h2a='Activity book', tagAE='English edition', tagAI='Indonesian edition',
   descAE='An exercise for your imagination, for children aged 8 to 12. Invent your own kingdom, draw it, write its legends and join four pages into one big map. True stories from Indonesia’s past, from Kutai to Majapahit, help the ideas along.',
   metaA='24 pages · A4 PDF to print · {mb} MB',
   h2c='Colouring books', tagCE='English edition', tagCI='Indonesian edition',
   descCE='20 pictures to colour, from Borobudur and Prambanan to Sriwijaya and the brick city of Majapahit, with a short story in the corner of every page. Print it on A4.',
   descCI='The same colouring book in Bahasa Indonesia.', metaC='22 pages · A4 PDF to print · {mb} MB',
   descSE='For grown-ups: 12 detailed relief and pattern pages inspired by Borobudur and Candi Penataran, from Queen Maya’s dream to Hanuman in Lanka, each with the story behind it.',
   descSI='The same adult colouring book in Bahasa Indonesia.', metaS='15 pages · A4 PDF to print · {mb} MB',
   h2k='Word cards', tagKE='English edition', tagKI='Indonesian edition',
   descKE='24 picture cards of candi words, from kala and makara to stupa, prasasti and anastylosis. A picture and the word on the front; the meaning and a fun fact on the back.',
   descKI='The same word cards in Bahasa Indonesia.', metaK='3 A4 sheets, 8 cards each · print double-sided, flip on the short edge, then cut · {mb} MB',
   h2p='Paper craft',
   descBE='Eight bookmarks to cut, fold and glue: Borobudur, Prambanan, Candi Sewu, Candi Tikus, Candi Sambisari, Candi Sukuh, Goa Gajah and Muara Takus. Each has a picture on the front and a fun fact or an old legend on the back.', metaB='8 bookmarks · 3 A4 pages · print single-sided at 100% · {mb} MB', tagPE='English edition', tagPI='Indonesian edition',
   descPE='Cut, fold and glue three temples: Candi Bajang Ratu, a Borobudur stupa and Prambanan’s Shiva temple. Every part is numbered, with step-by-step instructions and a picture of each finished model.',
   descPI='The same paper models in Bahasa Indonesia.', metaP='10 A4 pages · print at 100% on thick paper · {mb} MB',
   h2o='Posters', metaO='1 page · PDF to print · A2 or A3 (A2 is easier to read)', a2='A2',
   descRE='The family behind Singhasari and Majapahit on one wall chart: 16 rulers from Ken Arok to Ranawijaya, who married whom, and the temples linked to each reign. It also shows where the old texts disagree, and why tradition names Brawijaya V as the last king.',
   descYE='The kings the records name, from 682 to the 1300s, on a timeline drawn to scale. See which names come from Sumatra, China, India or Thailand, and where the records go silent for a hundred years or more.',
   descJE='The jong, the giant sailing ship of Majapahit’s time, with its side cut open: layered planks, wooden pegs instead of nails, two rudders and a hold full of cargo. It also compares three ships people mix up, and shows how much a jong could carry.',
   descLE='At home with a Majapahit family about 650 years ago: the house, the meal, the piggy bank and the coins they took to market. With notes on what we know and what is a guess.',
   descWE='What did people wear in Majapahit? A nobleman, a noblewoman and a farmer, from the wrapped cloth and the kris to bare feet, because even the king went without shoes.',
   h2m='Maps', tagME='English and Indonesian labels', tagMI='Indonesian edition',
   descME='All 122 temples on one accurate map of Indonesia, with close-ups of Central Java, East Java and Bali, a legend and a numbered list of sites. Print it for a wall or a classroom.',
   descMI='The same map, with every label in Bahasa Indonesia.',
   descTE='Majapahit’s capital in its golden age, about 1350–1389: canals, pools, the possible palace area and 13 sites you can visit today, with a timeline. Site positions are approximate.',
   descTI='The same map of Trowulan in Bahasa Indonesia.', metaM='1 page · PDF to print · A3 or A4 (A3 is easier to read)', a3='A3', a4='A4',
   noteH='Free, and free to share', note='You may copy, print and share everything on this page, with credit to The Candi Atlas, under the Creative Commons licence CC BY-NC 4.0. Please do not sell them, in print or as files. Picture credits are inside each file.',
   foot='The Candi Atlas · <a href="/">thecandiatlas.org</a>',
   desc='Free ebooks, mini books, an activity book, colouring books, word cards, paper crafts, posters, maps and desktop and phone wallpapers from The Candi Atlas to download, in English and Indonesian.'),
 'id': dict(lang='id', home='/id/', here='/id/downloads/', other='/downloads/', title='Unduhan', back='← Beranda',
   lead='E-book, buku mini, buku aktivitas, buku mewarnai, kartu kata, prakarya kertas, poster, peta, serta wallpaper desktop dan ponsel gratis dari The Candi Atlas. Baca di ponsel atau tablet, cetak untuk di kelas, dan bagikan kepada teman dan guru.',
   free='Gratis untuk semua', bubble='Pengetahuan harus gratis untuk semua!',
   h2n='Buku mini', leadN='Singkat dan pas di layar ponsel. Bisa dibaca di jalan menuju candi.', metaN='{n} halaman · PDF A5 · {mb} MB',
   h2='E-book', tagE='Edisi bahasa Inggris', tagI='Edisi bahasa Indonesia',
   descE='Panduan bergambar candi-candi Majapahit bersama Si Kancil, dalam bahasa Inggris.',
   descI='Panduan bergambar candi-candi Majapahit bersama Si Kancil: raja dan ratu, kota bata Trowulan, kisah di dinding candi, candi di gunung, lini masa, dan delapan tugas detektif.',
   meta='45 halaman · PDF · {mb} MB', dl='Unduh PDF gratis',
   desc2E='Buku yang sama dalam bahasa Inggris.',
   desc3E='Buku yang sama dalam bahasa Inggris.',
   desc3I='Jadilah detektif waktu bersama Si Kancil: bagaimana caranya arkeolog menemukan, menggali, meneliti, membangun kembali, dan menjaga tempat-tempat yang hilang di Indonesia, dengan penemuan nyata dari Liyangan, Candi Kedulan, Leang Karampuang, dan Wonoboyo, serta halaman kegiatan untuk dicoba di rumah.', meta3='35 halaman · PDF · {mb} MB',
   desc4E='Buku yang sama dalam bahasa Inggris.',
   desc4I='Semua orang kenal Gajah Mada. Sekarang, kenalan dengan para perempuan yang ia layani: Gayatri, Tribhuwana, Rajadewi, Suhita, dan Dyah Pitaloka. Bersama Si Kancil, lengkap dengan silsilah, tugas detektif, dan label yang membedakan mana yang kita tahu dan mana yang baru konon.', meta4='40 halaman · PDF · {mb} MB',
   desc5E='Buku yang sama dalam bahasa Inggris.',
   desc5I='Bagaimana orang Jawa menari 1.100 tahun yang lalu? Tanyakan kepada dinding Prambanan dan Borobudur, pertunjukan desa dari tahun 904, dan seorang raja yang naik panggung. Bersama Si Kancil, lengkap dengan tiga pose tari untuk dicoba dan label yang menunjukkan seberapa yakin kita.', meta5='36 halaman · PDF · {mb} MB',
   desc2I='Bagaimana candi dibangun? Batu gunung berapi, bata merah, sambungan batu tanpa perekat, dan orang-orang di baliknya, bersama Si Kancil, lengkap dengan mitos atau fakta dan tiga belas kegiatan seru.', meta2='52 halaman · PDF · {mb} MB',
   h2a='Buku aktivitas', tagAE='Edisi bahasa Inggris', tagAI='Edisi bahasa Indonesia',
   descAE='Buku aktivitas yang sama dalam bahasa Inggris.',
   descAI='Sebuah aktivitas pengasah imajinasi untuk anak usia 8–12 tahun. Ciptakan kerajaanmu sendiri, gambar wilayahnya, tulis legendanya, lalu sambung empat halaman menjadi satu peta besar. Kisah nyata dari sejarah Indonesia, dari Kutai sampai Majapahit, siap memancing ide.',
   metaA='24 halaman · PDF A4 untuk dicetak · {mb} MB',
   h2c='Buku mewarnai', tagCE='Edisi bahasa Inggris', tagCI='Edisi bahasa Indonesia',
   descCE='Buku mewarnai yang sama dalam bahasa Inggris.',
   descSE='Buku mewarnai untuk dewasa yang sama dalam bahasa Inggris.',
   descSI='Untuk orang dewasa: 12 halaman relief dan ornamen yang detail, terinspirasi dari Borobudur dan Candi Penataran, dari mimpi Ratu Maya sampai Hanuman di Alengka, lengkap dengan kisah di baliknya.', metaS='15 halaman · PDF A4 siap cetak · {mb} MB',
   descCI='20 gambar untuk diwarnai, dari Borobudur dan Prambanan sampai Sriwijaya dan kota bata Majapahit, dengan cerita singkat di sudut setiap halaman. Cetak di kertas A4.', metaC='22 halaman · PDF A4 untuk dicetak · {mb} MB',
   h2k='Kartu kata', tagKE='Edisi bahasa Inggris', tagKI='Edisi bahasa Indonesia',
   descKE='Kartu kata yang sama dalam bahasa Inggris.',
   descKI='24 kartu bergambar berisi kata-kata seputar candi, dari kala dan makara sampai stupa, prasasti, dan anastilosis. Di depan ada gambar dan katanya; di belakang ada artinya dan satu fakta menarik.', metaK='3 lembar A4, masing-masing 8 kartu · cetak bolak-balik (balik di sisi pendek), lalu gunting · {mb} MB',
   h2p='Prakarya kertas',
   descBE='Pembatas buku yang sama dalam bahasa Inggris.', descBI='Delapan pembatas buku untuk digunting, dilipat, dan dilem: Borobudur, Prambanan, Candi Sewu, Candi Tikus, Candi Sambisari, Candi Sukuh, Goa Gajah, dan Muara Takus. Di depannya ada gambar, di belakangnya ada fakta unik atau legenda.', metaB='8 pembatas buku · 3 halaman A4 · cetak satu sisi, 100% · {mb} MB', tagPE='Edisi bahasa Inggris', tagPI='Edisi bahasa Indonesia',
   descPE='Model kertas yang sama dalam bahasa Inggris.',
   descPI='Gunting, lipat, dan lem tiga candi: Candi Bajang Ratu, stupa Borobudur, dan candi Siwa di Prambanan. Setiap bagian bernomor, lengkap dengan langkah-langkah pembuatan dan gambar model yang sudah jadi.', metaP='10 halaman A4 · cetak 100% di kertas tebal · {mb} MB',
   h2o='Poster', metaO='1 halaman · PDF untuk dicetak · A2 atau A3 (A2 lebih mudah dibaca)', a2='A2',
   descRE='Poster silsilah yang sama dalam bahasa Inggris.',
   descRI='Keluarga di balik Singhasari dan Majapahit dalam satu poster: 16 penguasa dari Ken Arok sampai Ranawijaya, siapa menikah dengan siapa, dan candi-candi yang terkait dengan masa pemerintahan mereka. Ada juga penjelasan kenapa naskah-naskah lama kadang berbeda, dan kenapa Brawijaya V dikenal sebagai raja terakhir.',
   descYE='Poster raja-raja Sriwijaya yang sama dalam bahasa Inggris.',
   descYI='Raja-raja yang namanya tercatat, dari tahun 682 sampai abad ke-14, dalam garis waktu yang digambar sesuai skala. Lihat nama mana yang berasal dari catatan di Sumatra, Tiongkok, India, atau Thailand, dan kapan catatannya kosong sampai seratus tahun atau lebih.',
   descJE='Poster Jung Jawa yang sama dalam bahasa Inggris.',
   descJI='Kapal layar raksasa zaman Majapahit, lengkap dengan isi lambungnya: papan berlapis, pasak kayu tanpa paku besi, dua kemudi, dan ruang muatan yang penuh barang. Ada juga perbandingan tiga kapal yang sering tertukar dan berapa ton yang bisa dimuat sebuah jung.',
   descLE='Poster kehidupan sehari-hari yang sama dalam bahasa Inggris.',
   descLI='Bertamu ke rumah keluarga Majapahit, sekitar 650 tahun lalu: rumahnya, makan bersama, celengan babi, dan uang kepeng untuk belanja di pasar. Ada catatan tentang mana yang kita tahu dan mana yang masih tebakan.',
   descWE='Poster pakaian yang sama dalam bahasa Inggris.',
   descWI='Seperti apa pakaian orang Majapahit? Kenalan dengan bangsawan dan petani, dari kain panjang dan keris sampai kaki tanpa alas. Raja pun tidak memakai alas kaki!',
   h2m='Peta', tagME='Label bahasa Inggris dan Indonesia', tagMI='Edisi bahasa Indonesia',
   descME='Peta yang sama, dengan label dalam bahasa Inggris dan Indonesia.',
   descMI='Semua 122 candi dalam satu peta Indonesia yang akurat, dengan peta kecil Jawa Tengah, Jawa Timur, dan Bali, keterangan, serta daftar situs bernomor. Cetak untuk dinding atau kelas.',
   descTE='Peta Trowulan yang sama dalam bahasa Inggris.',
   descTI='Ibu kota Majapahit di masa kejayaannya, sekitar 1350–1389: kanal, kolam, perkiraan kawasan istana, dan 13 situs yang bisa dikunjungi sekarang, lengkap dengan garis waktu. Letak situs hanya perkiraan.', metaM='1 halaman · PDF untuk dicetak · A3 atau A4 (A3 lebih mudah dibaca)', a3='A3', a4='A4',
   noteH='Gratis, dan boleh dibagikan', note='Kamu boleh menyalin, mencetak, dan membagikan semua yang ada di halaman ini dengan menyebut The Candi Atlas, di bawah lisensi Creative Commons CC BY-NC 4.0. Mohon jangan dijual, baik cetak maupun berkas. Kredit gambar ada di dalam setiap berkas.',
   foot='The Candi Atlas · <a href="/id/">thecandiatlas.org</a>',
   desc='E-book, buku mini, buku aktivitas, buku mewarnai, kartu kata, prakarya kertas, poster, peta, serta wallpaper desktop dan ponsel gratis dari The Candi Atlas untuk diunduh, dalam bahasa Indonesia dan bahasa Inggris.'),
}
# Indonesian editions are described in Indonesian on both pages
ID_DESC = ('descI', 'desc2I', 'desc3I', 'desc4I', 'desc5I', 'descAI', 'descCI', 'descSI', 'descKI', 'descPI', 'descBI', 'descMI', 'descTI', 'descRI', 'descYI', 'descJI', 'descLI', 'descWI')
T['en'].update({d: T['id'][d] for d in ID_DESC})
FILTERJS = """<script>{const q=(s,e=document)=>[...e.querySelectorAll(s)],K=q("[data-k]"),L=q("[data-l]"),S=q(".dsec");let k="all",l="all";
const go=()=>{K.forEach(b=>b.setAttribute("aria-pressed",b.dataset.k===k));L.forEach(b=>b.setAttribute("aria-pressed",b.dataset.l===l));
S.forEach(s=>s.hidden=k!=="all"&&s.dataset.t!==k);q(".dsec .book").forEach(c=>c.hidden=l!=="all"&&!("both" in c.dataset)&&c.querySelector("h3").lang!==l);
const v=S.filter(s=>!s.hidden);S.forEach(s=>s.style.marginTop=s===v[0]?"0":"")};
const fromHash=()=>{const h=location.hash.slice(1);if(S.some(s=>s.dataset.t===h)){k=h;go();document.getElementById("filter").scrollIntoView()}};
K.forEach(b=>b.onclick=()=>{k=b.dataset.k;history.replaceState(null,"",k==="all"?location.pathname+location.search:"#"+k);go()});
L.forEach(b=>b.onclick=()=>{l=b.dataset.l;go()});addEventListener("hashchange",fromHash);fromHash()}</script>"""
# desktop wallpapers, the same pictures for both languages: (file name, title, text EN, text ID). Files in site/downloads/wallpapers: light = png, dark = jpg
WPCSS = '''.books.wps{grid-template-columns:repeat(auto-fill,minmax(min(100%,480px),1fr))}.book.wp{grid-template-columns:minmax(0,1fr);gap:14px;align-content:start}.book .wpi{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.book.wp img{max-width:100%;aspect-ratio:16/9;object-fit:cover}.book.ph img{aspect-ratio:700/710;object-fit:contain;border:0;border-radius:0;background:none;box-shadow:none}
.wpi b{display:block;margin:12px 0 8px;font-size:16px}.wpi .dl{display:flex;margin-top:8px;padding:8px 12px;font-size:14.5px;line-height:1.25;justify-content:flex-start}.wpi .dl small{font-weight:600;font-size:12.5px;display:block}.wpi .dl.alt{background:#F4F1BB}@media(max-width:420px){.book .wpi{grid-template-columns:minmax(0,1fr)}}'''
# phone wallpapers (watercolour series), same pictures for both languages: (name, title, text EN, text ID). Files in site/downloads/phone-wallpapers
PHONE = [
 ('Borobudur', 'Borobudur', 'Bell-shaped stupas, lilac volcanoes and frangipani at sunrise. At night, the little stupas glow.', 'Stupa-stupa, gunung berwarna ungu muda, dan bunga kamboja saat matahari terbit. Malamnya, stupa-stupa kecilnya menyala.'),
 ('Prambanan', 'Prambanan', 'The tall towers in the last light of the day, above a field of red and orange flowers.', 'Candi-candi yang menjulang di cahaya senja, di atas padang bunga merah dan jingga.'),
 ('Bali', 'Bali', 'Gunung Agung, meru towers and rice terraces, with golden rice ready to harvest.', 'Gunung Agung, meru, dan sawah berundak dengan padi yang sudah menguning.'),
 ('Trowulan', 'Trowulan', 'A red brick split gate in the style of Wringin Lawang, across a pond full of lotuses.', 'Gapura bentar dari bata merah bergaya Wringin Lawang, di tepi kolam penuh teratai.'),
 ('Singosari', 'Singosari', 'The temple for King Kertanegara with Gunung Arjuno behind it. We moved its two stone giants next door to keep it company.', 'Candi untuk Raja Kertanegara dengan Gunung Arjuno di belakangnya. Dua arca raksasanya kami pindahkan ke sebelah candi, biar tidak sendirian.'),
]
WALL = [
 ('Trowulan', 'Trowulan', 'The brick city of Majapahit, with canals, rice fields and twelve places to spot. An artist’s impression: the sites are about where they belong, the houses and fields are imagined.',
  'Kota bata Majapahit dengan kanal, sawah, dan dua belas tempat yang bisa kamu cari. Ini gambaran seniman: letak situsnya kira-kira benar, sedangkan rumah dan sawahnya hasil imajinasi.'),
 ('Bali', 'Bali', 'The island of the gods with its thirteen ancient sites. Twelve of them lie close together around Ubud, so that part is enlarged, with a coral dot on each real spot.',
  'Pulau Dewata dengan tiga belas situs kunonya. Dua belas di antaranya berdekatan di sekitar Ubud, jadi bagian itu diperbesar, dengan titik merah karang di lokasi aslinya.'),
 ('Lembah-Pakerisan', 'Lembah Pakerisan', 'The temple valley of the Pakerisan river in Bali, from Tirta Empul and the cliff temples of Gunung Kawi to the demon mouth of Goa Gajah. Distances are squeezed to fit.',
  'Lembah Sungai Pakerisan di Bali, dari Tirta Empul dan candi tebing Gunung Kawi sampai mulut raksasa Goa Gajah. Jaraknya dipersingkat supaya semuanya muat.'),
 ('Muara-Takus', 'Muara Takus', 'The walled Buddhist compound in the forests of Riau, with the slender Mahligai stupa. The temples follow published measurements but are drawn taller; the village and forest are imagined.',
  'Kompleks candi Buddha berpagar tembok di tengah hutan Riau, dengan stupa Mahligai yang ramping. Ukuran candinya mengikuti data terbitan tetapi digambar lebih tinggi; kampung dan hutannya hasil imajinasi.'),
 ('Kalimantan', 'Kalimantan', 'The whole island with seven ancient sites, from the yupa stones of Muara Kaman to Candi Agung, plus hornbills, longhouses and one orangutan.',
  'Seluruh pulau dengan tujuh situs kuno, dari yupa Muara Kaman sampai Candi Agung, ditambah burung enggang, rumah panjang, dan seekor orangutan.'),
 ('Nusantara', 'Candi Nusantara', 'Indonesia as a little illustrated world, with a tiny candi for each of the 122 sites in the atlas. In the dark version, they all light up.',
  'Indonesia sebagai dunia kecil bergambar, dengan candi mungil untuk setiap situs di atlas ini, 122 semuanya. Di versi gelap, semuanya menyala.'),
 ('Batik-Map', 'Candi Nusantara: Batik', 'The quiet one: islands filled with kawung batik and a dot for each of the 122 sites. Easy on the eyes behind your folders.',
  'Yang paling kalem: pulau-pulau bermotif batik kawung, dengan satu titik untuk tiap situs, 122 semuanya. Nyaman dilihat di balik ikon-ikon di layar.'),
]
def mb(f): return f'{os.path.getsize(os.path.join(DIST, "downloads", f))/1e6:.0f}'
def page(k):
    t = T[k]
    bookE = ('/downloads/Temples-of-Majapahit.pdf', '/downloads/cover-en.webp', 'Temples of Majapahit', t['tagE'], t['descE'], mb('Temples-of-Majapahit.pdf'), 'en')
    bookI = ('/downloads/Candi-Candi-Majapahit.pdf', '/downloads/cover-id.webp', 'Candi-Candi Majapahit', t['tagI'], t['descI'], mb('Candi-Candi-Majapahit.pdf'), 'id')
    books = [bookE, bookI] if k == 'en' else [bookI, bookE]
    b2E = ('/downloads/How-the-Temples-Were-Built.pdf', '/downloads/cover2-en.webp', 'How the Temples Were Built', t['tagE'], t['desc2E'], mb('How-the-Temples-Were-Built.pdf'), 'en')
    b2I = ('/downloads/Bagaimana-Candi-Dibangun.pdf', '/downloads/cover2-id.webp', 'Bagaimana Candi Dibangun', t['tagI'], t['desc2I'], mb('Bagaimana-Candi-Dibangun.pdf'), 'id')
    books2 = [b2E, b2I] if k == 'en' else [b2I, b2E]
    b3E = ('/downloads/Kancil-Digs-Up-the-Past.pdf', '/downloads/cover3-en.webp', 'Kancil Digs Up the Past', t['tagE'], t['desc3E'], mb('Kancil-Digs-Up-the-Past.pdf'), 'en')
    b3I = ('/downloads/Kancil-Menggali-Masa-Lalu.pdf', '/downloads/cover3-id.webp', 'Kancil Menggali Masa Lalu', t['tagI'], t['desc3I'], mb('Kancil-Menggali-Masa-Lalu.pdf'), 'id')
    books3 = [b3E, b3I] if k == 'en' else [b3I, b3E]
    b4E = ('/downloads/Queens-of-Majapahit.pdf', '/downloads/cover4-en.webp', 'Queens of Majapahit', t['tagE'], t['desc4E'], mb('Queens-of-Majapahit.pdf'), 'en')
    b4I = ('/downloads/Para-Ratu-Majapahit.pdf', '/downloads/cover4-id.webp', 'Para Ratu Majapahit', t['tagI'], t['desc4I'], mb('Para-Ratu-Majapahit.pdf'), 'id')
    books4 = [b4E, b4I] if k == 'en' else [b4I, b4E]
    b5E = ('/downloads/Dancing-in-Stone.pdf', '/downloads/cover5-en.webp', 'Dancing in Stone', t['tagE'], t['desc5E'], mb('Dancing-in-Stone.pdf'), 'en')
    b5I = ('/downloads/Tarian-di-Dinding-Candi.pdf', '/downloads/cover5-id.webp', 'Tarian di Dinding Candi', t['tagI'], t['desc5I'], mb('Tarian-di-Dinding-Candi.pdf'), 'id')
    books5 = [b5E, b5I] if k == 'en' else [b5I, b5E]
    cE = ('/downloads/Colour-the-Temples-of-Indonesia.pdf', '/downloads/colouring-cover-en.webp', 'Colour the Temples of Indonesia', t['tagCE'], t['descCE'], mb('Colour-the-Temples-of-Indonesia.pdf'), 'en')
    cI = ('/downloads/Mewarnai-Candi-Candi-Indonesia.pdf', '/downloads/colouring-cover-id.webp', 'Mewarnai Candi-Candi Indonesia', t['tagCI'], t['descCI'], mb('Mewarnai-Candi-Candi-Indonesia.pdf'), 'id')
    cbooks = [cE, cI] if k == 'en' else [cI, cE]
    mk = lambda bs, meta: ''.join(
        f'<article class="book"><img src="{cv}" alt="" width="596" height="843" loading="lazy"><div><h3 lang="{bl}">{ttl}</h3>'
        f'<span class="tag">{tg}</span><p{" lang=id" if bl == "id" else ""}>{ds}</p><p class="meta">{meta.format(mb=m)}</p>'
        f'<a class="dl" href="{pdf}" download>{DLICON}{t["dl"]}</a></div></article>'
        for pdf, cv, ttl, tg, ds, m, bl in bs)
    sE = ('/downloads/Stories-in-Stone-Colouring-Book.pdf', '/downloads/stones-cover-en.webp', 'Stories in Stone', t['tagCE'], t['descSE'], mb('Stories-in-Stone-Colouring-Book.pdf'), 'en')
    sI = ('/downloads/Kisah-di-Atas-Batu-Buku-Mewarnai.pdf', '/downloads/stones-cover-id.webp', 'Kisah di Atas Batu', t['tagCI'], t['descSI'], mb('Kisah-di-Atas-Batu-Buku-Mewarnai.pdf'), 'id')
    aE = ('/downloads/Build-Your-Own-Kingdom.pdf', '/downloads/kingdom-cover-en.webp', 'Build Your Own Kingdom', t['tagAE'], t['descAE'], mb('Build-Your-Own-Kingdom.pdf'), 'en')
    aI = ('/downloads/Ayo-Bangun-Kerajaanmu.pdf', '/downloads/kingdom-cover-id.webp', 'Ayo Bangun Kerajaanmu!', t['tagAI'], t['descAI'], mb('Ayo-Bangun-Kerajaanmu.pdf'), 'id')
    acards = mk([aE, aI] if k == 'en' else [aI, aE], t['metaA'])
    ccards = mk(cbooks, t['metaC']) + mk([sE, sI] if k == 'en' else [sI, sE], t['metaS'])
    kE = ('/downloads/Candi-Word-Cards.pdf', '/downloads/cards-thumb-en.webp', 'Candi Word Cards', t['tagKE'], t['descKE'], mb('Candi-Word-Cards.pdf'), 'en')
    kI = ('/downloads/Kartu-Kata-Candi.pdf', '/downloads/cards-thumb-id.webp', 'Kartu Kata Candi', t['tagKI'], t['descKI'], mb('Kartu-Kata-Candi.pdf'), 'id')
    kcards = ''.join(
        f'<article class="book map"><img src="{cv}" alt="" width="900" height="636" loading="lazy"><div><h3 lang="{bl}">{ttl}</h3>'
        f'<span class="tag">{tg}</span><p{" lang=id" if bl == "id" else ""}>{ds}</p><p class="meta">{t["metaK"].format(mb=m)}</p>'
        f'<a class="dl" href="{pdf}" download>{DLICON}{t["dl"]}</a></div></article>'
        for pdf, cv, ttl, tg, ds, m, bl in ([kE, kI] if k == 'en' else [kI, kE]))
    pE = ('/downloads/Build-a-Candi-Paper-Models.pdf', '/downloads/models-cover-en.webp', 'Build a Candi! Paper Models', t['tagPE'], t['descPE'], mb('Build-a-Candi-Paper-Models.pdf'), 'en')
    pI = ('/downloads/Ayo-Membuat-Candi-Model-Kertas.pdf', '/downloads/models-cover-id.webp', 'Ayo Membuat Candi! Model Kertas', t['tagPI'], t['descPI'], mb('Ayo-Membuat-Candi-Model-Kertas.pdf'), 'id')
    pcards = mk([pE, pI] if k == 'en' else [pI, pE], t['metaP'])
    p3 = '/downloads/paper-models/' if k == 'en' else '/id/downloads/model-kertas/'
    p3t = 'See them fold in 3D' if k == 'en' else 'Lihat cara melipatnya dalam 3D'
    pcards = pcards.replace('</a></div></article>', f'</a><a class="dl alt" href="{p3}">▶ {p3t}</a></div></article>')
    bmE = ('/downloads/Candi-Atlas-Bookmarks.pdf', '/downloads/bookmarks-cover-en.webp', 'Temple Bookmarks', t['tagPE'], t['descBE'], mb('Candi-Atlas-Bookmarks.pdf'), 'en')
    bmI = ('/downloads/Candi-Atlas-Pembatas-Buku.pdf', '/downloads/bookmarks-cover-id.webp', 'Pembatas Buku Candi', t['tagPI'], t['descBI'], mb('Candi-Atlas-Pembatas-Buku.pdf'), 'id')
    bmcards = mk([bmE, bmI] if k == 'en' else [bmI, bmE], t['metaB'])
    mE = ('Ancient-Temples-of-Indonesia-map', '/downloads/map-thumb-en.webp', 'Ancient Temples of Indonesia', t['tagME'], t['descME'], 'en')
    mI = ('Peta-Candi-Candi-Kuno-Indonesia', '/downloads/map-thumb-id.webp', 'Peta Candi-Candi Kuno Indonesia', t['tagMI'], t['descMI'], 'id')
    tE = ('Trowulan-Majapahit-Royal-City-Map', '/downloads/trowulan-thumb-en.webp', 'Trowulan: Majapahit’s Royal City', t['tagE'], t['descTE'], 'en')
    tI = ('Peta-Trowulan-Kota-Raja-Majapahit', '/downloads/trowulan-thumb-id.webp', 'Trowulan: Kota Raja Majapahit', t['tagI'], t['descTI'], 'id')
    rE = ('Rajasa-Dynasty-Family-Tree', '/downloads/rajasa-thumb-en.webp', 'The Rajasa Dynasty', t['tagE'], t['descRE'], 'en')
    rI = ('Silsilah-Wangsa-Rajasa', '/downloads/rajasa-thumb-id.webp', 'Wangsa Rajasa', t['tagI'], t['descRI'], 'id')
    yE = ('Kings-of-Sriwijaya-Timeline', '/downloads/sriwijaya-thumb-en.webp', 'The Kings of Sriwijaya', t['tagE'], t['descYE'], 'en')
    yI = ('Raja-Raja-Sriwijaya', '/downloads/sriwijaya-thumb-id.webp', 'Raja-Raja Sriwijaya', t['tagI'], t['descYI'], 'id')
    jE = ('Jung-Jawa-Ship-Poster', '/downloads/jung-jawa-thumb-en.webp', 'Jung Jawa: Java’s Giant Ship', t['tagE'], t['descJE'], 'en')
    jI = ('Poster-Jung-Jawa', '/downloads/jung-jawa-thumb-id.webp', 'Jung Jawa: Kapal Raksasa Zaman Majapahit', t['tagI'], t['descJI'], 'id')
    lE = ('Daily-Life-in-Majapahit', '/downloads/daily-life-thumb-en.webp', 'Daily Life in Majapahit', t['tagE'], t['descLE'], 'en')
    lI = ('Kehidupan-Sehari-hari-di-Majapahit', '/downloads/daily-life-thumb-id.webp', 'Kehidupan Sehari-hari di Majapahit', t['tagI'], t['descLI'], 'id')
    wE = ('What-People-Wore-in-Majapahit', '/downloads/clothes-thumb-en.webp', 'What People Wore in Majapahit', t['tagE'], t['descWE'], 'en')
    wI = ('Pakaian-Orang-Majapahit', '/downloads/clothes-thumb-id.webp', 'Pakaian Orang Majapahit', t['tagI'], t['descWI'], 'id')
    poster = lambda items, cls, h: ''.join(
        f'<article class="{cls}"><img src="{cv}" alt="" width="900" height="{h}" loading="lazy"><div><h3 lang="{bl}">{ttl}</h3>'
        f'<span class="tag">{tg}</span><p{" lang=id" if bl == "id" else ""}>{ds}</p><p class="meta">{t["metaO"]}</p><div class="dls">'
        + ''.join(f'<a class="dl" href="/downloads/{base}-{sz}.pdf" download>{DLICON}{t["dl"]} · {sz} ({mb(base + "-" + sz + ".pdf")} MB)</a>' for sz in ('A2', 'A3'))
        + '</div></div></article>'
        for base, cv, ttl, tg, ds, bl in items)
    ocards = poster([rE, rI, yE, yI, jE, jI] if k == 'en' else [rI, rE, yI, yE, jI, jE], 'book', 1273)
    owide = poster([lE, lI, wE, wI] if k == 'en' else [lI, lE, wI, wE], 'book map', 636)
    maps = [mE, mI, tE, tI] if k == 'en' else [mI, mE, tI, tE]
    mcards = ''.join(
        f'<article class="book map"><img src="{cv}" alt="" width="900" height="637" loading="lazy"><div><h3 lang="{bl}">{ttl}</h3>'
        f'<span class="tag">{tg}</span><p{" lang=id" if bl == "id" else ""}>{ds}</p><p class="meta">{t["metaM"]}</p><div class="dls">'
        + ''.join(f'<a class="dl" href="/downloads/{base}-{sz}.pdf" download>{DLICON}{t["dl"]} · {t[sz.lower()]} ({mb(base + "-" + sz + ".pdf")} MB)</a>' for sz in ('A3', 'A4'))
        + '</div></div></article>'
        for base, cv, ttl, tg, ds, bl in maps)
    cards = ''.join(
        f'<article class="book"><img src="{cv}" alt="" width="596" height="843" loading="lazy"><div><h3 lang="{bl}">{ttl}</h3>'
        f'<span class="tag">{tg}</span><p{" lang=id" if bl == "id" else ""}>{ds}</p><p class="meta">{t["meta"].format(mb=m)}</p>'
        f'<a class="dl" href="{pdf}" download>{DLICON}{t["dl"]}</a></div></article>'
        for pdf, cv, ttl, tg, ds, m, bl in books)
    cards2 = mk(books2, t['meta2'])
    cards3 = mk(books3, t['meta3'])
    cards4 = mk(books4, t['meta4'])
    cards5 = mk(books5, t['meta5'])
    mini = ''
    for fe, te, de, fi, ti, di, cv, n in MINI:
        e = (f'/downloads/{fe}.pdf', f'/downloads/mini-{cv}-en.webp', te, t['tagE'], de if k == 'en' else 'Buku mini yang sama dalam bahasa Inggris.', mb(fe + '.pdf'), 'en')
        i = (f'/downloads/{fi}.pdf', f'/downloads/mini-{cv}-id.webp', ti, t['tagI'], di, mb(fi + '.pdf'), 'id')
        mini += mk([e, i] if k == 'en' else [i, e], t['metaN'].replace('{n}', str(n)))
    W = dict(en=('Desktop Wallpapers', 'Dress up your computer with ancient Indonesia. Every wallpaper comes in a light and a dark version, for normal and for ultra-wide screens.', 'Light', 'Dark', 'Normal screen', 'Ultra-wide', 'light version', 'dark version'),
             id=('Wallpaper Desktop', 'Hiasi layar komputermu dengan Indonesia kuno. Setiap wallpaper tersedia dalam versi terang dan gelap, untuk layar biasa dan layar ultra-wide.', 'Terang', 'Gelap', 'Layar biasa', 'Layar ultra-wide', 'versi terang', 'versi gelap'))[k]
    wl = lambda f, v, w, lab, px, alt: (lambda n: f'<a class="dl{alt}" href="/downloads/{n}" download>{DLICON}<span>{lab}<small>{px} · {os.path.getsize(os.path.join(DIST, "downloads", n))/1e6:.1f} MB</small></span></a>')(f'wallpapers/Candi-Atlas-{f}-{v}{w}.{"png" if v == "light" else "jpg"}')
    wcards = ''.join(f'<article class="book wp" data-both><div><h3 lang="id">{ttl}</h3><p>{e if k == "en" else i}</p></div><div class="wpi">'
        + ''.join(f'<div><img src="/downloads/wallpapers/thumb-{f.lower()}-{v}.webp" alt="{ttl}, {W[a + 4]}" width="800" height="450" loading="lazy"><b>{W[a]}</b>{wl(f, v, "", W[4], "3840 × 2160", "")}{wl(f, v, "-ultra-wide", W[5], "5120 × 2160", " alt")}</div>' for v, a in (('light', 2), ('dark', 3)))
        + '</div></article>' for f, ttl, e, i in WALL)
    Q = dict(en=('Phone Wallpapers', 'Five watercolour temples for your phone, in light and dark. Lock screens leave room for the clock, home screens stay calm behind your apps. They are artist’s impressions: the temples are simplified and the landscapes are imagined.', 'Lock screen', 'Home screen', 'phone wallpaper'),
             id=('Wallpaper Ponsel', 'Lima candi bergaya cat air untuk ponselmu, dalam versi terang dan gelap. Layar kunci menyisakan ruang untuk jam, layar utama tetap tenang di balik aplikasimu. Semuanya gambaran seniman: bentuk candinya disederhanakan dan pemandangannya hasil imajinasi.', 'Layar kunci', 'Layar utama', 'wallpaper ponsel'))[k]
    pl = lambda f, s, v, lab, alt: (lambda n: f'<a class="dl{alt}" href="/downloads/{n}" download>{DLICON}<span>{lab}<small>1440 × 3200 · {os.path.getsize(os.path.join(DIST, "downloads", n))/1e6:.1f} MB</small></span></a>')(f'phone-wallpapers/Candi-Atlas-{f}-{s}-screen-{v}.jpg')
    phcards = ''.join(f'<article class="book wp ph" data-both><div><h3 lang="id">{ttl}</h3><p>{e if k == "en" else i}</p></div><div class="wpi">'
        + ''.join(f'<div><img src="/downloads/phone-wallpapers/thumb-{f.lower()}-{v}.webp" alt="{ttl}, {Q[4]}, {W[a + 4]}" width="700" height="710" loading="lazy"><b>{W[a]}</b>{pl(f, "lock", v, Q[2], "")}{pl(f, "home", v, Q[3], " alt")}</div>' for v, a in (('light', 2), ('dark', 3)))
        + '</div></article>' for f, ttl, e, i in PHONE)
    # filter by type (and by language: every item comes in both)
    kinds = [('ebooks', t['h2'], 5), ('mini', t['h2n'], len(MINI)), ('activity', t['h2a'], 1), ('colouring', t['h2c'], 2), ('cards', t['h2k'], 1), ('craft', t['h2p'], 2), ('posters', t['h2o'], 5), ('maps', t['h2m'], 2), ('wallpapers', W[0], len(WALL)), ('phone', Q[0], len(PHONE))]
    F = dict(en=('What are you looking for?', 'Everything', 'Language', 'Both', 'English', 'Indonesian'), id=('Cari unduhan apa?', 'Semua', 'Bahasa', 'Keduanya', 'Inggris', 'Indonesia'))[k]
    chip = lambda a, v, lab, on, n='': f'<button type="button" class="chip" data-{a}="{v}" aria-pressed="{"true" if on else "false"}">{lab}{f" <small>{n}</small>" if n else ""}</button>'
    filt = (f'<div class="filt" id="filter"><div role="group" aria-labelledby="ft"><b id="ft">{F[0]}</b><div class="chips">'
            + chip('k', 'all', F[1], True, sum(x[2] for x in kinds)) + ''.join(chip('k', a, b, False, n) for a, b, n in kinds)
            + f'</div></div><div role="group" aria-labelledby="fl"><b id="fl">{F[2]}</b><div class="chips">'
            + chip('l', 'all', F[3], True) + chip('l', 'en', F[4], False) + chip('l', 'id', F[5], False) + '</div></div></div>')
    en_cur = 'aria-current="true"' if k == 'en' else ''
    id_cur = 'aria-current="true"' if k == 'id' else ''
    en_href = t['here'] if k == 'en' else t['other']
    id_href = t['here'] if k == 'id' else t['other']
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']} · The Candi Atlas</title>
<meta name="description" content="{html.escape(t['desc'])}">
<link rel="canonical" href="{BASE}{t['here']}">
<link rel="alternate" hreflang="en" href="{BASE}/downloads/"><link rel="alternate" hreflang="id" href="{BASE}/id/downloads/">
<meta property="og:title" content="{t['title']} · The Candi Atlas"><meta property="og:description" content="{html.escape(t['desc'])}">
<meta property="og:image" content="{BASE}/downloads/cover-{k}.webp"><meta property="og:url" content="{BASE}{t['here']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>{CSS}
{WPCSS}</style>
</head>
<body>
<div class="band" aria-hidden="true"></div>
<div class="top wrap">
  {brand.format(home=t['home'])}
  <div class="tright"><a class="back" href="{t['home']}">{t['back']}</a>
  <div class="lang" role="group" aria-label="Language / Bahasa"><a href="{en_href}" hreflang="en" lang="en" {en_cur}>{FLAG_EN}<span>EN</span><span class="sr">English</span></a><a href="{id_href}" hreflang="id" lang="id" {id_cur}>{FLAG_ID}<span>ID</span><span class="sr">Bahasa Indonesia</span></a></div></div>
</div>
<header class="hero"><div class="wrap hrow">
  <div class="hcard"><h1>{t['title']}</h1><p>{t['lead']}</p><span class="free">{t['free']}</span></div>
  <div class="kan"><div class="bubble">{t['bubble']}</div><img src="/kancil/hello.webp" alt="Si Kancil" width="600" height="825"></div>
</div></header>
<main class="wrap">
  {filt}
  <section class="dsec" data-t="ebooks"><h2>{t['h2']}</h2>
  <div class="books">{cards}</div>
  <div class="books">{cards2}</div>
  <div class="books">{cards3}</div>
  <div class="books">{cards4}{cards5}</div></section>
  <section class="dsec" data-t="mini"><h2 id="mini">{t['h2n']}</h2>
  <p style="margin:-10px 0 18px;font-size:16px">{t['leadN']}</p>
  <div class="books">{mini}</div></section>
  <section class="dsec" data-t="activity"><h2>{t['h2a']}</h2>
  <div class="books">{acards}</div></section>
  <section class="dsec" data-t="colouring"><h2>{t['h2c']}</h2>
  <div class="books">{ccards}</div></section>
  <section class="dsec" data-t="cards"><h2>{t['h2k']}</h2>
  <div class="books maps">{kcards}</div></section>
  <section class="dsec" data-t="craft"><h2>{t['h2p']}</h2>
  <div class="books">{bmcards}</div>
  <div class="books">{pcards}</div></section>
  <section class="dsec" data-t="posters"><h2 id="posters">{t['h2o']}</h2>
  <div class="books">{ocards}</div>
  <div class="books maps">{owide}</div></section>
  <section class="dsec" data-t="maps"><h2>{t['h2m']}</h2>
  <div class="books maps">{mcards}</div></section>
  <section class="dsec" data-t="wallpapers"><h2 id="wallpapers">{W[0]}</h2>
  <p style="margin:-10px 0 18px;font-size:16px">{W[1]}</p>
  <div class="books wps">{wcards}</div></section>
  <section class="dsec" data-t="phone"><h2 id="phone">{Q[0]}</h2>
  <p style="margin:-10px 0 18px;font-size:16px;max-width:900px">{Q[1]}</p>
  <div class="books wps">{phcards}</div></section>
  <div class="note"><b>{t['noteH']}</b>{t['note']}</div>
</main>
{FILTERJS}
<footer class="wrap">{t['foot']}</footer>
</body>
</html>
'''
os.makedirs(os.path.join(DIST, 'downloads'), exist_ok=True)
os.makedirs(os.path.join(DIST, 'id', 'downloads'), exist_ok=True)
open(os.path.join(DIST, 'downloads', 'index.html'), 'w', encoding='utf-8').write(page('en'))
open(os.path.join(DIST, 'id', 'downloads', 'index.html'), 'w', encoding='utf-8').write(page('id'))
exec(open(os.path.join(HERE, 'papermodels.py'), encoding='utf-8').read())
if __name__ == '__main__' or __file__.endswith('downloads.py'):
    exec(open(os.path.join(HERE, 'sidenav.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, 'sidenav.py')})
    exec(open(os.path.join(HERE, 'counter.py'), encoding='utf-8').read(), {'__file__': os.path.join(HERE, 'counter.py')})
print('downloads pages written')
