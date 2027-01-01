# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/qing'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana biru',0,'Celana kain yang longgar di paha.','Aturan istana tidak menyebut celana. Kami membuatnya sederhana.','Pakai celana',K),
L('Sepatu bot kain hitam',1,'Sepatu bot dari kain hitam dengan sol putih yang tebal.','Pada 1793 tamu Inggris mencatat bot satin hitam pada perwira. Untuk prajurit kami pakai kain biasa.','Pakai sepatu bot',K),
L('Jubah berkerah bulat',2,'Jubah biru tua. Ujung lengannya dilipat ke belakang.','Manset berbentuk tapal kuda ini ciri pakaian orang Manchu. Kalau dibuka, ia menutup punggung tangan.','Pakai jubah',D),
L('Rok zirah',3,'Dua lembar kain berisi kapas, diikat di pinggang.','Belahan di depan dan belakang memberi tempat untuk pelana. Panjangnya sampai bawah betis.','Ikat rok zirah',T),
L('Jaket zirah',4,'Jaket kain berisi kapas dengan paku putih, tanpa lengan.','Aturan dari 1756 menyebut kain panji, lapisan kapas, dan paku tembaga putih. Pelat besi tidak disebut.','Kancingkan jaket',T),
L('Pelindung ketiak dan lidah',5,'Lembar kecil di bawah lengan, di depan perut, dan di pinggul kiri.','Tiap lembar menutup celah di antara jaket dan rok. Bentuk persisnya tidak tertulis.','Pasang lidah zirah',D),
L('Pelindung bahu',6,'Sepasang lembar berpaku yang dikancingkan ke jaket.','Zirah perwira di Stockholm memakai kancing seperti ini untuk menahan bahunya.','Pasang pelindung bahu',D),
L('Sabuk dan pedang',7,'Pedang melengkung di pinggul kiri, gagangnya menghadap ke belakang.','Dengan letak ini, gagang tidak menghalangi tangan waktu ia menarik busur.','Ikat sabuk dan pedang',T),
L('Tabung panah',8,'Tabung kulit pipih di pinggul kanan dengan anak panah panjang.','Bulu panahnya condong ke belakang, jadi mudah diraih dengan tangan kanan.','Gantung tabung panah',T),
L('Helm berlak hitam',9,'Helm kulit berlak dengan rambut hitam di sekeliling ujung tombak.','Kain di belakang dan samping menutup leher dan telinga. Bentuknya kami ambil dari helm baja yang masih ada.','Pakai helm',D),
L('Busur tanduk',10,'Busur besar dari kayu, tanduk, dan urat hewan.','Busur adalah senjata utama pasukan panji. Prajurit dinilai dari kekuatan busur yang bisa ia tarik.','Pegang busur',T)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Rambut hitam',teks='Warna hitam untuk prajurit pasukan ini. Rambut merah dipakai pasukan pelopor dan pengawal.',keyakinan=T),
dict(nama='Kumparan dan ujung tombak',teks='Kuningan dengan batang besi di tengahnya.',keyakinan=T),
dict(nama='Penutup telinga',teks='Dua lembar kain berpaku yang diikat di bawah dagu.',keyakinan=T),
dict(nama='Penutup tengkuk',teks='Kain panji berlapis kapas, sama seperti jaketnya.',keyakinan=T),
dict(nama='Pelat dahi dan pet',teks='Tepi bawahnya melengkung di atas tiap mata. Petnya berujung tiga.',keyakinan=D),
dict(nama='Mangkuk',teks='Dua paruh yang disambung di depan dan belakang. Warna laknya perkiraan.',keyakinan=D),
dict(nama='Lapisan dalam',teks='Kain biru yang tipis.',keyakinan=T)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('rambut','Rambut helm','Warna rambut menunjukkan pasukan: hitam untuk pasukan berkuda ini.',T,'^kabuto_rambut'),
b('puncak','Kumparan dan ujung tombak','Membuat pemakainya tampak lebih tinggi sampai dua jengkal.',T,'^kabuto_kumparan'),
b('mangkuk','Mangkuk helm','Kulit berlak lebih ringan daripada besi dan tidak berkarat.',D,'^kabuto_mangkuk'),
b('dahi','Pelat dahi dan pet','Petnya kecil, hanya untuk menahan hujan dan silau.',D,'^kabuto_dahi'),
b('telinga','Penutup telinga','Kain berpaku yang menutup pipi sampai ke leher.',T,'^kabuto_telinga'),
b('leher','Penutup tengkuk','Jatuh sampai ke bahu, seperti tudung yang terbelah.',T,'^kabuto_leher'),
b('lapisan','Lapisan dalam helm','Aturan menyebut lapisan biru.',T,'^kabuto_dalam'),
b('dagu','Tali dagu','Cara ikatnya perkiraan.',K,'^kabuto_tali'),
b('kain','Kain panji','Sutra kuning dengan tepi merah: tanda Panji Kuning Berpinggir.',T,'^(jaket|rok|lidah|ketiak|bahu)__kain_(kuning|lis)'),
b('paku','Paku putih','Campuran tembaga berwarna perak. Pada zirah tanpa pelat ini, paku mengikat lapisan kain dan kapas.',T,'^(jaket|rok|lidah|ketiak|bahu)__paku_putih'),
b('kancing','Kancing','Bola kecil dari kuningan dan simpul tali.',D,'^(jaket|bahu)__(kuningan|tali_hitam)'),
b('sabuk','Sabuk','Kulit hitam dengan kait kuningan di depan.',T,'^sabuk'),
b('pedang','Pedang','Prajurit memakai perlengkapan kuningan dan gagang bertali biru.',T,'^pedang'),
b('tabung','Tabung panah','Kulit bertepi hitam dengan hiasan kuningan polos.',T,'^tabung'),
b('busur','Busur Manchu','Ujungnya panjang dan kaku. Busur ini menembakkan panah yang berat.',T,'^busur'),
b('manset','Manset tapal kuda','Dilipat ke belakang supaya tangannya bebas.',D,'^jubahmanset'),
b('jubah','Jubah','Lengannya terlihat karena zirah prajurit ini tidak berlengan.',D,'^jubah(dalam)?__'),
b('celana','Celana','Hampir tidak terlihat di balik rok.',K,'^celana'),
b('bot','Sepatu bot','Sol tebalnya dari lapisan kain yang dicat putih.',K,'^sepatu')]
tur=dict(t=11,henti=[['kain','Apa arti warna kuning dan merah?',[.02,-.36,.15],.2,.05,.60,'Pasukan Qing dibagi dalam delapan panji. Kuning dengan tepi merah adalah Panji Kuning Berpinggir.'],['paku','Apakah ada besi di balik paku?',[.06,-.45,.14],.4,.05,.32,'Tidak. Zirah ini dari masa ketika kaisar meminta zirah tanpa besi. Isinya kapas.'],['rambut','Apakah ini bulu burung?',[0,.33,0],.5,.05,.40,'Bukan. Ini rambut hewan yang digantung mengelilingi ujung tombak.'],['tabung','Kenapa panahnya miring ke belakang?',[-.24,-.62,-.05],-1.5,.06,.90],['busur','Kenapa ujung busurnya begitu panjang?',[.42,-.50,.25],.9,.05,1.7,'Ujung panjang bekerja seperti tuas. Panah yang berat terdorong kuat, walau tidak secepat panah ringan.']])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='qing_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana prajurit panji','褲','^celana__',1,'Kain','Celana biru sederhana.',K,.3,.05),
iv('bot','pakaian','Sepatu bot kain Qing','靴','^sepatu__',2,'Kain','Sepatu bot hitam bersol putih.',K,.5,.1),
iv('jubah','pakaian','Jubah bermanset tapal kuda','馬蹄袖','^jubah(dalam|manset)?__',3,'Kain','Jubah biru tua dengan ujung lengan yang dilipat.',D,.4,.08),
iv('rok','zirah','Rok zirah panji','裳','^rok__',4,'Sutra, kapas, tembaga putih','Dua lembar berpaku sampai bawah betis.',T,.3,.05),
iv('jaket','zirah','Jaket zirah panji','綿甲','^jaket__',5,'Sutra, kapas, tembaga putih','Jaket berpaku tanpa pelat besi.',T,.3,.08),
iv('lidah','zirah','Pelindung ketiak dan lidah','護腋 · 前襠 · 左襠','^(ketiak|lidah)__',6,'Sutra, kapas, tembaga putih','Lembar kecil penutup celah.',D,.6,.08),
iv('bahu','zirah','Pelindung bahu panji','護肩','^bahu__',7,'Sutra, kapas, tembaga putih','Sepasang lembar berpaku yang dikancingkan.',D,.7,.1),
iv('pedang','senjata','Pedang prajurit Qing','佩刀','^(pedang|sabuk)__',8,'Baja, kulit, kuningan','Pedang melengkung dengan sarung kulit hijau dan sabuknya.',T,1.4,.1),
iv('tabung','senjata','Tabung panah Qing','櫜鞬','^tabung__',9,'Kulit, kuningan, kayu, bulu','Tabung pipih dengan tujuh anak panah panjang.',T,-1.3,.1),
iv('helm','helm','Helm prajurit panji','冑','helm',10,'Kulit berlak, kuningan, kain','Helm kerucut dengan rambut hitam dan kain berpaku.',D,.55,.05),
iv('busur','senjata','Busur Manchu','弓','^busur__',11,'Kayu, tanduk, urat','Busur besar sepanjang satu setengah meter.',T,1.5,.02)]
banding=dict(
 semua=dict(isi='Zirah kain berisi kapas dengan warna panji.',kenapa='Ringan untuk memanah dari atas kuda, dan warnanya menunjukkan pasukannya.',t=11),
 helm=dict(isi='Helm kulit berlak dengan kain penutup leher.',kenapa='Ringan dan cukup untuk menahan sabetan.',t=10),
 badan=dict(isi='Jaket kapas berpaku tanpa pelat.',kenapa='Pada masa damai, kaisar tidak mau membebani prajurit dengan besi.',t=5),
 perisai=dict(isi='Tidak membawa perisai.',kenapa='Kedua tangannya dipakai untuk busur.',t=11),
 kaki=dict(isi='Rok zirah dua lembar sampai bawah betis.',kenapa='Menutup kaki di kedua sisi pelana.',t=4),
 senjata=dict(isi='Busur tanduk, pedang, dan anak panah panjang.',kenapa='Panahnya berat dan dibuat untuk jarak dekat.',t=11))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); W13='https://zh.wikisource.org/zh-hant/皇朝禮器圖式_(四庫全書本)/卷'
sumber=[
S('Bagian zirah kapas, warna tiap panji, paku tembaga putih, dan rambut hitam.','Huangchao liqi tushi, jilid 13',W13+'13'),
S('Ukuran busur, anak panah, dan tabung panah.','Huangchao liqi tushi, jilid 14',W13+'14'),
S('Ukuran pedang prajurit dan perlengkapan kuningannya.','Huangchao liqi tushi, jilid 15',W13+'15'),
S('Bentuk dan ukuran helm prajurit.','Mandarin Mansion: helm prajurit panji','https://mandarinmansion.com/item/qing-bannermans-helmet'),
S('Cara pedang digantung dan bentuknya pada masa Qianlong.','Mandarin Mansion: pedang militer Qing','https://mandarinmansion.com/article/military-sabers-qing-dynasty'),
S('Zirah berpaku, helm berambut, dan kekuatan busur yang dilihat pada 1793.','Staunton, 1797, jilid 2','https://archive.org/stream/authenticaccount02stau/authenticaccount02stau_djvu.txt'),
S('Lidah depan berbentuk trapesium dan rok yang diikat tali.','Google Arts & Culture: zirah kaisar Qianlong','https://artsandculture.google.com/story/fQVRf_mZAOWaIQ'),
S('Pelindung bahu dan ketiak yang dikancingkan.','Google Arts & Culture: zirah perwira di Stockholm','https://artsandculture.google.com/asset/uniform/6QEQmuFllffPIQ'),
S('Zirah tanpa besi dan pemeriksaan besar pasukan.','The Paper: zirah Delapan Panji','https://www.thepaper.cn/newsDetail_forward_19112363'),
S('Panjang jaket dan rok perwira dari masa Qing akhir.','Christie’s: zirah perwira Qing','https://www.christies.com.cn/lot/lot-6096612')]
z=dict(id='qing',nama='Prajurit Delapan Panji',tahun=1780,tempat='Nanyuan, Beijing, Tiongkok, sekitar 1780',sub='Dinasti Qing',
 peta=dict(w='cina',x='Prajurit berkuda Qing dari Panji Kuning Berpinggir, dengan zirah kapas berpaku dan busur tanduk.'),
 lambang='qing eight banners delapan panji 八旗 驍騎 bannerman manchu manchuria qianlong 乾隆 beijing nanyuan 南苑 china tiongkok cina zirah kapas berpaku brigandine 棉甲 padded armour studs bow busur saber pedang quiver',
 pembuka='Zirahnya tampak berat, padahal isinya kapas. Ia siap diperiksa kaisar di lapangan Nanyuan, bukan berangkat ke medan perang.',
 bahan=B,urut=['celana','sepatu','jubah','rok','jaket','lidah','bahu','pedang','tabung','helm','busur'],ikut=dict(jubahdalam='jubah',jubahmanset='jubah',ketiak='lidah',sabuk='pedang'),tunda=[],
 datang=dict(celana=[0,-.05,.30,1.05],sepatu=[0,-.05,.25,1.05],jubah=[0,.45,.05,1.1],jubahdalam=[0,.45,.05,1.1],jubahmanset=[0,.45,.05,1.1],rok=[0,-.05,.32,1.06],jaket=[0,.05,.35,1.05],ketiak=[0,0,.25,1.05],lidah=[0,0,.25,1.05],bahu=[0,.28,.05,1.08],sabuk=[0,0,.30,1.05],pedang=[.25,0,.10,1.02],tabung=[-.25,0,.05,1.02],helm=[0,.46,.05,1.05],busur=[.28,.05,.12,1]),
 sembunyi=dict(tubuh=[2.05,99],jubahdalam=[5.05,99],braies=[.98,99]),dekat=[[9.02,10.02]],ruang=[[0,.45,.12],[8.4,.50,.30],[9.4,.62,.30],[10.4,.62,.40]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/qing/armour.json','w'),ensure_ascii=False)
