# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/aztek'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Cawat katun',0,'Kain katun panjang yang dililit di pinggang dan dilewatkan di antara kaki.','Baju elang pada patung terbuka di bagian ini, jadi cawatnya tetap terlihat.','Pakai cawat',T),
L('Rompi katun tebal',1,'Rompi tanpa lengan dari kain yang diisi kapas, sampai pangkal paha.','Inilah pelindung tubuh yang sebenarnya. Sumber lama menyebut tebalnya satu setengah sampai dua jari, di model ini kami buat lebih tipis.','Pakai rompi',D),
L('Baju bulu elang',2,'Baju berlengan panjang yang seluruhnya tertutup bulu.','Bulunya dijahit pada kain dasar. Bentuk bulu dan batas bajunya mengikuti dua patung dari Rumah Elang.','Pakai baju elang',T),
L('Sayap',3,'Sepuluh bulu terbang panjang di belakang tiap lengan.','Jumlah sepuluh dihitung dari patungnya. Panjang bulunya perkiraan.','Pasang sayap',T),
L('Kaki elang',4,'Dua kaki burung besar tepat di bawah lutut, tiga jari di depan dan satu di belakang.','Bagian ini ada di kedua patung. Cara membuatnya dari kain dan bulu tidak kami temukan, jadi susunannya perkiraan.','Pasang kaki elang',D),
L('Sandal',5,'Sandal bertumit tertutup dengan tali yang diikat di mata kaki.','Patungnya memakai sandal seperti ini. Warna putih dan merahnya mengikuti sebuah kodeks.','Pakai sandal',T),
L('Sumbat bibir dan telinga',6,'Sumbat batu api di bawah bibir dan sumbat jet hitam di telinga.','Perhiasan seperti ini tercatat dalam daftar pakaian para kapten. Ukurannya perkiraan.','Pasang perhiasan',D),
L('Helm kepala elang',7,'Kepala elang dengan paruh terbuka lebar yang membingkai wajah.','Rangkanya bambu atau kayu berlapis bulu. Tujuan utamanya menakuti lawan, bukan menahan pukulan.','Pakai helm',D),
L('Perisai bulan sabit',8,'Perisai bundar 70 cm dari bambu, ditutup bulu dan diberi rumbai.','Pola dan warnanya mengikuti gambar di Kodeks Mendoza, ukurannya mengikuti empat perisai bulu yang masih ada. Memasangkannya dengan baju elang adalah pilihan kami.','Pegang perisai',D),
L('Mācuahuitl',9,'Pemukul kayu 84 cm dengan bilah obsidian di kedua sisinya.','Tidak ada yang asli tersisa. Ukurannya dari benda yang terbakar di Madrid pada 1884.','Pegang mācuahuitl',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Kepala berbulu',teks='Rangka ringan yang ditutup bulu sampai ke leher.',keyakinan=D),
dict(nama='Paruh atas',teks='Paruh besar yang melengkung, ujungnya hitam.',keyakinan=T),
dict(nama='Paruh bawah',teks='Lebih pendek dan lurus, terletak di bawah dagu.',keyakinan=T),
dict(nama='Bingkai mulut',teks='Tepi kuning di sekeliling wajah.',keyakinan=D),
dict(nama='Mata',teks='Mata lonjong di bawah tulang alis yang menonjol. Warnanya mengikuti elang emas.',keyakinan=D),
dict(nama='Lapisan katun',teks='Ganjalan supaya rangkanya tidak menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('paruh','Paruh','Paruhnya terbuka lebar, sama seperti pada patung. Wajah pemakainya terlihat di dalamnya.',T,'^kabuto_(paruh|paruhbawah|mulut)'),
b('mata','Mata','Patungnya bermata lonjong dengan tulang alis yang menonjol.',T,'^kabuto_mata'),
b('kepala','Kepala elang','Tidak ada helm elang asli yang tersisa. Bentuknya mengikuti patung, bahannya mengikuti catatan tentang helm sejenis.',D,'^kabuto_(kepala|dalam)'),
b('bibir','Sumbat bibir','Lubang kecil di bawah bibir menahan sumbat ini. Daftar lama menyebut satu dari batu api.',D,'^tentetl'),
b('telinga','Sumbat telinga','Dipasang di lubang cuping yang lebar. Bahannya jet, batu hitam yang mengilap.',D,'^nacochtli'),
b('sayap','Sayap','Sepuluh bulu di tiap lengan. Ujungnya membulat, seperti pada patung.',T,'^sayap'),
b('cakar','Kaki elang','Kaki burungnya keluar dari ujung baju, tepat di bawah lutut. Betis pemakainya tetap terbuka.',T,'^cakar'),
b('baju','Baju bulu','Patungnya kemungkinan menggambarkan elang emas, jadi kami memilih warna coklat tua.',D,'^baju'),
b('rompi','Rompi katun','Kapas yang tebal menahan panah dan bilah obsidian. Di sini hampir seluruhnya tertutup baju bulu.',D,'^ichcahuipilli'),
b('cawat','Cawat','Ujung depan dan belakangnya menggantung di antara kaki.',T,'^maxtlatl'),
b('rumbai','Rumbai perisai','Pada satu perisai asli, bulu di tepi bawahnya menggantung kira-kira 23 cm.',T,'^perisai__bulu'),
b('perisai','Perisai','Satu hiasan bulan sabit di atas dan tiga di bawah adalah pola yang disebut cuexyo. Bentuk itu hiasan hidung.',T,'^perisai'),
b('obsidian','Bilah obsidian','Kaca gunung api yang sangat tajam tetapi mudah pecah. Tujuh bilah per sisi adalah hitungan kami.',D,'^pedang__(obsidian|damar)'),
b('pedang','Mācuahuitl','Kayunya ek, selebar kira-kira tiga jari menurut saksi mata. Tali di pangkalnya melingkari pergelangan.',D,'^pedang'),
b('sandal','Sandal','Tali merahnya diikat di depan mata kaki dengan ujung yang panjang.',T,'^cactli')]
tur=dict(t=10,henti=[['paruh','Kenapa wajahnya ada di dalam paruh?',[0,.02,.12],.35,.05,.60],['sayap','Bisakah sayap ini dipakai bertarung?',[-.32,-.50,-.10],-2.3,.10,1.0,'Kami tidak tahu. Baju elang muncul di gambar perang dan di gambar upacara. Satu kapten pada 1521 tercatat bertempur dengan baju setengah elang, setengah jaguar.'],['cakar','Kenapa ada cakar di lututnya?',[.16,-1.22,.06],.45,.08,.70],['perisai','Dari apa perisai ini dibuat?',[.33,-.50,.34],.55,.06,1.0],['obsidian','Seberapa tajam senjata ini?',[-.46,-.12,.38],-.25,.05,.75]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='aztek_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('cawat','pakaian','Cawat Mexica','māxtlatl','^maxtlatl__',1,'Katun','Kain lilit putih dengan ujung berumbai.',T,.25,.05),
iv('rompi','zirah','Rompi katun tebal','ichcahuīpīlli','^ichcahuipilli__',2,'Katun, kulit','Rompi berisi kapas yang dijahit berpola ketupat.',D,.4,.08),
iv('baju','zirah','Baju bulu elang','tlahuiztli','^baju__',3,'Bulu burung, kain','Baju prajurit yang menutup badan, lengan, dan paha.',T,.45,.08),
iv('sayap','zirah','Sayap elang','','^sayap__',4,'Bulu burung','Dua puluh bulu terbang dengan satu baris bulu penutup.',T,2.6,.05),
iv('cakar','zirah','Kaki elang','','^cakar__',5,'Bulu, kulit, kayu','Kaki burung berjari empat untuk dipasang di bawah lutut.',D,.45,.10),
iv('sandal','pakaian','Sandal Mexica','cactli','^cactli__',6,'Serat, katun, tali','Sandal bertumit putih dengan tali merah.',T,.6,.25),
iv('perhiasan','pakaian','Sumbat bibir dan telinga','tēntetl, nacochtli','^(tentetl|nacochtli)__',7,'Batu api, jet','Perhiasan kecil yang dipasang pada lubang di kulit.',D,.35,.05),
iv('helm','helm','Helm kepala elang','','helm',8,'Bambu atau kayu, bulu, katun','Kepala elang dengan paruh terbuka.',D,.45,.05),
iv('perisai','senjata','Perisai cuexyo','chīmalli','^perisai__',9,'Bambu, kulit, bulu','Perisai bundar 70 cm dengan empat bulan sabit.',D,.3,.05),
iv('macuahuitl','senjata','Mācuahuitl','mācuahuitl','^pedang__',10,'Kayu ek, obsidian, damar','Pemukul pipih berbilah obsidian, panjangnya 84 cm.',D,.3,.02)]
banding=dict(
 semua=dict(isi='Prajurit elang Mexica di Tenochtitlan sekitar tahun 1519.',kenapa='Bajunya meniru elang dari kepala sampai lutut. Pakaian seperti ini menunjukkan jasa pemakainya di perang.',t=10),
 helm=dict(isi='Kepala elang dari rangka ringan dan bulu.',kenapa='Tujuan utamanya menakuti lawan. Kepala hanya terlindung sedikit.',t=8),
 badan=dict(isi='Rompi kapas tebal di bawah baju bulu.',kenapa='Kapas ringan dan sejuk, dan cukup kuat melawan senjata berujung batu.',t=3),
 perisai=dict(isi='Perisai bundar dari bilah bambu dan kulit.',kenapa='Empat perisai bulu yang tersisa beratnya tidak lebih dari 1,3 kg. Itu mungkin tanda pangkat, bukan perisai perang.',t=9),
 kaki=dict(isi='Paha tertutup bulu, betis terbuka, dan sandal.',kenapa='Patungnya juga memperlihatkan betis tanpa pelindung.',t=6),
 senjata=dict(isi='Mācuahuitl, pemukul kayu berbilah obsidian.',kenapa='Tepinya mengiris seperti pedang, dan bilah yang pecah bisa diganti.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Dua patung manusia elang: tinggi, sayap, kaki elang, sandal, dan perdebatan artinya.','Leonardo López Luján: Under the Sign of the Sun','https://www.mesoweb.com/es/articulos/sub/Under_the_Sign.pdf'),
S('Rumah Elang, upacara penutupan ruangnya, dan umur bangunannya.','Leonardo López Luján: The House of Eagles','https://www.mesoweb.com/es/articulos/sub/House_of_Eagles.pdf'),
S('Kapten yang bertempur dengan baju setengah elang, setengah jaguar pada 1521.','Kodeks Florentine, buku 12, bab 37','https://enl.wired-humanities.org/node/36283'),
S('Daftar pakaian dan perhiasan para kapten, dan bahan helmnya.','Thelma Sullivan 1972: The Arms and Insignia of the Mexica','https://nahuatl.historicas.unam.mx/index.php/ecn/article/view/78506'),
S('Rompi katun, baju perang, dan perisai. Dibaca dari salinan di situs lain.','Ross Hassig 1988: Aztec Warfare, hlm. 85-90','https://bhroberts.org/records/dMTmWh-0lZro9/ross_hassig_notes_that_the_aztecs_had_defensive_weapons_such_as_quilted_armor_helmets_and_shields'),
S('Pola dan warna perisai cuexyo di Kodeks Mendoza, folio 20v.','Visual Lexicon of Aztec Hieroglyphs: cuexyo','https://aztecglyphs.wired-humanities.org/content/cuexyo-mdz20v'),
S('Garis tengah empat perisai bulu yang masih ada.','Moreno Guzmán dan Filloy Nadal 2026: Oro y plumas','https://revistas.ucr.ac.cr/index.php/rantropologia/article/download/4854/20371'),
S('Pola cuexyo, bilah bambu, rumbai, berat, dan jumlah bulunya.','Filloy Nadal dan Moreno Guzmán 2019: Cuexyo chimalli','https://static1.squarespace.com/static/6148cc814957ab5ff0e98e85/t/619565a4f79a303b0d3c80fb/1637180838659/FILLOY+-+CUEXYO+CHIMALLI.pdf'),
S('Mācuahuitl di Madrid, kebakaran 1884, dan gambar di kodeks.','Helmut Nickel 1984: A Note on the macquauitl','https://journals.iai.spk-berlin.de/index.php/indiana/article/download/1740/1378/3698'),
S('Ukuran mācuahuitl, jarak bilah, dan uji dengan tiruannya.','Alfonso Garduño Arzave 2009: El macuahuitl','https://revistas.inah.gob.mx/index.php/arqueologia/article/download/3548/3432/5468'),
S('Cawat māxtlatl.','Online Nahuatl Dictionary: maxtlatl','https://nahuatl.wired-humanities.org/content/maxtlatl'),
S('Sandal putih bertali merah di Kodeks Mendoza.','Visual Lexicon of Aztec Hieroglyphs: cactli','https://aztecglyphs.wired-humanities.org/content/cactli-mdz66r'),
S('Arti kata tlahuiztli.','Online Nahuatl Dictionary: tlahuiztli','https://nahuatl.wired-humanities.org/content/tlahuiztli')]
z=dict(id='aztek',nama='Prajurit Elang Aztek',tahun=1519,tempat='Tenochtitlan, sekitar tahun 1519',sub='Mexica',
 peta=dict(w='meksiko',x='Prajurit elang Mexica dengan baju bulu, perisai bundar, dan pemukul berbilah obsidian.'),
 lambang='aztec aztek mexica tenochtitlan meksiko mexico amerika america elang eagle warrior cuauhtli cuāuhtli bulu feather tlahuiztli ichcahuipilli ichcahuīpīlli katun cotton chimalli chīmalli cuexyo perisai shield macuahuitl mācuahuitl obsidian maxtlatl cactli templo mayor 1519',
 pembuka='Di Tenochtitlan, prajurit elang memakai baju bulu dengan sayap, cakar, dan kepala elang.',
 bahan=B,urut=['maxtlatl','ichcahuipilli','baju','sayap','cakar','cactli','tentetl','helm','perisai','pedang'],ikut=dict(nacochtli='tentetl'),tunda=[],
 datang=dict(maxtlatl=[0,-.05,.30,1.05],ichcahuipilli=[0,.45,.05,1.1],baju=[0,.45,.05,1.1],sayap=[0,.05,-.35,1.02],cakar=[0,-.10,.30,1.05],cactli=[0,-.02,.25,1.02],tentetl=[0,0,.25,1.02],nacochtli=[0,0,.25,1.02],helm=[0,.46,.05,1.05],perisai=[.35,.0,.15,1],pedang=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[3.05,99],braies=[.98,99],ichcahuipilli=[3.05,99]),dekat=[[6.02,8.02]],ruang=[[0,.45,.16],[8.4,.60,.45]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/aztek/armour.json','w'),ensure_ascii=False)
