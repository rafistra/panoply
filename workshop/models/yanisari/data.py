# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/yanisari'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Kemeja dan celana selutut',0,'Kemeja longgar, celana selutut, kain betis, dan sepatu rendah.','Yanisari kebanyakan memakai celana selutut dengan kain betis terpisah. Warna sepatu prajurit biasa tidak tercatat.','Kenakan kemeja',D),
L('Dolama biru',1,'Jubah wol biru berkancing. Ujung depannya disingsingkan.','Nicolay melihat Yanisari berbaju wol biru di Istanbul pada 1551. Lukisan perang memperlihatkan ujung jubah yang disingsingkan.','Kenakan dolama',D),
L('Ikat pinggang',2,'Kain panjang yang dililit, tempat belati dan kapak kecil.','Belati dan kapak kecil disebut Nicolay. Ujung kain berumbai menggantung di kiri. Polanya perkiraan.','Lilitkan kainnya',T),
L('Pedang kilij',3,'Pedang melengkung dengan sarung kulit hitam.','Ukurannya mengikuti kilij dari sekitar 1550 di Wina, 93,5 cm. Milik prajurit biasa dibuat jauh lebih sederhana.','Gantungkan pedang',T),
L('Tanduk mesiu dan kantong peluru',4,'Wadah mesiu dari tanduk dan kantong kulit untuk peluru.','Penembak pasti membawa mesiu dan peluru, tetapi bentuk wadahnya pada 1530 belum terbukti.','Sandang mesiu',K),
L('Börk',5,'Topi kempa putih yang terlipat sampai bahu.','Topi ini menggantikan helm. Ukurannya mengikuti topi di Wina dari sekitar 1550, tingginya 52 cm.','Pakai börk',T),
L('Senapan sumbu',6,'Senapan sepanjang 125 cm yang disulut dengan tali membara.','Belum semua Yanisari bersenapan pada 1530. Senapan dari tahun itu belum ditemukan, jadi bentuknya perkiraan.','Pegang senapan',D)]
bongkar=[dict(nama='Topi utuh',teks='Geser untuk membongkar topinya.'),
dict(nama='Sehelai bulu',teks='Menurut Nicolay, bulu adalah tanda bagi prajurit yang sudah berjasa.',keyakinan=T),
dict(nama='Tabung untuk bulu',teks='Perak bersepuh emas dengan batu berwarna. Tabung di Wina tingginya 11 cm.',keyakinan=T),
dict(nama='Pita dahi emas',teks='Anyaman benang emas di dahi. Lebar dan polanya perkiraan.',keyakinan=T),
dict(nama='Topi kempa',teks='Kempa putih halus. Bagian atasnya jatuh ke punggung dan menutup tengkuk.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('bork','Topi börk','Topi putih membedakan Yanisari dari pasukan lain, bahkan dari jauh.',T,'^kabuto_bork'),
b('pita','Pita dahi emas','Nicolay menyebut pita tenunan emas di sekeliling kepala.',T,'^kabuto_pita'),
b('tabung','Tabung untuk bulu','Pada abad ke-19 prajurit dikatakan menaruh sendok di sini. Untuk tahun 1530 hal itu belum terbukti.',T,'^kabuto_(tabung|bulu)'),
b('dolama','Dolama','Kain wolnya dibagikan dua kali setahun. Gambar lain juga memperlihatkan warna merah dan hijau.',D,'^dolama'),
b('kemeja','Kemeja','Lengan kemejanya yang longgar terlihat di bawah lengan pendek dolama.',D,'^kemeja'),
b('celana','Celana dan kain betis','Kain betis menjaga kaki dari duri dan lumpur saat berbaris jauh.',D,'^(celana|betis)'),
b('sepatu','Sepatu rendah','Daftar harga pasar dari awal abad ke-16 menyebut “sepatu Yanisari”.',D,'^sepatu'),
b('kusak','Ikat pinggang','Kain ini juga menjadi tempat menyelipkan barang.',T,'^kusak'),
b('belati','Belati','Disebut Nicolay. Kami memilih bentuk yang sederhana.',T,'^belati'),
b('kapak','Kapak kecil','Berguna untuk bertarung, memotong kayu, dan membuka jalan.',T,'^kapak'),
b('kilij','Kilij','Melebar sedikit di dekat ujung, jadi tebasannya lebih berat.',T,'^kilij'),
b('mesiu','Wadah mesiu','Tanduk tidak mudah basah dan tidak memercikkan api.',K,'^mesiu'),
b('tufek','Senapan sumbu','Disebut tüfek. Penjepit besinya menurunkan tali membara ke mangkuk mesiu.',D,'^tufek')]
tur=dict(t=7,henti=[['bork','Kenapa topinya jatuh ke belakang?',[0,.20,.10],.7,.05,.8,'Kempanya dibuat panjang lalu dilipat. Bagian yang menggantung menutup tengkuk.'],['tabung','Apa yang ada di dahinya?',[0,.10,.16],.15,.05,.5,'Tabung untuk bulu. Batunya merah dan biru kehijauan, dan menurut Nicolay harganya tidak tinggi.'],['dolama','Kenapa depan jubahnya terangkat?',[0,-.95,.25],.2,.02,1.1,'Supaya kakinya bebas melangkah. Ujungnya ditarik ke atas lalu diselipkan di pinggang.'],['tufek','Bagaimana senapan ini menyala?',[-.33,-1.15,.25],-.8,.05,1.0]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='yanisari_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('kemeja','pakaian','Kemeja dan celana Yanisari','','^(kemeja|kemejadalam|celana|betis|sepatu)__',1,'Linen, wol, kulit','Pakaian dalam dengan celana selutut dan sepatu rendah.',D,.2,.08),
iv('dolama','pakaian','Dolama Yanisari','dolama','^dolama__',2,'Wol, kuningan','Jubah wol biru dengan ujung depan disingsingkan.',D,.3,.08),
iv('sabuk','pakaian','Ikat pinggang Yanisari','kuşak','^(kusak|belati|kapak)__',3,'Katun, besi, kayu','Kain lilit dengan belati dan kapak kecil.',T,.3,.08),
iv('kilij','senjata','Kilij Yanisari','kılıç','^kilij__',4,'Baja, kulit','Pedang melengkung tanpa hiasan mahal.',T,1.1,.05),
iv('mesiu','senjata','Tanduk mesiu Yanisari','','^mesiu__',5,'Tanduk, kulit, kuningan','Wadah mesiu dan kantong peluru di tali silang.',K,-.6,.05),
iv('helm','helm','Börk Yanisari','ak börk','helm',6,'Kempa, emas, perak','Topi kempa putih yang jatuh ke punggung.',T,.9,.08),
iv('tufek','senjata','Senapan sumbu Yanisari','tüfek','^tufek__',7,'Besi, kayu, kuningan','Senapan sumbu sepanjang 125 cm.',D,1.2,.05)]
banding=dict(
 semua=dict(isi='Prajurit berjalan kaki tanpa zirah.',kenapa='Pada 1551 Nicolay menulis bahwa mereka memakai topi kempa, bukan helm dan zirah dada.',t=7),
 helm=dict(isi='Topi kempa putih, bukan helm.',kenapa='Topi ini tanda kesatuan. Ia tidak menahan pedang atau peluru.',t=6),
 badan=dict(isi='Jubah wol biru dan ikat pinggang kain.',kenapa='Ringan untuk berjalan jauh dan menembak dari balik parit.',t=3),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Kedua tangannya dipakai untuk mengisi dan menembakkan senapan.',t=7),
 kaki=dict(isi='Celana selutut, kain betis, dan sepatu rendah.',kenapa='Pakaian untuk berjalan kaki, bukan untuk berkuda.',t=2),
 senjata=dict(isi='Senapan sumbu, kilij, belati, dan kapak.',kenapa='Busur masih dipakai pada 1530, terutama oleh pengawal sultan.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Topi putih, baju biru, kapak, belati, dan senapan pada 1551.','Nicolas de Nicolay, terjemahan Reyhanlı','https://erdem.gov.tr/tam-metin-pdf/813/tur'),
S('Bagian topi, celana, ikat pinggang, dan ujung jubah.','Boşdurmaz dan Avcı, 2024: pakaian Yanisari','https://dergipark.org.tr/tr/download/article-file/4478646'),
S('Ukuran topi Yanisari dari sekitar 1550.','Kunsthistorisches Museum, Wina: topi C 135f','https://www.khm.at/en/artworks/janitscharen-muetze-527132'),
S('Ukuran tabung bulu bertatah batu.','Kunsthistorisches Museum, Wina: tabung bulu','https://www.khm.at/en/artworks/federhuelse-mit-tuerkisen-547387'),
S('Ukuran kilij dari sekitar 1550.','Kunsthistorisches Museum, Wina: kilij A 1337','https://www.khm.at/en/artworks/saebel-mit-scheide-371717'),
S('Panjang dan cara kerja senapan sumbu Usmani.','Wikipedia: senapan sumbu Usmani','https://en.wikipedia.org/wiki/Ottoman_matchlock_musket'),
S('Jumlah pasukan dan usia anak yang diambil.','Wikipedia: Yanisari','https://en.wikipedia.org/wiki/Janissary')]
z=dict(id='yanisari',nama='Yanisari',tahun=1530,tempat='Istanbul, Kesultanan Usmani, sekitar tahun 1530',sub='Pasukan sultan berjalan kaki',
 peta=dict(w='turki',x='Prajurit sultan pada zaman Süleyman, dengan topi kempa putih, jubah biru, dan senapan sumbu.'),
 lambang='yanisari janissary yeniceri yeniçeri ottoman usmani suleiman suleyman istanbul bork börk topi felt cap tufek matchlock senapan kilij kilic pedang dolama kaftan devshirme vienna wina 1529 1530',
 pembuka='Ia ditakuti di seluruh Eropa, tetapi tidak memakai helm atau zirah. Yang dikenali orang justru topinya.',
 bahan=B,urut=['kemeja','dolama','kusak','kilij','mesiu','helm','tufek'],ikut=dict(celana='kemeja',betis='kemeja',sepatu='kemeja',kemejadalam='kemeja',belati='kusak',kapak='kusak'),tunda=[],
 datang=dict(kemeja=[0,.45,.05,1.1],kemejadalam=[0,.45,.05,1.1],celana=[0,-.10,.30,1.06],betis=[0,-.10,.30,1.06],sepatu=[0,-.05,.25,1.05],dolama=[0,.45,.12,1.10],kusak=[0,.05,.35,1.08],belati=[0,.05,.35,1.08],kapak=[0,.05,-.35,1.08],kilij=[.25,.05,.15,1],mesiu=[-.20,.05,.25,1],helm=[0,.46,.05,1.05],tufek=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],braies=[.98,99],kemejadalam=[1.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.12],[4.4,.50,.20],[5.4,.60,.20],[6.4,.60,.25]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/yanisari/armour.json','w'),ensure_ascii=False)
