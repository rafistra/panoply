# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/jawa'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='jawa_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); H=lambda isi,kenapa,t:dict(isi=isi,kenapa=kenapa,t=t)
langkah=[
L('Celana panjang bergaris',0,'Celana ketat sampai mata kaki, bergaris biru tua, hitam, dan putih.','Buku Raffles menyebut kancing dari pinggul sampai mata kaki. Kancing itu tidak terlihat di gambarnya.','Pakai celana',T),
L('Baju dalam putih',1,'Baju putih dengan sebaris kancing kecil sampai ke leher.','Dalam bahasa Jawa di buku itu disebut kotan. Punggungnya tidak terlihat di gambar.','Kenakan baju dalam',T),
L('Jaket bergaris',2,'Jaket ketat berlengan panjang dengan kancing emas dan gelung kuning.','Garisnya tegak di badan dan melingkar di lengan. Bagian depannya terbuka sampai pinggang.','Kenakan jaket',T),
L('Kain batik',3,'Kain batik cokelat dan gading sampai bawah lutut. Satu ujungnya menjuntai di depan.','Motifnya kami gambar sendiri mengikuti kesan di gambar lama. Itu bukan motif bernama.','Lilitkan kain',T),
L('Dua keris dan pedang',4,'Dua keris diselipkan di depan. Pedang tergantung di sisi kiri dengan sabuk hitam emas.','Buku itu menyebut tiga keris: milik sendiri, warisan leluhur, dan pemberian mertua. Di gambar hanya terlihat dua.','Selipkan kerisnya',T),
L('Ikat kepala dan topi',6,'Topi hitam bertepi emas dipakai miring di atas ikat kepala.','Topi seperti ini mungkin gaya daerah barat Jawa. Tepinya yang lebar meneduhi wajah.','Pasang topinya',T),
L('Memegang tombak',8,'Tombak bermata panjang, dengan bagian kuning di bawah matanya.','Tingginya di gambar kira-kira 200 cm. Tombak Jawa asli dari masa itu bisa sampai 312 cm.','Pegang tombaknya',T)]
bongkar=[dict(nama='Topi utuh',teks='Geser untuk melihat susunan topi ini dari luar ke dalam.'),
dict(nama='Hiasan sisi',teks='Lembaran hitam bertepi emas di sisi kiri topi.',keyakinan=T),
dict(nama='Topi bertepi emas',teks='Tempurung bulat dengan tepi lebar berpinggir emas.',keyakinan=T)]
bagian=[
b('daun','Hiasan sisi topi','Lembaran hitam bertepi emas, bentuknya mirip daun atau sayap.',T,'^kabuto_daun'),
b('topi','Topi bertepi lebar','Bahannya mungkin beludru. Buku Raffles menyebut topi beludru berenda emas di daerah barat.',D,'^kabuto_topi'),
b('ikat','Kain ikat kepala','Kain bermotif merah tua yang disimpul di belakang telinga kiri.',T,'^ikat'),
b('rambut','Rambut panjang','Di gambar, rambutnya dibiarkan terurai di punggung.',T,'^rambut'),
b('kancing','Kancing emas','Kancing di satu sisi dan gelung kuning di sisi lain.',T,'^baju__(emas|gelung)'),
b('jaket','Jaket bergaris','Ini kain biasa, bukan zirah logam. Potongan punggungnya tafsiran kami.',T,'^baju'),
b('kotan','Baju dalam','Kerahnya pendek dan tegak.',T,'^kotan'),
b('keris','Dua keris','Satu di sisi kanan, satu di kiri depan. Warangkanya lonjong, dan hulunya melengkung.',T,'^keris'),
b('sabuk','Sabuk pedang','Hitam bersulur kuning. Ujungnya yang panjang menjuntai di sisi kanan.',T,'^sabuk'),
b('pedang','Pedang','Hanya sarung dan hulunya yang terlihat di gambar. Bentuk bilahnya tidak kami tebak.',T,'^pedang'),
b('lilit','Lilitan pinggang','Buku itu menyebut sabuk kain yang dililit tujuh atau delapan kali. Di gambar yang terlihat hanya lilitan luarnya.',D,'^lilit'),
b('kain','Kain batik','Banyak lipatan di depan, jadi langkah kaki tetap leluasa.',T,'^kain'),
b('celana','Celana panjang ketat','Kaki tetap telanjang di gambar, walau bukunya menyebut sepatu atau sandal.',T,'^celana'),
b('mata','Mata tombak','Panjang seperti daun, dengan pangkal yang melebar.',T,'^tombak__(besi_tombak|lilit_kuning)'),
b('tombak','Gagang tombak','Kayu gelap yang lurus.',T,'^tombak')]
tur=dict(t=6,henti=[['jaket','Di mana zirahnya?',[0,-.40,.15],.35,.05,.72,'Tidak ada zirah logam. Buku Raffles juga tidak menyebut baju besi dalam daftar senjata Jawa.'],['lilit','Apa yang dipakai di balik jaketnya?',[0,-.60,.16],.4,.05,.58,'Menurut buku itu, kain yang dililit berkali-kali dari bawah lengan sampai pinggul.'],['keris','Kenapa kerisnya lebih dari satu?',[.02,-.47,.18],.2,.08,.45,'Setiap keris punya asal: milik sendiri, warisan leluhur, atau pemberian mertua.'],['topi','Kenapa topinya miring?',[0,.10,.05],.5,.10,.55]])
inventaris=[
iv('celana','pakaian','Celana bergaris Jawa','','^celana__',1,'Kain','Celana panjang ketat sampai mata kaki.',T,.30,.05),
iv('kotan','pakaian','Baju dalam Jawa','','^kotan__',2,'Kain','Baju putih berkancing kecil.',T,.35,.08),
iv('jaket','pakaian','Jaket bergaris Jawa','','^baju__',3,'Kain','Jaket ketat berlengan panjang dengan kancing emas.',T,.35,.08),
iv('kain','pakaian','Kain batik Jawa','','^(kain|lilit)__',4,'Kain batik','Kain berlipat sampai bawah lutut, dengan lilitan di pinggang.',T,.35,.08),
iv('keris','senjata','Dua keris Jawa','','^keris__',5,'Kayu, logam','Keris dalam warangka kayu lonjong, panjangnya kira-kira 48 cm.',T,.3,.05),
iv('pedang','senjata','Pedang Jawa','','^(pedang|sabuk)__',5,'Kayu, kulit, logam','Pedang ramping bersarung gelap dengan sabuk hitam emas.',T,1.2,.05),
iv('topi','helm','Topi Jawa','','helm',6,'Mungkin beludru','Topi hitam bertepi emas dengan hiasan seperti daun di sisi kiri.',T,.75,.08),
iv('ikat','pakaian','Ikat kepala Jawa','','^ikat__',6,'Kain','Kain bermotif merah tua yang disimpul di belakang telinga kiri.',T,.75,.10),
iv('tombak','senjata','Tombak Jawa','','^tombak__',7,'Kayu, besi','Tombak bermata panjang dengan bagian gagang kuning.',T,.3,.05,gulir=.6)]
banding=dict(
 semua=H('Bangsawan Jawa berbusana perang, sekitar 1815.','Bentuknya mengikuti gambar berwarna di buku Raffles yang terbit tahun 1817.',7),
 helm=H('Topi kain bertepi lebar di atas ikat kepala.','Topi ini meneduhi wajah dan menunjukkan kedudukan, bukan menahan pukulan.',6),
 badan=H('Beberapa lapis baju dan lilitan kain.','Tidak ada zirah logam. Badannya dililit kain berkali-kali.',4),
 perisai=H('Tidak ada perisai di gambar ini.','Perisai bundar masih dikenal di Jawa waktu itu, tetapi tidak dipegang tokoh ini.',7),
 kaki=H('Celana panjang, kain batik, dan kaki telanjang.','Kain dilipat longgar supaya langkahnya tetap bebas.',4),
 senjata=H('Tombak, pedang, dan dua keris.','Tombak untuk jarak jauh, pedang dan keris untuk jarak dekat.',7))
R='https://archive.org/details/b22012382_0001/page/'
sumber=[
S('Gambar berwarna orang Jawa dalam busana perang.','T.S. Raffles, The History of Java I, 1817',R+'n154'),
S('Uraian tiap lapis pakaian dan tiga keris.','T.S. Raffles, The History of Java I, halaman 88 sampai 92',R+'n153'),
S('Daftar senjata Jawa. Zirah tidak disebut.','T.S. Raffles, The History of Java I, halaman 295 sampai 297',R+'n371'),
S('Tombak Jawa dari 1800 sampai 1823, panjang 312 cm.','Wereldmuseum RV-360-2723','https://collectie.wereldmuseum.nl/en/records/obj_606423'),
S('Perwira Jawa dilihat dari belakang, sekitar 30 tahun lebih tua.','Jan Brandes, Rijksmuseum NG-1985-7-2-65','http://hdl.handle.net/10934/RM0001.COLLECT.197373')]
z=dict(id='jawa',nama='Bangsawan Jawa',tahun=1815,tempat='Jawa, sekitar 1815',sub='Busana perang, Jawa',
 peta=dict(w='nusantara',x='Bangsawan Jawa dalam busana perang: jaket bergaris, kain batik, dua keris, dan topi bertepi emas.'),
 lambang='jawa java javanese bangsawan noble raffles keris kris batik jaket jacket topi hat pedang sword tombak spear perwira officer asia tenggara southeast asia indonesia',
 pembuka='Ini busana perang dari kain, bukan zirah logam. Rujukannya gambar di buku Raffles, penguasa Inggris di Jawa waktu itu, jadi kita melihatnya lewat mata orang luar.',
 bahan=B,urut=['celana','kotan','baju','kain','keris','helm','tombak'],ikut=dict(rambut='celana',lilit='keris',sabuk='keris',pedang='keris',ikat='helm'),tunda=[],
 datang=dict(celana=[0,-.15,.10,1.12],rambut=[0,.02,0,1.02],kotan=[0,.02,.22,1.10],baju=[0,.02,.26,1.10],kain=[0,-.10,.22,1.12],lilit=[0,0,.22,1.12],keris=[0,.24,.12,1],sabuk=[0,0,.26,1.14],pedang=[.26,.02,.06,1],helm=[0,.26,0,1.02],ikat=[0,.20,.02,1.05],tombak=[-.25,.05,.15,1]),
 sembunyi=dict(braies=[.98,99],tubuh=[2.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.16],[5.4,.58,.42]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/jawa/armour.json','w'),ensure_ascii=False)
