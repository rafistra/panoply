import json; from materials import BAHAN
URUT=['celana','gutul','deel','zirah','bahu','sabuk','pedang','wadah','tabung','topi','helm','ambil','tarik']
IKUT={'baju':'celana','selempang':'deel','deelketiak':'deel','bahu_ki':'bahu','bahu_ka':'bahu','sarung':'pedang','gantungan':'pedang','lidah_wadah':'wadah','busur':'wadah','lidah_tabung':'tabung','panah':'tabung'}|{f'tarik{i:02d}':'tabung' for i in range(1,10)}
DATANG={'celana':[0,0,.2,1.1],'baju':[0,.45,0,1.1],'gutul':[0,0,.25,1],'deel':[0,.05,.14,1.16],'selempang':[0,0,.2,1.25],'deelketiak':[0,.05,.14,1.16],'zirah':[0,.05,.16,1.18],'bahu_ki':[.28,.08,0,1],'bahu_ka':[-.28,.08,0,1],'sabuk':[0,0,.2,1.25],'pedang':[.3,0,.1,1],'sarung':[.3,0,.1,1],'gantungan':[.3,0,.1,1],'wadah':[.25,0,-.2,1],'lidah_wadah':[.25,0,-.2,1],'busur':[.25,0,-.2,1],'tabung':[-.25,0,-.2,1],'lidah_tabung':[-.25,0,-.2,1],'panah':[-.25,0,-.2,1],'topi':[0,.35,0,1],'helm':[0,.42,0,1]}|{f'tarik{i:02d}':[0,0,0,1] for i in range(1,10)}

T,F,P_='terbukti','ditafsirkan','perkiraan'
def L(nama,petak,teks,kenapa,tombol,k): return dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=k)
LANGKAH=[
 L('Kemeja sutra dan celana',0,'Kemeja sutra tipis dan celana wol longgar, lapisan paling dekat dengan kulit.','Serat sutra kuat. Kalau panah menembus, kain ikut masuk membungkus mata panah, jadi lebih mudah ditarik keluar.','Pakai kemeja dan celana',F),
 L('Gutul',1,'Gutul adalah sepatu bot kulit tinggi dengan sol tebal dari kempa, yaitu wol yang dipadatkan.','Celana masuk ke dalam bot supaya kaki hangat di padang rumput. Ujung yang naik di sini mengikuti bentuk gutul yang lebih muda.','Pakai gutul',F),
 L('Deel dan selempang',2,'Deel adalah jubah panjang yang dilipat menyilang di dada, lalu diikat selempang di pinggang.','Lipatannya ditutup di bawah ketiak kanan. Rok yang lebar tidak mengganggu saat duduk di pelana.','Pakai deel',F),
 L('Zirah lamelar',3,'Ratusan lempeng kecil dari besi dan kulit keras yang diikat tali kulit, baris demi baris.','Tiap baris menindih baris di atasnya. Lempengnya bisa bergeser, jadi zirah ikut menekuk saat menunggang kuda.','Pakai zirah',F),
 L('Pelindung bahu',4,'Dua lembar lamelar persegi yang digantung dengan tali di atas bahu.','Bahu mudah kena sabetan dari atas. Karena hanya digantung, lengan masih bebas menarik busur.','Pasang pelindung bahu',F),
 L('Sabuk berhias',5,'Sabuk kulit dengan hiasan logam, dikencangkan di luar zirah.','Sabuk memindahkan sebagian berat zirah ke pinggul. Pedang, busur, dan panah semuanya digantung di sini.','Kencangkan sabuk',F),
 L('Pedang lengkung',6,'Pedang bermata satu yang sedikit melengkung, digantung miring di pinggul kiri.','Pedang dipakai saat musuh sudah dekat. Menurut catatan Carpini, pedang seperti ini dibawa oleh prajurit yang kaya.','Gantung pedang',T),
 L('Busur dan wadahnya',7,'Busur pendek yang kuat, dibawa dalam wadah kulit di pinggul kiri dengan tali tetap terpasang.','Busur bisa langsung dipakai tanpa memasang tali dulu. Letak dan hiasan wadah ini diisi pembuat model.','Gantung wadah busur',F),
 L('Tabung panah',8,'Tabung dari kulit kayu birka di pinggul kanan. Mata panahnya menghadap ke atas.','Dasar tabung dibuat lebih lebar supaya bulu panah tidak rusak. Prajurit juga bisa memilih mata panah yang dibutuhkan.','Gantung tabung panah',T),
 L('Topi kempa',9,'Topi lembut dari wol padat, dipakai sebelum helm.','Topi ini menahan besi dingin supaya tidak menyentuh kepala dan meredam pukulan. Bentuknya perkiraan karena tertutup helm.','Pakai topi kempa',P_),
 L('Helm berleher lamelar',10,'Helm besi meruncing dengan jambul bulu kuda dan tirai lempeng yang menutup leher.','Bentuk runcing membuat pukulan tergelincir. Wajah dibiarkan terbuka supaya pemanah bisa melihat dan membidik.','Pakai helm',F),
 L('Ambil busur dan anak panah',7,'Tangan kiri mencabut busur, tangan kanan mengambil satu anak panah lalu memasangnya di tali.','Busur ada di kiri dan panah di kanan, jadi kedua tangan bisa bekerja hampir bersamaan.','Ambil busur',F),
 L('Tarik dan bidik',11,'Tali ditarik sampai dekat dagu dan busur melengkung menyimpan tenaga.','Busur pendek mudah dipindah ke kiri atau kanan leher kuda. Di sini tarikannya dibuat agak pendek supaya terlihat jelas.','Tarik busur',F)]
BONGKAR=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
 dict(nama='Jambul',teks='Bulu kuda diikat pada tabung kecil di puncak helm. Jambul membuat prajurit mudah dikenali dari jauh.',keyakinan=F),
 dict(nama='Pinggiran depan',teks='Pinggiran kecil yang mendongak menahan silau dan hujan tanpa menutup pandangan.',keyakinan=F),
 dict(nama='Pelindung leher',teks='Lima baris lempeng besi dan kulit menggantung dari tepi helm, lalu jatuh di atas bahu.',keyakinan=F),
 dict(nama='Pita tepi',teks='Pita besi berhias emas mengikat bagian bawah kubah. Pola awannya buatan pembuat model.',keyakinan=P_),
 dict(nama='Kubah',teks='Empat bilah besi disatukan dengan lajur dan paku. Bilah kecil lebih mudah ditempa daripada satu kubah utuh.',keyakinan=F)]
def B(id,nama,teks,k,*kena): return dict(id=id,nama=nama,teks=teks,keyakinan=k,kena=[x if isinstance(x,list) else [x] for x in kena])
BAGIAN=[
 B('jambul','Jambul bulu kuda','Bulu kuda ditancapkan pada tabung di puncak helm. Catatan tentang helm Mongol menyebut puncak berupa duri atau bola dengan jambul. Panjang bulunya perkiraan.',F,'^kabuto_jambul'),
 B('pet','Pinggiran depan','Pinggiran pendek ini menahan cahaya dari atas. Bagian depannya mendongak supaya mata tetap bebas mencari sasaran.',F,'^kabuto_pet'),
 B('tali_dagu','Tali dagu','Tali kulit ini menahan helm tetap di tempatnya saat kuda berlari dan kepala menoleh.',P_,['^kabuto_tirai__sabuk_kulit']),
 B('cakram','Cakram telinga','Cakram perunggu ini memperkuat bagian di samping telinga. Letaknya mengikuti gaya umum helm Asia, bukan satu benda tertentu.',P_,['^kabuto_tirai__perunggu']),
 B('tirai','Pelindung leher','Carpini menulis bahwa leher dan tenggorokan ditutup kulit. Di sini kulit itu dilapisi lempeng, seperti pada zirah badannya. Bagian depan terbuka supaya mudah bernapas dan membidik.',F,'^kabuto_tirai'),
 B('pita','Pita tepi helm','Pita ini menyatukan ujung bawah semua bilah kubah. Helm Mongol yang tersimpan di Museum Met memang ada yang dihias emas, tetapi pola di sini dibuat sendiri.',P_,'^kabuto_pita'),
 B('kubah','Kubah helm','Bagian atas helm dibuat dari besi atau baja, menurut catatan Carpini. Bentuknya meruncing supaya pedang tergelincir ke samping.',T,'^kabuto_kubah'),
 B('topi','Topi kempa','Kempa adalah wol yang ditekan sampai padat. Topi ini memberi jarak antara kepala dan besi. Tidak ada contoh pasti untuk bentuknya.',P_,'^topi'),
 B('lempeng_kulit','Baris kulit keras','Baris merah ini dari kulit yang dikeraskan lalu dilapisi lak, sejenis pernis. Kulit lebih ringan dari besi. Selang seling warnanya pilihan pembuat model.',F,['^zirah__lamelar',{'y':[-.429,-.355]}],['^zirah__lamelar',{'y':[-.609,-.535]}]),
 B('lempeng','Lempeng lamelar','Carpini menyebut lempeng selebar jari dan sepanjang telapak dengan delapan lubang kecil, tersusun naik. Baris bawah menindih baris atas adalah tafsiran dari tulisan itu. Model ini memakai 818 lempeng.',T,'^zirah__lamelar'),
 B('kancing','Pengikat dada','Lidah kulit berpaku ini menutup belahan depan, jadi zirah bisa dipakai seperti mantel. Cara menutup yang pasti tidak diketahui.',P_,['^zirah__sabuk_kulit',{'ax':[0,.06],'z':[0,1]}],['^zirah__perunggu',{'ax':[0,.06],'z':[0,1]}]),
 B('tali_bahu','Tali bahu','Dua tali kulit lebar menahan zirah di bahu. Beratnya terbagi antara bahu dan sabuk di pinggang.',F,'^zirah__sabuk_kulit','^zirah__perunggu'),
 B('tepi','Tepi kulit','Pinggir zirah dibungkus kulit supaya lempeng tidak menggores jubah. Belahan depan dan belakang membuat rok zirah terbuka saat duduk di pelana.',F,'^zirah__bis','^zirah__lapisan'),
 B('bahu','Pelindung bahu','Lembar persegi ini digantung, tidak dijahit ke lengan. Saat lengan diangkat, lempengnya ikut bergeser. Ukuran dan bentuk persegi ini tafsiran, bukan salinan satu benda asli.',F,'^bahu_'),
 B('sabuk','Sabuk berhias','Sabuk kulit lebar dengan hiasan logam lazim dipakai orang Mongol. Dari sabuk inilah semua senjata digantung.',F,'^sabuk'),
 B('pedang','Pedang lengkung','Carpini mencatat pedang yang runcing, bermata satu, dan agak melengkung. Lengkungan membantu sabetan dari atas kuda.',T,'^pedang'),
 B('sarung','Sarung pedang','Sarung kayu berlapis kulit ini digantung pada dua tali. Posisinya miring supaya ujungnya tidak tersangkut kaki.',F,'^sarung','^gantungan'),
 B('busur','Busur majemuk','Majemuk berarti dari beberapa bahan. Intinya kayu, dilapisi tanduk di sisi dalam dan urat di punggung. Tanduk tahan ditekan dan urat tahan ditarik.',T,'^busur','^tarik'),
 B('wadah','Wadah busur','Wadah kulit ini menampung setengah busur yang talinya sudah terpasang. Hiasan bunganya buatan pembuat model.',F,'^wadah','^lidah_wadah'),
 B('panah','Anak panah','Ada tiga helai bulu di pangkalnya supaya terbangnya lurus. Mata besinya tajam di dua sisi. Prajurit membawa kikir kecil untuk mengasahnya.',T,'^panah','^tabung__(kayu|bulu_panah_|tali_merah|baja)'),
 B('tabung','Tabung panah','Tabung dari kulit kayu birka ditemukan di banyak makam masa Mongol. Satu contoh di Moskwa tingginya 67 cm. Panah disimpan dengan mata di atas.',T,'^tabung','^lidah_tabung'),
 B('selempang','Selempang','Selempang sutra mengikat jubah di pinggang. Sesudah zirah dipakai, bagian ini tidak terlihat lagi.',F,'^selempang'),
 B('lis_deel','Lis jubah','Tepi jubah diberi kain emas. Tepi kiri menindih yang kanan, lalu turun di sisi kanan badan.',F,['^deel(ketiak)?__brokat']),
 B('deel','Deel','Jubah panjang ini dipakai sehari-hari dan juga di bawah zirah. Kainnya bisa dari katun atau sutra. Lengan panjang di sini tafsiran, karena ada juga yang hanya sampai siku.',F,'^deel'),
 B('gutul','Gutul','Bot dari kulit atau kempa ini tingginya cukup untuk memasukkan ujung celana. Solnya tebal, tanpa hak. Ujung yang naik adalah tafsiran.',F,'^gutul'),
 B('celana','Celana wol','Celana longgar membuat lutut bebas menekuk di pelana. Ujungnya masuk ke bot.',F,'^celana'),
 B('baju','Kemeja sutra','Kemeja sutra dipakai sebagian prajurit. Serat sutra tidak mudah putus, jadi bisa membantu saat mencabut mata panah dari luka.',F,'^baju')]
def I(id,kat,nama,sebutan,jala,langkah,bahan,teks,k,az=.4,el=.1,**x): return dict(id='mongol_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=k,az=az,el=el)|x
INV=[
 I('kemeja','pakaian','Kemeja sutra dan celana','','^(baju|celana)__',1,'Sutra, wol','Lapisan dalam yang menghangatkan badan dan membantu saat mencabut mata panah dari luka.',F),
 I('gutul','pakaian','Sepatu bot','Gutul','^gutul__',2,'Kulit, kempa','Bot tinggi dengan sol wol padat, cocok untuk menunggang kuda di udara dingin.',F,.7,.15),
 I('deel','pakaian','Jubah dan selempang','Deel','^(deel(ketiak)?|selempang)__',3,'Sutra, benang emas','Jubah menyilang yang ditutup di sisi kanan, dengan rok lebar untuk menunggang kuda.',F,.3,.05),
 I('zirah','zirah','Zirah lamelar panjang','Khuyag','^zirah__',4,'Besi, kulit','Lempeng kecil yang diikat tali kulit. Belah di depan dan belakang supaya bisa dipakai di pelana.',F,.4,.06),
 I('bahu','zirah','Pelindung bahu','','^bahu_',5,'Besi, kulit','Sepasang lembar lamelar yang digantung di bahu dan mengikuti gerak lengan.',F,.6,.1),
 I('sabuk','zirah','Sabuk berhias','','^sabuk__',6,'Kulit, perunggu','Menahan sebagian berat zirah dan menjadi tempat menggantung semua senjata.',F,.3,.25),
 I('pedang','senjata','Pedang lengkung','','^pedang__',7,'Baja, kulit, perunggu','Pedang bermata satu untuk pertarungan jarak dekat, umumnya milik prajurit yang lebih kaya.',T,.25,.1,gulir=-.75),
 I('busur','senjata','Busur majemuk','','^busur__',8,'Kayu, tanduk, urat','Busur pendek dari beberapa bahan. Kecil, tetapi tenaganya besar dan mudah dipakai di atas kuda.',T,1.35,.05,gulir=.6),
 I('tabung','senjata','Tabung panah','','^tabung__',9,'Kulit kayu birka, tulang','Tabung berdasar lebar. Bulu panah terlindung di bawah dan mata panah siap dipilih di atas.',T,2.7,.12),
 I('topi','helm','Topi kempa','','^topi__',10,'Wol padat','Alas lembut di bawah helm. Bentuknya perkiraan karena jarang tersimpan.',P_,.5,.1),
 I('helm','helm','Helm berleher lamelar','','helm',11,'Besi, kulit, bulu kuda','Helm runcing dengan jambul dan tirai lempeng di leher. Wajah tetap terbuka untuk membidik.',F,.6,.1),
 I('panah','senjata','Anak panah','','^panah__',13,'Kayu, bulu, besi','Panah berbulu tiga dengan mata besi yang tajam di dua sisi.',T,1.2,.2,gulir=.6),
 I('wadah','senjata','Wadah busur','','^wadah__',8,'Kulit, perunggu','Wadah pipih yang menampung setengah busur dengan tali terpasang.',F,.2,.1)]
BANDING={'semua':dict(isi='Zirah lamelar lentur, jubah hangat, dan busur pendek untuk penunggang kuda.',kenapa='Pasukan Mongol banyak bergerak dan memanah dari pelana, jadi beratnya harus terbagi dan lengannya bebas.',t=13),
 'helm':dict(isi='Helm besi runcing berjambul dengan tirai lempeng di leher.',kenapa='Pukulan tergelincir di kubah, sedangkan wajah terbuka supaya mudah membidik.',t=11),
 'badan':dict(isi='Lempeng kecil besi dan kulit yang diikat menjadi baris dan bergerak seperti kain tebal.',kenapa='Satu lempeng rusak bisa diganti tanpa membuang seluruh zirah, dan roknya terbuka di pelana.',t=5),
 'perisai':dict(isi='Tidak ada perisai. Pemanah berkuda sering tidak membawanya.',kenapa='Memanah butuh dua tangan. Perisai lebih sering dipakai prajurit jalan kaki, seperti di gulungan lukisan Jepang.',t=13),
 'kaki':dict(isi='Bot kulit tinggi, dengan rok zirah sampai bawah lutut.',kenapa='Rok zirah jatuh di kiri dan kanan pelana, jadi paha terlindung tanpa pelindung kaki terpisah.',t=4),
 'senjata':dict(isi='Busur majemuk, tabung berisi panah, dan pedang lengkung.',kenapa='Busur dipakai dari jauh. Pedang baru dicabut saat musuh sudah dekat.',t=13)}
SUMBER=[
 dict(klaim='Ukuran lempeng, delapan lubang, tali kulit, susunan baris yang menumpuk naik, helm besi dengan kulit penutup leher, pedang melengkung, dan daftar senjata wajib yang tidak menyebut perisai.',judul='De Re Militari, Giovanni da Pian del Carpine tentang perang Mongol (1240-an)',url='https://deremilitari.org/2016/09/description-of-mongol-warfare-from-friar-john-of-plano-carpini/'),
 dict(klaim='Helm lamelar besi dan kulit. Uji karbon pada talinya menunjuk ke antara tahun 1271 dan 1431.',judul='Metropolitan Museum of Art, Lamellar Helmet 1999.158',url='https://www.metmuseum.org/art/collection/search/25112'),
 dict(klaim='Helm besi berhias emas dari Mongolia atau Tiongkok, 1350 sampai 1450, tinggi 19,1 cm dan garis tengah 21 cm.',judul='Metropolitan Museum of Art, Helmet 2005.270',url='https://www.metmuseum.org/art/collection/search/26917'),
 dict(klaim='Tabung panah kulit kayu birka setinggi 67 cm, dasarnya melebar, panah disimpan dengan mata di atas, digantung di sabuk.',judul='Museum Sejarah Negara Moskwa, tabung panah dari Belorechenskaya',url='https://nav.shm.ru/en/exhibits/1451/'),
 dict(klaim='Tabung panah kulit kayu birka berhias dan panah bermata besi dari makam pemanah di Altai, abad ke-13 sampai ke-15.',judul='Archaeology Magazine, Siberian William Tell',url='https://archaeology.org/issues/march-april-2017/digs-discoveries/trenches-siberia-medieval-quiver'),
 dict(klaim='Pasukan Mongol digambar berzirah cokelat seragam, banyak yang berjalan kaki di balik perisai. Beberapa sosok besar baru ditambahkan pada abad ke-18.',judul='Princeton, Thomas Conlan tentang Moko Shurai Ekotoba',url='https://tconlan.scholar.princeton.edu/document/41'),
 dict(klaim='Deel, sabuk berhias, bot bersol kempa, kemeja sutra prajurit, dan helm dengan pelindung leher serta jambul.',judul='World History Encyclopedia, Clothing in the Mongol Empire',url='https://www.worldhistory.org/article/1455/clothing-in-the-mongol-empire/'),
 dict(klaim='Busur majemuk Mongol memakai inti kayu, urat, dan tanduk, lalu dipakai memanah sambil berkuda dengan sanggurdi.',judul='The Silk Road 16 (2018), Rumschlag tentang busur Hun dan Mongol',url='https://edspace.american.edu/silkroadjournal/v16_2018_rumschlag/'),
 dict(klaim='Naskah sejarah bergambar masa Ilkhanat dari sekitar 1306 sampai 1317. Adegan perangnya dikerjakan beberapa pelukis dan kadang tidak teliti.',judul='Wikipedia, Jami al-tawarikh',url='https://en.wikipedia.org/wiki/Jami_al-Tawarikh')]
TUR=dict(t=11,henti=[['jambul','Kenapa ada bulu kuda di puncak?',[0,.27,0],.5,.1,.75],['pet','Kenapa pinggirannya mendongak?',[0,.03,.15],.35,.05,.55],['tirai','Kenapa lehernya ditutup lempeng?',[.10,-.08,-.03],1.35,.08,.7],['lempeng','Kenapa lempengnya kecil-kecil?',[.06,-.46,.12],.35,.05,.6],['tabung','Kenapa mata panahnya di atas?',[-.17,-.62,-.15],-2.2,.25,.9]])
Z=dict(id='mongol',nama='Penunggang kuda Mongol',tahun=1300,tempat='Mongolia dan Persia, sekitar 1280',peta=dict(w='mongol',x='Pemanah berkuda Kekaisaran Mongol dan Ilkhanat, sekitar 1280, dengan zirah lempeng kecil dan busur pendek.'),
 lambang='mongol ilkhanat helm jambul lamelar busur panah pedang lengkung kuda',pembuka='Penunggang kuda Mongol membawa zirah lentur, busur yang kuat, dan semua senjatanya tergantung di satu sabuk.',
 urut=URUT,ikut=IKUT,datang=DATANG,sembunyi={'braies':[.85,99],'baju':[3.05,99],'deelketiak':[4.02,99],'selempang':[4.05,99]},dekat=[[9.02,11.02]],ruang=[[0,.40,.16],[6,.46,.20],[9,.46,.24],[11,.46,.36],[11.5,.60,.42],[13,.62,.52]],lambat=[11.01,13],
 langkah=LANGKAH,bongkar=BONGKAR,bagian=BAGIAN,tur=TUR,inventaris=INV,banding=BANDING,sumber=SUMBER,bahan=BAHAN)
if __name__=='__main__': json.dump(Z,open('/home/claude/zirah/page/armours/mongol/armour.json','w'),ensure_ascii=False,separators=(',',':'))
