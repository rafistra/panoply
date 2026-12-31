# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/nias'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Cawat tenun',0,'Kain yang dililitkan di pinggang, dengan lidah panjang di depan dan belakang.','Bentuknya mengikuti foto studio sekitar tahun 1900. Warna dan motifnya kami tafsirkan.','Pakai cawat',D),
L('Jaket hitam',1,'Jaket berlengan panjang yang dibiarkan terbuka di depan. Ujung lengannya bermotif segitiga.','Jaket kain dipakai di bawah rompi logam. Katun langka di Nias, jadi hanya bangsawan yang biasa memakainya.','Pakai jaket',T),
L('Sabuk tembaga',2,'Pelat tembaga persegi yang disambung melingkari pinggang.','Sabuk ini kami pakai untuk menggantung pedang. Catatan yang kami punya hanya satu.','Pasang sabuk',D),
L('Rompi logam',3,'Rompi tanpa lengan dari lembar besi, kaleng, atau seng. Bahunya lebar dan naik ke atas.','Rompi di Museum Pusaka Nias lebarnya 55 cm dan beratnya 2,61 kg. Bagian depannya memang terbuka.','Pakai rompi',T),
L('Kalung kalabubu',4,'Kalung bulat dari cakram tempurung kelapa yang makin tebal ke depan.','Menurut Museum Pusaka Nias, hanya prajurit yang sudah teruji dalam perang yang memakainya.','Pakai kalung',T),
L('Pedang dan bola jimat',5,'Pedang bersarung kayu, digantung di depan pinggang bersama bola rotan bertaring.','Kepala lasara di gagangnya adalah makhluk pelindung dalam cerita Nias.','Pasang pedang',T),
L('Gelang dan kumis logam',6,'Gelang tebal di tangan kanan, anting di telinga kanan, dan kumis logam yang diikat ke belakang kepala.','Tangan kiri memegang perisai, jadi gelangnya hanya di kanan. Nama setempat kumis ini tidak kami temukan.','Pakai perhiasan',T),
L('Helm berhias',7,'Topi besi bertepi sempit dengan hiasan lembar logam setinggi 33 cm.','Museum di Belanda membaca hiasannya sebagai pohon hayat. Letak tiap kepingnya mengikuti foto.','Pakai helm',D),
L('Perisai panjang',8,'Perisai kayu berbentuk daun pisang, 125 cm panjangnya dan sangat ringan.','Perisai serupa di Museum Metropolitan New York hanya 822 gram.','Pegang perisai',T),
L('Tombak',9,'Tombak panjang bergagang kayu nibung.','Panjang 223 cm kami ambil dari satu catatan yang tidak menyebut sumbernya.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Batang berumbai',teks='Dua batang berlilit yang melengkung ke luar, dengan rumbai gelap di ujungnya.',keyakinan=D),
dict(nama='Pelat sisi',teks='Dua pelat tegak dengan tepi bergerigi.',keyakinan=D),
dict(nama='Bilah lengkung',teks='Dua bilah panjang yang menyebar ke samping seperti tanduk.',keyakinan=D),
dict(nama='Pohon hayat',teks='Lembar logam berbentuk pelepah daun. Yang kecil berdiri di kiri dan kanannya.',keyakinan=D),
dict(nama='Mahkota rendah',teks='Pelat bergerigi yang menahan kaki semua hiasan di dahi.',keyakinan=K),
dict(nama='Topi besi',teks='Mangkuk besi bertepi sempit dengan bilah penguat bersilang.',keyakinan=D),
dict(nama='Lapisan rotan',teks='Topi dalam dari anyaman rotan supaya besinya tidak menekan kepala.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('pohon','Pohon hayat','Hiasan ini dari lembar logam, bukan daun sungguhan. Tingginya kira-kira 33 cm.',D,'^kabuto_(pohon|mahkota)'),
b('batang','Batang berumbai','Di foto, rumbainya jatuh di belakang bahu. Bahannya tidak tercatat.',D,'^kabuto_batang'),
b('hiasan','Pelat dan bilah samping','Potongan logam yang tipis, jadi helmnya tetap ringan.',D,'^kabuto_(sisi|tanduk)'),
b('topi','Topi besi','Bagian inilah yang benar-benar melindungi kepala.',D,'^kabuto_(mangkuk|dalam)'),
b('kumis','Kumis logam','Ujungnya runcing dan melengkung ke atas. Mulut dan dagu tetap terbuka.',T,'^kumis'),
b('anting','Anting','Prajurit Nias memakainya hanya di telinga kanan.',T,'^anting'),
b('kalabubu','Kalabubu','Ratusan cakram kecil dirangkai rapat pada inti logam. Kalung yang kami tiru beratnya 572 gram.',T,'^kalabubu'),
b('tengkuk','Pelat tengkuk','Dua pelat bulat ini berdiri di belakang leher dan melindunginya. Garis tengahnya kira-kira 16 cm, menurut perkiraan kami.',T,'^tengkuk'),
b('gigi','Gigi di punggung','Deret gigi kecil ini terlihat pada foto prajurit yang berdiri menyamping.',T,'^gigi'),
b('rompi','Rompi logam','Lajur logamnya melebar ke bawah. Sebagian rompi dicat kuning, mungkin supaya mirip emas.',T,'^rompi'),
b('jimat','Bola jimat','Keranjang rotan berisi benda yang dipercaya menguatkan dan melindungi pemilik pedang.',T,'^jimat'),
b('pedang','Pedang','Panjangnya kira-kira 70 cm. Sarungnya dua belah kayu yang diikat gelang kuningan.',T,'^pedang'),
b('sabuk','Sabuk','Hanya bagian depannya yang terlihat, sisanya tertutup rompi.',D,'^sabuk'),
b('gelang','Gelang','Gelang tebal berwarna pucat ini terlihat di foto. Bahannya kami anggap kerang.',D,'^gelang'),
b('perisai','Perisai','Rusuk tengahnya menerus menjadi batang di kedua ujung. Pita rotan menahan kayunya supaya tidak terbelah.',T,'^perisai'),
b('tombak','Tombak','Batang nibung keras di luar dan mudah dibelah lurus.',D,'^tombak'),
b('jaket','Jaket','Menurut Museum Pusaka Nias, jaketnya sering hitam dengan hiasan kuning atau merah.',T,'^jaket'),
b('cawat','Cawat','Dahulu cawat dibuat dari kulit kayu. Di foto sekitar tahun 1900 yang terlihat kain tenun.',D,'^cawat')]
tur=dict(t=10,henti=[['rompi','Dari apa rompi ini dibuat?',[0,-.40,.15],.45,.08,.85],['kumis','Untuk apa kumis logamnya?',[0,-.03,.12],.35,.04,.45,'Kami menganggapnya hiasan, karena mulut dan dagunya tetap terbuka. Museum menyebutnya bagian dari pakaian prajurit bangsawan, tetapi tidak menjelaskan tujuannya.'],['kalabubu','Siapa yang boleh memakai kalung ini?',[0,-.18,.12],.30,.18,.50],['jimat','Apa isi bola bertaring itu?',[.02,-.62,.20],.25,.05,.50],['gigi','Kenapa punggungnya bergerigi?',[0,-.50,-.18],2.6,.08,.75]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='nias_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('cawat','pakaian','Cawat tenun','','^cawat__',1,'Kain tenun','Kain lilit dengan lidah panjang bermotif di depan.',D,.25,.05),
iv('jaket','pakaian','Jaket hitam Nias','','^jaket__',2,'Kain','Jaket terbuka berlengan panjang dengan ujung lengan bermotif.',T,.4,.08),
iv('sabuk','pakaian','Sabuk tembaga','','^sabuk__',3,'Tembaga','Pelat persegi selebar 4,5 cm yang disambung melingkar.',D,.3,.15),
iv('rompi','zirah','Rompi logam Nias','öröba','^(rompi|gigi|tengkuk)__',4,'Besi, kaleng, atau seng','Rompi terbuka dengan bahu lebar yang naik ke atas.',T,.45,.08),
iv('kalabubu','pakaian','Kalabubu','kalabubu','^kalabubu__',5,'Tempurung kelapa, kuningan','Kalung prajurit yang sudah teruji dalam perang.',T,.35,.45),
iv('pedang','senjata','Pedang lasara','tolögu','^(pedang|jimat)__',6,'Besi, kayu, kuningan, rotan','Pedang berkepala lasara dengan bola jimat bertaring.',T,.3,.05),
iv('kumis','pakaian','Kumis logam dan perhiasan','','^(kumis|gelang|anting)__',7,'Logam, tali, kerang','Kumis berujung runcing, gelang tebal, dan anting.',T,.35,.05),
iv('helm','helm','Helm pohon hayat','takula töfaö','helm',8,'Besi, lembar logam, rotan','Topi besi dengan hiasan daun, bilah, dan rumbai.',D,.35,.05),
iv('perisai','senjata','Perisai baluse','baluse','^perisai__',9,'Kayu, rotan','Perisai panjang berbentuk daun dengan benjolan berongga di tengah.',T,.35,.05),
iv('tombak','senjata','Tombak toho','toho','^tombak__',10,'Kayu nibung, besi','Tombak setinggi 223 cm dengan mata berbentuk daun.',D,.3,.02)]
banding=dict(
 semua=dict(isi='Prajurit bangsawan dari Nias Selatan sekitar tahun 1900.',kenapa='Pakaian perangnya sekaligus menunjukkan kedudukan. Sampai sekarang pakaian seperti ini dipakai dalam tarian.',t=10),
 helm=dict(isi='Topi besi dengan hiasan logam tinggi.',kenapa='Topinya melindungi kepala, hiasannya menunjukkan kedudukan.',t=8),
 badan=dict(isi='Rompi lembar logam yang terbuka di depan.',kenapa='Dada terbuka membuatnya ringan dan sejuk. Perisai panjang yang menutup bagian depan.',t=4),
 perisai=dict(isi='Perisai kayu panjang yang sangat ringan.',kenapa='Perisai ringan mudah digerakkan untuk menepis tombak dan pedang.',t=9),
 kaki=dict(isi='Kaki telanjang tanpa alas.',kenapa='Pada foto dari masa itu prajuritnya juga bertelanjang kaki.',t=1),
 senjata=dict(isi='Tombak panjang dan pedang di pinggang.',kenapa='Tombak dipakai dari jauh, pedang waktu lawan sudah dekat.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Ukuran, berat, dan asal rompi logam.','Museum Pusaka Nias: Öröba Si’öli','https://museum-nias.org/en/?artwork=warriors-armor-oroba-sioli'),
S('Rompi dari besi, kulit, atau tali, cat hitam dan kuning, pelat bulat di tengkuk, dan jaket di bawahnya.','Wereldmuseum: rompi perang TM-6402-1a','http://collectie.wereldmuseum.nl/?query=search=Deeplink%20identifier=[obj_499299]&showtype=record'),
S('Helm berhias pohon hayat dan pemakaian kaleng minyak bekas.','Wereldmuseum: helm TM-6402-1b','http://collectie.wereldmuseum.nl/?query=search=Deeplink%20identifier=[obj_499300]&showtype=record'),
S('Foto dua prajurit dari depan dan samping, dasar utama model ini.','C.B. Nieuwenhuis, 1892-1922, TM-60042492','https://commons.wikimedia.org/wiki/File:COLLECTIE_TROPENMUSEUM_Studioportret_van_twee_mannen_in_krijgskleding_Zuid-Nias_TMnr_60042492.jpg'),
S('Arti kalabubu, gelang dan anting di sisi kanan, kumis logam, warna jaket, dan cawat kulit kayu.','Museum Pusaka Nias: Nias customs','https://museum-nias.org/en/nias-customs/'),
S('Ukuran dan berat kalabubu.','Michael Backman Ltd: Nias kalabubu','https://www.michaelbackmanltd.com/object/nias-kalabubu/'),
S('Ukuran dan berat perisai.','Museum Metropolitan 36.25.648, lewat Wikimedia Commons','https://commons.wikimedia.org/wiki/File:Shield_MET_LC-36_25_648-001.jpg'),
S('Panjang pedang dan bola jimatnya.','Museum Pusaka Nias: tolögu','https://museum-nias.org/en/?artwork=sword-tologu'),
S('Ukuran bilah dan sarung pedang Nias Selatan.','Mandarin Mansion: South Nias belatu','https://mandarinmansion.com/item/later-south-nias-belatu'),
S('Bola jimat bertaring dan cawan susu formula di dalam salah satunya.','Mandarin Mansion: South Nias gari matuwa','https://mandarinmansion.com/item/south-nias-gari-matuwa'),
S('Susunan helm besi dan lapisan rotannya.','Wikipedia: Takula tofao','https://en.wikipedia.org/wiki/Takula_tofao'),
S('Sabuk tembaga dan panjang tombak. Catatan blog tanpa sumber.','Nias Pulau Wisata','http://niaspulauwisata.blogspot.com/2016/10/perhiasan-senjata-dan-pakaian-dalam.html'),
S('Perang di Lagundri dan sejarah Nias.','Museum Pusaka Nias: Nias history','https://museum-nias.org/en/nias-history/')]
z=dict(id='nias',nama='Prajurit Nias',tahun=1900,tempat='Nias Selatan, sekitar tahun 1900',sub='Nusantara',
 peta=dict(w='nusantara',x='Prajurit bangsawan Nias Selatan dengan rompi logam, helm berhias pohon hayat, dan perisai panjang.'),
 lambang='nias ono niha bawomataluo sumatera sumatra indonesia nusantara öröba oroba baru rompi logam metal vest takula tofao helm pohon hayat tree of life kalabubu kalung neck ring tologu balato pedang sword lasara rago jimat amulet baluse perisai shield toho tombak spear kumis moustache 1900',
 pembuka='Di Nias Selatan, prajurit bangsawan memakai rompi dari lembar logam, kadang dari kaleng minyak bekas.',
 bahan=B,urut=['cawat','jaket','sabuk','rompi','kalabubu','pedang','kumis','helm','perisai','tombak'],ikut=dict(gelang='kumis',anting='kumis',gigi='rompi',tengkuk='rompi',jimat='pedang'),tunda=[],
 datang=dict(cawat=[0,-.05,.30,1.05],jaket=[0,.45,.05,1.1],sabuk=[0,0,.30,1.08],rompi=[0,.46,.05,1.06],gigi=[0,.46,.05,1.06],tengkuk=[0,.46,.05,1.06],kalabubu=[0,.42,.08,1.05],pedang=[0,-.05,.34,1.02],jimat=[0,-.05,.34,1.02],kumis=[0,.0,.28,1.02],gelang=[-.24,-.05,.05,1.02],anting=[-.20,0,.05,1.02],helm=[0,.46,.05,1.05],perisai=[.35,.0,.15,1],tombak=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[2.05,99],braies=[.98,99]),dekat=[[6.02,8.02]],ruang=[[0,.45,.16],[8.4,.60,.45]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/nias/armour.json','w'),ensure_ascii=False)
