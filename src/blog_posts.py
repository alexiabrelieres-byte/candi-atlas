# The Candi Atlas blog: articles (EN + ID). Each Indonesian text is written on its own, not translated word for word.
# Body text is HTML: <h2>, <p>, <ul>, <blockquote>, and <aside class="ks"> for a "Kancil says" box.

TOPICS = [
    ('myths', 'Myths & legends', 'Mitos & legenda', '#ED6A5A'),
    ('life', 'Daily life', 'Kehidupan sehari-hari', '#F4F1BB'),
    ('travel', 'Travel', 'Jalan-jalan', '#9BC1BC'),
    ('questions', 'Big questions', 'Pertanyaan besar', '#C9B6D9'),
    ('behind', 'Behind the scenes', 'Di balik layar', '#F2C6A0'),
]

LINKS = [('Candi Sambisari', 'candi-sambisari'), ('Candi Ijo', 'candi-ijo'), ('Plaosan Lor', 'candi-plaosan'), ('Candi Plaosan', 'candi-plaosan'),
    ('Candi Penataran', 'candi-penataran'), ('Penataran', 'candi-penataran'), ('Candi Sukuh', 'candi-sukuh'), ('Candi Cetho', 'candi-cetho'),
    ('Candi Kidal', 'candi-kidal'), ('Candi Brahu', 'candi-brahu'), ('Candi Singosari', 'candi-singosari'), ('Candi Sewu', 'candi-sewu'),
    ('Ratu Boko', 'ratu-boko'), ('Prambanan', 'prambanan'), ('Borobudur', 'borobudur')]

POSTS = [
# ---------------------------------------------------------------- 1. Myths
dict(slug='roro-jonggrang-prambanan', idslug='legenda-roro-jonggrang-prambanan', topic='myths', date='2026-12-26', kancil='curious',
en=dict(
 seo='Roro Jonggrang Legend vs the Real History of Prambanan',
 title='Built in one night? The real story behind Roro Jonggrang',
 dek='A furious prince, an army of spirits and a princess who outsmarted them all. Then there’s what the stones actually say.',
 body='''
<p>Every Indonesian child knows this one. Prince Bandung Bondowoso conquers the kingdom of Boko, kills its giant king, and then (smooth move) asks the dead king’s daughter, Roro Jonggrang, to marry him. She can’t exactly say “no thanks, you murdered my dad”, so she sets him an impossible task: build a thousand temples in a single night.</p>
<p>Bandung, being the kind of man who has an army of spirits on speed dial, gets to work. By the small hours he is on temple number 999. Panicking, Roro Jonggrang wakes the village women and tells them to start pounding rice and to light fires in the east. The roosters think it’s dawn and start crowing. The spirits drop their tools and flee. Bandung, one temple short and very much not amused, curses the princess and turns her into stone: the thousandth statue.</p>
<p>It’s a brilliant story. It’s also, as you may have guessed, not quite how Prambanan was built.</p>
<h2>What the stones say</h2>
<p>Prambanan has a birth certificate of sorts. The <strong>Shivagrha inscription</strong>, dated <strong>856 CE</strong>, describes the inauguration of a great temple compound for Shiva, the “House of Shiva”, which matches Prambanan very closely. It even describes a river being moved so that it would run past the temple. That is not a one-night job. That’s civil engineering.</p>
<p>Historians link the start of the work to the reign of Rakai Pikatan of the Mataram kingdom, and later kings such as Balitung kept adding to it. In other words, the compound grew over decades and generations, not hours.</p>
<h2>A thousand temples? Not even close</h2>
<p>Prambanan originally had <strong>240 temples</strong>: three great ones for Shiva, Vishnu and Brahma, three for their animal mounts, and more than two hundred small shrines in rows around them. Impressive, but nowhere near a thousand.</p>
<p>The number in the legend probably comes from Prambanan’s Buddhist neighbour, <strong>Candi Sewu</strong>. <em>Sewu</em> means “thousand” in Javanese, which is a generous way of counting its 249 buildings. Sewu is older than Prambanan and Buddhist rather than Hindu, but in the legend the two simply merged into one very busy night.</p>
<aside class="ks"><b>Kancil says</b> Bandung Bondowoso had spirits. The real builders had chisels, buffalo, a lot of rice, and probably a few arguments about where the stones should go.</aside>
<h2>So who is the stone princess?</h2>
<p>Go into the northern chamber of the great Shiva temple and you’ll meet her: a beautiful statue of the goddess <strong>Durga</strong> defeating the buffalo demon Mahisa. Javanese storytellers, long after the temple’s builders were gone, decided that this calm, powerful woman was the cursed princess. That’s why Prambanan is still often called <em>Candi Roro Jonggrang</em>.</p>
<p>The same story also gave names to other places. The hilltop ruins of <strong>Ratu Boko</strong> (“King Boko”), a few kilometres away, are named after the giant king of the legend.</p>
<h2>Why the legend matters anyway</h2>
<p>For centuries Prambanan was a field of collapsed stone, shaken down by earthquakes and overgrown. Imagine walking past it with no inscription to read: of course you’d explain it with spirits and curses. The legend is how people made sense of something so huge that it seemed impossible.</p>
<p>The rebuilding took far longer than one night too. Work on putting the fallen stones back started in 1918, and the great Shiva temple was finished only in 1953. Then the 2006 Yogyakarta earthquake damaged the compound again, and the restorers went back to work. Bandung Bondowoso would have hated it.</p>
<p>So next time you visit, say hello to Durga in her chamber. She’s much older than the legend, and she has never needed a thousand temples to make an impression.</p>
''',
 sources=[('Prambanan (Wikipedia)', 'https://en.wikipedia.org/wiki/Prambanan'),
          ('Roro Jonggrang (Wikipedia)', 'https://en.wikipedia.org/wiki/Roro_Jonggrang'),
          ('Prambanan Temple Compounds (UNESCO)', 'https://whc.unesco.org/en/list/642/'),
          ('Mitos dan legenda Candi Prambanan (Gramedia)', 'https://www.gramedia.com/literasi/mitos-dan-legenda-candi-prambanan/')]),
id=dict(
 seo='Legenda Roro Jonggrang dan Sejarah Asli Candi Prambanan',
 title='Dibangun dalam semalam? Kisah sebenarnya di balik Roro Jonggrang',
 dek='Pangeran yang marah, pasukan jin, dan putri cerdik yang mengakali mereka semua. Lalu, apa kata batu-batu candinya?',
 body='''
<p>Hampir semua anak Indonesia pernah mendengar cerita ini. Bandung Bondowoso menaklukkan Kerajaan Boko, mengalahkan rajanya yang raksasa, lalu (dengan percaya diri luar biasa) melamar putri sang raja, Roro Jonggrang. Tentu saja sang putri tidak sudi menikah dengan orang yang baru saja membunuh ayahnya. Tapi menolak terang-terangan juga berbahaya. Jadi ia mengajukan syarat yang mustahil: seribu candi, selesai dalam satu malam.</p>
<p>Bandung Bondowoso, yang punya pasukan jin, langsung bekerja. Menjelang subuh, candi ke-999 sudah berdiri. Roro Jonggrang panik. Ia membangunkan para perempuan desa untuk menumbuk padi dan menyalakan api di sebelah timur. Ayam jago mengira pagi sudah tiba lalu berkokok, dan para jin kabur meninggalkan pekerjaannya. Bandung yang kurang satu candi pun murka. Ia mengutuk Roro Jonggrang menjadi arca batu, sebagai pelengkap candi yang keseribu.</p>
<p>Ceritanya seru sekali. Tapi, seperti yang mungkin sudah kamu duga, bukan begitu cara Prambanan dibangun.</p>
<h2>Apa kata prasastinya?</h2>
<p>Prambanan punya semacam “akta kelahiran”, yaitu <strong>Prasasti Siwagrha</strong> yang berangka tahun <strong>856 Masehi</strong>. Prasasti ini menceritakan peresmian sebuah kompleks candi besar untuk Dewa Siwa, “Rumah Siwa”, yang sangat cocok dengan Prambanan. Di dalamnya bahkan disebutkan aliran sungai yang dipindahkan supaya mengalir di dekat candi. Itu jelas bukan pekerjaan semalam. Itu proyek teknik sipil!</p>
<p>Para sejarawan menghubungkan awal pembangunannya dengan masa Rakai Pikatan dari Kerajaan Mataram Kuno, lalu raja-raja sesudahnya, seperti Balitung, terus menambah dan memperluasnya. Jadi kompleks ini tumbuh selama puluhan tahun, dari satu generasi ke generasi berikutnya.</p>
<h2>Seribu candi? Jauh dari itu</h2>
<p>Awalnya Prambanan punya <strong>240 candi</strong>: tiga candi utama untuk Siwa, Wisnu, dan Brahma, tiga candi untuk wahana atau kendaraan mereka, serta lebih dari dua ratus candi kecil yang berjajar mengelilinginya. Banyak sekali, tapi tetap jauh dari seribu.</p>
<p>Angka seribu itu kemungkinan datang dari tetangganya, <strong>Candi Sewu</strong>. Dalam bahasa Jawa, <em>sewu</em> berarti seribu, padahal bangunannya “hanya” 249. Candi Sewu lebih tua dari Prambanan dan bercorak Buddha, bukan Hindu. Dalam legenda, keduanya seolah melebur menjadi satu malam yang sangat sibuk.</p>
<aside class="ks"><b>Kata Kancil</b> Bandung Bondowoso punya pasukan jin. Para pembangun sungguhan punya pahat, kerbau, banyak sekali nasi, dan mungkin sesekali berdebat soal letak batu.</aside>
<h2>Lalu, siapa putri yang menjadi batu?</h2>
<p>Masuklah ke bilik utara Candi Siwa, dan kamu akan bertemu dengannya: arca <strong>Dewi Durga</strong> yang sedang mengalahkan Mahisasura, raksasa berwujud kerbau. Jauh setelah para pembangunnya tiada, masyarakat Jawa menganggap sosok perempuan yang tenang dan perkasa ini sebagai sang putri yang dikutuk. Karena itulah Prambanan sampai sekarang sering disebut <em>Candi Roro Jonggrang</em>.</p>
<p>Legenda yang sama juga memberi nama tempat lain. Reruntuhan di atas bukit tak jauh dari sana dikenal sebagai <strong>Ratu Boko</strong>, mengambil nama raja raksasa dalam cerita itu.</p>
<h2>Kenapa legendanya tetap penting</h2>
<p>Selama berabad-abad, Prambanan berupa tumpukan batu yang runtuh karena gempa dan tertutup semak. Bayangkan melewatinya tanpa bisa membaca prasasti apa pun. Wajar kalau orang menjelaskannya dengan cerita jin dan kutukan. Legenda adalah cara masyarakat memahami sesuatu yang begitu besar sampai terasa mustahil.</p>
<p>Membangunnya kembali juga butuh waktu jauh lebih lama dari semalam. Pemugaran dimulai pada 1918, dan Candi Siwa baru selesai pada 1953. Lalu gempa Yogyakarta tahun 2006 merusak kompleks ini lagi, dan para pemugar kembali bekerja. Bandung Bondowoso pasti tidak sabar.</p>
<p>Jadi, kalau berkunjung nanti, sapalah Dewi Durga di biliknya. Ia jauh lebih tua dari legendanya, dan tidak perlu seribu candi untuk membuat orang terpukau.</p>
''',
 sources=[('Prambanan (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Prambanan'),
          ('Roro Jonggrang (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Roro_Jonggrang'),
          ('Kompleks Candi Prambanan (UNESCO)', 'https://whc.unesco.org/en/list/642/'),
          ('Mitos dan legenda Candi Prambanan (Gramedia)', 'https://www.gramedia.com/literasi/mitos-dan-legenda-candi-prambanan/')])),

# ---------------------------------------------------------------- 2. Daily life
dict(slug='ancient-javanese-food', idslug='makanan-jawa-kuno', topic='life', date='2026-12-26', kancil='wow',
en=dict(
 seo='What Did Ancient Javanese People Eat? Food in Inscriptions',
 title='What did ancient Javanese people eat? A party menu from 1,100 years ago',
 dek='Buffalo, gourami, dendeng and palm wine, written down on copper plates. Plus two mystery fish nobody can identify.',
 body='''
<p>Most of what we know about ancient Javanese food comes from a slightly surprising place: tax documents.</p>
<p>In the 900s, when a king declared a village a <strong><em>sima</em></strong> (land freed from tax so it could look after a temple), the decision was carved onto copper plates or stone. These inscriptions list the officials who came, the gifts they received, the curses awaiting anyone who broke the agreement… and, best of all, what everyone ate at the party afterwards.</p>
<h2>The guest list of inscriptions</h2>
<p>Several 10th-century inscriptions describe these feasts in detail, including <strong>Taji (901)</strong>, <strong>Panggumulan (902)</strong>, <strong>Watukura I (902)</strong>, <strong>Mantyasih I (907)</strong>, <strong>Rukam (907)</strong> and <strong>Linggasuntan (929)</strong>. Put together, they give us a surprisingly mouth-watering menu.</p>
<h2>On the table</h2>
<ul>
<li><strong>Rice</strong> (<em>wras</em>), of course, and in several styles. Writers on the Taji plates list <em>skul liwet</em>, rice cooked in a pot. Yes, that’s the ancestor of today’s nasi liwet.</li>
<li><strong>Meat:</strong> water buffalo (<em>hadangan</em>), chicken (<em>hayam</em>), goat (<em>wdus</em>) and wild boar (<em>wok</em>).</li>
<li><strong>Salted, dried meat</strong> called <em>deng asin</em>. Say it out loud and you’ll hear it: <em>dendeng</em>.</li>
<li><strong>Eggs</strong> (<em>hantiga</em>, and <em>hantrini</em> in another inscription).</li>
<li><strong>Fish and seafood:</strong> gourami (<em>gurameh</em>), shrimp (<em>hurang</em>), snapper, crab, salted fish and dried fish.</li>
</ul>
<p>And then there are <em>kadiwas</em> and <em>bilunglung</em>, two fish named on the Taji plates that nobody today can identify. Somewhere in Java, a fish has been keeping a secret for 1,100 years.</p>
<aside class="ks"><b>Kancil says</b> Nasi liwet, dendeng, telur and gurami? That’s not ancient history, that’s Sunday lunch.</aside>
<h2>And to drink?</h2>
<p>The star of the drinks list is <strong><em>twak</em></strong>, palm wine, which the Taji inscription says was made from <em>jnu</em> flowers. Another inscription, Watukura, is often said to list about ten alcoholic drinks, including <em>arak</em>, <em>brem</em> (from glutinous rice, still made in Bali and Madiun) and <em>sajeng</em>.</p>
<p>Centuries later, the Majapahit court poem <em>Nagarakretagama</em> (1365) still talks about palm wine, made from coconut or lontar palm sap and served in vessels of gold. Clearly a tradition worth keeping.</p>
<h2>Myth busted: the 1,000-year-old dawet</h2>
<p>You may have read online that the Taji inscription mentions <em>dawet</em>, making Indonesia’s favourite green dessert drink more than a thousand years old. Sadly, the published food lists from Taji don’t include it, and no transcription with the word has turned up. The oldest certain mention of dawet so far comes from the <em>Serat Centhini</em>, written in 1814. Still old! Just not <em>that</em> old.</p>
<h2>Why a feast at all?</h2>
<p>A <em>sima</em> was a legal contract, and the feast was part of making it official. Everyone who ate together became a witness. Sharing buffalo and palm wine was the ancient version of signing on the dotted line, and a far more enjoyable one.</p>
<p>So next time you sit down to nasi liwet with dendeng and an egg, raise your glass of teh manis to the officials of the year 901. They had excellent taste.</p>
''',
 sources=[('Prasasti dan Jejak Kuliner Jawa Kuno (Museum Sonobudoyo)', 'https://sonobudoyo.jogjaprov.go.id/id/tulisan/read/prasasti-dan-jejak-kuliner-jawa-kuno'),
          ('Makanan dan Minuman Orang Jawa 1.100 Tahun Silam (Museum Ullen Sentalu, after Timbul Haryono)', 'https://www.ullensentalu.com/kajian/makanan-dan-minuman-orang-jawa-1100-tahun-silam'),
          ('Kepala Sima, Kuliner dan Status Sosial Masyarakat Jawa Kuno (TIMES Indonesia)', 'https://salatiga.times.co.id/news/berita/ff61p747je/Kepala-Sima-Kuliner-dan-Status-Sosial-Masyarakat-Jawa-Kuno'),
          ('Tuak dan Kawan-kawannya dalam Prasasti Jawa Kuno (Cremiera)', 'https://cremiera.id/cerita/minuman-dalam-prasasti-jawa-kuno/')]),
id=dict(
 seo='Makanan Jawa Kuno: Menu Pesta dalam Prasasti Abad ke-10',
 title='Orang Jawa Kuno makan apa? Menu pesta dari 1.100 tahun lalu',
 dek='Kerbau, gurami, dendeng, dan tuak, tercatat di lempeng tembaga. Ditambah dua jenis ikan misterius yang belum terpecahkan.',
 body='''
<p>Sebagian besar yang kita ketahui tentang makanan Jawa Kuno ternyata berasal dari sumber yang tak terduga: dokumen pajak.</p>
<p>Pada abad ke-10, ketika raja menetapkan sebuah desa sebagai <strong><em>sima</em></strong> (tanah yang dibebaskan dari pajak agar bisa merawat bangunan suci), keputusan itu dipahatkan di lempeng tembaga atau batu. Prasasti-prasasti ini mencatat pejabat yang hadir, hadiah yang mereka terima, kutukan bagi siapa saja yang melanggar… dan yang paling seru: hidangan yang disantap bersama setelah upacara.</p>
<h2>Daftar “undangan” prasastinya</h2>
<p>Beberapa prasasti abad ke-10 menceritakan pesta ini dengan cukup rinci, antara lain <strong>Taji (901)</strong>, <strong>Panggumulan (902)</strong>, <strong>Watukura I (902)</strong>, <strong>Mantyasih I (907)</strong>, <strong>Rukam (907)</strong>, dan <strong>Linggasuntan (929)</strong>. Kalau digabungkan, menunya bikin lapar.</p>
<h2>Yang terhidang di meja</h2>
<ul>
<li><strong>Nasi</strong> (<em>wras</em> berarti beras), dengan beberapa cara masak. Dari lempeng Taji disebut <em>skul liwet</em>, nasi yang ditanak dalam periuk. Betul, inilah leluhur nasi liwet kita.</li>
<li><strong>Daging:</strong> kerbau (<em>hadangan</em>), ayam (<em>hayam</em>), kambing (<em>wdus</em>), dan babi hutan (<em>wok</em>).</li>
<li><strong>Daging asin yang dikeringkan</strong>, disebut <em>deng asin</em>. Coba ucapkan pelan-pelan: kedengarannya seperti <em>dendeng</em>, kan?</li>
<li><strong>Telur</strong> (<em>hantiga</em>, dan di prasasti lain <em>hantrini</em>).</li>
<li><strong>Ikan dan hasil laut:</strong> gurami (<em>gurameh</em>), udang (<em>hurang</em>), kakap, ketam, ikan asin, dan dendeng ikan.</li>
</ul>
<p>Lalu ada <em>kadiwas</em> dan <em>bilunglung</em>, dua jenis ikan dalam Prasasti Taji yang sampai sekarang belum bisa dikenali. Entah di sungai mana, ada ikan yang menyimpan rahasia selama 1.100 tahun.</p>
<aside class="ks"><b>Kata Kancil</b> Nasi liwet, dendeng, telur, dan gurami? Itu sih bukan sejarah kuno, itu menu makan siang hari Minggu!</aside>
<h2>Minumnya apa?</h2>
<p>Bintangnya adalah <strong><em>twak</em></strong> atau tuak. Menurut Prasasti Taji, tuak itu dibuat dari bunga <em>jnu</em>. Prasasti Watukura sering disebut memuat sekitar sepuluh jenis minuman beralkohol, di antaranya <em>arak</em>, <em>brem</em> (dari beras ketan, yang sampai sekarang masih dibuat di Bali dan Madiun), dan <em>sajeng</em>.</p>
<p>Berabad-abad kemudian, kakawin <em>Nagarakretagama</em> (1365) dari Majapahit masih menyebut tuak dari nira kelapa dan nira lontar, yang disajikan dalam wadah emas. Rupanya tradisi ini memang terlalu enak untuk ditinggalkan.</p>
<h2>Mitos dawet berumur seribu tahun</h2>
<p>Mungkin kamu pernah membaca bahwa Prasasti Taji menyebut <em>dawet</em>, sehingga minuman hijau kesayangan kita ini berumur lebih dari seribu tahun. Sayangnya, daftar hidangan Taji yang sudah diterbitkan tidak memuatnya, dan sejauh ini belum ada alih aksara prasasti yang mencantumkan kata itu. Sumber tertua yang pasti tentang dawet sejauh ini adalah <em>Serat Centhini</em> dari tahun 1814. Tetap tua, kok. Hanya saja tidak setua itu.</p>
<h2>Kenapa harus ada pesta?</h2>
<p>Penetapan <em>sima</em> adalah semacam perjanjian hukum, dan makan bersama adalah bagian dari pengesahannya. Semua yang ikut makan menjadi saksi. Berbagi daging kerbau dan tuak adalah “tanda tangan” versi zaman dulu, dan jelas jauh lebih menyenangkan.</p>
<p>Jadi, lain kali kamu makan nasi liwet dengan dendeng dan telur, angkat gelas teh manismu untuk para pejabat tahun 901. Selera mereka memang juara.</p>
''',
 sources=[('Prasasti dan Jejak Kuliner Jawa Kuno (Museum Sonobudoyo)', 'https://sonobudoyo.jogjaprov.go.id/id/tulisan/read/prasasti-dan-jejak-kuliner-jawa-kuno'),
          ('Makanan dan Minuman Orang Jawa 1.100 Tahun Silam (Museum Ullen Sentalu, mengutip Timbul Haryono)', 'https://www.ullensentalu.com/kajian/makanan-dan-minuman-orang-jawa-1100-tahun-silam'),
          ('Kepala Sima, Kuliner dan Status Sosial Masyarakat Jawa Kuno (TIMES Indonesia)', 'https://salatiga.times.co.id/news/berita/ff61p747je/Kepala-Sima-Kuliner-dan-Status-Sosial-Masyarakat-Jawa-Kuno'),
          ('Tuak dan Kawan-kawannya dalam Prasasti Jawa Kuno (Cremiera)', 'https://cremiera.id/cerita/minuman-dalam-prasasti-jawa-kuno/')])),

# ---------------------------------------------------------------- 3. Travel
dict(slug='visiting-borobudur', idslug='tips-berkunjung-ke-borobudur', topic='travel', date='2026-12-26', kancil='point',
en=dict(
 seo='Visiting Borobudur: Climbing Rules, Upanat Sandals and Tips',
 title='How to visit Borobudur without being that tourist',
 dek='Special sandals, timed climbs and one wish-granting myth you really shouldn’t try. A friendly guide to the new rules.',
 body='''
<p>Borobudur is about 1,200 years old, and it has survived volcanic eruptions, centuries under ash and jungle, and an earthquake. What it was never designed for is millions of pairs of trainers. So the rules for visiting have changed, and if you haven’t been for a few years, here’s what to expect.</p>
<h2>1. Book the climb, not just the park</h2>
<p>Walking around the temple grounds and climbing the monument itself are now two different things. To go up, you need a <strong>temple structure ticket</strong> for a timed session, with a local guide, and numbers per session are limited. Book online in advance on the official Borobudur ticket site, especially in holiday season. Prices and session times change, so check there rather than trusting an old blog post (including, one day, this one).</p>
<h2>2. Meet your new shoes: upanat</h2>
<p>Before you climb, your shoes come off and you put on <strong>upanat</strong>, woven sandals of pandan leaf with a coconut-shell toe grip and a soft foam sole. The name is an old word for footwear.</p>
<p>The best part is where the design comes from. A local craftsman, Pak Basiyo, had been making these sandals since 1997. When conservators at the Borobudur Conservation Office studied the temple’s reliefs, they found a match on <strong>Karmawibhangga panel 150</strong>, where two people offer footwear to a Brahmin. So when you wear upanat, you’re wearing something carved on the temple itself.</p>
<p>It isn’t just a cute idea. A survey by the conservation office in 2010 found that about <strong>70% of the stair stones were already worn</strong>. Soft sandals rub the stone far less than hard soles.</p>
<aside class="ks"><b>Kancil says</b> Free souvenir sandals that protect a World Heritage site? Best deal in Java.</aside>
<h2>3. Hands off the stupas (yes, even for the wish)</h2>
<p>On the round terraces at the top, 72 lattice stupas each hold a Buddha. There is a popular belief, called <em>Kunto Bimo</em>, that if you reach through the holes and touch the Buddha inside, your wish comes true. Please don’t. Reaching into the stupas, sitting or climbing on them, and touching the reliefs are all forbidden, because skin oils, sweat and a million hopeful hands slowly damage the stone. Drones and eating on the monument are not allowed either.</p>
<h2>4. Dress like you’re visiting someone’s holy place</h2>
<p>Apart from the sandals, there’s no strict dress code. But Borobudur is still a living Buddhist site, and pilgrims come here to pray, especially at Waisak. Covering shoulders and knees is simply polite, and a sarong-friendly outfit also keeps the sun off.</p>
<h2>5. Walk it the way it was meant to be walked</h2>
<p>Borobudur is a book in stone with <strong>2,672 relief panels</strong>, and it reads <strong>clockwise</strong>. Pilgrims start at the east stairs and walk round each level with the monument on their right before climbing to the next, moving from the world of desire towards enlightenment at the top. Ask your guide to show you how the stories flow.</p>
<p>Look out for the southeast corner of the base, too. A whole series of 160 reliefs (the Karmawibhangga, about cause and effect) was covered up when the base was enlarged long ago, and only a few panels are left open for you to see. The temple has hidden its most down-to-earth stories under its feet.</p>
<h2>6. One last tip</h2>
<p>Go early, drink plenty of water, and leave time for the museum and the villages around the temple, where people make upanat, pottery and batik. Borobudur isn’t only a monument; it’s a neighbourhood.</p>
''',
 sources=[('Penggunaan sandal khusus untuk pencegahan keausan batu Candi Borobudur (Jurnal Konservasi Cagar Budaya Borobudur, 2022)', 'https://garuda.kemdiktisaintek.go.id/documents/detail/2872477'),
          ('Mengenal Sandal Upanat (Good News From Indonesia)', 'https://www.goodnewsfromindonesia.id/2024/02/19/sandal-upanat'),
          ('Efforts to extend lifespan of Borobudur Temple (Kompas)', 'https://www.kompas.id/baca/english/2021/11/26/efforts-to-extend-lifespan-of-borobudur-temple'),
          ('Borobudur (Wikipedia)', 'https://en.wikipedia.org/wiki/Borobudur'),
          ('Borobudur Temple Compounds (UNESCO)', 'https://whc.unesco.org/en/list/592/')]),
id=dict(
 seo='Tips Berkunjung ke Borobudur: Aturan Naik dan Sandal Upanat',
 title='Cara berkunjung ke Borobudur tanpa jadi turis yang menyebalkan',
 dek='Sandal khusus, jadwal naik candi, dan satu mitos “pengabul permintaan” yang sebaiknya tidak dicoba. Panduan santai untuk aturan barunya.',
 body='''
<p>Borobudur sudah berumur sekitar 1.200 tahun. Ia selamat dari letusan gunung, berabad-abad tertimbun abu dan semak, juga gempa bumi. Yang tidak pernah diperhitungkan pembangunnya adalah jutaan pasang sepatu kets. Karena itu, aturan berkunjung kini berubah. Kalau sudah lama tidak ke sana, ini yang perlu kamu tahu.</p>
<h2>1. Pesan tiket naik candi, bukan cuma tiket taman</h2>
<p>Sekarang, berkeliling halaman candi dan naik ke bangunan candi adalah dua hal yang berbeda. Untuk naik, kamu perlu <strong>tiket struktur candi</strong> pada sesi tertentu, ditemani pemandu lokal, dan jumlah pengunjung per sesi dibatasi. Pesanlah lebih dulu lewat situs resmi tiket Borobudur, terutama saat musim liburan. Harga dan jam sesi bisa berubah, jadi selalu cek di sana, jangan hanya percaya tulisan blog lama (termasuk tulisan ini, suatu hari nanti).</p>
<h2>2. Kenalan dengan alas kaki barumu: upanat</h2>
<p>Sebelum naik, sepatu dilepas dan diganti <strong>upanat</strong>, sandal anyaman pandan dengan penjepit dari batok kelapa dan alas busa yang lembut. Namanya berasal dari kata kuno untuk alas kaki.</p>
<p>Yang paling menarik adalah asal desainnya. Seorang perajin setempat, Pak Basiyo, sudah membuat sandal seperti ini sejak 1997. Ketika para peneliti Balai Konservasi Borobudur mempelajari relief candi, mereka menemukan kecocokannya pada <strong>relief Karmawibhangga panel 150</strong>, yang menggambarkan dua orang mempersembahkan alas kaki kepada seorang brahmana. Jadi, saat memakai upanat, kamu memakai sesuatu yang terpahat di candi itu sendiri.</p>
<p>Ini bukan sekadar gimik. Survei balai konservasi pada 2010 menemukan sekitar <strong>70% batu tangga sudah aus</strong>. Sandal yang lembut jauh lebih ramah bagi batu daripada sol sepatu yang keras.</p>
<aside class="ks"><b>Kata Kancil</b> Dapat sandal untuk oleh-oleh sekaligus ikut menjaga warisan dunia? Ini sih tawaran terbaik se-Jawa!</aside>
<h2>3. Jangan sentuh stupa (iya, walaupun demi permintaan)</h2>
<p>Di teras bundar paling atas ada 72 stupa berterawang, masing-masing berisi arca Buddha. Ada kepercayaan populer bernama <em>Kunto Bimo</em>: kalau tanganmu bisa menyentuh arca Buddha di dalam stupa, keinginanmu akan terkabul. Tolong jangan dicoba. Memasukkan tangan ke stupa, duduk atau memanjat stupa, serta menyentuh relief semuanya dilarang, karena minyak kulit, keringat, dan jutaan tangan penuh harapan perlahan merusak batu. Drone dan makan di atas candi juga tidak diperbolehkan.</p>
<h2>4. Berpakaian seperti bertamu ke tempat suci</h2>
<p>Selain sandal, tidak ada aturan berpakaian yang ketat. Tapi Borobudur masih menjadi tempat ibadah umat Buddha, dan banyak peziarah datang untuk berdoa, apalagi saat Waisak. Menutup bahu dan lutut adalah bentuk sopan santun, dan baju yang tertutup juga melindungimu dari terik matahari.</p>
<h2>5. Jelajahi seperti yang dimaksudkan pembangunnya</h2>
<p>Borobudur adalah buku batu dengan <strong>2.672 panel relief</strong>, dan cara “membacanya” adalah <strong>searah jarum jam</strong>. Peziarah memulai dari tangga timur, mengelilingi tiap lantai dengan candi berada di sisi kanan, lalu naik ke lantai berikutnya: dari dunia keinginan menuju pencerahan di puncak. Mintalah pemandu menunjukkan alur ceritanya.</p>
<p>Jangan lewatkan sudut tenggara bagian kaki candi. Sederet 160 relief Karmawibhangga, tentang sebab dan akibat perbuatan manusia, tertutup ketika kaki candi diperlebar pada masa lalu, dan hanya beberapa panel yang dibiarkan terbuka. Candi ini menyembunyikan cerita-cerita paling membumi di bawah kakinya.</p>
<h2>6. Satu tips lagi</h2>
<p>Datanglah pagi-pagi, bawa air minum yang cukup, dan sisihkan waktu untuk museum serta desa-desa di sekitar candi, tempat orang membuat upanat, gerabah, dan batik. Borobudur bukan hanya sebuah monumen, tapi juga sebuah kampung.</p>
''',
 sources=[('Penggunaan sandal khusus untuk pencegahan keausan batu Candi Borobudur (Jurnal Konservasi Cagar Budaya Borobudur, 2022)', 'https://garuda.kemdiktisaintek.go.id/documents/detail/2872477'),
          ('Mengenal Sandal Upanat (Good News From Indonesia)', 'https://www.goodnewsfromindonesia.id/2024/02/19/sandal-upanat'),
          ('Wisatawan naik Borobudur wajib bersandal upanat (detikJateng)', 'https://www.detik.com/jateng/wisata/d-5908847/wisatawan-naik-borobudur-wajib-bersandal-upanat-ternyata-ini-alasannya'),
          ('Borobudur (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Borobudur'),
          ('Kompleks Candi Borobudur (UNESCO)', 'https://whc.unesco.org/en/list/592/')])),

# ---------------------------------------------------------------- 4. Big questions
dict(slug='returned-heritage', idslug='pemulangan-benda-bersejarah', topic='questions', date='2026-12-26', kancil='curious',
en=dict(
 seo='Who Owns Indonesia’s Heritage? Statues Returned Home',
 title='Who owns a temple’s past?',
 dek='Statues carried off in 1804, a goddess sent home in 1978 and a fossil that flew back in a suitcase. The long road home for Indonesia’s heritage.',
 body='''
<p>In 1804, a Dutch colonial official named <strong>Nicolaus Engelhard</strong> took a liking to some statues at Candi Singosari in East Java. So he had them removed and set up in the garden of his residence in Semarang, as you do. They were later shipped to the Netherlands, and for about two hundred years they stood in a museum in Leiden, a very long way from the temple they were made for.</p>
<p>Stories like this one are behind one of the biggest questions in heritage today: <strong>where do these objects belong?</strong></p>
<h2>The goddess who came home first</h2>
<p>The most famous early return is the <strong>Prajnaparamita</strong>, the serene goddess of wisdom from Singhasari, often linked by local tradition with Queen Ken Dedes. After a long stay in Leiden, the Netherlands returned her to Indonesia in <strong>1978</strong>, and she is now one of the treasures of the National Museum in Jakarta.</p>
<h2>2023: almost 500 objects at once</h2>
<p>In July 2023, the Netherlands announced it would return <strong>472 objects</strong> to Indonesia, following the advice of an expert committee on colonial collections. Among them:</p>
<ul>
<li>the <strong>Lombok treasure</strong>, 335 objects of gold and silver taken by Dutch troops in 1894;</li>
<li><strong>four great statues from Singasari</strong>, including the ones Engelhard had carried off;</li>
<li>a <strong>keris from Klungkung</strong> in Bali;</li>
<li><strong>132 works of modern Balinese art</strong> from the Pita Maha collection.</li>
</ul>
<p>One Leiden museum reportedly had to reinforce its floor just to hold the heavy Singasari statues. Getting them home was not a small job either.</p>
<h2>2025: Java Man flies home</h2>
<p>In September 2025, the Dutch government agreed to return the <strong>Dubois collection</strong>, about <strong>28,000 fossils</strong> dug up in Java and Sumatra in the late 1800s. The most famous piece is the skullcap of “Java Man”, found at Trinil in East Java in 1891 and one of the first fossils of <em>Homo erectus</em> ever discovered. In December 2025, key pieces went on show at the National Museum in Jakarta, more than 130 years after they left. Indonesia had first asked for them back in 1949.</p>
<aside class="ks"><b>Kancil says</b> 130 years away from home! And I complain when my trip to Trowulan takes three hours.</aside>
<h2>Not only in the Netherlands</h2>
<p>Indonesian heritage is spread around the world. In 1896, for example, the colonial government let King Chulalongkorn of Siam take home several cartloads of sculptures from Borobudur, and many of them are still in Bangkok. Other pieces are in museums and private collections across Europe, America and Asia.</p>
<h2>So, who owns the past?</h2>
<p>People who support returns say that objects taken under colonial rule, often by force, belong with the communities whose ancestors made them. A statue means something different at home: it’s part of a story, a place, sometimes a living faith.</p>
<p>Others point out that a return is only the start. Objects need good care, safe storage and museums that everyone can visit, and some argue that famous pieces seen by millions abroad also help the world learn about Indonesia. Even supporters of returns agree that the work doesn’t end at the airport.</p>
<p>What do you think? Should every object go home, or does it depend on how it left? Tell us in the comments below. This is one debate where everybody has a point.</p>
''',
 sources=[('Colonial collections to be returned to Indonesia and Sri Lanka (Government of the Netherlands, 2023)', 'https://www.government.nl/latest/news/2023/07/06/colonial-collections-to-be-returned-to-indonesia-and-sri-lanka'),
          ('Ceremonial handover of almost 500 colonial objects to Indonesia (DutchNews)', 'https://www.dutchnews.nl/2023/07/ceremonial-handover-of-almost-500-colonial-objects-to-indonesia'),
          ('The Netherlands will return Dubois collection to Indonesia (Government of the Netherlands, 2025)', 'https://www.government.nl/latest/news/2025/09/26/the-netherlands-will-return-dubois-collection-to-indonesia'),
          ('The ‘Java Man’ is now home (National Geographic, 2025)', 'https://www.nationalgeographic.com/history/article/java-man-returns-indonesia'),
          ('Prajnaparamita of Java (Wikipedia)', 'https://en.wikipedia.org/wiki/Prajnaparamita_of_Java'),
          ('Borobudur: later history (Wikipedia)', 'https://en.wikipedia.org/wiki/Borobudur')]),
id=dict(
 seo='Pemulangan Benda Bersejarah Indonesia dari Belanda',
 title='Siapa pemilik masa lalu sebuah candi?',
 dek='Arca yang dibawa pergi pada 1804, dewi yang pulang pada 1978, dan fosil yang terbang kembali di dalam koper. Perjalanan panjang warisan kita pulang ke rumah.',
 body='''
<p>Pada 1804, seorang pejabat kolonial Belanda bernama <strong>Nicolaus Engelhard</strong> rupanya terpikat pada beberapa arca di Candi Singosari, Jawa Timur. Maka arca-arca itu ia bongkar dan pajang di taman rumah dinasnya di Semarang, seolah itu hal yang biasa. Kemudian arca-arca tersebut dikapalkan ke Belanda, dan selama kurang lebih dua ratus tahun berdiri di sebuah museum di Leiden, sangat jauh dari candi tempat asalnya.</p>
<p>Kisah seperti ini memunculkan salah satu pertanyaan terbesar dalam dunia warisan budaya saat ini: <strong>di mana sebenarnya benda-benda ini seharusnya berada?</strong></p>
<h2>Sang dewi yang pulang lebih dulu</h2>
<p>Pemulangan awal yang paling terkenal adalah arca <strong>Prajnaparamita</strong>, dewi kebijaksanaan yang begitu tenang dari Singhasari, yang oleh tradisi setempat sering dikaitkan dengan Ken Dedes. Setelah lama berada di Leiden, Belanda mengembalikannya ke Indonesia pada <strong>1978</strong>. Kini ia menjadi salah satu koleksi paling berharga di Museum Nasional, Jakarta.</p>
<h2>2023: hampir 500 benda sekaligus</h2>
<p>Pada Juli 2023, Belanda mengumumkan akan mengembalikan <strong>472 benda</strong> kepada Indonesia, mengikuti rekomendasi sebuah komite ahli untuk koleksi kolonial. Di antaranya:</p>
<ul>
<li><strong>harta Lombok</strong>, 335 benda emas dan perak yang dirampas tentara Belanda pada 1894;</li>
<li><strong>empat arca besar dari Singasari</strong>, termasuk yang dahulu dibawa Engelhard;</li>
<li>sebilah <strong>keris dari Klungkung</strong>, Bali;</li>
<li><strong>132 karya seni rupa modern Bali</strong> dari koleksi Pita Maha.</li>
</ul>
<p>Konon salah satu museum di Leiden sampai harus memperkuat lantainya demi menopang arca-arca Singasari yang berat itu. Membawanya pulang pun tentu bukan pekerjaan ringan.</p>
<h2>2025: Manusia Jawa terbang pulang</h2>
<p>Pada September 2025, pemerintah Belanda sepakat mengembalikan <strong>koleksi Dubois</strong>, sekitar <strong>28.000 fosil</strong> yang digali di Jawa dan Sumatra pada akhir 1800-an. Yang paling terkenal adalah atap tengkorak “Manusia Jawa” (<em>Pithecanthropus erectus</em>) yang ditemukan di Trinil, Jawa Timur, pada 1891, salah satu fosil <em>Homo erectus</em> pertama yang pernah ditemukan. Pada Desember 2025, fosil-fosil kuncinya dipamerkan di Museum Nasional, Jakarta, lebih dari 130 tahun setelah dibawa pergi. Padahal Indonesia sudah memintanya kembali sejak 1949.</p>
<aside class="ks"><b>Kata Kancil</b> 130 tahun jauh dari rumah! Aku saja sudah mengeluh kalau perjalanan ke Trowulan makan waktu tiga jam.</aside>
<h2>Bukan hanya di Belanda</h2>
<p>Warisan budaya Indonesia tersebar ke seluruh dunia. Pada 1896, misalnya, pemerintah kolonial mengizinkan Raja Chulalongkorn dari Siam membawa pulang beberapa gerobak arca dan relief dari Borobudur, dan banyak di antaranya masih ada di Bangkok sampai sekarang. Benda-benda lain tersimpan di museum dan koleksi pribadi di Eropa, Amerika, dan Asia.</p>
<h2>Jadi, siapa pemilik masa lalu?</h2>
<p>Mereka yang mendukung pemulangan berpendapat bahwa benda yang diambil pada masa penjajahan, sering kali secara paksa, sepatutnya kembali kepada masyarakat yang leluhurnya membuat benda itu. Sebuah arca punya makna yang berbeda di tanah asalnya: ia bagian dari sebuah cerita, sebuah tempat, kadang juga keyakinan yang masih hidup.</p>
<p>Pihak lain mengingatkan bahwa pemulangan barulah langkah awal. Benda-benda itu butuh perawatan yang baik, tempat penyimpanan yang aman, dan museum yang bisa dikunjungi semua orang. Ada pula yang berpendapat bahwa karya terkenal yang dilihat jutaan orang di luar negeri ikut membantu dunia mengenal Indonesia. Bahkan para pendukung pemulangan sepakat bahwa pekerjaannya tidak selesai di bandara.</p>
<p>Bagaimana menurutmu? Apakah semua benda harus pulang, atau tergantung bagaimana dulu ia dibawa pergi? Ceritakan pendapatmu di kolom komentar. Dalam perdebatan yang satu ini, setiap orang punya alasan yang masuk akal.</p>
''',
 sources=[('Colonial collections to be returned to Indonesia and Sri Lanka (Pemerintah Belanda, 2023)', 'https://www.government.nl/latest/news/2023/07/06/colonial-collections-to-be-returned-to-indonesia-and-sri-lanka'),
          ('Pulangnya Para Pendamping Prajnaparamita (Antara)', 'https://www.antaranews.com/mata-indonesia/6/pulangnya-para-pendamping-prajnaparamita'),
          ('The Netherlands will return Dubois collection to Indonesia (Pemerintah Belanda, 2025)', 'https://www.government.nl/latest/news/2025/09/26/the-netherlands-will-return-dubois-collection-to-indonesia'),
          ('The ‘Java Man’ is now home (National Geographic, 2025)', 'https://www.nationalgeographic.com/history/article/java-man-returns-indonesia'),
          ('Prajnaparamita of Java (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Prajnaparamita_of_Java'),
          ('Borobudur (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Borobudur')])),

# ---------------------------------------------------------------- 5. Behind the scenes
dict(slug='how-the-atlas-is-made', idslug='di-balik-layar-candi-atlas', topic='behind', date='2026-12-26', kancil='hello',
en=dict(
 seo='How The Candi Atlas Is Made: Sources, Dates and Maps',
 title='Behind the scenes: how a temple gets onto The Candi Atlas',
 dek='Inscriptions, arguments about dates, dashed pins and a lot of double-checking. Here’s what happens before a candi appears on the map.',
 body='''
<p>People sometimes ask me how long it takes to add one temple to The Candi Atlas. The honest answer is: longer than you’d think, and much longer than Bandung Bondowoso needed. Here’s the recipe.</p>
<h2>Step 1: find out what’s actually known</h2>
<p>Every temple starts with reading. I gather what I can from <strong>inscriptions</strong>, <strong>UNESCO</strong> records, archaeology journals published by <strong>BRIN</strong>, the temple catalogue of the <strong>National Library of Indonesia</strong> (candi.perpusnas.go.id) and, as a first map of the ground, Wikipedia. Wikipedia is a great place to start and a bad place to stop, so every claim gets checked against something more solid.</p>
<h2>Step 2: argue about the date (politely)</h2>
<p>Some temples come with a date carved in stone. Most don’t. Then historians date them by style, by nearby inscriptions or by what was found in the ground, and they don’t always agree.</p>
<p>So the atlas uses a few honest labels. <strong>“c.”</strong> means “around”. <strong>“Debated”</strong> means serious scholars disagree. My favourite example is <strong>Candi Brahu</strong> in Trowulan, which some date to the 10th century and others to the 15th. That’s a 500-year argument about one brick building, and I love it.</p>
<aside class="ks"><b>Kancil says</b> If historians can argue for 500 years about one temple, you’re allowed to argue with your siblings about who finished the rice.</aside>
<h2>Step 3: put a pin in it</h2>
<p>You’d think placing a temple on a map would be easy. Then you meet a ruin in a sugar cane field with three different spellings and two different village names. When I’ve checked a location against a published source, the pin is solid. When I haven’t yet, it gets a <strong>dashed outline</strong>, so you know it’s approximate. I’d rather show you my doubts than hide them.</p>
<h2>Step 4: choose a kingdom</h2>
<p>Temples don’t always fit neatly into one kingdom. <strong>Candi Penataran</strong>, for example, was in use from 1197 until the 15th century, from Kediri all the way into Majapahit. So each temple is placed under the kingdom it’s most linked with, and the notes explain the rest.</p>
<h2>Step 5: draw, scan and share</h2>
<p>The little drawings show a <strong>typical example</strong> of each kind of site (a temple, a gate, a bathing place) rather than a measured plan of every building. Where researchers have made 3D scans, you can turn the temple around on your screen. And visitors can share their own photos: the location data is removed on your phone before anything is sent, so nobody can tell where you were.</p>
<h2>Step 6: say it twice</h2>
<p>Everything on the atlas is written in <strong>English and Bahasa Indonesia</strong>. The Indonesian isn’t a word-for-word copy; it’s written to sound natural, because a site about Indonesian heritage should feel at home in Indonesian.</p>
<h2>Step 7: get it wrong, then fix it</h2>
<p>I check everything, and I still make mistakes. The atlas gets corrected all the time, and some of the best corrections come from readers. If you spot something wrong, or you know a temple I’ve missed, leave a comment below. Si Kancil and I will go and investigate.</p>
''',
 sources=[('UNESCO World Heritage Centre', 'https://whc.unesco.org/'),
          ('BRIN archaeology journals', 'https://ejournal.brin.go.id/'),
          ('Perpustakaan Nasional RI: temple catalogue', 'https://candi.perpusnas.go.id/')]),
id=dict(
 seo='Di Balik Layar The Candi Atlas: Sumber, Tahun, dan Peta',
 title='Di balik layar: bagaimana sebuah candi masuk ke The Candi Atlas',
 dek='Prasasti, perdebatan soal tahun, pin bergaris putus-putus, dan banyak sekali pengecekan ulang. Inilah yang terjadi sebelum sebuah candi muncul di peta.',
 body='''
<p>Ada yang pernah bertanya, berapa lama waktu yang dibutuhkan untuk menambahkan satu candi ke The Candi Atlas? Jawaban jujurnya: lebih lama dari yang kamu kira, dan jelas jauh lebih lama dari Bandung Bondowoso. Begini resepnya.</p>
<h2>Langkah 1: cari tahu apa yang benar-benar diketahui</h2>
<p>Setiap candi dimulai dengan membaca. Saya mengumpulkan informasi dari <strong>prasasti</strong>, catatan <strong>UNESCO</strong>, jurnal arkeologi terbitan <strong>BRIN</strong>, katalog candi <strong>Perpustakaan Nasional RI</strong> (candi.perpusnas.go.id), dan Wikipedia sebagai peta awal. Wikipedia itu tempat yang bagus untuk memulai, tapi bukan tempat untuk berhenti. Jadi setiap keterangan saya cek lagi ke sumber yang lebih kuat.</p>
<h2>Langkah 2: berdebat soal tahun (dengan sopan)</h2>
<p>Ada candi yang tahun pembuatannya terpahat jelas di batu. Tapi sebagian besar tidak. Para sejarawan lalu menentukan umurnya dari gaya bangunan, prasasti di sekitarnya, atau temuan di dalam tanah, dan pendapat mereka tidak selalu sama.</p>
<p>Karena itu, atlas ini memakai beberapa label yang jujur. Kata <strong>“sekitar”</strong> berarti perkiraan. <strong>“Diperdebatkan”</strong> berarti para ahli belum sepakat. Contoh favorit saya adalah <strong>Candi Brahu</strong> di Trowulan: sebagian ahli menyebutnya dari abad ke-10, sebagian lagi dari abad ke-15. Perdebatan 500 tahun untuk satu bangunan bata. Seru, kan?</p>
<aside class="ks"><b>Kata Kancil</b> Kalau para sejarawan saja bisa berdebat 500 tahun soal satu candi, wajar dong kamu berdebat dengan adikmu soal siapa yang menghabiskan nasi.</aside>
<h2>Langkah 3: tancapkan pin di peta</h2>
<p>Menaruh candi di peta kedengarannya gampang. Sampai kamu bertemu reruntuhan di tengah kebun tebu dengan tiga ejaan nama dan dua nama desa yang berbeda. Kalau letaknya sudah saya cocokkan dengan sumber yang diterbitkan, pinnya penuh. Kalau belum, pinnya diberi <strong>garis putus-putus</strong>, tanda bahwa letaknya masih perkiraan. Lebih baik saya tunjukkan keraguan itu daripada menyembunyikannya.</p>
<h2>Langkah 4: pilih kerajaannya</h2>
<p>Candi tidak selalu bisa dimasukkan dengan rapi ke satu kerajaan. <strong>Candi Penataran</strong>, misalnya, digunakan sejak 1197 sampai abad ke-15, dari masa Kediri hingga Majapahit. Jadi setiap candi saya tempatkan di bawah kerajaan yang paling erat hubungannya, dan sisanya dijelaskan dalam catatan.</p>
<h2>Langkah 5: gambar, pindai, dan bagikan</h2>
<p>Gambar-gambar kecil di atlas menunjukkan <strong>contoh umum</strong> tiap jenis situs (candi, gapura, petirtaan), bukan denah terukur setiap bangunan. Kalau para peneliti sudah membuat pindaian 3D, kamu bisa memutar candinya di layar. Pengunjung juga bisa berbagi foto sendiri: data lokasinya dihapus di ponselmu sebelum foto dikirim, jadi tidak ada yang bisa tahu di mana kamu berada.</p>
<h2>Langkah 6: tulis dua kali</h2>
<p>Semua isi atlas ditulis dalam <strong>bahasa Inggris dan bahasa Indonesia</strong>. Versi Indonesianya bukan terjemahan kata per kata, melainkan ditulis supaya terasa alami, karena situs tentang warisan budaya Indonesia memang seharusnya terasa akrab dalam bahasa Indonesia.</p>
<h2>Langkah 7: salah, lalu diperbaiki</h2>
<p>Saya mengecek semuanya, tapi tetap saja kadang keliru. Atlas ini terus diperbaiki, dan beberapa koreksi terbaik justru datang dari pembaca. Kalau kamu menemukan kesalahan, atau tahu candi yang belum ada di atlas, tulis saja di kolom komentar. Saya dan Si Kancil akan segera menyelidikinya.</p>
''',
 sources=[('UNESCO World Heritage Centre', 'https://whc.unesco.org/'),
          ('Jurnal arkeologi BRIN', 'https://ejournal.brin.go.id/'),
          ('Katalog candi Perpustakaan Nasional RI', 'https://candi.perpusnas.go.id/')])),

# ================================================================ second batch
# ---------------------------------------------------------------- 6. Myths
dict(slug='ken-arok-cursed-kris', idslug='ken-arok-keris-mpu-gandring', topic='myths', date='2026-12-26', kancil='wow',
en=dict(
 seo='Ken Arok and the Cursed Kris of Mpu Gandring',
 title='Ken Arok and the cursed kris: ancient Java’s greatest soap opera',
 dek='A thief who became a king, a stolen queen and a blade that killed seven. How much of the story is true?',
 body="""
<p>If Netflix ever wants a Javanese drama with murder, magic and a royal family that can’t stop stabbing each other, the script already exists. It’s called the <em>Pararaton</em>, the “Book of Kings”, and its star is Ken Arok.</p>
<h2>Episode 1: the bad boy</h2>
<p>According to the <em>Pararaton</em>, Ken Arok starts life as a thief and a gambler. A Brahmin sees something special in him and gets him a job with <strong>Tunggul Ametung</strong>, the ruler of Tumapel in East Java. Then Ken Arok catches sight of Tunggul Ametung’s wife, <strong>Ken Dedes</strong>. As she steps down from a carriage, the wind lifts her cloth, and he sees a light glowing from her body. The Brahmin explains: a woman who glows like that will be the mother of kings. Whoever marries her will rule.</p>
<p>You can guess what Ken Arok decides to do.</p>
<h2>Episode 2: the unfinished kris</h2>
<p>He orders a kris from the famous smith <strong>Mpu Gandring</strong> and tells him it must be ready in five months. When Ken Arok comes back, the blade isn’t finished. Furious, he grabs it and stabs the smith with his own kris. As he dies, Mpu Gandring curses the blade: it will kill Ken Arok and seven of his descendants.</p>
<p>Ken Arok, clearly not a man who worries about curses, carries on with the plan. He lends the kris to his friend Kebo Ijo, who shows it off all over town. Then Ken Arok steals it back, kills Tunggul Ametung in the night, and lets everyone blame Kebo Ijo. He marries Ken Dedes, who is already pregnant with Tunggul Ametung’s son, and in <strong>1222</strong> he defeats the king of Kediri and founds the kingdom of <strong>Singhasari</strong>.</p>
<aside class="ks"><b>Kancil says</b> Lesson one: always pay your blacksmith. Lesson two: never lend your murder weapon to a show-off.</aside>
<h2>Episode 3: the curse comes home</h2>
<p>Years later, Ken Dedes’s son <strong>Anusapati</strong> learns who really killed his father. He gets hold of the kris and has Ken Arok killed with it. Then Ken Arok’s son by another wife, <strong>Tohjaya</strong>, stabs Anusapati with the same kris during a cockfight. Tohjaya doesn’t last long either. One cursed blade, a whole family tree trimmed.</p>
<h2>So is any of it true?</h2>
<p>Here’s the twist: there’s another version. The court poem <em>Nagarakretagama</em>, written in 1365 for King Hayam Wuruk of Majapahit (who descended from this very family), tells the story of the same king, called <strong>Rajasa</strong>. In it he is born of the god Shiva himself. There’s no thief, no stolen wife, no cursed kris, and no Tunggul Ametung at all. Anusapati is simply his son. The two books don’t even agree on the dates: the poem says Rajasa died in 1227, while the <em>Pararaton</em> places his death about twenty years later.</p>
<p>Historians treat the <em>Pararaton</em> carefully because it was written long after the events and mixes history with legend. The <em>Nagarakretagama</em> is older, but it was written to flatter the royal family, so of course it leaves out the murders. The truth is probably somewhere in between.</p>
<h2>Where to meet the cast today</h2>
<p>Some of the characters left real traces. <strong>Candi Kidal</strong> near Malang was built as a memorial for Anusapati, and its beautiful Garuda reliefs are worth the trip. And many people link the serene <strong>Prajnaparamita</strong> statue, now in the National Museum in Jakarta, with Ken Dedes herself. Not bad for a woman whose story began with a gust of wind.</p>
""",
 sources=[('Ken Arok (Wikipedia)', 'https://en.wikipedia.org/wiki/Ken_Arok'),
          ('Mpu Gandring (Wikipedia)', 'https://en.wikipedia.org/wiki/Mpu_Gandring'),
          ('Anusapati (Wikipedia)', 'https://en.wikipedia.org/wiki/Anusapati'),
          ('Pararaton (Wikipedia)', 'https://en.wikipedia.org/wiki/Pararaton'),
          ('Ken Dedes (Wikipedia)', 'https://en.wikipedia.org/wiki/Ken_Dedes')]),
id=dict(
 seo='Ken Arok dan Kutukan Keris Mpu Gandring',
 title='Ken Arok dan keris terkutuk: sinetron terseru dari Jawa Kuno',
 dek='Begal yang menjadi raja, permaisuri yang direbut, dan keris yang menelan tujuh nyawa. Seberapa banyak yang benar-benar terjadi?',
 body="""
<p>Kalau suatu hari ada yang ingin membuat sinetron kolosal penuh pembunuhan, kesaktian, dan keluarga kerajaan yang saling tikam, naskahnya sebenarnya sudah ada. Namanya <em>Pararaton</em>, “Kitab Para Raja”, dan pemeran utamanya adalah Ken Arok.</p>
<h2>Episode 1: si anak nakal</h2>
<p>Menurut <em>Pararaton</em>, Ken Arok awalnya seorang perampok dan penjudi. Seorang brahmana melihat sesuatu yang istimewa dalam dirinya dan membantunya mengabdi kepada <strong>Tunggul Ametung</strong>, akuwu Tumapel di Jawa Timur. Lalu Ken Arok melihat istri Tunggul Ametung, <strong>Ken Dedes</strong>. Saat Ken Dedes turun dari kereta, angin menyingkap kainnya, dan Ken Arok melihat cahaya memancar dari tubuhnya. Kata sang brahmana, perempuan yang bercahaya seperti itu kelak menurunkan raja-raja. Siapa pun yang menikahinya akan berkuasa.</p>
<p>Kamu pasti sudah bisa menebak apa yang direncanakan Ken Arok.</p>
<h2>Episode 2: keris yang belum selesai</h2>
<p>Ia memesan keris kepada empu ternama, <strong>Mpu Gandring</strong>, dan meminta keris itu selesai dalam lima bulan. Ketika Ken Arok datang mengambilnya, kerisnya belum rampung. Ken Arok marah, merebut keris itu, dan menikam sang empu dengan keris buatannya sendiri. Menjelang ajal, Mpu Gandring mengutuk: keris itu akan membunuh Ken Arok dan tujuh keturunannya.</p>
<p>Ken Arok rupanya tidak ambil pusing soal kutukan. Ia meminjamkan keris itu kepada temannya, Kebo Ijo, yang memamerkannya ke mana-mana. Lalu Ken Arok mengambilnya kembali diam-diam, membunuh Tunggul Ametung pada malam hari, dan membiarkan semua orang menuduh Kebo Ijo. Ia menikahi Ken Dedes, yang saat itu sudah mengandung anak Tunggul Ametung, dan pada <strong>1222</strong> ia mengalahkan raja Kediri lalu mendirikan Kerajaan <strong>Singhasari</strong>.</p>
<aside class="ks"><b>Kata Kancil</b> Pelajaran pertama: selalu bayar empu kerismu. Pelajaran kedua: jangan pinjamkan senjata rahasiamu kepada teman yang suka pamer.</aside>
<h2>Episode 3: kutukan pulang ke rumah</h2>
<p>Bertahun-tahun kemudian, putra Ken Dedes, <strong>Anusapati</strong>, mengetahui siapa yang sebenarnya membunuh ayahnya. Ia mendapatkan keris itu dan menyuruh orang membunuh Ken Arok dengannya. Lalu putra Ken Arok dari istri lain, <strong>Tohjaya</strong>, menikam Anusapati dengan keris yang sama saat sabung ayam. Tohjaya pun tidak lama berkuasa. Satu keris terkutuk, satu silsilah keluarga yang terpangkas habis.</p>
<h2>Jadi, apakah ini kisah nyata?</h2>
<p>Nah, di sinilah kejutannya: ada versi lain. Kakawin <em>Nagarakretagama</em>, yang ditulis pada 1365 untuk Hayam Wuruk dari Majapahit (keturunan keluarga ini juga), menceritakan raja yang sama dengan nama <strong>Rajasa</strong>. Di situ ia disebut putra Dewa Siwa sendiri. Tidak ada perampok, tidak ada istri yang direbut, tidak ada keris terkutuk, bahkan Tunggul Ametung pun tidak disebut sama sekali. Anusapati disebut sebagai putranya. Tahunnya pun berbeda: menurut kakawin itu Rajasa wafat pada 1227, sedangkan <em>Pararaton</em> menempatkan kematiannya sekitar dua puluh tahun kemudian.</p>
<p>Para sejarawan membaca <em>Pararaton</em> dengan hati-hati, karena kitab ini ditulis jauh setelah peristiwanya dan mencampurkan sejarah dengan legenda. <em>Nagarakretagama</em> memang lebih tua, tapi ditulis untuk memuliakan keluarga raja, jadi wajar kalau kisah pembunuhannya tidak dimuat. Kebenarannya mungkin ada di antara keduanya.</p>
<h2>Di mana bisa “bertemu” para tokohnya sekarang?</h2>
<p>Beberapa tokohnya meninggalkan jejak nyata. <strong>Candi Kidal</strong> di dekat Malang dibangun untuk memuliakan Anusapati, dan relief Garudanya yang indah layak dikunjungi. Banyak orang juga menghubungkan arca <strong>Prajnaparamita</strong> yang anggun, kini di Museum Nasional Jakarta, dengan Ken Dedes sendiri. Lumayan juga untuk kisah yang berawal dari embusan angin.</p>
""",
 sources=[('Ken Arok (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Ken_Arok'),
          ('Mpu Gandring (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Mpu_Gandring'),
          ('Anusapati: cerita sejarah dan silsilah (Quipper)', 'https://www.quipper.com/id/blog/mapel/sejarah/anusapati/'),
          ('Pararaton (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Pararaton'),
          ('Ken Dedes (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Ken_Dedes')])),

# ---------------------------------------------------------------- 7. Daily life
dict(slug='sanskrit-words-in-indonesian', idslug='kata-serapan-sanskerta', topic='life', date='2026-12-26', kancil='point',
en=dict(
 seo='Sanskrit Words in Indonesian and Their Original Meanings',
 title='You speak a little Sanskrit every day (and don’t even know it)',
 dek='Why “love” once meant “worry”, a “head” was a skull and a “country” was a city. The temple-age words hiding in Indonesian.',
 body="""
<p>The people who built the candi left us stone, bronze and gold. They also left us something you carry around all day without noticing: words.</p>
<p>When Hindu and Buddhist ideas arrived in the islands, they came with <strong>Sanskrit</strong>, the language of sacred texts and royal inscriptions. Over the centuries, hundreds of Sanskrit words settled into Old Javanese (Kawi) and Old Malay, and from there into modern Indonesian. Many of them changed their meaning along the way, sometimes in delightful ways.</p>
<h2>Words that changed their minds</h2>
<ul>
<li><strong>Cinta</strong> (love) comes from Sanskrit <em>cintā</em>, which meant “thought”, even “anxious thought”. So the next time love keeps you up at night, blame the original meaning.</li>
<li><strong>Kepala</strong> (head) comes from <em>kapāla</em>, “skull”. A little more anatomical than romantic.</li>
<li><strong>Negara</strong> (country) comes from <em>nagara</em>, which simply meant “city”. Your country used to be a town.</li>
<li><strong>Kota</strong> (city) comes from <em>koṭa</em>, “stronghold” or fort.</li>
<li><strong>Pahala</strong> (reward for good deeds) comes from <em>phala</em>, “fruit” or “result”. Good deeds bear fruit, literally.</li>
<li><strong>Merdeka</strong> (free, independent) comes from a Sanskrit expression for “great prosperity”. Freedom as wealth: not a bad idea.</li>
<li><strong>Harga</strong> (price) comes from <em>argha</em>, which already meant price. Some things never change, especially at the market.</li>
</ul>
<aside class="ks"><b>Kancil says</b> So “aku cinta kamu” is really “I think about you a lot”. Honestly, that’s more accurate.</aside>
<h2>Family words</h2>
<p>Some of the most personal words in Indonesian are Sanskrit too. <strong>Suami</strong> (husband) comes from <em>svāmī</em>, “master” or “lord”. (Feel free to remind your husband that the meaning has softened.) <strong>Istri</strong> (wife) comes from <em>strī</em>, and <strong>wanita</strong> (woman) from <em>vanitā</em>. <strong>Manusia</strong> (human being) is Sanskrit <em>mānuṣya</em>.</p>
<h2>Everyday words</h2>
<p>Work (<strong>kerja</strong>, from <em>kārya</em>), language (<strong>bahasa</strong>, from <em>bhāṣā</em>), colour (<strong>warna</strong>), earth (<strong>bumi</strong>), village (<strong>desa</strong>, from <em>deśa</em>, “place”), glass (<strong>kaca</strong>), taste and feeling (<strong>rasa</strong>), usual (<strong>biasa</strong>, from <em>abhyāsa</em>, “habit”)… and fasting, <strong>puasa</strong>, from <em>upavāsa</em>. Even <strong>dirgahayu</strong>, the “long live!” on every Independence Day banner, is Sanskrit for “long age”.</p>
<h2>And the big one</h2>
<p>Indonesia’s national motto, <strong>Bhinneka Tunggal Ika</strong> (“unity in diversity”), isn’t Sanskrit at all. It’s Old Javanese, a line from the <em>Kakawin Sutasoma</em>, a poem written by Mpu Tantular in the Majapahit period. So every time you look at the Garuda emblem, you’re reading a 14th-century poem.</p>
<p>Next time someone says Indonesian is a young language, you can tell them: some of its words are older than Borobudur.</p>
""",
 sources=[('List of Indic loanwords in Indonesian (Wikipedia)', 'https://en.wikipedia.org/wiki/List_of_Indic_loanwords_in_Indonesian'),
          ('Kata Serapan Bahasa Sanskerta dalam Bahasa Indonesia (Arif Budi Wurianto, Universitas Muhammadiyah Malang)', 'https://ejournal.umm.ac.id/index.php/kembara/article/download/2610/3262/7320'),
          ('Bhinneka Tunggal Ika (Wikipedia)', 'https://en.wikipedia.org/wiki/Bhinneka_Tunggal_Ika')]),
id=dict(
 seo='Kata Serapan Sanskerta dalam Bahasa Indonesia dan Artinya',
 title='Tanpa sadar, kamu berbahasa Sanskerta setiap hari',
 dek='Kenapa “cinta” dulu berarti “pikiran”, “kepala” berarti tengkorak, dan “negara” berarti kota. Kata-kata zaman candi yang bersembunyi dalam bahasa Indonesia.',
 body="""
<p>Para pembangun candi mewariskan batu, perunggu, dan emas. Mereka juga mewariskan sesuatu yang kita bawa ke mana-mana setiap hari tanpa sadar: kata-kata.</p>
<p>Ketika ajaran Hindu dan Buddha datang ke Nusantara, ikut pula <strong>bahasa Sanskerta</strong>, bahasa kitab suci dan prasasti raja-raja. Selama berabad-abad, ratusan kata Sanskerta menetap dalam bahasa Jawa Kuno (Kawi) dan Melayu Kuno, lalu sampai ke bahasa Indonesia sekarang. Banyak di antaranya berubah makna di tengah jalan, kadang dengan cara yang lucu.</p>
<h2>Kata-kata yang berubah pikiran</h2>
<ul>
<li><strong>Cinta</strong> berasal dari <em>cintā</em>, yang artinya “pikiran”, bahkan “pikiran yang gelisah”. Jadi kalau kamu susah tidur karena jatuh cinta, salahkan saja arti aslinya.</li>
<li><strong>Kepala</strong> berasal dari <em>kapāla</em>, “tengkorak”. Lebih cocok untuk pelajaran biologi daripada puisi.</li>
<li><strong>Negara</strong> berasal dari <em>nagara</em>, yang dulu sekadar berarti “kota”. Negaramu dulu hanyalah sebuah kota.</li>
<li><strong>Kota</strong> berasal dari <em>koṭa</em>, “benteng”.</li>
<li><strong>Pahala</strong> berasal dari <em>phala</em>, “buah” atau “hasil”. Perbuatan baik memang berbuah, secara harfiah.</li>
<li><strong>Merdeka</strong> berasal dari ungkapan Sanskerta yang berarti “kemakmuran besar”. Kebebasan sebagai kekayaan: masuk akal juga.</li>
<li><strong>Harga</strong> berasal dari <em>argha</em>, yang sejak dulu memang berarti harga. Ada hal yang tidak pernah berubah, apalagi di pasar.</li>
</ul>
<aside class="ks"><b>Kata Kancil</b> Jadi “aku cinta kamu” sebenarnya berarti “aku kepikiran kamu terus”. Jujur saja, itu malah lebih tepat.</aside>
<h2>Kata-kata keluarga</h2>
<p>Beberapa kata yang paling dekat dengan kita pun berasal dari Sanskerta. <strong>Suami</strong> dari <em>svāmī</em>, “tuan” atau “junjungan”. (Silakan ingatkan suamimu bahwa maknanya sekarang sudah jauh lebih lembut.) <strong>Istri</strong> dari <em>strī</em>, dan <strong>wanita</strong> dari <em>vanitā</em>. <strong>Manusia</strong> pun dari <em>mānuṣya</em>.</p>
<h2>Kata sehari-hari</h2>
<p><strong>Kerja</strong> (dari <em>kārya</em>), <strong>bahasa</strong> (dari <em>bhāṣā</em>), <strong>warna</strong>, <strong>bumi</strong>, <strong>desa</strong> (dari <em>deśa</em>, “tempat”), <strong>kaca</strong>, <strong>rasa</strong>, <strong>biasa</strong> (dari <em>abhyāsa</em>, “kebiasaan”)… juga <strong>puasa</strong>, dari <em>upavāsa</em>. Bahkan <strong>dirgahayu</strong> di spanduk tujuh belasan adalah bahasa Sanskerta untuk “umur panjang”.</p>
<h2>Dan yang paling besar</h2>
<p>Semboyan negara kita, <strong>Bhinneka Tunggal Ika</strong>, justru bukan bahasa Sanskerta, melainkan bahasa Jawa Kuno. Kalimat ini berasal dari <em>Kakawin Sutasoma</em> karya Mpu Tantular pada masa Majapahit. Jadi setiap kali kamu melihat lambang Garuda, kamu sedang membaca sepenggal puisi dari abad ke-14.</p>
<p>Lain kali ada yang bilang bahasa Indonesia itu bahasa muda, jawab saja: sebagian katanya lebih tua dari Borobudur.</p>
""",
 sources=[('List of Indic loanwords in Indonesian (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/List_of_Indic_loanwords_in_Indonesian'),
          ('Kata Serapan Bahasa Sanskerta dalam Bahasa Indonesia (Arif Budi Wurianto, Universitas Muhammadiyah Malang)', 'https://ejournal.umm.ac.id/index.php/kembara/article/download/2610/3262/7320'),
          ('Bhinneka Tunggal Ika (Wikipedia)', 'https://id.wikipedia.org/wiki/Bhinneka_Tunggal_Ika')])),

# ---------------------------------------------------------------- 8. Travel
dict(slug='underrated-candi', idslug='candi-yang-jarang-dikunjungi', topic='travel', date='2026-12-26', kancil='point',
en=dict(
 seo='5 Underrated Temples in Java: Sambisari, Ijo, Sukuh and More',
 title='Five temples most visitors skip (and shouldn’t)',
 dek='A temple dug out of five metres of volcanic ash, a pyramid on a misty mountain and the best sunset in Yogyakarta. No crowds included.',
 body="""
<p>Borobudur and Prambanan are famous for a reason. But some of the most memorable candi are the ones where you might be the only visitor, apart from a sleepy cat and a man selling cold tea. Here are five favourites from the atlas.</p>
<h2>1. Candi Sambisari, Sleman: the temple in a hole</h2>
<p>In <strong>July 1966</strong>, a farmer working his field near Yogyakarta hit a carved stone with his hoe. It turned out to be the top of a temple. <strong>Candi Sambisari</strong> had been buried about <strong>5 metres</strong> deep by volcanic deposits from Merapi, and its base now sits 6.5 metres below today’s ground. You walk down steps into a sunken courtyard, and the temple rises from the hole like a secret. It’s a powerful reminder of how many more may still be hidden under the rice fields.</p>
<h2>2. Candi Ijo, Sleman: sunset with a view</h2>
<p>Set high on Ijo hill, at about <strong>410 metres</strong>, Candi Ijo looks down over the whole Prambanan plain. Come in the late afternoon, find a step to sit on, and watch the sun go down behind the hills. It’s one of the most peaceful places in the whole region.</p>
<h2>3. Candi Plaosan, Klaten: the couple’s temple</h2>
<p>Just a short ride from Prambanan, <strong>Plaosan Lor</strong> has two almost identical main temples standing side by side. They’re linked with a famous royal couple of the 9th century: <strong>Rakai Pikatan</strong>, a Hindu king, and <strong>Pramodhawardhani</strong>, a Buddhist princess of the Sailendra family. A Hindu–Buddhist partnership in stone, with lovely carved figures, and far fewer selfie sticks than next door.</p>
<aside class="ks"><b>Kancil says</b> Two temples, side by side, for 1,200 years. That’s what I call relationship goals.</aside>
<h2>4. Candi Penataran, Blitar: East Java’s giant</h2>
<p><strong>Penataran</strong> is one of the largest temple complexes in East Java, and it was in use for centuries, from <strong>1197</strong> under Kediri all the way through the Majapahit period. Its walls are covered in reliefs of the <strong>Ramayana</strong> and the story of Krishna, carved in the lively, almost cartoon-like East Javanese style. Look out for the small shrine with a date carved over its door: locals call it the <em>Candi Angka Tahun</em>, the “year temple”.</p>
<h2>5. Candi Sukuh, Karanganyar: the mountain pyramid</h2>
<p>On the misty slopes of <strong>Mount Lawu</strong>, Candi Sukuh looks like nothing else in Java: a <strong>truncated stepped pyramid</strong>, built around <strong>1437</strong>, late in the Majapahit period. Its carvings are wonderfully strange, including blacksmiths at work, and some are frankly about fertility, so it’s a temple for grown-up visitors with a sense of humour. Bring a jacket: it gets cold up there. And if you still have energy, Candi Cetho is a little further up the mountain.</p>
<h2>A few tips</h2>
<ul>
<li>These are active heritage sites, and some are still places of prayer. Dress respectfully and don’t climb on fallen stones.</li>
<li>Small temples have small facilities. Bring water, cash for the entrance fee and parking, and something for the rain.</li>
<li>Find all five on the atlas map, with directions, before you go.</li>
</ul>
""",
 sources=[('The Candi Atlas: temple pages for Sambisari, Ijo, Plaosan, Penataran and Sukuh', 'https://thecandiatlas.org/temples/'),
          ('Sambisari (Wikipedia)', 'https://en.wikipedia.org/wiki/Sambisari'),
          ('Penataran (Wikipedia)', 'https://en.wikipedia.org/wiki/Penataran'),
          ('Sukuh (Wikipedia)', 'https://en.wikipedia.org/wiki/Sukuh')]),
id=dict(
 seo='5 Candi yang Jarang Dikunjungi: Sambisari, Ijo, Sukuh',
 title='Lima candi yang sering dilewatkan (padahal sayang sekali)',
 dek='Candi yang digali dari timbunan abu gunung setebal lima meter, piramida di gunung berkabut, dan matahari terbenam terbaik di Yogyakarta. Bebas antre.',
 body="""
<p>Borobudur dan Prambanan memang terkenal, dan wajar saja. Tapi beberapa candi yang paling berkesan justru yang sepi, sampai-sampai pengunjungnya cuma kamu, seekor kucing yang sedang tidur siang, dan bapak penjual es teh. Inilah lima candi favorit dari atlas.</p>
<h2>1. Candi Sambisari, Sleman: candi di dalam lubang</h2>
<p>Pada <strong>Juli 1966</strong>, seorang petani yang sedang mencangkul sawahnya di dekat Yogyakarta mengenai sebuah batu berukir. Ternyata itu puncak sebuah candi. <strong>Candi Sambisari</strong> tertimbun endapan vulkanik Merapi sedalam sekitar <strong>5 meter</strong>, dan kakinya kini berada 6,5 meter di bawah permukaan tanah. Kamu menuruni tangga ke halaman yang cekung, lalu candinya muncul seperti rahasia yang tersimpan. Tempat ini mengingatkan kita: mungkin masih banyak candi lain yang tersembunyi di bawah sawah.</p>
<h2>2. Candi Ijo, Sleman: matahari terbenam dengan pemandangan</h2>
<p>Candi Ijo berdiri tinggi di atas Bukit Ijo, sekitar <strong>410 meter</strong>, menghadap ke seluruh dataran Prambanan. Datanglah sore hari, cari anak tangga untuk duduk, dan nikmati matahari tenggelam di balik bukit. Salah satu tempat paling tenang di seluruh wilayah ini.</p>
<h2>3. Candi Plaosan, Klaten: candi pasangan</h2>
<p>Tak jauh dari Prambanan, <strong>Plaosan Lor</strong> punya dua candi utama yang hampir kembar dan berdiri berdampingan. Keduanya dikaitkan dengan pasangan kerajaan terkenal abad ke-9: <strong>Rakai Pikatan</strong>, raja beragama Hindu, dan <strong>Pramodhawardhani</strong>, putri Buddha dari wangsa Sailendra. Kerja sama Hindu dan Buddha yang diwujudkan dalam batu, dengan arca-arca yang indah dan jauh lebih sedikit tongsis daripada tetangganya.</p>
<aside class="ks"><b>Kata Kancil</b> Dua candi berdampingan selama 1.200 tahun. Itu baru namanya pasangan idaman.</aside>
<h2>4. Candi Penataran, Blitar: raksasa dari Jawa Timur</h2>
<p><strong>Penataran</strong> adalah salah satu kompleks candi terbesar di Jawa Timur, dan digunakan selama berabad-abad, sejak <strong>1197</strong> pada masa Kediri hingga sepanjang masa Majapahit. Dindingnya dipenuhi relief <strong>Ramayana</strong> dan kisah Kresna, dipahat dengan gaya Jawa Timur yang hidup dan nyaris seperti gambar komik. Cari juga candi kecil yang angka tahunnya terpahat di atas pintu: warga menyebutnya <em>Candi Angka Tahun</em>.</p>
<h2>5. Candi Sukuh, Karanganyar: piramida di gunung</h2>
<p>Di lereng <strong>Gunung Lawu</strong> yang berkabut, Candi Sukuh tidak mirip candi lain mana pun di Jawa: bentuknya <strong>piramida bertingkat yang terpotong</strong>, dibangun sekitar <strong>1437</strong> pada akhir masa Majapahit. Reliefnya unik sekali, termasuk para pandai besi yang sedang bekerja, dan sebagian terang-terangan bertema kesuburan. Jadi ini candi untuk pengunjung dewasa yang punya selera humor. Bawa jaket, karena udaranya dingin. Kalau masih bertenaga, Candi Cetho ada sedikit lebih tinggi di gunung yang sama.</p>
<h2>Beberapa tips</h2>
<ul>
<li>Ini situs cagar budaya, dan sebagian masih dipakai untuk beribadah. Berpakaianlah dengan sopan dan jangan memanjat batu-batu yang runtuh.</li>
<li>Candi kecil biasanya fasilitasnya juga sederhana. Bawa air minum, uang tunai untuk tiket dan parkir, serta jas hujan.</li>
<li>Temukan kelima candi ini di peta atlas, lengkap dengan petunjuk arah, sebelum berangkat.</li>
</ul>
""",
 sources=[('The Candi Atlas: halaman Sambisari, Ijo, Plaosan, Penataran, dan Sukuh', 'https://thecandiatlas.org/id/temples/'),
          ('Sambisari (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Sambisari'),
          ('Penataran (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Penataran'),
          ('Sukuh (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Sukuh')])),

# ---------------------------------------------------------------- 9. Big questions
dict(slug='why-java-stopped-building-temples', idslug='kenapa-candi-berhenti-dibangun', topic='questions', date='2026-12-26', kancil='curious',
en=dict(
 seo='Why Did Java Stop Building Hindu-Buddhist Temples?',
 title='Why did Java stop building temples?',
 dek='For 800 years, Javanese kings built candi. Then, in the 1400s, the building stopped. Or did it just change shape?',
 body="""
<p>The atlas covers temples from the 4th to the 15th century. Then it simply stops. The last dated temples are high on Mount Lawu: Candi Sukuh from around 1437, and Candi Cetho, with dates of 1451 and 1475. After that, no more great stone candi were built in Java. Why?</p>
<p>The short answer is that nobody switched off the lights in one go. Several big changes happened at once, and historians still debate how much each one mattered.</p>
<h2>1. A kingdom running out of steam</h2>
<p>Temples were expensive. They needed land grants, taxes, stone, skilled carvers and a stable kingdom to pay for it all. In the 1400s Majapahit was in trouble: there were royal succession fights, a civil war in the early part of the century, and growing rivals along the coast. By around 1527, the old kingdom was gone. No kingdom, no big temple budget.</p>
<h2>2. New faith, new ports</h2>
<p>At the same time, <strong>Islam</strong> was spreading through Java, carried along the trade routes to the busy ports of the north coast. Muslims weren’t newcomers: gravestones in the Majapahit capital itself show that Muslims lived there while the kingdom was still powerful. As coastal cities like Demak grew rich and Islamic, the money and prestige that once went into candi started going into mosques.</p>
<aside class="ks"><b>Kancil says</b> Kingdoms change, faiths change, but Javanese builders still love a good brick gate.</aside>
<h2>3. The builders didn’t disappear</h2>
<p>Here’s the part that surprises people. The craft didn’t vanish; it changed address. The <strong>Menara Kudus</strong> mosque, founded in <strong>1549</strong>, has a red-brick minaret that looks remarkably like an East Javanese temple, with Majapahit-style split gates around it. At <strong>Sendang Duwur</strong> in Lamongan, a 16th-century mosque and cemetery have a carved gate with great wings, often compared to the Garuda. And the tiered roofs of the oldest Javanese mosques echo the tiered roofs of earlier shrines.</p>
<p>In other words, the same skills, shapes and decorations carried on, now serving a new faith. Many people see this as a beautiful example of Javanese culture absorbing something new without throwing away the old.</p>
<h2>4. And in Bali, they never stopped</h2>
<p>Across the strait, Bali kept its Hindu tradition. Balinese temples (<em>pura</em>) are built differently from the old candi, mostly open courtyards with shrines, but the split gate, the <em>candi bentar</em>, is still built today. If you want to see a Majapahit-style gate in daily use, go to Bali.</p>
<h2>So, why did it stop?</h2>
<p>Some historians put the most weight on politics and money, others on religious change, others on trade and the shift of power to the coast. Most agree it was a mix. And one more question is still open: earlier, in the 10th century, the centre of power had already moved from Central to East Java, and scholars argue about whether volcanic eruptions, politics or something else was the cause.</p>
<p>What’s your theory? Tell us in the comments. And next time you pass an old mosque with a brick gate, look closely. You might be looking at the last chapter of the candi story.</p>
""",
 sources=[('Menara Kudus Mosque (Wikipedia)', 'https://en.wikipedia.org/wiki/Menara_Kudus_Mosque'),
          ('Menara Kudus (Archnet)', 'https://www.archnet.org/sites/4008'),
          ('The mosque and cemetery of Sendang Duwur (Smarthistory)', 'https://smarthistory.org/sendang-duwur'),
          ('Majapahit (Wikipedia)', 'https://en.wikipedia.org/wiki/Majapahit'),
          ('The Candi Atlas: Candi Sukuh and Candi Cetho', 'https://thecandiatlas.org/temples/')]),
id=dict(
 seo='Kenapa Candi Hindu-Buddha Berhenti Dibangun di Jawa?',
 title='Kenapa orang Jawa berhenti membangun candi?',
 dek='Selama 800 tahun, raja-raja Jawa membangun candi. Lalu pada abad ke-15, pembangunannya berhenti. Atau sebenarnya hanya berganti rupa?',
 body="""
<p>Atlas ini memuat candi dari abad ke-4 sampai abad ke-15, lalu berhenti. Candi bertarikh yang terakhir berada tinggi di Gunung Lawu: Candi Sukuh dari sekitar 1437, dan Candi Cetho dengan angka tahun 1451 dan 1475. Setelah itu, tidak ada lagi candi batu besar yang dibangun di Jawa. Kenapa?</p>
<p>Jawaban singkatnya: tidak ada yang “mematikan lampu” dalam sekali waktu. Beberapa perubahan besar terjadi bersamaan, dan para sejarawan masih berdiskusi seberapa besar pengaruh masing-masing.</p>
<h2>1. Kerajaan yang kehabisan tenaga</h2>
<p>Membangun candi itu mahal. Butuh tanah perdikan, pajak, batu, pemahat yang terampil, dan kerajaan yang stabil untuk membiayainya. Pada abad ke-15, Majapahit sedang goyah: ada perebutan takhta, perang saudara di awal abad itu, dan saingan yang makin kuat di pesisir. Sekitar tahun 1527, kerajaan lama itu sudah tidak ada. Tanpa kerajaan, tidak ada anggaran besar untuk candi.</p>
<h2>2. Keyakinan baru, pelabuhan baru</h2>
<p>Pada saat yang sama, <strong>Islam</strong> menyebar di Jawa, terbawa jalur perdagangan ke pelabuhan-pelabuhan ramai di pantai utara. Umat Islam bukan pendatang baru: nisan-nisan di ibu kota Majapahit sendiri menunjukkan bahwa sudah ada orang Islam yang tinggal di sana ketika kerajaan masih berjaya. Ketika kota pesisir seperti Demak tumbuh makmur dan menjadi pusat Islam, dana dan gengsi yang dulu dicurahkan untuk candi mulai beralih ke masjid.</p>
<aside class="ks"><b>Kata Kancil</b> Kerajaan berganti, keyakinan berganti, tapi tukang bangunan Jawa tetap cinta gapura bata.</aside>
<h2>3. Para pembangunnya tidak hilang</h2>
<p>Bagian inilah yang sering mengejutkan. Keahliannya tidak lenyap, hanya pindah alamat. <strong>Masjid Menara Kudus</strong>, yang didirikan pada <strong>1549</strong>, punya menara bata merah yang sangat mirip candi Jawa Timur, dikelilingi gapura bentar bergaya Majapahit. Di <strong>Sendang Duwur</strong>, Lamongan, kompleks masjid dan makam dari abad ke-16 punya gapura berukir dengan sayap besar yang sering dibandingkan dengan Garuda. Atap bertingkat masjid-masjid tertua di Jawa pun mengingatkan pada atap tumpang bangunan suci sebelumnya.</p>
<p>Dengan kata lain, keterampilan, bentuk, dan hiasan yang sama terus hidup, kini untuk keyakinan yang baru. Banyak orang melihatnya sebagai contoh indah bagaimana budaya Jawa menerima hal baru tanpa membuang yang lama.</p>
<h2>4. Dan di Bali, tradisinya tidak pernah berhenti</h2>
<p>Di seberang selat, Bali tetap memelihara tradisi Hindunya. Pura di Bali memang berbeda dari candi kuno, sebagian besar berupa halaman terbuka dengan bangunan-bangunan pelinggih, tapi gapura terbelahnya, <em>candi bentar</em>, masih dibangun sampai sekarang. Kalau ingin melihat gapura bergaya Majapahit yang masih dipakai sehari-hari, datanglah ke Bali.</p>
<h2>Jadi, kenapa berhenti?</h2>
<p>Sebagian sejarawan menekankan faktor politik dan ekonomi, sebagian lagi perubahan agama, yang lain menyoroti perdagangan dan bergesernya kekuasaan ke pesisir. Kebanyakan sepakat bahwa semuanya saling berkaitan. Ada satu pertanyaan lagi yang masih terbuka: jauh sebelumnya, pada abad ke-10, pusat kekuasaan sudah berpindah dari Jawa Tengah ke Jawa Timur, dan para ahli masih berdebat apakah penyebabnya letusan gunung, politik, atau hal lain.</p>
<p>Bagaimana teorimu? Tulis di kolom komentar, ya. Dan lain kali kamu melewati masjid tua dengan gapura bata, perhatikan baik-baik. Bisa jadi kamu sedang melihat bab terakhir kisah candi.</p>
""",
 sources=[('Menara Kudus Mosque (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Menara_Kudus_Mosque'),
          ('Menara Kudus (Archnet)', 'https://www.archnet.org/sites/4008'),
          ('The mosque and cemetery of Sendang Duwur (Smarthistory)', 'https://smarthistory.org/sendang-duwur'),
          ('Majapahit (Wikipedia)', 'https://id.wikipedia.org/wiki/Majapahit'),
          ('The Candi Atlas: Candi Sukuh dan Candi Cetho', 'https://thecandiatlas.org/id/temples/')])),

# ---------------------------------------------------------------- 10. Behind the scenes
dict(slug='why-si-kancil', idslug='mengenal-si-kancil', topic='behind', date='2026-12-26', kancil='hello',
en=dict(
 seo='Si Kancil: The Mouse-Deer Guide of The Candi Atlas',
 title='Why is our guide a mouse-deer? Meet Si Kancil',
 dek='It isn’t a mouse, it isn’t a deer, and it’s the smallest hoofed animal on Earth. Here’s why it’s the perfect guide to the temples.',
 body="""
<p>If you’ve spent any time on The Candi Atlas, you’ve met him: a small brown animal with big ears, a red scarf and a little satchel, pointing at maps and looking amazed at temples. That’s <strong>Si Kancil</strong>. Here’s why he got the job.</p>
<h2>A real animal, and a very small one</h2>
<p>The kancil is a <strong>mouse-deer</strong>, also called a chevrotain. Despite the name, it’s neither a mouse nor a deer. It belongs to a family of its own, and the lesser mouse-deer is the <strong>smallest hoofed mammal in the world</strong>: roughly the size of a rabbit, about 45 cm long and around 2 kg. Mouse-deer have no antlers at all. Instead, the males have little tusk-like teeth. They live in the forests of Southeast Asia, including Sumatra and Kalimantan, and they’re shy, quick and most active at dawn and dusk.</p>
<aside class="ks"><b>Kancil says</b> Smallest hoofed animal on Earth, biggest curiosity. You don’t need to be big to ask big questions.</aside>
<h2>The cleverest character in Indonesian stories</h2>
<p>In folk tales from Java, Sumatra and the Malay world, the kancil is the classic trickster: small and weak, but too clever to be caught. Most Indonesians grew up with his stories. In the most famous one, he wants to cross a river full of hungry crocodiles. So he tells them the king has ordered a count of all the crocodiles, and asks them to line up. Then he hops across their backs, counting “one, two, three…”, all the way to the other side. And of course there’s the song about the naughty kancil who steals cucumbers from the farmer’s garden.</p>
<p>He isn’t always a good boy. But he always uses his head instead of his muscles, and that’s exactly what archaeology is about.</p>
<h2>Why he’s the perfect guide</h2>
<ul>
<li><strong>He’s curious.</strong> History starts with a question: who built this, when, and why?</li>
<li><strong>He’s clever.</strong> Archaeologists are detectives, piecing together clues from stones, inscriptions and broken pots.</li>
<li><strong>He’s small.</strong> Temples are huge and history is long. A small guide makes it feel friendly, especially for children.</li>
<li><strong>He’s from here.</strong> The kancil lives in Indonesian forests and Indonesian stories. A guide to Indonesian heritage should be Indonesian too.</li>
</ul>
<h2>His look</h2>
<p>Our Si Kancil wears a red scarf with a batik-style pattern and carries a small satchel for notebooks, maps and the occasional stolen cucumber (we don’t ask). You’ll find him in different moods around the site and the free downloads: waving hello, pointing the way, curious with a question mark, and wide-eyed when a fact is just too good.</p>
<p>Is there a pose you’d like to see? A temple you think he should visit next? Tell us in the comments. He’s always looking for his next adventure.</p>
""",
 sources=[('Lesser mouse-deer (Wikipedia)', 'https://en.wikipedia.org/wiki/Lesser_mouse-deer'),
          ('Smallest ungulate (Guinness World Records)', 'https://www.guinnessworldrecords.com/world-records/83199-smallest-ungulate'),
          ('Lesser Mousedeer (National Parks Board, Singapore)', 'https://biodiversitysg.nparks.gov.sg/our-biodiversity/mammals/ungulates-hoofed-animals/lesser-mousedeer/'),
          ('Chevrotain (Wikipedia)', 'https://en.wikipedia.org/wiki/Chevrotain')]),
id=dict(
 seo='Mengenal Si Kancil, Pemandu The Candi Atlas',
 title='Kenapa pemandu kita seekor kancil? Kenalan dengan Si Kancil',
 dek='Bukan tikus, bukan rusa, dan merupakan hewan berkuku terkecil di dunia. Inilah alasan ia pemandu yang paling pas untuk menjelajah candi.',
 body="""
<p>Kalau kamu sudah sering mampir ke The Candi Atlas, pasti sudah bertemu dengannya: hewan kecil berwarna cokelat dengan telinga besar, syal merah, dan tas selempang mungil, yang suka menunjuk peta dan terkagum-kagum melihat candi. Dialah <strong>Si Kancil</strong>. Begini ceritanya sampai ia terpilih menjadi pemandu.</p>
<h2>Hewan sungguhan, dan kecil sekali</h2>
<p>Kancil dalam bahasa Inggris disebut <strong>mouse-deer</strong> atau chevrotain, “tikus-rusa”. Padahal ia bukan tikus, juga bukan rusa. Kancil punya keluarga sendiri, dan kancil kecil adalah <strong>mamalia berkuku terkecil di dunia</strong>: kira-kira sebesar kelinci, panjangnya sekitar 45 cm dengan berat sekitar 2 kg. Kancil sama sekali tidak bertanduk. Sebagai gantinya, kancil jantan punya taring kecil yang mencuat seperti gading mini. Kancil hidup di hutan-hutan Asia Tenggara, termasuk Sumatra dan Kalimantan. Hewan ini pemalu, gesit, dan paling aktif saat fajar dan senja.</p>
<aside class="ks"><b>Kata Kancil</b> Hewan berkuku paling kecil, tapi rasa ingin tahunya paling besar. Tidak perlu bertubuh besar untuk bertanya hal-hal besar.</aside>
<h2>Tokoh paling cerdik dalam dongeng kita</h2>
<p>Dalam dongeng Jawa, Sumatra, dan dunia Melayu, kancil adalah tokoh cerdik yang klasik: kecil dan lemah, tapi terlalu pintar untuk ditangkap. Hampir semua orang Indonesia tumbuh dengan kisah-kisahnya. Dalam cerita yang paling terkenal, Kancil ingin menyeberangi sungai yang penuh buaya lapar. Ia lalu bilang bahwa raja memerintahkan agar semua buaya dihitung, dan meminta mereka berbaris. Kancil pun melompat di atas punggung mereka sambil menghitung “satu, dua, tiga…” sampai tiba di seberang. Belum lagi lagu tentang si kancil anak nakal yang suka mencuri ketimun di kebun Pak Tani.</p>
<p>Ia memang tidak selalu anak baik. Tapi ia selalu memakai otaknya, bukan ototnya, dan justru itulah inti dari arkeologi.</p>
<h2>Kenapa ia pemandu yang paling pas</h2>
<ul>
<li><strong>Ia penasaran.</strong> Sejarah selalu dimulai dari pertanyaan: siapa yang membangun ini, kapan, dan untuk apa?</li>
<li><strong>Ia cerdik.</strong> Arkeolog adalah detektif yang merangkai petunjuk dari batu, prasasti, dan pecahan gerabah.</li>
<li><strong>Ia kecil.</strong> Candi itu besar dan sejarah itu panjang. Pemandu yang mungil membuatnya terasa akrab, apalagi bagi anak-anak.</li>
<li><strong>Ia asli dari sini.</strong> Kancil hidup di hutan Indonesia dan dalam cerita-cerita Indonesia. Pemandu warisan budaya Indonesia sudah sepantasnya orang, eh, hewan Indonesia juga.</li>
</ul>
<h2>Penampilannya</h2>
<p>Si Kancil kita memakai syal merah bermotif batik dan membawa tas selempang kecil berisi buku catatan, peta, dan sesekali ketimun curian (kami tidak bertanya). Kamu bisa menemukannya dengan berbagai ekspresi di seluruh situs dan unduhan gratis: melambai menyapa, menunjuk arah, penasaran dengan tanda tanya, dan terbelalak kalau ada fakta yang terlalu seru.</p>
<p>Ada gaya yang ingin kamu lihat? Atau candi yang menurutmu harus ia kunjungi berikutnya? Tulis di kolom komentar, ya. Si Kancil selalu mencari petualangan berikutnya.</p>
""",
 sources=[('Lesser mouse-deer (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Lesser_mouse-deer'),
          ('Smallest ungulate (Guinness World Records)', 'https://www.guinnessworldrecords.com/world-records/83199-smallest-ungulate'),
          ('Lesser Mousedeer (National Parks Board, Singapura)', 'https://biodiversitysg.nparks.gov.sg/our-biodiversity/mammals/ungulates-hoofed-animals/lesser-mousedeer/'),
          ('Chevrotain (Wikipedia, bahasa Inggris)', 'https://en.wikipedia.org/wiki/Chevrotain')])),
]

# ---------- pictures (originals in src/blog_img/, web copies written to site/blog/img/) ----------
# 'hero' shows under the title and is the share picture; each 'inside' picture goes just before the h2 numbered 'before' (0 = first).
IMAGES = {
 'roro-jonggrang-prambanan': {
  'hero': dict(file='roro-jonggrang-1',
    en='Illustration of the Roro Jonggrang legend: on a moonlit night, Bandung Bondowoso commands glowing spirits who carry stone blocks to build the temples of Prambanan, while village women pound rice and a rooster crows at a false dawn.',
    id='Ilustrasi legenda Roro Jonggrang: di malam terang bulan, Bandung Bondowoso memerintah makhluk halus bercahaya yang mengangkut batu untuk membangun candi-candi Prambanan, sementara para perempuan desa menumbuk padi dan ayam jago berkokok menyambut fajar palsu.'),
  'inside': [dict(file='roro-jonggrang-2', before=2,
    en='Illustration of the statue of Durga Mahisasuramardini, eight-armed and standing on a buffalo, in the north room of the Shiva temple at Prambanan.',
    id='Ilustrasi arca Durga Mahisasuramardini bertangan delapan yang berdiri di atas kerbau, di bilik utara Candi Siwa, Prambanan.',
    cen='The “stone princess”: Durga, in the north room of the Shiva temple at Prambanan.',
    cid='Sang “putri batu”: Durga di bilik utara Candi Siwa, Prambanan.')]},
 'ken-arok-cursed-kris': {
  'hero': dict(file='ken-arok-1',
    en='Illustration of the master smith Mpu Gandring hammering a glowing wavy kris blade on an anvil in his forge, while the young Ken Arok waits impatiently with his arms crossed.',
    id='Ilustrasi Mpu Gandring sang empu menempa bilah keris berluk yang membara di atas paron, sementara Ken Arok muda menunggu tak sabar sambil bersedekap.'),
  'inside': [dict(file='ken-arok-2', before=2,
    en='Illustration of a wavy Javanese kris glowing faintly red, lying on purple cloth beside its carved wooden hilt and sheath.',
    id='Ilustrasi keris Jawa berluk yang berpendar merah samar, tergeletak di atas kain ungu di samping warangka dan hulu kayu berukir.',
    cen='The kris of Mpu Gandring, as the Pararaton tells it: unfinished and cursed.',
    cid='Keris Mpu Gandring menurut Pararaton: belum selesai dan membawa kutukan.')]},
 'ancient-javanese-food': {
  'hero': dict(file='javanese-food-1',
    en='Illustration of a 10th-century Javanese feast on banana leaves: rice in a clay pot, grilled and dried meat, a whole fried fish, shrimp, boiled eggs, vegetables and drinks in bamboo tubes, shared by people in old Javanese dress.',
    id='Ilustrasi pesta Jawa abad ke-10 di atas daun pisang: nasi dalam periuk tanah liat, daging bakar dan dendeng, ikan goreng utuh, udang, telur rebus, sayuran, dan minuman dalam tabung bambu, dinikmati bersama orang-orang berbusana Jawa kuno.'),
  'inside': [dict(file='javanese-food-2', before=1,
    en='Illustration of three engraved copper plates of an ancient Javanese land grant lying on a wooden table beside a clay jar and a palm-leaf manuscript.',
    id='Ilustrasi tiga lempeng tembaga bertulisan dari sebuah prasasti sima Jawa kuno di atas meja kayu, di samping tempayan tanah liat dan naskah lontar.',
    cen='Land grants were often engraved on copper plates, and some list what was served at the feast.',
    cid='Prasasti sima sering dipahat di lempeng tembaga, dan ada yang mencatat hidangan pestanya.')]},
 'sanskrit-words-in-indonesian': {
  'hero': dict(file='sanskrit-words-1',
    en='Illustration of a girl gazing at an old palm-leaf manuscript from which glowing everyday things float up: a heart, a house, a crown, a pair of scales, a globe and a glass of water.',
    id='Ilustrasi seorang gadis yang terpukau menatap naskah lontar tua, dari dalamnya melayang benda-benda sehari-hari yang bercahaya: hati, rumah, mahkota, timbangan, bola dunia, dan segelas air.'),
  'inside': [dict(file='sanskrit-words-2', before=1,
    en='Illustration of a Majapahit-era poet in a gold headband, sitting cross-legged in a pavilion with a red-tiled roof and writing on a palm leaf with a stylus, red-brick temples and frangipani trees behind him.',
    id='Ilustrasi seorang pujangga zaman Majapahit berikat kepala emas, duduk bersila di balai beratap genteng merah sambil menulis di daun lontar dengan pengutik, dengan candi-candi bata merah dan pohon kamboja di belakangnya.',
    cen='Old Javanese poets wrote on palm leaves, and borrowed hundreds of Sanskrit words along the way.',
    cid='Para pujangga Jawa Kuno menulis di daun lontar, dan menyerap ratusan kata Sanskerta.')]},
 'visiting-borobudur': {
  'hero': dict(file='borobudur-tips-1',
    en='Illustration of a family wearing sarongs and woven upanat sandals climbing the stone stairs of Borobudur at sunrise, led by a smiling local guide in a batik shirt who points at the carved reliefs, with bell-shaped stupas and misty volcanoes behind.',
    id='Ilustrasi sebuah keluarga bersarung dan bersandal upanat anyaman menaiki tangga batu Borobudur saat matahari terbit, dipandu seorang pemandu lokal berkemeja batik yang tersenyum sambil menunjuk relief, dengan stupa berbentuk lonceng dan gunung berkabut di belakangnya.'),
  'inside': [dict(file='borobudur-tips-2', before=1,
    en='Illustration of feet in woven pandan upanat sandals with a coconut-shell toe grip, standing on a worn stone step of Borobudur beside a carved relief.',
    id='Ilustrasi kaki bersandal upanat dari anyaman pandan dengan penjepit jari dari tempurung kelapa, berdiri di anak tangga batu Borobudur yang aus di samping sebuah relief.',
    cen='Upanat: woven sandals that protect the old stone steps.',
    cid='Upanat: sandal anyaman yang melindungi anak tangga batu yang sudah tua.')]},
 'underrated-candi': {
  'hero': dict(file='underrated-candi-1',
    en='Illustration of a couple sitting on the steps of Candi Ijo at sunset, looking out over the plain of Prambanan, with small grey stone temples on the hillside terraces beside them.',
    id='Ilustrasi sepasang kekasih duduk di tangga Candi Ijo saat matahari terbenam, memandang dataran Prambanan, dengan candi-candi batu kecil di teras bukit di samping mereka.'),
  'inside': [dict(file='underrated-candi-2', before=0,
    en='Illustration of Candi Sambisari, a grey stone temple with four small shrines in a sunken square courtyard below the rice fields, with a stairway leading down and a volcano in the distance.',
    id='Ilustrasi Candi Sambisari, candi batu abu-abu dengan empat candi kecil di halaman persegi yang terletak lebih rendah dari sawah di sekitarnya, dengan tangga menurun dan gunung di kejauhan.',
    cen='Candi Sambisari sits about 6 metres below the fields, buried by volcanic ash until a farmer found it in 1966.',
    cid='Candi Sambisari berada sekitar 6 meter di bawah sawah, terkubur abu vulkanik sampai ditemukan seorang petani pada 1966.')]},
 'returned-heritage': {
  'hero': dict(file='returned-heritage-1',
    en='Illustration of two conservators in white coats and cotton gloves gently lifting a stone statue of Ganesha out of a padded wooden crate in a museum storeroom.',
    id='Ilustrasi dua konservator berjas putih dan bersarung tangan katun mengangkat arca batu Ganesha dengan hati-hati dari peti kayu berbantalan di gudang museum.'),
  'inside': [dict(file='returned-heritage-2', before=0, label='photo',
    en='Photograph of the stone statue of Prajnaparamita from Singhasari, seated cross-legged on a lotus with her hands in the teaching gesture.',
    id='Foto arca batu Prajnaparamita dari Singhasari, duduk bersila di atas teratai dengan tangan dalam sikap mengajar.',
    cen='The Prajnaparamita of Singhasari, now in the National Museum of Indonesia, Jakarta.',
    cid='Prajnaparamita dari Singhasari, kini di Museum Nasional Indonesia, Jakarta.')]},
 'why-java-stopped-building-temples': {
  'hero': dict(file='temple-to-mosque-1',
    en='Illustration of the red-brick Menara Kudus minaret, built like an East Javanese temple tower, with split brick gates in front and people walking to the mosque.',
    id='Ilustrasi menara bata merah Menara Kudus yang dibangun seperti menara candi Jawa Timur, dengan gapura bentar bata di depannya dan orang-orang berjalan menuju masjid.'),
  'inside': [dict(file='temple-to-mosque-2', before=2,
    en='Illustration of two red-brick gates side by side: on the left a tall Majapahit temple gate with a stepped pointed roof and a kala face, on the right a mosque gate with curled brick wings.',
    id='Ilustrasi dua gapura bata merah berdampingan: di kiri gapura candi Majapahit yang tinggi dengan atap bertingkat runcing dan wajah kala, di kanan gapura masjid dengan sayap bata melengkung.',
    cen='Same bricks, same builders: a Majapahit gate (left) and a 16th-century mosque gate (right).',
    cid='Bata yang sama, tukang yang sama: gapura Majapahit (kiri) dan gapura masjid abad ke-16 (kanan).')]},
 'how-the-atlas-is-made': {
  'hero': dict(file='atlas-made-1',
    en='Illustration of Si Kancil the mouse-deer pointing a pencil at a temple on a hand-drawn map of Java, on a desk covered with archaeology books, an inscription rubbing, a magnifying glass, sticky notes, a laptop and a cup of tea.',
    id='Ilustrasi Si Kancil menunjuk sebuah candi dengan pensil di peta Jawa yang digambar tangan, di atas meja penuh buku arkeologi, salinan gosokan prasasti, kaca pembesar, kertas tempel, laptop, dan secangkir teh.')},
 'why-si-kancil': {
  'hero': dict(file='si-kancil-1',
    en='Illustration of Si Kancil hopping across a river on the backs of a row of puzzled crocodiles, counting them with one finger raised.',
    id='Ilustrasi Si Kancil melompat menyeberangi sungai di atas punggung sederet buaya yang kebingungan, sambil menghitung mereka dengan satu jari teracung.'),
  'inside': [dict(file='si-kancil-2', before=0,
    en='Illustration of a real lesser mouse-deer, a tiny brown hoofed animal with thin legs, big dark eyes and white stripes on its throat, standing among ferns and fallen leaves.',
    id='Ilustrasi kancil sungguhan, hewan berkuku yang mungil dan cokelat dengan kaki ramping, mata hitam besar, dan garis putih di lehernya, berdiri di antara pakis dan dedaunan kering.',
    cen='The real kancil: about 45 cm long and the size of a rabbit, with no antlers at all.',
    cid='Kancil sungguhan: panjangnya sekitar 45 cm, sebesar kelinci, dan sama sekali tidak bertanduk.')]},
}
