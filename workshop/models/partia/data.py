# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/partia'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik, celana, dan sepatu',0,'Pakaian wol di bawah semua besi.','Coretan Dura tidak memperlihatkan kainnya. Warna dan potongannya perkiraan.','Kenakan tunik',K),
L('Baju rantai',1,'Baju dari cincin besi sampai pangkal paha.','Satu baju rantai dari Dura masih menyimpan sisa lapisan laken. Di coretan, dadanya bisa juga sisik halus.','Pakai baju rantai',D),
L('Pelindung kaki',2,'Sembilan belas gelang besi dari paha ke mata kaki.','Coretan memperlihatkan garis mendatar yang rapat di kaki. Lempeng aslinya belum ditemukan.','Pasang pelindung kaki',D),
L('Lempeng perut',3,'Dua baris lempeng tegak di perut dan pinggang.','Lempeng menjaga perut, sedangkan rantai membiarkan bahu bergerak bebas.','Pasang lempeng',T),
L('Pelindung lengan',4,'Bilah besi bertumpuk dari bahu sampai pergelangan.','Bilahnya mungkin tidak melingkar penuh. Kami membukanya di sisi dalam lengan.','Pasang pelindung lengan',D),
L('Pedang',5,'Pedang panjang lurus dengan gagang bersilang pendek.','Hanya gagangnya yang terlihat di coretan. Ukurannya perkiraan.','Gantungkan pedang',D),
L('Helm bercadar rantai',6,'Helm besi dua belahan dengan cadar rantai.','Helm seperti ini ditemukan di terowongan pengepungan Dura. Beratnya tidak diterbitkan.','Pakai helm',T),
L('Tombak berat',7,'Tombak sepanjang 3,3 meter.','Di coretan, tombaknya lebih panjang dari badan kuda. Penunggang memegangnya dengan dua tangan.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Pita dan alis besi',teks='Pita berpunggung tajam menyatukan kedua belahan. Alisnya dipaku terpisah.',keyakinan=T),
dict(nama='Dua belahan besi',teks='Dua lempeng yang ditempa, lalu bertemu di puncak.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Kain tebal supaya besi tidak menekan kepala.',keyakinan=K),
dict(nama='Cadar rantai',teks='Lubang kecil di tepi helm asli menjadi tempat cincin pertamanya.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('mangkuk','Helm','Helm aslinya setinggi 25 cm. Bentuknya kini penyok, jadi kami membulatkannya lagi.',T,'^kabuto_(mangkuk|dalam)'),
b('pita','Pita punggung','Punggung tajam di tengah membuat pukulan meleset ke samping.',T,'^kabuto_pita'),
b('cadar','Cadar','Di coretan, pipi, dagu, dan leher tertutup tanda yang sama dengan dada.',D,'^kabuto_cadar'),
b('rantai','Baju rantai','Cincin dari Dura bergaris tengah sekitar 8 mm.',D,'^rantai'),
b('lempeng','Lempeng tegak','Di coretan terlihat dua baris, masing-masing sekitar tujuh atau delapan lempeng.',T,'^zirah__(lempeng|kulit_dalam)'),
b('tali','Tali dan sabuk bahu','Cara menggantungkan lempengnya tidak terlihat. Ini perkiraan.',K,'^zirah__(tali_lempeng|kulit_lis)'),
b('lengan','Lengan beruas','Bilah bertumpuk bisa ditekuk di siku.',D,'^lengan'),
b('kaki','Kaki beruas','Penunggang kuda sering diserang dari bawah, jadi kakinya ikut ditutup.',D,'^kaki'),
b('tunik','Kain di bawah','Kain tebal menahan gesekan besi pada kulit.',K,'^(tunik|celana|sepatu)'),
b('pedang','Pedang','Dipakai setelah tombak patah atau terlepas.',D,'^pedang'),
b('tombak','Tombak','Senjata utamanya. Dorongan kuda memberi tenaga pada ujungnya.',T,'^tombak')]
tur=dict(t=8,henti=[['cadar','Bagaimana ia melihat?',[0,-.01,.13],.2,.03,.5,'Di coretan, matanya tetap terlihat. Kami menyisakan celah selebar wajah di bawah pinggir helm.'],['lempeng','Kenapa perutnya berlempeng?',[0,-.50,.15],.2,.05,.65,'Lempeng kaku menahan tusukan. Dada ditutup rantai yang lentur supaya ia bisa mengayun tombak.'],['kaki','Bisakah ia berjalan?',[.10,-1.10,.12],.4,.05,.9,'Bisa, tetapi lambat. Zirah ini dibuat untuk duduk di pelana.'],['tombak','Kenapa sepanjang itu?',[-.36,-.20,.22],-.3,.03,1.5]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='partia_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Pakaian katafrak','','^(tunik|tunikdalam|celana|sepatu)__',1,'Wol, kulit','Tunik, celana, dan sepatu di bawah zirah.',K,.2,.08),
iv('rantai','zirah','Baju rantai katafrak','','^rantai__',2,'Cincin besi','Baju rantai berlengan sampai siku.',D,.3,.08),
iv('kaki','zirah','Pelindung kaki katafrak','','^kaki__',3,'Besi','Gelang besi bertumpuk dari paha ke mata kaki.',D,.4,.05),
iv('lempeng','zirah','Lempeng perut katafrak','','^zirah__',4,'Besi, kulit','Dua baris lempeng tegak dengan sabuk bahu.',T,.3,.08),
iv('lengan','zirah','Pelindung lengan katafrak','','^lengan__',5,'Besi, kulit, perunggu','Bilah besi bertumpuk dari bahu ke pergelangan.',D,.6,.08),
iv('pedang','senjata','Pedang katafrak','','^pedang__',6,'Besi, perunggu, kulit','Pedang panjang lurus untuk penunggang kuda.',D,1.1,.05),
iv('helm','helm','Helm Dura','','helm',7,'Besi, rantai','Helm dua belahan dengan cadar rantai.',T,.5,.08),
iv('tombak','senjata','Tombak katafrak','kontos',"^tombak__",8,'Besi, kayu','Tombak berkuda yang dipegang dengan dua tangan.',D,1.2,.02)]
banding=dict(
 semua=dict(isi='Besi dari kepala sampai mata kaki.',kenapa='Ia menyerang lurus ke barisan musuh, jadi seluruh tubuhnya ditutup.',t=8),
 helm=dict(isi='Helm dua belahan dengan cadar rantai.',kenapa='Cadar melindungi muka dan leher tanpa menutup mata.',t=7),
 badan=dict(isi='Rantai di dada, lempeng di perut.',kenapa='Gabungan ini lentur di bahu dan kaku di perut.',t=4),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Kedua tangannya memegang tombak.',t=8),
 kaki=dict(isi='Gelang besi dari paha ke mata kaki.',kenapa='Kaki penunggang mudah dijangkau prajurit di tanah.',t=3),
 senjata=dict(isi='Tombak 3,3 meter dan pedang panjang.',kenapa='Tombak untuk serangan pertama, pedang untuk sesudahnya.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Coretan penunggang berzirah, ukuran dan tahunnya.','Yale: coretan dari Dura-Europos','https://commons.wikimedia.org/wiki/File:Graffito_of_Clibanariu_-_YDEA_-_5206.jpg'),
S('Gabungan rantai dan lempeng, serta perdebatan tentang sisik.','Wójcikowski, 2013: coretan katafrak Dura','https://journals.ur.edu.pl/anabasis/article/download/10230/9319/19554'),
S('Ukuran helm dari terowongan Menara 19.','Yale: helm dari Dura-Europos','https://commons.wikimedia.org/wiki/File:Sasanian_helmet_-_YDEA_-_75304.jpg'),
S('Cara membuat helm dua belahan dan lubang cadarnya.','Ahmad, 2015: helm Sasaniyah','https://bibliotekanauki.pl/articles/517448.pdf'),
S('Pelindung lengan beruas dan panjang tombak di relief.','Skupniewicz, 2021: relief Tang-e Sarvak','https://czasopisma.ltn.lodz.pl/Acta-Archaeologica-Lodziensia/en/article/view/1615'),
S('Ukuran cincin baju rantai dari Dura.','myArmoury: sejarah baju rantai','http://myarmoury.com/feature_mail.php')]
z=dict(id='partia',nama='Katafrak Partia',tahun=240,tempat='Dura-Europos, perbatasan Persia, sekitar tahun 240',sub='Penunggang kuda berzirah',
 peta=dict(w='iran',x='Penunggang kuda berzirah penuh dari tradisi Partia, menurut coretan dinding dan helm dari Dura-Europos.'),
 lambang='partia parthia parthian cataphract katafrak clibanarius kontos sasanian sasaniyah persia iran dura europos lamellar mail baju rantai lempeng helm helmet heavy cavalry kuda berzirah tombak lance 240 250',
 pembuka='Seseorang mencoret dinding rumah dengan gambar penunggang kuda yang tertutup besi. Coretan itu kini menjadi salah satu gambar katafrak terbaik.',
 bahan=B,urut=['tunik','rantai','kaki','zirah','lengan','pedang','helm','tombak'],ikut=dict(celana='tunik',sepatu='tunik',tunikdalam='tunik'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],celana=[0,-.10,.30,1.06],sepatu=[0,-.05,.25,1.05],rantai=[0,.45,.10,1.08],kaki=[0,-.05,.35,1.06],zirah=[0,.05,.40,1.06],lengan=[0,.20,.30,1.08],pedang=[.25,.05,.15,1],helm=[0,.46,.05,1.05],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],braies=[.98,99],tunikdalam=[1.98,99]),dekat=[[6.02,7.02]],ruang=[[0,.45,.12],[6.4,.50,.16],[7.4,1.05,.40]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/partia/armour.json','w'),ensure_ascii=False)
