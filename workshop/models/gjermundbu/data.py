# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/gjermundbu'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana wol',0,'Celana wol yang longgar di paha dan menyempit di betis.','Tidak ada kain yang tersisa di makam Gjermundbu. Potongan ini mengikuti sisa celana dari Hedeby, kota dagang Viking di selatan.','Pakai celana',D),
L('Lilitan betis dan sepatu',1,'Pita wol dililit di betis, lalu sepatu kulit setinggi mata kaki.','Sepatu kulit seperti ini banyak ditemukan. Lilitan betis lebih lemah buktinya di Norwegia, jadi bagian itu perkiraan.','Lilit betis',D),
L('Tunik wol',2,'Baju wol berlengan panjang sampai di atas lutut, dengan pita tenun di tepinya.','Wol tetap hangat walau basah. Di bawah rantai, kain tebal juga menahan gesekan dan benturan. Warna hijaunya perkiraan.','Pakai tunik',D),
L('Baju rantai',3,'Ribuan cincin besi yang saling mengait. Tiap cincin memegang empat cincin lain.','Sekitar 85 pecahan baju rantai ditemukan di makam ini, beratnya 5,5 kg. Lengan pendek dan panjang sampai pinggul adalah hasil penyusunan ulang.','Kenakan rantai',T),
L('Sabuk',4,'Sabuk kulit sempit dengan gesper perunggu.','Sabuk memindahkan sebagian beban rantai dari bahu ke pinggul. Gespernya perkiraan, karena sabuk dari makam ini tidak kami temukan catatannya.','Kencangkan sabuk',K),
L('Pedang berlapis perak',5,'Pedang bermata dua dalam sarung kulit, dengan gagang berlapis perak berhias jalinan.','Pedang mahal dan hanya dimiliki orang berkedudukan tinggi. Bentuk gagang seperti ini disebut tipe S oleh para ahli.','Gantung pedang',T),
L('Kapak',6,'Kapak bermata lebar yang diselipkan pada gelung kulit di pinggang.','Dua mata kapak ada di makam ini, dan ada bekas sayatan dalam pada matanya. Gagang dan cara membawanya perkiraan.','Selipkan kapak',D),
L('Helm berpelindung mata',7,'Kubah besi dengan pelindung mata seperti kacamata, dan duri kecil di puncaknya. Tidak ada tanduk.','Hanya dua helm Viking yang ditemukan hampir utuh, dan ini salah satunya. Belum pernah ada helm bertanduk dari zaman Viking.','Pakai helm',T),
L('Memegang tombak',8,'Tombak bermata besi panjang. Seluruhnya 2,4 m.','Tombak adalah senjata yang paling umum. Makam ini berisi beberapa mata tombak, tetapi gagang kayunya habis terbakar.','Pegang tombak',D),
L('Perisai bundar',9,'Papan kayu tipis bergaris tengah 86 cm, dipegang di balik tonjolan besi di tengahnya.','Empat tonjolan besi seperti ini ada di makam Gjermundbu. Papannya mengikuti perisai yang masih utuh dari Trelleborg di Denmark.','Angkat perisai',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tirai rantai',teks='Cincin di tepi helm mungkin sisa tirai seperti ini. Para ahli belum sepakat, jadi bentuknya tafsiran.',keyakinan=D),
dict(nama='Pelindung mata',teks='Lebarnya 15 cm, tebalnya sampai 6 mm. Garis logam di sekeliling mata menyerupai bulu mata.',keyakinan=T),
dict(nama='Pita silang dan duri',teks='Satu pita dari dahi ke tengkuk, satu lagi dari telinga ke telinga. Durinya setinggi kira-kira 2 cm.',keyakinan=T),
dict(nama='Empat lempeng kubah',teks='Lempeng besi segitiga setebal hanya 1 mm, dijepit oleh pita-pitanya.',keyakinan=T),
dict(nama='Pita dahi',teks='Besi setinggi 6 cm yang melingkari kepala, dengan garis timbul di tepi atasnya.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Tidak ada lapisan yang tersisa. Kain ini perkiraan, karena besi tidak nyaman langsung di kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('bulu_mata','Garis seperti bulu mata','Garis dari logam putih kekuningan ditanam di sekeliling mata. Pada pecahan aslinya terhitung sedikitnya 40 garis.',T,'^kabuto_mata__garis_hias'),
b('mata','Pelindung mata','Bentuknya seperti kacamata besi. Bagian ini menahan sabetan ke mata dan hidung, dan membuat pemakainya tampak menakutkan.',T,'^kabuto_mata'),
b('duri','Duri di puncak','Duri kecil setinggi kira-kira 2 cm berdiri di atas lempeng puncak. Hanya itu yang menonjol dari helm ini, bukan tanduk.',T,('^kabuto_pita',{'y':[.148,.30],'ax':[0,.012],'z':[-.02,.03]})),
b('pita','Pita silang','Pita besi selebar 17 mm menutup sambungan empat lempeng kubah, lalu dipaku.',T,'^kabuto_pita'),
b('kubah','Lempeng kubah','Tebalnya hanya sekitar 1 mm. Empat lempeng kecil lebih mudah dibuat daripada satu mangkuk besi utuh.',T,'^kabuto_kubah'),
b('dahi','Pita dahi','Pita setinggi 6 cm ini mengikat seluruh helm. Kelilingnya sekitar 65 cm.',T,'^kabuto_dahi'),
b('tirai','Tirai rantai','Rantai menutup tengkuk dan pipi. Yang tersisa hanya beberapa cincin di tepi helm, jadi panjang dan bentuknya tafsiran.',D,'^kabuto_tirai'),
b('lapisan','Lapisan dalam','Kain tebal di dalam helm. Tidak ada sisanya pada temuan, jadi ini perkiraan.',K,'^kabuto_dalam'),
b('janggut','Janggut pendek','Janggut dan rambut hanya perkiraan. Tulang di makam ini terbakar, jadi rupa pemiliknya tidak diketahui.',K,'^janggut'),
b('rantai','Baju rantai','Cincin besinya bergaris tengah sekitar 8 mm. Sebagian ditutup paku kecil, sebagian lagi utuh tanpa sambungan. Diperkirakan jumlahnya sekitar 25.000 pada pecahan yang tersisa.',T,'^baju','^lenganr'),
b('pita_tenun','Pita tenun','Tepi baju orang berada sering dihiasi pita tenun warna-warni. Pola dan warnanya di sini perkiraan.',K,'^tunik__pita_tenun'),
b('tunik','Tunik wol','Lengannya panjang, roknya melebar supaya mudah melangkah dan berkuda. Tidak ada tunik yang tersisa di makam ini.',D,'^tunik'),
b('hulu','Gagang berlapis perak','Pangkal gagang bercuping tiga dan palang pendek dilapisi perak dengan hiasan jalinan. Ini tanda pemilik yang kaya.',T,'^pedang__perak'),
b('pedang','Pedang tipe S','Bermata dua dengan alur di tengah bilah, supaya ringan. Panjangnya di sini 96 cm, ukuran perkiraan karena bilah aslinya tidak lagi utuh.',D,'^pedang'),
b('sarung','Sarung pedang','Kayu tipis berbalut kulit. Hanya ujung logamnya yang ditemukan di makam, jadi bentuk lainnya perkiraan.',K,'^sarung'),
b('kapak','Kapak','Mata tipis dan lebar lebih ringan daripada kelihatannya. Bentuk pastinya kami sederhanakan dari kapak sezaman.',D,'^kapak'),
b('sabuk','Sabuk','Sabuk Viking umumnya sempit. Gesper dan ujung logamnya perkiraan.',K,'^sabuk'),
b('mata_tombak','Mata tombak','Besi sepanjang 38 cm dengan rusuk di tengah, disarungkan ke gagang dan dipaku. Panjangnya perkiraan.',D,'^tombak__(baja|besi)'),
b('tombak','Gagang tombak','Kayu lurus setebal kira-kira 2,6 cm. Panjang seluruhnya perkiraan, karena gagang asli jarang tersisa.',K,'^tombak'),
b('umbo','Tonjolan besi','Kubah besi di tengah perisai melindungi tangan yang memegang di baliknya. Orang menyebutnya umbo.',T,('^perisai__besi',{})),
b('pegangan','Pegangan kayu','Perisai Viking dipegang dengan satu tangan di tengah, tanpa tali di lengan. Jadi perisai bisa diputar dan didorong dengan cepat.',D,'^perisai__kayu'),
b('perisai','Papan perisai','Tujuh papan pinus, 8 mm di tengah dan makin tipis ke tepi. Merah dan putih mengikuti sisa cat di Trelleborg, tetapi polanya perkiraan.',D,'^perisai'),
b('kaki','Lilitan betis dan sepatu','Pita wol menjaga betis tetap hangat. Sepatunya dijahit terbalik lalu dibalik, supaya jahitannya ada di dalam.',D,'^lilitan','^sepatu'),
b('celana','Celana wol','Longgar di atas dan sempit di bawah. Warnanya perkiraan.',D,'^celana')]
tur=dict(t=8,henti=[['duri','Di mana tanduknya?',[0,.17,.0],.45,.12,.62,'Tidak ada. Helm bertanduk dari Veksø di Denmark dibuat sekitar 900 SM, jauh sebelum zaman Viking. Gambaran Viking bertanduk baru populer lewat panggung opera pada abad ke-19.'],['mata','Kenapa seperti memakai kacamata?',[0,.0,.12],.25,.03,.42],['tirai','Apakah lehernya tertutup rantai?',[.06,-.08,.04],1.1,.02,.60],['rantai','Berapa berat baju rantainya?',[.03,-.42,.13],-.35,.05,.62,'Pecahan yang tersisa beratnya 5,5 kg. Baju utuhnya diduga 8 sampai 10 kg.'],['hulu','Kenapa gagangnya berlapis perak?',[.19,-.50,.10],.75,.10,.50]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='gjermundbu_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana wol','brók','^celana__',1,'Wol','Celana yang longgar di paha dan sempit di betis. Potongannya mengikuti sisa kain dari Hedeby.',D,.35,.05),
iv('sepatu','pakaian','Lilitan betis dan sepatu','','^(lilitan|sepatu)__',2,'Wol, kulit','Pita wol yang dililit di betis dan sepatu kulit setinggi mata kaki.',D,.6,.15),
iv('tunik','pakaian','Tunik wol','kyrtill','^tunik__',3,'Wol','Baju berlengan panjang sampai di atas lutut, bertepi pita tenun. Warnanya perkiraan.',D,.35,.05),
iv('rantai','zirah','Baju rantai','brynja','^(baju|lenganr)__',4,'Besi','Baju rantai berlengan pendek, disusun dari sekitar 85 pecahan yang ditemukan di makam.',T,.45,.08),
iv('sabuk','pakaian','Sabuk','','^sabuk__',5,'Kulit, perunggu','Sabuk kulit sempit bergesper perunggu. Bentuknya perkiraan.',K,.25,.12),
iv('pedang','senjata','Pedang tipe S','','^pedang__',6,'Baja, perak, kulit','Pedang bermata dua dengan gagang berlapis perak berhias jalinan.',T,1.5,.1),
iv('sarung','senjata','Sarung pedang','','^sarung__',6,'Kayu, kulit, perunggu','Sarung kayu berbalut kulit dengan ujung perunggu. Bentuknya perkiraan.',K,1.5,.1),
iv('kapak','senjata','Kapak','','^kapak__',7,'Besi, kayu','Kapak bermata lebar. Matanya ada di makam, gagangnya perkiraan.',D,2.5,.1),
iv('helm','helm','Helm Gjermundbu','hjálmr','helm',8,'Besi','Kubah dari empat lempeng besi tipis, dengan pelindung mata seperti kacamata.',T,.40,.05),
iv('tombak','senjata','Tombak','spjót','^tombak__',9,'Besi, kayu','Tombak sepanjang 2,4 m dengan mata besi 38 cm. Panjangnya perkiraan.',D,.0,.1,gulir=.75),
iv('perisai','senjata','Perisai bundar','skjöldr','^perisai__',10,'Kayu, kulit, besi','Papan pinus bergaris tengah 86 cm dengan tonjolan besi di tengah.',D,.55,.05)]
banding=dict(
 semua=dict(isi='Kepala suku Norwegia sekitar tahun 970, dari isi makam Gjermundbu.',kenapa='Kebanyakan orang Viking hanya punya perisai dan tombak atau kapak. Helm dan baju rantai milik orang kaya.',t=10),
 helm=dict(isi='Kubah empat lempeng dengan pelindung mata, tanpa tanduk.',kenapa='Lempeng 1 mm yang dijepit pita besi cukup kuat dan tetap ringan.',t=8),
 badan=dict(isi='Baju rantai berlengan pendek di atas tunik wol.',kenapa='Rantai menahan sayatan dan tetap lentur. Tusukan dan benturan keras ditahan oleh perisai.',t=4),
 perisai=dict(isi='Perisai bundar 86 cm, dipegang di tengah.',kenapa='Tanpa tali lengan, perisai bisa diputar ke segala arah untuk menangkis.',t=10),
 kaki=dict(isi='Celana wol, lilitan betis, dan sepatu kulit. Tidak ada besi di kaki.',kenapa='Prajurit berjalan kaki dan berlayar. Perisai besar melindungi sampai ke paha.',t=2),
 senjata=dict(isi='Tombak, pedang berlapis perak, dan kapak.',kenapa='Tombak untuk jarak jauh, kapak dan pedang untuk jarak dekat. Pedang juga tanda kedudukan.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); SG='https://sagy.vikingove.cz/en/'
sumber=[
S('Susunan helm: empat lempeng 1 mm, pita 17 mm, pita dahi 6 cm, duri 22 mm, pelindung mata 150 × 80 mm dengan sedikitnya 40 garis, dan sisa cincin di tepinya.','Projekt Forlǫg: The Helmet from Gjermundbu',SG+'the-helmet-from-gjermundbu/'),
S('Baju rantai: sekitar 85 pecahan, 5,5 kg, sekitar 25.000 cincin, lengan pendek, dan dugaan berat asli 8 sampai 10 kg.','Projekt Forlǫg: The Mail from Gjermundbu, Norway',SG+'the-mail-from-gjermundbu-norway/'),
S('Cincin kawat tebal di tepi helm berjarak 2,4 sampai 2,7 cm, dan usulan cara tirai rantai digantung padanya.','Projekt Forlǫg: Methods of mail suspension','https://sagy.vikingove.cz/methods-of-mail-suspension-used-on-early-medieval-european-helmets/'),
S('Helm ditemukan tahun 1943 di Haugsbygd, Ringerike, dan sekarang ada di Museum Sejarah Budaya di Oslo.','Wikipedia: Gjermundbu helmet','https://en.wikipedia.org/wiki/Gjermundbu_helmet'),
S('Cerita penemuan, isi makam, helm yang ditusuk saat pemakaman, dan dugaan bahwa pemiliknya pernah bertugas di timur.','ScienceNorway: Did this Viking helmet belong to a Norwegian warrior','https://sciencenorway.no/archaeology-viking-age-vikings/did-this-viking-helmet-belong-to-a-norwegian-warrior-who-served-rulers-in-the-east/1964783'),
S('Tidak ada bukti helm bertanduk dari zaman Viking. Kebanyakan prajurit mungkin tidak memakai helm besi.','National Museum of Denmark: Helmets','https://en.natmus.dk/historical-knowledge/denmark/prehistoric-period-until-1050-ad/the-viking-age/weapons/helmets/'),
S('Helm bertanduk dari Veksø berasal dari Zaman Perunggu, sekitar 900 SM.','Aarhus University: New study about the Viksø helmets','https://cas.au.dk/en/archaeology-and-heritage-studies/news-and-events/news/show/artikel/new-study-about-the-viksoe-helmets'),
S('Bentuk gagang pedang tipe S: tiga cuping, palang yang melebar ke ujung, dan lapisan perak berhias jalinan.','Reliks: Petersen Viking Sword Typology, Type S','https://www.reliks.com/petersen-viking-sword-typology/type-s/'),
S('Perisai Trelleborg dari akhir abad ke-10: papan pinus, lubang tangan di tengah, dan garis tengah sekitar 80 cm.','National Museum of Denmark: Shields','https://en.natmus.dk/historical-knowledge/denmark/prehistoric-period-until-1050-ad/the-viking-age/weapons/shields/'),
S('Tebal papan, lapisan kulit, pegangan kayu, ukuran tonjolan besi, dan sisa cat merah dan putih pada perisai Trelleborg.','Projekt Forlǫg: Lesser known aspects of the Viking shield',SG+'lesser-known-aspects-of-the-viking-shield/'),
S('Bentuk dan ukuran mata kapak lebar dari zaman Viking.','Projekt Forlǫg: Two-handed axes',SG+'two-handed-axes/'),
S('Ukuran mata dan gagang tombak. Panjang gagang hanya bisa diduga.','Hurstwic: Viking Spear','https://hurstwic.org/history/articles/manufacturing/text/viking_spear.htm'),
S('Tunik, celana, lilitan betis, dan sepatu. Sisa kain dari zaman ini sedikit dan tersebar.','Hurstwic: Clothing in the Viking Age','https://hurstwic.org/history/articles/daily_living/text/clothing.htm'),
S('Pedang adalah senjata mahal milik orang berkedudukan tinggi.','National Museum of Denmark: Swords','https://en.natmus.dk/historical-knowledge/denmark/prehistoric-period-until-1050-ad/the-viking-age/weapons/swords/'),
S('Kebanyakan kapak adalah alat kerja yang bisa dipakai berperang.','National Museum of Denmark: Axes','https://en.natmus.dk/historical-knowledge/denmark/prehistoric-period-until-1050-ad/the-viking-age/weapons/axes/')]
z=dict(id='gjermundbu',nama='Kepala suku Viking',tahun=970,tempat='Gjermundbu, Norwegia, sekitar 970',sub='Norwegia',
 peta=dict(w='eropa',x='Kepala suku dari makam Gjermundbu, dengan helm berpelindung mata, baju rantai, dan perisai bundar.'),
 lambang='viking gjermundbu norwegia norway nordik norse skandinavia scandinavia kepala suku chieftain helm kacamata spectacle helmet tanduk horned baju rantai mail brynja perisai bundar round shield kapak axe tombak pedang tipe s ringerike',
 pembuka='Makam Gjermundbu ditemukan tahun 1943. Isinya helm, baju rantai, pedang, kapak, tombak, dan perisai seorang prajurit kaya.',
 bahan=B,urut=['celana','lilitan','tunik','baju','sabuk','pedang','kapak','helm','tombak','perisai'],ikut=dict(janggut='tunik',sepatu='lilitan',lenganr='baju',sarung='pedang'),tunda=['perisai'],
 datang=dict(celana=[0,-.25,.1,1.08],lilitan=[0,.05,.25,1.05],sepatu=[0,-.05,.25,1.05],tunik=[0,.45,.05,1.1],janggut=[0,.02,.12,1.02],baju=[0,.45,.05,1.1],lenganr=[0,.45,.05,1.1],sabuk=[0,0,.28,1.1],pedang=[.30,.02,.05,1],sarung=[.30,.02,.05,1],kapak=[-.12,.10,-.28,1],helm=[0,.42,.05,1.05],tombak=[-.35,0,.12,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(tubuh=[3.05,99],braies=[.98,99]),dekat=[[7.02,8.02]],ruang=[[0,.45,.16],[7.4,.55,.36],[8.0,.55,.36],[8.4,.80,.84]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/gjermundbu/armour.json','w'),ensure_ascii=False)
