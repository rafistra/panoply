# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/tadakatsu'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Baju dan celana dalam',0,'Baju lengan panjang dan celana longgar yang diserut di bawah lutut.','Kain menahan gesekan besi di kulit. Pakaian dalamnya tidak tersimpan bersama zirah, jadi bentuk dan warnanya perkiraan kami.','Pakai baju dalam',K),
L('Pembebat betis dan sandal',1,'Kain pembebat betis, kaus kaki belah, dan sandal jerami.','Sandal diikat sampai pergelangan supaya tidak lepas di lumpur. Bagian ini mengikuti kebiasaan zaman itu, bukan benda aslinya.','Ikat sandal',K),
L('Pelindung betis',2,'Suneate: kain rami biru tua, rantai, dan bilah besi tegak.','Kain dan tepi kulitnya tercatat. Jumlah dan bentuk bilahnya tidak dirinci, jadi kami mengikuti bentuk yang umum.','Pasang pelindung betis',D),
L('Pelindung paha',3,'Haidate: celemek rami warna kesemek dengan pelat kecil, bilah, dan bunga krisan besi di lutut.','Paha terbuka saat duduk atau naik kuda. Pelat kecil yang terpisah membuat celemek tetap lentur.','Ikat pelindung paha',T),
L('Lengan berantai',4,'Kote: lengan rami warna kesemek dengan rantai, bilah, dan pelat siku berbentuk krisan.','Panjangnya 71 cm. Siku harus bisa menekuk, jadi celah di antara pelat ditutup rantai.','Pasang lengan',T),
L('Badan dua bagian',5,'Dō dari bilah besi berlak hitam, disambung engsel, dengan rok tujuh panel.','Tepi atas tiap bilah dipotong menyerupai deretan sisik kecil. Tampilannya seperti zirah kuno, tetapi lebih cepat dibuat.','Tutup badan zirah',T),
L('Ikat pinggang kain',6,'Kain putih dililit di pinggang, lalu disimpul di depan.','Ikatan ini memindahkan sebagian beban dari bahu ke pinggul. Warna putihnya kami ambil dari potret abad ke-17.','Ikat pinggang',D),
L('Pedang di pinggul',7,'Pedang panjang digantung di pinggul kiri dengan dua tali.','Potretnya memperlihatkan pedang di sisi kiri. Bentuk dan ukuran yang ini contoh umum, bukan pedang miliknya.','Gantung pedang',K),
L('Tasbih besar',8,'Manik kayu berlapis daun emas, diselempangkan dari bahu kanan ke pinggang kiri.','Tasbih ini tercatat bersama zirahnya: 58 manik biasa, 2 manik induk, dan 8 penanda. Cerita bahwa ia mendoakan musuhnya hanya kabar turun-temurun.','Kenakan tasbih',T),
L('Topeng besi',9,'Topeng besi warna karat tanpa hidung, dengan pelindung leher empat tingkat.','Warna karatnya disengaja, bukan rusak. Lubang di bawah dagu berbentuk ruas bambu dan mengalirkan keringat.','Pasang topeng',T),
L('Helm bertanduk rusa',10,'Helm 12 bidang dengan sepasang tanduk rusa besar dan muka singa.','Tanduknya bukan tanduk asli, melainkan tiruan berongga berlapis lak hitam. Bisa dilepas, dan dikunci dengan pasak.','Pakai helm',T),
L('Memegang Tonbokiri',11,'Tombak bermata daun bambu. Panjang bilahnya kira-kira 43,6 cm.','Bilahnya masih ada, gagangnya tidak. Catatan tentang panjang gagang berbeda-beda. Kami memakai 3,94 m.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tanduk rusa',teks='Tiruan ringan berlapis lak hitam, berongga di dalam. Bentuk depannya kami ukur dari foto tahun 1915. Ketebalannya perkiraan.',keyakinan=T),
dict(nama='Muka singa',teks='Shigami, singa bertanduk dari kayu berlak dengan mata dan gigi logam. Raut mukanya perkiraan karena fotonya kurang jelas.',keyakinan=D),
dict(nama='Sayap kecil',teks='Fukigaeshi, lipatan runcing di kiri dan kanan dahi.',keyakinan=T),
dict(nama='Pelindung leher',teks='Shikoro empat tingkat dari pelat besi. Sisi luarnya dilapisi kulit hitam berkerut.',keyakinan=T),
dict(nama='Pelindung dahi',teks='Pinggiran besi yang lebar dan hampir datar di atas mata.',keyakinan=T),
dict(nama='Mangkuk helm',teks='Dua belas bidang besi berlak hitam dengan rusuk di antaranya. Tingginya kira-kira 17,8 cm.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Rami biru muda menjaga besi tidak menempel di kepala. Tali hitam mengikat helm di dagu. Letak talinya perkiraan.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('tanduk','Tanduk rusa','Tiruan berongga berlapis lak hitam, bukan tanduk asli. Hiasan sebesar ini membuat pemimpin mudah dikenali. Cerita tentang rusa yang menunjukkan jalan di sungai adalah legenda.',T,'^kabuto_tanduk'),
b('singa','Muka singa bertanduk','Shigami menggigit tepi helm. Dibuat dari kayu berlak hitam dengan mata dan gigi dari pelat logam. Dua tanduk tipisnya melengkung di depan tanduk rusa.',T,'^kabuto_singa'),
b('mangkuk','Mangkuk 12 bidang','Bidang besi berlak hitam bertemu di rusuk yang menonjol. Kubah berusuk lebih kaku daripada satu lembar polos.',T,'^kabuto_batok'),
b('dahi','Pelindung dahi','Pinggiran besi ini menahan sabetan dari atas dan silau matahari.',T,'^kabuto_visor'),
b('leher_helm','Pelindung leher helm','Empat tingkat pelat besi berlapis kulit hitam berkerut, digantung dengan tali hitam yang jarang. Tiap tingkat bisa bergerak.',T,'^kabuto_shikoro'),
b('sayap','Sayap kecil','Lipatan kecil di kiri dan kanan dahi. Bentuk runcingnya mengikuti foto tahun 1915.',T,'^kabuto_fukigaeshi'),
b('tali_dagu','Lapisan dan tali dagu','Rami biru muda di dalam helm tercatat di sumber. Tali hitam di bawah dagu kami tambahkan mengikuti cara pakai yang umum.',D,'^kabuto_dalam'),
b('topeng','Topeng warna karat','Besi tempa ini sengaja diberi warna karat yang rata. Hidungnya terbuka. Pelindung lehernya empat tingkat, tertutup tali hitam yang rapat. Pada potretnya ia tidak memakai topeng.',T,'^menpo'),
b('tasbih','Tasbih daun emas','Manik kayunya berbentuk seperti manik sempoa. Arah selempangnya mengikuti foto tahun 1915: dari bahu kanan ke pinggang kiri. Ukuran tiap manik perkiraan dari foto itu.',T,'^tasbih'),
b('engsel','Engsel dan bukaan','Bagian depan dan belakang disambung engsel besi. Kami menaruh engsel di kiri dan bukaannya di kanan, seperti lazimnya. Sumbernya tidak menyebut sisi.',D,('^do__besi_gelap',),('^do__tali_hitam',{'y':[-.60,-.42],'x':[-.4,-.13]})),
b('bahu','Pelat bahu','Dua pelat turun dari bahu dan diikat di dada. Tepinya dihias lukisan emas di atas lak. Pelindung bahu besar tidak ada pada zirah ini.',T,('^do__(lak|emas|tali_hitam)$',{'y':[-.36,-.08]})),
b('rok','Rok tujuh panel','Kusazuri dari kulit berlak, tujuh panel dan lima tingkat, tinggi 23 cm. Panelnya terpisah supaya kaki bebas melangkah.',T,('^do__',{'y':[-1.02,-.612]})),
b('badan','Badan dari bilah','Dada depan tiga tingkat, punggung atas empat, dan bagian bawah lima. Bilahnya diikat dua tali berdampingan yang jarang. Punggungnya tidak punya foto, jadi mengikuti catatan tertulis.',T,'^do__'),
b('siku','Krisan di siku','Pelat cembung berbentuk bunga krisan menutup ujung siku. Pelat berbentuk sama ada di lutut.',T,'^kote__lakkrisan','^haidate__lakkrisan'),
b('ketiak','Rantai ketiak','Wakibiki: rantai pada kain rami menutup celah di bawah lengan. Celah ini sering menjadi sasaran tusukan.',T,'^bahukain__rantai'),
b('lengan','Lengan berantai','Rami warna kesemek ditutup rantai, pelat persegi kecil di lengan atas, dan bilah sempit di lengan bawah. Susunan pelatnya kami tafsirkan dari catatan.',D,'^kote','^bahukain'),
b('paha','Pelindung paha','Haidate setinggi 51,5 cm. Bahannya sama dengan lengan: rami kesemek, rantai, pelat kecil, dan bilah. Tepinya kulit warna nila.',T,'^haidate'),
b('betis','Pelindung betis','Suneate setinggi 29 cm dari rami biru tua, bertepi kulit nila. Jumlah bilahnya perkiraan.',D,'^suneate'),
b('ikat_pinggang','Ikat pinggang','Kain putih seperti pada potret abad ke-17. Bentuk simpulnya perkiraan.',D,'^obi'),
b('pedang','Pedang','Pedang melengkung bermata satu, digantung dengan mata ke bawah. Contoh umum sekitar tahun 1600, bukan milik Tadakatsu.',K,'^tachi'),
b('bilah_tombak','Bilah Tonbokiri','Karya Fujiwara Masazane, panjang 43,6 cm dan lebar 3,6 cm. Namanya berarti pemotong capung. Alurnya berukir, tetapi rincian ukirannya belum kami pastikan, jadi tidak kami gambar.',T,'^tombak__baja'),
b('gagang','Gagang tombak','Gagang aslinya hilang. Ada catatan yang menulis 3,94 m, ada pula yang menulis 6 m. Lak hitam dan kerang mutiara disebut di sumber, letaknya perkiraan kami.',D,'^tombak'),
b('baju','Baju dan celana dalam','Kain longgar di bawah besi. Warna dan potongannya perkiraan, karena pakaian dalamnya tidak tersimpan.',K,'^shitagi','^lengandalam','^hakama'),
b('kaki','Kaus kaki dan sandal','Kaus kaki belah di ibu jari, supaya tali sandal bisa lewat. Sandalnya dari jerami, murah dan mudah diganti.',K,'^kyahan','^tabi','^waraji')]
tur=dict(t=11,henti=[['tanduk','Apakah tanduknya asli?',[0,.36,.03],.35,.05,1.15],['singa','Kenapa ada singa di dahi?',[0,.085,.13],.25,.05,.42],['topeng','Kenapa topengnya seperti berkarat?',[0,-.09,.10],.45,.02,.5],['tasbih','Untuk apa tasbih sebesar ini?',[.0,-.42,.15],-.2,.05,.85,'Tasbih adalah alat berdoa dalam agama Buddha. Kenapa Tadakatsu memakainya di atas zirah tidak tertulis di sumber yang kami temukan.'],['badan','Kenapa bilahnya bergerigi?',[-.05,-.46,.13],-.5,.05,.55,'Tepi bilah dipotong supaya tampak seperti ratusan sisik kecil, gaya zirah yang lebih tua. Padahal tiap baris hanya satu bilah besi.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='tadakatsu_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('baju','pakaian','Baju dan celana dalam','shitagi, hakama','^(shitagi|lengandalam|hakama)__',1,'Rami atau sutra','Baju lengan panjang dan celana longgar yang diserut di bawah lutut. Bentuk dan warnanya perkiraan.',K,.35,.05),
iv('sandal','pakaian','Pembebat betis dan sandal','kyahan, tabi, waraji','^(kyahan|tabi|waraji)__',2,'Kain, jerami','Kain betis, kaus kaki belah, dan sandal jerami yang diikat sampai pergelangan.',K,.6,.15),
iv('suneate','zirah','Pelindung betis','suneate','^suneate__',3,'Rami, besi berlak, kulit','Rami biru tua dengan rantai dan bilah tegak. Tinggi aslinya 29 cm.',D,.4,.08),
iv('haidate','zirah','Pelindung paha','haidate','^haidate__',4,'Rami, besi berlak','Celemek warna kesemek dengan pelat lutut berbentuk krisan. Tinggi aslinya 51,5 cm.',T,.3,.08),
iv('kote','zirah','Lengan berantai','kote','^(kote|bahukain)__',5,'Rami, besi','Rantai, pelat kecil, bilah, pelat siku krisan, dan pelindung punggung tangan. Panjang aslinya 71 cm.',T,.35,.05),
iv('do','zirah','Badan dua bagian','nimai-dō','^do__',6,'Besi berlak, kulit, tali','Bilah besi berlak hitam bertepi seperti sisik, dengan rok tujuh panel dari kulit. Tinggi badannya 39 cm.',T,.45,.08),
iv('ikat_pinggang','pakaian','Ikat pinggang','uwa-obi','^obi__',7,'Kain','Kain putih yang dililit di pinggang, mengikuti potretnya.',D,.2,.3),
iv('pedang','senjata','Pedang gantung','tachi','^tachi__',8,'Baja, kayu berlak','Pedang panjang dalam sarungnya. Contoh umum, bukan milik Tadakatsu.',K,1.5,.1),
iv('tasbih','pakaian','Tasbih besar','','^tasbih__',9,'Kayu, daun emas, benang','Enam puluh delapan manik berbentuk sempoa dan dua rumbai merah.',T,.1,.1),
iv('topeng','helm','Topeng besi','hōate','^menpo__',10,'Besi tempa','Topeng tanpa hidung berwarna karat, lebarnya 16 cm, dengan pelindung leher empat tingkat.',T,.5,.05),
iv('helm','helm','Helm bertanduk rusa','kabuto','helm',11,'Besi berlak, kayu, kulit','Mangkuk 12 bidang, muka singa, dan tanduk rusa tiruan yang bisa dilepas.',T,.35,.05),
iv('tombak','senjata','Tonbokiri','ōmi-yari','^tombak__',12,'Baja, kayu berlak','Tombak bermata daun bambu. Bilahnya karya Fujiwara Masazane. Gagang aslinya tidak tersimpan.',D,.0,.1,gulir=.75)]
banding=dict(
 semua=dict(isi='Zirah hitam milik satu orang: Honda Tadakatsu, panglima Tokugawa Ieyasu.',kenapa='Susunan dan ukurannya tercatat karena zirah aslinya masih ada dan menjadi Properti Budaya Penting Jepang.',t=11),
 helm=dict(isi='Helm 12 bidang dengan tanduk rusa tiruan, muka singa, dan topeng warna karat.',kenapa='Pemimpin harus gampang dikenali dari jauh, sambil muka dan lehernya tetap tertutup.',t=11),
 badan=dict(isi='Bilah besi bertepi seperti sisik, dua bagian berengsel, dan rok tujuh panel.',kenapa='Satu bilah menggantikan puluhan sisik, jadi lebih kaku dan lebih cepat dibuat.',t=7),
 perisai=dict(isi='Tidak membawa perisai tangan.',kenapa='Tombak panjang butuh dua tangan. Perlindungan dipindah ke lengan dan badan.',t=7),
 kaki=dict(isi='Celemek berantai dengan krisan besi di lutut dan pelindung betis berbilah.',kenapa='Pelat kecil di atas kain tetap lentur saat berlari atau duduk di kuda.',t=4),
 senjata=dict(isi='Tombak Tonbokiri dan pedang gantung sebagai cadangan.',kenapa='Tombak menjangkau lebih jauh daripada pedang, baik dari kuda maupun saat berdiri.',t=12))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Penetapan zirah sebagai Properti Budaya Penting tahun 1977, beserta susunan tiap bagian: helm 12 bidang, tanduk dan muka singa, topeng, badan, rok, lengan, pelindung kaki, dan tasbih.','Badan Kebudayaan Jepang: basis data properti budaya','https://kunishitei.bunka.go.jp/heritage/detail/201/7158'),
S('Ukuran zirah: badan 39,0 cm, rok 23,0 cm, lengan 71,0 cm, pelindung paha 51,5 cm, pelindung betis 29,0 cm, topeng 16,0 cm.','Bunka Isan Online (Badan Kebudayaan Jepang)','https://online.bunka.go.jp/db/heritages/detail/210439'),
S('Foto zirah dari depan, terbit tahun 1915. Dari sini kami mengukur bentuk tanduk, dan melihat letak tasbih serta susunan badan.','Wikimedia Commons: Armor of Honda Tadakatsu','https://commons.wikimedia.org/wiki/File:Armor_of_Honda_Tadakatsu.jpg'),
S('Potret abad ke-17: pedang di sisi kiri, kain putih di pinggang, tasbih di bahu kanan, dan tanpa topeng.','Wikimedia Commons: Portrait of Honda Tadakatsu','https://commons.wikimedia.org/wiki/File:Portrait-Honda-Tadakatsu.jpg'),
S('Ringkasan catatan tentang Tonbokiri: bentuk bilah, pembuatnya, dan panjang gagang yang berbeda-beda.','Wikipedia bahasa Jepang: Tonbokiri','https://ja.wikipedia.org/wiki/%E8%9C%BB%E8%9B%89%E5%88%87')]
z=dict(id='tadakatsu',nama='Honda Tadakatsu',tahun=1600,tempat='Mikawa dan Ise, Jepang, sekitar 1600',sub='Mikawa dan Ise',
 peta=dict(w='jepang',x='Panglima Tokugawa Ieyasu sekitar tahun 1600, dengan helm bertanduk rusa, tasbih besar, dan tombak Tonbokiri.'),
 lambang='honda tadakatsu heihachiro tokugawa samurai tanduk rusa kabuto tasbih tombak tonbokiri capung zirah hitam jepang',
 pembuka='Zirah ini milik Honda Tadakatsu, panglima Tokugawa Ieyasu. Benda aslinya masih ada, dan catatan resminya menjadi acuan kami.',
 bahan=B,urut=['shitagi','kyahan','suneate','haidate','kote','do','obi','tachi','tasbih','menpo','helm','tombak'],
 ikut=dict(lengandalam='shitagi',hakama='shitagi',tabi='kyahan',waraji='kyahan',bahukain='kote'),
 datang=dict(shitagi=[0,.45,.05,1.1],lengandalam=[0,.45,.05,1.1],hakama=[0,-.25,.1,1.08],kyahan=[0,.05,.25,1.05],tabi=[0,-.05,.25,1.05],waraji=[0,-.05,.25,1.05],suneate=[0,0,.32,1.05],haidate=[0,0,.32,1.05],kote=[0,.05,.25,1.08],bahukain=[0,.05,.25,1.08],do=[0,.05,.38,1.12],obi=[0,0,.25,1.12],tachi=[.30,.02,.05,1],tasbih=[0,.10,.32,1.08],menpo=[0,-.03,.28,1.05],helm=[0,.42,.05,1.05],tombak=[-.35,0,.12,1]),
 sembunyi=dict(lengandalam=[4.94,99]),dekat=[[9.02,11.02]],ruang=[[0,.45,.16],[9,.55,.20],[10,.55,.32],[10.5,.55,.70],[11.05,.55,.70],[11.4,.75,2.90]],atas_dekat=.70,
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/tadakatsu/armour.json','w'),ensure_ascii=False)
