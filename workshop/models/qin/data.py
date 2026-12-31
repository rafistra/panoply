# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/qin'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana pendek lebar',0,'Celana kain yang lebar, panjangnya kira-kira sampai lutut.','Pada patung, celana seperti ini terlihat di bawah ujung jubah. Biru muda termasuk warna yang ditemukan.','Pakai celana',T),
L('Pembebat betis',1,'Pita kain yang dililit dari pergelangan kaki sampai bawah lutut.','Lilitannya melindungi betis dan membuat kaki celana tidak mengganggu langkah.','Lilit betis',T),
L('Sepatu berujung persegi',2,'Sepatu kain tipis dengan ujung persegi dan tumit yang tinggi.','Ujung persegi dan hampir rata dipakai prajurit biasa. Ujung yang melengkung tinggi menandai pangkat.','Pakai sepatu',T),
L('Jubah dan gulungan kerah',3,'Jubah tebal sampai lutut, menutup ke kanan, dengan gulungan kain tebal di leher.','Dari 277 jubah yang warnanya tercatat, 118 hijau. Kombinasi warna di sini gabungan dari beberapa patung.','Pakai jubah',D),
L('Zirah lempeng besar',4,'Zirah dari lempeng besar yang hampir persegi: 8 baris di depan dan 7 di belakang.','Empat baris di perut bisa bergeser, jadi pemakainya bisa membungkuk. Baris bawahnya menindih baris atas.','Pakai zirah',D),
L('Pelindung bahu',5,'Lempeng bersusun yang melengkung di lengan atas, digantung pada zirah badan.','Baris bawah menindih baris atas supaya lengan bisa diangkat. Jumlah barisnya perkiraan kami.','Pasang bahu',D),
L('Sanggul dan pita merah',6,'Sanggul tinggi di sisi kanan kepala, tiga kepang tipis, dan pita merah.','Tidak ada patung prajurit yang memakai helm. Rambutnya justru dipahat sangat teliti.','Ikat rambut',T),
L('Ji perunggu',7,'Tombak dengan bilah melintang, panjang seluruhnya 2,87 meter.','Ujungnya untuk menusuk, bilah melintangnya untuk mengait dan menebas.','Pegang ji',T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('pita','Pita merah','Pita dan tali berwarna merah atau jingga mengikat sanggul. Ujung pitanya jatuh ke depan.',T,'^rambut__pita'),
b('jepit','Jepit putih','Jepit persegi ini menyatukan tiga kepang di belakang kepala.',T,'^rambut__klip'),
b('rambut','Sanggul','Sanggulnya di sisi kanan ubun-ubun. Kepang tipisnya mulai dari pelipis dan tengkuk.',T,'^rambut'),
b('kerah','Gulungan kerah','Kain tebal bergaris dua atau tiga warna. Sebagian peneliti menyebutnya selendang leher.',T,'^kerah'),
b('tali','Tali merah','Tali pipih ini menyambung baris yang bisa bergerak. Warna merahnya masih terlihat pada sisa cat.',T,'^zirah__tali','^bahu__tali'),
b('simpul','Titik putih','Kecil dan bulat, kurang dari 1 cm. Mungkin paku keling, mungkin ujung jahitan. Para ahli belum sepakat.',D,'^zirah__simpul','^bahu__simpul'),
b('zirah','Lempeng zirah','Lempeng cokelat ini biasanya dibaca sebagai kulit berlapis lak. Tanah liat tidak bisa membuktikannya.',D,'^zirah'),
b('bahu','Pelindung bahu','Pada patung lebarnya 24,5 sampai 38 cm mengikuti lengkung lengan.',D,'^bahu'),
b('jubah','Jubah','Satu jubah saja. Jenderal memakai dua lapis. Ujung lengannya mengulang warna kerah.',T,'^jubah'),
b('celana','Celana','Hijau paling sering ditemukan pada celana, disusul merah, biru muda, dan ungu muda.',T,'^celana'),
b('pembebat','Pembebat betis','Ujung kainnya diikat di bawah lutut.',T,'^pembebat'),
b('sepatu','Sepatu','Solnya tipis, sisinya rendah, dan bagian belakangnya tinggi. Letak talinya perkiraan kami.',D,'^sepatu'),
b('ji','Ji','Satu bilah berjanggut menembus gagang, satu mata tombak di ujungnya. Jaraknya 21 sampai 25 cm.',T,'^ji')]
tur=dict(t=8,henti=[['rambut','Kenapa ia tidak memakai helm?',[0,.06,0],.45,.06,.62,'Tidak satu pun patung prajurit memakai helm. Tetapi di lubang K9801 ditemukan helm dari lempeng batu, jadi bentuknya sudah dikenal waktu itu.'],['zirah','Kenapa susunan lempengnya berbeda di perut?',[0,-.55,.13],.35,.08,.75,'Di dada, baris atas menindih baris bawah. Di perut terbalik, supaya lempengnya bisa saling bergeser waktu ia membungkuk.'],['simpul','Titik putih ini paku atau jahitan?',[-.05,-.36,.14],-.25,.05,.45],['kerah','Kain apa di lehernya?',[0,-.14,.08],.35,.15,.45],['sepatu','Kenapa ujung sepatunya persegi?',[.15,-1.60,.08],.6,.35,.55,'Bentuk itu ada pada patung. Prajurit biasa memakai ujung yang hampir rata, sedangkan ujung yang melengkung tinggi menandai pangkat.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='qin_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana Qin','','^celana__',1,'Kain','Celana lebar sampai kira-kira lutut.',T,.3,.05),
iv('pembebat','pakaian','Pembebat betis Qin','','^pembebat__',2,'Kain','Pita kain yang dililit dari pergelangan kaki.',T,.4,.05),
iv('sepatu','pakaian','Sepatu ujung persegi','','^sepatu__',3,'Kain','Sepatu tipis bertumit tinggi dengan ujung persegi.',T,.6,.35),
iv('jubah','pakaian','Jubah prajurit Qin','','^(jubah|kerah)__',4,'Kain tebal','Jubah sampai lutut dengan gulungan kerah.',D,.35,.08),
iv('zirah','zirah','Zirah lempeng Qin','','^zirah__',5,'Kulit berlapis lak','Lempeng besar yang diikat tali merah.',D,.4,.08),
iv('bahu','zirah','Pelindung bahu Qin','','^bahu__',6,'Kulit berlapis lak','Empat baris lempeng yang melengkung di lengan atas.',D,.6,.15),
iv('rambut','pakaian','Sanggul prajurit','','^rambut__',7,'Rambut, pita, jepit','Sanggul di kanan dengan tiga kepang dan pita merah.',T,.4,.10),
iv('ji','senjata','Ji perunggu','ji','^ji__',8,'Perunggu, kayu berlapis lak','Tombak dengan bilah melintang, panjang 2,87 m.',T,1.2,.02)]
banding=dict(
 semua=dict(isi='Prajurit infanteri berzirah dari masa Kaisar Qin Shi Huang.',kenapa='Kita mengenalnya dari patung tanah liat, bukan dari zirah kulit yang tersisa.',t=8),
 helm=dict(isi='Kepala terbuka dengan sanggul tinggi.',kenapa='Semua patung prajurit tanpa helm. Helm batu ditemukan di lubang lain.',t=7),
 badan=dict(isi='Lempeng besar bertali merah yang bisa bergeser di perut.',kenapa='Lempeng besar mungkin lebih cepat dibuat daripada sisik kecil. Perutnya tetap bisa ditekuk.',t=6),
 perisai=dict(isi='Tanpa perisai.',kenapa='Senjata panjang seperti ji biasanya dipegang dengan dua tangan.',t=8),
 kaki=dict(isi='Pembebat kain dan sepatu tipis.',kenapa='Ringan untuk berjalan jauh. Kakinya tidak berzirah.',t=3),
 senjata=dict(isi='Ji perunggu sepanjang 2,87 meter.',kenapa='Menusuk dari jauh, atau mengait lawan dengan bilah melintangnya.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Ukuran zirah, jumlah lempeng, dan arah tindihannya.','Gong Jian: Sejarah zirah Tiongkok, jilid 1','https://m.pt.qq.com/read/1053797336/14'),
S('Jumlah baris lempeng, kancing di dada kanan, celana, pembebat, dan sepatu.','Pakaian patung prajurit terakota','https://www.hntb21.com/LmDetails/262/5878/0/5894?BaseId=295265'),
S('Patung prajurit berzirah dari Lubang 1, digali 1976.','Berita prangko, Dazhong','https://jinan.dzwww.com/qcxw/202407/t20240716_14503772.htm'),
S('Tinggi rata-rata 734 patung.','J. Komlos, Antiquity 2003','https://www.cambridge.org/core/product/6276CA1C2729B3662003F94B6A7D77AE/core-reader'),
S('Ukuran dan warna titik kecil di lempeng.','Museum Henan: penggalian ketiga Lubang 1','https://www.chnmus.net/ch/information/media/details.html?id=510166911718201583'),
S('Zirah dan helm batu dari lubang K9801.','Laporan penggalian percobaan K9801','http://www.lsqn.cn/discover/KAOG/200703/70439_2.html'),
S('Sanggul, kepang, jepit, dan pita.','Gaya rambut patung prajurit','http://www.lsqn.cn/discover/KAOG/200703/61050.html'),
S('Lapisan pakaian, kerah, dan sisa catnya.','C. Blaensdorf, 2005 (PDF)','https://www.arc.ed.tum.de/fileadmin/w00cgv/rkk/media_rkk/downloads/JB_2005_klein.pdf'),
S('Hitungan warna pakaian oleh Yuan Zhongyi.','Sina, 2003','https://news.sina.cn/sa/2003-09-10/detail-ikknscsi1192621.d.html'),
S('Ukuran bilah dan mata tombak ji.','Museum Makam Qin Shi Huang: ji perunggu','https://bmy.com.cn/impor_collections/398.html'),
S('Ji utuh sepanjang 2,87 m yang diangkat dan dirawat.','Sina, 2009','https://news.sina.cn/sa/2009-03-25/detail-ikknscsk4614504.d.html?vt=4'),
S('Uji krom pada senjata perunggu.','Archaeology Magazine, 2019','https://archaeology.org/news/2019/04/04/190404-china-bronze-preservation')]
z=dict(id='qin',nama='Prajurit Qin',tahun=-210,tempat='Makam Qin Shi Huang, Tiongkok, sekitar 210 SM',sub='Tiongkok',
 peta=dict(w='cina',x='Prajurit berzirah dari pasukan terakota: lempeng besar, sanggul di kanan, dan ji perunggu.'),
 lambang='qin shi huang terakota terracotta army xi an xian cina china tiongkok lempeng lamellar kulit lak lacquer leather sanggul topknot pita ribbon ji halberd ge tombak perunggu bronze k9801 210 sm bc 秦 兵馬俑 甲 戟',
 pembuka='Prajurit ini kita kenal dari ribuan patung tanah liat yang dikubur di dekat makam kaisar pertama Tiongkok.',
 bahan=B,urut=['celana','pembebat','sepatu','jubah','zirah','bahu','rambut','ji'],ikut=dict(kerah='jubah'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],pembebat=[0,-.05,.25,1.05],sepatu=[0,-.05,.25,1.05],jubah=[0,.45,.05,1.1],kerah=[0,.45,.05,1.1],zirah=[0,.50,.05,1.06],bahu=[0,.35,.05,1.08],rambut=[0,.35,.05,1.03],ji=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[3.05,99],braies=[.98,99]),dekat=[[6.02,7.02]],ruang=[[0,.45,.16],[7.4,.72,.45]],
 langkah=langkah,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/qin/armour.json','w'),ensure_ascii=False)
