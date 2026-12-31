# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/usmani'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana longgar',0,'Celana wol yang longgar di paha dan masuk ke dalam sepatu bot.','Kami tidak menemukan pakaian prajurit Usmani dari sekitar 1500. Potongan dan warnanya perkiraan.','Pakai celana',K),
L('Jubah pendek',1,'Jubah berlapis berlengan panjang dengan kancing di depan.','Lapisan kain seperti ini perlu supaya cincin rantai tidak menekan kulit. Modelnya perkiraan kami.','Pakai jubah',K),
L('Sepatu bot',2,'Sepatu bot kulit yang lentur, tingginya sampai di bawah lutut.','Sol datar tanpa pelat besi memudahkan kaki masuk ke sanggurdi. Ini juga perkiraan.','Pakai sepatu bot',K),
L('Pelindung betis',3,'Satu pelat panjang di tulang kering dan dua pelat sempit di sampingnya, disambung rantai.','Ukurannya mengikuti sepasang pelindung betis di Museum Metropolitan New York: 39,7 cm.','Pasang pelindung betis',T),
L('Pelindung paha dan lutut',4,'Tujuh lajur pelat baja pada lembar rantai, dengan cangkang di lutut.','Orang Turki menyebutnya dizçek. Bagian belakangnya terbuka dan sisi dalamnya menyempit, cocok untuk menunggang kuda.','Pasang pelindung paha',T),
L('Baju rantai berpelat',5,'Baju rantai yang terbuka di depan, dengan baris pelat baja di perut, sisi, dan punggung.','Pelat ada di tempat yang bisa ditutup tanpa menghambat gerak. Bahu dan dada tetap rantai.','Pakai baju rantai',T),
L('Pelindung lengan',6,'Pelat melengkung dari pergelangan sampai siku, dengan lidah rantai di punggung tangan.','Pelindung lengan Usmani dari sekitar 1500 tidak kami temukan. Bentuk ini dugaan dari contoh yang lebih muda.','Pasang pelindung lengan',K),
L('Sabuk dan sarung pedang',7,'Sabuk kulit sempit dengan sarung hitam yang digantung di dua tali.','Sarungnya mengikuti satu benda di Royal Armouries, Leeds: kayu, kulit hitam, dan ujung baja.','Pasang sabuk',D),
L('Helm sorban',8,'Helm besar beralur miring dengan tirai rantai yang menutup wajah.','Dua lengkung di tepinya tepat di depan mata. Pelindung hidungnya bisa digeser naik turun.','Pakai helm',T),
L('Pedang kilij',9,'Pedang lengkung dengan bilah 81,7 cm.','Lengkungnya masih ringan. Bagian ujungnya bermata dua, jadi bisa juga menusuk.','Hunus pedang',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tirai rantai',teks='Tergantung pada cincin kecil di tepi helm. Pada helm di New York, tirainya juga menutup wajah.',keyakinan=T),
dict(nama='Pelindung hidung',teks='Batang baja dengan kepala bundar berlubang. Batangnya digeser turun dan dijepit di dahi.',keyakinan=T),
dict(nama='Rumah penjepit',teks='Penjepit di dahi menahan batang supaya tidak jatuh.',keyakinan=T),
dict(nama='Puncak',teks='Sumbat bersegi dengan empat lubang, ditutup kerucut kecil.',keyakinan=T),
dict(nama='Mangkuk beralur',teks='Tiga puluh delapan alur miring membuat baja tipis lebih kaku. Jumlahnya hitungan kami dari foto.',keyakinan=D),
dict(nama='Topi dalam',teks='Topi kapas tebal supaya helm yang lebar ini tidak bergoyang.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('tirai','Tirai rantai','Beratnya kira-kira 1,7 kg, lebih berat daripada mangkuk helm yang kami tiru.',T,'^kabuto_tirai'),
b('hidung','Pelindung hidung','Kepala bundarnya ada di atas penjepit, jadi mudah dipegang waktu digeser.',T,'^kabuto_(hidung|rumah)'),
b('puncak','Puncak helm','Lubang di sumbatnya mungkin untuk mengikat hiasan. Gunanya belum pasti.',D,'^kabuto_puncak'),
b('kubah','Mangkuk helm','Helm yang kami tiru beratnya 1,27 kg dan tingginya 30 cm. Pada benda aslinya ada tulisan perak, di sini kami ganti sulur.',T,'^kabuto_kubah'),
b('topi','Topi dalam','Tidak ada yang tersisa. Tetapi helm selebar ini perlu ganjalan.',K,'^kabuto_dalam'),
b('pelat','Pelat baja','Kami menghitung 59 pelat pada foto benda aslinya. Katalog museum dikutip menyebut 69.',D,'^pelat__(pelat|perak)'),
b('gesper','Gesper depan','Enam tali bergesper menutup belahan depan. Jumlahnya mengikuti satu baju dari akhir abad ke-15.',D,'^pelat__(tali_kulit|besi|tembaga)'),
b('rantai','Baju rantai','Baju yang kami tiru beratnya 9,35 kg bersama semua pelatnya.',T,'^(baju|lenganr)'),
b('lengan','Pelindung lengan','Hiasannya sulur perak buatan kami.',K,'^kolluk'),
b('sabuk','Sabuk','Sabuk sempit dengan keping baja kecil. Bentuknya perkiraan.',K,'^sabuk'),
b('sarung','Sarung pedang','Dua gelang bercincin membuat pedangnya tergantung miring di pinggul kiri.',T,'^sarung'),
b('pedang','Pedang kilij','Pedang yang kami tiru beratnya 1,15 kg. Bilahnya dari 1400–1550, gagangnya sedikit lebih muda.',T,'^pedang'),
b('lutut','Cangkang lutut','Tiga pelat dipaku mati menjadi satu, dan pelat tengahnya paling luar.',T,'^lutut'),
b('paha','Pelat paha','Tujuh lajur pelat kecil disambung lajur rantai. Satu kaki beratnya hampir 2 kg.',T,'^dizcek'),
b('betis','Pelindung betis','Diikat dua tali di belakang. Ujung segitiga rantai dari lutut jatuh di atasnya.',T,'^betis'),
b('bot','Sepatu bot','Kulit kuning atau merah kami pilih dari kebiasaan umum, bukan dari satu benda.',K,'^sepatu'),
b('jubah','Jubah pendek','Yang terlihat hanya kerah, belahan depan, dan ujung lengannya.',K,'^jubah'),
b('celana','Celana','Celana longgar tidak menarik di lutut waktu ia menunggang kuda.',K,'^celana')]
tur=dict(t=10,henti=[['kubah','Kenapa helmnya sebesar ini?',[0,.12,.10],.4,.08,.75,'Namanya sekarang helm sorban karena bentuknya menggembung. Satu penelitian menjelaskan nama itu dari bentuknya, bukan karena sorban dililitkan di luarnya.'],['tirai','Bagaimana ia melihat keluar?',[0,-.02,.12],.25,.02,.42,'Dua lengkung di tepi helm tepat di depan mata. Di bawahnya rantai menutup wajah.'],['pelat','Kenapa pelatnya hanya di perut dan punggung?',[0,-.48,.14],.35,.05,.70],['paha','Kenapa pahanya dilindungi pelat?',[.16,-.98,.10],.55,.02,.65],['betis','Apa yang jatuh di atas tulang keringnya?',[.17,-1.28,.08],.45,.04,.55]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='usmani_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana Usmani','şalvar','^celana__',1,'Wol','Celana longgar yang masuk ke sepatu bot.',K,.3,.05),
iv('jubah','pakaian','Jubah pendek Usmani','','^jubah(dalam)?__',2,'Wol berlapis','Jubah berlengan panjang di bawah baju rantai.',K,.4,.08),
iv('bot','pakaian','Sepatu bot Usmani','','^sepatu__',3,'Kulit','Sepatu bot bersol datar sampai di bawah lutut.',K,.5,.1),
iv('betis','zirah','Pelindung betis Usmani','','^betis__',4,'Baja, rantai, kulit','Tiga pelat yang disambung rantai, panjang 39,7 cm.',T,.35,.05),
iv('paha','zirah','Pelindung paha Usmani','dizçek','^(dizcek|lutut)__',5,'Baja, rantai','Tujuh lajur pelat di paha dan cangkang di lutut.',T,.35,.05),
iv('baju','zirah','Baju rantai berpelat Usmani','zırh gömlek','^(baju|lenganr|pelat)__',6,'Besi, baja, perak','Baju rantai dengan pelat di perut, sisi, dan punggung.',T,.4,.08),
iv('lengan','zirah','Pelindung lengan Usmani','kolluk','^kolluk__',7,'Baja, rantai','Pelat melengkung di lengan bawah.',K,.6,.1),
iv('sarung','senjata','Sabuk dan sarung kilij','','^(sabuk|sarung)__',8,'Kulit, kayu, baja','Sarung hitam yang digantung di dua tali.',D,.6,.1),
iv('helm','helm','Helm sorban','','helm',9,'Baja, perak, emas','Helm beralur dengan pelindung hidung dan tirai rantai.',T,.45,.05),
iv('kilij','senjata','Kilij','kılıç','^pedang__',10,'Baja, kayu, kulit','Pedang lengkung sepanjang 96 cm menurut benda aslinya.',T,.3,.05)]
banding=dict(
 semua=dict(isi='Prajurit berkuda berzirah dari zaman Sultan Bayezid II.',kenapa='Rantai dan pelat kecil digabung supaya ia terlindung tetapi masih lincah di atas kuda.',t=10),
 helm=dict(isi='Helm tinggi beralur dengan tirai rantai.',kenapa='Permukaannya miring, jadi pukulan lebih mudah tergelincir. Rantainya menutup wajah dan leher.',t=9),
 badan=dict(isi='Baju rantai dengan pelat di perut, sisi, dan punggung.',kenapa='Rantai mengikuti gerak, pelat menahan tusukan di tempat yang penting.',t=6),
 perisai=dict(isi='Tidak kami pasangkan perisai.',kenapa='Perisai Usmani yang terukur semuanya dari abad sesudahnya.',t=10),
 kaki=dict(isi='Pelat di paha, lutut, dan tulang kering.',kenapa='Kaki penunggang kuda paling mudah dijangkau prajurit yang berjalan kaki.',t=5),
 senjata=dict(isi='Pedang lengkung bermata satu.',kenapa='Lengkungnya membuat tebasan dari atas kuda mengiris lebih panjang.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); M='https://www.metmuseum.org/art/collection/search/'
sumber=[
S('Bentuk, ukuran, dan berat helm beralur.','Museum Metropolitan 04.3.210',M+'21976'),
S('Pelindung hidung dan tirai rantai yang menutup wajah.','Museum Metropolitan 50.87',M+'24813'),
S('Baju rantai berpelat, dasar utama badan model ini.','Museum Metropolitan 36.25.362',M+'24193'),
S('Pelindung paha dan lutut dengan tujuh lajur pelat.','Royal Armouries XXVIA.194','https://royalarmouries.org/collection/object/object-31131'),
S('Ukuran pelindung betis tiga bagian.','Museum Metropolitan 36.25.457',M+'35945'),
S('Ukuran dan berat pedang serta sarungnya.','Royal Armouries XXVIS.293','https://royalarmouries.org/collection/object/object-31132'),
S('Enam gesper di belahan depan.','Royal Armouries XXVIA.245','https://royalarmouries.org/collection/object/object-37425'),
S('Asal nama helm sorban, puncak helm, dan perebutan perlengkapan di Otluk Beli.','D. G. Alexander, Metropolitan Museum Journal 18, 1983 (PDF)','https://resources.metmuseum.org/resources/metpublications/pdf/Two_Aspects_of_Islamic_Arms_and_Armor_The_Metropolitan_Museum_Journal_v_18_1983.pdf'),
S('Helm dengan doa tentang burung merpati.','Royal Armouries XXVIA.142','https://royalarmouries.org/collection/object/object-1665'),
S('Tujuh belas perangkat zirah kuda yang tersisa.','Royal Armouries: zirah kuda','https://royalarmouries.org/collection/object/object-36676'),
S('Bentuk pelindung lengan, dari contoh abad ke-17.','V&A 969-1884','https://collections.vam.ac.uk/item/O71921'),
S('Perisai kalkan dari abad ke-17.','Royal Armouries: kalkan','https://royalarmouries.org/objects-and-stories/up-close-online-exhibition/shield-kalkan')]
z=dict(id='usmani',nama='Sipahi Usmani',tahun=1500,tempat='Kesultanan Usmani, sekitar 1500',sub='Turki',
 peta=dict(w='turki',x='Prajurit berkuda Usmani dengan helm sorban, baju rantai berpelat, dan pedang lengkung.'),
 lambang='usmani ottoman turki turkey turkiye osmanli sipahi kavaleri cavalry bayezid 1500 helm sorban turban helmet rantai mail plate zirh gomlek dizcek kilij kilic sabre pedang istanbul hagia irene aq qoyunlu',
 pembuka='Zirah ini gabungan beberapa benda dari sekitar 1500. Tidak ada satu perangkat lengkap milik satu orang yang tersisa.',
 bahan=B,urut=['celana','jubah','sepatu','betis','dizcek','baju','kolluk','sarung','helm','pedang'],ikut=dict(jubahdalam="jubah",lutut='dizcek',lenganr='baju',pelat='baju',sabuk='sarung'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],jubah=[0,.45,.05,1.1],jubahdalam=[0,.45,.05,1.1],sepatu=[0,-.02,.28,1.02],betis=[0,0,.26,1.02],dizcek=[0,0,.28,1.03],lutut=[0,0,.28,1.03],baju=[0,.46,.05,1.06],lenganr=[0,.46,.05,1.06],pelat=[0,.46,.05,1.06],kolluk=[0,.05,.24,1.02],sarung=[.25,0,.12,1.02],sabuk=[0,0,.28,1.05],helm=[0,.46,.05,1.05],pedang=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[2.05,99],jubahdalam=[6.05,99],braies=[.98,99]),dekat=[[8.02,9.02]],ruang=[[0,.40,.12],[8.4,.50,.25]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/usmani/armour.json','w'),ensure_ascii=False)
