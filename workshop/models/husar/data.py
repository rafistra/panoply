# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/husar'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Jubah dalam dan celana',0,'Jubah wol berkerah tegak, disebut żupan, dan celana ketat.','Inilah pakaian sehari-hari bangsawan Polandia. Potongan dan warnanya tebakan kami.','Pakai jubah dalam',K),
L('Sepatu bot kuning',1,'Sepatu bot kulit lunak setinggi betis.','Ia berperang di atas kuda, jadi kakinya hampir tidak berzirah. Bentuk sepatunya tebakan kami.','Pakai sepatu bot',K),
L('Baju rantai',2,'Baju dari cincin besi dengan lengan panjang.','Rantai menutup ketiak, lengan, dan pinggul, tempat yang tidak tertutup pelat.','Pakai baju rantai',T),
L('Pelat dada dan punggung',3,'Pelat tebal bergaris tengah, dengan empat bilah bergerigi di perut.','Pelat atasnya tahan peluru. Bilah di bawahnya bergerak, jadi ia bisa membungkuk di pelana.','Pasang pelat badan',T),
L('Pelindung leher',4,'Dua pelat berengsel di bahu kiri dan dikancing di bahu kanan.','Dipakai di atas pelat dada, jadi tepi atas pelat itu ikut tertutup.','Pasang pelindung leher',T),
L('Pelindung bahu',5,'Satu pelat bulat, sayap kecil di depan ketiak, dan tujuh bilah di lengan.','Bilah terbawah dipotong miring supaya siku tetap bisa ditekuk.','Pasang pelindung bahu',T),
L('Pelindung lengan karwasz',6,'Pelat cekung panjang dari siku sampai pergelangan, dengan gelang bertali.','Bentuknya mengikuti gaya Timur. Hanya sisi luar lengan yang tertutup baja.','Pasang karwasz',T),
L('Sabuk dan sarung pedang',7,'Sabuk kulit dan sarung pedang hitam di pinggul kiri.','Sarungnya tergantung miring supaya pedang mudah dicabut dari atas kuda.','Pasang sabuk',D),
L('Kulit macan tutul',8,'Kulit macan tutul berlapis sutra merah, dijepit di dada.','Ini tanda kekayaan, bukan pelindung. Tidak ada kulit asli dari abad ke-17 yang tersisa.','Pakai kulit macan',D),
L('Sepasang sayap',9,'Dua bilah kayu berlapis beludru, masing-masing dengan 27 bulu.','Batang besinya masuk ke pemegang di pelat punggung. Tidak semua husar memakainya.','Pasang sayap',D),
L('Helm szyszak',10,'Helm setengah bola dengan pet, pelindung hidung, pipi berlubang hati, dan ekor berbilah.','Wajahnya terbuka supaya pandangannya luas. Pelindung hidungnya bisa digeser naik.','Pakai helm',T),
L('Pedang lengkung',11,'Pedang Hungaria-Polandia dengan palang panjang dan gagang kulit hitam.','Tombak panjangnya sering patah waktu menyerang. Sesudah itu ia bertarung dengan pedang.','Pegang pedang',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini.'),
dict(nama='Tali dagu',teks='Tali kulit supaya helmnya tidak bergeser. Letaknya tebakan kami.',keyakinan=K),
dict(nama='Pet dan pelindung hidung',teks='Batang berujung daun ini lewat celah di pet, lalu dikunci mur kupu-kupu.',keyakinan=T),
dict(nama='Pelindung pipi',teks='Sepasang pelat pada tali kulit. Lubangnya sering berbentuk hati seperti ini.',keyakinan=T),
dict(nama='Tempurung dan jambul',teks='Setengah bola yang licin dengan jambul baja di garis tengah.',keyakinan=T),
dict(nama='Pelindung tengkuk',teks='Lima bilah yang bertumpuk seperti ekor udang karang.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('hidung','Pelindung hidung','Ujungnya berbentuk daun. Mur kupu-kupu dilonggarkan kalau pelat ini mau dinaikkan.',T,'^kabuto_(hidung|pet)'),
b('pipi','Pelindung pipi','Tergantung pada dua tali kulit, jadi ikut bergerak waktu rahang dibuka.',T,'^kabuto_pipi'),
b('jambul','Jambul helm','Jambul tinggi seperti ini datang dari mode helm Eropa Barat.',T,'^kabuto_jambul'),
b('tempurung','Tempurung helm','Kubahnya bulat dan polos. Helm beralur baru umum pada akhir abad ke-17.',D,'^kabuto_(tempurung|dalam)'),
b('tengkuk','Pelindung tengkuk','Lima bilah ini menutup leher belakang, tetapi kepala masih bisa mendongak.',T,'^kabuto_tengkuk'),
b('tali_helm','Tali dagu','Bentuk talinya tebakan kami.',K,'^kabuto_tali'),
b('leher','Pelindung leher','Kancing di bahu kanan masuk ke lubang berbentuk kunci, lalu digeser sampai terkunci.',T,'^leher'),
b('lambang','Salib dan Maria','Salib ksatria di dada kanan, Bunda Maria di dada kiri. Pasangan ini ada pada pelat dada di Praha.',T,'^dada__lambang'),
b('dada','Pelat dada','Pelat contoh di Praha tingginya 48 cm dan beratnya hampir 6,7 kg. Tepinya dihias kuningan.',T,'^dada'),
b('punggung','Pelat punggung','Bilahnya sama banyak dengan di dada. Empat gelang besi di sini menahan batang sayap.',T,'^punggung'),
b('bahu','Pelindung bahu','Bagian depan ketiak ditutup sayap kecil, tempat tombak lawan sering masuk.',T,'^bahu'),
b('karwas','Karwasz','Ujung atasnya melewati siku. Gelang pergelangannya dilapisi beludru merah.',T,'^karwas'),
b('sayap','Sayap','Bulunya ditancapkan sebaris di lubang bilah kayu. Panjang bilah dan jumlah bulunya perkiraan kami.',D,'^sayap'),
b('macan','Kulit macan tutul','Kaki depannya bertemu di dada dan dijepit bros kuningan. Kulit harimau, beruang, dan serigala juga disebut.',D,'^kulitmacan'),
b('pedang','Pedang lengkung','Bilahnya 82 cm dan melebar lagi di dekat ujung, jadi tebasannya lebih berat.',D,'^pedang'),
b('sabuk','Sabuk dan sarung pedang','Dua tali menahan sarung pada kemiringan yang tetap.',D,'^sabuk'),
b('rantai','Baju rantai','Lengannya masuk ke bawah pelindung bahu dan karwasz.',T,'^rantai'),
b('zupan','Żupan','Kerahnya tegak dan kancingnya rapat. Belum ada bukti seragam untuk semua husar.',K,'^zupan'),
b('kaki','Celana dan sepatu bot','Zirah kaki jarang sekali pada husar, jadi kami tidak memasangnya.',K,'^(celana|sepatu)')]
tur=dict(t=12,henti=[['sayap','Apakah sayapnya dipakai berperang?',[.18,.10,-.25],2.6,.08,1.6,'Sejarawan belum sepakat. Sebagian percaya begitu, sebagian lagi menganggapnya untuk parade.'],['lambang','Siapa yang ada di dadanya?',[.0,-.40,.15],.15,.06,.55],['hidung','Bagaimana wajahnya dilindungi?',[0,-.0,.12],.55,.08,.55],['karwas','Kenapa hanya sisi luar?',[.30,-.58,.0],1.1,.08,.70,'Sisi dalam lengan menghadap badan dan jarang terkena. Baju rantai sudah menutupnya.'],['macan','Untuk apa kulit macan?',[0,-.60,-.18],3.1,.08,1.2]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='husar_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('zupan','pakaian','Jubah dalam dan celana Polandia','żupan','^(zupan|celana)__',1,'Wol, kuningan','Jubah berkerah tegak dengan kancing rapat, dan celana ketat.',K,.4,.05),
iv('sepatu','pakaian','Sepatu bot kuning','','^sepatu__',2,'Kulit','Sepatu bot lunak setinggi betis.',K,.8,.12),
iv('rantai','zirah','Baju rantai husar','','^rantai__',3,'Cincin besi','Baju rantai berlengan panjang yang dipakai di bawah pelat.',T,.4,.08),
iv('badan','zirah','Pelat badan husar','','^(dada|punggung)__',4,'Baja, kuningan, kulit','Dada dan punggung berbilah, dengan salib dan Maria dari kuningan.',T,.35,.08),
iv('leher','zirah','Pelindung leher husar','','^leher__',5,'Baja, kuningan, kulit','Dua pelat berengsel dengan kerah berlapis kulit.',T,.5,.12),
iv('bahu','zirah','Pelindung bahu husar','','^bahu__',6,'Baja, kuningan','Pelat bulat dengan sayap ketiak dan tujuh bilah lengan.',T,.7,.10),
iv('karwas','zirah','Pelindung lengan bawah','karwasz','^karwas__',7,'Baja, kuningan, beludru','Pelat cekung panjang dengan gelang pergelangan dua potong.',T,.25,.08),
iv('sabuk','pakaian','Sabuk dan sarung pedang','','^sabuk__',8,'Kulit, kuningan','Sabuk bermawar kuningan dan sarung pedang hitam.',D,1.1,.08),
iv('macan','pakaian','Kulit macan tutul','','^kulitmacan__',9,'Kulit macan tutul, sutra','Kulit berlapis sutra merah yang dijepit di dada.',D,2.8,.10),
iv('sayap','pakaian','Sepasang sayap husar','','^sayap__',10,'Kayu, beludru, bulu, besi','Dua bilah berlapis beludru dengan sebaris bulu elang.',D,2.6,.06),
iv('helm','helm','Helm szyszak','szyszak','helm',11,'Baja, kuningan, kulit','Helm setengah bola berjambul dengan pelindung hidung berbentuk daun.',T,.75,.10),
iv('pedang','senjata','Pedang Hungaria-Polandia','szabla','^pedang__',12,'Baja, kayu, kulit','Pedang lengkung dengan palang panjang dan bilah 82 cm.',D,.2,.05)]
banding=dict(
 semua=dict(isi='Husar Polandia, penunggang kuda bertombak, sekitar 1640.',kenapa='Setengah zirah ini jarang lebih berat dari 15 kg, jadi kudanya tetap cepat.',t=12),
 helm=dict(isi='Helm szyszak dengan pelindung hidung geser dan ekor berbilah.',kenapa='Bentuknya datang dari Timur. Wajah terbuka memberi pandangan luas.',t=11),
 badan=dict(isi='Pelat dada tebal dengan empat bilah bergerak, di atas baju rantai.',kenapa='Tebalnya 3 sampai 5 mm untuk menahan peluru.',t=4),
 perisai=dict(isi='Tanpa perisai.',kenapa='Tangan kiri memegang tali kekang, dan pelat dada sudah tebal.',t=10),
 kaki=dict(isi='Tanpa zirah kaki, hanya sepatu bot.',kenapa='Pelindung paha jarang sekali dipakai husar.',t=2),
 senjata=dict(isi='Pedang lengkung. Di atas kuda ia juga membawa tombak panjang.',kenapa='Tombaknya sekitar 5 meter dan sering patah waktu menyerang.',t=12))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Pelat dada husar dari Polandia: ukuran, berat, bilah, salib, dan Maria.','VHU Praha: Hussar breastplate','https://vhu.cz/en/exhibit/04-predni-dil-husarskeho-kyrysu-polsko-1-polovina-17-stoleti/'),
S('Susunan zirah, helm, sayap, kulit macan, pedang, dan tombak husar.','Zdzisław Żygulski Jr.: The Winged Hussars of Poland','https://myarmoury.com/feature_hussars.php'),
S('Kesaksian orang asing tentang sayap husar pada abad ke-17.','WielkaHistoria: saksi mata tentang sayap husar','https://wielkahistoria.pl/czy-husarze-naprawde-nosili-skrzydla-i-uzywali-ich-w-walce-relacje-swiadkow-nie-pozostawiaja-watpliwosci/'),
S('Foto zirah husar di Museum Tentara Polandia, Warsawa.','Wikimedia Commons: Zbroje husarskie','https://commons.wikimedia.org/wiki/File:Zbroje_husarskie.JPG'),
S('Foto helm Polandia abad ke-17 dengan jambul dan pipi berlubang hati.','Wikimedia Commons: Helm husarski','https://commons.wikimedia.org/wiki/File:Helm_Husarski_(retouch).jpg'),
S('Ukuran helm husar dengan pelindung tengkuk lima bilah.','Museum Polandia Rapperswil: Szyszak husarski','https://artsandculture.google.com/asset/szyszak-husarski/GQFd3mZ8dMhUew'),
S('Perdebatan tentang kegunaan sayap.','Ciekawostki Historyczne: untuk apa husar memakai sayap','https://ciekawostkihistoryczne.pl/2019/01/07/po-co-husarze-nosili-skrzydla/')]
z=dict(id='husar',nama='Husar Bersayap',tahun=1640,tempat='Polandia-Lituania, sekitar 1640',sub='Eropa',
 peta=dict(w='eropa',x='Penunggang kuda bertombak dengan pelat dada berhias kuningan, kulit macan tutul, dan sepasang sayap.'),
 lambang='husar hussar husaria bersayap winged wings sayap polandia poland polski lituania lithuania warsawa warsaw krakow szyszak zischagge karwasz szabla sabre saber macan tutul leopard kavaleri cavalry 1640 władysław wladyslaw towarzysz',
 pembuka='Husar adalah penunggang kuda bertombak dari Polandia-Lituania. Sebagian memakai sayap berbulu, tetapi tidak semuanya.',
 bahan=B,urut=['zupan','sepatu','rantai','dada','leher','bahu','karwas','sabuk','kulitmacan','sayap','helm','pedang'],ikut=dict(celana='zupan',punggung='dada'),tunda=[],
 datang=dict(zupan=[0,.45,.05,1.1],celana=[0,-.05,.2,1.05],sepatu=[0,-.05,.28,1.03],rantai=[0,.42,.05,1.05],dada=[0,.05,.42,1.03],punggung=[0,.05,-.42,1.03],leher=[0,.32,.05,1.04],bahu=[0,.40,.05,1.05],karwas=[0,-.25,.15,1.02],sabuk=[0,-.05,.35,1.05],kulitmacan=[0,.15,-.45,1.05],sayap=[0,.10,-.50,1.0],helm=[0,.46,.05,1.05],pedang=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[1.05,99],braies=[.98,99]),dekat=[[10.02,11.02]],ruang=[[0,.38,.16],[8.6,.55,.30],[9.4,.62,.74]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/husar/armour.json','w'),ensure_ascii=False)
for l in langkah: assert len(l['nama'])<=34 and len(l['teks'])<=125 and len(l['kenapa'])<=170,(l['nama'],len(l['teks']),len(l['kenapa']))
for x in bagian: assert len(x['teks'])<=210,x['id']
for x in banding.values(): assert len(x['isi'])<=110 and len(x['kenapa'])<=150
