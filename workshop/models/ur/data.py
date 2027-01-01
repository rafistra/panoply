# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/ur'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Rok wol berlidah',0,'Rok wol sampai lutut dengan kelim runcing.','Prajurit di Standar Ur, panel bergambar dari masa itu, memakai rok dengan kelim seperti ini.','Lilitkan rok',T),
L('Helm tembaga',1,'Helm tembaga bulat yang menutup telinga.','Enam helm seperti ini ditemukan pada prajurit di makam PG 789. Ukuran pastinya tidak pernah diterbitkan.','Pakai helm',T),
L('Kapak tembaga',2,'Kapak tembaga kecil di ikat pinggang.','Kapak banyak ditemukan di pemakaman Ur, tetapi tidak disebut ada pada keenam pengawal ini.','Selipkan kapak',D),
L('Mantel berbintik',3,'Mantel panjang yang dijepit di leher.','Bentuknya dari Standar Ur. Bintiknya bisa berarti keping logam, bisa juga corak kulit macan tutul.','Pakai mantel',D),
L('Tombak',4,'Tombak dengan mata tembaga yang panjang dan sempit.','Para pengawal ditemukan bersama tombaknya. Panjang 165 cm adalah perkiraan.','Pegang tombak',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk membongkar helmnya.'),
dict(nama='Mangkuk tembaga',teks='Satu lembar tembaga yang ditempa, dengan pelindung telinga membulat.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Topi kulit supaya tembaga tidak menekan kepala.',keyakinan=K),
dict(nama='Tali dagu',teks='Standar Ur memperlihatkan tali di bawah dagu.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('helm','Helm tembaga','Tembaga murni lebih lunak daripada perunggu, tetapi masih bisa menahan pukulan.',T,'^kabuto_'),
b('mantel','Mantel kulit','Seorang peneliti menganggapnya pelindung punggung dan bahu bagi prajurit tanpa perisai.',D,'^mantel__kulit'),
b('bintik','Keping tembaga','Tidak ada laporan tentang keping mantel di makam para prajurit, jadi bagian ini tafsiran.',D,'^mantel__tembaga_bintik'),
b('jepit','Jepit leher','Satu jepitan menahan kedua tepi mantel di pangkal leher.',T,'^mantel__tembaga$'),
b('rok','Rok wol','Ujung kelimnya seperti deretan lidah. Warna aslinya tidak diketahui.',T,'^rok__wol_rok'),
b('pita','Ikat pinggang','Gulungan wol tebal yang menahan rok.',D,'^rok__wol_pita'),
b('kapak','Kapak','Salah satu kapak dari Ur panjangnya 11 cm. Gagang kayunya sudah lapuk.',D,'^kapak'),
b('tombak','Tombak','Mata tombak tembaga dari makam Ur ada yang panjangnya 34 cm.',T,'^tombak')]
tur=dict(t=5,henti=[['helm','Siapa yang memakai helm ini?',[0,.08,.12],.4,.08,.55,'Enam prajurit yang berbaring di jalan turun menuju makam seorang raja. Helmnya masih ada di kepala mereka.'],['bintik','Logam atau kulit macan?',[.0,-.55,-.20],2.9,.08,.9,'Para ahli belum sepakat. Kami memilih keping logam di atas kulit, seperti dalam satu kajian tahun 2024.'],['rok','Kenapa kelimnya runcing?',[0,-.95,.16],.2,.05,.7],['tombak','Kenapa matanya begitu sempit?',[-.33,-.10,.20],-.4,.03,.9,'Mata yang sempit lebih mudah menembus. Bentuk ini umum di pemakaman Ur.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='ur_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('rok','pakaian','Rok wol Sumeria','','^rok__',1,'Wol','Rok selutut dengan kelim berlidah runcing.',T,.2,.08),
iv('helm','helm','Helm tembaga Ur','','helm',2,'Tembaga, kulit','Helm bulat dengan pelindung telinga.',T,.6,.08),
iv('kapak','senjata','Kapak Ur','','^kapak__',3,'Tembaga, kayu','Kapak bermata sempit dengan lubang gagang.',D,-.6,.08),
iv('mantel','zirah','Mantel berbintik Ur','','^mantel__',4,'Kulit, tembaga','Mantel kulit dengan keping tembaga bulat.',D,2.7,.08),
iv('tombak','senjata','Tombak Ur','','^tombak__',5,'Tembaga, kayu','Tombak bermata panjang dan sempit.',T,1.2,.02)]
banding=dict(
 semua=dict(isi='Helm tembaga, mantel tebal, dan rok wol.',kenapa='Inilah salah satu helm logam tertua yang ditemukan bersama pemakainya.',t=5),
 helm=dict(isi='Helm tembaga bulat bertelinga.',kenapa='Tembaga bisa ditempa menjadi satu lembar tanpa sambungan.',t=2),
 badan=dict(isi='Mantel kulit dengan keping tembaga.',kenapa='Mantel melindungi bahu dan punggung, tetapi dadanya terbuka.',t=4),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Prajurit bermantel di Standar Ur tidak berperisai.',t=5),
 kaki=dict(isi='Telanjang kaki.',kenapa='Semua prajurit di Standar Ur digambar tanpa alas kaki.',t=1),
 senjata=dict(isi='Tombak tembaga dan kapak kecil.',kenapa='Di Lagash, kota tetangganya, prajurit juga membawa tombak dan kapak.',t=5))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Enam pengawal dengan helm tembaga dan tombak.','Woolley, 1928: laporan penggalian Ur','https://www.penn.museum/sites/journal?p=9049'),
S('Tali dagu, jepitan mantel, rok, dan kaki telanjang di Standar Ur.','Penn Museum: seni Sumeria kuno','https://www.penn.museum/sites/journal/?p=9132'),
S('Mantel kulit berkeping hanya dikenal di Ur.','Arts, 2024: prajurit Zaman Perunggu Awal','https://www.mdpi.com/2076-0752/13/4/132'),
S('Mantel sebagai pelindung prajurit tanpa perisai.','De Backer, 2013: taktik perang Sumeria','https://ddd.uab.cat/pub/historiae/historiae_a2013n10/historiae_a2013n10p51.pdf'),
S('Delapan prajurit bermantel di baris tengah.','Wikipedia: Standar Ur','https://en.wikipedia.org/wiki/Standard_of_Ur'),
S('Tengkorak prajurit bersama helm tembaganya.','Penn Museum: pemindaian tengkorak Ur','https://www.penn.museum/sites/expedition?p=9303')]
z=dict(id='ur',nama='Pengawal kerajaan Ur',tahun=-2550,tempat='Ur, Sumeria (kini Irak), sekitar 2550 SM',sub='Sumeria',
 peta=dict(w='irak',x='Pengawal kerajaan dari kota Ur, dengan helm tembaga, mantel berbintik, dan tombak bermata sempit.'),
 lambang='ur sumer sumeria sumerian mesopotamia irak iraq royal cemetery pemakaman standard of ur standar copper helmet helm tembaga cloak mantel spear tombak axe kapak woolley bronze age zaman perunggu 2550 2600',
 pembuka='Enam prajurit dikubur bersama rajanya, lengkap dengan helm dan tombak. Empat ribu lima ratus tahun kemudian mereka ditemukan lagi.',
 bahan=B,urut=['rok','helm','kapak','mantel','tombak'],ikut=dict(),tunda=[],
 datang=dict(rok=[0,.05,.35,1.05],helm=[0,.35,.05,1.05],kapak=[-.20,.05,.20,1],mantel=[0,.15,-.35,1.05],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(braies=[.98,99]),dekat=[[1.02,2.02]],ruang=[[0,.45,.12],[3.4,.45,.16],[4.4,.60,.40]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/ur/armour.json','w'),ensure_ascii=False)
