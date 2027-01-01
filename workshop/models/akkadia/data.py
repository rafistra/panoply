# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/akkadia'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Rok lilit',0,'Kain yang dililit di pinggang dan terbuka di depan.','Prajurit pada Prasasti Naram-Sin memakai rok atau kain pinggul. Belahannya membuat kaki bebas mendaki.','Lilitkan rok',D),
L('Selempang berumbai',1,'Kain lebar dari bahu kiri ke pinggul kanan.','Selempang ini ada di prasasti kemenangan raja. Bahannya kain, jadi bukan pelindung badan.','Pakai selempang',T),
L('Helm dengan tirai tengkuk',2,'Topi kulit berusuk dengan penutup leher belakang.','Semua prajurit di prasasti memakai helm. Bahannya belum diketahui: bisa kulit, bisa logam.','Pakai helm',D),
L('Busur',3,'Busur sepanjang hampir satu meter dengan ujung melengkung.','Bentuknya digambar di prasasti, tetapi belum pernah ada busur Akkadia yang ditemukan.','Pegang busur',D),
L('Kapak perunggu',4,'Kapak perunggu bermata sempit di tangan kanan.','Mata kapak perunggu dari masa ini ditemukan di Ashur, panjangnya 12,8 cm.','Pegang kapak',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Topi berusuk',teks='Satu relief memperlihatkan helm berusuk atau berisi lapisan tebal.',keyakinan=D),
dict(nama='Pita tepi',teks='Pita kulit yang menguatkan tepi bawah.',keyakinan=K),
dict(nama='Lapisan dalam',teks='Wol tebal untuk meredam pukulan.',keyakinan=K),
dict(nama='Tirai tengkuk dan tali',teks='Kulit lentur yang menutup leher belakang.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('tengkuk','Tirai tengkuk','Saat menunduk atau mendaki, leher belakang mudah terkena serangan dari atas.',D,'^kabuto_tengkuk'),
b('helm','Helm','Belum ada helm Akkadia yang ditemukan. Seorang peneliti menduga kebanyakan terbuat dari kulit.',D,'^kabuto_'),
b('selempang','Selempang','Mungkin tanda prajurit raja. Tidak ada tulisan yang menjelaskan artinya.',T,'^selempang'),
b('rok','Rok lilit','Panjang roknya berbeda-beda di setiap prasasti. Warnanya perkiraan.',D,'^rok'),
b('kapak','Kapak','Mata yang sempit memusatkan tenaga di satu titik kecil.',T,'^kapak'),
b('busur','Busur','Sebagian peneliti menyebutnya busur komposit, sebagian lagi meragukannya.',D,'^busur')]
tur=dict(t=5,henti=[['helm','Kulit atau logam?',[0,.10,.12],.4,.1,.6,'Kita tidak tahu. Helm tembaga sudah ada tiga abad sebelumnya di Ur, tetapi helm Akkadia belum pernah ditemukan.'],['selempang','Apakah kain ini zirah?',[0,-.38,.14],.2,.05,.6,'Bukan. Ini kain berumbai. Kebanyakan prajurit di prasasti bertelanjang dada di baliknya.'],['busur','Kenapa ujungnya melengkung?',[.34,-.50,.26],.9,.05,1.1,'Ujung yang melengkung balik memberi tenaga lebih pada busur yang pendek.'],['kapak','Untuk apa mata sesempit ini?',[-.45,-.25,.30],-.5,.05,.8]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='akkadia_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('rok','pakaian','Rok lilit Akkadia','','^rok__',1,'Wol','Rok selutut berumbai dengan belahan depan.',D,.2,.08),
iv('selempang','pakaian','Selempang Akkadia','','^selempang__',2,'Wol','Kain lebar berumbai dari bahu ke pinggul.',T,.3,.08),
iv('helm','helm','Helm Akkadia','','helm',3,'Kulit, wol','Topi berusuk dengan tirai tengkuk.',D,.8,.08),
iv('busur','senjata','Busur Akkadia','','^busur__',4,'Kayu, urat','Busur pendek berujung melengkung.',D,1.45,.03),
iv('kapak','senjata','Kapak perang Akkadia','','^kapak__',5,'Perunggu, kayu','Kapak bermata sempit dengan lubang gagang.',T,.3,.05)]
banding=dict(
 semua=dict(isi='Helm dan selempang, tanpa zirah badan.',kenapa='Prajurit raja Akkad bergerak ringan, bahkan di lereng gunung.',t=5),
 helm=dict(isi='Topi kulit berusuk dengan tirai tengkuk.',kenapa='Helm ada di semua gambar, tetapi bahannya belum pasti.',t=3),
 badan=dict(isi='Selempang kain di dada.',kenapa='Tidak ada zirah badan yang terbukti dari masa ini.',t=2),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Perisai jarang muncul pada gambar dari masa Akkadia.',t=5),
 kaki=dict(isi='Telanjang kaki.',kenapa='Di prasasti, hanya raja yang bersandal.',t=1),
 senjata=dict(isi='Busur hampir satu meter dan kapak perunggu.',kenapa='Busur menyerang dari jauh, kapak dari dekat.',t=5))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Dua macam prajurit, helm, selempang, kapak, dan busur.','Louvre: Prasasti Naram-Sin','https://collections.louvre.fr/en/ark:/53355/cl010123450'),
S('Bentuk busur, dan kenapa bahannya belum pasti.','Saffa, 2025: busur komposit kuno','https://discovery.ucl.ac.uk/id/eprint/10216659/1/Reassessing%20the%20Evidence%20for%20the%20Composite%20Bow%20in%20Ancient%20Eurasia.pdf'),
S('Perlengkapan yang tidak seragam, helm kulit, dan perisai yang jarang.','Arts, 2024: prajurit Zaman Perunggu Awal','https://www.mdpi.com/2076-0752/13/4/132'),
S('Prasasti dari Girsu dengan gambar pemanah.','Louvre: prasasti Girsu','https://collections.louvre.fr/en/ark:/53355/cl010121767'),
S('Mata kapak perunggu sepanjang 12,8 cm.','ICOM: kapak dari Ashur','https://icom.museum/en/object/bronze-axe-ashur-last-quarter-of-the-3rd-millennium-bc-l-12-8-cm/')]
z=dict(id='akkadia',nama='Prajurit Akkadia',tahun=-2250,tempat='Akkad, Mesopotamia (kini Irak), sekitar 2250 SM',sub='Kekaisaran Akkadia',
 peta=dict(w='irak',x='Prajurit Raja Naram-Sin dari Kekaisaran Akkadia, dengan helm bertirai, selempang berumbai, busur, dan kapak.'),
 lambang='akkad akkadia akkadian agade sargon naram-sin mesopotamia irak iraq victory stele prasasti lullubi helmet helm kulit leather sash selempang bow busur axe kapak bronze age zaman perunggu 2250 2300',
 pembuka='Raja Naram-Sin mengukir kemenangannya di batu setinggi dua meter. Prajurit inilah yang mendaki gunung di belakangnya.',
 bahan=B,urut=['rok','selempang','helm','busur','kapak'],ikut=dict(),tunda=[],
 datang=dict(rok=[0,.05,.35,1.05],selempang=[.05,.20,.25,1.05],helm=[0,.35,.05,1.05],busur=[.30,.05,.20,1],kapak=[-.25,.05,.10,1]),
 sembunyi=dict(braies=[.98,99]),dekat=[[2.02,3.02]],ruang=[[0,.45,.12],[2.4,.45,.16],[3.4,.60,.30],[4.4,.62,.30]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/akkadia/armour.json','w'),ensure_ascii=False)
