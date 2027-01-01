# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/palmyra'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik, celana, dan sepatu',0,'Tunik berlengan panjang di atas celana longgar.','Celana dan sepatu tampak pada relief dewa Arsu sekitar tahun 113. Relief utama kami patah di betis.','Kenakan tunik',D),
L('Rambut ikal',1,'Rambut ikal tebal tanpa helm.','Dewa Aglibol dipahat tanpa helm. Ikal rambutnya menutup telinga.','Rapikan rambut',T),
L('Rumbai kulit',2,'Dua tingkat lidah kulit dengan rumbai di ujungnya.','Relief memperlihatkan bingkai dan palang di tiap lidah. Bahannya tidak diketahui.','Pakai rumbai',T),
L('Korslet lempeng',3,'Baris lempeng tegak dengan tali timbul di antaranya.','Louvre menyebutnya korslet khas Palmyra. Zirah aslinya belum pernah ditemukan.','Pakai korslet',T),
L('Pedang',4,'Pedang lurus di kiri dengan pangkal berbentuk bulatan.','Panjangnya sekitar 80 cm menurut perbandingan dengan tubuh pada relief.','Gantungkan pedang',T),
L('Mantel dan kalung',5,'Mantel pendek dengan bros bundar di bahu kanan.','Lipatannya melintang di dada lalu disampirkan ke bahu kiri.','Sampirkan mantel',T),
L('Perisai kecil',6,'Perisai bundar bergaris tengah sekitar 38 cm.','Diambil dari relief dewa Shadrafa bertanggal Mei tahun 55. Bagian belakangnya perkiraan.','Angkat perisai',T),
L('Tombak',7,'Tombak tegak dengan mata berbentuk daun.','Shadrafa memegang tombak seperti ini. Tangan kanan Aglibol hilang, jadi kita tidak tahu isinya.','Pegang tombak',T)]
bongkar=[dict(nama='Rambut utuh',teks='Geser untuk melihat bagian rambutnya.'),
dict(nama='Ikal di puncak',teks='Pemahat Palmyra menggambar ikal seperti rumah siput.',keyakinan=T),
dict(nama='Ikal di sisi',teks='Rambutnya turun sampai rahang dan menutup telinga.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('rambut','Rambut ikal','Di belakang kepala Aglibol ada lingkaran sinar dan bulan sabit. Keduanya tanda dewa, jadi kami hilangkan.',T,'^kabuto_'),
b('lempeng','Lempeng tegak','Logam atau kulit keras? Relief batu tidak bisa menjawabnya. Kami memilih perunggu.',D,'^zirah__lempeng'),
b('tali','Tali timbul','Garis di antara baris mungkin ikatan atau jahitan. Cara mengikatnya tidak terlihat.',T,'^zirah__tali_timbul'),
b('pinggir','Pinggiran bawah','Sebaris manik di atas pola ombak, persis seperti di relief.',T,'^zirah__perunggu_pita'),
b('cincin','Cincin bahu','Dua cincin menahan pelindung bahu supaya tidak terangkat.',T,'^zirah__perunggu$'),
b('bahu','Pelindung bahu dan lis','Lidah lebar dari punggung ke dada, dengan tiga baris lempeng kecil.',T,'^zirah__kulit_'),
b('selempang','Selempang pinggang','Tiga tali sejajar dengan simpul besar di depan.',T,'^zirah__wol_(selempang|rumbai)'),
b('rumbai','Rumbai','Lidah kulit melindungi paha tanpa menghalangi langkah.',T,'^(rumbai|bahu)__'),
b('tunik','Tunik','Lengannya dipahat mengerut rapat dari siku sampai pergelangan.',T,'^tunik'),
b('celana','Celana dan sepatu','Celana adalah gaya Partia di timur, bukan gaya Romawi.',D,'^(celana|sepatu)'),
b('mantel','Mantel wol','Dijepit di bahu kanan supaya lengan kanan bebas.',T,'^mantel__wol'),
b('kalung','Bros dan kalung','Kalung berbatu lonjong dengan sebaris manik di bawahnya.',T,'^mantel__(perunggu|batu)'),
b('pedang','Pedang','Louvre menyebut gagangnya berhias batu mulia. Bentuknya bukan pedang Romawi biasa.',T,'^pedang'),
b('perisai','Perisai kecil','Cukup untuk menangkis pukulan, terlalu kecil untuk menutup badan.',T,'^perisai'),
b('tombak','Tombak','Panjang 212 cm adalah perkiraan.',D,'^tombak')]
tur=dict(t=8,henti=[['lempeng','Apakah ini zirah sungguhan?',[0,-.42,.14],.2,.05,.65,'Mungkin. Pemahatnya menggambar sampai cincin dan simpulnya, tetapi pemakainya adalah dewa.'],['rumbai','Kenapa ada rumbai?',[0,-.80,.18],.3,.05,.75,'Reliefnya memperlihatkan benang bergelombang di ujung tiap lidah. Gunanya tidak pernah ditulis.'],['pedang','Pedang Romawi atau Partia?',[.20,-.68,.12],.9,.05,.75],['perisai','Kenapa perisainya kecil?',[.36,-.48,.30],.8,.05,.8,'Perisai kecil mudah dibawa di pelana unta atau kuda.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='palmyra_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik dan celana Palmyra','','^(tunik|tunikdalam|celana|sepatu)__',1,'Wol, kulit','Tunik berlengan panjang, celana, dan sepatu tertutup.',D,.2,.08),
iv('rambut','pakaian','Rambut ikal Palmyra','','helm',2,'Rambut','Rambut ikal besar sampai rahang.',T,.5,.08),
iv('rumbai','zirah','Rumbai Palmyra','pteruges','^(rumbai|bahu)__',3,'Kulit, wol','Lidah kulit dua tingkat di pinggul dan satu tingkat di lengan.',T,.3,.08),
iv('zirah','zirah','Korslet Palmyra','','^zirah__',4,'Perunggu, kulit, wol','Korslet berbaris lempeng tegak dengan pelindung bahu.',T,.3,.08),
iv('pedang','senjata','Pedang Palmyra','','^pedang__',5,'Besi, perunggu, gading','Pedang lurus dengan pangkal bulatan dan sarung lebar.',T,1.1,.05),
iv('mantel','pakaian','Mantel dan kalung Palmyra','','^mantel__',6,'Wol, perunggu','Mantel pendek dengan bros bundar dan kalung.',T,.2,.08),
iv('perisai','senjata','Perisai kecil Palmyra','','^perisai__',7,'Kulit, kayu, perunggu','Perisai bundar kecil dengan tonjolan di tengah.',T,.8,.05),
iv('tombak','senjata','Tombak Palmyra','','^tombak__',8,'Besi, kayu','Tombak bermata daun.',D,1.2,.02)]
banding=dict(
 semua=dict(isi='Korslet lempeng, mantel, dan celana.',kenapa='Palmyra berada di antara Romawi dan Partia. Pakaiannya mencampur keduanya.',t=8),
 helm=dict(isi='Tanpa helm, hanya rambut ikal.',kenapa='Dewa sering digambar tanpa helm. Prajurit sungguhan mungkin memakainya.',t=2),
 badan=dict(isi='Korslet lempeng tegak sampai pinggul.',kenapa='Lempeng yang berbaris lebih lentur daripada satu cangkang.',t=4),
 perisai=dict(isi='Perisai bundar 38 cm.',kenapa='Perisai sekecil ini cocok untuk penunggang unta atau kuda.',t=7),
 kaki=dict(isi='Celana wol dan sepatu tertutup.',kenapa='Celana nyaman untuk berkuda dan melindungi kaki di gurun.',t=1),
 senjata=dict(isi='Tombak dan pedang lurus.',kenapa='Keduanya ada di relief dewa Palmyra dari abad pertama.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Korslet lempeng, pedang, dan tangan kanan yang hilang.','Louvre: tiga dewa Palmyra','https://archeologie.culture.gouv.fr/palmyre/en/triad-baalshamin'),
S('Tempat penemuan dan campuran pakaian Romawi dan Partia.','University of Washington: seni Palmyra','https://depts.washington.edu/silkroad/museums/ml/mlpalmyra.html'),
S('Rincian rambut, bros, cincin, dan rumbai.','Wikimedia Commons: foto relief Louvre','https://commons.wikimedia.org/wiki/Category:Three_deities_of_Palmyra,_relief_(Louvre)'),
S('Tombak tegak dan perisai bundar kecil.','Livius: relief Shadrafa','https://www.livius.org/pictures/syria/tadmor-palmyra/palmyra-museum-pieces/palmyra-shadrafa/'),
S('Celana dan sepatu pada dewa Arsu.','Museum Virtual Suriah: Arsu dan Azizu','https://virtual-museum-syria.org/damascus/bas-relief-of-arsu-azizo/'),
S('Warna pada patung wajah Palmyra dari masa yang lebih baru.','Heritage, 2022: pigmen patung Palmyra','https://www.mdpi.com/2571-9408/5/2/63')]
z=dict(id='palmyra',nama='Prajurit Palmyra',tahun=50,tempat='Palmyra, Suriah, sekitar tahun 50',sub='Kota gurun',
 peta=dict(w='mesir',x='Prajurit kota dagang Palmyra menurut relief dewa bersenjata, dengan korslet lempeng dan mantel berbros.'),
 lambang='palmyra tadmur tadmor suriah syria aglibol malakbel baalshamin louvre shadrafa lamellar cuirass korslet lempeng pteruges cloak mantel spear tombak sword pedang caravan kafilah unta camel partia parthian romawi roman 50',
 pembuka='Kota Palmyra kaya dari kafilah unta. Di sana, para dewa pun dipahat sebagai prajurit berzirah.',
 bahan=B,urut=['tunik','helm','rumbai','zirah','pedang','mantel','perisai','tombak'],ikut=dict(celana='tunik',sepatu='tunik',tunikdalam='tunik',bahu='rumbai'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],celana=[0,-.10,.30,1.06],sepatu=[0,-.05,.25,1.05],helm=[0,.35,.05,1.05],rumbai=[0,.05,.35,1.06],bahu=[0,.05,.35,1.06],zirah=[0,.05,.40,1.06],pedang=[.25,.05,.15,1],mantel=[0,.15,-.35,1.05],perisai=[.30,.05,.22,1.03],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],braies=[.98,99],tunikdalam=[3.98,99]),dekat=[[1.02,2.02]],ruang=[[0,.45,.12],[6.4,.55,.18],[7.4,.62,.50]],
 rambut=True,langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/palmyra/armour.json','w'),ensure_ascii=False)
