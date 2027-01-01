# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/tang'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana kain',0,'Celana lebar yang dimasukkan ke sepatu bot.','Patungnya memakai rok sampai kaki, jadi celana di bawahnya adalah perkiraan kami.','Pakai celana',K),
L('Sepatu bot hitam',1,'Sepatu bot hitam dengan ujung sedikit terangkat.','Pada patung hanya ujung sepatunya yang terlihat. Warnanya memang hitam.','Pakai sepatu bot',T),
L('Jubah dan lengan lebar',2,'Jubah berkerah bulat dengan lengan luar hijau yang melebar di siku.','Lengan hijau itu keluar dari mulut binatang di bahu. Jubah di bawah zirahnya perkiraan.','Pakai jubah',D),
L('Rok lipit panjang',3,'Rok berlipit dengan lajur biru, krem, merah, dan hijau sampai ke sepatu.','Rok sepanjang ini menyulitkan gerak. Mungkin ini pakaian upacara, bukan pakaian tempur.','Pakai rok',T),
L('Zirah badan',4,'Dua panel dada terpisah, masing-masing dengan tombol emas di tengah.','Panelnya ditahan tali bahu bergesper dan tali tegak di tengah. Bentuk punggungnya perkiraan.','Pakai zirah badan',T),
L('Rok zirah dan sabuk',5,'Dua lembar pelindung paha yang terbelah di depan, dengan sabuk hitam.','Garis merah pada patung kami baca sebagai tali pengikat baris lempeng.','Ikat rok zirah',D),
L('Bahu kepala binatang',6,'Pelindung bahu berbentuk kepala binatang dengan mata dan moncong.','Museum Nasional Tiongkok menyebutnya kepala harimau. Bahannya kami tafsirkan sebagai kulit.','Pasang pelindung bahu',T),
L('Pelindung lengan bawah',7,'Selubung ketat dari siku ke pergelangan, diikat tali merah.','Dari catnya tidak jelas apakah ini zirah atau hanya kain.','Pasang pelindung lengan',D),
L('Pedang hengdao',8,'Pedang lurus bersarung hitam, digantung dengan dua tali di pinggul kiri.','Kitab hukum Tang menyebut hengdao sebagai pedang sabuk prajurit. Patungnya sendiri tidak membawa pedang.','Gantung pedang',K),
L('Helm berkubah emas',9,'Kubah polos di atas pita merah, dengan tirai sampai ke bahu.','Tirainya menutup telinga dan leher, hanya wajah yang terbuka.','Pakai helm',T),
L('Tombak panjang',10,'Tombak 2,5 meter dengan rumbai merah.','Tangan patung mengepal, tetapi senjatanya sudah hilang. Tombak adalah tafsiran kami.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tirai leher',teks='Satu lembar krem bersulur yang terbuka di wajah. Kain atau kulit, belum pasti.',keyakinan=D),
dict(nama='Tepi dahi',teks='Tepi depan turun menjadi ujung runcing di antara kedua mata.',keyakinan=T),
dict(nama='Kubah',teks='Kubah polos yang tinggi. Warnanya seperti logam, bahannya tafsiran.',keyakinan=D),
dict(nama='Pita merah',teks='Pita merah bergambar sisik, dengan bilah tegak di tengah depan.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Ganjalan kain supaya helm tidak menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('kubah','Kubah helm','Bagian atas helm polos tanpa hiasan. Pada patung warnanya pucat keemasan.',D,'^kabuto_kubah'),
b('pita','Pita helm','Garis gelapnya seperti sisik. Mungkin menggambarkan lempeng, mungkin hanya motif.',T,'^kabuto_(pita|dahi)'),
b('tirai','Tirai leher','Jatuh dari bawah pita sampai ke bahu dan membingkai wajah.',T,'^kabuto_tirai'),
b('lapisan','Lapisan dalam helm','Tidak terlihat pada patung, tetapi helm keras perlu ganjalan.',K,'^kabuto_dalam'),
b('kerah','Kerah','Kerah tegak berhias menutup pangkal leher di atas zirah badan.',D,'^kerah'),
b('panel','Panel dada','Medan hijau dengan pinggir merah dan emas. Panel seperti ini sering disebut mingguang, tetapi arti nama itu masih diperdebatkan.',T,'^zirah__(panel|emas)'),
b('punggung','Pelat punggung','Kami tidak menemukan foto punggung patungnya, jadi bagian ini perkiraan.',K,'^zirah__kulit_emas'),
b('tali','Tali zirah','Tali tegak dari kerah bertemu tali melintang di bawah dada. Simpulnya tafsiran kami.',D,'^zirah__(tali_zirah|tali_kulit)'),
b('perut','Penutup perut','Kulit pucat bermotif bunga. Di tepinya patung memperlihatkan sisik kecil.',D,'^zirah__(kulit_perut|bunga)'),
b('badan','Badan zirah','Kulit merah tua dengan pinggir krem di leher dan lubang lengan.',D,'^zirah__(kulit_merah|pinggir)'),
b('bahu','Kepala binatang','Mata bulat, moncong, dan taring. Lengan hijau keluar dari mulutnya.',T,'^bahu'),
b('lengan','Lengan luar','Lengan pendek yang melebar dengan tepi emas.',T,'^lenganluar'),
b('lenganbawah','Pelindung lengan bawah','Hijau di atas dan krem berbunga di bawah, dipisah pita emas.',D,'^kolluk'),
b('sabuk','Sabuk hitam','Sabuk kulit hitam dengan keping emas.',T,'^sabuk'),
b('rokzirah','Rok zirah','Pinggirnya merah berbunga krem. Bagian dalamnya kami gambar sebagai baris lempeng.',D,'^rok__(kulit_rok|pinggir|pinggir_emas|kain_merah)'),
b('rumbai','Rumbai lipit','Lipatan pendek di bawah rok zirah.',T,'^rok__rumbai'),
b('rok','Rok lipit','Tiap lipatan berganti warna, dengan kelim hijau di bawah.',T,'^rokkain'),
b('pedang','Hengdao','Bentuknya mengikuti pedang lurus bergagang cincin dari zaman yang berdekatan.',K,'^hengdao'),
b('tombak','Tombak','Panjangnya perkiraan. Kitab Tang Liudian mencatat tombak kayu panjang untuk pasukan jalan kaki.',D,'^tombak'),
b('jubah','Jubah','Yang terlihat hanya lengan dan kerahnya.',K,'^jubah'),
b('bot','Sepatu bot','Ujungnya sedikit terangkat.',T,'^sepatu'),
b('celana','Celana','Tertutup rok lipit.',K,'^celana')]
tur=dict(t=11,henti=[['panel','Kenapa ada dua tombol emas di dadanya?',[.09,-.33,.14],.25,.05,.55],['bahu','Binatang apa di bahunya?',[.23,-.26,.02],.95,.08,.50],['rokzirah','Apakah ini lempeng besi?',[0,-.80,.16],.3,.05,.65,'Patungnya hanya memperlihatkan garis merah dengan garis pendek hitam. Kami membacanya sebagai tali di antara baris lempeng.'],['rok','Bisakah ia berlari dengan rok ini?',[0,-1.25,.16],-.3,.05,.75,'Sulit. Rok sampai kaki lebih cocok untuk upacara, dan patung ini memang dibuat untuk makam.'],['tombak','Ke mana senjata aslinya?',[-.352,-.47,.205],-.5,.05,.55]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='tang_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana Tang','袴','^celana__',1,'Kain','Celana lebar di bawah rok.',K,.3,.05),
iv('bot','pakaian','Sepatu bot Tang','靴','^sepatu__',2,'Kulit','Sepatu bot hitam berujung terangkat.',T,.5,.1),
iv('jubah','pakaian','Jubah Tang','袍','^(jubah(dalam|bawah)?|lenganluar)__',3,'Kain','Jubah dengan lengan luar hijau yang melebar.',D,.4,.08),
iv('rok','pakaian','Rok lipit berlajur','裙','^rokkain__',4,'Kain','Rok lipit empat warna sampai ke kaki.',T,.3,.05),
iv('zirah','zirah','Zirah panel dada Tang','甲','^(zirah|kerah)__',5,'Kulit berlapis cat dan emas','Zirah badan dengan dua panel dada bertombol emas.',T,.3,.08),
iv('rokzirah','zirah','Rok zirah Tang','','^(rok|sabuk)__',6,'Lempeng dan kulit','Dua lembar pelindung paha dengan sabuk hitam.',D,.3,.05),
iv('bahu','zirah','Pelindung bahu kepala harimau','','^bahu__',7,'Kulit dibentuk dan dicat','Sepasang pelindung bahu berbentuk kepala binatang.',T,.7,.1),
iv('lengan','zirah','Pelindung lengan Tang','','^kolluk__',8,'Kulit atau kain tebal','Selubung lengan bawah dengan tali merah.',D,.8,.05),
iv('hengdao','senjata','Hengdao','橫刀','^hengdao__',9,'Baja, kayu berlak, perak','Pedang lurus bergagang cincin.',K,1.0,.1),
iv('helm','helm','Helm tirai Tang','兜鍪','helm',10,'Logam dan kulit','Helm berkubah emas dengan tirai panjang.',T,.45,.05),
iv('tombak','senjata','Tombak Tang','槍','^tombak__',11,'Baja, kayu','Tombak panjang dengan rumbai merah.',D,.4,.05)]
banding=dict(
 semua=dict(isi='Perwira seperti pada patung makam Jenderal Zheng Rentai.',kenapa='Patung ini masih menyimpan warnanya, jadi kita tahu rupa zirahnya, bukan bahannya.',t=11),
 helm=dict(isi='Helm berkubah polos dengan tirai panjang.',kenapa='Tirainya melindungi telinga dan leher tanpa menutup wajah.',t=10),
 badan=dict(isi='Dua panel dada terpisah dengan tali silang.',kenapa='Tali menahan panel di tempatnya dan membagi berat ke bahu.',t=5),
 perisai=dict(isi='Tidak ada perisai pada patungnya.',kenapa='Aturan Tang mencatat enam jenis perisai, tetapi patung ini tidak membawanya.',t=11),
 kaki=dict(isi='Rok zirah sampai lutut dan rok lipit sampai kaki.',kenapa='Rok panjang cocok untuk berdiri dalam upacara.',t=6),
 senjata=dict(isi='Tombak panjang dan pedang lurus.',kenapa='Kepalan tangan patung menunjukkan ia dulu memegang sesuatu.',t=11))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Bentuk dan warna zirah, kepala harimau di bahu, sepatu hitam, dan riwayat Zheng Rentai.','National Museum of China: patung prajurit berwarna','https://www.chnmuseum.cn/zp/zpml/kgfjp/202111/t20211116_252171.shtml'),
S('Patung setinggi 69 cm dengan warna dan emas.','Shaanxi History Museum: patung prajurit','https://www.sxhm.com/collections/detail/7853.html'),
S('Patung 72 cm dengan tangan mengepal.','Fondation Berger: Shaanxi History Museum','https://www.bergerfoundation.ch/highlights/Shaanxi_Museum'),
S('Foto patung dari makam Zheng Rentai.','Wikimedia Commons','https://commons.wikimedia.org/wiki/File:%E5%94%90%E9%83%91%E4%BB%81%E6%B3%B0%E5%A2%93_(51357286726).jpg'),
S('Arti kata mingguang masih diperdebatkan.','Xia Chaolun dan Zhang Jianguang, 2020','https://www.aisixiang.com/data/123674.html'),
S('Pendapat lain tentang zirah shanwen dan mingguang.','Gong Jian, The Paper','https://www.thepaper.cn/newsDetail_forward_1648730'),
S('Tiga belas jenis zirah, hengdao, tombak, dan perisai pada zaman Tang.','Tang Liudian, jilid 16','https://zh.wikisource.org/wiki/%E5%94%90%E5%85%AD%E5%85%B8/%E5%8D%B716'),
S('Pasukan berkuda berzirah hitam Li Shimin.','Zizhi Tongjian, jilid 188','https://zh.wikisource.org/wiki/%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7188'),
S('Bencana pasukan Zheng Rentai di gurun tahun 662.','Zizhi Tongjian, jilid 200','https://zh.wikisource.org/wiki/%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7200'),
S('Zirah mingguang dari Baekje untuk kaisar Tang.','Samguk Sagi, jilid 27','https://zh.wikisource.org/wiki/%E4%B8%89%E5%9C%8B%E5%8F%B2%E8%A8%98/%E5%8D%B727'),
S('Zirah lain pada lukisan makam Putri Changle, 643.','Xi’an Academy of Fine Arts','https://shilun.xafa.edu.cn/info/1036/3438.htm'),
S('Patung pembanding dengan kepala binatang di bahu.','Princeton University Art Museum','https://artmuseum.princeton.edu/art/collections/objects/33588'),
S('Pedang lurus bergagang cincin dengan dua gantungan, tahun 569.','The Paper: pedang Li Xian','https://www.thepaper.cn/newsDetail_forward_1712201')]
z=dict(id='tang',nama='Perwira Tang',tahun=664,tempat='Zhaoling, Shaanxi, Tiongkok, 664',sub='Dinasti Tang',
 peta=dict(w='cina',x='Perwira Tang dengan dua panel dada bertombol emas, bahu kepala binatang, dan helm bertirai.'),
 lambang='tang china tiongkok cina zheng rentai 郑仁泰 鄭仁泰 zhaoling shaanxi mingguang 明光 perwira officer hengdao 橫刀 tombak spear helm tirai panel dada emas gold harimau tiger bahu rok lipit taizong li shimin',
 pembuka='Zirah ini disalin dari patung tanah liat di makam seorang jenderal. Setelah 1.300 tahun, cat dan emasnya masih menempel.',
 bahan=B,urut=['celana','sepatu','jubah','rokkain','zirah','rok','bahu','kolluk','hengdao','helm','tombak'],ikut=dict(jubahdalam='jubah',jubahbawah='jubah',lenganluar='jubah',kerah='zirah',sabuk='rok'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],sepatu=[0,-.05,.25,1.05],jubah=[0,.45,.05,1.1],jubahdalam=[0,.45,.05,1.1],jubahbawah=[0,.45,.05,1.1],lenganluar=[0,.45,.05,1.1],rokkain=[0,-.05,.35,1.06],zirah=[0,.05,.35,1.05],kerah=[0,.05,.35,1.05],rok=[0,0,.32,1.05],sabuk=[0,0,.32,1.05],bahu=[0,.35,.05,1.08],kolluk=[0,-.05,.25,1.04],hengdao=[.25,0,.12,1.02],helm=[0,.46,.05,1.05],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[3.05,99],jubahdalam=[5.05,99],jubahbawah=[4.05,99],braies=[.98,99]),dekat=[[9.02,10.02]],ruang=[[0,.45,.12],[9.4,.50,.22],[10.2,.62,.30]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/tang/armour.json','w'),ensure_ascii=False)
