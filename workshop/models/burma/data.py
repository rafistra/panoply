# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/burma'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='burma_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); H=lambda isi,kenapa,t:dict(isi=isi,kenapa=kenapa,t=t)
langkah=[
L('Kain bawah pahsoe',0,'Kain kotak-kotak yang ditarik di antara kaki dan diselipkan, jadi mirip celana longgar.','Namanya pahsoe. Cara melilitnya terlihat di gambar jenderal Burma dari abad ke-19.','Lilitkan pahsoe',T),
L('Jubah merah panjang',1,'Jubah beludru merah berlengan panjang, bertepi sulaman payet emas.','Di setiap manset ada satu lidah api yang naik ke arah siku. Panjang jubahnya mengikuti set asli di London.','Kenakan jubah',T),
L('Jaket hijau',2,'Jaket beludru hijau yang ketat di pinggang dan melebar di pinggul.','Jaket dan jubah adalah dua pakaian terpisah. Keduanya digambar di manuskrip istana.','Kenakan jaket',T),
L('Selendang dan lempeng awan',3,'Selendang merah muda di pinggang, dan lempeng berbentuk awan di depan dan belakang.','Bentuk lempengnya terbukti. Isinya tidak tercatat, dan cara mengikatnya tafsiran kami.','Ikat selendang',D),
L('Kerah berlidah api',4,'Kerah tiga tingkat dengan tiga lidah api di tiap bahu, lalu kalung emas menyilang.','Kalung ini disebut salwe dan menandai pangkat. Manuskrip yang kami ikuti menulis 15 untai.','Pasang kerah',T),
L('Topi dalam dan helm emas',5,'Topi beludru dengan penutup telinga, lalu helm emas dengan menara ramping.','Bentuknya digambar di manuskrip. Ukurannya perkiraan, karena set asli di London tidak punya helm.','Pakai helm',T),
L('Pedang dha',6,'Pedang bermata satu tanpa pelindung tangan, diselipkan di selendang.','Pedang di set asli bergagang gading dan bertali hijau. Panjangnya kira-kira 88 cm.','Selipkan dha',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Topi dalam',teks='Topi beludru merah dengan dua lidah penutup di tiap sisi.',keyakinan=T),
dict(nama='Helm bermenara',teks='Mangkuk dan pinggiran emas, dua belas daun tegak, dan menara ramping.',keyakinan=D)]
bagian=[
b('menara','Menara helm','Batang ramping dengan untaian daun kecil dan panji mungil di puncaknya.',T,'^kabuto_helm__emas$'),
b('daun','Hiasan permata helm','Dua belas daun tegak, sesuai angka 12 di manuskrip. Jenis permatanya tidak tercatat.',D,'^kabuto_helm__permata'),
b('helm','Helm emas','Catatan tahun 1825 menyebut helm seperti ini dibuat dari bubur kertas berlapis emas.',D,'^kabuto_helm'),
b('dalam','Topi dalam','Dua lidah di tiap sisi menutup telinga dan tengkuk. Ujungnya menggulung.',T,'^kabuto_dalam'),
b('kerah','Kerah awan','Tiga tingkat kain bersulam yang saling menumpuk. Lidah api di bahunya berdiri tegak.',T,'^kerah'),
b('salwe','Kalung salwe','Untaian rantai emas dengan empat hiasan bundar. Kelilingnya perkiraan.',T,'^salwe'),
b('lempeng','Lempeng awan','Dua kait besar menggulung keluar dari atasnya. Kami tidak tahu apakah ada logam di dalamnya.',T,'^lempeng'),
b('selempang','Selendang pinggang','Kain merah muda bertitik emas dengan dua ujung panjang.',T,'^selempang'),
b('sulamjaket','Tepi sulam jaket','Benang emas dan payet kecil dijahit di atas kain merah.',T,'^jaket__payet'),
b('jaket','Jaket beludru','Pinggulnya melebar supaya mudah melangkah.',T,'^jaket'),
b('manset','Tepi sulam jubah','Sulaman yang sama ada di kelim, bukaan depan, dan manset.',T,'^jubah__(payet|tepi_hijau)'),
b('jubah','Jubah beludru','Merahnya mengikuti manuskrip. Set asli di London berwarna ungu kemerahan.',T,'^jubah'),
b('pahsoe','Pahsoe','Kaki dibiarkan telanjang, seperti di gambar dari masa itu.',T,'^pahsoe'),
b('gagang','Gagang dha','Gading dengan cincin perak. Kenopnya berbentuk kuncup teratai.',T,'^pedang__(gading|perak)'),
b('pedang','Sarung dha','Kayu yang dililit dan diikat tali hijau.',T,'^pedang')]
tur=dict(t=6,henti=[['kerah','Untuk apa lidah api di bahunya?',[.12,-.10,.02],.5,.10,.62,'Bentuk ini membuat bahunya tampak lebar dan megah. Lidahnya dari kain bersulam, bukan logam.'],['salwe','Apa arti kalung emasnya?',[0,-.40,.17],.25,.05,.58,'Jumlah untainya menunjukkan pangkat. Manuskrip yang kami ikuti menulis 15 untai untuk busana ini.'],['jaket','Apakah ini zirah?',[0,-.45,.15],.4,.05,.80,'Bukan. Ini busana perang untuk upacara, dari beludru dan benang emas.'],['helm','Dari apa helmnya?',[0,.25,.0],.6,.05,.70]])
inventaris=[
iv('pahsoe','pakaian','Pahsoe Burma','','^pahsoe__',1,'Kain','Kain kotak-kotak yang dililit seperti celana.',T,.30,.05),
iv('jubah','pakaian','Jubah upacara Burma','','^jubah__',2,'Beludru, benang emas, payet','Jubah merah berlengan panjang sampai bawah lutut.',T,.35,.05),
iv('jaket','pakaian','Jaket upacara Burma','','^jaket__',3,'Beludru, benang emas, payet','Jaket hijau tanpa lengan yang melebar di pinggul.',T,.35,.08),
iv('lempeng','pakaian','Selendang dan lempeng awan','','^(selempang|lempeng)__',4,'Kain, payet','Selendang pinggang dengan lempeng hias di perut dan punggung.',T,.35,.08),
iv('kerah','pakaian','Kerah awan Burma','','^(kerah|salwe)__',5,'Kain, benang emas, rantai','Kerah tiga tingkat dengan lidah api dan kalung pangkat.',T,.40,.12),
iv('helm','helm','Helm emas Burma','','helm',6,'Bubur kertas berlapis emas','Helm bertepi lebar dengan menara ramping di atas topi beludru.',D,.75,.06),
iv('dha','senjata','Dha','','^pedang__',7,'Baja, gading, perak, kayu','Pedang bermata satu dalam sarung kayu.',T,.8,.05)]
banding=dict(
 semua=H('Pejabat istana Burma dalam busana perang upacara, sekitar 1880.','Bentuknya mengikuti manuskrip istana dan satu set asli di London.',7),
 helm=H('Helm emas bertepi lebar dengan menara.','Helm ini menunjukkan kedudukan. Bahannya ringan dan tidak dibuat untuk menahan senjata.',6),
 badan=H('Jubah dan jaket beludru bersulam emas.','Ini pakaian upacara. Kami tidak menemukan bukti bahwa busana ini dipakai bertempur.',5),
 perisai=H('Tidak ada perisai.','Manuskrip tahun 1880 tidak memasukkan perisai ke dalam busana ini.',7),
 kaki=H('Kain pahsoe dan kaki telanjang.','Gambar jenderal dari masa itu juga memperlihatkan kaki telanjang.',1),
 senjata=H('Satu pedang dha.','Prajurit biasa waktu itu membawa senapan dan dha.',7))
V='https://collections.vam.ac.uk/item/'
sumber=[
S('Semua bagian busana militer istana, digambar terpisah dan berwarna, sekitar 1880.','Victoria and Albert Museum, IM.320-1924',V+'O63408/'),
S('Set asli dari Mandalay, 1850 sampai 1875: jubah, jaket, kerah, topi dalam, dan dha.','Victoria and Albert Museum, IM.44-1912',V+'O11766/'),
S('Kalung salwe dengan 12 untai dan empat hiasan.','Victoria and Albert Museum, IS.15-1947',V+'O12507/'),
S('Seorang jenderal berpakaian perang, dengan pahsoe dan dha.','Victoria and Albert Museum, IS.136:26',V+'O1176978/'),
S('Panjang sebuah dha, 88 cm.','Victoria and Albert Museum, IS.52-1968',V+'O451193/'),
S('Helm bubur kertas berlapis emas, salwe, dan sebutan busana perang untuk upacara.','T.A. Trant, Two Years in Ava, 1827','https://archive.org/details/twoyearsinavafro00tranrich'),
S('Busana perang raja, dengan jaket dan jubah yang terpisah.','Win Pa Pa Lwin, 2022','https://meral.edu.mm/record/9018/files/Win%20Pa%20Pa%20Lwin%20(47%20to%2058).pdf')]
z=dict(id='burma',nama='Pejabat istana Burma',tahun=1880,tempat='Mandalay, Burma (kini Myanmar), sekitar 1880',sub='Busana perang upacara, Burma',
 peta=dict(w='khmer',x='Pejabat istana Mandalay dalam busana perang upacara: beludru bersulam emas, kerah berlidah api, dan helm bermenara.'),
 lambang='burma myanmar konbaung mandalay istana court pejabat official dha pedang sword salwe pahsoe helm emas gold helmet beludru velvet payet sequin upacara ceremonial jenderal general asia tenggara southeast asia',
 pembuka='Ini busana perang untuk upacara istana, bukan zirah tempur. Prajurit biasa waktu itu memakai jaket sederhana, topi pernis, dan senapan.',
 bahan=B,urut=['pahsoe','jubah','jaket','selempang','kerah','helm','pedang'],ikut=dict(lempeng='selempang',salwe='kerah'),tunda=[],
 datang=dict(pahsoe=[0,-.15,.10,1.12],jubah=[0,.02,.28,1.10],jaket=[0,.02,.26,1.10],selempang=[0,0,.24,1.12],lempeng=[0,.05,.24,1.04],kerah=[0,.32,.02,1.06],salwe=[0,.34,.06,1.06],helm=[0,.30,0,1.02],pedang=[.24,.10,.14,1]),
 sembunyi=dict(braies=[.98,99],tubuh=[1.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.16],[5.4,.62,.42]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/burma/armour.json','w'),ensure_ascii=False)
