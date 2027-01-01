# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/het'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik wol sebetis',0,'Tunik wol panjang dengan lengan sampai siku.','Relief Mesir tentang perang Kadesh memperlihatkan prajurit Het berbaju panjang seperti ini. Warnanya perkiraan.','Pakai tunik',D),
L('Bot kulit',1,'Bot kulit pendek dengan ujung sedikit naik.','Sepatu berujung naik sering ada di seni Het, tetapi tidak pada prajurit biasa. Ini tafsiran kami.','Pakai bot',K),
L('Baju sisik perunggu',2,'Baju berlapis sisik perunggu kecil sampai bawah lutut.','Sisik perunggu ditemukan di ibu kota Hattusa dan di Ortaköy. Potongan bajunya perkiraan.','Pakai zirah',D),
L('Sabuk, pedang, dan kapak',3,'Sabuk lebar dengan pedang pendek dan kapak berduri.','Ketiganya ada pada sosok besar di Gerbang Raja, Hattusa. Sosok itu dewa, bukan prajurit.','Pasang sabuk',D),
L('Helm Şapinuwa',4,'Helm perunggu runcing setinggi 33 cm.','Mengikuti helm dari Ortaköy, kota Şapinuwa kuno. Itulah satu-satunya helm Kerajaan Het yang tersisa.','Pakai helm',T),
L('Perisai angka delapan',5,'Perisai kulit sapi yang menyempit di tengah.','Bentuknya digambar orang Mesir pada relief Kadesh. Ukuran 96 kali 56 cm adalah perkiraan.','Angkat perisai',D),
L('Tombak',6,'Tombak setinggi 2 meter dengan mata perunggu.','Tombak awak kereta Het di relief Mesir panjangnya kira-kira 1,85 sampai 2,15 m.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Pita',teks='Pita panjang dari puncak ke punggung. Bahannya tidak diketahui.',keyakinan=D),
dict(nama='Kerucut perunggu',teks='Satu lembar perunggu yang dilipat, dengan kampuh tegak di belakang.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Topi kulit supaya perunggu tidak menekan kepala.',keyakinan=K),
dict(nama='Pelindung pipi',teks='Dibuat terpisah. Lubang pakunya masih ada di helm asli.',keyakinan=T),
dict(nama='Pelindung tengkuk',teks='Lempeng terpisah yang menutup leher belakang.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('pita','Pita helm','Sosok di Gerbang Raja memakai pita sampai kira-kira setinggi siku.',T,'^kabuto_pita'),
b('helm','Helm','Helm aslinya ditemukan gepeng di bangunan yang terbakar, lalu dibentuk kembali.',T,'^kabuto_(mangkuk|dalam)'),
b('pipi','Pelindung pipi dan tengkuk','Bagian ini dipaku ke tepi helm, jadi telinga dan leher ikut tertutup.',T,'^kabuto_(pipi|tengkuk)'),
b('sisik','Sisik perunggu','Kebanyakan sisik dari Hattusa panjangnya 5 sampai 6 cm dan lebarnya sekitar 2,5 cm.',T,'^(zirah|bahu)__sisik'),
b('alas','Alas kain','Sisik dijahit ke kain atau kulit. Alas aslinya tidak tersisa.',D,'^(zirah|bahu)__linen_alas'),
b('tepi','Kelim kulit','Kelim ini perkiraan kami supaya sisik di tepi tidak lepas.',K,'^(zirah|bahu)__kulit_tepi'),
b('tunik','Tunik','Relief Mesir memperlihatkan baju sampai siku dan mata kaki.',D,'^tunik(dalam)?__'),
b('bot','Bot','Tidak ada sepatu prajurit Het yang ditemukan.',K,'^bot'),
b('sabuk','Sabuk','Sosok di Gerbang Raja memakai sabuk lebar yang diikat rapat. Lapisan perunggunya perkiraan.',D,'^sabuk'),
b('pedang','Pedang pendek','Sarungnya melengkung di ujung dan pangkal gagangnya seperti bulan sabit.',D,'^pedang'),
b('kapak','Kapak berduri','Duri tumpul di punggung kapak adalah ciri kapak perang Het.',T,'^kapak'),
b('perisai','Perisai','Lekuk di kedua sisi memberi ruang untuk menusukkan tombak.',D,'^perisai'),
b('tombak','Tombak','Mata tombak dari masa ini kebanyakan berselongsong, jadi gagangnya masuk ke dalam perunggu.',T,'^tombak')]
tur=dict(t=7,henti=[['helm','Dari mana bentuk helmnya?',[0,.14,.12],.4,.1,.6,'Dari helm perunggu yang ditemukan di Ortaköy, Turki, pada tahun 2002. Tingginya 33 cm.'],['sisik','Apakah zirahnya asli Het?',[0,-.40,.15],.2,.05,.6,'Sisiknya ya. Puluhan sisik perunggu ditemukan di Hattusa. Bentuk bajunya kami susun sendiri.'],['kapak','Apa duri di punggung kapaknya?',[-.24,-.58,.0],-1.2,.08,.7],['perisai','Kenapa perisainya menyempit di tengah?',[.42,-.60,.25],1.,.05,1.1],['tombak','Seberapa panjang tombaknya?',[-.40,-.20,.20],-.4,.03,1.3]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='het_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik Het','','^tunik(dalam)?__',1,'Wol','Tunik panjang dengan lis merah dan rumbai.',D,.3,.08),
iv('bot','pakaian','Bot Het','','^bot__',2,'Kulit','Bot pendek dengan ujung sedikit naik.',K,.5,.25),
iv('zirah','zirah','Baju sisik Het','','^(zirah|bahu)__',3,'Perunggu, linen, kulit','Baju bersisik perunggu kecil.',D,.3,.08),
iv('pedang','senjata','Pedang pendek Het','','^pedang__',4,'Perunggu, kulit, kayu','Pedang pendek bergagang bulan sabit.',D,.9,.05),
iv('kapak','senjata','Kapak perang Het','','^kapak__',4,'Perunggu, kayu','Kapak perunggu dengan empat duri di punggungnya.',T,-.9,.05),
iv('helm','helm','Helm Şapinuwa','','helm',5,'Perunggu, kulit','Helm runcing dengan pelindung pipi dan tengkuk.',T,.6,.08),
iv('perisai','senjata','Perisai angka delapan Het','','^perisai__',6,'Kulit sapi, kayu','Perisai kulit yang menyempit di tengah.',D,.45,.05),
iv('tombak','senjata','Tombak Het','','^tombak__',7,'Perunggu, kayu','Tombak tusuk bermata daun.',D,1.2,.02)]
banding=dict(
 semua=dict(isi='Helm, baju sisik, dan senjata perunggu.',kenapa='Helm, sisik, mata tombak, dan kapak perunggu ditemukan bersama di satu bangunan di Ortaköy.',t=7),
 helm=dict(isi='Helm perunggu runcing dengan pelindung pipi.',kenapa='Tengkuknya ikut tertutup, tidak seperti helm Asyur yang lebih muda.',t=5),
 badan=dict(isi='Sisik perunggu 5,5 cm di atas kain.',kenapa='Sisik kecil lebih lentur daripada lempeng besar.',t=3),
 perisai=dict(isi='Perisai kulit sapi 96 kali 56 cm.',kenapa='Kulit pada rangka kayu cukup ringan untuk dibawa di kereta.',t=6),
 kaki=dict(isi='Baju sampai bawah lutut dan bot pendek.',kenapa='Kami tidak menemukan pelindung kaki Het.',t=3),
 senjata=dict(isi='Tombak 2 meter, pedang pendek, dan kapak.',kenapa='Kapak dan pedang dipakai saat lawan sudah terlalu dekat untuk tombak.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Ukuran dan cara membuat helm Ortaköy.','Arkeonews: helm perunggu Het','https://arkeonews.net/a-rare-3300-year-old-bronze-helmet-reaching-the-present-from-the-hittite-empire-era/'),
S('Helm, sisik, mata tombak, dan kapak ditemukan bersama.','Hürriyet Daily News: helm Çorum','https://www.hurriyetdailynews.com/unique-warrior-helmet-on-display-175420'),
S('Sabuk, pedang, kapak, dan pita helm di Gerbang Raja.','Turkish Archaeological News: Gerbang Raja','https://www.turkisharchaeonews.net/node/170'),
S('Jumlah dan ukuran sisik zirah dari Hattusa.','Hulit, 2002: zirah sisik Zaman Perunggu Akhir','https://etheses.durham.ac.uk/id/eprint/1006/1/1006.pdf'),
S('Kapak berduri dan senjata perunggu Het.','Siegelová dan Tsumoto, 2011: logam Het','https://www.ancientportsantiques.com/wp-content/uploads/Documents/PLACES/Turkey/AnatoliaMetals-Tsumoto2011.pdf'),
S('Baju panjang dan tombak prajurit Het di relief Mesir.','Spalinger, 2003: perang Kadesh di Abydos','https://austriaca.at/0xc1aa5572%200x0005a464.pdf'),
S('Perisai berbentuk angka delapan.','Military History Online: pertempuran Kadesh','https://www.militaryhistoryonline.com/ancient/battleofkadesh')]
z=dict(id='het',nama='Prajurit Het',tahun=-1300,tempat='Hattusa, Kerajaan Het (kini Turki), sekitar 1300 SM',sub='Kerajaan Het',
 peta=dict(w='turki',x='Prajurit Kerajaan Het dari masa perang Kadesh, dengan helm Şapinuwa, baju sisik perunggu, dan perisai angka delapan.'),
 lambang='het hittite hatti hattusa bogazkoy sapinuwa ortakoy kadesh anatolia turki turkey bronze helmet helm perunggu scale armour sisik axe kapak spear tombak figure eight shield perisai kulit 1300 1274',
 pembuka='Orang Het menantang Mesir di Kadesh, tetapi hanya satu helm mereka yang tersisa. Dari helm itulah prajurit ini dimulai.',
 bahan=B,urut=['tunik','bot','zirah','sabuk','helm','perisai','tombak'],ikut=dict(tunikdalam='tunik',bahu='zirah',pedang='sabuk',kapak='sabuk'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],bot=[0,-.05,.25,1.05],zirah=[0,.05,.40,1.06],bahu=[0,.05,.40,1.06],sabuk=[0,.05,.30,1.05],pedang=[.20,.05,.20,1],kapak=[-.20,.05,.20,1],helm=[0,.35,.05,1.05],perisai=[.30,.05,.22,1.03],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],tunikdalam=[2.05,99],braies=[.98,99]),dekat=[[4.02,5.02]],ruang=[[0,.45,.12],[3.4,.45,.15],[5.4,.60,.50],[6.4,.62,.68]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/het/armour.json','w'),ensure_ascii=False)
