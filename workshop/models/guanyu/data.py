# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/guanyu'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Jubah dan celana',0,'Jubah sebatas lutut dengan kerah silang, dan celana longgar yang diikat di bawah lutut.','Kain menahan gesekan besi di kulit. Kerah kiri menutup kanan, seperti kebiasaan Han. Warnanya perkiraan: jubah hijau baru muncul di gambar yang jauh lebih muda.','Pakai jubah',D),
L('Pembebat betis dan sepatu',1,'Pita kain dililit dari pergelangan kaki sampai bawah lutut, lalu sepatu kulit bersol tebal.','Pembebat menahan otot betis saat berjalan jauh dan menjaga celana tidak tersangkut. Bentuk rincinya perkiraan kami.','Lilit pembebat',K),
L('Zirah berlengan pendek',2,'Lebih dari seribu lempeng besi kecil dijahit menjadi satu baju, dengan lengan pendek berbentuk tabung.','Orang Tiongkok menyebutnya tongxiu kai. Bentuknya kami ambil dari patung prajurit di Luoyang, kira-kira 50 sampai 100 tahun sesudah Guan Yu.','Kenakan zirah',D),
L('Sabuk dan tanda pangkat',3,'Sabuk kulit berkait perunggu, dengan pita ungu dan cap emas kecil.','Sabuk memindahkan sebagian beban zirah ke pinggul. Cap emas berpita ungu adalah tanda resmi jenderal setingkat Guan Yu.','Kaitkan sabuk',D),
L('Pedang bergagang cincin',4,'Pedang lurus bermata satu, panjangnya 111,5 cm, digantung di pinggang kiri.','Ini senjata samping yang umum di masa itu. Pedang Han akhir yang ditemukan panjangnya antara 85 dan 114 cm.','Gantung pedang',D),
L('Ikat kepala',5,'Rambut digelung di puncak kepala, lalu dibungkus kain gelap.','Laki-laki dewasa tidak memotong rambutnya. Gelungnya sekaligus menjadi ganjal di dalam helm.','Ikat rambut',D),
L('Helm besi',6,'Lempeng besi tegak disusun menjadi kubah, dengan pelindung telinga dan leher.','Lengkung di dahi dan rusuk tegaknya mengikuti patung Luoyang. Jambul bulunya perkiraan kami.','Pakai helm',D),
L('Memegang tombak',7,'Tombak bermata besi dengan rumbai bulu putih. Panjang seluruhnya 2,6 m.','Guan Yu tercatat menusuk Yan Liang dari atas kuda. Golok besar Naga Hijau baru muncul dalam cerita yang ditulis lebih dari seribu tahun kemudian.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Jambul bulu',teks='Bulu putih di puncak helm. Patung Luoyang hanya memperlihatkan tabungnya, jadi bulu dan warnanya perkiraan.',keyakinan=K),
dict(nama='Puncak helm',teks='Tutup kecil dengan tabung tegak. Bentuk ini terlihat pada patung Luoyang.',keyakinan=D),
dict(nama='Pelindung telinga',teks='Lempeng kecil yang bertumpuk di atas kulit, menggantung di kedua sisi muka.',keyakinan=D),
dict(nama='Pelindung leher',teks='Lempeng kecil bertingkat menutup tengkuk dan tetap bisa bergerak.',keyakinan=D),
dict(nama='Pelindung dahi',teks='Pita besi dengan ujung melengkung ke bawah di tengah dahi, seperti pada patung Luoyang.',keyakinan=D),
dict(nama='Kubah helm',teks='34 lempeng besi panjang berdiri berdampingan dan saling menindih, diikat tali.',keyakinan=D),
dict(nama='Lapisan dalam',teks='Kain tebal menjaga besi tidak menyentuh kepala. Tali mengikat helm di bawah dagu. Bagian ini perkiraan.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('jambul','Jambul bulu','Bulu putih ini perkiraan kami. Patung Luoyang punya tabung di puncak helm, tetapi isinya tidak tersisa.',K,'^kabuto_jambul','^kabuto_puncak'),
b('dahi','Pelindung dahi','Tepi bawahnya meruncing di antara alis. Lengkung seperti ini terlihat jelas pada patung prajurit Jin Barat di Luoyang.',D,'^kabuto_dahi'),
b('kubah','Kubah lempeng tegak','Lempeng panjang lebih mudah ditempa daripada mangkuk besi utuh. Kalau satu penyok, cukup satu itu yang diganti.',D,'^kabuto_batok'),
b('telinga','Pelindung telinga','Lempeng kecil di atas kulit menutup pelipis dan telinga. Mukanya tetap terbuka supaya jenderal bisa melihat dan memberi perintah.',D,'^kabuto_pipi'),
b('leher','Pelindung leher','Empat tingkat lempeng menutup tengkuk. Jumlah tingkatnya mengikuti helm besi Han yang ditemukan di Xi’an.',D,'^kabuto_leher'),
b('tali_dagu','Lapisan dan tali dagu','Kain di dalam helm meredam benturan, talinya menahan helm saat berkuda. Keduanya tidak tersisa dari masa itu.',K,'^kabuto_dalam'),
b('janggut','Janggut panjang','Catatan abad ke-3 menyebut janggut Guan Yu indah. Panjangnya tidak ditulis. Cerita yang lebih muda membuatnya makin panjang.',D,'^janggut'),
b('ikat','Ikat kepala','Kain gelap membungkus gelung rambut. Warna dan cara ikatnya perkiraan.',D,'^ikat'),
b('ujung_lengan','Ujung lengan zirah','Lajur besi panjang berdiri di ujung lengan. Rusuk tegak seperti ini terlihat pada patung Luoyang.',D,'^lenganz__lajur'),
b('bukaan','Bukaan di sisi kanan','Zirah dibuka di sisi kanan, lalu diikat tali. Letaknya mengikuti zirah besi Han dari Xi’an.',D,('^zirah__tali_kulit',{'x':[-.4,-.10]})),
b('zirah','Baju lempeng besi','Lebih dari seribu lempeng. Tiap baris menindih baris di bawahnya, jadi tusukan dari atas mengenai dua lapis besi. Ukuran lempengnya mengikuti lempeng Han yang umum.',D,'^zirah__','^lenganz__'),
b('cap','Cap emas dan pita ungu','Buku sejarah Han menulis bahwa jenderal besar memegang cap emas berpita ungu. Apakah dibawa ke medan perang, kami tidak tahu.',D,'^sabuk__(emas|pita_ungu)'),
b('sabuk','Sabuk berkait','Kait perunggu masuk ke lubang di ujung sabuk. Kait seperti ini umum di zaman Han.',D,'^sabuk'),
b('cincin','Gagang bercincin','Cincin di ujung gagang menahan tangan supaya tidak tergelincir. Bisa juga dipasangi tali.',D,('^golok__besi_gelap',),),
b('pedang','Pedang lurus','Bermata satu dan lurus. Panjang seluruhnya 111,5 cm, masih dalam kisaran pedang Han akhir yang ditemukan. Sarung berlaknya perkiraan.',D,'^golok'),
b('mata_tombak','Mata tombak','Besi bermata dua yang disarungkan ke gagang. Ukurannya perkiraan, karena kami belum menemukan contoh yang tercatat lengkap.',K,'^tombak__(baja|besi_gelap)'),
b('tombak','Tombak','Buku dari sekitar tahun 200 menulis tombak kuda sepanjang 4,3 m dan gagang dari pinus. Yang ini 2,6 m, ukuran untuk dipegang sambil berdiri.',K,'^tombak'),
b('jubah','Jubah dan celana','Jubah berkerah silang dan celana longgar. Warna merah tua ini perkiraan. Jubah hijau baru muncul di gambar yang lebih muda.',D,'^jubah','^celana'),
b('kaki','Pembebat dan sepatu','Kain dililit sampai bawah lutut, lalu sepatu kulit. Bentuk rincinya perkiraan.',K,'^pembebat','^sepatu')]
tur=dict(t=7,henti=[['janggut','Benarkah janggutnya sepanjang itu?',[0,-.20,.12],.30,.05,.75],['dahi','Kenapa tepi helmnya melengkung?',[0,.085,.12],.25,.05,.45],['zirah','Berapa banyak lempeng besinya?',[.03,-.46,.13],-.35,.05,.6,'Model ini memakai lebih dari seribu lempeng. Zirah besi Han dari Xi’an, yang lempengnya lebih kecil, memakai 2.857 buah dan beratnya sekitar 16,5 kg.'],['ujung_lengan','Kenapa lengannya pendek?',[.25,-.34,.03],.9,.05,.6,'Lengan pendek menutup bahu dan ketiak, sementara siku tetap bebas menekuk. Orang Tiongkok menyebut bentuk ini tongxiu kai, zirah berlengan tabung.'],['cap','Kenapa ada pita ungu?',[-.10,-.70,.14],-.35,.05,.5]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='guanyu_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('jubah','pakaian','Jubah dan celana','','^(jubah|celana)__',1,'Rami atau sutra','Jubah berkerah silang sebatas lutut dan celana longgar. Warnanya perkiraan.',D,.35,.05),
iv('sepatu','pakaian','Pembebat betis dan sepatu','','^(pembebat|sepatu)__',2,'Kain, kulit','Pita kain yang dililit dari pergelangan sampai bawah lutut, dan sepatu bersol tebal.',K,.6,.15),
iv('zirah','zirah','Zirah berlengan pendek','tongxiu kai','^(zirah|lenganz)__',3,'Besi, kulit, tali','Baju dari lebih dari seribu lempeng besi, dengan lengan pendek berbentuk tabung dan bukaan di sisi kanan.',D,.45,.08),
iv('sabuk','pakaian','Sabuk dan cap jenderal','','^sabuk__',4,'Kulit, perunggu, sutra','Sabuk berkait perunggu dengan cap emas berpita ungu, tanda resmi jenderal besar.',D,-.25,.12),
iv('pedang','senjata','Pedang bergagang cincin','huanshou dao','^golok__',5,'Baja, kayu berlak','Pedang lurus bermata satu dalam sarungnya. Panjang seluruhnya 111,5 cm.',D,1.5,.1),
iv('ikat','pakaian','Ikat kepala','','^ikat__',6,'Kain','Kain gelap yang membungkus gelung rambut di dalam helm.',D,.5,.1),
iv('helm','helm','Helm lempeng besi','doumou','helm',7,'Besi, kulit, kain','Kubah dari 34 lempeng tegak dengan pelindung dahi, telinga, dan leher.',D,.35,.05),
iv('tombak','senjata','Tombak','mao','^tombak__',8,'Baja, kayu berlak','Tombak lurus sepanjang 2,6 m dengan rumbai bulu putih. Panjang dan rumbainya perkiraan.',K,.0,.1,gulir=.75)]
banding=dict(
 semua=dict(isi='Jenderal Tiongkok sekitar tahun 219, disusun dari patung, catatan, dan temuan makam.',kenapa='Zirah milik Guan Yu tidak pernah ditemukan. Ini zirah jenderal pada masanya, bukan salinan bendanya.',t=8),
 helm=dict(isi='Kubah dari 34 lempeng tegak, dengan lengkung dahi dan pelindung telinga.',kenapa='Lempeng panjang mudah ditempa dan diganti satu per satu. Mukanya terbuka supaya bisa memberi perintah.',t=8),
 badan=dict(isi='Lebih dari seribu lempeng besi yang diikat tali, menyatu dengan lengan pendek.',kenapa='Lempeng yang bertumpuk tetap lentur, jadi pemakainya bisa berkuda dan menusuk.',t=3),
 perisai=dict(isi='Tidak membawa perisai pada model ini.',kenapa='Patung dari abad ke-3 dan ke-4 ada yang memegang perisai. Kami memilih tombak, senjata yang tercatat dipakai Guan Yu.',t=8),
 kaki=dict(isi='Pembebat kain dan sepatu kulit, tanpa besi di betis.',kenapa='Rok zirahnya pendek. Kaki dibiarkan ringan untuk berkuda dan berjalan jauh.',t=2),
 senjata=dict(isi='Tombak 2,6 m dan pedang lurus bergagang cincin.',kenapa='Tombak untuk menusuk dari jauh, pedang sebagai cadangan. Golok Naga Hijau berasal dari novel.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
WS='https://zh.wikisource.org/wiki/'
sumber=[
S('Patung prajurit Jin Barat (265–316) di Museum Luoyang: helm berlengkung dahi, zirah bersisik, lengan pendek berujung rusuk tegak, sabuk, dan rok pendek.','Wikimedia Commons: Western Jin Pottery Warrior, Luoyang','https://commons.wikimedia.org/wiki/File:Western_Jin_Pottery_Warrior,_Luoyang.jpg'),
S('Patung penjaga makam abad ke-3 sampai ke-4 dengan sikap melempar tombak dan memegang perisai.','Kaikodo: A Large Earthenware Guardian Warrior','https://www.kaikodo.com/art/a-large-earthenware-guardian-warrior%E5%8A%A0%E5%BD%A9%E9%99%B6%E5%A4%A7%E6%AD%A6%E5%A3%AB%E4%BF%91/'),
S('Riwayat Guan Yu dari abad ke-3: menusuk Yan Liang dari atas kuda, luka panah di lengan kiri, janggut yang indah, dan pangkat jenderal. Zirahnya tidak disebut.','Sanguozhi (Catatan Tiga Kerajaan), jilid 36',WS+'%E4%B8%89%E5%9C%8B%E5%BF%97/%E5%8D%B736'),
S('Jenderal depan, belakang, kiri, dan kanan memegang cap emas berpita ungu.','Hanshu (Kitab Han), jilid 19',WS+'%E6%BC%A2%E6%9B%B8/%E5%8D%B7019'),
S('Nama dan panjang tombak sekitar tahun 200: tombak kuda sekitar 4,3 m, dan gagang dari pinus.','Shiming, jilid 7','https://zh.wikisource.org/zh-hant/%E9%87%8B%E5%90%8D/%E5%8D%B7%E7%AC%AC%E4%B8%83'),
S('Zirah dan helm besi Han dari pinggir utara Xi’an: 2.857 lempeng, sekitar 16,5 kg, bukaan di kanan, dan pelindung leher empat tingkat. Benda ini sekitar 400 tahun lebih tua dari Guan Yu.','Laporan Bai Rongjin (Kaogu, 1998), dimuat ulang di 163.com','https://www.163.com/dy/article/GNQ26BL30552DWVT.html'),
S('Pedang Han akhir bergagang cincin panjangnya antara 85 dan 114 cm.','Wikipedia: Dao (Chinese sword)','https://en.wikipedia.org/wiki/Dao_(Chinese_sword)'),
S('Novel abad ke-14 yang memberi Guan Yu golok Naga Hijau seberat 82 kati.','Sanguo yanyi (Kisah Tiga Kerajaan), bab 1',WS+'%E4%B8%89%E5%9C%8B%E6%BC%94%E7%BE%A9/%E7%AC%AC001%E5%9B%9E'),
S('Golok bergagang panjang belum terbukti ada di zaman Guan Yu. Buku yang menyebutnya berasal dari abad ke-11.','Wikipedia: Guandao','https://en.wikipedia.org/wiki/Guandao')]
z=dict(id='guanyu',nama='Guan Yu',tahun=219,tempat='Jingzhou, Tiongkok, sekitar 219',sub='Jingzhou',
 peta=dict(w='cina',x='Jenderal Liu Bei di akhir zaman Han, dengan zirah lempeng besi berlengan pendek dan tombak.'),
 lambang='guan yu guanyu kwan kong tiga kerajaan three kingdoms sam kok shu han liu bei zhang fei jenderal zirah lempeng tongxiu kai tombak golok naga hijau guandao cina tiongkok china',
 pembuka='Zirah Guan Yu tidak pernah ditemukan. Yang ini zirah jenderal pada masanya, disusun dari patung, catatan, dan temuan makam.',
 bahan=B,urut=['jubah','pembebat','zirah','sabuk','golok','ikat','helm','tombak'],ikut=dict(celana='jubah',janggut='jubah',sepatu='pembebat',lenganz='zirah'),
 datang=dict(jubah=[0,.45,.05,1.1],celana=[0,-.25,.1,1.08],janggut=[0,.02,.12,1.02],pembebat=[0,.05,.25,1.05],sepatu=[0,-.05,.25,1.05],zirah=[0,.45,.05,1.1],lenganz=[0,.45,.05,1.1],sabuk=[0,0,.28,1.1],golok=[.30,.02,.05,1],ikat=[0,.25,0,1.05],helm=[0,.42,.05,1.05],tombak=[-.35,0,.12,1]),
 dekat=[[5.02,7.02]],ruang=[[0,.45,.16],[5.4,.55,.24],[6.4,.55,.42],[7.0,.55,.42],[7.4,.75,1.60]],atas_dekat=.42,
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/guanyu/armour.json','w'),ensure_ascii=False)
