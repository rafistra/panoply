import json
T,F,P='terbukti','ditafsirkan','perkiraan'
KM='https://en.wikipedia.org/wiki/File:Close-up_of_KITLV_87835_-_Isidore_van_Kinsbergen_-_Relief_on_Tjandi_Panataran_near_Blitar_-_Before_1900.jpg'
KM2='https://commons.wikimedia.org/wiki/File:Close-up_of_KITLV_28301_-_Isidore_van_Kinsbergen_-_Relief_with_part_of_the_Ramayana_epic_on_the_south_side_of_Panataran,_Kediri_-_1867-02-1867-06_warrior_and_horse_archer.jpg'
K239='https://en.wikipedia.org/wiki/File:239_Krishnayana_Reliefs_(25560173967).jpg'
K231='https://en.wikipedia.org/wiki/File:231_Krishnayana_Reliefs_(40388020252).jpg'
def L(nama,petak,teks,kenapa,tombol,k): return dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=k)
langkah=[
 L('Cawat',0,'Kain sempit yang lewat di antara kaki lalu dililit di pinggang. Ujungnya jatuh di depan dan belakang.','Pada relief Penataran, sebagian prajurit bertempur bercawat. Teks Jawa Kuno menyebut busana bawah prajurit lañcingan.','Pasang cawat',F),
 L('Kain',1,'Selembar kain dililit di pinggang sampai atas lutut. Ujungnya dilipat bertumpuk di depan, disebut wiru.','Kain prajurit pada relief tampak polos, jadi di sini tanpa motif. Warna merah mengkudu dan garis tepinya perkiraan.','Lilitkan kain',F),
 L('Sabuk kain',2,'Kain lebar dililit di pinggang dan disimpul besar di depan.','Simpul besar dengan lidah kain pendek terlihat jelas pada relief. Sabuk ini juga menjadi tempat menyelipkan keris.','Ikat sabuk',T),
 L('Zirah dada',3,'Rompi pendek tanpa lengan dari baris lempeng, dengan lidah tebal di tepi lubang lengan.','Bentuknya mengikuti relief Penataran. Bahannya dugaan ahli: kulit kerbau yang diperkuat keping kerang, bukan logam.','Pasang zirah dada',F),
 L('Anting dan gelang',4,'Anting bundar di telinga dan gelang bertepi lebar di pergelangan.','Prajurit berzirah pada relief memakai keduanya. Lengan atas mereka polos. Batu tidak memberi tahu bahannya, kuningan di sini perkiraan.','Pasang anting dan gelang',T),
 L('Gelung dan ikat kepala',5,'Rambut panjang digelung di belakang, lalu kain dililit di dahi dan disimpul di tengkuk.','Beberapa prajurit pada relief yang sama bergelung dan berikat kepala. Cara melilit dan warna kainnya tafsiran.','Ikat kepala',F),
 L('Hiasan kepala daun',6,'Bilah-bilah pipih diselipkan di ikat kepala, ujungnya melengkung keluar.','Ini bukan mahkota raja. Prajurit berzirah di relief Penataran banyak yang memakainya. Bahannya tidak diketahui, di sini daun lontar.','Selipkan hiasan',F),
 L('Keris',7,'Belati tikam ini diselipkan miring di sabuk belakang. Putar modelnya untuk melihat.','Bilah lebar di pangkal lalu meruncing cocok untuk menusuk. Letak di punggung mengikuti kebiasaan Jawa yang dikenal kemudian.','Selipkan keris',F),
 L('Perisai bundar',9-1,'Tali di lengan bawah menahan perisai, dan tangan menggenggam pegangan di dekat tepinya.','Perisai bundar kecil dengan tepi menonjol ada pada relief. Bahan rotan dan letak pegangannya perkiraan.','Pasang perisai',F),
 L('Tombak pendek',10-1,'Tongkat kayu bermata besi berbentuk daun, sekitar 1,8 meter.','Prajurit berzirah pada relief membawa tombak pendek bersama perisai bundar. Ukuran persisnya perkiraan.','Genggam tombak',F)]
B=lambda i,n,t,k,*kena:dict(id=i,nama=n,teks=t,keyakinan=k,kena=[list(x) if isinstance(x,tuple) else [x] for x in kena])
bagian=[
 B('kerang','Keping kerang','Ahli bahasa Jawa Kuno Jiří Jákl menduga nama siping-siping berasal dari kerang yang kepingnya dijahit ke rompi. Ukuran dan susunannya di sini perkiraan.',F,'^zirah__kerang'),
 B('lidah','Lidah di tepi lengan','Relief memperlihatkan deretan bentuk tebal dari bahu sampai kelim. Mungkin kulit tebal yang ditumpuk supaya tebasan ke bahu tertahan. Tafsir ini belum pasti.',F,'^zirah__lidah'),
 B('tali_sisi','Tali pengikat','Relief hanya terlihat dari depan, jadi cara menutup zirah ini tidak diketahui. Tali silang di sisi dan simpul kecilnya adalah isian pembuat model.',P,'^zirah__tali'),
 B('kulit_zirah','Dasar kulit','Lempeng harus menempel pada sesuatu. Rompi kulit di bawahnya perkiraan, karena bagian itu tidak terlihat pada relief.',P,'^zirah__(kulit|tepi)'),
 B('zirah','Lempeng dada','Relief menunjukkan baris-baris lempeng, tetapi bukan bahannya. Teks menyebut siping-siping dari kulit, kerang, atau kuningan. Kidung Sunda bahkan menyebut yang berhias emas.',F,'^zirah__'),
 B('wiru','Wiru','Lipatan bertumpuk memberi ruang saat melangkah, jadi kain tidak menahan kaki. Jumlah lipatannya perkiraan.',F,('^kain__',{'ax':[0,.075],'z':[0,1]})),
 B('kain','Kain polos','Motif lingkaran kawung ada pada arca raja dan ratu Majapahit yang didewakan. Untuk prajurit tidak ada bukti motif seperti itu, jadi kainnya dibuat polos.',F,'^kain__'),
 B('simpul','Simpul dan lidah sabuk','Prajurit di relief Penataran memakai simpul besar tepat di depan perut, dengan lidah kain berlipat yang ujungnya membulat.',T,('^sabuk__',{'ax':[0,.09],'z':[.05,1],'y':[-2,-.56]})),
 B('selempang','Kain lengkung di pinggul','Lengkung kain seperti ini ada pada beberapa tokoh di relief yang sama. Warna dan panjangnya perkiraan.',F,('^sabuk__',{'y':[-2,-.66]})),
 B('sabuk','Sabuk kain','Menahan lilitan kain sekaligus menjepit sarung keris. Pada relief, sabuk prajurit tampak tebal dan berlipat.',T,'^sabuk__'),
 B('cawat','Cawat','Kain ini dililit paling dalam. Pada relief Penataran, ada juga prajurit yang memakainya sebagai pakaian luar.',F,'^cawat'),
 B('gelang','Gelang tangan','Tepinya melebar seperti corong, sama seperti di pergelangan prajurit pada relief.',T,'^perhiasangelang'),
 B('anting','Anting bundar','Anting bundar yang besar tampak jelas di telinga prajurit pada foto-foto relief yang menjadi rujukan model ini.',T,'^perhiasan__'),
 B('gelung','Gelung rambut','Rambut prajurit pada relief dikumpulkan menjadi gelung di belakang kepala. Pilinan dan tali pengikatnya disederhanakan.',T,'^rambut__'),
 B('ikat','Ikat kepala','Salah satu prajurit pada relief memakai penutup dahi yang halus dengan gelung menyembul di belakang. Di sini ditafsirkan sebagai kain yang dililit.',F,'^ikat__'),
 B('jamang','Hiasan kepala daun','Bilah pipih berbuku ini mirip jamang pada wayang. Bisa jadi daun, bulu, kulit, atau logam tipis. Bentuknya dari relief, bahan lontar di sini perkiraan.',F,'^jamang__'),
 B('ganja','Bilah dan ganja','Ganja adalah palang di pangkal bilah. Keris tua umumnya lurus. Peneliti Pigeaud menilai belati prajurit pada relief belum mirip keris Jawa modern, jadi bentuk ini tafsiran.',F,'^keris__pamor'),
 B('hulu_keris','Hulu keris','Ma Huan, juru bahasa armada Tiongkok, mencatat gagang belati Jawa dari emas, cula badak, atau gading berukir. Hulu polos di sini perkiraan.',P,'^keris__'),
 B('warangka','Warangka','Sarung kayu dengan kepala melebar supaya tidak melorot melewati sabuk. Bentuk warangka abad ke-14 tidak diketahui, jadi ini perkiraan.',P,'^warangka__'),
 B('tali_perisai','Tali dan pegangan perisai','Satu tali untuk lengan bawah dan satu pegangan untuk tangan. Pada satu relief, prajurit berperisai masih memegang belati dengan tangan itu. Bentuk tali dan pegangannya perkiraan.',P,'^perisai__kulit_tali'),
 B('perisai','Perisai rotan','Garis tengahnya sekitar 48 cm, dihitung dari perbandingan dengan tubuh prajurit pada relief. Mukanya polos dan tepinya menonjol. Anyaman rotan adalah dugaan.',F,'^perisai__'),
 B('mata_tombak','Mata tombak','Berbentuk daun dengan punggung di tengah supaya tidak mudah bengkok. Bentuk daunnya terlihat pada relief, ukurannya perkiraan.',F,'^tombak__pamor'),
 B('tombak','Batang tombak','Kayu keras dengan cincin logam di pangkal mata. Cincin, lilitan tali, dan ujung bawahnya perkiraan.',F,'^tombak__')]
def I(i,kat,nama,seb,jala,lk,bahan,teks,k,az,el,**x): return dict(id='majapahit_'+i,kat=kat,nama=nama,sebutan=seb,jala=jala,langkah=lk,bahan=bahan,teks=teks,keyakinan=k,az=az,el=el,**x)
inv=[
 I('cawat','pakaian','Cawat','lañcingan','^cawat__',1,'Kain','Kain sempit yang dililit di pinggang dan lewat di antara kaki. Dipakai di bawah kain, atau sebagai pakaian luar.',F,.5,.1),
 I('kain','pakaian','Kain','','^kain__',2,'Kain tenun','Dililit sampai atas lutut dengan wiru di depan. Dibuat polos seperti pada relief. Warnanya perkiraan.',F,.4,.08),
 I('sabuk','pakaian','Sabuk kain','','^sabuk__',3,'Kain','Dililit di pinggang dan disimpul besar di depan, seperti pada relief Candi Penataran.',T,.3,.12),
 I('zirah','zirah','Zirah dada','siping-siping?','^zirah__',4,'Kulit kerbau dan keping kerang (dugaan)','Rompi pendek berlempeng dari relief Candi Penataran. Bentuknya terlihat, bahan dan namanya masih ditafsirkan.',F,.45,.08),
 I('gelang','pakaian','Gelang tangan','','^perhiasangelang_ki',5,'Kuningan (dugaan)','Gelang bertepi lebar di pergelangan, terlihat jelas pada prajurit di relief Penataran.',T,.8,.2),
 I('ikat','pakaian','Gelung dan ikat kepala','','^(ikat|rambut)__',6,'Rambut dan kain','Rambut digelung di belakang, kain dililit di dahi. Mengikuti prajurit pada relief Penataran, lilitannya tafsiran.',F,.9,.15),
 I('jamang','pakaian','Hiasan kepala daun','jamang?','^jamang__',7,'Daun lontar (dugaan)','Bilah-bilah yang melengkung keluar, dipakai banyak prajurit pada relief Penataran. Bukan helm dan bukan mahkota raja.',F,.5,.12),
 I('keris','senjata','Keris','keris','^keris__',8,'Besi, gagang tanduk','Belati tikam berpangkal lebar. Keris tertua yang bertarikh, Keris Knaud, berangka tahun 1264 Saka atau 1342 Masehi.',F,3.14,0,gulir=.4),
 I('perisai','senjata','Perisai bundar','','^perisai__',9,'Rotan (dugaan)','Perisai kecil berdiameter sekitar 48 cm. Bentuk bundar dan tepi menonjolnya ada pada relief Penataran.',F,.55,.1),
 I('tombak','senjata','Tombak pendek','tombak','^tombak__',10,'Kayu dan besi','Senjata bertangkai untuk menjaga jarak, sekitar 1,8 meter. Bentuk matanya dari relief, ukurannya perkiraan.',F,-.4,0,gulir=.75),
 I('warangka','senjata','Warangka','warangka','^warangka__',8,'Kayu','Sarung kayu keris. Bagian atasnya melebar supaya tertahan di sabuk. Bentuknya perkiraan.',P,3.14,0,gulir=0),
 I('anting','pakaian','Anting bundar','','^perhiasan__',5,'Kuningan (dugaan)','Sepasang anting bundar di cuping telinga. Prajurit pada relief memakainya.',T,.9,.1,pasang=True)]
banding=dict(
 semua=dict(isi='Ringan dan terbuka. Pelindung badannya hanya dada, dengan perisai kecil dan tombak pendek.',kenapa='Relief juga memperlihatkan prajurit tanpa pelindung badan. Zirah dada tampaknya tidak dipakai semua orang.',t=10),
 helm=dict(isi='Tidak ada helm. Hanya ikat kepala dan hiasan daun.',kenapa='Kata Jawa Kuno rukuh berarti helm, tetapi bentuknya tidak diketahui. Prajurit berzirah pada relief ini memakai hiasan kepala.',t=7),
 badan=dict(isi='Rompi pendek berlempeng. Perut dan lengan terbuka.',kenapa='Melindungi jantung dan paru-paru, tetapi tetap ringan. Bahannya masih diperdebatkan: kulit, kerang, atau kuningan.',t=4),
 perisai=dict(isi='Perisai bundar kecil, sekitar 48 cm.',kenapa='Diikat di lengan bawah, jadi mudah digerakkan. Teks juga menyebut dadap, perisai besar yang berat.',t=9),
 kaki=dict(isi='Kain sampai atas lutut. Betis dan telapak kaki telanjang.',kenapa='Relief tidak menunjukkan pelindung kaki. Teks Jawa Kuno juga jarang menyebut pelindung badan bagian bawah.',t=3),
 senjata=dict(isi='Tombak pendek di tangan, keris di sabuk.',kenapa='Tombak menjaga jarak. Keris dipakai untuk menikam bila sudah terlalu dekat.',t=10))
sumber=[
 dict(klaim='Prajurit dan penunggang kuda berzirah dada pendek, dengan hiasan kepala daun, sabuk bersimpul, anting, dan gelang. Prajurit lain bergelung dan berikat kepala. Candi induknya berangka tahun 1269 Saka (1347).',judul='Relief Candi Penataran, foto Isidore van Kinsbergen (KITLV 87835)',url=KM),
 dict(klaim='Dalam relief Krishnayana, beberapa pengejar memakai hiasan kepala mirip jamang wayang dan pelindung dada, bersenjata tombak pendek dan perisai bundar atau belati yang belum mirip keris modern. Pihak lawannya bergelung.',judul='Relief Krishnayana 239 di Candi Penataran, dengan keterangan Th. Pigeaud, Java in the 14th Century',url=K239),
 dict(klaim='Prajurit berzirah dengan bilah hiasan kepala yang berbuku, simpul sabuk berlidah, dan kain polos.',judul='Relief Krishnayana 231 di Candi Penataran, foto Anandajoti Bhikkhu',url=K231),
 dict(klaim='Prajurit berhiasan kepala daun dengan perisai bundar di lengan, belati di tangan yang sama, dan senjata bertongkat di bahu.',judul='Relief Ramayana Candi Penataran, foto 1867 (KITLV 28301)',url=KM2),
 dict(klaim='Siping-siping ditafsirkan sebagai rompi pelindung prajurit jalan kaki dari kulit kerbau, diperkuat dan dihias keping kerang, bukan logam. Prajurit bercawat ada pada relief Krishnayana. Teks menyebut helm, rukuh, dan hampir tidak menyebut pelindung badan bawah.',judul='Jiří Jákl, Archipel 91 (2016), tentang cawat dan celana di Jawa',url='https://core.ac.uk/download/223526993.pdf'),
 dict(klaim='Sisa zirah logam prajurit Jawa kuno nyaris tidak ada. Beberapa teks menyebut siping-siping kuningan, dan Kidung Sunda menyebut prajurit Majapahit memakai siping-siping emas.',judul='Wikipedia: Siping-siping (merangkum Jákl 2014 dan Berg 1927)',url='https://en.wikipedia.org/wiki/Siping-siping'),
 dict(klaim='Karambalangan, pelindung atau hiasan dada, disebut dipakai tokoh tinggi seperti Raden Wijaya, Rangga Lawe, dan Gajah Mada. Karena itu tidak dipakai untuk prajurit ini.',judul='Wikipedia: Karambalangan',url='https://en.wikipedia.org/wiki/Karambalangan'),
 dict(klaim='Motif kawung muncul pada delapan arca Majapahit yang menggambarkan raja dan ratu yang didewakan.',judul='Lesley Pullen, Patterned Splendour, bab arca Majapahit',url='https://cambridge.org/core/books/patterned-splendour/majapahit-stone-sculpture-from-the-fourteenth-to-the-fifteenth-century/FD15D47F3E86AEF3B11F19A2C15284BE'),
 dict(klaim='Belati prajurit pada relief Penataran pertengahan abad ke-14 sangat mirip Keris Knaud dari Jawa Timur.',judul='David van Duuren, Charles Knaud’s Keris',url='https://www.artoftheancestors.com/blog/charles-knauds-keris-david-van-duuren'),
 dict(klaim='Keris Knaud berangka tahun 1264 Saka (1342). Keris tua umumnya berbilah lurus. Orang Jawa memakai keris di punggung.',judul='Wikipedia: Kris',url='https://en.wikipedia.org/wiki/Kris'),
 dict(klaim='Ma Huan mencatat laki-laki Jawa menyelipkan belati di ikat pinggang, dengan gagang emas, cula badak, atau gading.',judul='Wikipedia: Majapahit (kutipan Yingya Shenglan)',url='https://en.wikipedia.org/wiki/Majapahit'),
 dict(klaim='Puisi Jawa Kuno menyebut perisai besar dadap yang berat dan pembawa perisai yang maju bersama pembawa tombak.',judul='Jiří Jákl, Wacana (2017), tentang gandi dan tulup',url='https://core.ac.uk/download/200963642.pdf'),
 dict(klaim='Tombak Jawa dari abad ke-16 sampai ke-19 di museum ini panjangnya sekitar satu setengah meter dengan mata 38 cm. Dipakai sebagai pembanding, bukan contoh.',judul='The Metropolitan Museum of Art, Spear, Jawa',url='https://www.metmuseum.org/art/collection/search/30688')]
A=lambda w,**k:dict(jenis='anyam',warna=w,**k); Pl=lambda w,**k:dict(jenis='polos',warna=w,**k); U=lambda f,**k:dict(jenis='ubin',peta=f+'.jpg',normal=f+'_n.jpg',**k)
logam=dict(tekstur='steel',logam=1)
bahan=dict(katun=A('#e4d8bd',tekstur='weave',ubin=.06,kuat=.5,kasar=.95,dua=True),tenun=U('weave',kuat=.6,kasar=.95,dua=True,warnaTitik=True),sabuk=U('belt',kuat=.6,kasar=.9,dua=True),rumbai=Pl('#b9a67c',kasar=.95),
 lempeng=A('#5b3a26',tekstur='steel',ubin=.12,kuat=.5,kasar=.50),kerang=Pl('#cfbf9f',kasar=.32),lidah=A('#74452a',tekstur='steel',ubin=.12,kuat=.5,kasar=.55),rambut=Pl('#1c1512',kasar=.55),rambut__tali=Pl('#7a2e22',kasar=.85),lontar=A('#6d5a3a',tekstur='cloth',ubin=.06,kuat=.35,kasar=.85,dua=True),tepi=Pl('#2c150c',kasar=.7),tali=Pl('#a03a22',kasar=.85),nila=A('#232c44',tekstur='weave',ubin=.06,kuat=.5,kasar=.95,dua=True),
 emas=A('#8f6d38',ubin=.10,kuat=.3,kasar=.52,**logam),pamor=U('pamor',kuat=.6,logam=.75,kasar=.42),tanduk=Pl('#2a1a12',kasar=.35),kayu=Pl('#5b3018',kasar=.45),rotan=U('rattan',kuat=.8,kasar=.6),
 tali_perisai=Pl('#7d5428',kasar=.7),lilit=Pl('#3a2413',kasar=.8),kulit_tali=Pl('#5a3018',kasar=.7),zirah__kulit=A('#4a2616',tekstur='fur',ubin=.10,kuat=.5,kasar=.75,dua=True)); bahan['perhiasan__emas']=bahan['emas']
Q=json.load(open('/tmp/maja_keris.json')); ar=[r[1] for r in Q['R']]
z=dict(id='majapahit',nama='Prajurit Majapahit',tahun=1350,tempat='Jawa Timur, sekitar 1350',
 peta=dict(w='nusantara',x='Jawa Timur, sekitar 1350. Prajurit dengan zirah dada pendek, perisai bundar, tombak pendek, dan keris.'),
 lambang='majapahit nusantara jawa indonesia penataran trowulan prajurit keris tombak perisai gelung ikat kepala jamang kerang karambalangan siping-siping gajah mada bhayangkara kain wiru',
 pembuka='Hampir tidak ada zirah asli Majapahit yang tersisa. Rakitan ini tafsiran dari relief Candi Penataran (1347) dan teks Jawa Kuno.',
 urut=['cawat','kain','sabuk','zirah','perhiasan','ikat','jamang','keris','perisai','tombak'],
 ikut={'warangka':'keris','perhiasangelang_ki':'perhiasan','perhiasangelang_ka':'perhiasan','rambut':'ikat'},tunda=['perisai','tombak'],
 datang={'cawat':[0,-.10,.10,1.12],'kain':[0,0,.12,1.18],'sabuk':[0,.05,.14,1.16],'zirah':[0,.52,.13,1.65],'perhiasan':[0,0,.10,1.25],'perhiasangelang_ki':[.10,-.12,.06,1],'perhiasangelang_ka':[-.10,-.12,.06,1],'rambut':[0,.10,-.04,1.02],'ikat':[0,.24,.02,1.06],'jamang':[0,.26,0,1.04],'keris':[0,0,0,1],'warangka':[round(-.36*a,4) for a in ar]+[1],'perisai':[.22,0,.24,1],'tombak':[-.16,.05,.22,1]},
 sembunyi={'braies':[.75,99]},dekat=[[5.02,7.02]],ruang=[[0,.38,.16],[6,.38,.26],[8,.42,.28],[9,.48,.30],[10,.50,.32]],
 langkah=langkah,bagian=bagian,inventaris=inv,banding=banding,sumber=sumber,bahan=bahan,
 helmBanding=False,
 tur=dict(t=8,henti=[
  ['zirah','Dari apa zirah ini dibuat?',[0,-.33,.08],.35,.08,.75],
  ['kerang','Kenapa ada keping kerang?',[.03,-.33,.10],.25,.05,.40],
  ['jamang','Kenapa tidak memakai helm?',[0,.06,.03],.45,.08,.60,'Ini hiasan kepala, bukan helm dan bukan mahkota raja. Kata Jawa Kuno untuk helm, rukuh, memang ada, tetapi bentuknya tidak diketahui. Prajurit di Penataran justru digambarkan seperti ini.'],
  ['simpul','Kenapa simpulnya sebesar itu?',[0,-.66,.12],.15,.02,.70],
  ['hulu_keris','Di mana kerisnya?',[0,-.55,-.14],3.05,.12,.70,'Terselip di punggung, hulu ke kanan. Keris bertarikh tertua dibuat sekitar 1342, sezaman dengan prajurit ini. Cara memakainya di punggung tercatat jauh kemudian.']]))
json.dump(z,open('/home/claude/zirah/page/armours/majapahit/armour.json','w'),ensure_ascii=False,indent=1)
