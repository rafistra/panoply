# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/mitanni'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik wol panjang',0,'Tunik wol berlengan panjang dengan lis merah dan biru.','Di kereta Thutmose IV, seorang lelaki Asia memakai baju berlengan panjang di bawah zirahnya.','Pakai tunik',D),
L('Sepatu kulit',1,'Sepatu kulit rendah tanpa hiasan.','Tidak ada sepatu prajurit Mitanni yang kita kenal. Bentuk ini perkiraan kami.','Pakai sepatu',K),
L('Baju sisik perunggu',2,'Baju sisik perunggu sampai lutut dengan lengan pendek.','Tablet dari Nuzi mencatat 679 sampai 1.138 sisik untuk satu baju. Ukuran sisik di sini mengikuti temuan di sana.','Pakai zirah',D),
L('Kerah dan sabuk',3,'Kerah perunggu yang melebar ke atas dan sabuk kulit.','Kerah seperti ini tampak di atas salah satu baju sisik di makam Kenamun, pejabat Mesir.','Pasang kerah',D),
L('Helm bersisik',4,'Topi kulit berlapis sisik perunggu kecil.','Tablet Nuzi menyebut helm dari 190 sampai 200 sisik. Bentuk runcingnya perkiraan.','Pakai helm',D),
L('Pedang pendek',5,'Pedang perunggu pendek dalam sarung kulit.','Tablet Nuzi mencatat pedang untuk awak kereta, tetapi tidak ada ukurannya. Panjang 50 cm ini perkiraan.','Sandang pedang',K),
L('Busur dan tabung panah',6,'Busur komposit 115 cm dan tabung untuk 30 anak panah.','Busur adalah senjata utama di atas kereta. Satu tablet Nuzi mencatat tabung berisi 30 anak panah.','Pegang busur',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Puncak perunggu',teks='Tombol kecil yang menutup ujung baris sisik.',keyakinan=K),
dict(nama='Sisik perunggu',teks='Baris sisik kecil seukuran sisik lengan, 5 kali 3 cm.',keyakinan=D),
dict(nama='Topi kulit',teks='Alas tempat sisik dijahit, dengan tali dagu.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('helm','Helm bersisik','Helm bersisik dua sampai tiga kali lebih berat daripada helm selembar perunggu.',T,'^kabuto_'),
b('sisik','Sisik badan','Panjangnya 10,8 cm dan lebarnya 4,3 cm, dengan rusuk timbul di tengah.',T,'^zirah__sisik'),
b('lengan','Lengan bersisik','Sisik kecil membuat lengan tetap mudah digerakkan. Tablet Nuzi memisahkan sisik badan dan sisik lengan.',T,'^bahu__sisik'),
b('kerah','Kerah perunggu','Apakah aslinya perunggu atau kulit masih diperdebatkan.',D,'^kerah'),
b('alas','Alas kulit','Sisik diikat menjadi baris, lalu dijahit ke alas kulit atau wol. Alasnya sendiri tidak tersisa.',D,'^(zirah|bahu)__kulit_alas'),
b('tepi','Lis merah dan biru','Warna ini dicatat pada lukisan baju sisik di makam Kenamun.',T,'^(zirah|bahu)__(kulit_merah|wol_biru)'),
b('tunik','Tunik','Wol menahan gesekan tali dan kulit. Warnanya perkiraan.',D,'^tunik(dalam)?__'),
b('sepatu','Sepatu','Sepatu prajurit Mitanni belum pernah ditemukan.',K,'^sepatu'),
b('sabuk','Sabuk','Gambar di kereta Thutmose IV memperlihatkan sabuk di atas baju sisik.',T,'^sabuk'),
b('pedang','Pedang','Gagang berpinggiran dengan isian kayu dan tulang, seperti belati dari masa itu.',K,'^pedang'),
b('tabung','Tabung panah','Tabung panjang yang meruncing tampak di lukisan makam Kenamun.',D,'^tabung'),
b('busur','Busur komposit','Satu busur di tablet Nuzi bahkan berhias perunggu pada lengannya.',D,'^busur'),
b('panah','Anak panah','Matanya dari perunggu atau tembaga, seperti yang tercatat di Nuzi.',T,'^panah')]
tur=dict(t=7,henti=[['helm','Berapa sisik di helm ini?',[0,.12,.12],.4,.1,.55,'Di sini sekitar 190 keping, sesuai angka pada tablet tanah liat dari Nuzi.'],['sisik','Dari mana ukuran sisiknya?',[0,-.40,.15],.2,.05,.6,'Dari sisik perunggu yang ditemukan di rumah seorang pangeran di Nuzi, Irak utara.'],['kerah','Kenapa ada kerah setinggi ini?',[0,-.13,.09],.3,.08,.45,'Pemanah tidak memegang perisai. Kerah ikut melindungi lehernya.'],['tabung','Apa isi tabungnya?',[-.24,-.65,-.05],-1.2,.05,.9],['busur','Kenapa busurnya bersudut?',[.34,-.50,.26],.6,.05,1.3,'Kayu, tanduk, dan urat direkatkan. Bentuk segitiganya muncul setelah talinya dipasang.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='mitanni_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik Mitanni','','^tunik(dalam)?__',1,'Wol','Tunik panjang berlengan dengan lis merah dan biru.',D,.3,.08),
iv('sepatu','pakaian','Sepatu Mitanni','','^sepatu__',2,'Kulit','Sepatu kulit rendah.',K,.5,.25),
iv('zirah','zirah','Baju sisik Mitanni','sariam','^(zirah|bahu)__',3,'Perunggu, kulit','Baju sisik sampai lutut dengan lengan pendek.',D,.3,.08),
iv('kerah','zirah','Kerah Mitanni','','^kerah__',4,'Perunggu, kulit','Kerah tegak yang melebar ke atas.',D,.4,.1),
iv('helm','helm','Helm bersisik Mitanni','gurpisu','helm',5,'Perunggu, kulit','Topi kulit berlapis sekitar 190 sisik perunggu.',D,.5,.08),
iv('pedang','senjata','Pedang pendek Mitanni','','^pedang__',6,'Perunggu, kulit, kayu','Pedang perunggu dalam sarung kulit.',K,.9,.05),
iv('tabung','senjata','Tabung panah Mitanni','','^tabung__',7,'Kulit','Tabung panjang yang meruncing ke bawah.',D,-.9,.08),
iv('busur','senjata','Busur komposit Mitanni','','^busur__',7,'Kayu, tanduk, urat','Busur bersudut sepanjang 115 cm.',D,1.45,.03)]
banding=dict(
 semua=dict(isi='Sisik perunggu dari leher sampai lutut.',kenapa='Pemanah kereta memakai dua tangan untuk busur, jadi zirahnya menggantikan perisai.',t=7),
 helm=dict(isi='Topi kulit berlapis sisik perunggu.',kenapa='Sisik lebih berat daripada selembar perunggu, tetapi kepingnya mudah dibuat dan diganti.',t=5),
 badan=dict(isi='Sisik perunggu 10,8 cm di atas kulit.',kenapa='Berat baju seperti ini diperkirakan 16 sampai 26 kg.',t=3),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Kami tidak menemukan gambar pasti prajurit Mitanni berperisai.',t=7),
 kaki=dict(isi='Baju sisik sampai lutut dan sepatu kulit.',kenapa='Di atas kereta, kakinya jarang terkena serangan.',t=3),
 senjata=dict(isi='Busur komposit, 30 anak panah, dan pedang pendek.',kenapa='Perlengkapan awak kereta ini tercatat pada tablet tanah liat dari Nuzi.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Jumlah dan ukuran sisik dari Nuzi, serta gambar zirah di Mesir.','Hulit, 2002: zirah sisik Zaman Perunggu Akhir','https://etheses.durham.ac.uk/id/eprint/1006/1/1006.pdf'),
S('Zirah bersisik dipakai awak kereta.','De Backer, 2011: zirah bersisik','https://ddd.uab.cat/pub/historiae/historiae_a2011n8/historiae_a2011n8p1.pdf'),
S('Zirah yang tercatat pada tablet tanah liat.','Book and Sword: zirah dalam naskah','https://www.bookandsword.com/armour-in-texts/'),
S('Cara kerja busur komposit bersudut.','Griffith Institute: busur komposit','https://www.griffith.ox.ac.uk/gri/9bow.html'),
S('Tablet Nuzi tentang zirah yang hilang dan jatah prajurit.','Maidman, 2010: naskah Nuzi','https://www.sbl-site.org/wp-content/uploads/2024/11/Maidman_Nuzi.pdf')]
z=dict(id='mitanni',nama='Prajurit kereta Mitanni',tahun=-1400,tempat='Suriah utara, Mitanni, sekitar 1400 SM',sub='Mitanni',
 peta=dict(w='mesir',x='Pemanah kereta dari kerajaan Mitanni, dengan baju sisik perunggu sampai lutut dan busur komposit.'),
 lambang='mitanni hurri hurrian nuzi hanigalbat maryannu chariot kereta perang archer pemanah bronze scale armour sisik perunggu sariam gurpisu composite bow busur komposit syria suriah irak tushratta kikkuli 1400',
 pembuka='Tidak ada zirah Mitanni yang utuh. Prajurit ini disusun dari sisik perunggu, catatan gudang, dan lukisan Mesir.',
 bahan=B,urut=['tunik','sepatu','zirah','kerah','helm','pedang','busur'],ikut=dict(tunikdalam='tunik',bahu='zirah',sabuk='kerah',tabung='busur',panah='busur'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],sepatu=[0,-.05,.25,1.05],zirah=[0,.05,.40,1.06],bahu=[0,.05,.40,1.06],kerah=[0,.25,.05,1.05],sabuk=[0,.05,.30,1.05],helm=[0,.35,.05,1.05],pedang=[.25,.05,.15,1],tabung=[-.25,.05,.10,1],panah=[-.10,.05,.30,1],busur=[.30,.05,.20,1]),
 sembunyi=dict(tubuh=[.98,99],tunikdalam=[2.05,99],braies=[.98,99]),dekat=[[4.02,5.02]],ruang=[[0,.45,.12],[3.4,.45,.15],[5.4,.50,.30],[6.4,.60,.60]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/mitanni/armour.json','w'),ensure_ascii=False)
