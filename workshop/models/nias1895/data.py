# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/nias1895'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Cawat',0,'Kain dililit di pinggang dan lewat di antara kaki. Ujungnya yang panjang menjuntai di depan.','Bentuk dan motif pucatnya terlihat di foto. Warnanya perkiraan kami, karena fotonya hitam putih.','Lilitkan cawat',T),
L('Baju lengan panjang',1,'Baju gelap yang terbuka di depan, dengan pita segitiga di ujung lengan.','Baju ini menjadi alas zirah. Bentuk dan manset segitiganya terlihat jelas di foto.','Kenakan baju',T),
L('Hiasan pinggang',2,'Pita lebar berlubang-lubang yang melingkar di atas cawat.','Pita ini terlihat pada satu dari dua foto yang kami ikuti. Bahan logamnya perkiraan kami.','Pasang hiasan pinggang',T),
L('Rompi zirah',3,'Panel tegak dari lembar logam tipis, melebar di pinggul, dengan sayap di kedua bahu.','Sayap menahan sabetan ke leher dan bahu. Lapisan kulit di balik logamnya tafsiran kami.','Kenakan rompi zirah',D),
L('Kalung kehormatan',4,'Dua cincin besar di leher. Yang gelap disebut kalabubu.','Kalung ini dipakai pria bangsawan yang dianggap berjasa dalam perang antarkampung.','Pasang kalung',D),
L('Gelang bertumpuk',5,'Lima cincin tebal berwarna pucat di lengan bawah kanan.','Bentuknya terlihat di foto. Bahannya tidak diketahui, jadi warna kerangnya perkiraan.','Pasang gelang',T),
L('Pedang dan bola jimat',6,'Pedang di sarung bergelang logam. Di mulut sarungnya ada bola yang dikelilingi taring.','Bola itu menyimpan jimat pelindung. Di ketiga foto yang kami periksa, bola ini selalu ada.','Ikat pedang',T),
L('Kumis logam',7,'Lempeng melengkung di atas bibir, diikat dengan tali ke belakang kepala.','Kumis ini membuat wajah pemakainya tampak garang. Itu tafsiran kami.','Pasang kumis',T),
L('Helm berdahan',8,'Mangkuk bertepi sempit dengan dahan logam, dua lempeng bergerigi, dan rumbai.','Hiasan setinggi ini membuat pemimpin mudah dikenali. Ukurannya perkiraan dari foto.','Pakai helm',T),
L('Memegang tombak',9,'Tombak bermata ramping dengan lilitan rotan di gagangnya.','Panjangnya kira-kira 210 cm. Kami menaksirnya dari foto seorang prajurit Nias sekitar tahun 1870.','Ambil tombak',D),
L('Perisai baluse',10,'Perisai kayu berbentuk daun, 128 cm, dengan tonjolan bundar yang melindungi tangan.','Lilitan rotan mencegah papan terbelah saat ditebas. Pegangan di baliknya perkiraan kami.','Angkat perisai',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Tangkai berumbai',teks='Dua tangkai belang melengkung ke belakang. Di ujungnya tergantung rumbai gelap.',keyakinan=T),
dict(nama='Cabang',teks='Dua cabang ramping seperti tanduk rusa. Bahannya tidak bisa dipastikan dari foto.',keyakinan=D),
dict(nama='Lempeng bergerigi',teks='Lembar logam tipis yang digunting seperti bulu burung, satu di tiap sisi.',keyakinan=T),
dict(nama='Dahan logam',teks='Batang di tengah dengan daun runcing di kiri dan kanan. Batangnya condong ke belakang.',keyakinan=T),
dict(nama='Mangkuk helm',teks='Mangkuk bertepi sempit yang menutup kepala. Di dahinya ada hiasan kecil.',keyakinan=T),
dict(nama='Anyaman dalam',teks='Anyaman rotan sebagai alas di kepala. Rinciannya perkiraan kami.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('dahan','Dahan logam','Hiasan tertinggi di helm. Daunnya berselang di kiri dan kanan batang, dengan bintang kecil di puncaknya.',T,'^kabuto_dahan'),
b('samping','Lempeng bergerigi','Tepinya digunting menjadi deretan lidah lancip, dan ujung atasnya digulung.',T,'^kabuto_samping'),
b('cabang','Cabang','Bentuknya mirip tanduk rusa. Kami belum tahu apakah aslinya tanduk, kayu, atau logam.',D,'^kabuto_cabang'),
b('tangkai','Tangkai berumbai','Tangkainya belang gelap dan terang. Rumbainya ikut bergoyang saat pemakainya bergerak.',T,'^kabuto_tangkai'),
b('mangkuk','Mangkuk helm','Tepinya sempit dan sedikit melebar. Ukurannya kami sesuaikan dengan kepala manekin.',T,'^kabuto_mangkuk'),
b('lapis','Anyaman dalam','Alas rotan di dalam helm. Rinciannya perkiraan kami.',K,'^kabuto_lapis'),
b('kumis','Kumis logam','Ujungnya melengkung ke atas seperti taring. Tali di pipi menahannya tetap di tempat.',T,'^kumis'),
b('kalabubu','Kalabubu','Contoh yang tersimpan tersusun dari cakram tempurung kelapa. Kalung ini dikaitkan dengan pemenggalan kepala musuh, yang dulu dipercaya memberi kekuatan pelindung bagi kampung.',D,'^kalung__(tempurung|alur)'),
b('cincin','Cincin leher kedua','Lebih tipis dan lebih terang daripada kalabubu. Warna kuningannya perkiraan.',D,'^kalung__kuningan'),
b('gerigi','Gerigi punggung','Deretan duri kecil di garis tengah punggung. Dari samping bentuknya seperti punggung buaya.',T,'^rompi__gerigi'),
b('rusuk','Rusuk panel','Garis menonjol di sambungan antarpanel. Garis ini membuat lembar tipis lebih kaku.',T,'^rompi__rusuk'),
b('tepi','Tepi rompi','Tepi gelap yang tebal membungkus pinggiran logam supaya tidak melukai pemakainya.',T,'^rompi__tepi'),
b('rompi','Rompi zirah','Rompi serupa di Belanda dibuat dari lembar timah bercat hitam dan kuning. Zirah Nias lain memakai kulit kerbau atau kulit buaya.',D,'^rompi'),
b('manset','Manset segitiga','Pita bermotif di ujung lengan. Bentuk segitiganya dari foto, warnanya perkiraan.',T,'^baju__manset'),
b('baju','Baju lengan panjang','Kainnya terlihat gelap di foto. Bagian depannya terbuka, jadi dada tetap terlihat.',T,'^baju'),
b('gelang','Gelang bertumpuk','Cincin beralur yang ditumpuk di lengan kanan. Bahannya mungkin kerang atau logam.',T,'^gelang'),
b('jimat','Bola jimat','Keranjang anyam seukuran kepalan tangan, dikelilingi taring. Jenis hewannya tidak kami ketahui.',T,'^pedang__(taring|anyaman)'),
b('hulu','Hulu pedang','Hulu pedang Nias sering berbentuk kepala makhluk dengan rahang terbuka. Di foto bentuknya kurang jelas, jadi kami sederhanakan.',D,'^pedang__kayu_hulu'),
b('pedang','Sarung pedang','Sarung kayu dengan gelang terang dan gelap berselang. Panjang pedang bersarung ini kira-kira 58 cm.',T,'^pedang'),
b('pinggang','Hiasan pinggang','Dua kawat dengan sulur di antaranya. Pola sulurnya kami sederhanakan.',T,'^pinggang'),
b('ujung','Ujung cawat','Kain bermotif yang menjuntai sampai lutut. Motif belah ketupatnya kami sederhanakan dari foto.',T,'^ujung'),
b('cawat','Cawat','Lilitan kain di pinggang. Warna merah dan garisnya perkiraan.',D,'^cawat'),
b('mata','Mata tombak','Ramping seperti daun, dari besi.',D,'^tombak__besi_tombak'),
b('tombak','Gagang tombak','Kayu dengan beberapa lilitan rotan, supaya tidak licin dan tidak mudah retak.',D,'^tombak'),
b('tonjolan','Tonjolan tengah','Ruang di baliknya memberi tempat bagi kepalan tangan. Papan dan tonjolan dipahat dari satu kayu.',T,('^perisai__kayu_baluse',{'pusat':.08})),
b('rotan','Lilitan rotan','Rotan melingkari papan dari depan sampai belakang. Kalau kayunya retak, papan tetap menyatu.',T,'^perisai__rotan'),
b('perisai','Baluse','Dua contoh di Singapura panjangnya 125 dan 128 cm. Bentuk daun dengan ekor panjang ini khas Nias Selatan.',T,'^perisai')]
tur=dict(t=9,henti=[['rompi','Apakah ini zirah besi?',[.10,-.42,.12],.35,.05,.75,'Belum tentu. Di foto terlihat lembar logam tipis, dan contoh di museum Belanda dibuat dari timah bercat.'],['kumis','Kenapa memakai kumis logam?',[0,-.06,.12],.30,.02,.42],['jimat','Apa isi bola di pinggangnya?',[.02,-.69,.20],.15,.08,.50,'Benda-benda kecil yang dipercaya melindungi pemakainya. Bola seperti ini selalu ada di mulut sarung pedang.'],['gerigi','Untuk apa gerigi di punggungnya?',[0,-.40,-.16],3.5,.05,.85],['dahan','Dari mana kita tahu bentuk helmnya?',[0,.25,-.02],.25,.02,.95,'Dari dua foto studio yang dibuat antara 1892 dan 1922. Foto itu memperlihatkan helmnya dari depan dan samping.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='nias1895_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('cawat','pakaian','Cawat Nias','','^(cawat|ujung)__',1,'Kain tenun','Kain pinggang dengan ujung bermotif yang menjuntai sampai lutut.',T,.30,.05),
iv('baju','pakaian','Baju lengan panjang','','^baju__',2,'Kain tenun','Baju gelap terbuka dengan manset segitiga, dipakai di bawah rompi.',T,.35,.05),
iv('pinggang','pakaian','Hiasan pinggang','','^pinggang__',3,'Logam, kain','Pita berlubang di atas cawat. Bahannya perkiraan.',T,.30,.15),
iv('rompi','zirah','Rompi zirah Nias','baru oroba','^rompi__',4,'Lembar logam, kulit','Rompi berpanel dengan sayap bahu dan gerigi punggung.',D,.45,.05),
iv('kalung','pakaian','Kalung kalabubu','kalabubu','^kalung__',5,'Tempurung kelapa, kuningan','Kalung kehormatan pria bangsawan, dikaitkan dengan perang antarkampung.',D,.35,.35),
iv('gelang','pakaian','Gelang bertumpuk','','^gelang__',6,'Tidak diketahui','Lima cincin pucat di lengan kanan.',T,.8,.25),
iv('pedang','senjata','Pedang Nias','balato','^pedang__',7,'Besi, kayu, kuningan, taring','Pedang bersarung dengan bola jimat di mulut sarungnya.',T,.35,.10,gulir=.6),
iv('kumis','zirah','Kumis logam','','^kumis__',8,'Logam, tali','Lempeng melengkung di atas bibir.',T,.35,.10),
iv('helm','helm','Helm berdahan Nias','','helm',9,'Logam, rotan, serat','Mangkuk bertepi dengan dahan logam, lempeng bergerigi, dan rumbai.',T,.40,.05),
iv('tombak','senjata','Tombak Nias','toho','^tombak__',10,'Kayu, besi, rotan','Tombak ramping, kira-kira 210 cm.',D,.3,.05,gulir=.6),
iv('perisai','senjata','Perisai baluse','baluse','^perisai__',11,'Kayu, rotan','Perisai berbentuk daun dengan ekor panjang.',T,.45,.05)]
banding=dict(
 semua=dict(isi='Prajurit bangsawan Nias Selatan pada akhir abad ke-19, mengikuti foto studio.',kenapa='Pria di foto berpose di studio. Belum tentu semua perlengkapan ini dipakai bersama di medan perang.',t=11),
 helm=dict(isi='Mangkuk bertepi dengan dahan logam dan lempeng bergerigi.',kenapa='Hiasannya lebih banyak menunjukkan kedudukan daripada menahan pukulan.',t=9),
 badan=dict(isi='Rompi berpanel logam tipis yang terbuka di depan.',kenapa='Sayap bahunya lebar, jadi sabetan ke leher lebih dulu mengenai logam.',t=4),
 perisai=dict(isi='Perisai kayu berbentuk daun, 128 kali 30 cm.',kenapa='Sempit dan ringan, sehingga mudah digerakkan untuk menangkis tombak.',t=11),
 kaki=dict(isi='Kaki telanjang, hanya cawat di pinggang.',kenapa='Semua orang di foto rujukan kami bertelanjang kaki.',t=1),
 senjata=dict(isi='Tombak di tangan, pedang di pinggang.',kenapa='Tombak menjaga jarak dengan lawan. Pedang dipakai saat sudah dekat.',t=10))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); W='https://commons.wikimedia.org/wiki/File:COLLECTIE_TROPENMUSEUM_'
sumber=[
S('Foto utama: rompi berpanel, helm berdahan, kumis logam, kalung, gelang, dan bola jimat, dibuat antara 1892 dan 1922.','Tropenmuseum TMnr 60046761, C.B. Nieuwenhuis',W+'Studioportret_van_een_man_in_krijgskleding_TMnr_60046761.jpg'),
S('Rompi, gerigi punggung, dan helm dari depan dan samping, serta cawat dan kaki telanjang.','Tropenmuseum TMnr 60042492, C.B. Nieuwenhuis',W+'Studioportret_van_twee_mannen_in_krijgskleding_Zuid-Nias_TMnr_60042492.jpg'),
S('Prajurit Nias sekitar tahun 1870 dengan perisai dan tombak, tanpa zirah logam.','Tropenmuseum TMnr 60003375, Woodbury & Page',W+'Een_krijger_uit_Nias._TMnr_60003375.jpg'),
S('Seorang kepala kampung berhelm logam bersama prajurit berperisai dan bertombak.','Tropenmuseum TMnr 10004812',W+'Niasvorst_met_voorvechters_kampong_Hili_Simaetano_Zuid-Nias_TMnr_10004812.jpg'),
S('Rompi pembanding dari timah bercat hitam dan kuning, 49,7 x 36 x 22,9 cm, dan daftar bahan zirah Nias lain.','Tropenmuseum TM-6402-1a: Baru oröba','https://commons.wikimedia.org/wiki/File:Cuirass_of_a_warrior_-_Baru_or%C3%B6ba_TM-6402-1a.png'),
S('Perisai baluse 128,3 x 30,3 cm.','Roots.gov.sg, koleksi nasional Singapura: perisai 1001656','https://www.roots.gov.sg/Collection-Landing/listing/1001656'),
S('Perisai baluse 125,5 x 27 cm.','Roots.gov.sg, koleksi nasional Singapura: perisai 1004063','https://www.roots.gov.sg/Collection-Landing/listing/1004063'),
S('Pedang Nias 57,6 cm dan bentuk hulu yang umum.','Roots.gov.sg, koleksi nasional Singapura: pedang 1076127','https://www.roots.gov.sg/Collection-Landing/listing/1076127'),
S('Tombak toho dari kayu, besi, dan rotan.','Weltmuseum Wien: Hunting spear 90767','https://www.weltmuseumwien.at/en/objects/hunting-spear-426546'),
S('Kalung kalabubu: cakram tempurung kelapa, ukuran, dan maknanya. Halaman pedagang yang mengutip Feldman (1990) dan Rodgers (1995).','Michael Backman Ltd: Nias kalabubu','https://michaelbackmanltd.com/object/nias-kalabubu/')]
g=dict(cawat=[0,0,.25,1.1],ujung=[0,0,.25,1.1],baju=[0,.45,.05,1.1],pinggang=[0,0,.22,1.15],rompi=[0,.50,.05,1.12],kalung=[0,.40,.05,1.05],gelang=[-.10,-.22,.05,1],pedang=[.05,-.05,.30,1],kumis=[0,0,.22,1.05],helm=[0,.46,.05,1.05],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1])
z=dict(id='nias1895',nama='Prajurit bangsawan Nias',tahun=1895,tempat='Nias Selatan, sekitar 1895',sub='Nias Selatan',
 peta=dict(w='nusantara',x='Prajurit bangsawan dari Nias Selatan pada akhir abad ke-19, dengan rompi berpanel logam, helm berdahan, kalung kalabubu, dan perisai baluse.'),
 lambang='nias south nias sumatra sumatera indonesia nusantara prajurit bangsawan noble warrior baru oroba rompi zirah armour jacket kalabubu kalung neck ring balato pedang sword baluse perisai shield toho tombak spear helm helmet kumis logam moustache jimat amulet tropenmuseum nieuwenhuis',
 pembuka='Susunan ini mengikuti dua foto studio dari Nias Selatan, yang dibuat antara tahun 1892 dan 1922. Karena fotonya hitam putih, warna kainnya perkiraan.',
 bahan=B,urut=['cawat','baju','pinggang','rompi','kalung','gelang','pedang','kumis','helm','tombak','perisai'],ikut=dict(ujung='cawat'),tunda=['perisai'],datang=g,
 sembunyi=dict(tubuh=[2.05,99],braies=[.98,99]),dekat=[[7.02,9.02]],atas_dekat=.62,ruang=[[0,.45,.16],[3,.50,.18],[8,.55,.55],[9.4,.62,.56]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/nias1895/armour.json','w'),ensure_ascii=False)
