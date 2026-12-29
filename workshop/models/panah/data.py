import json
BH=json.load(open('/home/claude/zirah/bengkel/panah/materials.json'))
def L(nama,petak,teks,kenapa,tombol,y): return dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Kaus kaki wol',0,'Dua kaki terpisah dari kain wol, disebut hose, digantung dengan tali ke celana dalam.','Celana seperti sekarang belum umum. Wol yang dijahit pas di kaki hangat dan tidak mengganggu saat berjalan jauh.','Pasang kaus kaki wol','ditafsirkan'),
L('Sepatu kulit',1,'Sepatu setinggi mata kaki dengan sol tipis.','Prajurit ini berjalan kaki. Satu kaki juga harus kuat menginjak sanggurdi busurnya saat menarik tali.','Pasang sepatu','ditafsirkan'),
L('Kemeja linen',2,'Baju dalam longgar yang menempel di kulit.','Linen menyerap keringat dan mudah dicuci, sedangkan baju tebal di luarnya tidak.','Pasang kemeja linen','ditafsirkan'),
L('Aketon',3,'Baju tebal berisi yang dijahit tegak. Pada prajurit biasa, inilah zirah utamanya.','Isi wol atau kapas meredam pukulan dan menahan sabetan. Harganya jauh di bawah baju rantai. Pemanah yang lebih mampu memakai rantai juga.','Pasang aketon','terbukti'),
L('Topi linen',4,'Disebut coif, diikat dengan tali di bawah dagu.','Menahan rambut dan keringat, juga menjadi alas supaya tudung dan topi besi tidak menggesek kepala.','Pasang topi linen','terbukti'),
L('Tudung wol',5,'Tudung berkerah bahu dengan ekor pendek di belakang.','Hangat dan menutup leher. Yang lebih mampu memakai kerah rantai di sini, tetapi tidak semua orang punya.','Pasang tudung','ditafsirkan'),
L('Sabuk, kait, tabung',6,'Sabuk dengan kait besi, dan tabung berisi 12 anak panah di pinggul kanan belakang.','Kait itu alat menarik tali busur. Tali dikaitkan, kaki menginjak busur, lalu badan ditegakkan.','Pasang sabuk','terbukti'),
L('Pedang dan perisai kecil',8,'Senjata cadangan: pedang pendek, dengan perisai bundar kecil tergantung di gagangnya.','Mengisi busur makan waktu. Kalau musuh sudah dekat, ia butuh senjata yang siap seketika.','Pasang pedang','ditafsirkan'),
L('Topi besi',10,'Disebut chapel de fer, artinya topi besi. Tepinya lebar seperti topi petani.','Tepi lebar menahan panah dan batu dari atas, tetapi mata, telinga, dan napas tetap bebas untuk membidik.','Pasang topi besi','terbukti'),
L('Busur silang',11,'Busur pendek yang dipasang melintang di ujung gagang kayu.','Lengannya dari kayu, tanduk, dan urat yang dilem. Baja baru dipakai untuk busur silang beberapa puluh tahun kemudian.','Ambil busur silang','terbukti'),
L('Tarik dan bidik',12,'Kacang pelepas menahan tali, anak panah masuk ke alur, lalu gagang ditempel ke pipi.','Tenaga tersimpan di busur, bukan di lengan. Karena itu ia bisa menunggu sasaran dengan tenang.','Tarik dan bidik','ditafsirkan')]
S='Bentuk, ukuran, dan warna '
bongkar=[dict(nama='Topi utuh',teks='Geser untuk melihat susunan topi ini dari luar ke dalam.'),
dict(nama='Tali dagu',teks='Tali kulit dengan gesper kecil. Tanpa tali ini, topi yang berat di tepi mudah terlepas saat menunduk.',keyakinan='ditafsirkan'),
dict(nama='Pita silang',teks='Dua pita besi menyilang di puncak dan menjepit sambungan lempeng. Cara ini dikenal dari topi abad ke-13 yang ditemukan di Marsleben dan Emmersdorf.',keyakinan='terbukti'),
dict(nama='Tepi lebar',teks='Dibuat terpisah, lalu dipaku ke mangkuk. Pinggirnya digulung supaya kaku dan tidak tajam.',keyakinan='terbukti'),
dict(nama='Mangkuk empat lempeng',teks='Empat lempeng segitiga lebih mudah ditempa daripada satu mangkuk utuh. Topi dari satu lembar besi baru umum pada akhir abad ke-14.',keyakinan='terbukti'),
dict(nama='Lapisan dalam',teks='Pita kulit dipaku di dalam bibir, lalu kantong kain berisi dijahit padanya. Bagian ini tidak ada yang tersisa, jadi bentuknya perkiraan.',keyakinan='perkiraan')]
def B(id,nama,teks,y,*k): return dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(q) for q in k])
bagian=[
B('tepi','Tepi topi','Lebarnya sekitar 6 cm dan miring ke bawah. Anak panah atau batu dari atas tembok terpental menjauhi wajah dan bahu.','terbukti',['^kabuto_tepi']),
B('pita','Pita dan paku','Besi lembaran yang besar sulit dibuat. Pandai besi menyatukan lempeng kecil dengan pita dan paku, seperti merakit tong.','terbukti',['^kabuto_pita']),
B('mangkuk','Mangkuk topi','Bentuknya membulat supaya pukulan meleset. Puncaknya diberi jarak dari kepala, jadi topi yang penyok tidak langsung mengenai tulang.','terbukti',['^kabuto_mangkuk']),
B('dagu','Tali dagu','Gambar dari abad ke-13 sering menunjukkan tali di bawah dagu. Letak gespernya di model ini perkiraan.','ditafsirkan',['^kabuto_dagu']),
B('dalam','Lapisan dalam topi','Kain berisi menjaga jarak antara besi dan kepala. Tidak ada contoh yang tersisa dari masa ini, jadi bentuknya perkiraan.','perkiraan',['^kabuto_dalam']),
B('coif','Topi linen','Kain linen putih yang dipakai hampir semua orang, dari petani sampai ksatria. Talinya terlihat di bawah dagu.','terbukti',['^coif']),
B('tudung','Tudung wol','Pakaian sehari-hari yang ikut dibawa berperang. Merah dari akar tanaman rubia termasuk warna yang terjangkau. Warnanya di sini pilihan pembuat model.','ditafsirkan',['^tudung']),
B('aketon','Aketon','Dua lapis linen dengan isi wol, kapas, atau kain bekas di antaranya. Jahitan tegak menjaga isinya supaya tidak turun ke bawah.','terbukti',['^aketon(atas)?__lapis'],['^aketon__bis']),
B('kerah','Kerah aketon','Kerahnya tegak dan kaku, tersembunyi di balik tudung. Leher tidak punya pelindung lain pada prajurit ini.','ditafsirkan',['^aketon(atas)?__(lapis|bis)',{'y':[-.24,-.05],'ax':[0,.12],'z':[-1,1]}]),
B('belahan','Belahan bawah','Belahan di depan dan belakang membuat kaki bebas melangkah dan naik saat menginjak busur.','ditafsirkan',['^aketon(atas)?__(lapis|bis)',{'y':[-1.0,-.80],'ax':[0,.05],'z':[-1,1]}]),
B('talihose','Tali kaus kaki','Dua pasang tali menahan kaus kaki supaya tidak melorot. Simpul dan letaknya di model ini perkiraan.','perkiraan',['^talihose']),
B('kait','Kait sabuk','Kait bercabang dua. Tali busur masuk ke kait, kaki menginjak sanggurdi, lalu otot kaki dan punggung menarik tali sampai terkunci.','terbukti',['^sabuk__besi',{'y':[-.70,-.56],'ax':[.03,.16],'z':[0,1]}]),
B('sabuk','Sabuk','Kulit tebal, karena seluruh tenaga tarikan busur lewat di sini. Tabung dan pedang juga bergantung padanya.','ditafsirkan',['^sabuk']),
B('tabung','Tabung anak panah','Melebar di bawah supaya sirip anak panah tidak rusak. Anak panah disimpan dengan mata di atas. Contoh aslinya lebih muda, jadi bentuk ini tafsiran.','ditafsirkan',['^tabung']),
B('pedang','Pedang pendek','Undang-undang Inggris tahun 1285 menyebut pedang dan pisau untuk orang yang hartanya sedikit. Jadi pedang bukan hanya milik ksatria. Bilah 56 cm di sini perkiraan.','ditafsirkan',['^pedang']),
B('sarung','Sarung pedang','Kayu tipis berlapis kulit dengan ujung besi. Dua tali kulit menggantungnya miring supaya tidak menyandung kaki.','ditafsirkan',['^sarung']),
B('buckler','Perisai kecil','Disebut buckler, garis tengahnya 27 cm. Dipegang satu tangan untuk menangkis. Buku latihan pedang dari sekitar 1300 memakainya.','ditafsirkan',['^buckler']),
B('hose','Kaus kaki wol','Dijahit dari potongan serong supaya melar. Bagian atasnya digantung dengan tali pada ikat pinggang celana dalam. Letak talinya perkiraan.','ditafsirkan',['^hose']),
B('sepatu','Sepatu','Kulit tipis yang dijahit terbalik lalu dibalik, sehingga jahitannya aman di dalam. Banyak sepatu seperti ini ditemukan di tanah basah kota pelabuhan.','ditafsirkan',['^sepatu']),
B('kemeja','Kemeja linen','Lapisan yang menempel di kulit. Hampir tidak terlihat setelah aketon dipakai.','ditafsirkan',['^kemeja']),
B('lengkung','Lengan busur','Kayu di tengah, urat hewan di depan, tanduk di belakang, lalu dibungkus kulit kayu supaya tidak lembap. Lebar busurnya sekitar 65 cm.','terbukti',['^(lepas|tarik)__(kulitkayu|tanduk)']),
B('tali','Tali busur','Banyak helai rami dipilin menjadi satu. Bagian tengahnya dililit karena terus bergesekan dengan kacang pelepas.','ditafsirkan',['^(lepas|tarik)__(tali|urat)']),
B('kacang','Kacang pelepas','Silinder dari tanduk rusa yang bisa berputar. Takiknya menahan tali. Saat pelatuk ditekan, silinder berputar dan tali terlepas.','terbukti',['^busur__tulang']),
B('sanggurdi','Sanggurdi dan pelatuk','Sanggurdi di ujung tempat kaki menginjak saat tali ditarik. Batang panjang di bawah gagang adalah pelatuknya. Tangan menggenggam gagang dan pelatuk sekaligus, lalu meremas.','terbukti',['^busur__besi']),
B('gagang','Gagang','Batang kayu lurus 76 cm, belum berpopor. Busur silang tua dari Eropa Tengah ditempel ke pipi atau bahu. Untuk tahun 1300 buktinya belum kami temukan, jadi cara membidik ini tafsiran.','ditafsirkan',['^busur__(kayu|tanduk)']),
B('ikatan','Ikatan busur','Busur tidak dipaku, melainkan diikat tali rami lewat lubang di gagang. Ikatan sedikit lentur, jadi hentakannya tidak memecah kayu.','terbukti',['^busur__rami']),
B('baut','Anak panah pendek','Disebut quarrel atau bolt. Batangnya gemuk dan pendek, siripnya hanya dua supaya rebah di alur gagang.','terbukti',['^baut'])]
def I(id,kat,nama,sebutan,jala,langkah_,bahan,teks,y,az,el,**k): return dict(id='panah_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah_,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el,**k)
inventaris=[
I('hose','pakaian','Kaus kaki wol','Hose','^(tali)?hose__',1,'Wol','Dua kaki terpisah dari paha sampai telapak, diikat ke celana dalam.','ditafsirkan',.5,.1),
I('sepatu','pakaian','Sepatu kulit','','^sepatu__',2,'Kulit','Sepatu setinggi mata kaki bersol tipis, dijahit terbalik.','ditafsirkan',.6,.35),
I('kemeja','pakaian','Kemeja linen','Chemise','^kemeja__',3,'Linen','Baju dalam longgar sampai paha.','ditafsirkan',.35,.1),
I('aketon','zirah','Aketon','Aketon, gambeson','^aketon(atas)?__',4,'Linen berisi wol atau kapas','Baju pelindung kain. Isinya ditahan jahitan tegak. Prajurit biasa memakainya tanpa rantai.','terbukti',.4,.1),
I('coif','pakaian','Topi linen','Coif','^coif__',5,'Linen','Topi tipis bertali dagu yang dipakai di bawah tudung dan topi besi.','terbukti',.6,.1),
I('tudung','pakaian','Tudung wol','Chaperon','^tudung__',6,'Wol','Tudung dengan kerah bahu dan ekor pendek.','ditafsirkan',.7,.1),
I('sabuk','pakaian','Sabuk berkait','Crochet','^sabuk__',7,'Kulit, besi','Sabuk dengan kait bercabang dua untuk menarik tali busur silang.','terbukti',-.35,.2),
I('tabung','senjata','Tabung anak panah','','^tabung__',7,'Kulit, kayu, besi','Berisi 12 anak panah dengan mata di atas. Bagian bawahnya melebar.','ditafsirkan',-1.2,.15),
I('pedang','senjata','Pedang pendek','','^pedang__',8,'Baja, besi, kulit','Bilah lurus 56 cm dengan hulu bundar. Senjata cadangan.','ditafsirkan',1.25,.05,gulir=.35),
I('buckler','senjata','Perisai kecil','Buckler','^buckler__',8,'Kayu, kulit, besi','Bundar, 27 cm, dengan tonjolan besi di tengah pelindung tangan.','ditafsirkan',1.05,.15),
I('helm','helm','Topi besi','Chapel de fer','helm',9,'Besi, kulit, linen','Empat lempeng besi, pita silang, dan tepi lebar yang dipaku.','terbukti',.5,.12),
I('busur','senjata','Busur silang','Arbalest','^(busur|lepas)__',10,'Kayu, tanduk, urat, besi','Busur komposit di ujung gagang kayu, dengan sanggurdi dan pelatuk panjang.','terbukti',.6,.75),
I('baut','senjata','Anak panah pendek','Quarrel','^baut__',11,'Kayu, besi, kulit','Panjang sekitar 35 cm dengan dua sirip dan mata besi bersoket.','terbukti',.5,.6)]
banding={'semua':dict(isi='Kain berisi, topi besi, dan busur silang. Zirahnya sedikit, senjatanya kuat.',kenapa='Ia prajurit bayaran atau milisi kota yang berjalan kaki, bukan ksatria berkuda.',t=11),
'helm':dict(isi='Topi besi bertepi lebar dengan wajah terbuka.',kenapa='Pemanah butuh melihat dan mendengar. Bahaya utamanya datang dari atas.',t=9),
'badan':dict(isi='Aketon, baju kain berisi yang dijahit tegak.',kenapa='Lebih murah dan lebih mudah dirawat daripada baju rantai.',t=8),
'perisai':dict(isi='Perisai bundar kecil 27 cm, digantung di pinggang.',kenapa='Kedua tangan dipakai untuk busur. Perisai besar biasanya dibawakan pembantu.',t=8),
'kaki':dict(isi='Kaus kaki wol dan sepatu kulit, tanpa pelindung.',kenapa='Ia harus berjalan jauh dan menekuk kaki untuk mengisi busur.',t=8),
'senjata':dict(isi='Busur silang komposit, ditambah pedang pendek.',kenapa='Tenaganya disimpan mekanisme, jadi pemanah bisa dilatih lebih cepat.',t=11)}
sumber=[
dict(klaim='Buku latihan pedang dan buckler tertua yang dikenal dibuat di Jerman selatan, kira-kira tahun 1270 sampai 1320.',judul='Wikipedia, Royal Armouries Ms. I.33',url='https://en.wikipedia.org/wiki/Royal_Armouries_Ms._I.33'),
dict(klaim='Topi besi abad ke-13 dari Marsleben dan Emmersdorf memakai lempeng segitiga yang disatukan pita besi, dengan tepi yang dipasang terpisah. Ada juga mangkuk satu lembar. Pemakainya kebanyakan prajurit pejalan kaki.',judul='Wikipedia, Kettle hat',url='https://en.wikipedia.org/wiki/Kettle_hat'),
dict(klaim='Pada 1285 pemilik tanah kecil di Inggris wajib punya baju berlapis, helm besi, tombak, dan pisau. Orang yang hartanya sedikit wajib punya pedang, pisau, dan senjata kecil lain.',judul='Statute of Winchester, 1285',url='https://statutes.org.uk/site/the-statutes/thirteenth-century/1285-13-edward-1-the-statute-of-winchester/'),
dict(klaim='Gagang busur silang bersandar di pipi atau bahu kanan. Pelatuknya batang besi panjang di bawah gagang. Busur komposit mungkin sampai di Eropa pada abad ke-12 atau lebih awal dan paling umum sejak abad ke-14. Contoh bertanggal yang tertua berasal dari 1460.',judul='Metropolitan Museum Journal 44, The Crossbow of Count Ulrich V',url='https://resources.metmuseum.org/resources/metpublications/pdf/The_Crossbow_of_Count_Ulrich_V_of_Wurttemberg_The_Metropolitan_Museum_Journal_v_44_2009.pdf'),
dict(klaim='Baju berisi dipakai sendirian oleh prajurit berpangkat rendah. Isinya wol, kain bekas, bulu, atau kapas, dijahit tegak, dan hampir selalu berkerah kaku.',judul='myArmoury, Quilted Armour Defenses of the High Middle Ages',url='https://myarmoury.com/feature_spot_quilted.html'),
dict(klaim='Kait sabuk sudah ada sejak akhir abad ke-12. Tabung anak panah sering melebar di bawah, tetapi contohnya baru dari akhir abad ke-14 dan sesudahnya. Pada 1307 Raja Edward I memesan seratus busur silang bersanggurdi satu kaki. Busur baja baru tercatat sejak abad ke-14.',judul='The Medieval Combat Society, Crossbows',url='https://www.themcs.org/weaponry/crossbows/crossbows.htm'),
dict(klaim='Pemanah bayaran Genoa bekerja dalam regu dengan pembantu pembawa perisai besar. Mereka membawa belati, helm ringan, dan sering juga baju rantai. Model ini versi yang lebih sederhana.',judul='Wikipedia, Genoese crossbowmen',url='https://en.wikipedia.org/wiki/Genoese_crossbowmen'),
dict(klaim='Busur silang dari kayu, tanduk, urat, lem, kulit kayu, dan tali rami. Contoh dari abad ke-15 ini panjangnya 95,6 cm, lebarnya 75,5 cm, beratnya hampir 4 kg. Busur di sini lebih kecil karena lebih tua.',judul='The Metropolitan Museum of Art, Crossbow 29.158.647',url='https://www.metmuseum.org/art/collection/search/23336'),
dict(klaim='Busur komposit muncul di Eropa pada abad ke-13, busur baja sekitar abad ke-14. Kacang pelepas dibuat dari tanduk rusa, tulang, atau logam.',judul='Wikipedia, Crossbow',url='https://en.wikipedia.org/wiki/Crossbow')]
z=dict(id='panah',nama='Pemanah silang',tahun=1300,tempat='Italia dan Eropa Barat, sekitar 1300',peta=dict(w='eropa',x='Prajurit pejalan kaki dari kota seperti Genoa, sekitar 1300: baju kain berisi, topi besi bertepi lebar, dan busur silang.'),
lambang='panah pemanah silang crossbow busur genoa topi besi kettle hat chapel de fer aketon gambeson buckler prajurit',pembuka='Bukan ksatria, melainkan prajurit biasa. Zirahnya sebagian besar dari kain.',bahan=BH,
urut=['hose','sepatu','kemeja','aketon','coif','tudung','sabuk','pedang','helm','busur','baut'],ikut=dict(talihose='hose',aketonatas='aketon',tabung='sabuk',sarung='pedang',buckler='pedang',lepas='busur',tarik='baut'),tunda=['talihose','tabung','buckler','baut','tarik'],
sembunyi=dict(lepas=[10.74,99],talihose=[2.92,99],kemeja=[4.02,99],tubuh=[2.96,99],braies=[2.96,99],aketonatas=[6.02,99]),
datang=dict(hose=[0,-.22,.05,1.05],talihose=[0,0,.10,1],sepatu=[0,-.02,.22,1],kemeja=[0,.55,0,1.12],aketon=[0,.05,.12,1.16],aketonatas=[0,.05,.12,1.16],coif=[0,.20,0,1.05],tudung=[0,.28,0,1.15],sabuk=[0,0,.05,1.4],tabung=[-.30,0,-.05,1],pedang=[.30,0,.05,1],sarung=[.30,0,.05,1],buckler=[.32,.05,.05,1],helm=[0,.32,0,1],busur=[.10,.05,.40,1],lepas=[.10,.05,.40,1],baut=[0,.16,0,1],tarik=[0,0,0,1]),
dekat=[[4.02,6.02],[8.02,9.02]],ruang=[[0,.38,.14],[6,.40,.16],[8,.42,.28],[9,.42,.28],[10,.46,.28],[11,.52,.28]],lambat=[9.99,11],langkah=langkah,bongkar=bongkar,bagian=bagian,
tur=dict(t=9,henti=[['tepi','Kenapa topinya bertepi lebar?',[0,.05,.10],.45,.10,.80],['pita','Kenapa dirakit dari lempeng kecil?',[0,.12,.02],.9,.45,.70],['aketon','Bisakah kain menahan pedang?',[0,-.38,.10],.35,.05,1.05],['kait','Untuk apa kait di sabuk?',[-.09,-.62,.10],-.25,.15,.70],['buckler','Kenapa perisainya sekecil ini?',[.20,-.61,.08],1.0,.10,.90]]),
inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/panah/armour.json','w'),ensure_ascii=False)
