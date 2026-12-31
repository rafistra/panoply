# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/visby'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik dan kaus kaki wol',0,'Tunik wol merah sebatas lutut, kaus kaki wol panjang, dan sepatu kulit rendah.','Potongan kain wol ditemukan di kuburan massal. Warna dan guntingannya kami tafsirkan.','Pakai tunik',D),
L('Jaket tebal',1,'Jaket linen berlapis yang dijahit tegak. Tugasnya meredam pukulan.','Jaketnya tidak tersisa, karena kain mudah hancur di tanah. Bentuknya mengikuti gambar dari masa itu.','Pakai jaket tebal',D),
L('Tudung rantai',2,'Tudung dari cincin besi yang menutup kepala, dagu, dan leher.','Ujungnya persegi di dada dan punggung. Bagian itu masuk ke bawah baju berpelat.','Pakai tudung rantai',T),
L('Baju berpelat',3,'Baju kulit dengan pelat besi di sisi dalam. Dari luar hanya kepala pakunya yang terlihat.','Pelat yang bertumpuk menahan tebasan, tetapi badan masih bisa membungkuk.','Pasang baju berpelat',T),
L('Topi besi',4,'Topi besi berpinggir lebar yang diikat di bawah dagu.','Tidak ada helm di kuburan ini. Undang-undang Swedia saat itu menyebut topi besi, jadi kami memilihnya.','Pakai topi besi',D),
L('Sarung tangan berpelat',5,'Bilah besi kecil di tiap jari, pelat di punggung tangan, dan manset dari bilah panjang.','Dua puluh sarung tangan ditemukan. Jari yang terluka membuat orang tidak bisa memegang senjata.','Pakai sarung tangan',T),
L('Perisai',6,'Perisai kayu berujung runcing dengan dua tali kulit di belakangnya.','Tidak ada perisai yang tercatat di kuburan ini. Bentuk dan ukurannya tebakan kami.','Pegang perisai',K),
L('Kapak',7,'Kapak satu tangan bergagang kayu.','Undang-undang di Swedia meminta pedang atau kapak. Di kuburan ini hampir tidak ada senjata.','Pegang kapak',K)]
bongkar=[dict(nama='Topi utuh',teks='Geser untuk melihat susunan topi ini dari luar ke dalam.'),
dict(nama='Tali dagu',teks='Tali kulit dengan gesper kecil supaya topinya tidak lepas.',keyakinan=K),
dict(nama='Pinggir',teks='Pinggir lebar yang membelokkan pukulan dan panah dari atas.',keyakinan=D),
dict(nama='Pita silang',teks='Dua pita besi yang bersilangan di puncak. Pelatnya dipaku di balik pita ini.',keyakinan=D),
dict(nama='Kubah',teks='Empat pelat melengkung. Topi serupa ditemukan di Vestfold, Norwegia.',keyakinan=D),
dict(nama='Lapisan dalam',teks='Kain tebal supaya besinya tidak langsung menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('tali_dagu','Tali dagu','Tanpa tali, topi lebar mudah terlepas saat berlari.',K,'^kabuto_tali'),
b('pinggir','Pinggir topi','Pinggir ini melindungi wajah dan bahu dari atas, tetapi mata tetap bebas melihat.',D,'^kabuto_pinggir'),
b('kubah','Kubah topi','Beberapa pelat kecil lebih mudah ditempa daripada satu lembar besar.',D,'^kabuto_(kubah|pita|dalam)'),
b('tudung','Tudung rantai','Sekitar 185 tudung seperti ini dikenali dari kuburan massal. Pada satu pecahan masih ada rambut manusia.',T,'^tudung'),
b('gesper','Tali dan gesper','Bajunya menutup di tengah punggung. Pemakainya mungkin perlu dibantu orang lain.',T,'^zirah__(besi$|tali_kulit)'),
b('paku','Paku pelat','Tiap baris paku menahan satu pelat besi di balik kulit. Lima barisnya mendatar di perut.',T,'^zirah__paku'),
b('bahu','Pelat bahu','Pelat runcing ini hanya tergantung pada lidah pendek, jadi lengan bebas terangkat.',T,'^bahu'),
b('zirah','Baju berpelat','Dua puluh lima baju seperti ini ditemukan. Yang ini mengikuti nomor 1, dengan tujuh belas lidah kulit di tepi bawah.',T,'^zirah'),
b('sarung','Sarung tangan berpelat','Mansetnya dari kira-kira lima belas bilah panjang. Kami mengikuti sarung tangan nomor 3.',T,'^sarung'),
b('talip','Tali perisai','Tangan memegang satu tali, lengan bawah masuk ke gelang yang lain.',K,'^perisai__tali_kulit'),
b('perisai','Perisai','Kayu polos dengan pinggiran kulit. Kami tidak memberinya lambang karena pemiliknya tidak diketahui.',K,'^perisai'),
b('kapak','Kapak','Sebagian besar luka di tulang korban berasal dari pedang atau kapak. Itu senjata penyerangnya.',K,'^kapak'),
b('jaket','Jaket tebal','Lapisan ini menahan dorongan pukulan yang tidak bisa dihentikan pelat.',D,'^jaket'),
b('kaus','Kaus kaki wol','Dua kaki terpisah yang diikat ke pakaian dalam. Warnanya tebakan kami.',K,'^kaus'),
b('sepatu','Sepatu kulit','Sepatu rendah tanpa tumit. Bentuknya tebakan kami.',K,'^sepatu'),
b('tunik','Tunik wol','Museumnya di Stockholm membuat tiruan berwarna merah. Warna asli kainnya tidak kami temukan di sumber.',D,'^tunik')]
tur=dict(t=8,henti=[['paku','Di mana pelat besinya?',[0,-.50,.15],.35,.08,.65],['tudung','Seberapa kuat bukti tudung ini?',[0,-.10,.10],.30,.05,.45,'Sangat kuat. Sekitar 185 tudung dikenali, dan bentuknya hampir selalu sama. Pada satu pecahan masih ada rambut manusia di balik empat lapis kain.'],['pinggir','Apakah topi ini ditemukan di Visby?',[0,.08,.12],.40,.12,.50],['gesper','Bagaimana ia menutup bajunya?',[0,-.54,-.17],3.0,.08,.60],['sarung','Apakah jarinya masih bisa bergerak?',[-.42,-.62,.22],-.5,.12,.45]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='visby_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik wol merah','','^(tunik|kaus|sepatu)__',1,'Wol, kulit','Tunik sebatas lutut, kaus kaki wol panjang, dan sepatu kulit.',D,.35,.05),
iv('jaket','pakaian','Jaket tebal berjahit','','^jaket__',2,'Linen berlapis','Jaket yang dijahit tegak, dipakai di bawah rantai dan pelat.',D,.4,.08),
iv('tudung','zirah','Tudung rantai Visby','','^tudung__',3,'Cincin besi, linen','Tudung dengan ujung persegi di dada dan punggung.',T,.45,.05),
iv('zirah','zirah','Baju berpelat Visby','coat of plates','^(zirah|bahu)__',4,'Kulit, besi','Baju kulit dengan pelat besi di sisi dalam dan pelat runcing di bahu.',T,.4,.08),
iv('helm','helm','Topi besi berpinggir lebar','','helm',5,'Besi, kulit, kain','Empat pelat dan dua pita silang dengan pinggir lebar.',D,.5,.10),
iv('sarung','zirah','Sarung tangan berpelat Visby','','^sarung__',6,'Besi, kulit','Bilah kecil di jari, pelat di punggung tangan, dan manset berbilah.',T,.9,.10),
iv('perisai','senjata','Perisai kayu polos','','^perisai__',7,'Kayu, kulit, besi','Perisai runcing setinggi 60 cm tanpa lambang.',K,.4,.05),
iv('kapak','senjata','Kapak satu tangan','','^kapak__',8,'Besi, kayu','Kapak dengan gagang sepanjang 75 cm.',K,.2,.05)]
banding=dict(
 semua=dict(isi='Pembela kota Visby di Pulau Gotland pada 27 Juli 1361.',kenapa='Ia melawan pasukan Raja Denmark. Zirahnya campuran, tergantung barang yang ia punya.',t=8),
 helm=dict(isi='Topi besi di atas tudung rantai.',kenapa='Wajah tetap terbuka, jadi napas dan pandangan tidak terhalang.',t=5),
 badan=dict(isi='Pelat besi yang dipaku di balik baju kulit.',kenapa='Lebih murah daripada pelat utuh, tetapi menutup dada, perut, dan sebagian punggung.',t=4),
 perisai=dict(isi='Perisai kayu berujung runcing.',kenapa='Perisai menutup badan bagian bawah dan kaki yang tidak berpelat.',t=7),
 kaki=dict(isi='Kaus kaki wol tanpa zirah.',kenapa='Di kuburan massal hampir tidak ada zirah kaki. Banyak luka justru mengenai tungkai.',t=1),
 senjata=dict(isi='Kapak satu tangan.',kenapa='Kapak murah, dan banyak orang sudah terbiasa memakainya.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Jenis dan jumlah baju berpelat, foto zirah nomor 1 dan sarung tangan nomor 3, serta undang-undang tentang senjata.','Brobäck Alnehill: De järnklädda stupade (2022)','https://uu.diva-portal.org/smash/get/diva2:1679903/FULLTEXT01.pdf'),
S('Kulit penutup baju berpelat dan sisa kain di baliknya.','Museum Sejarah Swedia: Armour and gloves','https://massakern.historiska.se/?p=541&lang=en'),
S('Bentuk tudung, wol di dalamnya, dan rambut manusia pada satu pecahan.','Museum Sejarah Swedia: Chain-mail hood and shirt','https://massakern.historiska.se/?p=539&lang=en'),
S('Ujung persegi tudung dan sisa linen.','Hellman: The coifs from Visby','http://www.djurfeldt.com/patrik/cupps.html'),
S('Kain wol dari kuburan massal dan tiruan tunik merah.','Museum Sejarah Swedia: Tunic','https://massakern.historiska.se/?p=537&lang=en'),
S('Jumlah luka tebas dan luka panah pada tulang korban.','Medievalists.net: Medieval battle injuries','https://www.medievalists.net/2024/03/medieval-battle-injuries/'),
S('Sarung tangan lain yang mirip dengan temuan Visby.','Heimer: Military Artefacts, Lund Archaeological Review','https://journals.lub.lu.se/lar/article/download/21801/19634/53226')]
z=dict(id='visby',nama='Pembela Visby',tahun=1361,tempat='Visby, Pulau Gotland, 27 Juli 1361',sub='Eropa',
 peta=dict(w='eropa',x='Pembela kota Visby dengan baju berpelat, tudung rantai, topi besi, dan sarung tangan berpelat.'),
 lambang='visby wisby gotland swedia sweden denmark valdemar atterdag 1361 coat of plates baju berpelat brigandine tudung rantai coif topi besi kettle hat sarung tangan gauntlet kuburan massal mass grave kapak axe korsbetningen',
 pembuka='Pada 27 Juli 1361 pasukan Denmark mengalahkan para pembela Visby. Korbannya dikubur bersama zirah mereka.',
 bahan=B,urut=['tunik','jaket','tudung','zirah','helm','sarung','perisai','kapak'],ikut=dict(kaus='tunik',sepatu='tunik',bahu='zirah'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],kaus=[0,-.05,.2,1.05],sepatu=[0,-.05,.25,1.05],jaket=[0,.45,.05,1.1],tudung=[0,.42,.05,1.05],zirah=[0,.48,.10,1.08],bahu=[0,.48,.10,1.08],helm=[0,.46,.05,1.05],sarung=[0,-.28,.12,1.02],perisai=[.35,.0,.15,1],kapak=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[1.05,99],braies=[.98,99]),dekat=[[4.02,5.02]],ruang=[[0,.38,.16],[6.4,.55,.42]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/visby/armour.json','w'),ensure_ascii=False)
