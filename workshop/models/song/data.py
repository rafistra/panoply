# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/song'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana kain',0,'Celana kain longgar yang masuk ke dalam sepatu bot.','Celananya tertutup, jadi bentuknya perkiraan kami.','Pakai celana',K),
L('Sepatu bot tinggi',1,'Sepatu bot sampai ke bawah lutut, dengan ikatan di tepi atasnya.','Relief makam dari masa Song Selatan memperlihatkan bot seperti ini.','Pakai sepatu bot',D),
L('Jubah dan syal',2,'Jubah merah kusam dengan syal di leher.','Syal menahan gesekan tepi zirah. Warna jubahnya perkiraan.','Pakai jubah',D),
L('Zirah badan',3,'332 lempeng besi yang diikat tali kulit, terbuka di depan.','Dua tali dari punggung lewat bahu dan masuk ke gelang di dada.','Ikat zirah badan',T),
L('Rok zirah dan ekor elang',4,'679 lempeng: dua lembar panjang dan satu keping kecil di belakang.','Keping di belakang itu kami tafsirkan sebagai “ekor elang” dalam catatan lama.','Ikat rok zirah',T),
L('Pelindung bahu dan lengan',5,'504 lempeng kecil yang menutup bahu sampai hampir ke siku.','Lempengnya lebih ringan, kira-kira 10 gram, supaya lengan mudah diangkat.','Pasang pelindung bahu',T),
L('Helm dengan tirai lempeng',6,'Mangkuk besi dengan tirai 310 lempeng sampai ke bahu.','Hanya wajah yang terbuka. Jambul merahnya perkiraan.','Pakai helm',T),
L('Kapak panjang',7,'Bilah sabit lebar pada gagang sepanjang 1,7 meter.','Kapak berat tetap melukai orang yang memakai zirah. Ukurannya perkiraan.','Pegang kapak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tirai lempeng',teks='310 lempeng kecil dalam enam baris. Jumlahnya tercatat, susunan barisnya perkiraan.',keyakinan=T),
dict(nama='Jambul dan kenop',teks='Rambut merah pada kenop besi. Di gambar lama jambulnya lebih besar.',keyakinan=K),
dict(nama='Pelindung dahi',teks='Pita besi yang melengkung di atas alis. Catatan lama menyebutnya “keping alis”.',keyakinan=D),
dict(nama='Mangkuk',teks='Mangkuk besi yang membulat dan meninggi.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Ganjalan kain supaya helm tidak menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('mangkuk','Mangkuk helm','Bentuk kerucut yang membulat membuat pukulan dari atas mudah tergelincir.',T,'^kabuto_mangkuk'),
b('dahi','Pelindung dahi','Keping ini dan mangkuknya ditimbang bersama: kira-kira 0,7 kilogram.',D,'^kabuto_dahi'),
b('jambul','Jambul','Gambar dalam buku perang Song memperlihatkan jambul. Untuk prajurit biasa kami membuatnya kecil.',K,'^kabuto_(jambul|kenop)'),
b('tirai','Tirai helm','Menutup pipi, telinga, dan tengkuk. Tiap lempengnya sekitar 10 gram.',T,'^kabuto_tirai'),
b('lapisan','Lapisan dalam helm','Tidak tercatat, tetapi helm besi perlu ganjalan.',K,'^kabuto_dalam'),
b('dagu','Tali dagu','Dua tali dengan ujung bersimpul, seperti pada gambar lama.',T,'^kabuto_tali'),
b('badan','Lempeng badan','Tiap lempeng kira-kira 19 gram dan digosok mengilap di kedua sisi.',T,'^zirah__pelat'),
b('talibahu','Tali bahu','Menahan zirah dan membagi beratnya ke kedua bahu.',D,'^zirah__besi'),
b('tepi','Tepi dan ikatan depan','Pinggir kulit supaya ujung besi tidak menggores. Letak ikatannya tafsiran kami.',D,'^zirah__(tepi_kulit|tali_kulit|kulit_dalam)'),
b('bahu','Pelindung bahu','Dua belas baris di tiap lengan. Jumlah lempengnya tercatat, barisnya perkiraan.',T,'^bahu'),
b('sabuk','Sabuk kain','Kain yang dililit dan disimpul di depan.',D,'^sabuk'),
b('rok','Rok zirah','Dua lembar, masing-masing 30 kali 11 lempeng dalam model kami. Celah di depan dan belakang memudahkan langkah.',T,'^rok'),
b('kapak','Kapak panjang','Bilahnya seperti bulan sabit. Gambar dan relief zaman Song memperlihatkan bentuk yang sama.',D,'^kapak'),
b('jubah','Jubah','Lengannya ditarik sampai berkerut di dekat siku.',D,'^jubah'),
b('syal','Syal','Terlihat pada relief prajurit berkapak dari Luxian.',D,'^syal'),
b('bot','Sepatu bot','Ada relief yang memperlihatkan ikatan di bawah lutut.',D,'^sepatu'),
b('celana','Celana','Hampir seluruhnya tertutup bot dan jubah.',K,'^celana')]
tur=dict(t=8,henti=[['badan','Berapa lempeng di tubuhnya?',[.02,-.36,.14],.3,.05,.55,'Seluruh zirah memakai 1.825 lempeng. Hanya di badan saja ada 332.'],['bahu','Kenapa lempeng di bahu lebih kecil?',[.24,-.28,0],.95,.08,.50],['rok','Bisakah ia berlari dengan rok besi?',[0,-.90,.18],.3,.05,.70,'Bisa, tetapi cepat lelah. Roknya terbelah di depan dan belakang supaya kaki leluasa.'],['tirai','Bagaimana ia mendengar perintah?',[-.10,-.07,.02],-.8,.05,.45,'Telinganya tertutup lempeng, jadi suara genderang dan bendera lebih berguna daripada teriakan.'],['kapak','Kenapa kapak, bukan pedang?',[-.352,-.05,.25],-.6,.05,.60]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='song_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana Song','袴','^celana__',1,'Kain','Celana longgar di dalam sepatu bot.',K,.3,.05),
iv('bot','pakaian','Sepatu bot Song','靴','^sepatu__',2,'Kulit','Sepatu bot tinggi dengan ikatan di bawah lutut.',D,.5,.1),
iv('jubah','pakaian','Jubah dan syal Song','袍','^(jubah(dalam)?|syal)__',3,'Kain','Jubah merah kusam dengan syal.',D,.4,.08),
iv('zirah','zirah','Zirah lempeng Song','甲身','^zirah__',4,'Besi dan tali kulit','332 lempeng, terbuka di depan.',T,.3,.08),
iv('rok','zirah','Rok zirah Song','腿裙鶻尾','^(rok|sabuk)__',5,'Besi, tali kulit, kain','679 lempeng dalam dua lembar dan satu keping belakang.',T,.3,.05),
iv('bahu','zirah','Pelindung bahu Song','披膊','^bahu__',6,'Besi dan tali kulit','504 lempeng kecil untuk kedua lengan.',T,.7,.1),
iv('helm','helm','Helm tirai Song','兜鍪','helm',7,'Besi dan tali kulit','Mangkuk besi dengan tirai 310 lempeng.',T,.45,.05),
iv('kapak','senjata','Kapak panjang Song','斧','^kapak__',8,'Besi dan kayu','Kapak berbilah sabit untuk dua tangan.',D,1.2,.05)]
banding=dict(
 semua=dict(isi='Pasukan jalan kaki berat dengan 1.825 lempeng besi.',kenapa='Song kekurangan kuda, jadi pasukan jalan kakinya harus sanggup menahan pasukan berkuda.',t=8),
 helm=dict(isi='Mangkuk besi dengan tirai lempeng.',kenapa='Tirainya menjaga leher tetapi masih bisa ikut menoleh.',t=7),
 badan=dict(isi='Lempeng kecil yang diikat tali kulit.',kenapa='Lempeng yang rusak bisa diganti satu per satu.',t=4),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Kapak panjang memerlukan dua tangan.',t=8),
 kaki=dict(isi='Rok besi sampai betis dan sepatu bot.',kenapa='Rok panjang menggantikan pelindung kaki tersendiri.',t=5),
 senjata=dict(isi='Kapak panjang berbilah sabit.',kenapa='Berat bilahnya tetap terasa di balik zirah lawan.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
W_='https://zh.wikisource.org/wiki/%E5%AE%8B%E5%8F%B2/%E5%8D%B7'; C_='https://commons.wikimedia.org/wiki/File:%E6%AD%A6%E7%BB%8F%E6%80%BB%E8%A6%81%E4%BA%94_'
sumber=[
S('Jumlah dan berat lempeng tiap bagian, batas 50 jin, dan 70 hari kerja.','Songshi, jilid 197',W_+'197'),
S('Nama bagian zirah, kapak, dan perisai.','Wujing Zongyao, jilid 13','https://zh.wikisource.org/wiki/%E6%AD%A6%E7%B6%93%E7%B8%BD%E8%A6%81/%E5%89%8D%E9%9B%86/%E5%8D%B7%E5%8D%81%E4%B8%89'),
S('Gambar zirah badan, rok, dan helm.','Wujing Zongyao, cetakan kemudian: dua setel zirah',C_+'26.jpg'),
S('Gambar pelindung bahu dan helm.','Wujing Zongyao, cetakan kemudian: pelindung bahu',C_+'25.jpg'),
S('Gambar kapak perang.','Wujing Zongyao, senjata bergagang panjang','https://commons.wikimedia.org/wiki/File:Pole_hook,_axe,_bladed_lance_with_pommel,_scratch_lance,_projecting_lance_with_pommel,_scratch_lance_wjzy.jpg'),
S('Relief prajurit berkapak dengan syal dan sepatu bot.','Luzhou: relief makam Song Selatan di Luxian','https://luzhou.scol.com.cn/jd/202208/58589943.html'),
S('Pertempuran Xianrenguan dan Shunchang.','Songshi, jilid 366',W_+'366'),
S('Latihan dengan zirah berat.','Songshi, jilid 365',W_+'365'),
S('Pedang dan kapak di Shunchang.','Sanchao Beimeng Huibian, jilid 201','https://zh.wikisource.org/wiki/%E4%B8%89%E6%9C%9D%E5%8C%97%E7%9B%9F%E6%9C%83%E7%B7%A8/%E5%8D%B7201'),
S('Berat satu jin pada masa Song, kira-kira 633 gram.','Wikipedia: Jin (mass)','https://en.wikipedia.org/wiki/Jin_(mass)'),
S('Alam di sekitar Xianrenguan.','Sina: Xianrenguan','https://news.sina.cn/sa/2010-06-09/detail-ikmxzfmk0087631.d.html')]
z=dict(id='song',nama='Prajurit berat Song',tahun=1134,tempat='Xianrenguan, Gansu, Tiongkok, 1134',sub='Dinasti Song Selatan',
 peta=dict(w='cina',x='Prajurit jalan kaki Song dengan 1.825 lempeng besi dan kapak panjang.'),
 lambang='song sung china tiongkok cina xianrenguan 仙人關 wu lin 吳璘 jin jurchen lempeng lamellar kapak axe infantri infantry heavy berat helm tirai yue fei 岳飛 wujing zongyao 武經總要 步人甲 shunchang',
 pembuka='Pada 1134 pejabat Song menghitung setiap lempeng zirah ini: 1.825 buah. Catatan itu masih ada, jadi kami menghitungnya juga.',
 bahan=B,urut=['celana','sepatu','jubah','zirah','rok','bahu','helm','kapak'],ikut=dict(jubahdalam='jubah',syal='jubah',sabuk='rok'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],sepatu=[0,-.05,.25,1.05],jubah=[0,.45,.05,1.1],jubahdalam=[0,.45,.05,1.1],syal=[0,.45,.05,1.1],zirah=[0,.05,.35,1.05],rok=[0,0,.32,1.05],sabuk=[0,0,.32,1.05],bahu=[0,.35,.05,1.08],helm=[0,.46,.05,1.05],kapak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[2.05,99],jubahdalam=[4.05,99],braies=[.98,99]),dekat=[[6.02,7.02]],ruang=[[0,.45,.12],[6.4,.55,.22],[7.2,.55,.28]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/song/armour.json','w'),ensure_ascii=False)
