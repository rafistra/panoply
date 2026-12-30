# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/vendel'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana wol dan sepatu',0,'Celana wol yang sempit di betis, lalu sepatu kulit setinggi mata kaki.','Tidak ada celana atau sepatu yang tersisa di makam ini. Bentuk dan warnanya perkiraan kami.','Pakai celana',K),
L('Kemeja linen',1,'Kemeja tipis berlengan panjang di bawah mantel.','Mantel wol kasar di kulit. Kemeja di bawahnya masuk akal, tetapi tidak ditemukan di makam ini.','Pakai kemeja',K),
L('Mantel bersilang',2,'Mantel wol yang disilangkan di dada, dengan pita lebar di semua tepinya.','Prajurit bermantel seperti ini digambarkan pada pelat helm dari Vendel. Di badan model ini tidak ada baju rantai, karena tidak terbukti di makam 8.','Kenakan mantel',D),
L('Pelindung tulang kering',3,'Tujuh bilah besi di tiap kaki, diikat tali kulit. Rantai pendek menutup punggung kaki.','Bilah aslinya ditemukan di makam ini. Pakunya dari kuningan, dan sisa rantai masih melekat di ujung bawahnya.','Ikat pelindung kaki',T),
L('Sabuk',4,'Sabuk kulit yang menahan mantel dan pedang.','Bentuk sabuk dan gespernya perkiraan kami.','Kencangkan sabuk',K),
L('Pedang bercincin',5,'Pedang bermata dua dengan gagang berlapis emas. Dua cincin saling mengait di pangkalnya.','Cincin pada gagang adalah tanda kedudukan. Bilahnya di sini 75,5 cm, ukuran perkiraan.','Gantung pedang',D),
L('Pelindung lengan kanan',6,'Tujuh bilah besi dari siku ke pergelangan. Ujungnya berbentuk kepala hewan.','Hanya ada satu set untuk satu lengan. Mungkin untuk lengan kanan, karena lengan kiri sudah terlindung perisai.','Ikat pelindung lengan',T),
L('Helm berjambul',7,'Rangka besi yang seluruhnya ditutup lembaran perunggu berhias. Rantai menutup wajah sampai leher.','Hanya mata yang terlihat. Helm aslinya hancur di makam, lalu disusun kembali dari pecahannya.','Pakai helm',T),
L('Memegang tombak',8,'Tombak bermata besi panjang. Seluruhnya 2,3 m.','Tombak ada di makam ini, tetapi gagang kayunya sudah hilang. Panjangnya perkiraan.','Pegang tombak',D),
L('Perisai besar',9,'Papan kayu tipis berlapis kulit, bergaris tengah 110 cm, dengan banyak hiasan besi dan perunggu.','Dua perisai ada di makam ini. Letak hiasannya mengikuti perisai nomor 2 yang dipajang museum.','Angkat perisai',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tirai rantai',teks='Rantai digantung pada pita perunggu yang dilipat di tepi helm. Di depan, rantai menutup mulut dan leher.',keyakinan=T),
dict(nama='Jambul dan alis',teks='Jambul perunggu melintang dari dahi ke tengkuk. Alisnya berujung kepala burung.',keyakinan=T),
dict(nama='Pelindung mata dan hidung',teks='Besi berlapis lembaran perunggu berhias. Bentuk bagian hidungnya mengikuti tiruan modern.',keyakinan=D),
dict(nama='Pita beralur',teks='Pita perunggu menjepit tepi tiap lembaran, dan dipaku ke rangka besi.',keyakinan=T),
dict(nama='Lembaran perunggu',teks='Setipis kertas tebal, dengan hiasan timbul dari cetakan. Pola jalinan di sini buatan kami.',keyakinan=D),
dict(nama='Rangka besi',teks='Dua belas lempeng besi dan dua pita besi menjadi tulang helm ini.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Tidak ada lapisan yang tersisa. Kain ini perkiraan, karena besi tidak nyaman langsung di kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('hewan','Kepala hewan di dahi','Dari ujung jambul turun kepala hewan bermata bulat sampai ke pangkal hidung, di antara kedua alis.',T,('^kabuto_jambul',{'y':[-.02,.078],'z':[.10,.20]})),
b('jambul','Jambul','Punggung perunggu beralur miring dengan rusuk tipis di atasnya. Selain hiasan, jambul memperkuat bagian atas helm dari sabetan.',T,'^kabuto_jambul'),
b('alis','Alis perunggu','Alur miringnya menyerupai rambut alis. Kedua ujung luarnya berakhir sebagai kepala burung berparuh lengkung.',T,'^kabuto_alis'),
b('mata','Pelindung mata dan hidung','Menahan sabetan ke wajah tanpa menutup pandangan. Rantai digantung dari tepi bawahnya.',T,'^kabuto_mata'),
b('lembar','Lembaran perunggu','Lembaran tipis ditekan pada cetakan logam, jadi pola yang sama bisa diulang. Empat cetakan perunggu untuk hiasan helm ditemukan di Torslunda, Swedia.',T,'^kabuto_lembar'),
b('pita','Pita beralur','Pita-pita ini membagi helm menjadi kotak-kotak dan menahan tepi lembaran perunggu.',T,'^kabuto_pita'),
b('rangka','Rangka besi','Dua belas lempeng dan dua pita besi. Dari luar tidak terlihat, karena seluruhnya tertutup perunggu.',T,'^kabuto_rangka'),
b('tirai','Tirai rantai','Rantai masih melekat pada helm aslinya dan menggantung sampai menutup leher. Bersama rantainya, tinggi helm ini 46 cm.',T,'^kabuto_tirai'),
b('lapisan','Lapisan dalam','Kain tebal di dalam helm. Tidak ada sisanya pada temuan, jadi ini perkiraan.',K,'^kabuto_dalam'),
b('janggut','Janggut dan rambut','Tidak ada sisa jasad di makam 8, jadi wajah dan rambutnya perkiraan. Janggutnya tertutup saat helm dipakai.',K,'^janggut'),
b('rantai_tangan','Rantai punggung tangan','Ujung sempit tiap bilah berlubang dan memegang rantai. Sisa rantainya sedikit, jadi bentuk lembar ini tafsiran.',D,'^bilahlengan__rantai'),
b('lengan','Bilah lengan','Lima bilah melebar ke arah siku dan dua bilah sempit beralur. Panjang aslinya 23,5 sampai 27,5 cm.',T,'^bilahlengan'),
b('rantai_kaki','Rantai punggung kaki','Pecahan rantai masih menempel di ujung bawah bilah kaki. Panjang rantai aslinya tidak diketahui.',D,'^bilahkaki__rantai'),
b('bilah_kaki','Bilah kaki','Dua set, masing-masing tujuh bilah sepanjang kira-kira 33 sampai 38 cm. Paku kuningannya berbaris lima, tetapi hanya tiga baris yang memegang tali.',T,'^bilahkaki'),
b('pita_tenun','Pita tepi mantel','Pada pelat helm Vendel, tepi mantel digambar lebar dan berpola kotak. Pola belah ketupat dan warnanya di sini perkiraan.',D,'^mantel__pita_tenun'),
b('mantel','Mantel wol','Sisi kanan menutup sisi kiri, seperti pada gambar di pelat helm. Warna birunya perkiraan.',D,'^mantel'),
b('kemeja','Kemeja linen','Hanya terlihat di leher. Tidak ada sisanya di makam ini.',K,'^kemeja'),
b('cincin','Cincin pada gagang','Dua cincin yang saling mengait dipasang pada gagang pedang orang terkemuka. Mungkin tanda sumpah setia kepada penguasa.',D,('^pedang__emas',{'y':[-.50,-.30]})),
b('hulu','Gagang berlapis emas','Palangnya terdiri dari dua pelat logam yang mengapit lapisan tanduk. Bentuknya mengikuti pedang makam 8, tetapi sebagian ukurannya perkiraan.',D,'^pedang__(emas|tanduk|gagang)'),
b('pedang','Bilah pedang','Bermata dua, lurus, dan lebar. Panjang bilahnya di sini 75,5 cm. Ukuran bilah aslinya tidak kami temukan.',K,'^pedang'),
b('sarung','Sarung pedang','Kayu tipis berbalut kulit dengan mulut dan ujung logam. Bentuknya perkiraan.',K,'^sarung'),
b('sabuk','Sabuk','Sabuk kulit dengan gesper logam. Bentuknya perkiraan.',K,'^sabuk'),
b('mata_tombak','Mata tombak','Besi sepanjang 41 cm dengan rusuk di tengah, disarungkan ke gagang dan dipaku. Ukurannya perkiraan.',D,'^tombak__(baja|besi)'),
b('tombak','Gagang tombak','Kayu lurus setebal kira-kira 2,6 cm. Panjang seluruhnya perkiraan.',K,'^tombak'),
b('pegangan','Pegangan perisai','Kayu berlapis perunggu dengan kepala hewan di kedua ujungnya. Perisai digenggam satu tangan, tanpa tali di lengan.',T,'^perisai__kayu',('^perisai__emas',{'belakang':1})),
b('umbo','Tonjolan besi','Melindungi tangan di baliknya. Tepinya berlapis perunggu, dengan empat paku bulat dan cakram di puncaknya.',T,('^perisai__(besi|emas)',{'pusat':.085})),
b('hiasan','Hiasan besi dan perunggu','Dua belas hiasan mendatar berbentuk belah ketupat dan lima belas hiasan tepi. Selain indah, hiasan ini ikut mengikat papannya.',T,'^perisai__(emas|kuningan|muka_gelap)'),
b('perisai','Papan perisai','Pada perisai 1 dari makam yang sama, papannya pinus setebal hanya 5 mm, dengan kulit di kedua sisinya. Warna kulitnya perkiraan.',T,'^perisai'),
b('kaki','Sepatu kulit','Sepatu yang dijahit terbalik lalu dibalik. Bentuknya perkiraan dari sepatu masa yang lebih muda.',K,'^sepatu'),
b('celana','Celana wol','Sempit di betis supaya pelindung kaki terpasang rapat. Bentuk dan warnanya perkiraan.',K,'^celana')]
tur=dict(t=8,henti=[['hewan','Hewan apa yang ada di dahinya?',[0,.05,.12],.35,.06,.40,'Tidak pasti. Kepala panjang bermata bulat seperti ini sering disebut naga. Hewan yang saling menjalin adalah hiasan khas zaman Vendel.'],['tirai','Bagaimana ia bernapas?',[0,-.10,.11],.15,.02,.55,'Lewat rantainya. Cincin rantai berlubang, jadi udara tetap masuk. Hanya mata yang terbuka.'],['lengan','Kenapa hanya satu lengan yang dilindungi?',[-.29,-.62,.02],-1.1,.10,.62,'Karena hanya satu set yang ditemukan. Lengan yang lain memegang perisai besar.'],['pita_tenun','Dari mana bentuk mantelnya diketahui?',[.03,-.35,.12],-.25,.05,.70],['bilah_kaki','Apa yang menahan bilah kakinya?',[.18,-1.35,.03],.7,.08,.75]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='vendel_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana wol dan sepatu','','^(celana|sepatu)__',1,'Wol, kulit','Celana yang sempit di betis dan sepatu kulit setinggi mata kaki. Bentuknya perkiraan.',K,.35,.05),
iv('kemeja','pakaian','Kemeja linen','','^kemeja',2,'Linen','Kemeja tipis berlengan panjang di bawah mantel. Perkiraan.',K,.35,.05),
iv('mantel','pakaian','Mantel bersilang','','^mantel__',3,'Wol','Mantel yang disilangkan di dada dan bertepi pita lebar, seperti pada pelat helm dari Vendel.',D,.30,.05),
iv('bilah_kaki','zirah','Pelindung tulang kering','','^bilahkaki__',4,'Besi, kuningan, kulit','Tujuh bilah besi di tiap kaki, dengan paku kuningan dan rantai di ujung bawahnya.',T,.45,.10),
iv('sabuk','pakaian','Sabuk','','^sabuk__',5,'Kulit, perunggu','Sabuk kulit dengan gesper logam. Bentuknya perkiraan.',K,.25,.12),
iv('pedang','senjata','Pedang bercincin','','^pedang__',6,'Baja, perunggu berlapis emas','Pedang bermata dua. Dua cincin saling mengait pada pangkal gagangnya.',D,1.5,.1),
iv('sarung','senjata','Sarung pedang','','^sarung__',6,'Kayu, kulit, perunggu','Sarung kayu berbalut kulit dengan ujung logam. Bentuknya perkiraan.',K,1.5,.1),
iv('bilah_lengan','zirah','Pelindung lengan','','^bilahlengan__',7,'Besi, kuningan, kulit','Tujuh bilah besi untuk satu lengan bawah. Ujungnya berbentuk kepala hewan dan memegang rantai.',T,-1.2,.10),
iv('helm','helm','Helm Valsgärde 8','','helm',8,'Besi, perunggu','Rangka besi berlapis lembaran perunggu berhias, dengan jambul, pelindung mata, dan tirai rantai.',T,.40,.05),
iv('tombak','senjata','Tombak','','^tombak__',9,'Besi, kayu','Tombak sepanjang 2,3 m dengan mata besi 41 cm. Ukurannya perkiraan.',D,.0,.1,gulir=.75),
iv('perisai','senjata','Perisai besar','','^perisai__',10,'Kayu, kulit, besi, perunggu','Perisai bundar 110 cm dengan dua belas hiasan mendatar dan lima belas hiasan tepi.',T,.45,.05)]
banding=dict(
 semua=dict(isi='Prajurit kaya dari Uppland, Swedia, sekitar tahun 600, dari isi makam perahu Valsgärde 8.',kenapa='Perlengkapan semewah ini hanya milik kalangan atas. Kebanyakan prajurit mungkin hanya membawa tombak dan perisai.',t=10),
 helm=dict(isi='Rangka besi berlapis perunggu berhias, dengan tirai rantai yang menutup wajah.',kenapa='Helm ini melindungi hampir seluruh kepala, dan sekaligus memamerkan kedudukan pemiliknya.',t=8),
 badan=dict(isi='Mantel wol bersilang. Tidak ada pelindung besi di badan.',kenapa='Baju rantai tidak terbukti di makam ini. Badannya dilindungi perisai besar.',t=3),
 perisai=dict(isi='Perisai bundar 110 cm, digenggam di tengah.',kenapa='Papan tipis membuatnya tetap ringan. Hiasan besi dan tepinya menahan papan supaya tidak pecah.',t=10),
 kaki=dict(isi='Tujuh bilah besi di tiap tulang kering, dan rantai di punggung kaki.',kenapa='Tulang kering berada di bawah perisai, jadi mudah diserang.',t=4),
 senjata=dict(isi='Pedang bercincin dan tombak.',kenapa='Makam ini juga berisi kapak dan panah. Keduanya tidak ditampilkan di sini.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Helm Valsgärde 8: dua belas lempeng dan dua pita besi, seluruhnya berlapis lembaran perunggu, jambul dan alis perunggu, tirai rantai pada pita perunggu, ukuran 46 × 25 × 25 cm.','Museum Gustavianum lewat Alvin: helm Valsgärde 8','https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record%3A463486'),
S('Dua puluh satu bilah besi: ukuran, paku kuningan, tali kulit, sisa rantai, dan sejarah tafsirannya. Mantel pada pelat helm Vendel I dan XIV.','Julian Blaine, Faded Glory, skripsi Universitas Uppsala, 2023','https://uu.diva-portal.org/smash/get/diva2:1842155/FULLTEXT01.pdf'),
S('Perisai 2: dua belas hiasan mendatar, lima belas hiasan tepi, tonjolan berpelat perunggu, dan pegangan berkepala hewan.','Museum Gustavianum lewat Alvin: perisai 2','https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record%3A463394'),
S('Perisai 1: papan pinus 5 mm dengan kulit di kedua sisi dan tepi besi.','Museum Gustavianum lewat Alvin: perisai 1','https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record%3A470087'),
S('Cara menggantung rantai pada helm: pita perunggu dilipat, dengan kawat yang memegang cincin.','Projekt Forlǫg: Methods of mail suspension','https://sagy.vikingove.cz/methods-of-mail-suspension-used-on-early-medieval-european-helmets/'),
S('Ukuran tonjolan perisai dari Skandinavia dan daratan Eropa.','Projekt Forlǫg: Dimensions of shield bosses','https://sagy.vikingove.cz/en/dimensions-of-continental-and-scandinavian-shield-bosses/'),
S('Letak dan isi makam-makam perahu Valsgärde.','Universitas Uppsala: About Valsgärde','https://www.uu.se/en/research/the-viking-phenomenon/themes/boat-grave-culture/valsgarde-portal/about-valsgarde'),
S('Cara pemakaman dalam perahu di Valsgärde.','Scandinavian Archaeology: Welcome to Valsgärde','https://www.scandinavianarchaeology.com/welcome-to-valsgarde/'),
S('Kain dan hiasan tepi pakaian dari makam Valsgärde 5.','Journal of Nordic Archaeological Science: Valsgärde 5','https://publicera.kb.se/jonas/article/view/64507'),
S('Pedang bercincin dan artinya.','Wikipedia: Migration Period sword','https://en.wikipedia.org/wiki/Migration_Period_sword'),
S('Cetakan perunggu dari Torslunda untuk membuat lembaran hiasan helm.','Wikipedia: Torslunda plates','https://en.wikipedia.org/wiki/Torslunda_plates'),
S('Foto helm Valsgärde 8 dari beberapa sisi.','Wikimedia Commons: Valsgärde boat grave 8 helmet','https://commons.wikimedia.org/wiki/File:The_Vikings_Begin_47_-_warrior_helmet,_Valsg%C3%A4rde_boat_grave_8,_7th_century.jpg'),
S('Asal nama zaman Vendel, dan kelompok helm berjambul dari Vendel, Valsgärde, Ultuna, dan Sutton Hoo.','Swedish History Museum: 3D Vendel Helmets','https://historiska.se/en/explore-history/history-hub/3d-vendel-helmets/')]
z=dict(id='vendel',nama='Prajurit Vendel',tahun=600,tempat='Valsgärde, Swedia, sekitar 600',sub='Swedia',
 peta=dict(w='eropa',x='Prajurit dari makam perahu Valsgärde, dengan helm perunggu berjambul, bilah besi di lengan dan kaki, dan perisai besar.'),
 lambang='vendel valsgärde valsgarde uppland uppsala swedia sweden nordik norse skandinavia scandinavia prajurit warrior helm berjambul crest helmet perunggu bronze tirai rantai aventail bilah splint pelindung lengan kaki greaves vambrace pedang cincin ring sword kaftan mantel perisai shield tombak perahu boat grave',
 pembuka='Makam perahu nomor 8 di Valsgärde digali tahun 1936. Isinya helm, pedang, tombak, dua perisai, dan bilah besi untuk lengan dan kaki.',
 bahan=B,urut=['celana','kemeja','mantel','bilahkaki','sabuk','pedang','bilahlengan','helm','tombak','perisai'],ikut=dict(sepatu='celana',kemejabadan='kemeja',janggut='mantel',sarung='pedang'),tunda=['perisai'],
 datang=dict(celana=[0,-.25,.1,1.08],sepatu=[0,-.05,.25,1.05],kemeja=[0,.45,.05,1.1],kemejabadan=[0,.45,.05,1.1],mantel=[0,.45,.05,1.1],janggut=[0,.02,.12,1.02],bilahkaki=[0,.05,.28,1.05],sabuk=[0,0,.28,1.1],pedang=[.30,.02,.05,1],sarung=[.30,.02,.05,1],bilahlengan=[-.22,.03,.12,1.03],helm=[0,.46,.05,1.05],tombak=[-.35,0,.12,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(tubuh=[3.05,99],kemejabadan=[3.05,99],braies=[.98,99],janggut=[7.96,99]),dekat=[[7.02,8.02]],ruang=[[0,.45,.16],[7.4,.55,.36],[8.0,.55,.36],[8.4,.80,.84]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/vendel/armour.json','w'),ensure_ascii=False)
