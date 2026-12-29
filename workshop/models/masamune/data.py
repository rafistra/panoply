import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/masamune'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Baju dan celana dalam',0,'Baju lengan panjang dan celana longgar yang diserut di bawah lutut.','Kain menahan gesekan besi. Pakaian Masamune yang ini tidak tersimpan, jadi bentuk dan warnanya perkiraan kami.','Pakai baju dalam',K),
L('Pembebat betis dan sandal',1,'Kain pembebat betis, kaus kaki belah, dan sandal jerami.','Sandal diikat sampai pergelangan supaya tidak lepas di lumpur. Bagian ini mengikuti kebiasaan zaman itu, bukan benda aslinya.','Ikat sandal',K),
L('Pelindung betis',2,'Suneate: dua pelat besi berlak hitam, diikat tali biru tua di tengah.','Betis mudah kena sabetan dari bawah. Bagian atasnya naik menutup lutut, seperti pada foto benda aslinya.','Pasang pelindung betis',T),
L('Pelindung paha',3,'Haidate: celemek kain dengan papan kecil hitam, enam tingkat dan sebelas lajur.','Paha terbuka saat duduk atau naik kuda. Celemek ini menutup bagian depannya saja, jadi kaki tetap bebas.','Ikat pelindung paha',T),
L('Lengan berantai',4,'Kote: lengan kain berlapis rantai besi, bilah hitam, dan pelat punggung tangan.','Siku harus bisa menekuk, jadi dipakai rantai. Lengan bawah lebih sering kena pedang, jadi ditambah bilah besi.','Pasang lengan',T),
L('Badan lima pelat',5,'Dō: lima pelat besi berlak hitam yang disambung engsel, dengan rok berpanel.','Pelat lebar dan licin membuat ujung senjata meleset. Karena terbagi lima dan berengsel, zirah lebih mudah dibawa.','Tutup badan zirah',T),
L('Tali pinggang',6,'Tali biru dililit dua kali di pinggang, lalu disimpul di depan.','Ikatan ini memindahkan sebagian beban zirah dari bahu ke pinggul. Tali biru ini terlihat pada foto museum.','Ikat tali pinggang',D),
L('Sepasang pedang',7,'Katana dan wakizashi diselipkan di selempang, mata pedang menghadap ke atas.','Pedang ini bukan bagian dari zirah di museum. Kami menambahkannya memakai bentuk umum sekitar tahun 1600.','Selipkan pedang',K),
L('Ikat kepala',8,'Kain dililit di dahi sebagai bantalan helm.','Kain menyerap keringat dan menahan helm. Masamune buta mata kanan, tetapi tidak ada catatan bahwa ia memakai penutup mata.','Ikat kain kepala',K),
L('Topeng besi',9,'Menpō: topeng besi hitam berkumis, dengan pelindung leher tiga tingkat.','Muka dan leher adalah celah terbesar di bawah helm. Kumisnya dari serat palem, dan hidungnya bisa dilepas.','Pasang topeng',T),
L('Helm bulan sabit',10,'Kabuto 62 pelat dengan bulan sabit emas yang panjang sebelah.','Hiasan besar membuat pemimpin gampang dikenali. Bulannya dari kulit berlapis emas, jadi tidak seberat logam.','Pakai helm',T),
L('Mencabut katana',11,'Tangan kiri memutar dan menarik sarung, tangan kanan menarik bilahnya.','Lengan saja tidak cukup panjang untuk mencabut bilah sepanjang ini, jadi sarung ikut ditarik mundur. Gerakannya perkiraan.','Cabut katana',K)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Bulan sabit',teks='Dari kulit berlapis emas. Ujung di sisi kiri pemakai lebih panjang dan lebih tinggi. Panjangnya kami ukur dari foto.',keyakinan=T),
dict(nama='Pelindung leher',teks='Shikoro empat tingkat, diikat tali biru tua. Melebar supaya sabetan jatuh di luar bahu.',keyakinan=T),
dict(nama='Sayap kecil',teks='Fukigaeshi berujung bunga dengan lambang bunga plum tembus.',keyakinan=T),
dict(nama='Pelindung dahi',teks='Pinggiran depan yang menurun. Tiang kecil di atasnya memegang bulan sabit. Bentuk tiangnya perkiraan.',keyakinan=D),
dict(nama='Mangkuk helm',teks='Rusuk tipisnya menandai 62 pelat. Tingginya kira-kira 13 cm, dan puncaknya tidak diberi hiasan.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Kain tebal menjaga besi tidak menempel di kepala, lalu tali sutra hitam mengikat helm di dagu. Bentuk lapisannya perkiraan.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('bulan','Bulan sabit emas','Hiasan depan ini dari kulit berlapis emas. Bentangnya kira-kira empat kali lebar mangkuk helm, dan sisi kiri pemakai lebih panjang. Alasan pastinya tidak kami temukan di sumber.',T,'^kabuto_maedate'),
b('mangkuk','Mangkuk 62 pelat','Banyak pelat sempit disambung menjadi kubah. Pinggir tiap pelat dilipat menjadi rusuk yang menguatkan helm. Ada empat lubang kecil dan empat paku di sekelilingnya.',T,'^kabuto_batok'),
b('dahi','Pelindung dahi','Pinggiran ini menahan hujan, silau, dan sabetan dari atas. Tiang di tengahnya memegang bulan sabit.',T,'^kabuto_visor'),
b('leher_helm','Pelindung leher helm','Empat tingkat papan hitam yang melebar ke bawah. Tiap tingkat digantung tali, jadi kepala tetap bisa menoleh.',T,'^kabuto_shikoro'),
b('sayap','Sayap bunga plum','Lipatan kecil di kiri dan kanan dahi. Ujungnya berbentuk bunga, dengan lambang bunga plum yang tembus.',T,'^kabuto_fukigaeshi'),
b('tali_dagu','Lapisan dan tali dagu','Kain tebal di dalam helm menjadi bantalan. Tali sutra hitam lewat di bawah dagu topeng supaya helm tidak lepas.',D,'^kabuto_dalam'),
b('topeng','Topeng besi berkumis','Topeng ini menutup muka dari hidung ke bawah. Hidungnya bisa dilepas. Kumisnya serat palem, dan ada pelindung leher tiga tingkat yang tergantung di bawahnya.',T,'^menpo'),
b('ikat_kepala','Ikat kepala','Kain ini perkiraan kami. Soal mata: gambaran Masamune memakai penutup mata baru muncul lewat film tahun 1942, dan tidak ada catatan zamannya yang menyebutnya.',K,'^hachimaki'),
b('engsel','Engsel dan paku','Lima pelat badan disambung dengan engsel. Karena terbagi lima, badan zirah lebih mudah dibawa ke medan perang. Paku kecil mengikat engsel ke pelatnya.',T,('^do__besi_gelap',{'y':[-.62,-.40]}),('^do__tepi_lak',{'y':[-.59,-.43],'ax':[.10,.17]})),
b('bahu','Pelat bahu','Dua pelat lebar turun dari bahu dan diikat di dada. Sayap kecil di luarnya menutup celah di atas lengan. Bahunya juga dibuat berengsel.',T,('^do__lak',{'y':[-.345,-.10]}),('^do__tali_nila',{'y':[-.42,-.10]})),
b('rok','Rok berpanel','Kusazuri: sembilan panel, masing-masing enam tingkat. Panelnya terpisah dan tergantung pada tali, jadi pemakainya bisa melangkah dan naik kuda.',T,('^do__',{'y':[-1.02,-.61]})),
b('badan','Badan lima pelat','Satu pelat di depan, satu di belakang, satu di kiri, dan dua di kanan. Bukaannya di kanan. Penerus dan pengikut Masamune memakai bentuk yang sama, maka disebut Sendai-dō.',T,'^do__'),
b('lengan_atas','Pelat lengan atas','Tiga pelat kecil berengsel menutup lengan atas. Di sekelilingnya rantai besi dijahit pada kain.',T,('^kote__(lak|tepi_lak|besi)',{'y':[-.42,-.10]})),
b('tangan','Punggung tangan','Dua pelat melengkung menutup punggung tangan dan pangkal jari. Tali jingga menahannya di jari dan pergelangan. Letak talinya mengikuti foto.',D,'^kote__lakkecil',('^kote__(tali_jingga|tepi_lak)',{'y':[-1,-.70]})),
b('lengan','Lengan berantai','Rantai besi menutup hampir seluruh lengan, sedangkan enam bilah hitam menjaga lengan bawah. Pinggirnya jingga. Kain yang masuk ke bawah bahu kami tafsirkan dari foto.',T,'^kote','^bahukain'),
b('paha','Pelindung paha','Haidate dari papan kecil berlak, enam tingkat dan sebelas lajur, dijahit silang dengan benang kuning. Tingginya pada benda asli 59,5 cm.',T,'^haidate'),
b('betis','Pelindung betis','Dua pelat hitam bertemu di tulang kering, salah satunya berpunggung tajam. Tali kain di atas dan bawah mengikatnya di kaki.',T,'^suneate'),
b('tali_pinggang','Tali pinggang biru','Tali pilin ini terlihat pada foto museum. Ikatan di pinggang membuat berat zirah tidak semuanya jatuh di bahu.',D,'^obi'),
b('selempang','Selempang pedang','Kain ini menahan kedua sarung pedang. Tidak ada pada zirah di museum, jadi letak dan warnanya perkiraan kami.',K,'^selempang'),
b('katana','Katana','Pedang panjang melengkung bermata satu. Diselipkan dengan mata ke atas supaya bisa ditarik dan ditebaskan dalam satu gerakan. Bentuknya perkiraan, bukan pedang Masamune.',K,'^katana'),
b('sarung','Sarung katana','Sarung kayu berlak hitam. Tali birunya, sageo, dililit di sarung. Sarung ditahan jepitan selempang.',K,'^sarung'),
b('wakizashi','Wakizashi','Pedang pendek pasangan katana, untuk jarak dekat. Contoh ini umum, bukan milik Masamune.',K,'^wakizashi'),
b('baju','Baju dan celana dalam','Kain longgar di bawah besi. Warna dan potongannya perkiraan, karena pakaian dalam yang dipakai bersama zirah ini tidak ada di koleksi.',K,'^shitagi','^lengandalam','^hakama'),
b('kaki','Kaus kaki dan sandal','Kaus kaki belah di ibu jari, supaya tali sandal bisa lewat. Sandalnya dari jerami, murah dan mudah diganti.',K,'^kyahan','^tabi','^waraji')]
tur=dict(t=11,henti=[['bulan','Kenapa bulannya panjang sebelah?',[.08,.20,.12],.15,.02,1.25],['topeng','Kenapa topengnya berkumis?',[0,-.06,.10],.45,.05,.5],['badan','Kenapa hanya lima pelat?',[0,-.42,.12],.55,.06,.85,'Pelat lebar lebih kaku daripada ratusan sisik kecil, dan licin bagi ujung senjata. Karena terbagi lima dan berengsel, badan zirah juga lebih mudah dibawa.'],['rok','Kenapa roknya terpisah-pisah?',[0,-.80,.18],-.5,.05,.85],['lengan','Kenapa lengannya dari rantai?',[.30,-.55,.05],.9,.05,.7]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='masamune_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('baju','pakaian','Baju dan celana dalam','shitagi, hakama','^(shitagi|lengandalam|hakama)__',1,'Rami atau sutra','Baju lengan panjang dan celana longgar yang diserut di bawah lutut. Bentuk dan warnanya perkiraan.',K,.35,.05),
iv('sandal','pakaian','Pembebat betis dan sandal','kyahan, tabi, waraji','^(kyahan|tabi|waraji)__',2,'Kain, jerami','Kain betis, kaus kaki belah, dan sandal jerami yang diikat sampai pergelangan.',K,.6,.15),
iv('suneate','zirah','Pelindung betis','suneate','^suneate__',3,'Besi berlak, kain','Dua pelat hitam per kaki, disambung tali biru tua. Tinggi pelindung betis asli kira-kira 35 cm.',T,.4,.08),
iv('haidate','zirah','Pelindung paha','haidate','^haidate__',4,'Besi berlak, kain','Celemek dengan enam tingkat papan kecil, sebelas lajur di tiap sisi.',T,.3,.08),
iv('kote','zirah','Lengan berantai','kote','^(kote|bahukain)__',5,'Besi, kain','Rantai, enam bilah besi di lengan bawah, dan dua pelat punggung tangan. Panjang aslinya 63 cm.',T,.35,.05),
iv('do','zirah','Badan lima pelat','gomai-dō','^do__',6,'Besi berlak, tali sutra','Lima pelat besi berengsel dengan rok sembilan panel. Bentuk ini lalu menjadi ciri zirah Sendai.',T,.45,.08),
iv('tali','zirah','Tali pinggang','','^obi__',7,'Tali pilin','Tali biru yang dililit di pinggang dan disimpul di depan, mengikuti foto museum.',D,.2,.3),
iv('wakizashi','senjata','Wakizashi','wakizashi','^wakizashi__',8,'Baja, kayu berlak','Pedang pendek di dalam sarungnya. Contoh umum, bukan milik Masamune.',K,.3,.15),
iv('hachimaki','pakaian','Ikat kepala','hachimaki','^hachimaki__',9,'Kain','Bantalan di antara dahi dan helm. Perkiraan, tidak ada di koleksi.',K,.5,.15),
iv('menpo','helm','Topeng besi','menpō','^menpo__',10,'Besi berlak, serat palem','Topeng berhidung lepas dan berkumis, dengan pelindung leher tiga tingkat.',T,.5,.05),
iv('helm','helm','Helm bulan sabit','kabuto','helm',11,'Besi berlak, kulit berlapis emas','Mangkuk 62 pelat, pelindung leher empat tingkat, dan bulan sabit yang panjang sebelah.',T,.35,.05),
iv('katana','senjata','Katana','katana','^katana__',12,'Baja, kayu, kulit pari','Pedang panjang satu mata. Panjang bilahnya di sini kira-kira 62 cm, ukuran umum zaman itu menurut perkiraan kami.',K,.0,.1,gulir=.6)]
banding=dict(
 semua=dict(isi='Zirah pelat hitam milik satu orang: Date Masamune, penguasa Sendai.',kenapa='Tombak dan senapan sudah banyak dipakai, jadi zirah disusun dari pelat besi yang lebih lebar dan licin.',t=11),
 helm=dict(isi='Helm 62 pelat dengan bulan sabit emas dan topeng besi berkumis.',kenapa='Pemimpin harus gampang dikenali dari jauh, sambil muka dan lehernya tetap tertutup.',t=11),
 badan=dict(isi='Lima pelat besi berengsel dan rok sembilan panel.',kenapa='Pelat lebar menahan tusukan, sedangkan pembagian lima bagian membuatnya mudah dibawa.',t=7),
 perisai=dict(isi='Tidak membawa perisai tangan.',kenapa='Kedua tangan dipakai untuk tombak, pedang, atau kendali kuda. Perlindungan dipindah ke lengan dan bahu.',t=7),
 kaki=dict(isi='Pelindung paha dari papan kecil dan pelindung betis dari pelat besi.',kenapa='Bagian depan kaki tertutup, bagian belakang terbuka supaya tetap ringan untuk berjalan.',t=4),
 senjata=dict(isi='Katana dan wakizashi, contoh umum sekitar tahun 1600.',kenapa='Pedang adalah senjata cadangan. Di medan perang, tombak dan senapan lebih menentukan.',t=12))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Ukuran dan susunan lengkap: helm 62 pelat, bulan sabit dari kulit berlapis emas, badan lima pelat berengsel, rok sembilan panel enam tingkat, topeng berkumis serat palem, lengan, pelindung paha dan betis. Foto halaman ini juga menjadi acuan bentuk.','Bunka Isan Online (Badan Kebudayaan Jepang): Kuro-urushi gomai-dō gusoku','https://online.bunka.go.jp/heritages/detail/210479'),
S('Zirah berasal dari keluarga Date. Para penerus dan pengikut Masamune memakai bentuk yang sama, sehingga disebut Sendai-dō. Museum tidak menulis bahwa seluruh pasukannya berseragam hitam.','Museum Kota Sendai: koleksi senjata dan zirah','https://www.city.sendai.jp/museum/shuzohin/shuzohin/shuzohin-05.html'),
S('Foto zirah dari depan. Dari sini kami mengukur lengkung bulan sabit dan sisi mana yang lebih panjang.','Serai: pameran 450 tahun kelahiran Date Masamune','https://serai.jp/hobby/261131'),
S('Berat zirah lebih dari 20 kg, dan badan lima pelat lebih mudah dibawa. Alasan pilihan warna hitam tidak diketahui pasti.','Live Japan: zirah Date Masamune di Sendai','https://livejapan.com/ja/in-tohoku/in-pref-miyagi/in-sendai_matsushima/article-a3000059/'),
S('Tidak ada catatan bahwa Masamune memakai penutup mata. Gambaran itu berasal dari film tahun 1942.','Japaaan (Excite News): penutup mata Date Masamune','https://www.excite.co.jp/news/article/Japaaan_129713/'),
S('Pasukan Date yang lewat di Kyoto tahun 1592 tampil sangat mencolok sampai membuat penonton heran. Halaman ini tidak menyebut zirah hitam seragam.','Museum Kota Sendai: bahan tentang Date Masamune','https://www.city.sendai.jp/museum/shuzohin/shuzohin/shuzohin-19.html')]
z=dict(id='masamune',nama='Date Masamune',tahun=1600,tempat='Sendai, Jepang, sekitar 1600',
 peta=dict(w='jepang',x='Penguasa Sendai sekitar tahun 1600, dengan zirah lima pelat hitam dan bulan sabit emas yang panjang sebelah.'),
 lambang='date masamune sendai samurai bulan sabit kabuto menpo katana gomai-do yukinoshita hitam jepang',
 pembuka='Zirah ini milik satu orang yang namanya kita tahu: Date Masamune, penguasa Sendai. Benda aslinya masih ada di Museum Kota Sendai.',
 bahan=B,urut=['shitagi','kyahan','suneate','haidate','kote','do','obi','katana','hachimaki','menpo','helm','cabut'],
 ikut=dict(lengandalam='shitagi',hakama='shitagi',tabi='kyahan',waraji='kyahan',bahukain='kote',sarung='katana',wakizashi='katana',selempang='katana'),
 datang=dict(shitagi=[0,.45,.05,1.1],lengandalam=[0,.45,.05,1.1],hakama=[0,-.25,.1,1.08],kyahan=[0,.05,.25,1.05],tabi=[0,-.05,.25,1.05],waraji=[0,-.05,.25,1.05],suneate=[0,0,.32,1.05],haidate=[0,0,.32,1.05],kote=[0,.05,.25,1.08],bahukain=[0,.05,.25,1.08],do=[0,.05,.38,1.12],obi=[0,0,.25,1.12],katana=[.25,.05,.2,1],sarung=[.25,.05,.2,1],wakizashi=[.25,.05,.2,1],selempang=[0,0,.25,1.12],hachimaki=[0,.25,.05,1.1],menpo=[0,-.03,.28,1.05],helm=[0,.42,.05,1.05]),
 sembunyi=dict(lengandalam=[4.94,99]),dekat=[[8.02,10.02]],ruang=[[0,.45,.16],[7,.60,.16],[10,.62,.42],[11,.95,.42]],lambat=[11.02,12],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/masamune/armour.json','w'),ensure_ascii=False)
