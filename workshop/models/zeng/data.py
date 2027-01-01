# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/zeng'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana sutra merah',0,'Celana lebar dari sutra yang dicelup merah.','Celana seperti ini ditemukan di makam negeri Chu yang sedikit lebih muda.','Pakai celana',D),
L('Sepatu kain',1,'Sepatu rendah dari kain rami.','Tidak ada sepatu prajurit Zeng yang ditemukan, jadi ini perkiraan kami.','Pakai sepatu',K),
L('Jubah sutra',2,'Jubah sampai lutut dengan kerah silang dan pinggir gelap.','Potongannya kami ambil dari jubah di makam Mashan, lalu dipendekkan.','Pakai jubah',D),
L('Zirah badan',3,'23 keping kulit berlak dengan kerah tinggi yang mekar.','Tiap keping dicetak dengan bentuk sendiri, lalu diikat pita sutra merah.','Pakai zirah badan',T),
L('Rok zirah',4,'Empat cincin, masing-masing 14 keping, makin lebar ke bawah.','Cincin bawah berada di luar, jadi bisa naik melipat waktu ia duduk di kereta.','Pasang rok zirah',T),
L('Lengan zirah',5,'Tiga belas baris keping kecil di tiap lengan.','Ikatannya longgar dan bagian bawahnya terbuka, jadi siku tetap bisa ditekuk.','Pasang lengan zirah',T),
L('Pedang perunggu',6,'Pedang pendek dalam sarung berlak di pinggang kiri.','Patung prajurit penyangga genta di makam itu memakai pedang di pinggang. Ukurannya perkiraan.','Gantung pedang',D),
L('Helm 18 keping',7,'Helm kulit berlak dengan bubungan di tengah dan dua baris keping gantung.','Kulit kering yang dilak menjadi keras, tetapi jauh lebih ringan daripada perunggu.','Pakai helm',T),
L('Perisai lak',8,'Perisai kulit berlak setinggi 92,5 cm dengan 64 petak gambar.','Perisai aslinya rusak berat. Garis luar dan gambarnya tafsiran kami.','Pegang perisai',D),
L('Ji tiga bilah',9,'Gagang 3,43 meter dengan tiga bilah perunggu dan satu mata tombak.','Senjata sepanjang ini dipakai dari atas kereta perang.','Pegang ji',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Keping gantung',teks='Dua baris, masing-masing tujuh keping, menutup telinga dan tengkuk.',keyakinan=T),
dict(nama='Kubah',teks='Empat keping: bubungan, dua setengah kubah, dan pelindung dahi.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Ganjalan kain. Tidak ditemukan, jadi ini perkiraan.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('kubah','Kubah helm','Bubungan di tengah menutup sambungan kedua setengah kubah dan menahan pukulan dari atas.',T,'^kabuto_kubah'),
b('gantung','Keping gantung helm','Berayun sedikit waktu ia menoleh. Wajahnya tetap terbuka.',T,'^kabuto_gantung'),
b('lapisan','Lapisan dalam helm','Tidak ditemukan, tetapi kulit keras perlu ganjalan.',K,'^kabuto_dalam'),
b('dagu','Tali dagu','Cara helm ini diikat tidak diketahui.',K,'^kabuto_tali'),
b('badan','Keping badan','Kulit mentah yang dicetak, lalu dilapisi lak hitam atau cokelat tua dua sampai tiga kali.',T,'^zirah__kulit_(keping|lis|dalam)'),
b('pita','Pita merah','Pita sutra selebar 6 sampai 8 milimeter, dicelup dengan bubuk sinabar.',T,'^(zirah|rok|lengan)__pita_merah'),
b('ikatan','Ikatan di sisi kanan','Zirahnya dibuka dan diikat di sisi kanan, menurut orang yang pernah membuat ulang.',D,'^zirah__tali_sutra'),
b('rok','Rok zirah','Kelilingnya 156 cm di tepi bawah. Tiap keping lebih sempit di atas.',T,'^rok__kulit_lak'),
b('lengan','Lengan zirah','Baris teratas paling besar, lalu mengecil ke arah tangan.',T,'^lengan__kulit'),
b('pedang','Pedang','Sarung berlak dengan pegangan dari giok untuk sabuk.',D,'^pedang'),
b('sabuk','Sabuk sutra','Tempat pedang digantung. Bentuknya perkiraan.',K,'^sabuk'),
b('perisai','Perisai','Petak merah dan hitam berisi naga, burung feniks, dan awan. Motifnya kami gambar sendiri.',D,'^perisai'),
b('ji','Ji','Tiga bilah kait dan satu mata tombak pada satu gagang.',T,'^ji'),
b('jubah','Jubah','Sutra negeri Chu terkenal dengan sulaman dan tenunannya.',D,'^jubah'),
b('celana','Celana','Merah dari sinabar.',D,'^celana'),
b('sepatu','Sepatu','Kain dengan sol tebal.',K,'^sepatu')]
tur=dict(t=10,henti=[['badan','Apakah ini besi?',[.02,-.36,.15],.3,.05,.55,'Bukan. Ini kulit yang dilak berlapis-lapis sampai keras dan mengilap.'],['lengan','Apakah lengannya bisa ditekuk?',[.27,-.45,.02],.95,.08,.60,'Bisa. Tiap baris diikat longgar dan bergeser seperti teleskop.'],['rok','Bagaimana ia duduk dengan rok ini?',[0,-.90,.20],.3,.05,.70],['gantung','Kenapa lehernya tertutup dua lapis?',[.10,-.06,-.02],1.2,.08,.45,'Keping helm menggantung di luar kerah yang tinggi. Panah dari belakang harus menembus keduanya.'],['ji','Seberapa panjang senjatanya?',[-.36,.20,.205],-.4,.02,3.6,'Dua kali tinggi orang dewasa. Dari atas kereta ia bisa mengait musuh di kereta lain.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='zeng_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana sutra Chu','袴','^celana__',1,'Sutra','Celana lebar berwarna merah sinabar.',D,.3,.05),
iv('sepatu','pakaian','Sepatu kain Zeng','履','^sepatu__',2,'Kain rami','Sepatu rendah bersol kain.',K,.5,.1),
iv('jubah','pakaian','Jubah sutra Chu','袍','^jubah(dalam)?__',3,'Sutra','Jubah berkerah silang dengan pinggir gelap.',D,.4,.08),
iv('zirah','zirah','Zirah badan Zeng','甲','^zirah__',4,'Kulit berlak, pita sutra','23 keping dengan kerah tinggi.',T,.3,.08),
iv('rok','zirah','Rok zirah Zeng','','^rok__',5,'Kulit berlak, pita sutra','Empat cincin dengan 56 keping.',T,.3,.05),
iv('lengan','zirah','Lengan zirah Zeng','','^lengan__',6,'Kulit berlak, pita sutra','13 baris di tiap lengan, 104 keping untuk sepasang.',T,.7,.1),
iv('pedang','senjata','Pedang perunggu Zeng','劍','^(pedang|sabuk)__',7,'Perunggu, lak, giok','Pedang pendek dalam sarung berlak.',D,1.0,.1),
iv('helm','helm','Helm kulit Zeng','冑','helm',8,'Kulit berlak, pita sutra','18 keping dengan bubungan di tengah.',T,.45,.05),
iv('perisai','senjata','Perisai lak Zeng','盾','^perisai__',9,'Kulit berlak, kayu','92,5 x 55 cm dengan 64 petak naga, feniks, dan awan.',D,.2,.02),
iv('ji','senjata','Ji tiga bilah','戟','^ji__',10,'Perunggu, kayu berlak','Gagang 3,43 meter dengan tiga bilah kait.',T,1.2,.02)]
banding=dict(
 semua=dict(isi='Prajurit kereta perang dengan 201 keping kulit berlak.',kenapa='Kulit berlak ringan dan tahan lembap, cocok untuk daerah sungai yang basah.',t=10),
 helm=dict(isi='Helm kulit dari 18 keping.',kenapa='Sama seperti zirahnya, tanpa logam sama sekali.',t=8),
 badan=dict(isi='Keping kulit besar yang dicetak.',kenapa='Keping cetakan mengikuti bentuk tubuh, lebih keras daripada kulit biasa.',t=4),
 perisai=dict(isi='Perisai tinggi berlak dengan gambar naga.',kenapa='Lak melindungi kulit dari air, gambarnya menunjukkan kekayaan pemiliknya.',t=9),
 kaki=dict(isi='Rok zirah berbentuk lonceng sampai lutut.',kenapa='Di kereta, dinding kereta melindungi kaki bagian bawah.',t=5),
 senjata=dict(isi='Ji sepanjang 3,43 meter.',kenapa='Harus cukup panjang untuk mencapai kereta lawan.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); G_='https://artsandculture.google.com/asset/'
sumber=[
S('Susunan keping, lapisan lak, pita sutra, rok, lengan, dan helm.','Yang Hong, Palace Museum Journal, 2001 (bagian 1)','https://www.dpm.org.cn/Uploads/pdf/3717/T00012_00.pdf'),
S('Ukuran zirah nomor III dan gambar zirah Baoshan.','Yang Hong, Palace Museum Journal, 2001 (bagian 2)','https://www.dpm.org.cn/Uploads/pdf/3717/T00013_00.pdf'),
S('Replika museum: 18 keping helm, 23 badan, 52 lengan, 56 rok.','Hubei Provincial Museum: model prajurit berzirah',G_+'model-of-an-armored-warrior/6AF_ZGfGXJ2E2A'),
S('Perisai 92,5 x 55 cm dengan 64 petak gambar.','Hubei Provincial Museum: perisai berlak',G_+'lacquered-shield-with-patterns-of-dragons-and-phoenixes/mgFq5NXcxjpmcw'),
S('Ji tiga bilah dengan nama Marquis Yi.','Hubei Provincial Museum: ji tiga bilah',G_+'bronze-triple-blade-ji-with-inscription-%E2%80%9Czeng%E2%80%9D/JwGXHNsF-Ag8DA'),
S('Panjang gagang ji 3,43 meter.','Sina: senjata dari makam Marquis Yi','https://www.sina.cn/weibo/detail/5352346423132917.html'),
S('Pedang di pinggang patung penyangga genta.','Sohu: senjata shu dari makam Marquis Yi','https://www.sohu.com/a/292095063_100013415'),
S('Penemuan makam, 4.777 senjata, dan 65 genta.','Hubei Provincial Museum: kisah makam Marquis Yi','https://artsandculture.google.com/story/qAVhJ6vlhDe4Lg'),
S('240 bilah bambu berisi daftar kereta dan zirah.','Xinhua, 2025','https://www.news.cn/politics/20251031/a3cd2114ca4a4552bb91a00662870087/c.html'),
S('Jenis dan jumlah zirah pada bilah bambu.','Academia Sinica: bilah bambu Marquis Yi','https://w9.ihp.sinica.edu.tw/wenwu/posts/323'),
S('Ukuran jubah dan celana sutra dari makam Mashan.','QQ News: pakaian negeri Chu','https://news.qq.com/rain/a/20240207A02W7W00'),
S('Bai Rongjin memulihkan zirah kulit itu.','People’s Daily, 2026','https://cpc.people.com.cn/n1/2026/0417/c64387-40703116.html')]
z=dict(id='zeng',nama='Prajurit Zeng',tahun=-433,tempat='Suizhou, Hubei, Tiongkok, sekitar 433 SM',sub='Negara-Negara Berperang',
 peta=dict(w='cina',x='Prajurit Zeng dengan zirah kulit berlak, pita sutra merah, dan ji tiga bilah.'),
 lambang='zeng china tiongkok cina marquis yi 曾侯乙 suizhou hubei chu 楚 warring states negara berperang kulit leather lak lacquer ji 戟 halberd sutra silk kereta chariot genta bells perisai shield naga dragon',
 pembuka='Zirah ini dibuat dari kulit dan pita sutra, tanpa sepotong pun logam. Aslinya terendam di makam selama 2.400 tahun.',
 bahan=B,urut=['celana','sepatu','jubah','zirah','rok','lengan','pedang','helm','perisai','ji'],ikut=dict(jubahdalam='jubah',sabuk='pedang'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],sepatu=[0,-.05,.25,1.05],jubah=[0,.45,.05,1.1],jubahdalam=[0,.45,.05,1.1],zirah=[0,.05,.35,1.05],rok=[0,0,.32,1.05],lengan=[0,.35,.05,1.08],pedang=[.25,0,.12,1.02],sabuk=[0,0,.30,1.05],helm=[0,.46,.05,1.05],perisai=[.30,.05,.20,1],ji=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[2.05,99],jubahdalam=[4.05,99],braies=[.98,99]),dekat=[[7.02,8.02]],ruang=[[0,.45,.12],[7.4,.50,.22],[8.4,.62,.22],[9.4,.62,1.84]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/zeng/armour.json','w'),ensure_ascii=False)
