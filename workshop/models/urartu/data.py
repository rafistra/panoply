# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/urartu'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik wol',0,'Tunik selutut berlengan pendek dengan kelim berumbai.','Lempeng perunggu Urartu memperlihatkan tunik selutut mirip pakaian Asyur. Warnanya perkiraan.','Pakai tunik',K),
L('Bot pendek',1,'Bot kulit pendek dengan tali di pergelangan.','Tidak ada sepatu prajurit Urartu yang tersisa, jadi bentuk dan warnanya perkiraan.','Ikat sepatu bot',K),
L('Zirah lempeng perunggu',2,'Ratusan lempeng perunggu dengan hiasan tujuh titik.','Ukuran dan hiasannya mengikuti zirah dari Karmir-Blur yang memuat nama Raja Argishti.','Pakai zirah',T),
L('Sabuk dan pedang',3,'Sabuk perunggu lebar bergambar dan pedang besi panjang.','Sabuk perunggu sering ditemukan di makam Urartu. Lebarnya 12 cm dan ikut melindungi perut.','Kenakan sabuk',T),
L('Helm runcing',4,'Helm perunggu setinggi 31 cm dengan lambang di dahi.','Lambangnya diduga petir dewa Teisheba. Bentuknya mengikuti helm dari Karmir-Blur.','Pakai helm',T),
L('Perisai bertopi',5,'Perisai perunggu bergaris tengah 72 cm dengan kerucut di tengah.','Bentuknya seperti topi berpinggiran. Ada tiga pegangan di dalamnya.','Angkat perisai',T),
L('Tombak',6,'Tombak tusuk bermata daun dari besi.','Mata tombaknya ditemukan, tetapi panjang gagangnya perkiraan.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini.'),
dict(nama='Lambang dahi',teks='Garis timbul bercabang yang diduga lambang petir.',keyakinan=T),
dict(nama='Empat garis tepi',teks='Garis timbul yang mengelilingi tepi bawah.',keyakinan=T),
dict(nama='Mangkuk runcing',teks='Lembar perunggu setebal kira-kira 1 mm.',keyakinan=T),
dict(nama='Topi dalam',teks='Wol tebal supaya helm tidak menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('lambang','Lambang dahi','Piotrovsky menafsirkannya sebagai petir Teisheba, dewa badai Urartu.',D,'^kabuto_lambang'),
b('mangkuk','Helm runcing','Sekitar dua puluh helm seperti ini ditemukan di Karmir-Blur, Armenia.',T,'^kabuto_(mangkuk|garis|dalam)'),
b('badan','Zirah lempeng','Panjang tiap lempeng 5,2 cm. Lempeng diikat satu sama lain, bukan dijahit ke kain.',T,'^zirah__sisik'),
b('lengan','Lengan zirah','Potongan zirah utuhnya tidak tercatat. Lengan pendek ini mengikuti zirah Asyur.',K,'^bahu'),
b('tepi','Kelim kulit','Tepinya tidak tersisa. Kelim ini perkiraan kami.',K,'^zirah__(kulit|kain)'),
b('tunik','Tunik','Sisa kain wol menempel di bawah zirah yang ditemukan.',D,'^tunik(dalam)?__'),
b('sabuk','Sabuk perunggu','Gambar singa dan banteng seperti ini umum pada sabuk Urartu.',T,'^sabuk'),
b('pedang','Pedang','Panjangnya 90 cm, mengikuti pedang dari makam di Erebuni.',D,'^pedang'),
b('bot','Bot','Bentuk sepatu prajurit Urartu belum diketahui pasti.',K,'^bot'),
b('perisai','Perisai','Kerucut di tengah memberi ruang bagi tangan dan membelokkan senjata lawan.',T,'^perisai'),
b('tombak','Tombak','Senjata utama untuk barisan berjalan kaki.',D,'^tombak')]
tur=dict(t=7,henti=[['lambang','Gambar apa di dahinya?',[0,.14,.12],.25,.03,.55],['badan','Dari mana ukuran lempengnya?',[0,-.34,.13],.2,.05,.50,'Dari zirah perunggu yang ditemukan tahun 1952 di Karmir-Blur. Kancingnya bertuliskan nama Raja Argishti.'],['sabuk','Kenapa sabuknya selebar ini?',[0,-.56,.14],.15,.05,.50,'Lembar perunggu selebar 12 cm menutup perut, bagian yang paling mudah terluka.'],['perisai','Kenapa bentuknya seperti topi?',[.32,-.60,.30],1.0,.05,1.0],['pedang','Seberapa panjang pedangnya?',[.20,-.80,-.05],1.5,.05,.9]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='urartu_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik Urartu','','^tunik(dalam)?__',1,'Wol','Tunik selutut dengan lis merah dan rumbai.',K,.4,.08),
iv('bot','pakaian','Bot Urartu','','^bot__',2,'Kulit','Bot pendek bertali.',K,.5,.1),
iv('zirah','zirah','Zirah perunggu Urartu','','^(zirah|bahu)__',3,'Perunggu, kulit','Baju lempeng perunggu dengan hiasan tujuh titik.',T,.3,.08),
iv('sabuk','zirah','Sabuk perunggu Urartu','','^sabuk__',4,'Perunggu, kulit','Lembar perunggu lebar bergambar singa dan banteng.',T,.2,.08),
iv('pedang','senjata','Pedang Urartu','','^pedang__',4,'Besi, kulit, perunggu','Pedang besi lurus sepanjang 90 cm.',D,1.2,.1),
iv('helm','helm','Helm runcing Urartu','','helm',5,'Perunggu','Helm perunggu dengan lambang petir di dahi.',T,.35,.05),
iv('perisai','senjata','Perisai Urartu','','^perisai__',6,'Perunggu','Perisai berpinggiran dengan kerucut di tengah.',T,.45,.08),
iv('tombak','senjata','Tombak Urartu','','^tombak__',7,'Besi, kayu','Tombak tusuk bermata daun.',D,1.2,.02)]
banding=dict(
 semua=dict(isi='Perunggu dari kepala sampai pinggul.',kenapa='Gudang Karmir-Blur menyimpan helm, perisai, dan zirah perunggu dari dua raja Urartu.',t=7),
 helm=dict(isi='Helm perunggu runcing setinggi 31 cm.',kenapa='Bentuknya dekat dengan helm Asyur, lawan utamanya.',t=5),
 badan=dict(isi='Lempeng perunggu 5,2 cm yang saling diikat.',kenapa='Zirah seperti ini mungkin hanya dipakai pasukan pilihan.',t=3),
 perisai=dict(isi='Perisai perunggu 72 cm berbentuk topi.',kenapa='Pinggiran dan kerucutnya membuat lembar perunggu lebih kaku.',t=6),
 kaki=dict(isi='Bot kulit pendek tanpa pelindung kaki.',kenapa='Kami tidak menemukan bukti pelindung kaki Urartu dari masa ini.',t=2),
 senjata=dict(isi='Tombak dan pedang besi panjang.',kenapa='Pedang besi sepanjang 90 cm ditemukan di sebuah makam dekat Erebuni.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Ukuran helm, lempeng zirah, dan perisai dari Karmir-Blur.','Esayan: perisai, helm, dan zirah Armenia kuno','https://arar.sci.am/Content/170416/file_0.pdf'),
S('Helm bergambar dipakai untuk upacara.','Poghosyan, 2024','http://jaha.org.ro/index.php/JAHA/article/download/1028/613/3489'),
S('Cerita penggalian Karmir-Blur dan isi gudangnya.','Piotrovsky: kerajaan Urartu','https://history.wikireading.ru/118325'),
S('Helm perunggu sejenis seberat 700 gram.','British Museum: helm perunggu','https://artsandculture.google.com/asset/bronze-helmet/ewHUTANrzI5Alw'),
S('Pakaian orang Urartu pada lempeng perunggu.','Penn Museum: perunggu Giyimli','https://www.penn.museum/sites/expedition/the-urartian-bronze-hoard-from-giyimli/'),
S('Ringkasan perisai, sabuk, dan tabung panah Urartu.','Wikipedia: seni Urartu','https://ru.wikipedia.org/wiki/%D0%98%D1%81%D0%BA%D1%83%D1%81%D1%81%D1%82%D0%B2%D0%BE_%D0%A3%D1%80%D0%B0%D1%80%D1%82%D1%83')]
z=dict(id='urartu',nama='Prajurit Urartu',tahun=-750,tempat='Dataran tinggi Armenia, Urartu (kini Turki dan Armenia), sekitar 750 SM',sub='Urartu',
 peta=dict(w='turki',x='Prajurit pilihan kerajaan pegunungan Urartu, saingan Asyur, dengan helm, zirah, dan perisai dari perunggu.'),
 lambang='urartu urartian van tushpa karmir-blur erebuni argishti sarduri teisheba armenia turki turkey bronze perunggu pointed helmet helm runcing scale armour sisik lempeng belt sabuk shield perisai spear tombak 750',
 pembuka='Di dataran tinggi sekitar Danau Van, para pandai logam Urartu membungkus prajurit pilihan dengan perunggu dari kepala sampai pinggul.',
 bahan=B,urut=['tunik','bot','zirah','sabuk','helm','perisai','tombak'],ikut=dict(tunikdalam='tunik',bahu='zirah',pedang='sabuk'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],bot=[0,-.05,.25,1.05],zirah=[0,.40,.10,1.06],bahu=[0,.40,.10,1.06],sabuk=[0,.05,.30,1.05],pedang=[.22,0,.10,1.03],helm=[0,.46,.05,1.05],perisai=[.30,.05,.22,1.03],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],tunikdalam=[2.05,99],braies=[.98,99]),dekat=[[4.02,5.02]],ruang=[[0,.45,.12],[3.4,.50,.20],[4.4,.55,.35],[5.4,.56,.55],[6.4,.56,.62]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/urartu/armour.json','w'),ensure_ascii=False)
