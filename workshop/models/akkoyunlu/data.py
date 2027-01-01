# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/akkoyunlu'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Kemeja dan jubah',0,'Jubah brokat setengah lengan di atas kemeja dan celana.','Utusan Venesia melihat jubah panjang setengah lengan dari sutra dan kain emas. Warna serta polanya perkiraan.','Kenakan jubah',D),
L('Pelindung kaki',1,'Rantai di paha, pelat di lutut dan tulang kering.','Pelindung paha dan lutut dari abad ke-15 masih ada di New York. Pelat tulang keringnya lebih dekat ke benda Usmani.','Ikat pelindung kaki',D),
L('Zirah lempeng persegi',2,'Lempeng persegi berhias emas dan perak di atas baju rantai.','Barbaro menulis bahwa zirah kuda raja terbuat dari lempeng kecil seperti ini, dan zirah penunggangnya sejenis.','Pakai zirah',D),
L('Pelindung lengan',3,'Satu pelat panjang dari siku sampai pergelangan.','Belum ada pelindung lengan yang pasti milik Ak Koyunlu. Bentuknya mengikuti contoh Usmani dari abad ke-16.','Ikat pelindung lengan',K),
L('Pedang lengkung',4,'Pedang sepanjang 92 cm dengan lengkung ringan.','Penelitian tentang senjata mereka menyebut pedang sepanjang 85 sampai 100 cm. Ukuran di sini perkiraan.','Pasang pedang',D),
L('Helm sorban',5,'Helm baja beralur yang menggembung seperti sorban.','Satu helm di New York menyebut nama Sultan Yaʿqub, penguasa Ak Koyunlu dari 1478 sampai 1490.','Pakai helm',T),
L('Perisai sutra',6,'Perisai bundar dari rotan yang dililit benang sutra.','Contarini melihat perisai seperti ini pada tahun 1475. Lebar 57 cm mengikuti perisai yang lebih muda.','Angkat perisai',D),
L('Gada bersirip enam',7,'Gada besi dengan enam sirip di kepalanya.','Penulis sejarah istana, Khunji, menyebut gada berkelopak enam. Panjang 60 cm adalah perkiraan.','Pegang gada',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Pelindung hidung',teks='Batang besi yang bisa digeser naik. Bentuknya perkiraan.',keyakinan=K),
dict(nama='Mangkuk beralur',teks='Satu lembar baja, lebih lebar daripada kepala. Ukiran sulurnya kami gambar sendiri.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Ruangnya cukup untuk topi tebal atau sorban kecil.',keyakinan=D),
dict(nama='Tirai rantai',teks='Menutup pipi, leher, dan pundak. Panjangnya perkiraan.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('mangkuk','Mangkuk beralur','Alur membuat baja tipis lebih kaku. Sebagian helm sejenis permukaannya polos.',T,'^kabuto_(mangkuk|dalam)'),
b('hidung','Pelindung hidung','Helm sejenis di Roma sudah kehilangan pelindung hidungnya.',D,'^kabuto_hidung'),
b('tirai','Tirai rantai','Digantung di tepi helm, tetapi muka tetap terbuka.',D,'^kabuto_tirai'),
b('zirah','Lempeng persegi','Tiap lempeng kira-kira 6 cm. Rantai di antaranya membuat badan tetap bisa menekuk.',D,'^zirah'),
b('rantai','Baju rantai','Museum di Ingolstadt menyimpan baju rantai berlempeng dari tahun 1480 sampai 1500. Beratnya 13 kg.',D,'^rantai'),
b('jubah','Jubah brokat','Tabriz, ibu kota mereka, berada di jalur perdagangan sutra.',K,'^(jubah|kemeja)'),
b('lengan','Pelindung lengan','Diikat dengan dua tali kulit di sisi dalam.',K,'^lengan'),
b('kaki','Pelindung kaki','Penunggang kuda sering diserang dari bawah, jadi lututnya perlu baja.',D,'^kaki'),
b('bot','Bot merah','Kulit lunak memudahkan kaki masuk ke sanggurdi.',K,'^(bot|celana)'),
b('pedang','Pedang lengkung','Gagangnya sedikit menekuk dan palangnya lurus.',D,'^pedang'),
b('perisai','Perisai sutra','Lilitan benang sutra membentuk bintang dan sulur.',D,'^perisai'),
b('gada','Gada','Siripnya memusatkan pukulan pada garis yang sempit.',D,'^gada')]
tur=dict(t=8,henti=[['zirah','Kenapa lempengnya kecil?',[0,-.45,.17],.2,.05,.7,'Lempeng kecil lebih mudah mengikuti gerak badan. Lempeng yang rusak juga bisa diganti satu per satu.'],['mangkuk','Kenapa helmnya sebesar ini?',[0,.13,.12],.4,.05,.6,'Helm ini dipakai di atas topi tebal atau sorban kecil. Karena itu bentuknya menggembung.'],['hidung','Bisakah pelindung hidungnya digeser?',[0,.03,.14],.15,.03,.4],['perisai','Kenapa sutra dipakai untuk perisai?',[.40,-.42,.34],.7,.05,1.1,'Benang sutra kuat dan liat. Ia mengikat rotan supaya tidak pecah saat dipukul.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='akkoyunlu_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('jubah','pakaian','Jubah Ak Koyunlu','','^(jubah|jubahdalam|kemeja|kemejadalam|celana|bot)__',1,'Sutra, katun, kulit','Jubah brokat setengah lengan dengan kemeja, celana, dan bot.',D,.2,.08),
iv('kaki','zirah','Pelindung kaki Ak Koyunlu','','^kaki__',2,'Baja, rantai, kulit','Rantai berlempeng dengan pelat lutut dan tulang kering.',D,.4,.05),
iv('zirah','zirah','Zirah lempeng persegi','','^(rantai|zirah)__',3,'Baja, besi, emas','Lempeng persegi berhias di atas baju rantai.',D,.3,.08),
iv('lengan','zirah','Pelindung lengan Ak Koyunlu','','^lengan__',4,'Baja, kuningan, kulit','Satu pelat panjang untuk tiap lengan.',K,1.4,.05),
iv('pedang','senjata','Pedang Ak Koyunlu','','^pedang__',5,'Baja, perak, kulit','Pedang lengkung dengan sarung dan sabuknya.',D,1.1,.05),
iv('helm','helm','Helm sorban Ak Koyunlu','','helm',6,'Baja, perak, rantai','Helm beralur yang menggembung, dengan tirai rantai.',T,.5,.08),
iv('perisai','senjata','Perisai sutra Ak Koyunlu','kalkan','^perisai__',7,'Rotan, sutra, baja','Perisai bundar selebar 57 cm.',D,.9,.05),
iv('gada','senjata','Gada bersirip enam','','^gada__',8,'Besi, kuningan, kulit','Gada besi sepanjang 60 cm.',D,.5,.05)]
banding=dict(
 semua=dict(isi='Zirah berat untuk penunggang kuda Uzun Hasan.',kenapa='Lempeng dan rantai menutup hampir seluruh badan, dari kepala sampai tulang kering.',t=8),
 helm=dict(isi='Helm sorban beralur dengan tirai rantai.',kenapa='Cukup lebar untuk dipakai di atas topi tebal atau sorban kecil.',t=6),
 badan=dict(isi='Lempeng persegi di atas baju rantai.',kenapa='Lempeng menahan tusukan, dan rantai menutup sisi serta bahunya.',t=5),
 perisai=dict(isi='Perisai rotan berlilit sutra, 57 cm.',kenapa='Lebih ringan daripada perisai kayu atau baja yang sama besar.',t=8),
 kaki=dict(isi='Rantai, pelat lutut, dan pelat tulang kering.',kenapa='Kaki penunggang kuda mudah dijangkau oleh prajurit di bawahnya.',t=4),
 senjata=dict(isi='Pedang lengkung dan gada bersirip.',kenapa='Busur juga umum. Dari 23.076 orang di Fars pada 1476, 10.487 adalah pemanah.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Zirah lempeng persegi, jubah, dan perisai sutra.','Barbaro dan Contarini, 1473 sampai 1478','https://gutenberg.org/cache/epub/75292/pg75292-images.html'),
S('Helm yang menyebut nama Sultan Yaʿqub.','The Met: helm 04.3.211','https://www.metmuseum.org/art/collection/search/21977'),
S('Ukuran dan bentuk helm sorban, serta cap gudang senjata Usmani.','Palazzo Venezia, Roma: helm Turkoman','https://vive.cultura.gov.it/en/catalog/turkoman-helmet'),
S('Baju rantai berlempeng, 1480 sampai 1500.','Bayerisches Armeemuseum, Ingolstadt','https://bayern.museum-digital.de/pdf/object/3435.pdf?lang=de'),
S('Pedang, gada, dan jumlah pasukan di Fars.','Shiraliyev, 2025: senjata Ak Koyunlu','https://dergipark.org.tr/en/download/article-file/4560234'),
S('Pelindung paha dan lutut abad ke-15.','The Met: pelindung kaki','https://www.metmuseum.org/art/collection/search/32108')]
z=dict(id='akkoyunlu',nama='Penunggang Ak Koyunlu',tahun=1478,tempat='Tabriz dan Anatolia timur, sekitar tahun 1478',sub='Konfederasi Turkoman Ak Koyunlu',
 peta=dict(w='turki',x='Penunggang kuda berat dari zaman Uzun Hasan dan Yaʿqub, dengan helm sorban dan lempeng persegi berhias.'),
 lambang='akkoyunlu ak koyunlu aq qoyunlu white sheep domba putih uzun hasan yaqub tabriz turkoman turkmen turban helmet helm sorban mail plate rantai lempeng kalkan perisai gada mace sabre pedang otlukbeli 1473 barbaro',
 pembuka='Seorang Venesia menghitung pasukan ini dengan kacang di sakunya. Ia juga mencatat zirahnya: lempeng persegi kecil berhias emas dan perak.',
 bahan=B,urut=['kemeja','kaki','zirah','lengan','pedang','helm','perisai','gada'],ikut=dict(celana='kemeja',bot='kemeja',jubah='kemeja',kemejadalam='kemeja',jubahdalam='kemeja',rantai='zirah'),tunda=[],
 datang=dict(kemeja=[0,.45,.05,1.1],kemejadalam=[0,.45,.05,1.1],jubah=[0,.45,.10,1.1],jubahdalam=[0,.45,.10,1.1],celana=[0,-.10,.30,1.06],bot=[0,-.05,.25,1.05],kaki=[0,-.05,.30,1.06],rantai=[0,.45,.12,1.10],zirah=[0,.45,.12,1.10],lengan=[0,.05,.30,1.05],pedang=[.25,.05,.15,1],helm=[0,.46,.05,1.05],perisai=[.25,.05,.35,1],gada=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],braies=[.98,99],kemejadalam=[2.98,99],jubahdalam=[2.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.12],[4.4,.45,.20],[5.4,.50,.20],[6.4,.55,.45],[7.4,.55,.40]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/akkoyunlu/armour.json','w'),ensure_ascii=False)
