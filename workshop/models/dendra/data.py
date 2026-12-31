# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/dendra'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik dan sepatu',0,'Tunik linen pendek, balutan linen di betis, dan sepatu kulit sederhana.','Tidak ada kain yang tersisa di makamnya. Pakaian ini perkiraan kami.','Pakai tunik',K),
L('Pelindung betis',1,'Lembar perunggu melengkung yang menutup tulang kering. Lututnya tetap terbuka.','Rencana penggalian mencatat dua pelindung betis. Sumber lain hanya menyebut satu.','Pasang pelindung betis',D),
L('Pelat dada dan punggung',2,'Dua lembar perunggu setebal 1 sampai 1,5 mm. Engselnya di kiri, talinya di kanan.','Lubang kecil di tepinya dipakai untuk menjahit lapisan dalam.','Tutup pelat badan',T),
L('Pelat rok',3,'Tiga pelat melengkung di depan dan tiga di belakang. Sisinya dibiarkan terbuka.','Tiap pelat bawah berada di luar pelat di atasnya, jadi semuanya bisa bergeser saat membungkuk.','Gantung pelat rok',T),
L('Pelindung bahu',4,'Dua tutup bahu besar dengan sayap di dada dan punggung, serta pelat kecil untuk dada dan lengan.','Celah ketiak tertutup dari depan dan belakang tanpa mengunci lengan.','Pasang pelindung bahu',T),
L('Kerah tinggi',5,'Cincin perunggu lebar yang duduk di atas bahu. Tepinya setinggi mulut.','Kalau kepala menunduk, hanya mata yang masih terlihat.','Pasang kerah',T),
L('Pelindung lengan',6,'Satu lembar perunggu yang diikat di lengan bawah.','Hanya satu yang ditemukan. Kami memasangnya di lengan kanan, lengan yang memegang pedang.','Ikat pelindung lengan',D),
L('Helm taring babi hutan',7,'Topi kulit yang dilapisi keping taring babi hutan, dengan pelindung pipi dari perunggu.','Di makam hanya ada keping taring yang lepas dan pelindung pipinya. Bentuk topinya ditafsirkan.','Pakai helm',D),
L('Pedang',8,'Pedang tusuk dari perunggu dengan pelindung tangan berbentuk salib.','Dua pedang dari makam ini pernah dijarah. Sekarang keduanya ada di Kopenhagen.','Pegang pedang',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Pelindung pipi',teks='Dua pelat perunggu dengan lubang di tepinya. Di lubang itu masih ada bekas tali kulit.',keyakinan=T),
dict(nama='Kenop',teks='Hiasan kecil di puncak. Gambar kuno memperlihatkan kenop dan jambul, tetapi di makam ini tidak ada.',keyakinan=K),
dict(nama='Keping taring',teks='Taring babi hutan dibelah menjadi keping tipis, lalu dijahit lewat lubang di ujungnya. Arah lengkungnya bergantian.',keyakinan=D),
dict(nama='Tali pemisah',teks='Tali kulit yang membatasi tiap baris taring.',keyakinan=D),
dict(nama='Topi kulit',teks='Kerucut kulit tempat taringnya dijahit.',keyakinan=D),
dict(nama='Lapisan dalam',teks='Wol tebal yang membuat helm pas di kepala. Homer juga menyebut lapisan seperti ini.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('pipi','Pelindung pipi','Ditemukan di dalam baskom perunggu di makam. Bentuk aslinya meruncing ke arah rahang.',T,'^kabuto_pipi'),
b('kenop','Kenop','Kenop ini perkiraan kami, meniru gambar helm dari zaman yang sama.',K,'^kabuto_kenop'),
b('taring','Keping taring','Satu helm memerlukan puluhan keping taring. Keping di makam ini ditemukan lepas di tiga tempat.',D,'^kabuto_taring'),
b('topi','Topi berlapis','Kulit dan wolnya tidak tersisa. Kami mengikuti helm yang digambarkan Homer.',D,'^kabuto_(topi|tali|dalam)'),
b('kerah','Kerah tinggi','Ujung depannya turun membentuk sudut tumpul. Tepi atasnya melebar supaya leher bisa bergerak.',T,'^leher'),
b('cincin','Cincin bahu','Cincin selebar 12 mm di bahu kanan. Mungkin dipakai untuk tali pedang atau tali perisai.',D,'^bahu__perunggu_tua'),
b('bahu','Pelindung bahu','Tepi belakangnya digulung, tepi depannya polos. Ujung sayapnya runcing di dada dan punggung.',T,'^bahu'),
b('dadakecil','Pelat dada kecil','Pelat segitiga sempit di balik sayap depan. Pelat ini menutup celah antara dada dan ketiak.',T,'^dadakecil'),
b('lenganatas','Pelat lengan atas','Satu pelat melengkung menggantung di bawah tiap pelindung bahu.',T,'^lenganatas'),
b('lengan','Pelindung lengan','Bentuknya seperti belahan tabung. Kemungkinan pasangannya hilang.',D,'^lengan__'),
b('engsel','Engsel dan tali samping','Pelat depan dan belakang bertemu di sisi badan. Sisi kiri memakai engsel, sisi kanan diikat.',D,'^badan__(perunggu_tua|tali_kulit)'),
b('badan','Pelat badan','Bentuknya hampir seperti tabung, tanpa hiasan. Lubang lengan kanan dibuat lebih besar daripada yang kiri.',T,'^badan'),
b('rok','Pelat rok','Pelatnya digantung dengan tali kulit. Pakar masih berbeda pendapat tentang lapisan di baliknya.',T,'^rok'),
b('gagang','Gagang pedang','Kepingnya dari gading dan pakunya berkepala emas. Bagian ini perkiraan kami.',K,'^pedang__(gading|emas)'),
b('pedang','Pedang perunggu','Tulang tebal di tengah bilah membuatnya kaku. Pedang seperti ini cocok untuk menusuk.',D,'^pedang'),
b('betis','Pelindung betis','Lembar sederhana yang diikat di belakang betis. Di baliknya perlu ada kain atau kulit tebal.',D,'^betis'),
b('balut','Balutan betis','Balutan putih seperti ini tampak pada lukisan dinding dari masa yang lebih muda.',D,'^balut'),
b('sepatu','Sepatu kulit','Alas kaki pemiliknya tidak diketahui. Bisa jadi ia bertelanjang kaki.',K,'^sepatu'),
b('tunik','Tunik linen','Hampir seluruhnya tertutup pelat. Bahan dan pinggiran merahnya perkiraan.',K,'^tunik')]
tur=dict(t=9,henti=[['rok','Apakah ia masih bisa berjalan?',[.0,-.80,.15],.35,.08,.70,'Bisa. Sisi roknya terbuka, dan pelatnya bergeser ke atas saat pemakainya membungkuk. Dengan tiruannya, marinir Yunani menjalani simulasi pertempuran sebelas jam.'],['bahu','Kenapa bahunya sebesar ini?',[.17,-.26,.10],.70,.15,.50],['kerah','Bagaimana ia menoleh?',[0,-.15,.13],.25,.10,.45],['taring','Helmnya terbuat dari apa?',[0,.12,.09],.40,.15,.42],['pedang','Untuk apa pedang ini?',[-.50,-.25,.35],-.45,.05,.70]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='dendra_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik linen dan sepatu','','^(tunik|balut|sepatu)__',1,'Linen, kulit','Tunik pendek, balutan betis, dan sepatu kulit. Semuanya perkiraan.',K,.35,.05),
iv('betis','zirah','Pelindung betis Dendra','','^betis__',2,'Perunggu, kulit','Dua lembar perunggu yang diikat di depan tulang kering.',D,.45,.05),
iv('badan','zirah','Pelat badan Dendra','','^badan__',3,'Perunggu, kulit','Pelat depan dan belakang setebal 1 sampai 1,5 mm dengan engsel di sisi kiri.',T,.45,.10),
iv('rok','zirah','Pelat rok Dendra','','^rok__',4,'Perunggu, kulit','Tiga pasang pelat melengkung yang digantung bertingkat dari pinggang ke paha.',T,.45,.08),
iv('bahu','zirah','Pelindung bahu Dendra','','^(bahu|dadakecil|lenganatas)__',5,'Perunggu, kulit','Dua tutup bahu bersayap dengan pelat dada kecil dan pelat lengan atas.',T,.45,.12),
iv('kerah','zirah','Kerah tinggi Dendra','','^leher__',6,'Perunggu','Cincin leher lebar yang tepinya setinggi mulut.',T,.45,.15),
iv('lengan','zirah','Pelindung lengan Dendra','','^lengan__',7,'Perunggu, kulit','Satu pelat untuk lengan bawah, diikat dengan tali kulit.',D,-.7,.05),
iv('helm','helm','Helm taring babi hutan','','helm',8,'Taring babi hutan, kulit, wol, perunggu','Topi kulit dengan tiga baris keping taring dan dua pelindung pipi.',D,.55,.08),
iv('pedang','senjata','Pedang salib','','^pedang__',9,'Perunggu, gading, emas','Pedang tusuk Yunani kuno dengan pelindung tangan berbentuk salib.',D,.2,.05)]
banding=dict(
 semua=dict(isi='Bangsawan Mikene di Dendra, Yunani, kira-kira tahun 1450 SM.',kenapa='Pelat perunggu menutup badan dari mulut sampai paha. Karena itu perisai mungkin tidak diperlukan.',t=9),
 helm=dict(isi='Topi kulit berlapis taring babi hutan.',kenapa='Taring itu keras dan ringan. Kerah tinggi menutup leher dan dagu yang tidak dijangkau helm.',t=8),
 badan=dict(isi='Lima belas pelat perunggu yang diikat dengan tali kulit.',kenapa='Pelat yang bertingkat bisa bergeser. Beratnya kira-kira 15 sampai 18 kg.',t=7),
 perisai=dict(isi='Tidak ada perisai di makamnya.',kenapa='Kedua tangan jadi bebas untuk pedang atau tombak panjang.',t=9),
 kaki=dict(isi='Pelindung betis perunggu di atas balutan linen.',kenapa='Hanya tulang kering yang ditutup, jadi lutut dan betis tetap mudah bergerak.',t=2),
 senjata=dict(isi='Pedang tusuk dari perunggu.',kenapa='Bilah perunggu yang panjang lebih kuat untuk menusuk daripada untuk menebas.',t=9))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Lima belas pelat, isi makam, pelindung bahu yang dulu dikira helm, dan perdebatan tentang kegunaan zirahnya.','Ancient World Magazine: Encased in bronze','https://www.ancientworldmagazine.com/articles/encased-bronze-panoply-mycenaean-tomb-dendra/'),
S('Uji tiruan zirah oleh tiga belas marinir Yunani selama sebelas jam, berat zirah, dan ukuran pedang.','PLOS ONE: Flouris dkk. (2024)','https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0301494'),
S('Tebal pelat, gerak pelat rok, tepi yang digulung, dan percobaan memakai tiruannya.','Barry Molloy: Talanta 44 (2012)','https://www.talanta.nl/wp-content/uploads/2015/02/TAL-44-NAHG-H14.pdf'),
S('Lubang jahitan, cincin 12 mm, dan bekas tali di pelindung pipi.','Andrea Salimbeti: The Greek Age of Bronze','http://www.salimbeti.com/micenei/armour1.htm'),
S('Engsel di sisi kiri, lubang tali, dan jumlah pelatnya.','Wikipedia: Dendra panoply','https://en.wikipedia.org/wiki/Dendra_panoply'),
S('Denah makam dengan daftar temuan: dua pelindung betis, satu pelindung lengan, dan keping taring.','Wikimedia Commons: Diagram of the Cuirass Tomb','https://commons.wikimedia.org/wiki/File:Diagram_of_the_Cuirass_Tomb.png'),
S('Bentuk pelat, urutan tumpangannya, dan perbandingan ukurannya pada foto museum.','Wikimedia Commons: Dendra panoply','https://commons.wikimedia.org/wiki/Category:Dendra_panoply'),
S('Ukuran keping taring dan jumlah barisnya.','Wikipedia: Boar’s tusk helmet','https://en.wikipedia.org/wiki/Boar%27s_tusk_helmet'),
S('Helm taring yang berpindah tangan dalam Iliad, buku 10.','Perseus: Homer, Iliad 10','https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0134%3Abook%3D10%3Acard%3D254'),
S('Pakaian dan balutan betis pada lukisan dinding Mikene.','Ancient World Magazine: Mycenaean warfare','https://www.ancientworldmagazine.com/articles/mycenaean-warfare/'),
S('Penggalian makam di Dendra dan jejak penjarahannya.','Swedish Institute at Athens: Dendra','https://www.sia.gr/en/articles.php?tid=330')]
z=dict(id='dendra',nama='Zirah Dendra',tahun=-1450,tempat='Dendra, Yunani, sekitar 1450 SM',sub='Eropa',
 peta=dict(w='eropa',x='Bangsawan Mikene dari Dendra dengan zirah pelat perunggu, kerah setinggi mulut, helm taring babi hutan, dan pedang perunggu.'),
 lambang='dendra mikene mycenae mycenaean yunani greece greek zaman perunggu bronze age zirah pelat plate armour cuirass panoply helm taring babi hutan boar tusk helmet kerah collar pelindung betis greaves pedang salib cruciform sword argolis homer iliad',
 pembuka='Zirah ini ditemukan di sebuah makam di Dendra, Yunani, pada tahun 1960. Umurnya kira-kira 3.400 tahun.',
 bahan=B,urut=['tunik','betis','badan','rok','bahu','leher','lengan','helm','pedang'],ikut=dict(balut='tunik',sepatu='tunik',dadakecil='bahu',lenganatas='bahu'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],balut=[0,-.05,.2,1.05],sepatu=[0,-.05,.25,1.05],betis=[0,0,.30,1.05],badan=[0,0,.42,1.08],rok=[0,-.05,.40,1.08],bahu=[0,.40,.05,1.08],dadakecil=[0,.30,.15,1.05],lenganatas=[0,.35,.05,1.05],leher=[0,.42,.05,1.05],lengan=[-.28,0,.12,1],helm=[0,.46,.05,1.05],pedang=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[1.05,99],braies=[.98,99]),dekat=[[7.02,8.02]],ruang=[[0,.45,.16],[8.4,.60,.45]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/dendra/armour.json','w'),ensure_ascii=False)
