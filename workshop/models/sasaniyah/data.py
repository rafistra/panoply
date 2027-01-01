# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/sasaniyah'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik bermedali',0,'Tunik panjang bermotif lingkaran manik, celana, dan bot.','Di relief, pakaian raja bermotif lingkaran besar berisi binatang bersayap. Kami menggantinya dengan bunga.','Kenakan tunik',D),
L('Baju rantai',1,'Baju rantai sampai paha dengan lengan sampai siku.','Rantai terlihat di dada, lengan atas, dan pinggul. Lengan bawah patungnya sudah patah.','Pakai baju rantai',T),
L('Dua sabuk',2,'Sabuk pinggang bermanik dan sabuk pinggul bertali.','Tali yang menjuntai terlihat di relief. Jumlah dan ujung logamnya di sini perkiraan.','Pasang sabuk',D),
L('Pedang lurus',3,'Pedang lurus yang tergantung miring pada dua dudukan.','Di relief pedangnya tidak tampak. Bentuknya mengikuti pedang Sasaniyah yang disimpan di museum.','Gantungkan pedang',D),
L('Tabung panah',4,'Tabung panjang di pinggul kanan berisi anak panah.','Relief memperlihatkannya miring dengan mulut ke depan. Busurnya tidak kami sertakan.','Gantungkan tabung',T),
L('Helm bercadar rantai',5,'Helm empat lempeng dengan pita kuningan dan cadar rantai.','Lempeng perak bermotif bulu ada pada satu helm di Los Angeles. Cadar penutup muka ada di relief.','Pakai helm',T),
L('Perisai bundar',6,'Perisai cembung kecil selebar 50 cm.','Di relief, perisai ada di lengan kiri. Bahannya tidak diketahui.','Angkat perisai',D),
L('Tombak berkuda',7,'Tombak sepanjang 3,5 meter.','Ujung tombak di relief sudah hilang. Panjangnya dihitung dari bagian yang tersisa.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Pita kuningan',teks='Dua pita bersilang dan satu pita dahi, dipaku dengan kepala bulat.',keyakinan=T),
dict(nama='Empat lempeng bulu',teks='Besi berlapis lembar perak tipis yang dicetak menjadi bulu.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Kain tebal. Di satu helm dari Niniwe ditemukan rantai halus di bagian dalam.',keyakinan=K),
dict(nama='Cadar rantai',teks='Menutup muka, leher, dan pundak. Hanya matanya yang terbuka.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('pita','Pita dan alis','Pita helm dari Niniwe terbuat dari kuningan, jadi tampak keemasan.',T,'^kabuto_pita'),
b('bulu','Lempeng bulu','Lapisan peraknya hanya setebal 0,1 sampai 0,2 mm.',T,'^kabuto_(mangkuk|dalam)'),
b('cadar','Cadar rantai','Paku bawah pada helm di Los Angeles dulu menahan rantai muka dan telinga.',T,'^kabuto_cadar'),
b('rantai','Baju rantai','Baju rantai utuh dari masa ini belum kami temukan. Ukuran cincinnya perkiraan.',D,'^rantai'),
b('sabuk','Sabuk bermanik','Setiap hiasan terdiri dari tujuh manik bundar.',D,'^sabuk__'),
b('tali','Sabuk bertali','Tali yang menjuntai berujung logam. Gaya ini juga dipakai bangsa penunggang kuda di Asia Tengah.',D,'^sabukpinggul'),
b('tunik','Kain bermedali','Lingkaran berbingkai manik sangat digemari di Iran dan di sepanjang Jalur Sutra.',D,'^tunik'),
b('kaki','Celana dan bot','Kaki patungnya sudah hancur. Bagian ini perkiraan.',K,'^(celana|bot)'),
b('pedang','Pedang','Dudukan berbentuk huruf P membuat pedang tergantung miring dan mudah dicabut di atas kuda.',T,'^pedang'),
b('panah','Tabung panah','Lajur timbul di dekat mulutnya terlihat di relief.',T,'^panah'),
b('perisai','Perisai','Pasangan garis menjari dari tonjolan di tengah. Warnanya perkiraan.',D,'^perisai'),
b('tombak','Tombak','Batangnya tebal dan dipanggul di bahu kanan.',T,'^tombak')]
tur=dict(t=8,henti=[['bulu','Kenapa helmnya berbulu?',[0,.10,.12],.4,.1,.55,'Motif ini khas akhir zaman Sasaniyah. Sarung pedang emas dari masa itu juga berbulu.'],['cadar','Apakah ia bisa bernapas?',[0,-.08,.13],.2,.03,.5,'Bisa. Udara lewat di antara cincin, dan celah matanya tetap terbuka.'],['tali','Apa guna tali yang menjuntai?',[-.02,-.72,.14],.1,.05,.7],['panah','Di mana busurnya?',[-.24,-.75,.10],-.7,.05,1.0,'Pada masa ini busur sering dibawa dalam wadah sendiri. Relief hanya memperlihatkan tabung panahnya.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='sasaniyah_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik bermedali Sasaniyah','','^(tunik|tunikdalam|celana|bot)__',1,'Kain, kulit','Tunik bermotif lingkaran manik dengan celana dan bot.',D,.2,.08),
iv('rantai','zirah','Baju rantai Sasaniyah','','^rantai__',2,'Cincin besi','Baju rantai sampai paha.',T,.3,.08),
iv('sabuk','zirah','Sabuk Sasaniyah','','^(sabuk|sabukpinggul)__',3,'Kulit, perunggu','Sabuk pinggang bermanik dan sabuk pinggul bertali.',D,.2,.15),
iv('pedang','senjata','Pedang Sasaniyah','','^pedang__',4,'Besi, perak, kulit','Pedang lurus dengan dua dudukan berbentuk P.',T,1.1,.05),
iv('panah','senjata','Tabung panah Sasaniyah','','^panah__',5,'Kulit, perunggu, kayu','Tabung panjang untuk anak panah.',T,-.9,.08),
iv('helm','helm','Helm bulu Sasaniyah','','helm',6,'Besi, perak, kuningan','Helm empat lempeng bermotif bulu dengan cadar rantai.',T,.5,.08),
iv('perisai','senjata','Perisai Sasaniyah','','^perisai__',7,'Kayu, kulit, perunggu','Perisai bundar cembung selebar 50 cm.',D,.9,.05),
iv('tombak','senjata','Tombak Sasaniyah','','^tombak__',8,'Besi, kayu','Tombak berkuda sepanjang 3,5 meter.',D,1.2,.02)]
banding=dict(
 semua=dict(isi='Rantai dari muka sampai paha.',kenapa='Ia bertempur dengan tombak, panah, dan pedang, jadi tubuhnya harus bebas bergerak.',t=8),
 helm=dict(isi='Helm empat lempeng dengan cadar rantai.',kenapa='Cadar menutup muka tanpa menghalangi pandangan.',t=6),
 badan=dict(isi='Baju rantai sampai paha.',kenapa='Rantai lentur mengikuti gerakan di atas kuda.',t=3),
 perisai=dict(isi='Perisai bundar selebar 50 cm.',kenapa='Cukup kecil untuk dibawa di atas kuda.',t=8),
 kaki=dict(isi='Celana dan bot.',kenapa='Kaki patungnya hancur, jadi pelindung kaki tidak bisa dipastikan.',t=3),
 senjata=dict(isi='Tombak, pedang lurus, dan anak panah.',kenapa='Penunggang kuda Sasaniyah dilatih untuk bertempur dari jauh dan dari dekat.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Cadar, baju rantai, sabuk, tabung panah, perisai, dan tombak.','Wikimedia Commons: relief penunggang Taq-e Bostan','https://commons.wikimedia.org/wiki/Category:Relief_of_Khosrow_II_on_horseback_at_Taq-e_Bostan'),
S('Helm besi dengan pita perunggu dan lempeng perak bermotif bulu.','LACMA: helm Sasaniyah','https://collections.lacma.org/object/3048'),
S('Cara membuat helm dan cadar.','Ahmad, 2015: helm Sasaniyah','https://bibliotekanauki.pl/articles/517448.pdf'),
S('Ukuran pedang dan dudukan berbentuk P.','Seven Swords: pedang Sasaniyah','https://sevenswords.uk/sasanian-sword/'),
S('Kuningan pada helm dari Niniwe.','Arkeonews: kuningan pada helm Sasaniyah','https://arkeonews.net/new-study-reveals-sasanian-metalworkers-were-experimenting-with-brass-1400-years-ago/')]
z=dict(id='sasaniyah',nama='Penunggang Sasaniyah',tahun=620,tempat='Persia, zaman Sasaniyah akhir, sekitar tahun 620',sub='Penunggang kuda berzirah',
 peta=dict(w='iran',x='Penunggang kuda berat dari akhir zaman Sasaniyah, menurut relief Taq-e Bostan dan helm yang tersimpan di museum.'),
 lambang='sasaniyah sasanian sassanid sasanid persia persian iran cataphract katafrak savaran aswaran taq-e bostan khosrow spangenhelm feather helmet helm bulu mail baju rantai p-mount sword pedang quiver tabung panah 620 627 heavy cavalry kuda',
 pembuka='Sebuah relief di tebing Iran memperlihatkan penunggang kuda yang mukanya tertutup rantai. Ia seorang raja. Prajurit ini memakai perlengkapan yang sama tanpa tanda kerajaannya.',
 bahan=B,urut=['tunik','rantai','sabuk','pedang','panah','helm','perisai','tombak'],ikut=dict(celana='tunik',bot='tunik',tunikdalam='tunik',sabukpinggul='sabuk'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],celana=[0,-.10,.30,1.06],bot=[0,-.05,.25,1.05],rantai=[0,.45,.10,1.08],sabuk=[0,.05,.35,1.06],sabukpinggul=[0,-.05,.35,1.06],pedang=[.25,.05,.15,1],panah=[-.25,.05,.15,1],helm=[0,.46,.05,1.05],perisai=[.25,.05,.35,1],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],braies=[.98,99],tunikdalam=[1.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.12],[4.4,.45,.22],[5.4,.50,.22],[6.4,.55,.45],[7.4,1.10,.50]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/sasaniyah/armour.json','w'),ensure_ascii=False)
