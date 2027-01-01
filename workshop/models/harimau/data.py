# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/harimau'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana bergaris',0,'Celana kain kuning dengan garis cokelat tua.','Aturan istana menyebut celana dengan warna dan garis yang sama seperti bajunya.','Pakai celana',T),
L('Sepatu bot bergaris',1,'Bot kain kuning yang juga dilukis garis harimau.','Kakinya ikut bergaris, jadi corak harimaunya tidak terputus.','Pakai sepatu bot',T),
L('Baju harimau',2,'Baju pendek yang pas di badan, dengan ujung lengan putih seperti cakar.','Kancing di depan adalah perkiraan. Warna, garis, dan cakarnya tertulis di aturan istana.','Pakai baju',T),
L('Sabuk kain',3,'Kain panjang yang dililit di pinggang.','William Alexander menggambar prajurit ini dengan sabuk. Simpulnya perkiraan.','Ikat sabuk',D),
L('Tudung kepala harimau',4,'Topi kulit berbentuk kepala harimau dengan dua telinga kecil.','Kain di belakang dan samping menutup tengkuk dan telinga. Muka di dahinya kami gambar sendiri.','Pakai tudung',T),
L('Perisai rotan',5,'Rotan yang dianyam melingkar, selebar 88 cm, dengan muka harimau.','Rotan ringan dan liat. Punggungnya melengkung, jadi panah mudah meleset ke samping.','Angkat perisai',T),
L('Pedang',6,'Pedang melengkung bergagang kayu lak merah.','Aturan istana punya ukuran khusus untuk pedang pasukan perisai: gagangnya lebih panjang.','Pegang pedang',T)]
bongkar=[dict(nama='Tudung utuh',teks='Geser untuk melihat susunan tudung ini dari luar ke dalam.'),
dict(nama='Penutup telinga',teks='Dua lembar kain bergaris yang diikat di bawah dagu.',keyakinan=T),
dict(nama='Penutup tengkuk',teks='Kain kuning bergaris yang jatuh sampai ke bahu.',keyakinan=T),
dict(nama='Telinga harimau',teks='Dua telinga kecil yang tegak. Ukurannya perkiraan.',keyakinan=T),
dict(nama='Muka harimau',teks='Mata, alis, dan hidung di dahi. Gambarnya buatan kami.',keyakinan=D),
dict(nama='Topi kulit',teks='Kulit yang dibentuk mengikuti kepala.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Kain tipis di dalam topi.',keyakinan=K)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('telinga','Telinga harimau','Alexander menulis tentang telinga pada tudung ini. Telinga juga ada pada tudung di museum Stirling.',T,'^kabuto_telinga'),
b('muka','Muka harimau','Tamu Inggris pada 1793 menulis bahwa tudungnya hampir menutupi wajah.',D,'^kabuto_muka'),
b('topi','Topi kulit','Satu-satunya bagian pakaiannya yang keras.',T,'^kabuto_mangkuk'),
b('samping','Penutup telinga','Diikat rapat supaya tudungnya tidak lepas waktu ia berguling.',T,'^kabuto_(samping|tali)'),
b('leher','Penutup tengkuk','Kain, bukan zirah. Ia hanya menutup celah di antara topi dan baju.',T,'^kabuto_leher'),
b('lapisan','Lapisan dalam','Tidak disebut di aturan istana.',K,'^kabuto_dalam'),
b('garis','Kain bergaris','Kuning dengan garis cokelat tua. Di museum Stirling garisnya hitam.',T,'^(baju|celana|sepatu)__kain_harimau'),
b('cakar','Ujung lengan putih','Meniru cakar harimau. Bagian ini sering terlewat pada gambar modern.',T,'^baju__(kain_putih|cat_hitam)'),
b('kancing','Simpul depan','Cara menutup bajunya tidak tertulis.',K,'^baju__kain_tepi'),
b('sabuk','Sabuk kain','Menahan baju tetap rapat waktu bergerak.',D,'^sabuk'),
b('sol','Sol sepatu','Sol datar dari lapisan kain.',K,'^sepatu__(sol|kain_tepi)'),
b('mukaperisai','Muka perisai','Huruf merah di atas berarti raja. Pada harimau, garis di dahinya sering dibaca sebagai huruf ini.',T,'^perisai__rotan_muka'),
b('rumbai','Rumbai merah','Aturan istana menyebut rumbai merah di tengah perisai.',T,'^perisai__(rambut_merah|besi)'),
b('tepi','Tepi perisai','Rotannya dilipat ganda di pinggir supaya tidak mudah terbelah.',T,'^perisai__rotan_tepi'),
b('pegangan','Gelang dan palang','Lengan masuk ke gelang rotan, tangan menggenggam palang kayu.',T,'^perisai__(rotan_gelang|kayu|tali_hitam)'),
b('punggung','Punggung perisai','Dicat minyak merah.',T,'^perisai__rotan_belakang'),
b('bilah','Bilah','Panjang 73 cm dan lebar 3,4 cm.',T,'^pedang__baja'),
b('gagang','Gagang','Kayu berlak merah dengan cakram besi dan tali biru.',T,'^pedang__(lak_merah|besi|kuningan|tali_biru)')]
tur=dict(t=7,henti=[['garis','Apakah ini zirah?',[.02,-.40,.15],.2,.05,.70,'Bukan. Ini kain biasa yang dilukis. Perlindungannya ada pada perisai dan kecepatannya.'],['muka','Untuk apa muka harimau di kepala?',[0,.08,.12],.3,.05,.45,'Supaya tampak garang. Tamu Inggris mencatat bahwa orang Tiongkok sangat mengandalkan kesan ini.'],['mukaperisai','Dibuat dari apa perisainya?',[.22,-.50,.50],.35,.03,1.4,'Rotan yang dililit melingkar dan diikat kulit rotan. Cat harimaunya menutup seluruh permukaan.'],['pegangan','Bagaimana ia memegangnya?',[.25,-.50,.25],2.6,.15,1.1],['bilah','Apakah pedangnya khusus?',[-.52,-.10,.42],-.5,.02,1.3,'Gagangnya lebih panjang daripada pedang prajurit biasa. Bilahnya sama panjang.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='harimau_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana harimau','虎袴','^celana__',1,'Kain','Celana kuning bergaris.',T,.3,.05),
iv('bot','pakaian','Sepatu bot harimau','虎鞾','^sepatu__',2,'Kain','Bot kain bergaris bersol datar.',T,.5,.1),
iv('baju','pakaian','Baju harimau','虎衣','^baju__',3,'Kain','Baju pendek bergaris dengan ujung lengan seperti cakar.',T,.4,.08),
iv('sabuk','pakaian','Sabuk prajurit harimau','','^sabuk__',4,'Kain','Kain panjang yang disimpul di pinggang.',D,.4,.05),
iv('tudung','helm','Tudung kepala harimau','虎帽','helm',5,'Kulit dan kain','Topi kulit bertelinga dengan kain penutup tengkuk.',T,.5,.08),
iv('perisai','senjata','Perisai rotan harimau','藤牌','^perisai__',6,'Rotan, kayu, rambut','Selebar 88 cm dan sedalam 25 cm.',T,.35,.05),
iv('pedang','senjata','Pedang pasukan perisai','藤牌營刀','^pedang__',7,'Baja, kayu berlak','Panjang 95 cm dengan gagang 20 cm.',T,-.8,.05)]
banding=dict(
 semua=dict(isi='Pakaian harimau dari kain dan perisai rotan besar.',kenapa='Ia harus cepat, rendah, dan tampak menakutkan.',t=7),
 helm=dict(isi='Topi kulit berbentuk kepala harimau.',kenapa='Lebih untuk kesan daripada perlindungan.',t=5),
 badan=dict(isi='Baju kain tanpa zirah.',kenapa='Perisainya cukup lebar untuk menutup badan yang berjongkok.',t=3),
 perisai=dict(isi='Perisai rotan bundar selebar 88 cm.',kenapa='Ringan, liat, dan tidak berkarat di daerah yang lembap.',t=6),
 kaki=dict(isi='Celana dan bot kain bergaris.',kenapa='Kakinya harus bebas untuk melompat dan berguling.',t=2),
 senjata=dict(isi='Pedang melengkung bergagang panjang.',kenapa='Menyerang dari bawah atau dari samping perisai.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); W13='https://zh.wikisource.org/zh-hant/皇朝禮器圖式_(四庫全書本)/卷'
sumber=[
S('Tudung, baju, celana, dan bot harimau, dengan garis dan ujung lengan putih.','Huangchao liqi tushi, jilid 13',W13+'13'),
S('Ukuran perisai rotan dan pedang pasukan perisai.','Huangchao liqi tushi, jilid 15',W13+'15'),
S('Pakaian kuning bergaris cokelat yang dilihat pada 1793.','Staunton, 1797, jilid 2','https://archive.org/stream/authenticaccount02stau/authenticaccount02stau_djvu.txt'),
S('Gambar dan keterangan prajurit harimau.','William Alexander, 1814','https://gutenberg.org/cache/epub/59677/pg59677-images.html'),
S('Catatan orang Barat tentang prajurit harimau.','Chinese Martial Studies, 2015','https://chinesemartialstudies.com/2015/08/14/research-notes-advance-of-the-tigers-through-western-eyes/'),
S('Pakaian harimau yang masih ada, dari masa kemudian.','Stirling Smith Art Gallery and Museum','https://ais.smithartgalleryandmuseum.co.uk/AIS/Details/collect/8535'),
S('Perisai harimau 88 x 24 cm dengan punggung merah.','Mandarin Mansion: perisai harimau','https://mandarinmansion.com/item/chinese-tiger-shield'),
S('Cara membuat perisai rotan dan catnya.','Mandarin Mansion: pembuatan perisai rotan','https://mandarinmansion.com/article/qing-military-rattan-shield-production'),
S('Gambar prajurit berjongkok di balik perisai harimau.','University of Alberta Museums','https://search.museums.ualberta.ca/21-20024'),
S('Pasukan perisai rotan di Albazin.','The Paper: pengepungan Albazin','https://m.thepaper.cn/baijiahao_26935926')]
z=dict(id='harimau',nama='Prajurit harimau',tahun=1793,tempat='Hangzhou, Zhejiang, Tiongkok, 1793',sub='Dinasti Qing',
 peta=dict(w='cina',x='Prajurit Qing berpakaian harimau dengan perisai rotan dan pedang bergagang merah.'),
 lambang='tiger soldier prajurit harimau 虎衣 藤牌 tengpai rattan shield perisai rotan qing china tiongkok cina hangzhou 杭州 macartney alexander staunton green standard 綠營 king 王 sword pedang',
 pembuka='Ia tidak memakai zirah sama sekali. Seluruh pakaiannya kain yang dilukis, dan ia berlindung di balik perisai rotan yang besar.',
 bahan=B,urut=['celana','sepatu','baju','sabuk','helm','perisai','pedang'],ikut=dict(),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],sepatu=[0,-.05,.25,1.05],baju=[0,.45,.05,1.1],sabuk=[0,0,.30,1.05],helm=[0,.46,.05,1.05],perisai=[.30,0,.15,1],pedang=[-.28,.05,.12,1]),
 sembunyi=dict(tubuh=[2.05,99],braies=[.98,99]),dekat=[[4.02,5.02]],ruang=[[0,.45,.12],[4.4,.50,.20],[5.4,.55,.30],[6.4,.60,.45]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/harimau/armour.json','w'),ensure_ascii=False)
