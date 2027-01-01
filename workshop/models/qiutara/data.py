# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/qiutara'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana putih yang diikat',0,'Celana lebar yang diikat tali merah di bawah lutut.','Patung dari makam Wanzhang memakai celana seperti ini. Ikatannya menahan kain waktu menunggang.','Pakai celana',T),
L('Sepatu bot hitam',1,'Sepatu bot kulit yang masuk ke dalam celana.','Warna hitam terlihat pada patung yang sama.','Pakai sepatu bot',T),
L('Jubah merah',2,'Jubah selutut dengan kerah bulat dan lengan sempit.','Merah sering dipakai pada patung prajurit dari masa ini. Panjangnya perkiraan.','Pakai jubah',D),
L('Zirah liangdang',3,'Dua papan lempeng besi, satu di dada dan satu di punggung, disatukan tali bahu.','Punggungnya naik meruncing untuk menjaga tengkuk. Lempengnya persegi, seperti pada patung dari makam Gao Run.','Ikat zirah',D),
L('Rok zirah dan sabuk',4,'Dua lembar lempeng yang terbelah di depan dan belakang.','Belahannya memberi tempat untuk pelana, jadi tiap lembar menutup satu paha.','Ikat rok zirah',D),
L('Pelindung bahu',5,'Empat lapis lempeng dengan tepi kain merah.','Patung dari masa ini memakai satu sampai empat lapis.','Pasang pelindung bahu',D),
L('Pedang bergagang cincin',6,'Pedang lurus di pinggul kiri, digantung dari dua gelang di sarungnya.','Kami mengikuti pedang dari makam jenderal Li Xian, yang dimakamkan pada 569.','Gantung pedang',D),
L('Tabung panah',7,'Tabung kulit di pinggul kanan dengan dua belas anak panah.','Patung memperlihatkan tabung panah di sisi kanan. Bentuk persisnya tidak jelas.','Gantung tabung panah',D),
L('Helm dari parit kota Ye',8,'Mangkuk besi bulat, pelindung telinga bulat, dan tirai sampai bahu.','Sebelas helm seperti ini ditemukan di parit kota. Tepi dahinya turun meruncing di antara alis.','Pakai helm',T),
L('Tombak shuo',9,'Tombak panjang untuk pasukan berkuda, kira-kira empat meter.','Panjangnya kami hitung dari kamus kuno. Bentuk matanya perkiraan.','Pegang tombak',K)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Pelindung telinga',teks='Keping bulat dari lempeng kecil. Helm lain dari masa ini memakai keping persegi.',keyakinan=T),
dict(nama='Tirai tengkuk',teks='Lempeng kecil yang menutup leher sampai ke bahu. Jumlah barisnya perkiraan.',keyakinan=T),
dict(nama='Pelindung dahi',teks='Tepi depan turun meruncing di antara alis.',keyakinan=T),
dict(nama='Tabung jambul',teks='Tabung besi di puncak. Jambulnya sendiri sudah hilang, jadi rambut merah ini perkiraan.',keyakinan=D),
dict(nama='Mangkuk',teks='Lima lempeng besar yang dipaku. Ada sumber lain yang menyebut empat.',keyakinan=D),
dict(nama='Lapisan dalam',teks='Ganjalan kain supaya helm tidak menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('mangkuk','Mangkuk helm','Lempeng besar yang saling menindih dan dipaku.',D,'^kabuto_mangkuk'),
b('dahi','Tepi dahi','Ujung runcing di antara alis menjadi ciri helm dari parit kota Ye.',T,'^kabuto_dahi'),
b('jambul','Jambul','Tabungnya ada pada helm asli dan patung. Isinya perkiraan.',K,'^kabuto_(jambul|tabung)'),
b('telinga','Pelindung telinga','Tergantung bebas, jadi bisa diangkat kalau ia perlu mendengar.',T,'^kabuto_telinga'),
b('tirai','Tirai tengkuk','Melindungi leher dari belakang, tempat yang sulit dijaga waktu menunggang.',T,'^kabuto_tirai'),
b('lapisan','Lapisan dalam helm','Tidak ditemukan, tetapi helm besi perlu ganjalan.',K,'^kabuto_dalam'),
b('dagu','Tali dagu','Cara helm ini diikat tidak diketahui.',K,'^kabuto_tali'),
b('badan','Lempeng badan','Lempeng besi persegi yang diikat tali. Ukuran dan arah tumpukannya perkiraan kami.',D,'^zirah__pelat'),
b('tepi','Tepi merah','Kain merah di pinggir lempeng, seperti cat merah pada patung.',D,'^(zirah|rok|bahu)__tepi_merah'),
b('talibahu','Tali bahu dan ikatan','Tali lebar memikul beratnya. Tiga ikatan di bawah lengan merapatkan dada dan punggung.',D,'^zirah__(tali_kulit|besi|kulit_dalam)'),
b('bahu','Pelindung bahu','Lapisan yang bergeser satu sama lain, jadi lengan bisa mengayun tombak.',D,'^bahu'),
b('rok','Rok zirah','Zirah badannya hanya sampai pinggang. Rok ini menutup paha.',D,'^rok'),
b('sabuk','Sabuk','Sabuk kulit berlempeng perunggu, tempat pedang dan tabung panah digantung.',K,'^sabuk'),
b('pedang','Pedang','Sarung berlak cokelat dengan perlengkapan perak.',D,'^pedang'),
b('tabung','Tabung panah','Busurnya tidak kami buat, karena bentuknya tidak diketahui.',D,'^tabung'),
b('tombak','Tombak shuo','Dipegang dengan dua tangan dari atas kuda.',K,'^tombak'),
b('jubah','Jubah','Merah dari pigmen yang masih menempel pada patung.',D,'^jubah'),
b('celana','Celana','Lebar di betis dan diikat di bawah lutut.',T,'^celana'),
b('bot','Sepatu bot','Kulit hitam.',T,'^sepatu')]
tur=dict(t=10,henti=[['badan','Kenapa zirahnya dua papan terpisah?',[.02,-.36,.15],.3,.05,.55,'Mudah dipakai dan leluasa di bahu. Sisi badannya lebih terbuka, tetapi di sana ada lengan dan pelindung bahu.'],['telinga','Apakah ia masih bisa mendengar?',[.10,-.05,.02],1.1,.08,.45,'Masih, tetapi lebih redup. Kepingnya menggantung longgar di luar telinga.'],['tirai','Kenapa tengkuknya tertutup rapat?',[0,-.12,-.13],2.9,.08,.55],['pedang','Kenapa pedangnya digantung miring?',[.19,-.70,.10],1.2,.08,.80,'Dua tali menahannya hampir mendatar, jadi ujungnya tidak memukul kaki kuda.'],['tombak','Seberapa panjang tombaknya?',[-.35,.40,.205],-.4,.02,4.2,'Kira-kira empat meter. Pada masa itu pasukan berkuda menyerbu dengan tombak yang dipegang dua tangan.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='qiutara_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana ikat Qi Utara','縛褲','^celana__',1,'Kain','Celana putih yang diikat di bawah lutut.',T,.3,.05),
iv('bot','pakaian','Sepatu bot Qi Utara','靴','^sepatu__',2,'Kulit','Sepatu bot hitam.',T,.5,.1),
iv('jubah','pakaian','Jubah Qi Utara','袍','^jubah(dalam)?__',3,'Kain','Jubah merah selutut berkerah bulat.',D,.4,.08),
iv('zirah','zirah','Zirah liangdang','裲襠鎧','^zirah__',4,'Besi, tali, kulit','Papan dada dan papan punggung dari lempeng persegi.',D,.3,.08),
iv('rok','zirah','Rok zirah Qi Utara','','^(rok|sabuk)__',5,'Besi, tali, kulit','Dua lembar untuk menunggang, dengan sabuk kulit.',D,.3,.05),
iv('bahu','zirah','Pelindung bahu Qi Utara','披膊','^bahu__',6,'Besi, tali, kain','Empat lapis lempeng bertepi merah.',D,.7,.1),
iv('pedang','senjata','Pedang bergagang cincin','環首刀','^pedang__',7,'Besi, lak, perak','Pedang lurus dengan dua gelang gantungan.',D,1.0,.1),
iv('tabung','senjata','Tabung panah Qi Utara','箭箙','^tabung__',8,'Kulit, bambu, bulu','Tabung kulit dengan dua belas anak panah.',D,-1.2,.1),
iv('helm','helm','Helm Ye','兜鍪','helm',9,'Besi dan tali kulit','Helm bulat dengan pelindung telinga dan tirai tengkuk.',T,.55,.05),
iv('tombak','senjata','Tombak shuo','槊','^tombak__',10,'Baja, kayu berlak','Tombak pasukan berkuda sepanjang empat meter.',K,1.2,.02)]
banding=dict(
 semua=dict(isi='Pasukan berkuda berat dengan zirah dua papan.',kenapa='Pada masa ini kudanya sering ikut memakai zirah.',t=10),
 helm=dict(isi='Helm bulat dengan pelindung telinga dan tirai.',kenapa='Leher penunggang mudah diserang dari belakang dan dari bawah.',t=9),
 badan=dict(isi='Papan dada dan punggung dari lempeng besi.',kenapa='Lengan dan pinggang bebas bergerak untuk memegang tombak panjang.',t=4),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Kedua tangan dipakai untuk tombak.',t=10),
 kaki=dict(isi='Rok zirah terbelah dan celana yang diikat.',kenapa='Tiap lembar jatuh di satu sisi pelana.',t=5),
 senjata=dict(isi='Tombak shuo sepanjang empat meter.',kenapa='Menyerang lebih dulu sebelum lawan bisa menjangkau.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Jenis helm dari parit Ye, zirah liangdang, pelindung bahu, dan celana putih.','Song Bingling, The Paper, 2025','https://www.thepaper.cn/newsDetail_forward_30643054'),
S('Letak pedang dan tabung panah pada patung, dan warna zirahnya.','Laporan makam Xu Xianxiu, Sohu','https://www.sohu.com/a/481553397_121188364'),
S('Makam Wanzhang dengan 1.805 patung dan 90 penunggang berzirah.','People’s Daily, 2026','https://paper.people.com.cn/rmrb/pc/content/202602/28/content_30142689.html'),
S('Pakaian dan warna patung dari makam Wanzhang.','Sina Finance, 2026','https://finance.sina.com.cn/roll/2026-02-25/doc-inhnyupu5339007.shtml?froms=ggmp'),
S('Helm dari lima lempeng yang dipaku.','Sina: helm dari parit Ye','https://k.sina.cn/article_1656599057_62bdb21100100wca5.html'),
S('Parit di luar Gerbang Zhuming dan zirah di dalamnya.','Hebei Institute of Cultural Relics, 2024','http://www.hbswwkg.com/2024-07/17/content_9208202.html'),
S('Pedang Li Xian dengan dua gelang gantungan.','The Paper: pedang Li Xian','https://www.thepaper.cn/newsDetail_forward_1712201'),
S('Panjang tombak shuo menurut kamus Shiming.','iFeng: panjang tombak shuo','https://news.ifeng.com/c/7occeHrBOMI'),
S('Pangeran Lanling di Jinyong.','Beiqishu, jilid 11','https://zh.wikisource.org/wiki/%E5%8C%97%E9%BD%8A%E6%9B%B8/%E5%8D%B711'),
S('Letak dan alam kota Ye.','QQ News: kota Ye','https://news.qq.com/rain/a/20231212A010UP00')]
z=dict(id='qiutara',nama='Penunggang Qi Utara',tahun=560,tempat='Kota Ye, Hebei, Tiongkok, sekitar 560',sub='Dinasti Qi Utara',
 peta=dict(w='cina',x='Penunggang berzirah Qi Utara dengan zirah dua papan, helm dari parit kota Ye, dan tombak shuo.'),
 lambang='qi utara northern qi 北齊 china tiongkok cina ye 鄴城 linzhang hebei lanling 蘭陵王 wanzhang 灣漳 liangdang 裲襠 cavalry penunggang kuda rider lamellar lempeng besi iron shuo 槊 tombak lance ring pommel quiver tabung panah',
 pembuka='Helmnya ditemukan di dasar parit kota, bekas pertempuran lama. Selebihnya kami susun dari ratusan patung tanah liat di makam para bangsawan.',
 bahan=B,urut=['celana','sepatu','jubah','zirah','rok','bahu','pedang','tabung','helm','tombak'],ikut=dict(jubahdalam='jubah',sabuk='rok'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],sepatu=[0,-.05,.25,1.05],jubah=[0,.45,.05,1.1],jubahdalam=[0,.45,.05,1.1],zirah=[0,.05,.35,1.05],rok=[0,0,.32,1.05],sabuk=[0,0,.32,1.05],bahu=[0,.30,.05,1.08],pedang=[.25,0,.12,1.02],tabung=[-.25,0,.05,1.02],helm=[0,.46,.05,1.05],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[2.05,99],jubahdalam=[4.05,99],braies=[.98,99]),dekat=[[8.02,9.02]],ruang=[[0,.45,.12],[7.4,.50,.30],[8.4,.50,.30],[9.4,.50,2.40]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/qiutara/armour.json','w'),ensure_ascii=False)
