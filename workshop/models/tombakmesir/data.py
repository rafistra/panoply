# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/tombakmesir'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Rok linen',0,'Rok linen putih yang sangat pendek, dililit dan terbuka di depan.','Model kayu dari makam Mesehti memakai rok seperti ini, dengan lidah kain di belahannya.','Lilitkan rok',T),
L('Rambut',1,'Rambut hitam tebal yang menutup telinga, tanpa helm.','Tidak jelas apakah ini rambut asli, wig, atau tutup kepala. Tidak ada helm pada model itu.','Rapikan rambut',D),
L('Belati',2,'Belati tembaga bersarung kulit di pinggang.','Satu katalog mencatat belati pada prajurit Mesehti. Bentuknya di sini perkiraan.','Selipkan belati',D),
L('Perisai kulit sapi',3,'Perisai setinggi 110 cm dari kulit sapi pada rangka kayu.','Alasnya lurus dan ujung atasnya runcing. Tiap perisai punya belang yang berbeda.','Angkat perisai',T),
L('Tombak',4,'Tombak setinggi 170 cm dengan mata tembaga berbentuk daun.','Panjangnya kira-kira setinggi orang dan dibawa dengan mata ke atas.','Pegang tombak',T)]
bongkar=[dict(nama='Rambut utuh',teks='Geser untuk melihat bagian rambutnya.'),
dict(nama='Rambut di puncak',teks='Rambut lebat menahan sedikit pukulan, tetapi bukan pelindung sungguhan.',keyakinan=D),
dict(nama='Sisi di atas telinga',teks='Pada model kayu, rambut selalu menutup telinga.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('rambut','Rambut','Prajurit ini tidak memakai helm. Rambut tebal menjadi satu-satunya penutup kepala.',D,'^kabuto_'),
b('rok','Rok linen','Kain pendek memudahkan langkah panjang di barisan.',T,'^rok__linen$'),
b('pita','Pita pinggang','Pita inilah yang menahan seluruh lilitan kain.',T,'^rok__linen_pita'),
b('belati','Belati','Bilah tembaga pendek untuk jarak sangat dekat.',D,'^belati'),
b('muka','Muka perisai','Kulit sapi dipasang dengan bulu di luar, jadi belangnya terlihat.',T,'^perisai__kulit_(sapi|tepi|tali)'),
b('rangka','Rangka dan pegangan','Rangka kayu dengan pegangan di tengah. Letak palangnya perkiraan.',D,'^perisai__(kayu|kulit_dalam)'),
b('tombak','Tombak','Mata tembaganya punya tangkai yang masuk ke kayu lalu diikat kulit.',T,'^tombak')]
tur=dict(t=5,henti=[['rambut','Kenapa ia tidak memakai helm?',[0,.10,.10],.3,.05,.55,'Dari masa ini tidak ada helm prajurit Mesir yang ditemukan. Jenazah prajurit di Deir el-Bahari hanya berambut lebat.'],['muka','Kenapa perisainya belang?',[.40,-.68,.20],1.2,.05,1.25,'Kulit sapi dibiarkan berbulu. Pemahat model Mesehti memberi tiap perisai corak sendiri.'],['rangka','Apa yang ada di balik perisai?',[.30,-.68,.15],-1.7,.08,1.1],['rok','Apakah ia memakai zirah?',[0,-.74,.12],.2,.05,.7,'Tidak. Perisai besar inilah pelindung utamanya.'],['tombak','Seberapa panjang tombaknya?',[-.335,-.20,.17],-.4,.03,1.2]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='tombakmesir_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('rok','pakaian','Rok linen Mesir','shendyt','^rok__',1,'Linen','Rok pendek yang dililit, dengan lidah kain di depan.',T,.2,.08),
iv('rambut','pakaian','Rambut prajurit Mesir','','helm',2,'Rambut','Rambut pendek lebat yang menutup telinga.',D,.5,.08),
iv('belati','senjata','Belati Mesir','','^belati__',3,'Tembaga, kayu, kulit','Belati pendek bersarung kulit.',D,.4,.1),
iv('perisai','senjata','Perisai kulit sapi Mesir','','^perisai__',4,'Kulit sapi, kayu','Perisai tinggi berujung runcing.',T,.4,.05),
iv('tombak','senjata','Tombak Mesir','','^tombak__',5,'Tembaga, kayu, kulit','Tombak tusuk bermata daun.',T,1.2,.02)]
banding=dict(
 semua=dict(isi='Tanpa zirah, hanya perisai besar.',kenapa='Kami tidak menemukan gambar prajurit biasa Mesir berzirah badan dari masa ini.',t=5),
 helm=dict(isi='Tanpa helm, hanya rambut tebal.',kenapa='Tidak ada helm Mesir yang diketahui dari masa ini.',t=2),
 badan=dict(isi='Dada telanjang dan rok linen.',kenapa='Perisai setinggi 110 cm menutup bahu sampai lutut.',t=1),
 perisai=dict(isi='Perisai kulit sapi pada rangka kayu.',kenapa='Kulit dan kayu lebih ringan dan lebih mudah didapat daripada logam.',t=4),
 kaki=dict(isi='Telanjang kaki.',kenapa='Semua prajurit pada model Mesehti tidak bersepatu.',t=1),
 senjata=dict(isi='Tombak tembaga setinggi 170 cm dan belati.',kenapa='Tombak menjangkau dari balik perisai. Belati untuk jarak sangat dekat.',t=5))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Ukuran model, bentuk perisai, tombak, rok, rambut, dan kaki telanjang.','Katalog model makam Mesir, nomor 251','https://mk-tomb-models.net/FILES/251.html'),
S('Sepuluh baris berisi empat orang dengan perisai kulit.','Global Egyptian Museum','https://www.globalegyptianmuseum.org/record.aspx?id=15302'),
S('Warna kulit, rambut, dan corak perisai yang berbeda-beda.','Egypt Museum: model pasukan Mesehti','https://egypt-museum.com/model-of-ancient-egyptian-infantry'),
S('Rangka kayu, kulit sapi, dan pegangan perisai.','Ancient Egypt: model di Museum Kairo','https://www.ancient-egypt.co.uk/cairo%20museum/cm,%20models/pages/egpytian_museum_cairo_5011.htm'),
S('Makam Mesehti dan pasukan kayunya.','Wikipedia: Mesehti','https://en.wikipedia.org/wiki/Mesehti'),
S('Jenazah sekitar enam puluh prajurit di Deir el-Bahari.','Wikipedia: MMA 507','https://en.wikipedia.org/wiki/MMA_507')]
z=dict(id='tombakmesir',nama='Prajurit tombak Mesir',tahun=-2000,tempat='Asyut, Mesir Hulu, sekitar 2000 SM',sub='Mesir kuno',
 peta=dict(w='mesir',x='Prajurit tombak pasukan gubernur Mesehti dari Asyut, dengan perisai kulit sapi dan tombak tembaga.'),
 lambang='mesir egypt egyptian asyut assiut mesehti middle kingdom kerajaan pertengahan spearman tombak spear perisai kulit sapi cowhide shield tembaga copper linen rok kilt 2000',
 pembuka='Seorang gubernur dimakamkan bersama empat puluh prajurit kayu. Berkat ukiran itu kita tahu rupa pasukan tombak Mesir empat ribu tahun lalu.',
 bahan=B,urut=['rok','helm','belati','perisai','tombak'],ikut=dict(),tunda=[],
 datang=dict(rok=[0,.05,.35,1.05],helm=[0,.35,.05,1.05],belati=[.15,.05,.20,1.03],perisai=[.30,.05,.22,1.03],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(braies=[.98,99]),dekat=[[1.02,2.02]],ruang=[[0,.40,.12],[2.4,.45,.20],[3.4,.56,.55],[4.4,.56,.62]],
 rambut=True,langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/tombakmesir/armour.json','w'),ensure_ascii=False)
