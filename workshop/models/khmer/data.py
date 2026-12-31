# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/khmer'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Cawat',0,'Kain sempit yang lewat di antara kaki. Lidah kainnya menjuntai di depan dan belakang.','Bentuk ini terlihat pada barisan prajurit di relief Bayon. Panjang dan warnanya perkiraan kami.','Lilitkan cawat',T),
L('Gulungan pinggang',1,'Lilitan kain setebal kira-kira delapan sentimeter di pinggang.','Gulungan ini menahan cawat tetap di tempat. Di relief bentuknya menonjol jelas.','Lilitkan gulungan',T),
L('Anting berat',2,'Anting perunggu kecil di cuping telinga.','Cuping yang panjang terlihat di relief. Bentuk antingnya tafsiran kami.','Pasang anting',D),
L('Tali pilin silang',3,'Dua tali pilin tebal, dari bahu menyilang di dada dan punggung.','Mungkin tali ini meredam sabetan. Sumber yang kami baca tidak sepakat soal kegunaannya.','Silangkan tali',D),
L('Tali di leher',4,'Satu lingkar tali tebal di leher, dengan ujung yang menjuntai di dada.','Hampir semua prajurit di bagian relief ini memakainya. Bahan seratnya perkiraan.','Kalungkan tali',T),
L('Memegang tombak',5,'Tombak bergagang tipis dengan mata kecil berbentuk daun.','Bentuk matanya dari relief. Panjang 193 cm adalah perkiraan, karena ukuran di relief tidak tepat.','Ambil tombak',D),
L('Perisai tinggi',6,'Perisai sempit yang melengkung, dengan ujung melebar dan tepi bermanik.','Bentuknya menutupi badan dari bahu sampai paha. Pegangan di baliknya perkiraan kami.','Angkat perisai',D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('rambut','Rambut pendek','Dipotong pendek dan disisir ke belakang, dengan garis rambut yang tegas. Prajurit ini tidak memakai helm.',T,'^rambut'),
b('anting','Sepasang anting','Cuping panjang seperti ini lazim di relief Khmer. Perunggu dan bentuk tetesnya tafsiran kami.',D,'^anting'),
b('ikatan','Ikatan tali','Lilitan serat gelap yang menyatukan tali leher. Rinciannya perkiraan.',K,'^tali__serat_gelap'),
b('leher','Tali di leher','Dibuat dari tiga utas yang dipilin. Ujung yang menjuntai juga terlihat di relief.',T,'^tali'),
b('silang','Tali pilin silang','Dulu ada yang mengira orang bertali ini tawanan. Keterangan foto reliefnya menolak dugaan itu: tali ini bagian dari pakaian.',D,'^silang'),
b('gulungan','Gulungan pinggang','Kain yang dililit beberapa kali sampai tebal.',T,'^gulungan'),
b('lidah','Lidah cawat','Ujung kain yang sempit di depan dan belakang. Garis merahnya perkiraan.',T,'^lidah'),
b('cawat','Cawat','Membiarkan paha terbuka, jadi mudah dipakai berjalan jauh dan menyeberangi sungai.',T,'^cawat'),
b('mata','Mata tombak','Kecil dan berbentuk daun, dengan kerah di pangkalnya. Besinya perkiraan.',D,'^tombak__(besi_tombak|rotan)'),
b('tombak','Gagang tombak','Di relief, gagangnya disandarkan di bahu saat berbaris.',D,'^tombak'),
b('manik','Tepi bermanik','Deretan tonjolan kecil di sepanjang tepi perisai, seperti di relief.',T,'^perisai__manik'),
b('pegangan','Pegangan perisai','Sisi dalam perisai tinggi tidak terlihat di relief. Tali ini perkiraan kami.',K,'^perisai__tali_pegangan'),
b('perisai','Perisai tinggi','Prajurit Cham memakai perisai yang sejenis, jadi perisai ini tidak cukup untuk mengenali orang Khmer.',D,'^perisai')]
tur=dict(t=5,henti=[['silang','Untuk apa tali di dadanya?',[0,-.38,.13],.25,.05,.75,'Kami belum tahu pasti. Satu sumber menyebutnya pelindung badan, sumber lain hanya menyebutnya bagian pakaian.'],['rambut','Di mana helmnya?',[0,.06,.05],.6,.10,.50,'Prajurit di bagian relief ini tidak memakai helm. Seorang utusan Tiongkok pada 1296 juga menulis hal yang sama.'],['anting','Kenapa telinganya beranting?',[.075,-.055,.0],1.2,.03,.34],['gulungan','Kenapa pinggangnya setebal itu?',[0,-.63,.14],.35,.05,.60]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='khmer_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('cawat','pakaian','Cawat Khmer','','^(cawat|lidah)__',1,'Kain','Cawat dengan lidah kain sempit di depan dan belakang.',T,.30,.05),
iv('gulungan','pakaian','Gulungan pinggang','','^gulungan__',2,'Kain','Lilitan kain tebal yang menahan cawat.',T,.35,.25),
iv('anting','pakaian','Anting berat','','^anting__',3,'Perunggu','Sepasang anting berbentuk tetes. Bentuknya tafsiran.',D,.40,.10),
iv('silang','zirah','Tali pilin silang','','^silang__',4,'Serat tumbuhan','Dua tali pilin tebal yang menyilang di dada dan punggung.',D,.35,.10),
iv('leher','zirah','Tali di leher','','^tali__',5,'Serat tumbuhan','Lingkar tali tebal dengan ujung menjuntai.',T,.30,.10),
iv('tombak','senjata','Tombak Khmer','','^tombak__',6,'Kayu, besi','Tombak bergagang tipis dengan mata daun kecil.',D,.3,.05,gulir=.6),
iv('perisai','senjata','Perisai tinggi Khmer','','^perisai__',7,'Kayu, kulit','Perisai melengkung setinggi 95 cm dengan tepi bermanik. Bahannya perkiraan.',D,.50,.05)]
banding=dict(
 semua=dict(isi='Prajurit jalan kaki Kerajaan Khmer, sekitar tahun 1200, mengikuti relief Bayon.',kenapa='Tidak ada perlengkapan prajurit Angkor yang utuh sampai sekarang. Relief batu menjadi sumber utamanya.',t=7),
 helm=dict(isi='Tanpa helm, hanya rambut pendek.',kenapa='Sebagian besar prajurit Khmer di relief ini tidak berhelm. Helm berbentuk bunga dipakai prajurit Cham.',t=3),
 badan=dict(isi='Tali pilin tebal di leher, dada, dan punggung.',kenapa='Dada lebih banyak dilindungi perisai. Fungsi talinya masih diperdebatkan.',t=5),
 perisai=dict(isi='Perisai tinggi dan sempit, kira-kira 95 kali 28 cm.',kenapa='Menutupi badan yang tidak berzirah, tetapi tetap cukup ringan untuk dibawa berbaris.',t=7),
 kaki=dict(isi='Kaki telanjang dan paha terbuka.',kenapa='Cocok untuk udara panas, tanah basah, dan jalan jauh.',t=2),
 senjata=dict(isi='Satu tombak bermata kecil.',kenapa='Prajurit lain di relief membawa perisai bundar atau senjata yang berbeda.',t=6))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); W='https://commons.wikimedia.org/wiki/File:'
sumber=[
S('Relief utama: prajurit berambut pendek dengan tali dada, cawat, tombak, dan perisai tinggi (separuh kiri foto).','Relief Bayon, Angkor Thom, foto 48',W+'Angkor_Thom-Bayon-48-Schlacht_im_Wald-2007-gje.jpg'),
S('Tali pilin dari dekat, gulungan pinggang, dan kaki telanjang.','Relief Bayon, Angkor Thom, foto 52',W+'Angkor_Thom-Bayon-52-Schlacht_im_Wald-2007-gje.jpg'),
S('Perisai tinggi bertepi manik dan mata tombak.','Relief Bayon, Angkor Thom, foto 44',W+'Angkor_Thom-Bayon-44-Schlacht_im_Wald-2007-gje.jpg'),
S('Keterangan bahwa tali di badan adalah bagian pakaian, bukan tanda tawanan.','Khmer Army, relief Bayon',W+'Khmer_Army_Bayon1104.jpg'),
S('Prajurit Cham dengan helm berbentuk bunga dan perisai sejenis.','Relief Bayon, Angkor Thom, foto 86',W+'Angkor_Thom-Bayon-86-Champa-Heer-2007-gje.jpg'),
S('Relief galeri selatan: prajurit Khmer yang “dilindungi tali melingkar”.','Wikipedia: Bayon','https://en.wikipedia.org/wiki/Bayon'),
S('Catatan Zhou Daguan (1296–97): prajurit bertelanjang kaki, membawa tombak dan perisai, tanpa zirah atau helm.','Wikipedia: The Customs of Cambodia','https://en.wikipedia.org/wiki/The_Customs_of_Cambodia')]
z=dict(id='khmer',nama='Prajurit Khmer',tahun=1200,tempat='Angkor, Kamboja, sekitar 1200',sub='Angkor, Kamboja',
 peta=dict(w='khmer',x='Prajurit jalan kaki Kerajaan Khmer pada masa Jayavarman VII, dengan tali pilin tebal di dada, tombak, dan perisai tinggi.'),
 lambang='khmer angkor bayon kamboja cambodia jayavarman prajurit infanteri infantry tali rope cawat loincloth sampot tombak spear perisai shield asia tenggara southeast asia cham champa zhou daguan',
 pembuka='Susunan ini mengikuti barisan prajurit di relief Candi Bayon, dari sekitar tahun 1200. Relief batu tidak berwarna, jadi semua warnanya perkiraan.',
 bahan=B,urut=['cawat','gulungan','anting','silang','tali','tombak','perisai'],ikut=dict(lidah='gulungan',rambut='cawat'),tunda=['perisai'],
 datang=dict(cawat=[0,0,.25,1.1],lidah=[0,0,.22,1.1],rambut=[0,.02,0,1.02],gulungan=[0,0,.20,1.15],anting=[0,-.10,.06,1.05],silang=[0,.42,.05,1.08],tali=[0,.42,.05,1.08],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(braies=[.98,99]),dekat=[[2.02,3.02]],ruang=[[0,.45,.16],[5.4,.58,.42]],
 langkah=langkah,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/khmer/armour.json','w'),ensure_ascii=False)
