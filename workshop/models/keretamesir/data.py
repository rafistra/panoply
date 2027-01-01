# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/keretamesir'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik linen',0,'Tunik linen putih berlengan pendek sebagai lapisan dalam.','Makam Tutankhamun menyimpan belasan tunik linen. Pemakaiannya di bawah zirah adalah tafsiran.','Pakai tunik',D),
L('Sandal',1,'Sandal anyaman dari serat tumbuhan.','Sepasang sandal anyaman ditemukan di kotak yang sama dengan zirahnya.','Ikat sandal',D),
L('Zirah kulit bersisik',2,'Kemeja dari sekitar 1.600 sisik kulit merah dan hijau.','Zirah aslinya punya lebih dari 4.000 sisik kulit mentah. Dua pertiganya merah, sepertiganya hijau.','Pakai zirah',T),
L('Wig pendek',3,'Wig ikal berlapis, tanpa helm.','Tidak ada helm di makam Tutankhamun. Bukti helm pasukan kereta Mesir masih diperdebatkan.','Pakai wig',D),
L('Sabuk dan gelang kulit',4,'Sabuk kulit dan pelindung di pergelangan kiri.','Gelang ini menahan cambukan tali busur. Aslinya terlalu rapuh untuk diukur.','Kenakan sabuk',D),
L('Khopesh',5,'Pedang perunggu melengkung sepanjang 60 cm.','Ukurannya mengikuti khopesh besar Tutankhamun. Mata tajamnya di sisi luar lengkungan.','Pegang khopesh',T),
L('Busur komposit',6,'Busur dari kayu, tanduk, dan urat, sepanjang 131,5 cm.','Ukurannya mengikuti salah satu busur Tutankhamun. Inilah senjata utama di atas kereta.','Pegang busur',T)]
bongkar=[dict(nama='Wig utuh',teks='Geser untuk melihat bagian wignya.'),
dict(nama='Lapisan atas',teks='Baris ikal pendek yang bertumpuk.',keyakinan=D),
dict(nama='Sisi penutup telinga',teks='Wig pendek seperti ini umum pada gambar orang istana.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('wig','Wig','Kami tidak memasang helm karena tidak ada yang ditemukan bersama zirah ini.',D,'^kabuto_'),
b('sisik','Sisik kulit','Kulit mentah setebal 1,3 sampai 2,5 mm. Tiap titik dada tertutup empat lapis sisik.',T,'^zirah__sisik'),
b('kerah','Kerah kulit','Kerah terpisah ini menutup leher dan tenggorokan.',T,'^zirah__kulit_kerah'),
b('alas','Lapisan linen','Di balik sisiknya ada kulit merah tipis dan enam lapis linen halus.',T,'^zirah__kulit_alas'),
b('tepi','Lis kulit','Tepinya berlis merah dan hijau. Zirah dibuka di punggung dan diikat tali.',T,'^zirah__(kulit_merah|pita_hias|tali)'),
b('tunik','Tunik','Linen ringan cocok untuk udara Mesir yang panas.',D,'^tunik(dalam)?__'),
b('sabuk','Sabuk','Sabuk membagi berat zirah ke pinggul. Bentuknya perkiraan.',K,'^sabuk'),
b('gelang','Gelang pemanah','Dipakai di lengan kiri, sisi yang terkena tali busur.',D,'^pelindung'),
b('sandal','Sandal','Dibuat dari serat tumbuhan yang dijahit.',D,'^sandal'),
b('khopesh','Khopesh','Howard Carter menduga pedang ini lebih cocok untuk meremukkan daripada mengiris.',T,'^khopesh'),
b('busur','Busur','Tanpa tali, busur ini melengkung ke dalam di genggamannya.',T,'^busur')]
tur=dict(t=7,henti=[['sisik','Apa bahan zirah ini?',[0,-.38,.14],.2,.05,.55,'Bukan logam, melainkan kulit mentah yang keras seperti tanduk. Warnanya dari pewarna merah dan pasta tembaga hijau.'],['kerah','Kenapa kerahnya setinggi ini?',[0,-.12,.09],.3,.05,.45],['tepi','Bagaimana cara memakainya?',[0,-.45,-.15],3.0,.08,.8],['khopesh','Di mana mata tajamnya?',[-.38,-.45,.30],-.5,.05,.8,'Di sisi luar lengkungan, kebalikan dari sabit.'],['busur','Kenapa busurnya bersudut?',[.32,-.50,.28],.6,.05,1.3]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='keretamesir_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik linen Mesir','','^tunik(dalam)?__',1,'Linen','Tunik putih berlengan pendek.',D,.3,.08),
iv('sandal','pakaian','Sandal Mesir','','^sandal__',2,'Serat tumbuhan','Sandal anyaman dengan tali di sela jari.',D,.5,.25),
iv('zirah','zirah','Zirah kulit bersisik','','^zirah__',3,'Kulit mentah, linen','Kemeja sisik kulit merah dan hijau.',T,.3,.08),
iv('wig','pakaian','Wig pendek Mesir','','helm',4,'Rambut','Wig ikal berlapis yang menutup telinga.',D,.5,.08),
iv('gelang','zirah','Gelang pemanah Mesir','','^pelindung__',5,'Kulit','Pelindung pergelangan dari cambukan tali busur.',D,1.,.1),
iv('khopesh','senjata','Khopesh','khopesh','^khopesh__',6,'Perunggu, kayu','Pedang perunggu melengkung dari satu tuangan.',T,.9,.05),
iv('busur','senjata','Busur komposit Mesir','','^busur__',7,'Kayu, tanduk, urat','Busur bersudut berlapis kulit kayu.',T,1.45,.03)]
banding=dict(
 semua=dict(isi='Zirah kulit dari leher sampai paha.',kenapa='Pemanah di kereta butuh dua tangan untuk busur, jadi zirah menggantikan perisai.',t=7),
 helm=dict(isi='Wig, tanpa helm.',kenapa='Tidak ada helm yang ditemukan bersama zirah Tutankhamun.',t=4),
 badan=dict(isi='Sisik kulit mentah di atas linen berlapis.',kenapa='Lebih ringan daripada perunggu. Dalam uji tahun 2004, lapisan linennya sangat sulit ditembus.',t=3),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Kusir di sebelahnya yang memegang perisai untuk berdua.',t=7),
 kaki=dict(isi='Sandal tanpa pelindung kaki.',kenapa='Dinding kereta menutup kakinya dari depan.',t=2),
 senjata=dict(isi='Busur komposit dan khopesh.',kenapa='Busur dipakai dari jauh. Khopesh untuk turun dari kereta.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Semua ukuran, warna, dan susunan zirah kulit Tutankhamun.','Veldmeijer dkk.: zirah kulit Tutankhamun','https://archleathgrp.org.uk/wp-content/uploads/2022/09/cuirass.pdf'),
S('Zirah ditemukan dalam kotak bersama sandal.','Griffith Institute: kartu Carter 587a','http://www.griffith.ox.ac.uk/gri/carter/587a-c587a-1.html'),
S('Busur sepanjang 131,5 cm.','Griffith Institute: kartu Carter 48g','http://www.griffith.ox.ac.uk/gri/carter/048g-c048g-1.html'),
S('Khopesh sepanjang 59,5 cm.','Griffith Institute: kartu Carter 582a','http://www.griffith.ox.ac.uk/gri/carter/582a-c582a.html'),
S('Awak kereta dan perdebatan soal zirahnya.','Colleen Darnell: kereta perang Mesir','https://www.colleendarnell.com/blog/ancient-egyptian-chariots-an-introduction'),
S('Ukuran busur dan gelang pemanah.','Colleen Darnell: memanah di Mesir kuno','https://www.colleendarnell.com/blog/archeryinancientegypt'),
S('Cara kerja dan bahan busur komposit.','Saffa, 2025: busur komposit kuno','https://discovery.ucl.ac.uk/id/eprint/10216659/1/Reassessing%20the%20Evidence%20for%20the%20Composite%20Bow%20in%20Ancient%20Eurasia.pdf')]
z=dict(id='keretamesir',nama='Pemanah kereta Mesir',tahun=-1325,tempat='Thebes, Mesir, sekitar 1325 SM',sub='Mesir, Kerajaan Baru',
 peta=dict(w='mesir',x='Pemanah kereta perang dari masa Tutankhamun, dengan zirah kulit merah hijau dan busur komposit.'),
 lambang='mesir egypt egyptian tutankhamun carter chariot kereta perang archer pemanah new kingdom kerajaan baru leather scale armour zirah kulit sisik khopesh composite bow busur komposit thebes luxor 1325',
 pembuka='Di makam Tutankhamun, Howard Carter menemukan zirah kulit yang diremas ke dalam kotak. Dari sisa itulah pemanah kereta ini disusun.',
 bahan=B,urut=['tunik','sandal','zirah','helm','sabuk','khopesh','busur'],ikut=dict(tunikdalam='tunik',pelindung='sabuk'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],sandal=[0,-.05,.25,1.05],zirah=[0,.05,.40,1.06],helm=[0,.35,.05,1.05],sabuk=[0,.05,.30,1.05],pelindung=[.20,0,.15,1.05],khopesh=[-.25,.05,.15,1],busur=[.30,.05,.20,1]),
 sembunyi=dict(tubuh=[.98,99],tunikdalam=[2.05,99],braies=[.98,99]),dekat=[[3.02,4.02]],ruang=[[0,.45,.12],[3.4,.45,.15],[4.4,.50,.20],[5.4,.56,.45],[6.4,.60,.60]],
 rambut=True,langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/keretamesir/armour.json','w'),ensure_ascii=False)
