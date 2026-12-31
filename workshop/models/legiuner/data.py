# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/legiuner'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik dan sandal',0,'Tunik wol lebar di atas celana selutut, lalu sandal kulit bertali dengan paku besi di solnya.','Warna tunik legiuner masih diperdebatkan. Kami memilih wol yang tidak dicelup.','Pakai tunik',D),
L('Kain leher',1,'Selembar wol yang dililitkan di leher dan diselipkan ke balik zirah.','Relief di Roma memperlihatkan kain seperti ini. Bahan dan warnanya perkiraan kami.','Lilitkan kain leher',D),
L('Zirah pelat',2,'Lempeng besi yang disusun melingkari badan dan bahu. Zirahnya diikat di tengah dada dan punggung.','Susunannya mengikuti zirah yang ditemukan di Corbridge, dekat Tembok Hadrianus.','Kenakan zirah',T),
L('Sabuk dan belati',3,'Sabuk berpelat kuningan dengan empat tali berpaku di depan. Belatinya digantung di pinggul kiri.','Belati legiuner disebut pugio. Ukuran sabuk dan belati di sini perkiraan kami.','Pasang sabuk',D),
L('Pedang pendek',4,'Gladius di dalam sarungnya. Talinya melintang dari bahu kiri ke pinggul kanan.','Pada relief Romawi, prajurit biasa membawa pedang ini di sisi kanan.','Gantung pedang',D),
L('Helm',5,'Kubah besi dengan dua palang silang, pelindung pipi, dan sirip lebar di tengkuk.','Kami meniru jenis helm yang ditemukan di gua dekat Hebron. Ukurannya perkiraan.','Pakai helm',D),
L('Perisai besar',6,'Perisai kayu lapis yang melengkung, tinggi 100 cm, dengan tonjolan kuningan di tengah.','Perisai jenis ini disebut scutum. Gambar dan ukurannya perkiraan kami.','Angkat perisai',D),
L('Tombak lempar',7,'Tombak sepanjang kira-kira dua meter. Sepertiga atasnya berupa batang besi tipis.','Tombak ini disebut pilum. Ujungnya kecil supaya mudah menembus perisai.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Pelindung pipi',teks='Dua pelat berengsel dengan lekuk untuk mata dan mulut. Prajurit tetap bisa melihat dan berteriak.',keyakinan=T),
dict(nama='Sirip tengkuk',teks='Sirip lebar menahan tebasan ke leher dan bahu. Di atasnya ada pegangan untuk menjinjing helm.',keyakinan=T),
dict(nama='Pelindung dahi',teks='Palang tebal yang menonjol di depan. Tebasan dari atas tertahan sebelum mengenai wajah.',keyakinan=D),
dict(nama='Palang silang',teks='Dua palang besi dipaku di atas kubah. Di antaranya ada hiasan bulan sabit dari kuningan.',keyakinan=T),
dict(nama='Kubah besi',teks='Kubah dari satu lembar besi yang turun sampai ke tengkuk. Pelindung kecil menutup bagian atas telinga.',keyakinan=D),
dict(nama='Lapisan dalam',teks='Kain tebal yang membuat helm pas di kepala. Bagian ini perkiraan kami.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('pipi','Pelindung pipi','Lekuk depannya memberi ruang untuk mata dan mulut. Telinga dibiarkan terbuka supaya aba-aba terdengar.',T,'^kabuto_pipi'),
b('tengkuk','Sirip tengkuk','Lebarnya kira-kira 6 cm. Pegangan kecilnya dipakai untuk menjinjing atau menggantung helm.',D,'^kabuto_tengkuk'),
b('dahi','Pelindung dahi','Palang tebal di atas alis. Tebasan dari atas tertahan di sini.',D,'^kabuto_dahi'),
b('palang','Palang silang','Penguat ini sering dihubungkan dengan perang melawan bangsa Dacia. Hubungan itu belum pasti.',T,'^kabuto_palang'),
b('kubah','Kubah helm','Dibuat dari besi dengan tepi kuningan. Helm Romawi biasanya diberi lapisan kain di dalamnya.',D,'^kabuto_(kubah|dalam)'),
b('rambut','Rambut pendek','Rambut dipotong pendek, seperti banyak prajurit pada relief Romawi. Bentuknya perkiraan.',K,'^janggut'),
b('fokal','Kain leher','Wol yang menahan gesekan pelat besi di leher. Merahnya perkiraan, bukan warna seragam.',D,'^fokal'),
b('engsel','Engsel kuningan','Engsel berlobus menyambung tiga pelat pelindung bahu. Tiap daunnya dikunci dengan lima paku.',T,'^bahu__kuningan'),
b('bahu','Pelindung bahu','Satu pelat besar di pangkal bahu dan empat bilah yang lebih kecil. Bilahnya saling menindih, jadi lengan tetap bebas.',T,'^bahu'),
b('gesper','Gesper dan kait','Gesper menyatukan kedua belah dada. Kait di bawahnya mengunci bagian bahu ke lingkar badan.',T,'^dada__(kuningan|tali_kulit)'),
b('dada','Pelat dada dan punggung','Satu pelat besar di tiap sisi dada, dan tiga pelat kecil di tiap sisi punggung.',T,'^dada'),
b('ikatan','Kait pengikat','Tiap pasang kait diikat dengan tali kulit. Dua lingkar terbawah memang tidak punya kait.',T,'^lingkar__(kuningan|tali_kulit)'),
b('lingkar','Lingkar badan','Tujuh pasang bilah besi. Tiap bilah menutup tepi atas bilah di bawahnya, seperti genting.',T,'^lingkar'),
b('apron','Tali berpaku','Empat tali kulit dengan paku dan bandul logam. Kegunaannya belum jelas, mungkin lebih banyak untuk hiasan.',D,'^apron'),
b('pugio','Belati pugio','Bilahnya berbentuk daun. Sarungnya punya empat cincin, dan dua yang di atas dipakai untuk menggantungnya.',D,'^pugio'),
b('sabuk','Sabuk berpelat','Pelat kuningan dipaku pada tali kulit. Sabuk juga menjadi tanda bahwa pemakainya seorang prajurit.',D,'^sabuk'),
b('gagang','Gagang gladius','Pangkal bulat dari kayu dan pegangan tulang yang beralur untuk jari.',D,'^gladius__(kayu_gagang|tulang)'),
b('gladius','Gladius dan sarungnya','Panjang seluruhnya 70 cm. Mulut dan ujung sarungnya diperkuat pelat kuningan.',D,'^gladius'),
b('selempang','Tali pedang','Tali kulit yang melintang di dada, di atas zirah.',D,'^selempang'),
b('umbo','Tonjolan perisai','Kubah kuningan ini melindungi tangan yang menggenggam di baliknya. Bentuknya mengikuti temuan dari Sungai Tyne.',T,'^perisai__umbo'),
b('pegangan','Pegangan perisai','Satu batang kayu mendatar di balik tonjolan. Perisai dibawa dengan lengan lurus ke bawah.',D,'^perisai__kayu'),
b('perisai','Papan perisai','Tiga lapis bilah kayu tipis yang direkatkan bersilangan. Satu-satunya papan yang masih baik berasal dari abad ke-3.',D,'^perisai'),
b('pilum','Tombak pilum','Batang besinya kira-kira 60 cm. Balok kayu di tengah mengunci besi ke gagangnya.',D,'^pilum'),
b('tunik','Tunik wol','Potongannya sangat lebar, jadi kainnya jatuh sampai ke siku. Sabuk mengangkat ujungnya ke atas lutut.',D,'^tunik'),
b('celana','Celana selutut','Celana pendek seperti ini tampak pada relief legiuner di Adamclisi, Rumania. Cocok untuk cuaca Britania.',D,'^celana'),
b('caligae','Sandal caligae','Kulitnya dipotong berlubang-lubang dan diikat di depan. Paku besi di solnya mencengkeram tanah.',D,'^caligae')]
tur=dict(t=7,henti=[['lingkar','Apa nama zirah ini?',[.05,-.48,.12],.25,.05,.60,'Orang sekarang menyebutnya lorica segmentata. Nama itu baru muncul pada abad ke-16. Sebutan Romawinya tidak kita ketahui.'],['bahu','Bagaimana lengannya bergerak?',[.20,-.25,.03],.80,.18,.45],['palang','Kenapa ada besi silang di atasnya?',[0,.12,.03],.35,.45,.42],['umbo','Kenapa tengahnya menonjol?',[.28,-.70,.35],.45,.05,.60],['caligae','Kenapa sandalnya berpaku?',[.20,-1.58,.05],.55,.30,.40,'Paku besi membuat sol lebih awet dan tidak licin di tanah. Solnya terdiri dari beberapa lapis kulit.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='legiuner_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik dan sandal legiuner','','^(tunik|celana|caligae)__',1,'Wol, kulit, besi','Tunik wol lebar, celana selutut, dan sandal bertali dengan sol berpaku.',D,.35,.05),
iv('fokal','pakaian','Kain leher','focale','^fokal__',2,'Wol','Kain yang melindungi leher dari tepi pelat besi.',D,.35,.10),
iv('zirah','zirah','Zirah pelat Corbridge','lorica segmentata','^(lingkar|dada|bahu)__',3,'Besi, kuningan, kulit','Tujuh pasang lingkar badan, pelat dada dan punggung, serta pelindung bahu berlapis.',T,.45,.10),
iv('sabuk','senjata','Sabuk dan pugio','pugio','^(sabuk|apron|pugio)__',4,'Kulit, kuningan, besi','Sabuk berpelat dengan empat tali berpaku, dan belati di pinggul kiri.',D,.45,.05),
iv('gladius','senjata','Gladius','gladius','^(gladius|selempang)__',5,'Besi, kayu, tulang, kuningan','Pedang pendek 70 cm dalam sarung kulit, digantung di sisi kanan.',D,-.6,.05),
iv('helm','helm','Helm legiuner','','helm',6,'Besi, kuningan','Helm besi dengan palang silang, pelindung pipi, dan sirip tengkuk.',D,.55,.08),
iv('perisai','senjata','Perisai scutum','scutum','^perisai__',7,'Kayu, kulit, kuningan','Perisai melengkung setinggi 100 cm dengan tonjolan persegi di tengah.',D,.45,.05),
iv('pilum','senjata','Pilum','pilum','^pilum__',8,'Kayu, besi','Tombak lempar dua meter dengan batang besi 60 cm.',D,.3,.05)]
banding=dict(
 semua=dict(isi='Legiuner Romawi di sekitar Tembok Hadrianus, kira-kira tahun 125.',kenapa='Zirah pelat besi dipakai bersama perisai besar. Prajurit lain pada masa yang sama memakai baju rantai atau sisik.',t=8),
 helm=dict(isi='Helm besi terbuka dengan pelindung pipi dan sirip tengkuk.',kenapa='Wajah dan telinga terbuka, jadi prajurit bisa melihat barisan dan mendengar aba-aba.',t=6),
 badan=dict(isi='Lempeng besi yang diikat dengan tali dan kait.',kenapa='Pelat menahan tusukan lebih baik daripada rantai. Tapi kaitnya kecil dan sering harus diperbaiki.',t=3),
 perisai=dict(isi='Perisai melengkung setinggi 100 cm.',kenapa='Perisai ini menutup badan dari dagu sampai lutut, jadi kaki dan lengan tidak perlu dilapisi pelat.',t=7),
 kaki=dict(isi='Betis telanjang dan sandal berpaku.',kenapa='Pasukan berjalan jauh setiap hari. Kaki yang ringan lebih penting daripada pelindung betis.',t=1),
 senjata=dict(isi='Tombak lempar, pedang pendek, dan belati.',kenapa='Tombak dilempar lebih dulu. Setelah itu pertarungan dilanjutkan dengan pedang pendek dari balik perisai.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Susunan zirah Corbridge: tujuh pasang lingkar tipe B, pelat dada dan punggung, pelindung bahu, engsel, kait, bekas perbaikan, dan asal nama lorica segmentata.','M. C. Bishop: Lorica Segmentata, jilid I (2002)','https://lorseg.mcbishop.co.uk/wp-content/uploads/2020/09/Bishop2002.pdf'),
S('Masa pemakaian zirah tipe Corbridge, kira-kira tahun 40 sampai 140.','M. C. Bishop: The Corbridge Type','https://loricasegmentata.info/the-corbridge-type'),
S('Peti berisi zirah yang ditemukan di Corbridge pada 1964 dan dikubur sekitar tahun 122 sampai 138.','Wikipedia: Corbridge Hoard','https://en.wikipedia.org/wiki/Corbridge_Hoard'),
S('Surat dari Vindolanda tentang kiriman kaus kaki, sandal, dan dua celana dalam.','Roman Inscriptions of Britain: Tab. Vindol. 346','https://romaninscriptionsofbritain.org/inscriptions/TabVindol346'),
S('Tonjolan perisai Junius Dubitatus dari Sungai Tyne, dengan nama prajurit dan perwiranya.','Roman Inscriptions of Britain: RIB 2426.1','https://romaninscriptionsofbritain.org/inscriptions/2426.1'),
S('Helm berpalang silang dari gua dekat Hebron, dengan hiasan bulan sabit.','Wikipedia: Imperial helmet','https://en.wikipedia.org/wiki/Imperial_helmet'),
S('Pelindung pipi, sirip tengkuk, dan pegangan jinjing pada helm dari Hebron.','Imperium Romanum: 1800-year-old Roman helmet','https://imperiumromanum.pl/en/curiosities/1800-year-old-roman-helmet/'),
S('Perisai dari Dura-Europos: tiga lapis bilah kayu, 105,5 × 41 cm, abad ke-3.','Wikipedia: Scutum from Dura-Europos','https://en.wikipedia.org/wiki/Scutum_from_Dura-Europos'),
S('Tunik, warna pakaian, kain leher, celana selutut, dan sandal prajurit Romawi.','Tastes of History: How to dress as a Roman soldier','https://www.tastesofhistory.co.uk/post/how-to-dress-as-a-roman-soldier-part-one'),
S('Ukuran dan bagian pedang gladius tipe Pompeii.','Wikipedia: Gladius','https://en.wikipedia.org/wiki/Gladius'),
S('Bentuk belati pugio dan sarungnya yang bercincin empat.','Wikipedia: Pugio','https://en.wikipedia.org/wiki/Pugio'),
S('Panjang pilum, batang besinya, dan perdebatan tentang batang yang membengkok.','Wikipedia: Pilum','https://en.wikipedia.org/wiki/Pilum')]
z=dict(id='legiuner',nama='Legiuner Romawi',tahun=125,tempat='Britania utara, sekitar 125',sub='Eropa',
 peta=dict(w='eropa',x='Legiuner Romawi di sekitar Tembok Hadrianus, dengan zirah lempeng besi, helm berpalang silang, perisai melengkung, dan tombak lempar.'),
 lambang='romawi roman rome legiuner legionary legion prajurit soldier lorica segmentata zirah pelat segmented plate corbridge hadrian hadrianus tembok wall britania britain vindolanda galea helm helmet scutum perisai shield gladius pedang pendek short sword pugio belati dagger pilum tombak javelin caligae sandal cingulum sabuk belt tunik tunic focale',
 pembuka='Zirah lempeng ini mengikuti temuan dari Corbridge di Inggris utara. Sebuah peti berisi potongan zirah dikubur di sana sekitar tahun 122 sampai 138.',
 bahan=B,urut=['tunik','fokal','lingkar','sabuk','gladius','helm','perisai','pilum'],ikut=dict(celana='tunik',caligae='tunik',janggut='tunik',dada='lingkar',bahu='lingkar',apron='sabuk',pugio='sabuk',selempang='gladius'),tunda=['perisai'],
 datang=dict(tunik=[0,.45,.05,1.1],celana=[0,-.25,.1,1.08],caligae=[0,-.05,.25,1.05],janggut=[0,.02,.12,1.02],fokal=[0,.22,.10,1.1],lingkar=[0,0,.42,1.08],dada=[0,.40,.05,1.08],bahu=[0,.40,.05,1.08],sabuk=[0,0,.28,1.1],apron=[0,0,.28,1.05],pugio=[.12,0,.25,1],gladius=[-.30,.02,.10,1],selempang=[0,.35,.10,1.05],helm=[0,.46,.05,1.05],perisai=[.12,0,.35,1],pilum=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[1.05,99],braies=[.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.16],[5.4,.55,.40],[6.4,.62,.50],[7.4,.72,.62]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/legiuner/armour.json','w'),ensure_ascii=False)
