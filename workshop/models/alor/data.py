# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/alor'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='alor_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); H=lambda isi,kenapa,t:dict(isi=isi,kenapa=kenapa,t=t)
langkah=[
L('Cawat bergaris',0,'Kain panjang sempit yang dililit di pinggul. Ujung berumbainya jatuh di depan.','Jenis kainnya terbukti. Warnanya mengikuti cawat Alor yang sedikit lebih muda.','Pakai cawat',D),
L('Sabuk rotan lebar',1,'Rotan anyam selebar 18 cm, dengan jalur merah dan kait kuningan.','Sabuk ini dipakai di bawah zirah. Nanti anak panah diselipkan di dalamnya.','Lingkarkan sabuk',T),
L('Tabung rambut dan bulu',2,'Rambut panjang dimasukkan ke tabung kulit kayu, lalu dihias sisir dan bulu ayam.','Alor tidak mengenal helm untuk set ini. Belakang kepala nanti ditutup pelat punggung zirah.','Rapikan rambut',T),
L('Anak panah di sabuk',3,'Belasan anak panah diselipkan di sabuk, menyebar seperti kipas di depan dada.','Di foto, zirah dipakai di luar anak panah. Pemanah tinggal menariknya dari atas.','Selipkan panah',T),
L('Zirah kulit bertaring',4,'Pelat kulit di punggung dan sisi, ditambah bilah dada berhias taring babi.','Pelat punggungnya naik sampai setinggi kepala, jadi tengkuk ikut terlindung. Kedua lengan tetap bebas.','Kenakan zirah',T),
L('Busur panah',5,'Busur kayu sederhana berikat logam, kira-kira 140 cm.','Catatan tahun 1914 menyebut busur sebagai senjata utama di Alor. Panahnya tidak beracun.','Pegang busurnya',T),
L('Perisai tangan sempit',6,'Lembaran kulit panjang, hanya selebar 19 cm, diselipkan di lengan kiri.','Karena sempit dan ringan, tangan yang sama masih bisa dipakai saat memanah.','Selipkan perisai',T)]
bagian=[
b('bulu','Bulu ayam','Bulu hitam dan putih dari ayam jago. Jumlah dan susunannya tafsiran.',D,'^bulu'),
b('sisir','Sisir bambu','Sisir bergigi panjang dengan jumbai rambut kambing putih.',T,'^sisir'),
b('tabung','Tabung rambut','Rambut dikumpulkan di belakang puncak kepala dan dililit rotan merah. Ukuran lingkarnya perkiraan.',T,'^(tabung|rambut)'),
b('pita','Pita manik','Pita anyaman manik di dahi. Bendanya asli Alor, tetapi dipakai bersama zirah adalah tafsiran kami.',D,'^pita'),
b('taring','Taring babi','Lima pasang taring melengkung di kiri dan kanan jalur merah. Sering disangka kerang.',T,'^dada__taring'),
b('kerangbawah','Tiga kerang besar','Tergantung di ujung bawah bilah dada.',T,'^dada__kerang'),
b('dada','Bilah dada','Bilah sempit ini menutup celah depan di antara dua pelat sisi.',T,'^dada'),
b('kerah','Kerah kerang','Setengah lingkaran di depan leher. Tali berhias kerang kecil menahan bilah dada.',T,'^kerah'),
b('jahitan','Jahitan rotan','Jahitan menyilang yang rapat menyatukan pelat punggung dan pelat sisi.',T,'^zirah__(jahitan|tali)'),
b('zirah','Pelat kulit','Kulit tebal dan kaku. Jenis binatangnya berbeda menurut tiap catatan, jadi kami tidak menyebutnya pasti.',T,'^zirah'),
b('panah','Anak panah berkait','Batangnya gelagah, ujungnya kayu berkait. Panjangnya kira-kira 80 cm.',T,'^panah'),
b('sabuk','Sabuk rotan','Benda pembandingnya berukuran 112 kali 18 cm.',T,'^sabuk'),
b('cawat','Cawat','Cawat pembandingnya sepanjang 226 cm.',D,'^cawat'),
b('busur','Busur','Ujungnya dililit, dengan cincin logam di batangnya.',T,'^tombak'),
b('perisai','Perisai tangan','Hampir datar, dengan tali di tengah sisi belakang.',T,'^perisai')]
tur=dict(t=6,henti=[['taring','Apa hiasan putih di dadanya?',[0,-.36,.17],.3,.05,.55,'Itu taring babi, bukan kerang. Tiga kerang besar ada di ujung bawah bilah dada.'],['zirah','Kenapa punggungnya setinggi kepala?',[0,.0,-.12],2.6,.10,.75,'Bagian ini menutup tengkuk dan belakang kepala. Pemakainya tidak memerlukan helm.'],['panah','Di mana anak panahnya?',[0,-.42,.16],.5,.15,.60,'Terselip di sabuk rotan, di balik zirah. Seorang saksi pada tahun 1888 menulis jumlahnya bisa sampai 20.'],['jahitan','Bagaimana pelatnya disatukan?',[.17,-.45,-.05],1.9,.04,.55]])
inventaris=[
iv('cawat','pakaian','Cawat bergaris Alor','','^cawat__',1,'Katun','Kain sempit berumbai yang dililit di pinggul.',D,.30,.05),
iv('sabuk','pakaian','Sabuk rotan Alor','','^sabuk__',2,'Rotan, kuningan','Sabuk lebar yang juga menjadi tempat anak panah.',T,.35,.15),
iv('rambut','pakaian','Tabung rambut Alor','','^(tabung|sisir|pita|bulu)__',3,'Kulit kayu, rotan, bulu','Tabung penahan rambut dengan sisir bambu dan bulu ayam.',T,.75,.10),
iv('panah','senjata','Anak panah Alor','','^panah__',4,'Gelagah, kayu','Panah berkait sepanjang kira-kira 80 cm.',T,.3,.08),
iv('zirah','zirah','Zirah kulit Alor','','^(zirah|kerah|dada)__',5,'Kulit, rotan, taring','Pelat punggung tinggi, dua pelat sisi, kerah, dan bilah dada.',T,.45,.08),
iv('busur','senjata','Busur Alor','','^tombak__',6,'Kayu, logam','Busur sederhana dengan lengkung ringan.',T,.3,.05),
iv('perisai','senjata','Perisai tangan Alor','','^perisai__',7,'Kulit binatang','Lembaran kulit 93 kali 19 cm yang diselipkan di lengan.',T,.55,.05)]
banding=dict(
 semua=H('Prajurit terkemuka dari Teluk Kabola, Alor, sekitar 1890.','Foto, benda museum, dan tulisan seorang saksi mata saling cocok.',7),
 helm=H('Tidak ada helm. Rambutnya disimpan dalam tabung.','Pelat punggung zirah menutup belakang kepala.',5),
 badan=H('Pelat kulit di punggung dan sisi, dengan bilah di dada.','Kulit tebal membantu menahan panah perang yang ringan.',5),
 perisai=H('Perisai kulit selebar 19 cm.','Sempit supaya tangan kiri tetap bisa memegang busur.',7),
 kaki=H('Cawat dan kaki telanjang.','Kaki bebas untuk berjalan di pegunungan Alor.',1),
 senjata=H('Busur dan belasan anak panah.','Busur adalah senjata utama di Alor waktu itu.',6))
W='https://collectie.wereldmuseum.nl/en/records/'
sumber=[
S('Pria berzirah yang dilihat langsung pada tahun 1888: zirah, sabuk, panah, tabung rambut, dan perisai.','J.A. Jacobsen, Reise in die Inselwelt des Banda-Meeres, 1896','https://archive.org/details/jacobsenreiseind00jaco'),
S('Zirah menahan panah perang, busur sebagai senjata utama, dan panah tidak beracun.','De eilanden Alor en Pantar, 1914','https://archive.org/details/deeilandenalorenpantarresidentietimorenonderhoorighedenimages'),
S('Bentuk zirah dari depan, dengan taring dan kerang.','Wereldmuseum TM-A-2135',W+'obj_187410'),
S('Bentuk zirah dari belakang.','Wereldmuseum TM-893-87',W+'obj_182828'),
S('Zirah dengan catatan bagian paling rinci, 86 kali 56 cm.','Wereldmuseum RV-798-10',W+'obj_671926'),
S('Sabuk rotan 112 kali 18 cm.','Wereldmuseum RV-1647-1065',W+'obj_715198'),
S('Perisai kulit 93,5 kali 19,3 cm.','Wereldmuseum TM-1299-5',W+'obj_50300'),
S('Busur sepanjang 140,5 cm.','Wereldmuseum TM-1299-8',W+'obj_50303'),
S('Foto cara memakai zirah dan panah.','KITLV 90852, Leiden University Libraries','https://hdl.handle.net/1887.1/item:811024')]
z=dict(id='alor',nama='Prajurit Alor',tahun=1890,tempat='Teluk Kabola, Alor, sekitar 1890',sub='Teluk Kabola, Alor',
 peta=dict(w='nusantara',x='Pemanah terkemuka dari pegunungan Alor dengan zirah kulit yang naik sampai setinggi kepala.'),
 lambang='alor kabola nusa tenggara timur ntt kulit hide leather taring tusk busur bow panah arrow pemanah archer rotan rattan sabuk belt perisai shield asia tenggara southeast asia indonesia',
 pembuka='Menurut seorang saksi pada tahun 1888, hanya prajurit terkemuka yang memakai zirah ini. Foto pembandingnya dibuat sekitar 1890 sampai 1910, di masa penjajahan Belanda.',
 bahan=B,urut=['cawat','sabuk','tabung','panah','zirah','tombak','perisai'],ikut=dict(rambut='cawat',sisir='tabung',pita='tabung',bulu='tabung',kerah='zirah',dada='zirah'),tunda=['perisai'],
 datang=dict(cawat=[0,-.12,.10,1.12],rambut=[0,.02,0,1.02],sabuk=[0,0,.24,1.12],tabung=[0,.24,0,1.02],sisir=[0,.24,0,1.02],pita=[0,.24,0,1.02],bulu=[0,.24,0,1.02],panah=[0,.30,.05,1],zirah=[0,.05,-.30,1.06],kerah=[0,.10,.22,1.04],dada=[0,.05,.30,1],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(braies=[.98,99],tubuh=[1.98,99]),dekat=[[2.02,3.02]],ruang=[[0,.45,.16],[5.4,.58,.42]],
 langkah=langkah,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/alor/armour.json','w'),ensure_ascii=False)
