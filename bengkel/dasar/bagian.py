import json,re
T,F,P="terbukti","ditafsirkan","perkiraan"
B=lambda i,n,t,k,*kena:{"id":i,"nama":n,"teks":t,"keyakinan":k,"kena":[list(x) if isinstance(x,tuple) else [x] for x in kena]}
# kena: [pola nama, batas {y,z,ax: [min,max]} dalam koordinat bagian]; aturan pertama yang cocok dipakai
K=[
 B("celah","Celah mata","Sengaja sempit supaya ujung senjata sulit masuk. Akibatnya pandangan ke bawah hampir hilang. Di model ini tingginya 13 mm.",F,("^(muka_|salib|bantalan)",{"y":[.158,.183],"z":[.085,9],"ax":[.0,.085]})),
 B("lubang","Lubang salib","Tempat ujung rantai pengaman dikunci. Lubang di bagian muka juga membantu bernapas, walau helm seperti ini tetap cepat panas.",F,("^muka_bawah",{"y":[.045,.118],"ax":[.062,.112],"z":[.03,.12]})),
 B("puncak","Puncak datar","Permukaan datar tidak menyimpangkan pukulan dari atas. Gambar sezaman memperlihatkan helm terbelah, dan bentuk sesudahnya dibuat melengkung.",T,"^(tutup|paku_tutup)"),
 B("salib","Salib penguat","Menutup sambungan pelat muka sekaligus menebalkan sisi yang menghadap lawan. Contoh lain memakai palang besi dengan guna yang sama.",F,"^(salib|paku_list)"),
 B("muka","Pelat muka","Pelat depan menindih pelat belakang, jadi tepi sambungannya tidak menghadap lawan.",F,"^muka_"),
 B("belakang","Pelat belakang","Badan helm disusun dari beberapa pelat yang dipaku, bukan satu lembar. Lembar besi besar sulit ditempa utuh.",F,"^(belakang_|paku_sabuk|paku_samping)"),
 B("bantalan","Bantalan dalam","Memberi jarak antara baja dan kepala. Lapisan seperti ini bisa disetel dengan tali supaya celahnya tepat di depan mata.",T,"^(bantalan|pita_kulit|paku_lapisan)"),
 B("rantai","Rantai pengaman","Helm sering dilepas di tengah pertempuran supaya bisa melihat. Rantai ke sabuk menjaganya tidak hilang.",F,"^rantai$"),
 B("tudung","Tudung rantai","Menutup leher dan rahang, celah yang tidak terjangkau helm. Bahannya rantai karena leher harus tetap bisa menoleh.",F,"^tudung_rantai"),
 B("topi_baja","Topi baja kecil","Lapisan cadangan. Saat helm besar dilepas supaya bisa bernapas dan melihat, kepala masih terlindung baja.",F,"^topi_baja"),
 B("topi_kain","Topi kain berisi","Meredam pukulan dan membuat helm tidak goyah. Tanpa kain ini, logam langsung membentur tengkorak.",T,"^topi_kain"),
 B("belahan","Belahan jubah","Terbuka di depan dan belakang supaya kainnya jatuh di kiri dan kanan pelana saat berkuda.",T,("^jubah",{"y":[-2,-.92],"ax":[0,.055]})),
 B("jubah","Jubah luar","Gunanya masih diperdebatkan. Dugaan umum: menahan panas dan hujan, serta menampilkan lambang karena wajahnya tertutup helm.",F,"^jubah"),
 B("sabuk","Sabuk pinggang","Dikencangkan setelah lengan diangkat, sehingga sebagian berat baju rantai pindah dari bahu ke pinggul.",T,"^sabuk$"),
 B("sabuk_pedang","Sabuk pedang","Melilit sarung di dua titik, jadi pedang tergantung miring dan tidak menghalangi kaki.",T,"^(sabuk_pedang|sarung_tali)"),
 B("baju_rantai","Baju rantai","Cincin yang saling mengait menahan mata pedang tetapi tetap lentur. Kelemahannya benturan tetap terasa, sehingga perlu kain tebal di bawahnya.",T,"^baju_rantai"),
 B("gambeson","Gambeson","Meredam benturan yang lolos dari rantai. Jahitan tegaknya menjaga isian tidak menggumpal ke bawah.",F,"^gambeson"),
 B("telapak","Telapak kulit","Kulit lebih mudah menggenggam gagang daripada cincin besi. Celahnya untuk mengeluarkan tangan tanpa melepas baju.",T,"^telapak"),
 B("sarung_tangan","Mitten rantai","Jari disatukan karena satu kantong lebih mudah dibuat daripada lima jari dari cincin besi. Jari yang rapat juga saling melindungi.",F,"^sarung_tangan"),
 B("celana","Celana rantai","Kaki penunggang kuda sejajar dengan senjata prajurit pejalan kaki, jadi ditutup sampai ke telapak.",F,"^celana_rantai"),
 B("ikat","Ikatan lutut","Menahan berat rantai di bawah lutut, supaya tidak melorot ke mata kaki.",T,"^ikat_lutut"),
 B("braies","Braies","Celana linen longgar dengan tali pinggang. Celana rantai digantung di sini, karena tidak punya pinggang sendiri.",T,"^braies"),
 B("bilah","Alur bilah","Alur di tengah meringankan pedang tanpa banyak mengurangi kekuatannya. Sebutan alur darah itu keliru.",T,"^pedang_bilah"),
 B("palang","Palang pedang","Mencegah pedang lawan meluncur di sepanjang bilah sampai mengenai tangan.",T,("^pedang_logam",{"y":[.03,1]})),
 B("hulu","Hulu roda","Pemberat di ujung gagang untuk mengimbangi bilah, jadi pedang lebih mudah dikendalikan.",T,"^pedang_logam"),
 B("gagang","Gagang","Kayu berbalut kulit supaya tidak licin. Panjangnya hanya untuk satu tangan, karena tangan lain memegang perisai.",F,"^pedang_gagang"),
 B("sarung","Sarung pedang","Dua bilah kayu berlapis kulit. Logam di mulut dan ujungnya menahan bagian yang paling cepat rusak.",F,"^sarung_"),
 B("tali_perisai","Tali pegangan","Tali pendek untuk lengan dan tangan saat bertempur. Tali panjang di atasnya untuk menggantung perisai di leher.",T,"^perisai_(tali|belakang)"),
 B("perisai","Muka perisai","Melengkung supaya pukulan cenderung tergelincir dan sisi badan ikut tertutup. Lambang di sini rekaan.",F,"^perisai_"),
]
S=[
 B("tanduk","Tanduk kuwagata","Membuat pemakainya terlihat dan dikenali dari jauh, terutama perwira. Tipis dan ringan, bukan untuk menahan pukulan.",F,"^kabuto_tanduk"),
 B("tehen","Lubang puncak","Dulu gelung rambut berbalut eboshi dikeluarkan lewat lubang ini supaya helm tidak goyah. Kemudian lubangnya dipertahankan untuk udara.",F,("^kabuto_hias",{"y":[.168,1]})),
 B("shinodare","Bilah hias batok","Bilah berlapis emas di sisi depan. Terutama hiasan, dan menandai arah muka helm.",F,"^kabuto_hias"),
 B("batok","Batok berpaku","Paku menyatukan pelat-pelat besi menjadi satu batok. Kepalanya dibiarkan menonjol, sehingga disebut helm bintang.",T,"^kabuto_batok"),
 B("visor","Pelindung dahi","Menahan tebasan ke dahi dan menaungi mata, tanpa menutup wajah yang dipakai membidik.",F,"^kabuto_visor"),
 B("fukigaeshi","Lipatan fukigaeshi","Ujung pelindung leher dilipat keluar untuk melindungi tali anyamannya dari tebasan ke bawah.",T,"^kabuto_shikoro__(egawa|emas)"),
 B("shikoro","Pelindung leher","Lima baris yang melebar menutup leher dan tengkuk. Karena tidak menempel, kepala tetap bisa menoleh saat memanah.",F,"^kabuto_shikoro"),
 B("tali_dagu","Tali dagu","Menahan helm yang berat supaya tidak bergeser saat kuda berlari dan kepala menoleh.",F,"^kabuto_dalam__tali"),
 B("lapisan","Lapisan dalam","Kain yang memberi jarak antara besi dan kepala. Bentuknya di model ini perkiraan.",P,"^kabuto_dalam"),
 B("eboshi","Eboshi","Topi kain yang wajib dipakai pria dewasa saat itu, juga di bawah helm. Ikat kepala putih menahannya dan menyerap keringat.",F,"^eboshi"),
 B("shoji","Pelat tegak bahu","Berdiri di tali bahu supaya tepi pelindung bahu tidak membentur leher saat lengan bergerak.",F,("^do__(egawa|emas)",{"y":[-.135,1],"ax":[0,.092]})),
 B("tsurubashiri","Kulit muka zirah","Disebut tsurubashiri. Permukaan sisik kasar bisa menyangkut tali busur, jadi muka zirah ditutup kulit halus.",T,("^do__(egawa|emas)",{"y":[-1,-.288],"z":[0,1]})),
 B("dada_atas","Pelat dada dan punggung","Pelat utuh di tepi atas. Bagian ini menerima tarikan tali bahu, jadi tidak dibuat dari sisik.",F,("^do__(egawa|emas)",{"y":[-.288,-.225]}),("^do__(egawa|emas)",{"y":[-.27,-.17],"z":[-1,-.13]})),
 B("tali_bahu","Tali bahu","Menggantung badan zirah di pundak. Saat berkuda, sebagian besar bebannya pindah ke pelana.",F,"^do__(egawa|emas)"),
 B("agemaki","Simpul punggung","Disebut agemaki. Tali belakang pelindung bahu diikat di sini supaya pelatnya tidak terlempar ke depan.",F,("^do__tali",{"z":[-1,-.10]})),
 B("pengikat","Pengikat bahu","Tali dan kancing yang menyambung tali bahu ke pelat dada, supaya zirah bisa dibuka saat dipakai.",F,"^do__tali"),
 B("hishinui","Jahitan silang merah","Baris terbawah tidak menggantung baris lain. Talinya dikunci dengan jahitan silang supaya tidak terurai.",F,("^(do|waidate)__sane",{"y":[-2,-.946]})),
 B("rok","Rok empat panel","Terbelah empat supaya bisa jatuh di sekeliling pelana dan menutup paha. Saat berjalan, celah di antaranya menjadi titik lemah.",F,("^(do|waidate)__sane",{"y":[-2,-.605]})),
 B("sisik","Sisik beranyam","Sisik besi dan kulit bisa diselang-seling: kuat tetapi tidak terlalu berat. Pernisnya melindungi dari udara lembap.",T,"^do__sane"),
 B("waidate","Waidate","Badan zirah berbentuk huruf C yang terbuka di kanan. Pelat terpisah ini menutup celahnya, dan dipakai lebih dulu.",T,"^waidate"),
 B("sode","Pelindung bahu","Disebut ōsode. Pemanah tidak bisa memegang perisai, jadi perisainya digantung di bahu dan kedua tangan bebas.",T,"^sode_"),
 B("sendan","Pelat dada kanan","Disebut sendan-no-ita. Bersisik supaya bisa menekuk saat lengan kanan menarik tali busur.",T,("^dada",{"x":[-1,0]})),
 B("kyubi","Pelat dada kiri","Disebut kyūbi-no-ita. Pelat utuh, karena sisi kiri menghadap lawan dan terbuka saat memanah.",T,"^dada"),
 B("kote","Pelindung lengan","Pelat dijahit pada lengan kain supaya siku tetap lentur. Lengan kiri didahulukan karena memegang busur dan menghadap lawan.",T,"^kote"),
 B("suneate","Pelindung tulang kering","Tiga pelat besi di sisi depan saja. Betis dibiarkan terbuka karena menempel ke badan kuda.",F,"^suneate"),
 B("sepatu","Sepatu bulu","Sepatu kulit berbulu untuk penunggang kuda, dipakai samurai berpangkat. Zaman berikutnya orang lebih memilih sandal jerami.",F,"^sepatu"),
 B("kerah","Hitatare zirah","Baju kain yang dibuat khusus untuk di bawah zirah. Lengannya ramping dan celananya diikat supaya tidak tersangkut.",T,"^hitatare"),
 B("braies","Kain dalam","Manekin memakai kain dalam yang sama dengan ksatria supaya mudah dibandingkan. Samurai memakai pakaian dalam yang berbeda.",P,"^braies"),
 B("gantungan","Tali gantungan","Tachi digantung pada dua tali di pinggang, bukan diselipkan ke sabuk, supaya bebas berayun saat berkuda.",T,("^tachi__tali",{"z":[-1,.155]})),
 B("gagang","Gagang tachi","Dililit tali supaya tidak licin. Di atas kuda, tachi biasanya diayunkan dengan satu tangan.",F,"^tachi__(tali|putih)",("^tachi__emas",{"z":[.17,1]})),
 B("tachi","Tachi","Tergantung dengan sisi tajam ke bawah. Lengkungnya mengikuti gerak menarik pedang ke atas dari sisi pinggang.",F,"^tachi"),
 B("bulu","Bulu panah","Tiga helai bulu membuat panah tetap lurus saat terbang.",F,"__bulu_panah"),
 B("ebira","Ebira","Panah berdiri dengan bulu di atas, di sisi kanan belakang. Tangan kanan mengambilnya tanpa melewati pelindung bahu.",F,"^ebira"),
 B("pegangan","Pegangan di bawah tengah","Alasannya diperdebatkan: untuk di atas kuda, menembak sambil berlutut, atau mengurangi getaran. Bentuk ini sudah ada sejak abad ke-3.",F,("^yumi",{"y":[-.09,.09]})),
 B("rotan","Lilitan rotan","Busurnya lapisan kayu dan bambu yang direkatkan. Lilitan rotan memperkuatnya supaya tidak terlepas saat ditarik.",T,"^yumi__rotan"),
 B("yumi","Yumi","Kayu dan bambu tidak bisa ditekuk terlalu dalam. Supaya kuat tanpa patah, busurnya dibuat panjang, lebih dari dua meter.",T,"^yumi"),
 B("panah","Panah","Batang bambu ringan dan lurus. Panjangnya mengikuti tarikan yumi yang melewati telinga.",F,"^panah"),
]
SK=[{"klaim":"Puncak datar membuat helm lebih rentan, dan gambar sezaman menunjukkan helm terbelah pukulan. Lubang di pelat muka memudahkan bernapas.","judul":"myArmoury, The Great Helm","url":"https://myarmoury.com/feature_spot_ghelm.html"},
 {"klaim":"Lapisan dalam helm bisa disetel dengan tali supaya mata sejajar dengan celahnya.","judul":"Medieval Helmets, How To Keep Your Head In A Fight","url":"https://www.everand.com/article/559961097/Medieval-Helmets-How-To-Keep-Your-Head-In-A-Fight"},
 {"klaim":"Guna jubah luar tidak pasti. Banyak yang polos, terbelah di depan dan belakang.","judul":"World History Encyclopedia, zirah ksatria Inggris","url":"https://www.worldhistory.org/article/1244/the-armour-of-an-english-medieval-knight/"},
 {"klaim":"Jubah luar melindungi dari matahari dan menampilkan lambang.","judul":"Wikipedia, Surcoat","url":"https://en.wikipedia.org/wiki/Surcoat"},
 {"klaim":"Alur bilah meringankan tanpa melemahkan, tidak ada hubungannya dengan darah.","judul":"myArmoury, Understanding Blade Properties","url":"https://myarmoury.com/feature_properties.php"},
 {"klaim":"Guna palang, hulu, dan gagang pedang.","judul":"Museum of World Treasures, Parts of a Medieval Sword","url":"https://worldtreasures.org/assets/uploads/documents/Parts_of_a_Medieval_Sword.pdf"}]
SS=[{"klaim":"Fukigaeshi melindungi tali anyaman dari tebasan ke bawah.","judul":"Anthony Bryant, Sengoku Daimyo, bab helm","url":"https://www.sengokudaimyo.com/katchu-katchuch08"},
 {"klaim":"Lubang puncak dulu untuk gelung rambut berbalut eboshi, kemudian untuk udara.","judul":"Romance of Men, Tenpen no Ana","url":"https://romanceofmen.com/pages/tenpen-no-ana-of-samurai-armor"},
 {"klaim":"Sisik besi dan kulit diselang-seling untuk menyeimbangkan ringan dan kuat, lalu dilapisi pernis. Tali belakang pelindung bahu melewati cincin di tali bahu.","judul":"Museum Nasional Kyoto, panduan zirah","url":"https://www.kyohaku.go.jp/eng/learn/assets/guides/2025_armor_guide_en.pdf"},
 {"klaim":"Rotan memperkuat busur berlapis. Pegangan di bawah tengah sudah tercatat sejak abad ke-3.","judul":"Wikipedia, Yumi","url":"https://en.wikipedia.org/wiki/Yumi"},
 {"klaim":"Beberapa teori tentang bentuk yumi yang tidak simetris.","judul":"Bow International, Building the yumi bow","url":"https://bow-international.com/?p=6776"},
 {"klaim":"Kayu dan bambu tidak bisa ditekuk dalam, jadi busur kuat harus panjang.","judul":"Gunbai, Yumi","url":"https://gunbai-militaryhistory.blogspot.com/2017/07/yumi-japanese-bow.html"}]
for f,bg,sm in(('ksatria-1310',K,SK),('samurai-1300',S,SS)):
    p=f'page/data/{f}.json'; D=json.load(open(p)); D['bagian']=bg; D['sumber']=[x for x in D['sumber'] if x['klaim'] not in [y['klaim'] for y in sm]]; i=len(D['sumber'])-1; D['sumber'][i:i]=sm
    for x in D['langkah']:
        if x.get('lapis')=='helm' and 'samurai' in f: x['teks']="Helm berpaku menonjol. Lima baris pelindung lehernya melebar, dan ujung depannya dilipat keluar untuk melindungi tali anyamannya. Wajahnya terbuka supaya leluasa membidik."
        if x.get('lapis')=='yumi': x['teks']="Yumi, busur sekitar 2,2 meter yang dipegang di bawah titik tengah. Bagian bawahnya pendek, tetapi alasannya masih diperdebatkan. Inilah senjata utamanya, bukan pedang."
    if 'samurai' in f: D['langkah'][0]['teks']="Ini ō-yoroi dari akhir zaman Kamakura, zirah besar samurai berpangkat tinggi yang bertempur sebagai pemanah berkuda. Ketuk zirahnya untuk tahu alasan tiap bagian."
    else: D['langkah'][0]['teks']="Ksatria ini dipasangi dari kaki ke kepala, karena bagian bawah sulit dijangkau setelah badan tertutup. Ketuk zirahnya untuk tahu alasan tiap bagian."
    json.dump(D,open(p,'w'),ensure_ascii=False,indent=1); print(f,len(bg),max(len(b['teks']) for b in bg))
