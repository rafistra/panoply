# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/nuosu'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana lebar',0,'Celana kain yang longgar sampai bawah lutut.','Lebar celana berbeda di tiap daerah Liangshan. Kami memilih ukuran sedang.','Pakai celana',D),
L('Pembebat kaki dan sandal jerami',1,'Kain wol tebal di betis dan sandal dari jerami.','Seorang tamu Prancis mencatat pembebat tanpa telapak dan sandal jerami pada kepala suku Matu.','Ikat pembebat',T),
L('Pelindung lutut',2,'Kain tebal dengan hiasan seperti tanduk domba.','Matu memakai kain bersulam di pahanya. Letak dan pola pada model ini perkiraan kami.','Ikat pelindung lutut',D),
L('Baju biru tua',3,'Baju katun pendek berlengan lebar.','Lengannya berakhir dekat siku, jadi pelindung lengan punya tempat. Potongannya kami sederhanakan.','Pakai baju',D),
L('Zirah kulit berlak',4,'Sepuluh lempeng besar di badan dan enam baris lempeng kecil di rok.','Kulit tebal dikeringkan, dibentuk, lalu dilak. Lempengnya dijahit dengan tali kulit mentah.','Pakai zirah',T),
L('Pelindung lengan kiri',5,'Tabung kulit berlak yang melebar ke arah siku.','Hanya lengan kiri yang dilindungi. Lengan itu dipakai untuk menangkis, sebab pedangnya tidak punya pelindung tangan.','Pasang pelindung lengan',T),
L('Selendang dan pedang',6,'Selendang kulit bercakram tulang untuk menggantung pedang lurus.','Talinya menyilang dari bahu kanan ke pinggul kiri. Sarungnya kayu berlapis kulit hitam.','Sandang pedang',T),
L('Serban bertanduk',7,'Kain gelap yang dililit berkali-kali, dengan gulungan tegak di dahi.','Rambut di dahi dibungkus bersama kain sampai berbentuk tanduk. Penjelajah Inggris Baber menulis tentangnya pada 1882.','Lilit serban',T),
L('Tombak panjang',8,'Tombak kayu sepanjang tiga setengah meter.','Ada juga yang lebih pendek. Yang panjang dipakai untuk perang di padang terbuka.','Pegang tombak',T)]
bongkar=[dict(nama='Serban utuh',teks='Geser untuk melihat susunan serban ini dari luar ke dalam.'),
dict(nama='Tanduk kain',teks='Kain yang digulung rapat. Di dalamnya ada rambut dari dahi.',keyakinan=T),
dict(nama='Lilitan luar',teks='Satu kain panjang yang diputar mengelilingi kepala.',keyakinan=T),
dict(nama='Lilitan dalam',teks='Bagian kain yang menutup puncak kepala.',keyakinan=D),
dict(nama='Anting kiri',teks='Satu butir ambar di antara dua butir koral, dengan rumbai hitam.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('tanduk','Tanduk serban','Pada catatan lama panjangnya bisa lebih dari 20 cm.',T,'^kabuto_tanduk'),
b('serban','Serban','Kain hitam atau biru tua. Dalam perang, helm kulit bisa dipasang di atasnya.',T,'^kabuto_(lilitan|dalam)'),
b('anting','Anting','Laki-laki memakainya hanya di telinga kiri.',T,'^kabuto_anting'),
b('dada','Lempeng dada dan punggung','Satu lempeng besar di depan dan satu di belakang. Lukisannya kami buat sendiri mengikuti zirah di Museum Burke.',T,'^zirah__lak_dada'),
b('perut','Lempeng perut','Empat lempeng di depan dan empat di belakang, dengan bingkai merah dan kuning.',T,'^zirah__lak_bingkai'),
b('rok','Rok zirah','Enam baris lempeng yang saling menindih. Jumlah lempeng tiap baris kami hitung dari foto.',T,'^zirah__lak_(sisik|tepi)'),
b('tali','Tali kulit','Kulit mentah yang pucat. Di badan jahitannya pendek dan kaku, di rok panjang dan lentur.',T,'^zirah__(tali_kulit|kulit_dalam)'),
b('lis','Tepi merah','Hanya tiga warna yang dipakai: hitam, merah, dan kuning.',T,'^(zirah|lengan)__lak_merah'),
b('lengan','Pelindung lengan','Lidahnya memanjang di sisi luar sampai dekat siku.',T,'^lengan'),
b('selendang','Selendang bercakram tulang','Cakram bundar dari tulang dijahit berjajar pada tali kulit.',T,'^selendang'),
b('pedang','Pedang','Bilahnya lurus dan gagangnya berujung cakram. Panjangnya 79 cm.',T,'^pedang'),
b('baju','Baju','Biru tua tanpa sulaman. Benang berwarna cerah baru banyak dipakai pada abad ke-20.',D,'^baju(dalam)?__'),
b('celana','Celana','Bentuknya menunjukkan asal daerah pemakainya.',D,'^celana'),
b('lutut','Pelindung lutut','Pola tanduk domba dikenal pada zirah dan lak Nuosu.',D,'^lutut'),
b('pembebat','Pembebat kaki','Wol kempa yang tebal dan hangat.',T,'^pembebat'),
b('sandal','Sandal jerami','Banyak orang juga berjalan tanpa alas kaki.',T,'^sandal'),
b('tombak','Tombak','Mata besinya kira-kira 30 cm.',T,'^tombak')]
tur=dict(t=9,henti=[['dada','Apa arti lukisannya?',[0,-.30,.11],.2,.05,.50,'Arti tiap gambar belum kami ketahui pasti. Susunannya mengikuti satu zirah di Museum Burke, Seattle.'],['lengan','Kenapa hanya lengan kiri?',[.42,-.61,.03],1.2,.08,.70],['rok','Kenapa roknya begitu lebar?',[0,-.72,.16],.4,.05,.70,'Lempengnya bergantung pada tali, jadi rok ini bergerak bersama langkahnya.'],['tanduk','Apakah ini tanduk sungguhan?',[.04,.16,.17],.7,.06,.50,'Bukan. Ini kain yang digulung bersama rambut di dahi.'],['anting','Apa yang tergantung di telinganya?',[.09,-.06,0],1.4,.02,.30]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='nuosu_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana lebar Nuosu','','^celana__',1,'Kain','Celana longgar sampai bawah lutut.',D,.3,.05),
iv('pembebat','pakaian','Pembebat dan sandal Nuosu','','^(pembebat|sandal)__',2,'Wol, jerami','Pembebat wol tebal dengan sandal jerami.',T,.5,.1),
iv('lutut','pakaian','Pelindung lutut Nuosu','','^lutut__',3,'Kain','Kain tebal dengan pola tanduk domba.',D,.4,.08),
iv('baju','pakaian','Baju Nuosu','','^baju(dalam)?__',4,'Katun','Baju pendek biru tua berlengan lebar.',D,.4,.08),
iv('zirah','zirah','Zirah kulit Nuosu','彝族皮甲','^zirah__',5,'Kulit berlak, tali kulit','Sepuluh lempeng besar dan rok enam baris.',T,.3,.08),
iv('lengan','zirah','Pelindung lengan Nuosu','','^lengan__',6,'Kulit berlak','Tabung kulit untuk lengan kiri.',T,1.1,.1),
iv('pedang','senjata','Pedang Nuosu','','^(pedang|selendang)__',7,'Baja, kulit, perak, tulang','Pedang lurus tanpa pelindung tangan dengan selendangnya.',T,1.2,.1),
iv('serban','helm','Serban bertanduk','英雄髻','helm',8,'Kain','Serban gelap dengan gulungan tegak di dahi.',T,.55,.05),
iv('tombak','senjata','Tombak Nuosu','','^tombak__',9,'Besi, kayu','Tombak sepanjang tiga setengah meter.',T,1.2,.02)]
banding=dict(
 semua=dict(isi='Zirah kulit berlak dengan rok lebar.',kenapa='Kulit ringan untuk jalan gunung, dan lak menahan lembap.',t=9),
 helm=dict(isi='Serban kain yang tebal.',kenapa='Helm kulit ada, tetapi sangat jarang tersisa.',t=8),
 badan=dict(isi='Sepuluh lempeng kulit besar dan rok enam baris.',kenapa='Lempeng besar menahan tusukan, rok yang lentur membiarkan kaki melangkah.',t=5),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Lengan kirinya dilindungi tabung kulit untuk menangkis. Perisai kulit juga dikenal di Liangshan.',t=9),
 kaki=dict(isi='Pelindung lutut dari kain dan pembebat wol.',kenapa='Menahan dingin dan semak di lereng gunung.',t=3),
 senjata=dict(isi='Tombak panjang dan pedang lurus.',kenapa='Tombak menjangkau lebih dulu, pedang untuk jarak dekat.',t=9))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Susunan lempeng, bukaan di sisi kanan, pelindung lengan, dan ukuran senjata.','Chen Xiaohu, 2013','https://xbsk.xcc.edu.cn/xcxyxbsk/article/pdf/20130419'),
S('Pakaian laki-laki Nuosu dan foto zirah di Museum Burke.','Harrell dan Bamo: Yi Dress','https://faculty.washington.edu/stevehar/Yi%20Dress.pdf'),
S('Kepala suku Matu dengan zirah lengkap, selendang bercakram tulang, dan tombak panjang.','d’Ollone, 1912','https://archive.org/stream/inforbiddenchina00ollo/inforbiddenchina00ollo_djvu.txt'),
S('Zirah kulit dengan enam baris rok, merah di luar dan kuning di dalam.','Museum Negara Berlin: zirah kulit','https://smb.museum-digital.de/object/52726'),
S('Ukuran pelindung lengan kulit hitam.','Museum Negara Berlin: pelindung lengan','https://smb.museum-digital.de/object/52676'),
S('Pedang 77,5 cm dengan sarung kulit berlak hitam.','Museum Negara Berlin: pedang','https://smb.museum-digital.de/object/52709'),
S('Bentuk pedang lurus tanpa pelindung tangan dan cakram di gagangnya.','Mandarin Mansion: pedang Yi','https://mandarinmansion.com/item/yi-lolo-sword'),
S('Hiasan merah dan kuning pada pelindung lengan.','Runjeet Singh: pelindung lengan kulit','https://www.runjeetsingh.com/antiques/artworks/leather-armguard'),
S('Anting laki-laki dari ambar dan koral.','Google Arts & Culture: anting ambar dan koral','https://artsandculture.google.com/asset/蜜蜡珊瑚耳环/6wHc_b-T_XE99w'),
S('Tanduk rambut di dahi dan tombak panjang yang dicatat pada 1882.','E. C. Baber, 1882','https://distantreader.org/stacks/trust/coo/coo_31924023130994.txt'),
S('Warna dan motif lak Nuosu.','Harrell: lak Nuosu','https://faculty.washington.edu/stevehar/lacquer.html')]
z=dict(id='nuosu',nama='Prajurit Nuosu',tahun=1800,tempat='Liangshan, Sichuan, Tiongkok, sekitar 1800',sub='Liangshan',
 peta=dict(w='cina',x='Prajurit Nuosu (Yi) dari pegunungan Liangshan dengan zirah kulit berlak, serban bertanduk, dan tombak panjang.'),
 lambang='nuosu yi 彝族 liangshan 涼山 凉山 sichuan china tiongkok cina lacquer lak leather armour zirah kulit 皮甲 burke museum turban serban horn tanduk 英雄髻 spear tombak sword pedang armguard matu d’ollone lolo',
 pembuka='Seluruh zirahnya dari kulit: dikeringkan, dilak hitam, lalu dilukis merah dan kuning. Zirah seperti ini disimpan turun-temurun.',
 bahan=B,urut=['celana','pembebat','lutut','baju','zirah','lengan','selendang','helm','tombak'],ikut=dict(sandal='pembebat',bajudalam='baju',pedang='selendang'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],pembebat=[0,-.05,.25,1.05],sandal=[0,-.05,.25,1.05],lutut=[0,0,.25,1.05],baju=[0,.45,.05,1.1],bajudalam=[0,.45,.05,1.1],zirah=[0,.05,.35,1.05],lengan=[.22,0,.05,1.03],selendang=[0,.12,.28,1.05],pedang=[0,.12,.28,1.02],helm=[0,.46,.05,1.05],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[3.05,99],bajudalam=[4.05,99],braies=[.98,99]),dekat=[[7.02,8.02]],ruang=[[0,.45,.12],[6.4,.50,.20],[7.4,.55,.35],[8.4,.60,1.95]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/nuosu/armour.json','w'),ensure_ascii=False)
