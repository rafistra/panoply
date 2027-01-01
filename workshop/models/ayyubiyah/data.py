# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/ayyubiyah'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik, celana, dan bot',0,'Tunik linen, celana merah, dan bot kulit lunak.','Naskah bergambar dari tahun 1198 memperlihatkan bot tinggi. Warna di sini perkiraan.','Kenakan tunik',K),
L('Baju rantai panjang',1,'Baju rantai berlengan panjang sampai lutut.','Usama menyebut baju rantai buatan Franka di dalam zirahnya. Panjangnya sampai ke kelim.','Pakai baju rantai',T),
L('Kazaghand',2,'Baju sutra berlapis yang menyembunyikan rantai.','Usama membuka zirahnya sendiri dan menulis isinya: dua lapis rantai, kain felt, sutra kasar, dan bulu kelinci.','Pakai kazaghand',T),
L('Pedang lurus dan sabuk',3,'Pedang lurus bermata dua dengan sarung merah.','Pedang melengkung belum terbukti dipakai pada masa ini. Ukurannya perkiraan.','Pasang sabuk',T),
L('Gada besi',4,'Gada pendek berkepala besi, digantung di pinggul kanan.','Naskah masa itu menyebut gada sebagai senjata pasukan berkuda. Bentuk kepalanya perkiraan.','Gantungkan gada',D),
L('Helm dan tudung rantai',5,'Helm besi membulat dengan pelindung hidung dan tudung rantai.','Nama helm seperti ini, bayda, berarti telur. Helm Suriah dari masa itu belum ada yang terukur.','Pakai helm',D),
L('Perisai rotan',6,'Perisai bundar dari rotan yang digulung dan diikat katun.','Naskah Mesir abad ke-12 menerangkan cara membuatnya. Lebar 58 cm dan warnanya perkiraan.','Angkat perisai',D),
L('Tombak',7,'Tombak berkuda sepanjang 3 meter.','Tombak adalah senjata utama penunggang kuda. Panjang pastinya tidak tercatat.','Pegang tombak',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Pita dan pelindung hidung',teks='Pita kuningan menutup sambungan. Pelindung hidungnya dipaku di dahi.',keyakinan=K),
dict(nama='Mangkuk besi',teks='Dua belahan yang bertemu di puncak, seperti pada helm lama dari Tunisia.',keyakinan=D),
dict(nama='Lapisan dalam',teks='Kain tebal yang menahan benturan.',keyakinan=K),
dict(nama='Tudung rantai',teks='Disebut mighfar. Ia menutup leher, dagu, dan pundak.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('mangkuk','Helm membulat','Di naskah bergambar, helm seperti ini sering diwarnai biru.',D,'^kabuto_(mangkuk|dalam|pita)'),
b('hidung','Pelindung hidung','Sebatang besi yang menahan tebasan ke muka.',D,'^kabuto_hidung'),
b('tudung','Tudung rantai','Pada 1176, rantai di bawah topi menyelamatkan nyawa Saladin.',T,'^kabuto_tudung'),
b('kazaghand','Kazaghand','Dari luar tampak seperti baju mahal biasa. Rantainya hanya mengintip di kelim dan lengan.',T,'^kazaghand'),
b('pita','Pita lengan','Pita seperti ini disebut tiraz. Aslinya sering bertulisan. Kami memakai pola karena kalimatnya tidak diketahui.',D,'^lenganpita'),
b('rantai','Baju rantai','Dipakai di bawah kain supaya besinya tidak panas terkena matahari dan tidak terlihat.',D,'^rantai'),
b('tunik','Pakaian bawah','Linen menahan gesekan dan menyerap keringat.',K,'^(tunik|celana|bot)'),
b('sabuk','Sabuk','Membawa pedang dan gada. Hiasan peraknya perkiraan.',K,'^sabuk'),
b('pedang','Pedang lurus','Palangnya lurus dan tutup gagangnya membulat, seperti pedang Ayyubiyah yang masih ada.',T,'^pedang'),
b('gada','Gada','Pukulannya terasa walau zirah lawan tidak tembus.',D,'^gada'),
b('perisai','Perisai rotan','Rotan lentur dan ringan. Naskah Mesir menyebut perisai rotan yang diikat katun.',D,'^perisai'),
b('tombak','Tombak','Usama menulis tentang tombak sambungan yang sangat panjang, tetapi itu tidak lazim.',D,'^tombak')]
tur=dict(t=8,henti=[['kazaghand','Di mana zirahnya?',[0,-.40,.17],.2,.05,.7,'Di dalam baju ini. Kainnya tebal dan berlajur karena berisi felt dan rantai.'],['tudung','Kenapa dagunya tertutup?',[0,-.12,.13],.3,.03,.5,'Leher adalah sasaran yang mudah. Tudung rantai melindunginya tanpa menghalangi mulut.'],['pedang','Kenapa pedangnya tidak melengkung?',[.26,-.80,.05],.9,.05,1.0,'Pedang lengkung tertua di dunia Islam yang tahunnya jelas berasal dari sekitar 1270.'],['perisai','Apakah rotan cukup kuat?',[.40,-.45,.32],.7,.05,1.1]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='ayyubiyah_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Pakaian penunggang Ayyubiyah','','^(tunik|tunikdalam|celana|bot)__',1,'Linen, kain, kulit','Tunik, celana, dan bot di bawah zirah.',K,.2,.08),
iv('rantai','zirah','Baju rantai Ayyubiyah','','^rantai__',2,'Cincin besi','Baju rantai berlengan panjang sampai lutut.',T,.3,.08),
iv('kazaghand','zirah','Kazaghand','kazaghand','^(kazaghand|lenganpita)__',3,'Sutra, katun, felt','Baju berlapis yang dipasang di atas rantai.',T,.3,.08),
iv('pedang','senjata','Pedang Ayyubiyah','','^(pedang|sabuk)__',4,'Besi, perak, kulit','Pedang lurus bermata dua dengan sabuknya.',T,1.1,.05),
iv('gada','senjata','Gada Ayyubiyah','','^gada__',5,'Besi, kayu, kulit','Gada pendek berkepala besi.',D,-.9,.05),
iv('helm','helm','Helm Ayyubiyah','bayda','helm',6,'Besi, kuningan, rantai','Helm membulat dengan pelindung hidung dan tudung rantai.',D,.5,.08),
iv('perisai','senjata','Perisai rotan Ayyubiyah','turs','^perisai__',7,'Rotan, katun, besi','Perisai bundar selebar 58 cm.',D,.9,.05),
iv('tombak','senjata','Tombak Ayyubiyah','','^tombak__',8,'Besi, kayu','Tombak berkuda sepanjang 3 meter.',D,1.2,.02)]
banding=dict(
 semua=dict(isi='Rantai tersembunyi di dalam baju sutra.',kenapa='Kain melindungi besi dari matahari, dan zirahnya tidak langsung terlihat.',t=8),
 helm=dict(isi='Helm bulat dengan tudung rantai.',kenapa='Tudungnya menutup leher dan dagu, sedangkan muka tetap terbuka.',t=6),
 badan=dict(isi='Kazaghand di atas baju rantai panjang.',kenapa='Lapisan lunak menahan benturan, dan rantai menahan tebasan.',t=3),
 perisai=dict(isi='Perisai bundar dari gulungan rotan.',kenapa='Rotan ringan, jadi mudah dibawa di atas kuda.',t=8),
 kaki=dict(isi='Bot kulit, tanpa pelindung besi.',kenapa='Kami tidak menemukan bukti pelindung kaki untuk masa ini.',t=3),
 senjata=dict(isi='Tombak, pedang lurus, dan gada.',kenapa='Tombak untuk serangan pertama, pedang dan gada untuk jarak dekat.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Isi kazaghand dan tombak sambungan.','Usama ibn Munqidh, abad ke-12, terjemahan Cobb','https://erenow.org/postclassical/islamandthecrusades2008/69.php'),
S('Helm bayda, pelindung hidung, dan tudung rantai.','Nicolle: helm Islam awal','https://warfare.6te.net/Nicolle-Islam-helmets.htm'),
S('Baju dan bot di naskah bergambar tahun 1198.','Wikipedia: Kitab al-Diryaq','https://en.wikipedia.org/wiki/Kit%C4%81b_al-Diry%C4%81q'),
S('Pedang lurus dari masa Ayyubiyah.','Sotheby’s: pedang abad ke-12 sampai ke-13','https://www.sothebys.com/en/auctions/ecatalogue/2006/arts-of-the-islamic-world-l06222/lot.164.html'),
S('Pedang lengkung tertua yang tahunnya jelas.','Khalili Collections: pedang Baybars','https://www.khalilicollections.org/collections/islamic-art/khalili-collection-islamic-art-sword-with-the-name-and-blazon-of-the-mamluk-sultan-baybars-mtw1491/')]
z=dict(id='ayyubiyah',nama='Penunggang Ayyubiyah',tahun=1187,tempat='Suriah dan Mesir, zaman Saladin, sekitar tahun 1187',sub='Pasukan berkuda Saladin',
 peta=dict(w='mesir',x='Penunggang kuda berat dari pasukan Saladin, dengan rantai yang tersembunyi di dalam baju sutra.'),
 lambang='ayyubiyah ayyubid saladin salahuddin hattin 1187 kazaghand jubah zirah rantai mail bayda helm helmet mighfar tiraz turs perisai rotan cane shield gada mace cavalry kuda suriah syria mesir egypt crusade perang salib',
 pembuka='Ia tampak seperti orang kaya yang berpakaian rapi. Di balik sutranya ada rantai besi.',
 bahan=B,urut=['tunik','rantai','kazaghand','pedang','gada','helm','perisai','tombak'],ikut=dict(celana='tunik',bot='tunik',tunikdalam='tunik',lenganpita='kazaghand',sabuk='pedang'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],celana=[0,-.10,.30,1.06],bot=[0,-.05,.25,1.05],rantai=[0,.45,.10,1.08],kazaghand=[0,.45,.15,1.10],lenganpita=[0,.45,.15,1.10],sabuk=[0,.05,.35,1.06],pedang=[.25,.05,.15,1],gada=[-.25,.05,.15,1],helm=[0,.46,.05,1.05],perisai=[.25,.05,.35,1],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],braies=[.98,99],tunikdalam=[1.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.12],[4.4,.45,.20],[5.4,.50,.20],[6.4,.55,.45],[7.4,.90,.45]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/ayyubiyah/armour.json','w'),ensure_ascii=False)
