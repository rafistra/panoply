# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/kayan'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='kayan_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); H=lambda isi,kenapa,t:dict(isi=isi,kenapa=kenapa,t=t)
langkah=[
L('Cawat kulit kayu',0,'Lembaran kulit kayu yang dililit di pinggang, ditambah anting cincin besar.','Kulit kayu dipukul sampai lentur seperti kain. Ada juga cawat dari katun.','Pakai cawat',T),
L('Rompi berlapis',1,'Rompi tebal dengan jahitan kotak kecil dan tepi kain merah.','Inilah pelindung badannya. Isinya kapuk, dan jahitan rapat menjaga isi itu tetap di tempatnya.','Kenakan rompi',T),
L('Pedang di pinggang',2,'Pedang lurus dalam sarung kayu berukir, digantung dengan sabuk anyam.','Gagangnya bercabang dan berjumbai. Letaknya di sisi kiri adalah tafsiran untuk orang bertangan kanan.','Sandang pedang',D),
L('Mantel kulit berbulu',3,'Satu kulit binatang dengan lubang leher, dihias bulu dan belahan paruh enggang.','Mantel ini dipakai di luar rompi. Sisinya terbuka, jadi kedua lengan bebas.','Kenakan mantelnya',T),
L('Topi rotan berbulu',4,'Topi bulat dari rotan anyam, dengan beberapa bulu enggang di puncaknya.','Rotan ringan tetapi liat. Jumlah dan arah bulunya mengikuti foto lama, jadi masih tafsiran.','Pasang topinya',D),
L('Memegang tombak',5,'Tombak kayu panjang bermata besi, dengan ikatan rotan.','Tombak aslinya sepanjang 254 cm. Kami memendekkannya sedikit supaya muat di layar.','Pegang tombaknya',T),
L('Perisai kayu polos',6,'Perisai enam sisi setinggi 138 cm, dengan rusuk tegak di tengah.','Pita rotan di atas dan bawah mencegah kayunya terbelah. Perisai polos seperti ini dipakai saat bepergian.','Angkat perisainya',T)]
bongkar=[dict(nama='Topi utuh',teks='Geser untuk melihat susunan topi ini dari luar ke dalam.'),
dict(nama='Bulu',teks='Lima bulu enggang dan dua bulu tipis yang menancap di puncak.',keyakinan=D),
dict(nama='Topi rotan',teks='Mangkuk dari rotan anyam dengan tonjolan kecil di puncaknya.',keyakinan=T)]
bagian=[
b('bulutopi','Bulu topi','Bulu ekor enggang putih dengan satu pita hitam, ditambah dua bulu tipis.',D,'^kabuto_bulu'),
b('topi','Topi rotan','Anyaman kasar berbentuk mangkuk, tinggi kira-kira 18 cm. Museum memberi catatan bahwa asal Kayannya belum pasti.',T,'^kabuto_topi'),
b('anting','Anting cincin','Cincin tebal dari timah atau kuningan yang tergantung di cuping telinga.',T,'^anting'),
b('rambut','Rambut','Poni lurus pendek, pelipis dicukur, dan rambut belakang dibiarkan panjang.',T,'^rambut'),
b('paruh','Belahan paruh enggang','Dua pasang belahan melengkung di ujung mantel. Jenis enggangnya tidak kami sebut pasti.',T,'^mantel__paruh'),
b('bulupunggung','Bulu di punggung','Delapan bulu dalam dua baris, menggantung longgar.',T,'^bulu__'),
b('mantel','Mantel kulit','Museum mencatatnya sebagai kulit macan dahan. Hewan ini sekarang dilindungi, dan mantel aslinya berasal dari abad ke-19.',T,'^mantel'),
b('kancing','Kancing kerang','Sepasang kancing kerang di setinggi dada.',T,'^rompi__(kancing|pasak)'),
b('garis','Garis hias rompi','Garis biru tua dan kuning di atas tepi bawah.',T,'^rompi__garis'),
b('rompi','Rompi berlapis','Catatan lama menyebut rompi ini melindungi dari tusukan dan tebasan.',T,'^rompi'),
b('gagang','Gagang pedang','Bercabang seperti huruf T dan berjumbai rambut binatang.',T,'^pedang__(gading|serat_gelap|rambut)'),
b('pedang','Sarung dan sabuk','Dua bilah kayu diikat menjadi sarung, dengan ukiran sulur di muka luarnya.',T,'^pedang'),
b('cawat','Cawat','Cawat pembandingnya sepanjang 274 cm.',T,'^cawat'),
b('tombak','Tombak','Mata daunnya panjang, diikat dengan rotan.',T,'^tombak'),
b('perisai','Perisai polos','Benda aslinya 138 kali 39 cm. Kami sengaja memilih perisai polos, bukan yang berlukis.',T,'^perisai')]
tur=dict(t=6,henti=[['rompi','Bagian mana yang melindungi?',[0,-.50,.15],.4,.05,.62,'Rompi berlapis di bawah mantel. Kulit binatang dan bulunya lebih banyak berperan sebagai tanda kehormatan.'],['bulupunggung','Apa arti bulunya?',[0,-.42,-.16],2.7,.08,.75,'Menurut catatan lama, tidak semua orang boleh memakainya. Haknya berkaitan dengan keberanian dalam perang.'],['paruh','Apa yang melengkung di dadanya?',[0,-.42,.17],.25,.05,.48,'Belahan paruh burung enggang, dua di kiri dan dua di kanan.'],['gagang','Kenapa gagangnya bercabang?',[.20,-.52,.16],.9,.08,.45]])
inventaris=[
iv('cawat','pakaian','Cawat Kayan','','^(cawat|anting)__',1,'Kulit kayu','Lembaran kulit kayu yang dililit di pinggang.',T,.30,.05),
iv('rompi','zirah','Rompi berlapis Kayan','','^rompi__',2,'Katun, kapuk, kerang','Rompi tebal berjahit kotak. Benda pembandingnya 56 kali 47 cm.',T,.35,.08),
iv('pedang','senjata','Pedang Kayan','','^pedang__',3,'Besi, kayu, gading','Pedang lurus dengan gagang bercabang dan sarung berukir.',T,.8,.05),
iv('mantel','pakaian','Mantel perang Kayan','','^(mantel|bulu)__',4,'Kulit, bulu, kain','Mantel satu kulit dengan bulu enggang di punggung.',T,2.6,.08),
iv('topi','helm','Topi rotan Kayan','','helm',5,'Rotan, bulu','Topi rotan anyam berbentuk mangkuk dengan bulu enggang.',T,.75,.08),
iv('tombak','senjata','Tombak Kayan','','^tombak__',6,'Kayu, besi, rotan','Tombak panjang bermata daun.',T,.3,.05,gulir=.6),
iv('perisai','senjata','Perisai Kayan','','^perisai__',7,'Kayu, rotan','Perisai enam sisi yang polos, dengan pita rotan.',T,.55,.05)]
banding=dict(
 semua=H('Prajurit Kayan dari Sungai Mendalam, sekitar 1897.','Hampir semua benda pembandingnya dikumpulkan dari satu daerah sungai.',7),
 helm=H('Topi rotan anyam dengan bulu enggang.','Rotan meredam pukulan dan ringan dipakai.',5),
 badan=H('Rompi berlapis di bawah mantel kulit.','Rompi berisi kapuk menahan tusukan dan tebasan.',4),
 perisai=H('Perisai kayu 138 kali 39 cm.','Cukup tinggi untuk menutup badan dan paha.',7),
 kaki=H('Cawat dan kaki telanjang.','Cocok untuk hutan, sungai, dan perahu.',1),
 senjata=H('Tombak panjang dan pedang.','Tombak dipakai lebih dulu, lalu pedang untuk jarak dekat.',6))
W='https://collections.penn.museum/collections/object/'
sumber=[
S('Pakaian dan senjata orang Kayan di Sungai Mendalam, dari kunjungan 1894 sampai 1900.','A.W. Nieuwenhuis, Quer durch Borneo I','https://www.gutenberg.org/files/17379/17379-h/17379-h.htm'),
S('Tujuh pria berpakaian perang: mantel dipakai di luar rompi. Asal desanya tidak tercatat.','Wereldmuseum TM-FV-1536-52, 1898 sampai 1900','https://hdl.handle.net/20.500.11840/303851'),
S('Mantel kulit dengan bulu dan paruh enggang, 82 kali 42 cm.','Penn Museum P1149A',W+'229989'),
S('Rompi berlapis, 55,8 kali 47 cm.','Penn Museum P155A',W+'98897'),
S('Topi rotan, 18 kali 17 cm.','Penn Museum P1129',W+'72589'),
S('Perisai polos, 138 kali 39 cm.','Penn Museum P1271',W+'133105'),
S('Pedang dari Putus Sibau, 73 cm.','Penn Museum P1239A',W+'97734'),
S('Tombak, 254 cm.','Penn Museum P1155B',W+'89419'),
S('Cawat kulit kayu, 274 kali 63,5 cm.','Penn Museum P157',W+'242317'),
S('Uraian umum tentang pedang, mantel, topi, dan perisai Kayan di Sarawak.','C. Hose dan W. McDougall, The Pagan Tribes of Borneo I, 1912','https://archive.org/details/pagantribesofbor01hose')]
z=dict(id='kayan',nama='Prajurit Kayan Mendalam',tahun=1897,tempat='Sungai Mendalam, Kalimantan Barat, sekitar 1897',sub='Dayak Kayan, Kalimantan Barat',
 peta=dict(w='nusantara',x='Prajurit Dayak Kayan dengan rompi berlapis, mantel kulit berhias bulu enggang, dan perisai kayu tinggi.'),
 lambang='kayan mendalam dayak kalimantan borneo kapuas hulu bahau mandau malat pedang sword enggang hornbill bulu feather rompi padded vest mantel mantle topi rotan rattan tombak spear perisai shield asia tenggara southeast asia indonesia',
 pembuka='Orang Dayak terdiri dari banyak kelompok, dan halaman ini hanya tentang Kayan di Sungai Mendalam. Benda-bendanya asli, tetapi menggabungkannya menjadi satu set adalah tafsiran kami.',
 bahan=B,urut=['cawat','rompi','pedang','mantel','helm','tombak','perisai'],ikut=dict(rambut='cawat',anting='cawat',bulu='mantel'),tunda=['perisai'],
 datang=dict(cawat=[0,-.12,.10,1.12],rambut=[0,.02,0,1.02],anting=[0,.02,0,1.02],rompi=[0,.02,.24,1.10],pedang=[.24,.04,.10,1],mantel=[0,.40,.04,1.06],bulu=[0,.40,.04,1.06],helm=[0,.26,0,1.02],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(braies=[.98,99]),dekat=[[4.02,5.02]],ruang=[[0,.45,.16],[5.4,.58,.42]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/kayan/armour.json','w'),ensure_ascii=False)
