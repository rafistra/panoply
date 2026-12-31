# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/moro'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana putih',0,'Celana katun longgar sampai betis.','Thomas Forrest melihat celana seperti ini di Sulu pada 1770-an. Potongannya tafsiran kami.','Pakai celana',D),
L('Baju dalam',1,'Baju katun putih berlengan sempit.','Baju ini mencegah cincin dan tepi pelat menggesek kulit.','Kenakan baju dalam',D),
L('Baju tanduk',2,'Lempeng tanduk kerbau yang disambung dengan rantai kuningan. Bagian depannya terbuka dan ditutup dua kait.','Tanduk lebih ringan daripada besi dan tidak berkarat di udara laut.','Kenakan baju tanduk',T),
L('Selempang',3,'Kain yang dililit di pinggang, dengan dua ujung menjuntai di depan.','Selempang menjadi tempat menyelipkan keris. Warna dan letaknya perkiraan kami.','Lilitkan selempang',K),
L('Keris',4,'Keris panjang bersarung kayu, dengan hulu berbentuk kepala kakatua.','Keris Moro lebih besar daripada keris Jawa dan dipakai juga untuk menebas.','Selipkan kerisnya',T),
L('Ikat kepala',5,'Kain tipis yang membungkus kepala di bawah helm.','Helm logam butuh alas yang empuk. Kain ini perkiraan kami.','Ikat kain kepala',K),
L('Helm kuningan',6,'Helm berjambul tinggi, dengan pet runcing, pelindung pipi, dan bulu merah.','Bentuknya meniru helm Eropa yang disebut burgonet. Pengrajin setempat membuatnya dari kuningan.','Pakai helm',T),
L('Memegang tombak',7,'Tombak panjang bermata baja yang ramping.','Set di museum Singapura juga berisi tombak. Panjang 200 cm perkiraan kami.','Ambil tombak',D),
L('Perisai taming',8,'Perisai kayu bundar yang agak mengerucut, dengan ukiran di tengah dan di tepi.','Bentuk bundar yang ringan cocok untuk pertarungan jarak dekat.','Angkat taming',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Bulu merah',teks='Bulu dimasukkan ke tabung kecil di kiri depan. Bulu pada helm museum panjangnya 54 sampai 59 cm, sedangkan bulu di sini lebih pendek.',keyakinan=D),
dict(nama='Jambul logam',teks='Jambul tinggi dari dahi ke tengkuk. Pada helm asli, bagian ini sering ditembus ukiran.',keyakinan=T),
dict(nama='Pet runcing',teks='Menaungi mata dan menahan tebasan dari atas.',keyakinan=T),
dict(nama='Pelindung tengkuk',teks='Lembar pendek yang miring ke belakang.',keyakinan=T),
dict(nama='Pelindung pipi',teks='Dua lembar berengsel dengan tepi bergelombang.',keyakinan=T),
dict(nama='Mangkuk helm',teks='Kuningan dengan pita sulur dan garis tepi seperti tali.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('bulu','Bulu merah','Bulu pada helm museum panjangnya sampai 59 cm. Kami membuatnya lebih pendek supaya mudah dilihat.',D,'^kabuto_bulu'),
b('jambul','Jambul helm','Tinggi dan berhias sulur, dengan tepi seperti tali pilin.',T,'^kabuto_jambul'),
b('pet','Pet runcing','Bagian depan helm yang menjorok ke atas mata.',T,'^kabuto_pet'),
b('pipi','Pelindung pipi','Bisa bergerak karena berengsel di tepi helm.',T,'^kabuto_pipi'),
b('tengkuk','Pelindung tengkuk','Menutup bagian belakang leher.',T,'^kabuto_tengkuk'),
b('helm','Helm kuningan','Helm sejenis di New York beratnya 2,3 kg.',T,'^kabuto'),
b('ikat','Ikat kepala','Alas empuk di bawah helm. Warnanya perkiraan.',K,'^ikat'),
b('kait','Kait daun','Dua kait kuningan berbentuk daun menutup bukaan depan.',T,'^pelat__kait'),
b('cincin','Cincin penyambung','Cincin kuningan masuk ke lubang di tepi lempeng dan menyambungnya ke rantai.',T,'^pelat__cincin'),
b('tanduk','Lempeng tanduk','Dipotong dari tanduk kerbau. Punggungnya memakai baris pendek yang bertindih, supaya pemakainya bisa membungkuk.',T,'^pelat__tanduk'),
b('rantai','Rantai kuningan','Setiap cincin menyambung empat cincin lain. Cincinnya tidak dipaku keling.',T,'^zirah'),
b('ujung','Ujung selempang','Pola dan warnanya perkiraan kami.',K,'^selempang__ujung_selempang'),
b('selempang','Selempang','Menutup sebagian pita rantai di pinggang.',K,'^selempang'),
b('hulu','Hulu kakatua','Kepala burung dari gading atau tulang, dengan pegangan berlilit perak.',T,'^keris__(gading|tanduk_hulu)'),
b('keris','Sarung keris','Kayu dengan pita perak. Mulut sarungnya melebar ke satu sisi.',T,'^keris'),
b('baju','Baju dalam','Hanya lengan dan tepi lehernya yang terlihat.',D,'^baju'),
b('celana','Celana putih','Forrest menggambarkan pakaian Sulu, jadi memakainya di Mindanao adalah tafsiran.',D,'^celana'),
b('mata','Mata tombak','Ramping, kira-kira 40 cm.',D,'^tombak__(besi_tombak|rotan)'),
b('tombak','Gagang tombak','Kayu gelap dengan lilitan rotan di bawah mata tombak.',D,'^tombak'),
b('pegangan','Pegangan taming','Bentuk tali di sisi dalam disederhanakan.',K,'^perisai__tali_pegangan'),
b('perisai','Taming','Perisai kayu di museum Singapura bergaris tengah 73,4 cm.',T,'^perisai')]
tur=dict(t=7,henti=[['tanduk','Kenapa zirahnya dari tanduk?',[0,-.42,.17],.30,.05,.80,'Kerbau mudah didapat di Mindanao. Tanduknya liat, ringan, dan bisa dibentuk dengan panas.'],['helm','Kenapa helmnya mirip helm Spanyol?',[0,.10,.05],.90,.10,.75,'Orang Moro berperang dan berdagang dengan Spanyol selama tiga abad. Pengrajinnya meniru bentuk helm itu dan menambah hiasan sendiri.'],['tanduk','Kenapa lempeng punggungnya kecil?',[0,-.28,-.17],2.75,.10,.75,'Lempeng kecil yang bertindih bisa saling bergeser, jadi pemakainya mudah membungkuk.'],['hulu','Burung apa di hulu kerisnya?',[.10,-.38,.17],.75,.05,.45]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='moro_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana putih Moro','','^celana__',1,'Katun','Celana longgar sampai betis.',D,.30,.05),
iv('baju','pakaian','Baju dalam putih','','^baju__',2,'Katun','Baju berlengan sempit di bawah zirah.',D,.30,.05),
iv('zirah','zirah','Baju tanduk Moro','','^(zirah|pelat)__',3,'Tanduk kerbau, kuningan','Lempeng tanduk yang disambung dengan rantai kuningan, mengikuti baju di Field Museum dan museum Singapura.',T,.30,.05),
iv('selempang','pakaian','Selempang Moro','','^selempang__',4,'Katun atau sutra','Lilitan pinggang tempat menyelipkan keris.',K,.40,.05),
iv('keris','senjata','Keris Moro','kalis','^keris__',5,'Baja, kayu, perak, gading','Keris panjang dengan hulu berbentuk kepala kakatua.',T,.70,.10),
iv('ikat','pakaian','Ikat kepala Moro','','^ikat__',6,'Katun','Kain tipis di bawah helm.',K,.40,.10),
iv('helm','helm','Helm kuningan Moro','','helm',7,'Kuningan, bulu','Helm berjambul yang meniru burgonet Eropa, dengan pelindung pipi berengsel.',T,.60,.08),
iv('tombak','senjata','Tombak Moro','','^tombak__',8,'Kayu, baja','Tombak bermata ramping dengan gagang gelap.',D,.3,.05,gulir=.6),
iv('perisai','senjata','Perisai taming','taming','^perisai__',9,'Kayu','Perisai bundar berukir, bergaris tengah kira-kira 73 cm.',T,.50,.05)]
banding=dict(
 semua=dict(isi='Prajurit Moro dari Mindanao, Filipina selatan, pada abad ke-19.',kenapa='Susunannya mengikuti satu set di museum Singapura. Tidak ada bukti bahwa satu orang pernah memakai semuanya bersama.',t=9),
 helm=dict(isi='Helm kuningan berjambul dengan pelindung pipi.',kenapa='Bentuk dari Eropa dibuat ulang dengan bahan dan hiasan setempat.',t=7),
 badan=dict(isi='Lempeng tanduk kerbau dan rantai kuningan.',kenapa='Lempeng menahan tebasan, dan rantai di antaranya membuat badan mudah bergerak.',t=5),
 perisai=dict(isi='Taming, perisai kayu bundar yang mengerucut.',kenapa='Permukaan yang miring membelokkan ujung tombak ke samping.',t=9),
 kaki=dict(isi='Celana katun dan kaki telanjang.',kenapa='Mereka sering bertempur di perahu dan di rawa.',t=3),
 senjata=dict(isi='Tombak panjang dan keris besar.',kenapa='Keris Moro dipakai untuk menusuk dan menebas.',t=8))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Rujukan utama: satu set baju tanduk, helm, taming, keris, dan tombak.','Asian Civilisations Museum, 2009-03154','https://www.roots.gov.sg/Collection-Landing/listing/1057706'),
S('Susunan lempeng di depan dan di punggung.','Field Museum, 39960','https://philippines.fieldmuseum.org/heritage/catalogue/1269222'),
S('Ukuran dan bentuk taming.','Asian Civilisations Museum, taming','https://www.roots.gov.sg/collection-landing/listing/1001133'),
S('Helm kuningan: 27 x 25,4 x 38,1 cm, 2,3 kg.','The Metropolitan Museum of Art, 36.25','https://www.metmuseum.org/art/collection/search/27825'),
S('Rantai tanpa paku keling, ukuran baju, keris, dan tombak.','H. W. Krieger, Primitive Weapons and Armor of the Philippine Islands (1926)','https://archive.org/details/bulletinunitedst1371926unit'),
S('Helm kuningan, tombak, perisai, dan keris di Magindano pada 1775; pakaian di Sulu.','T. Forrest, A Voyage to New Guinea and the Moluccas (1779)','https://archive.org/details/voyagetonewguine00forr'),
S('Baju tanduk Moro dan hubungannya dengan zirah Eropa.','Pitt Rivers Museum, Arms and Armour','http://web.prm.ox.ac.uk/weapons/index.php/tour-by-region/asia/asia/arms-and-armour-asia-128/index.html')]
z=dict(id='moro',nama='Prajurit Moro',tahun=1850,tempat='Mindanao, Filipina, abad ke-19',sub='Mindanao, Filipina',
 peta=dict(w='filipina',x='Prajurit Maranao atau Maguindanao dengan baju tanduk kerbau, helm kuningan berjambul, keris besar, dan perisai taming.'),
 lambang='moro maranao maguindanao mindanao sulu lanao filipina philippines tanduk kerbau horn carabao plate mail kuningan brass burgonet morion helm helmet taming shield keris kalis kris tombak spear asia tenggara southeast asia',
 pembuka='Susunan ini mengikuti set zirah Moro abad ke-19 di Asian Civilisations Museum, Singapura. Pakaian di bawahnya adalah tafsiran.',
 bahan=B,urut=['celana','baju','zirah','selempang','keris','ikat','helm','tombak','perisai'],ikut=dict(pelat='zirah'),tunda=['perisai'],
 datang=dict(celana=[0,-.15,.10,1.12],baju=[0,.34,.04,1.08],zirah=[0,.45,.06,1.08],pelat=[0,.45,.06,1.08],selempang=[0,0,.24,1.12],keris=[.05,.24,.12,1],ikat=[0,.22,.02,1.05],helm=[0,.34,.02,1],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(braies=[.98,99],tubuh=[1.98,99]),dekat=[[5.02,7.02]],atas_dekat=.62,ruang=[[0,.45,.16],[6,.55,.50],[7.4,.62,.50]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/moro/armour.json','w'),ensure_ascii=False)
