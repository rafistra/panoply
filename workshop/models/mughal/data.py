# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/mughal'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana sempit dan sepatu',0,'Celana sutra yang berkerut di pergelangan kaki, lalu sepatu kulit berujung lengkung.','Celana seperti ini disebut churidar. Warnanya perkiraan kami.','Pakai celana',D),
L('Jama',1,'Baju panjang yang disilangkan di dada, dengan rok lebar sampai bawah lutut.','Orang Muslim mengikat jama di sisi kanan, orang Hindu di sisi kiri. Motif bunganya buatan kami.','Kenakan jama',D),
L('Baju rantai berpelat',2,'Baju rantai yang terbuka di depan, dengan empat pelat berlapis emas. Tiga tali menutupnya di dada.','Baju aslinya pernah menjadi milik Shah Jahan. Tanggal pada pelatnya setara dengan tahun 1632 atau 1633.','Kenakan baju rantai',T),
L('Selempang',3,'Kain panjang yang dililitkan di pinggang. Kedua ujungnya yang berhias menjuntai di depan.','Selempang ini disebut patka. Pada masa Mughal, kain seperti ini diikat di atas jama.','Lilitkan selempang',D),
L('Sarung pedang',4,'Sarung berbalut beludru dengan ujung logam, digantung di pinggul kiri.','Bentuk sarung dan tali gantungannya perkiraan kami.','Gantung sarung',K),
L('Pelindung lengan',5,'Pelat baja dari pergelangan sampai siku, dengan pelat kecil berengsel di sisi dalam.','Pelindung ini disebut dastana. Pasangan seperti ini sudah dipakai di India pada abad ke-16.','Pasang pelindung lengan',D),
L('Helm berantai',6,'Kubah baja rendah dengan pita emas. Tirai rantai menutup dahi, pipi, leher, dan bahu.','Kami meniru helm India abad ke-16 di Metropolitan Museum. Helm milik Shah Jahan sendiri tidak kami temukan.','Pakai helm',D),
L('Memegang talwar',7,'Pedang melengkung bermata satu, dengan cakram di pangkal gagangnya.','Panjang seluruhnya 86 cm. Ukuran ini perkiraan dari pedang India yang lebih muda.','Pegang talwar',D),
L('Perisai bundar',8,'Perisai kulit cembung bergaris tengah 52 cm, dengan lima tonjolan emas.','Perisai ini disebut dhal. Bahannya baja atau kulit, dan kulit badak yang paling dihargai.','Angkat perisai',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tirai rantai',teks='Cincin besi dan kuningan disusun menjadi pola wajik. Rantainya terbuka persegi di depan wajah.',keyakinan=T),
dict(nama='Tabung bulu',teks='Dua tabung di depan helm memegang bulu. Tabungnya ada pada helm asli, sedangkan bulunya perkiraan.',keyakinan=D),
dict(nama='Pelindung hidung',teks='Batang ini bisa digeser turun untuk melindungi hidung. Di sini batangnya terangkat, seperti saat dipajang di museum.',keyakinan=T),
dict(nama='Rumah batang dan duri',teks='Rumah logam menahan batang pelindung hidung. Di puncak helm berdiri duri baja yang runcing.',keyakinan=T),
dict(nama='Pita emas',teks='Pita berhias ini mengelilingi tepi helm. Cincin kecil di bawahnya memegang tirai rantai.',keyakinan=T),
dict(nama='Kubah baja',teks='Kubahnya rendah dan bulat, dengan sulur timbul. Pola sulurnya kami sederhanakan.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Kain tebal dan bantalan di dalam helm. Bagian ini perkiraan kami.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('hidung','Pelindung hidung','Batang geser dengan ujung berbentuk daun. Saat bertempur batang ini diturunkan ke depan hidung.',T,'^kabuto_(hidung|rumah)'),
b('bulu','Bulu','Tabung emasnya ada pada helm asli, tetapi kosong. Bulu hitam di sini perkiraan kami.',D,'^kabuto_bulu'),
b('duri','Duri puncak','Duri baja bersegi empat di atas kerah emas.',T,'^kabuto_duri'),
b('dahi','Pita emas','Pita berhias di tepi helm. Cincin di bawahnya memegang tirai rantai.',T,'^kabuto_dahi'),
b('kubah','Kubah baja','Garis tengahnya kira-kira 20 kali 22 cm. Tingginya rendah, jauh lebih datar daripada helm Persia yang runcing.',T,'^kabuto_kubah'),
b('tirai','Tirai rantai','Campuran cincin besi dan kuningan membuat pola wajik tanpa cat. Keempat ujungnya lancip, dua di depan dan dua di belakang.',T,'^kabuto_tirai'),
b('lapisan','Lapisan dalam','Kain tebal yang menahan helm tetap pas di kepala. Perkiraan.',K,'^kabuto_dalam'),
b('janggut','Janggut dan rambut','Pada lukisan istana, banyak bangsawan Mughal berjanggut. Bentuknya di sini perkiraan.',K,'^janggut'),
b('ikan','Gesper ikan','Gesper pada baju aslinya juga berbentuk ikan. Bentuk ini mungkin dianggap membawa keberuntungan.',T,('^pelat__emas',),'^pelat__tali_kulit'),
b('pelat_depan','Pelat dada','Dua pelat besi berlapis emas, masing-masing kira-kira 18 kali 25 cm. Hiasannya ditoreh sampai besi gelapnya terlihat.',T,'^pelat__(pelat_depan|besi)'),
b('pelat_samping','Pelat samping','Melindungi rusuk di bawah lengan. Tepi atasnya melengkung supaya lengan bebas bergerak.',T,'^pelat__pelat_samping'),
b('rantai','Baju rantai','Rantainya lebih tua daripada pelatnya, mungkin dari abad ke-15. Pada tiap cincin asli tercap beberapa nama Tuhan.',T,'^(baju|lenganr)'),
b('ujung_patka','Ujung selempang','Bagian yang berhias selalu diperlihatkan di depan. Baris bunga besar meniru gaya zaman Shah Jahan.',D,'^selempang__(selempang|benang)'),
b('selempang','Selempang','Kain panjang yang dililitkan beberapa kali di pinggang.',D,'^selempang'),
b('penutup_tangan','Penutup punggung tangan','Beludru berlapis yang menyambung dari pelat ke tangan. Bentuknya tafsiran dari pasangan yang lebih muda.',D,'^dastana__(beludru|sulam_tangan)'),
b('lengan','Pelindung lengan','Pelat luarnya membulat di siku. Pelat dalam terbuka dengan engsel, lalu dikunci dengan dua gesper.',T,'^dastana'),
b('pelisir','Tepi jama','Pita emas di tepi baju menunjukkan arah lipatannya. Pita berbunga di ujung rok buatan kami.',K,'^jama__(pelisir|pita_bunga)'),
b('jama','Jama','Badannya pas dan roknya lebar. Dibuat dari katun tipis atau sutra, sering dengan motif bunga kecil.',D,'^jama'),
b('gagang','Gagang talwar','Cakram di pangkal menahan tangan supaya tidak tergelincir. Palangnya pendek dengan ujung membulat.',D,'^pedang__emas'),
b('bilah','Bilah talwar','Lengkungnya cocok untuk menyabet. Panjang bilahnya di sini 78 cm.',D,'^pedang'),
b('sarung','Sarung pedang','Kayu tipis berbalut beludru, dengan logam di mulut dan ujungnya. Bentuknya perkiraan.',K,'^sarung'),
b('tonjolan','Tonjolan emas','Empat tonjolan menutup ujung cincin pegangan di sisi belakang. Yang kelima di tengah hanya hiasan.',D,('^perisai__emas',{'pusat':.12})),
b('pegangan','Pegangan perisai','Dua tali digenggam menjadi satu. Bantalan kain menahan buku jari dari benturan.',D,'^perisai__(tali_pegangan|lapis|besi)'),
b('perisai','Perisai kulit','Cembung supaya tombak dan pedang tergelincir. Warna dan hiasannya perkiraan.',D,'^perisai'),
b('kaki','Sepatu berujung lengkung','Kulit lunak dengan tepi bersulam. Hampir semua sepatu Mughal berujung lengkung.',D,'^sepatu'),
b('celana','Celana sempit','Kainnya sengaja dibuat lebih panjang daripada kaki, jadi berkerut di pergelangan.',D,'^celana')]
tur=dict(t=7,henti=[['pelat_depan','Tulisan apa yang ada di pelatnya?',[.07,-.46,.12],.25,.05,.55,'Pada baju aslinya tertulis ayat Al-Qur’an. Di model ini kami menggantinya dengan sulur bunga, supaya tidak ada tulisan suci yang salah.'],['ikan','Kenapa gespernya berbentuk ikan?',[.06,-.46,.13],-.35,.02,.34],['tirai','Apakah polanya dicat?',[.09,-.08,.03],.9,.05,.55,'Tidak. Pembuatnya merangkai cincin kuningan di antara cincin besi, satu demi satu.'],['hidung','Kenapa besi ini ada di dahinya?',[0,.05,.12],.40,.05,.42],['lengan','Bagaimana pelindung ini dipasang?',[.29,-.62,.02],1.0,.08,.62,'Lengan dimasukkan, pelat kecilnya ditutup, lalu dua gesper dikencangkan di pergelangan.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='mughal_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana sempit dan sepatu','','^(celana|sepatu)__',1,'Sutra, kulit','Celana yang berkerut di pergelangan dan sepatu berujung lengkung.',D,.35,.05),
iv('jama','pakaian','Jama','jama','^(jama|jamabadan)__',2,'Sutra atau katun','Baju silang berlengan panjang dengan rok lebar. Motif bunganya buatan kami.',D,.30,.05),
iv('baju','zirah','Baju rantai berpelat','','^(baju|lenganr|pelat)__',3,'Besi, baja, emas, kulit','Baju rantai dengan empat pelat berlapis emas, meniru baju yang pernah dimiliki Shah Jahan.',T,.30,.05),
iv('selempang','pakaian','Selempang','patka','^selempang__',4,'Sutra','Kain pinggang dengan dua ujung berbunga.',D,.20,.08),
iv('sarung','senjata','Sarung talwar','','^sarung__',5,'Kayu, beludru, logam','Sarung melengkung berbalut beludru. Bentuknya perkiraan.',K,1.5,.1),
iv('lengan','zirah','Pelindung lengan','dastana','^dastana__',6,'Baja, emas, beludru','Sepasang pelat dari pergelangan sampai siku, dengan pelat dalam berengsel.',D,.9,.10),
iv('helm','helm','Helm berantai Mughal','','helm',7,'Baja, besi, kuningan, emas','Kubah rendah dengan pita emas, pelindung hidung geser, dan tirai rantai berpola wajik.',D,.40,.05),
iv('pedang','senjata','Talwar','talwar','^pedang__',8,'Baja, emas','Pedang melengkung bermata satu dengan cakram di pangkal gagangnya.',D,.0,.1),
iv('perisai','senjata','Perisai bundar','dhal','^perisai__',9,'Kulit, emas','Perisai kulit cembung bergaris tengah 52 cm.',D,.45,.05)]
banding=dict(
 semua=dict(isi='Perwira tinggi Kekaisaran Mughal, sekitar tahun 1632, dengan baju yang meniru milik Shah Jahan.',kenapa='Zirah berlapis emas seperti ini barang mewah. Prajurit biasa memakai perlengkapan yang jauh lebih sederhana.',t=9),
 helm=dict(isi='Kubah baja rendah dengan tirai rantai dan pelindung hidung geser.',kenapa='Rantai melindungi leher dan bahu tanpa menahan gerak kepala. Angin juga tetap masuk.',t=7),
 badan=dict(isi='Baju rantai dengan dua pelat di dada dan dua di samping.',kenapa='Pelat menahan tusukan di bagian yang paling penting. Rantai di sekelilingnya membuat badan tetap lentur.',t=3),
 perisai=dict(isi='Perisai kulit bundar 52 cm, digenggam dengan dua tali.',kenapa='Ringan dan kecil, jadi mudah dipakai di atas kuda.',t=9),
 kaki=dict(isi='Hanya celana sutra dan sepatu kulit.',kenapa='Zirah kaki dari India memang ada, tetapi tidak ada yang tersisa bersama baju ini.',t=1),
 senjata=dict(isi='Talwar, pedang melengkung bermata satu.',kenapa='Prajurit Mughal juga memakai busur, tombak, dan belati. Semuanya tidak ditampilkan di sini.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Baju rantai berpelat Shah Jahan: tanggal 1042 H (1632–33), ukuran, berat 10,7 kg, ayat Al-Qur’an pada pelat, hadiah dari Saif Khan, rantai yang lebih tua, dan gesper ikan.','Metropolitan Museum of Art: Shirt of Mail and Plate of Emperor Shah Jahan','https://www.metmuseum.org/art/collection/search/35633'),
S('Helm India abad ke-16: kubah, pita emas, duri, dua tabung bulu, pelindung hidung geser, dan tirai rantai besi dan kuningan.','Metropolitan Museum of Art: helm 36.25.68','https://www.metmuseum.org/art/collection/search/24004'),
S('Helm dan sepasang pelindung lengan dari India, abad ke-16.','Metropolitan Museum of Art: helm dan pelindung lengan 36.25.60','https://www.metmuseum.org/art/collection/search/32112'),
S('Pelindung lengan abad ke-18 dengan penutup tangan dari beludru dan sutra.','Metropolitan Museum of Art: pelindung lengan','https://www.metmuseum.org/art/collection/search/24208'),
S('Bentuk pelindung lengan yang umum di Kekaisaran Mughal sejak abad ke-17.','Victoria and Albert Museum: Arm guard','https://collections.vam.ac.uk/item/O72429/arm-guard'),
S('Potongan jama, sisi ikatannya, rok, dan kainnya.','Sahapedia: The Jamas of Mughal India','https://www.sahapedia.org/the-jamas-of-mughal-india'),
S('Jama, celana sempit, selempang patka, dan sepatu.','Wikipedia: Mughal clothing','https://en.wikipedia.org/wiki/Mughal_clothing'),
S('Perisai dhal, bahan dan ukurannya, serta pedang dan senjata lain.','Wikipedia: Mughal weapons','https://en.wikipedia.org/wiki/Mughal_weapons'),
S('Pedang yang dikaitkan dengan Shah Jahan. Gagang peraknya lebih muda daripada bilahnya.','Sotheby’s: The World-Capturer','https://www.sothebys.com/en/buy/auction/2025/splendour-the-philippe-missillier-collection-of-islamic-arms-and-armour-l25219/the-world-capturer-sword-of-shah-jahan-blade-north'),
S('Zirah lain yang dikaitkan dengan kaisar Mughal, bertanggal 1581.','CSMVS Mumbai lewat Google Arts & Culture: Armour attributed to Akbar','https://artsandculture.google.com/asset/armour-attributed-to-akbar/FAF9KkiK2YUgnA')]
z=dict(id='mughal',nama='Perwira Mughal',tahun=1632,tempat='India Mughal, sekitar 1632',sub='India',
 peta=dict(w='india',x='Perwira tinggi Kekaisaran Mughal pada masa Shah Jahan, dengan baju rantai berpelat emas, helm bertirai rantai, talwar, dan perisai bundar.'),
 lambang='mughal moghul mogul india shah jahan akbar agra delhi perwira officer zirah berpelat baju rantai mail and plate zirah bagtar jama patka selempang sash dastana pelindung lengan vambrace talwar tulwar pedang melengkung sabre dhal perisai shield helm top tirai rantai aventail nasal bulu plume ikan fish emas gold',
 pembuka='Baju rantai berpelat emas ini meniru baju yang pernah dimiliki Kaisar Shah Jahan. Tanggal pada pelatnya setara dengan tahun 1632 atau 1633.',
 bahan=B,urut=['celana','jama','baju','selempang','sarung','dastana','helm','pedang','perisai'],ikut=dict(sepatu='celana',jamabadan='jama',janggut='jama',lenganr='baju',pelat='baju'),tunda=['perisai'],
 datang=dict(celana=[0,-.25,.1,1.08],sepatu=[0,-.05,.25,1.05],jama=[0,.45,.05,1.1],jamabadan=[0,.45,.05,1.1],janggut=[0,.02,.12,1.02],baju=[0,.45,.05,1.1],lenganr=[0,.45,.05,1.1],pelat=[0,.45,.05,1.1],selempang=[0,0,.28,1.1],sarung=[.30,.02,.05,1],dastana=[0,-.05,.25,1.03],helm=[0,.46,.05,1.05],pedang=[-.30,.10,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(tubuh=[2.05,99],jamabadan=[3.05,99],braies=[.98,99]),dekat=[[6.02,7.02]],ruang=[[0,.45,.16],[6.4,.55,.36],[7.0,.62,.50],[7.4,.80,.60]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/mughal/armour.json','w'),ensure_ascii=False)
