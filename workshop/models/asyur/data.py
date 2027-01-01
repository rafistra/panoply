# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/asyur'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Tunik wol',0,'Tunik selutut berlengan pendek dengan kelim berumbai.','Merah, biru, dan putih adalah warna pakaian tentara di lukisan dinding Til Barsip.','Pakai tunik',D),
L('Bot bertali',1,'Bot kulit bertali depan di atas kaus kaki.','Di relief istana, prajurit berzirah ini hampir selalu bersepatu bot. Banyak prajurit lain bertelanjang kaki.','Ikat sepatu bot',T),
L('Zirah lempeng besi',2,'Baju pendek dari ratusan lempeng besi berujung bulat.','Lempeng asli dari Nimrud panjangnya 5 sampai 7,6 cm. Jahitannya menyilang di tengah.','Pakai zirah',T),
L('Sabuk dan pedang',3,'Sabuk kulit berpaku perunggu dengan pedang lurus di kiri.','Pedang Asyur yang tersisa hanya pecahan, jadi panjang dan sarungnya perkiraan.','Kenakan sabuk',D),
L('Helm runcing',4,'Helm besi setinggi 30 cm dengan garis perunggu.','Bentuk dan ukurannya mengikuti helm besi dari Nimrud yang dirangkai lagi dari pecahan.','Pakai helm',T),
L('Perisai bundar',5,'Perisai perunggu bergaris tengah 78 cm.','Di dalamnya hanya ada satu pegangan di tengah. Barisan prajurit ini merapatkan perisai mereka.','Angkat perisai',T),
L('Tombak',6,'Tombak tusuk bermata besi, senjata utamanya.','Mata tombak besinya ditemukan di Asyur. Panjang gagangnya kami kira dari relief.','Pegang tombak',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini.'),
dict(nama='Tali dagu',teks='Tali kulit di bawah dagu.',keyakinan=K),
dict(nama='Pelindung telinga',teks='Keping besi kecil di kedua sisi, terlihat pada relief.',keyakinan=D),
dict(nama='Garis perunggu',teks='Lembar tipis yang ditatah ke dalam besi.',keyakinan=T),
dict(nama='Mangkuk runcing',teks='Ditempa dari satu lembar besi.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Kulit dan kain supaya helm tidak menekan kepala.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('mangkuk','Helm runcing','Bentuk kerucut membuat pukulan dari atas tergelincir.',T,'^kabuto_(mangkuk|dalam)'),
b('garis','Garis perunggu','Helm untuk orang berpangkat tinggi dihiasi gambar raja dan putra mahkota.',T,'^kabuto_hiasan'),
b('telinga','Pelindung telinga','Belum ada yang ditemukan dari besi. Kami mengikuti relief.',D,'^kabuto_(telinga|tali)'),
b('badan','Zirah lempeng','Panjangnya hanya sampai pinggang. Jubah zirah yang panjang sudah ditinggalkan pada abad ke-8 SM.',T,'^zirah__sisik'),
b('lengan','Lengan zirah','Lengan pendek menutup bahu dan membiarkan siku bebas.',T,'^bahu'),
b('tepi','Kelim kulit','Tepi, lapisan, dan kancing zirah Asyur tidak diketahui. Kelim ini perkiraan kami.',K,'^zirah__kulit'),
b('tunik','Tunik','Kelim berumbai sering tampak pada pakaian di relief istana.',D,'^tunik(dalam)?__'),
b('sabuk','Sabuk','Sabuk ikut menahan berat zirah di pinggul.',D,'^sabuk'),
b('pedang','Pedang','Pedang besi lurus untuk jarak dekat.',D,'^pedang'),
b('bot','Sepatu bot','Kulit tebal dengan tali bersilang di depan.',T,'^bot'),
b('kaus','Kaus kaki','Relief memperlihatkan semacam kaus kaki bermotif jala di dalam bot.',D,'^kaus'),
b('perisai','Perisai','Perunggu dengan rusuk melingkar. Enam paku menahan pegangan besinya.',T,'^perisai'),
b('tombak','Tombak','Dipakai menusuk dari balik barisan perisai.',T,'^tombak')]
tur=dict(t=7,henti=[['mangkuk','Kenapa helmnya runcing?',[0,.20,.10],.3,.05,.60,'Sisi yang miring membelokkan pukulan dari atas dan anak panah yang jatuh dari tembok kota.'],['badan','Bagaimana lempengnya disatukan?',[0,-.36,.13],.2,.05,.50],['perisai','Seberapa besar perisainya?',[.34,-.58,.34],.9,.05,1.0,'Garis tengahnya 78 cm, mengikuti perisai perunggu dari Nimrud yang kini di British Museum.'],['bot','Apakah semua prajurit Asyur bersepatu?',[.10,-1.40,.08],.5,.05,.70,'Tidak. Di relief Lachish para pemanah berzirah bahkan bertelanjang kaki.'],['tombak','Siapa yang ia lindungi?',[-.34,.10,.18],-.4,.03,1.0]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='asyur_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('tunik','pakaian','Tunik Asyur','','^tunik(dalam)?__',1,'Wol','Tunik selutut berlengan pendek dengan rumbai biru.',D,.4,.08),
iv('bot','pakaian','Sepatu bot Asyur','','^(bot|kaus)__',2,'Kulit, wol, perunggu','Bot bertali depan dengan kaus kaki di dalamnya.',T,.5,.1),
iv('zirah','zirah','Zirah lempeng Asyur','','^(zirah|bahu)__',3,'Besi, kulit','Baju sepinggang dari lempeng besi berujung bulat.',T,.3,.08),
iv('pedang','senjata','Pedang Asyur','','^(pedang|sabuk)__',4,'Besi, perunggu, gading','Pedang lurus bersarung kulit pada sabuk berpaku.',D,1.2,.1),
iv('helm','helm','Helm runcing Asyur','','helm',5,'Besi, perunggu','Helm besi satu lembar dengan garis perunggu.',T,.45,.06),
iv('perisai','senjata','Perisai bundar Asyur','','^perisai__',6,'Perunggu, besi','Perisai perunggu dengan rusuk melingkar.',T,.35,.05),
iv('tombak','senjata','Tombak Asyur','','^tombak__',7,'Besi, kayu, perunggu','Tombak tusuk bermata daun.',T,1.2,.02)]
banding=dict(
 semua=dict(isi='Zirah besi, helm runcing, dan perisai besar.',kenapa='Ia berdiri dalam barisan rapat di dekat raja, jadi perlindungannya lengkap.',t=7),
 helm=dict(isi='Helm besi runcing satu lembar.',kenapa='Besi makin banyak dipakai pada masa ini, di samping perunggu.',t=5),
 badan=dict(isi='Lempeng besi yang dijahit sampai pinggang.',kenapa='Lebih pendek dan ringan daripada jubah zirah abad ke-9 SM.',t=3),
 perisai=dict(isi='Perisai perunggu bundar 78 cm.',kenapa='Cukup lebar untuk menutup badan dan dirapatkan dengan kawan di sebelah.',t=6),
 kaki=dict(isi='Bot kulit dengan kaus kaki.',kenapa='Tentara ini berjalan ratusan kilometer, dari Mesopotamia sampai Yehuda.',t=2),
 senjata=dict(isi='Tombak tusuk dan pedang lurus.',kenapa='Tombak menjangkau dari balik perisai. Pedang untuk saat barisan pecah.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Susunan perlengkapan prajurit tombak berzirah pada masa Sanherib.','Dezső, 2012: The Assyrian Army','https://www.eltereader.hu/media/2014/02/Assyrian_Army_I_1.pdf'),
S('Daftar jenis prajurit di relief Lachish dan jumlahnya.','Dezső, 2006: rekonstruksi tentara Asyur','https://real.mtak.hu/63239/1/aarch.57.2006.1-3.8.pdf'),
S('Helm besi setinggi 30,8 cm dengan tatahan perunggu.','Dezső dan Curtis, 1991: helm besi dari Nimrud','https://www.cambridge.org/core/product/5E02F90427EA690DECC177ABA90D937F'),
S('Lempeng zirah besi berujung bulat yang ditemukan di Nimrud.','Layard, 1849','http://www.swartzentrover.com/cotor/E-Books/christ/Layard/Volume%201/Niveveh01_10.htm'),
S('Potongan zirah Asyur dan jahitan silang di tengah lempeng.','Manning: zirah lempeng dari Yanghai','https://www.bookandsword.com/2021/12/11/the-scale-armour-from-yanghai/'),
S('Perisai bundar dengan pegangan di tengah dan bot bertali.','Odyssey Adventures: relief Lachish','https://odysseyadventures.ca/articles/lachish_slides/lachish_Relief01.html'),
S('Warna merah, biru, dan putih pada pakaian tentara.','Lukisan dinding Til Barsip','https://ancmed.ulb.be/details.php?row=27'),
S('Sisa warna biru pada senjata dan hitam pada rambut di relief.','Cambridge: pigmen pada relief Asyur','https://www.cambridge.org/core/product/F40066D8D24679659207F14652318ADE/core-reader')]
z=dict(id='asyur',nama='Prajurit Asyur',tahun=-701,tempat='Niniwe, Asyur (kini Irak), sekitar 701 SM',sub='Asyur',
 peta=dict(w='irak',x='Prajurit tombak berzirah dari tentara Raja Sanherib, dengan helm besi runcing dan perisai perunggu bundar.'),
 lambang='asyur assyria assyrian neo-assyrian sanherib sennacherib niniwe nineveh nimrud lachish lakhis relief helm runcing pointed helmet scale armour lamellar sisik lempeng besi iron bronze perunggu shield perisai spear tombak mesopotamia irak iraq 701',
 pembuka='Di relief istana Niniwe ia berbaris rapat di dekat raja. Besi membungkus kepala dan badannya, dan perisai perunggunya menutup sisanya.',
 bahan=B,urut=['tunik','bot','zirah','sabuk','helm','perisai','tombak'],ikut=dict(tunikdalam='tunik',kaus='bot',bahu='zirah',pedang='sabuk'),tunda=[],
 datang=dict(tunik=[0,.45,.05,1.1],tunikdalam=[0,.45,.05,1.1],bot=[0,-.05,.25,1.05],kaus=[0,-.05,.25,1.05],zirah=[0,.40,.10,1.06],bahu=[0,.40,.10,1.06],sabuk=[0,.05,.30,1.05],pedang=[.22,0,.10,1.03],helm=[0,.46,.05,1.05],perisai=[.30,.05,.22,1.03],tombak=[-.25,.05,.10,1]),
 sembunyi=dict(tubuh=[.98,99],tunikdalam=[2.05,99],braies=[.98,99]),dekat=[[4.02,5.02]],ruang=[[0,.45,.12],[3.4,.50,.20],[4.4,.55,.35],[5.4,.56,.55],[6.4,.56,.62]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/asyur/armour.json','w'),ensure_ascii=False)
