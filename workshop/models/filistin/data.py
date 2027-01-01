# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/filistin'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Rok berpanel',0,'Rok pendek dengan pita warna dan rumbai di ujungnya.','Rok seperti ini tampak pada barisan tawanan di kuil Medinet Habu, Mesir. Warnanya perkiraan.','Pakai rok',T),
L('Korslet berusuk',1,'Pelindung badan dengan rusuk timbul.','Garis rusuknya ada di relief perang. Sebagian ahli menduga itu lilitan linen, bukan zirah.','Pakai korslet',D),
L('Hiasan kepala tegak',2,'Mahkota bilah tipis di atas pita bermotif.','Bentuknya jelas di relief, tetapi bahannya tidak. Bulu, alang-alang, dan kulit sama-sama mungkin.','Pakai hiasan kepala',T),
L('Perisai bundar',3,'Perisai bundar polos bergaris tengah 70 cm.','Di relief, perisai ini menutup bahu sampai pinggul. Ukurannya kami perkirakan dari tubuh prajuritnya.','Angkat perisai',T),
L('Pedang perunggu',4,'Pedang perunggu lurus yang meruncing ke ujung.','Relief memperlihatkan pedang bermata dua. Pedang ini 69 cm, seukuran pedang perunggu dari masa itu.','Pegang pedang',D)]
bongkar=[dict(nama='Hiasan kepala utuh',teks='Geser untuk membongkarnya.'),
dict(nama='Mahkota bilah',teks='Dua lapis bilah tipis yang melebar ke atas.',keyakinan=T),
dict(nama='Pita bermotif',teks='Kenop dan garis berkelok seperti pada tutup peti mati dari Beth Shean.',keyakinan=D),
dict(nama='Topi dalam',teks='Topi kulit yang menahan pita dan bilahnya.',keyakinan=K),
dict(nama='Penutup tengkuk dan tali',teks='Keduanya tampak pada salinan gambar relief.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('mahkota','Mahkota bilah','Keterangan museum menyebut bulu, alang-alang, atau kulit. Kami membuat bilah tanpa memastikan bahannya.',D,'^kabuto_mahkota'),
b('pita','Pita bermotif','Pita perunggu pernah ditemukan di makam prajurit di Yunani dari abad yang sama.',D,'^kabuto_pita'),
b('tengkuk','Penutup tengkuk','Lembar kulit yang melindungi leher belakang.',D,'^kabuto_(tengkuk|tali|topi)'),
b('korslet','Korslet','Rusuknya turun dari tengah dada ke samping, seperti tulang rusuk.',D,'^zirah__kulit_korslet'),
b('lajur','Lajur tengah','Tempat rusuk kiri dan kanan bertemu. Kancingnya perkiraan.',K,'^zirah__(kulit_lis|perunggu)'),
b('rok','Rok','Pita mendatar dan tegak membagi kainnya menjadi panel.',T,'^rok'),
b('perisai','Perisai','Prajurit Mesir memakai perisai panjang. Lawannya di relief ini berperisai bundar.',T,'^perisai__kulit'),
b('genggam','Pegangan','Satu genggaman di tengah. Bagian belakangnya tidak pernah digambar jelas.',K,'^perisai__kayu'),
b('pedang','Pedang','Bilah dan gagangnya dicor menjadi satu, lalu gagangnya diberi lapisan kayu.',D,'^pedang')]
tur=dict(t=5,henti=[['mahkota','Apakah ini mahkota bulu?',[0,.18,.12],.4,.08,.65,'Belum tentu. Pemahat Mesir hanya mengukir garis tegak. Bulu, alang-alang, kulit, bahkan rambut kaku pernah diusulkan.'],['korslet','Zirah atau kain lilit?',[0,-.40,.14],.2,.05,.6,'Dua-duanya mungkin. Belum pernah ada zirah Filistin yang ditemukan.'],['perisai','Kenapa perisainya polos?',[.42,-.58,.24],1.1,.05,1.1,'Pada relief perang, mukanya hanya berupa lingkaran kosong.'],['pedang','Seberapa panjang pedangnya?',[-.48,-.30,.35],-.5,.05,.9]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='filistin_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('rok','pakaian','Rok berpanel Filistin','','^rok__',1,'Linen, wol','Rok pendek berujung runcing dengan rumbai.',T,.2,.08),
iv('zirah','zirah','Korslet Filistin','','^zirah__',2,'Kulit, perunggu','Pelindung badan berusuk sampai pinggang.',D,.3,.08),
iv('helm','helm','Hiasan kepala Filistin','','helm',3,'Kulit, perunggu, bilah tipis','Mahkota tegak dengan pita dan penutup tengkuk.',D,.6,.08),
iv('perisai','senjata','Perisai bundar Filistin','','^perisai__',4,'Kulit, kayu','Perisai polos yang sedikit cembung.',T,.9,.05),
iv('pedang','senjata','Pedang Filistin','','^pedang__',5,'Perunggu, kayu','Pedang lurus bermata dua.',D,.3,.03)]
banding=dict(
 semua=dict(isi='Hiasan kepala, korslet, dan perisai bundar.',kenapa='Kami hanya mengenalnya dari ukiran musuhnya, Mesir.',t=5),
 helm=dict(isi='Mahkota bilah dengan pita di dahi.',kenapa='Hiasan ini juga dipakai kelompok lain, jadi bukan tanda orang Filistin saja.',t=3),
 badan=dict(isi='Korslet berusuk sampai pinggang.',kenapa='Tawanan di relief tidak lagi memakainya.',t=2),
 perisai=dict(isi='Perisai bundar 70 cm.',kenapa='Perisai bundar mudah digerakkan saat bertarung dengan pedang.',t=4),
 kaki=dict(isi='Rok pendek dan telanjang kaki.',kenapa='Di relief, semua prajurit ini digambar tanpa sepatu.',t=1),
 senjata=dict(isi='Pedang lurus 69 cm.',kenapa='Relief juga memperlihatkan tombak. Di sini kami memilih pedangnya.',t=5))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Hiasan kepala, perisai, pedang, dan rok di relief perang.','Wikimedia Commons: gambar relief Medinet Habu','https://commons.wikimedia.org/wiki/File:Pulasti_and_Tsakkaras_on_Pylon_of_Medinet_Habu.jpg'),
S('Barisan tawanan Peleset dengan rok berumbai.','Biblical Archaeology Society: tawanan Peleset','https://library.biblicalarchaeology.org/?p=103604'),
S('Bahan hiasan kepala yang belum pasti.','Biblical Archaeology Society: tutup peti Beth Shean','https://library.biblicalarchaeology.org/images/bsba080404200ljpg'),
S('Pertempuran laut, perisai bundar, dan warna relief yang hilang.','Universitas Brussel: perang laut Medinet Habu','https://ancmed.ulb.be/details.php?row=319'),
S('Pedang perunggu dan perisai orang Sherden.','Getty: Mesir dan Laut Tengah','https://www.getty.edu/publications/egypt-classical-world/01/'),
S('Relief Ramses III dan orang Filistin.','COJS: Ramses III dan orang Filistin','https://cojs.org/ramesses_iii_and_the_philistines-_1175_bce/')]
z=dict(id='filistin',nama='Prajurit Filistin',tahun=-1175,tempat='Pesisir Kanaan, sekitar 1175 SM',sub='Bangsa Laut',
 peta=dict(w='mesir',x='Prajurit Peleset dari relief Medinet Habu, dengan hiasan kepala tegak, korslet berusuk, dan perisai bundar.'),
 lambang='filistin philistine peleset sea peoples bangsa laut medinet habu ramses iii kanaan canaan feathered headdress mahkota bulu korslet corselet round shield perisai bundar sword pedang perunggu bronze 1175',
 pembuka='Firaun Ramses III mengukir musuhnya di dinding kuil. Dari ukiran itu kita mengenal orang Peleset, yang kelak disebut Filistin.',
 bahan=B,urut=['rok','zirah','helm','perisai','pedang'],ikut=dict(),tunda=[],
 datang=dict(rok=[0,.05,.35,1.05],zirah=[0,.05,.40,1.06],helm=[0,.35,.05,1.05],perisai=[.30,.05,.22,1.03],pedang=[-.25,.05,.10,1]),
 sembunyi=dict(braies=[.98,99]),dekat=[[2.02,3.02]],ruang=[[0,.45,.12],[2.4,.45,.26],[3.4,.60,.32],[4.4,.64,.34]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/filistin/armour.json','w'),ensure_ascii=False)
