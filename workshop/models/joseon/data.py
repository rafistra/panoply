# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/joseon'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana putih',0,'Celana kain lebar yang diikat di pergelangan kaki.','Celana seperti ini ditemukan di makam seorang perwira yang meninggal tahun 1524. Potongannya kami simpulkan.','Pakai celana',D),
L('Sepatu bot hitam',1,'Sepatu bot kulit hitam bersol datar dengan ujung sedikit terangkat.','Di parit Dongnae yang ditemukan justru sandal jerami. Sepatu bot untuk seorang perwira adalah perkiraan kami.','Pakai sepatu bot',K),
L('Cheollik',2,'Jubah satu potong berkerah silang dengan rok berlipit.','Pejabat militer memakainya karena roknya lebar dan mudah dipakai bergerak. Warna dan panjangnya di sini perkiraan.','Pakai cheollik',D),
L('Zirah lempeng besi',3,'Rompi dari 9 baris lempeng besi kecil berlak hitam, dibuka di sisi kanan.','Puncak tiap lempeng bulat dan bawahnya lurus. Lempengnya diikat tali kulit rusa, jadi zirahnya bisa menekuk.','Pakai zirah',T),
L('Pelindung bahu',4,'Enam baris lempeng yang lebih pendek untuk tiap bahu.','Pelindung bahu diikat langsung ke rompi dengan tali kulit, tanpa gesper.','Pasang pelindung bahu',T),
L('Sabuk anyam',5,'Sabuk lebar dari benang yang dianyam, diikat di luar zirah.','Sabuk menahan sebagian berat zirah di pinggang. Sabuk anyam ada di makam perwira yang sama, warnanya perkiraan.','Ikat sabuk',D),
L('Pedang hwando',6,'Pedang melengkung dalam sarung hitam, digantung dengan dua tali di pinggul kiri.','Enam belas hwando ditemukan di parit. Ukuran di sini perkiraan di antara ukuran yang dilaporkan.','Gantung pedang',D),
L('Tabung panah',7,'Tabung kulit hitam dengan dua belas anak panah di pinggul kanan.','Di parit ada 116 mata panah. Tabungnya sendiri tidak kami temukan dalam laporan, jadi bentuknya perkiraan.','Gantung tabung panah',K),
L('Helm cheomju',8,'Helm besi dari empat pelat, dengan tepi lebar dan pelindung leher dari lempeng.','Kata cheomju berarti helm bertepi. Bentuk mangkuknya mengikuti helm milik Ryu Seong-ryong, seorang menteri pada masa perang ini.','Pakai helm',D),
L('Busur tanduk dan cincin jempol',9,'Busur pendek dari tanduk, bambu, dan urat, dengan cincin untuk menarik tali.','Cincin jempol pemanah ditemukan di parit. Ukuran busurnya kami ambil dari busur yang lebih muda.','Pegang busur',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Rumbai',teks='Rambut kuda yang dicelup merah tua. Helm milik Ryu mungkin juga berumbai.',keyakinan=D),
dict(nama='Kenop',teks='Dudukan berkelopak dengan kenop berbentuk permata di puncak.',keyakinan=D),
dict(nama='Tali dagu',teks='Diikat di bawah dagu supaya helm tidak bergeser.',keyakinan=K),
dict(nama='Pelindung leher',teks='Tiga baris lempeng untuk telinga dan tengkuk. Pada helm milik Ryu tidak ada bekas bagian ini.',keyakinan=K),
dict(nama='Tepi lebar',teks='Tepi yang melingkari mangkuk, lebih lebar di depan. Ukurannya perkiraan.',keyakinan=D),
dict(nama='Bilah penyambung',teks='Empat bilah besi dipaku di atas sambungan pelat.',keyakinan=D),
dict(nama='Empat pelat',teks='Empat pelat besi yang melebar ke bawah. Tinggi mangkuk helm milik Ryu 24 cm.',keyakinan=T),
dict(nama='Lapisan kapas',teks='Ganjalan supaya besinya tidak menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('kenop','Kenop dan rumbai','Kenop berbentuk permata dengan rumbai merah tua. Kami tidak memasang trisula di puncaknya, karena buktinya dari 1592 tidak kami temukan.',D,'^kabuto_(kenop|rumbai)'),
b('leher','Pelindung leher','Dibuat dari lempeng kecil seperti pelindung bahunya. Bagian ini perkiraan.',K,'^kabuto_leher'),
b('tepi','Tepi helm','Tepi inilah yang membedakan cheomju dari helm tanpa tepi yang disebut wonju.',D,'^kabuto_tepi'),
b('mangkuk','Mangkuk helm','Empat pelat besi disambung dengan empat bilah berpaku.',T,'^kabuto_(mangkuk|bilah)'),
b('talidagu','Tali dagu','Tali dari kedua sisi bertemu di bawah dagu.',K,'^kabuto_tali'),
b('kapas','Lapisan kapas','Tidak ada yang tersisa, tetapi helm besi perlu ganjalan.',K,'^kabuto_dalam'),
b('bahu','Pelindung bahu','Lempengnya lebih pendek daripada lempeng badan. Pembagian ini kami simpulkan dari ukuran lempeng yang ditemukan.',D,'^bahu'),
b('ikatan','Ikatan di sisi kanan','Rompi ini dibuka di kanan dan diikat di empat tempat.',T,'^zirah__tali_rusa'),
b('tepikulit','Tepi kulit','Tepi leher dan lubang lengan dibungkus kulit, meniru zirah milik Ryu Seong-ryong.',D,'^zirah__(tepi_kulit|kulit_dalam)'),
b('lempeng','Lempeng besi','Lempeng panjang berukuran sekitar 2 x 9 cm. Lak hitam menahan karat.',T,'^zirah__pelat'),
b('pita','Pita lengan','Pita kain menahan lengan baju supaya tidak tersangkut tali busur. Pelindung lengan besi tidak ditemukan bersama zirah ini.',D,'^cheollik__kain_pita'),
b('cheollik','Cheollik','Badan dan rok berlipitnya dijahit menjadi satu.',D,'^cheollik'),
b('sabuk','Sabuk anyam','Kedua ujungnya dibiarkan menggantung di depan.',D,'^sabuk'),
b('hwando','Pedang hwando','Namanya berarti pedang bercincin, dari gelang tempat talinya diikat.',D,'^hwando'),
b('tabung','Tabung panah','Bulu di pangkal panah menghadap ke atas supaya mudah ditarik.',K,'^tabung'),
b('busur','Busur tanduk','Busur seperti ini melengkung ke arah sebaliknya kalau talinya dilepas.',D,'^busur'),
b('cincin','Cincin jempol','Tali busur ditarik dengan jempol, dan cincin ini melindungi kulitnya.',T,'^cincin'),
b('bot','Sepatu bot','Kulit hitam polos sampai di bawah betis.',K,'^sepatu'),
b('celana','Celana','Yang terlihat hanya bagian antara rok dan sepatu bot.',D,'^celana')]
tur=dict(t=10,henti=[['lempeng','Kenapa zirahnya terbuat dari seribu keping?',[0,-.45,.14],.35,.05,.60],['ikatan','Di mana ia membukanya?',[-.15,-.50,.02],-1.35,.04,.55,'Rompinya dibuka di sisi kanan, bukan di depan. Empat pasang tali kulit menutupnya.'],['tepi','Kenapa helmnya punya tepi?',[0,.05,.14],.4,.05,.65],['hwando','Pedang siapa di pinggulnya?',[.20,-.68,.05],1.0,.05,.65,'Namanya hwando. Enam belas pedang seperti ini ditemukan di parit yang sama dengan zirahnya.'],['cincin','Untuk apa cincin di jempolnya?',[-.36,-.76,.10],-.4,.05,.40]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='joseon_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana Joseon','바지','^celana__',1,'Kain katun atau rami','Celana lebar yang masuk ke sepatu bot.',D,.3,.05),
iv('bot','pakaian','Sepatu bot Joseon','화 靴','^sepatu__',2,'Kulit','Sepatu bot hitam bersol datar.',K,.5,.1),
iv('cheollik','pakaian','Cheollik','철릭 帖裏','^cheollik(dalam)?__',3,'Kain','Jubah satu potong dengan rok berlipit.',D,.4,.08),
iv('zirah','zirah','Zirah lempeng Dongnae','철찰갑 鐵札甲','^zirah__',4,'Besi berlak, kulit rusa','Rompi 9 baris lempeng yang dibuka di sisi kanan.',T,.4,.08),
iv('bahu','zirah','Pelindung bahu Dongnae','피박 披膊','^bahu__',5,'Besi berlak, kulit rusa','Sepasang pelindung bahu dengan 6 baris lempeng.',T,.5,.1),
iv('sabuk','pakaian','Sabuk anyam','광다회 廣多繪','^sabuk__',6,'Benang sutra','Sabuk lebar yang dianyam.',D,.2,.08),
iv('hwando','senjata','Hwando','환도 環刀','^hwando__',7,'Baja, kayu, kuningan','Pedang melengkung dalam sarung berlak hitam.',D,.9,.1),
iv('tabung','senjata','Tabung panah Joseon','','^tabung__',8,'Kulit, bambu, bulu','Tabung kulit dengan dua belas anak panah.',K,-2.2,.1),
iv('helm','helm','Helm cheomju','첨주 簷胄','helm',9,'Besi berlak, kuningan','Helm bertepi dari empat pelat besi.',D,.45,.05),
iv('busur','senjata','Busur tanduk Joseon','각궁 角弓','^(busur|cincin)__',10,'Tanduk, bambu, urat, kulit kayu','Busur pendek dan cincin jempol pemanah.',D,1.2,.05)]
banding=dict(
 semua=dict(isi='Pembela kota Dongnae pada hari-hari pertama Perang Imjin.',kenapa='Zirah besinya cukup lentur untuk menarik busur dari atas tembok.',t=10),
 helm=dict(isi='Helm besi bertepi dengan pelindung leher.',kenapa='Tepinya menahan hujan, silau, dan pukulan dari atas.',t=9),
 badan=dict(isi='Rompi dari ratusan lempeng besi kecil.',kenapa='Lempeng yang saling menindih menahan panah, tetapi badannya masih bisa menekuk.',t=5),
 perisai=dict(isi='Tidak ada perisai.',kenapa='Kedua tangannya dipakai untuk memanah.',t=10),
 kaki=dict(isi='Rok berlipit dan sepatu bot, tanpa zirah.',kenapa='Pelindung paha tidak dilaporkan bersama zirah ini.',t=3),
 senjata=dict(isi='Busur tanduk, dengan pedang di pinggul.',kenapa='Panah menjangkau musuh yang masih di seberang parit.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Ukuran lempeng, 9 dan 6 baris, bukaan di sisi kanan, dan lak hitam.','Lee Joo-young, 2013: zirah perwira 1592–1598 (PDF)','https://koreascience.or.kr/article/JAKO201336447760490.pdf'),
S('Penemuan di parit, sekitar 1.000 lempeng, dan berat 8 kg.','Busan Ilbo, 2025','https://www.busan.com/view/busan/view.php?code=2025041417400207394'),
S('Zirahnya berukuran 61 x 41 cm waktu ditemukan.','MBC News, 2007','https://imnews.imbc.com/replay/2007/nwdesk/article/2032613_30657.html'),
S('Helm empat pelat dan sepatu milik Ryu Seong-ryong.','Encyclopedia of Korean Culture: benda milik keluarga Ryu','https://encykorea.aks.ac.kr/Article/E0041548'),
S('Arti nama cheomju dan wonju, dan tali kulit rusa.','Sejong Sillok, jilid 133','https://sillok.history.go.kr/id/kda_20008001_005'),
S('Panjang cheollik pada abad ke-16.','Penelitian ukuran cheollik','https://kftrj.org/_PR/view/?aidx=11942&bidx=900'),
S('Celana dan sabuk anyam dari makam perwira Byeon Su.','Encyclopedia of Korean Culture: makam Byeon Su','https://encykorea.aks.ac.kr/Article/E0077560'),
S('Pedang, mata panah, cincin jempol, dan kerangka di parit.','Kyunghyang Shinmun, 2008','https://khan.co.kr/article/200811211728525'),
S('Ukuran hwando dan cara menggantungnya.','National Folk Museum of Korea: hwando','https://folkency.nfm.go.kr/topic/detail/10266'),
S('Busur tanduk dari akhir masa Joseon.','Baekje Military Museum: busur','https://www.nonsan.go.kr/museum/html/sub02/02080201.html?mode=L&GotoPage=13'),
S('Jalannya pertempuran dan jawaban Song Sang-hyeon.','Encyclopedia of Korean Culture: Pertempuran Dongnae','https://encykorea.aks.ac.kr/Article/E0016386'),
S('Cerita Kim Sang dan genting atap.','Kyunghyang Shinmun, 2021','https://www.khan.co.kr/article/202105170600001'),
S('Sandal jerami dari parit yang sama.','Korea Wood News','https://www.woodkorea.co.kr/news/articleView.html?idxno=10852')]
z=dict(id='joseon',nama='Pembela Dongnae',tahun=1592,tempat='Dongnae, Busan, Korea, 1592',sub='Korea',
 peta=dict(w='korea',x='Perwira Joseon dengan zirah lempeng besi berlak hitam, helm bertepi, dan busur tanduk.'),
 lambang='joseon chosun korea dongnae busan imjin 1592 perwira officer lempeng lamellar chalgap 찰갑 cheomju 첨주 hwando 환도 busur bow gakgung 각궁 cheollik 철릭 song sang-hyeon ryu seong-ryong lak lacquer panah arrow',
 pembuka='Zirah ini jatuh ke parit kota Dongnae waktu kota itu diserbu, lalu terkubur lumpur lebih dari 400 tahun.',
 bahan=B,urut=['celana','sepatu','cheollik','zirah','bahu','sabuk','hwando','tabung','helm','busur'],ikut=dict(cheollikdalam='cheollik',cincin='busur'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],sepatu=[0,-.05,.25,1.05],cheollik=[0,.45,.05,1.1],cheollikdalam=[0,.45,.05,1.1],zirah=[-.35,.05,.05,1.04],bahu=[0,.35,.05,1.08],sabuk=[0,0,.28,1.05],hwando=[.25,0,.12,1.02],tabung=[-.25,0,-.12,1.02],helm=[0,.46,.05,1.05],busur=[.30,.10,.15,1],cincin=[-.10,.05,.10,1]),
 sembunyi=dict(tubuh=[3.05,99],cheollikdalam=[4.05,99],braies=[.98,99]),dekat=[[8.02,9.02]],ruang=[[0,.45,.12],[8.4,.50,.22],[9.2,.62,.22]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/joseon/armour.json','w'),ensure_ascii=False)
