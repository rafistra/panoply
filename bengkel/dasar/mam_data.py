import json
T,F,P="terbukti","ditafsirkan","perkiraan"
L=lambda n,l,t,k,b:{"nama":n,"lapis":l,"teks":t,"keyakinan":k,"bantu":b}
S1='Bisa dipakai sendiri'
langkah=[{"nama":"Manekin","teks":"Ini penunggang kuda Mamluk, tentara inti Kesultanan Mesir dan Suriah. Orang Eropa zaman itu menyebut lawan Muslimnya Saracen, tetapi itu sebutan umum, bukan nama satu pasukan.","keyakinan":None},
L("Baju dan celana linen","linen","Pakaian dalam yang longgar. Celana lebar disebut sirwal, enak dipakai berkuda dan melindungi kulit dari gesekan pelana.",F,S1),
L("Sepatu bot kulit","khuff","Disebut khuff. Zirah Mamluk masa ini biasanya tidak menutup tulang kering, jadi bot tebal inilah pelindung kaki bawahnya. Kuning dipakai saat musim dingin, putih saat musim panas.",T,S1),
L("Baju rantai","zirh","Dipakai lewat kepala, lalu dirapikan. Panjang lengannya di sini perkiraan, karena sebagian besar tertutup lapisan di atasnya.",F,S1),
L("Mantel berisi","qaba","Mantel tebal berisi yang menumpuk di depan. Pita emas di lengan atas disebut tiraz. Buku latihan Mamluk menyebut lapisan berisi di antara rantai dan zirah lempeng; warna dan potongannya di sini tafsiran.",F,S1),
L("Jawshan","jawshan","Zirah dari lempeng kecil berjajar yang diikat tali sutra. Dibuka di depan, lalu dikunci dengan tali kulit. Lempengnya bisa besi, tanduk, atau kulit yang dikeraskan.",T,"Prajurit dilatih memakainya sendiri dengan cepat"),
L("Sabuk dan pedang","pedang","Sabuk berhias bulatan logam menandai pangkat tinggi. Pedang tergantung di kiri. Kebanyakan pedang masa ini masih lurus; bentuk agak melengkung seperti ini mulai muncul pada awal abad ke-14.",F,S1),
L("Busur dan tabung panah","tabung","Busur pendek ini tersusun dari tanduk, kayu, dan urat. Wadah busur di kiri dan panah di kanan. Bentuk kedua wadahnya perkiraan.",F,S1),
L("Topi kain","topi","Disebut kalautah, biasanya kuning atau merah. Di dalam helm sendiri ada lapisan empuk, jadi topi ini bantalan tambahan.",F,S1),
L("Helm berusuk","helm","Mengikuti helm Sultan al-Nasir Muhammad di museum Brussel, buatan antara 1310 dan 1341. Kerucutnya dua belas rusuk, pelindung hidungnya bisa digeser, dan tirai rantai menutup leher.",T,S1),
L("Mencabut pedang","cabut","Tangan kanan menyilang ke pinggang kiri dan menarik gagangnya ke depan. Buku latihan Mamluk juga menempatkan pedang di kiri.",F,None),
L("Perisai bundar","perisai","Disebut turs, dari kayu atau besi. Lengan kiri masuk ke tali, tangan memegang tali kedua di dekat tepi. Garis tengahnya di sini 60 cm, dan gambarnya rekaan.",F,None)]
bongkar=[{"nama":"Helm utuh","teks":"Geser slider untuk melihat susunan helm ini dari luar ke dalam.","keyakinan":None},
{"nama":"Tempat bulu","teks":"Dua tabung kecil di depan untuk menancapkan bulu hias. Bulunya sendiri sudah tidak ada, jadi tidak dimodelkan.","keyakinan":T},
{"nama":"Pelindung hidung","teks":"Batang baja yang bisa digeser naik dan turun lewat penjepit di dahi. Ujung bawahnya melebar seperti perisai kecil.","keyakinan":T},
{"nama":"Tirai rantai","teks":"Tergantung di tepi helm dan menutup pipi, leher, dan tengkuk. Umur rantai pada helm aslinya belum pasti.","keyakinan":F},
{"nama":"Batok dan lapisan dalam","teks":"Batok baja dengan pita bertulisan Arab berlapis emas pada aslinya. Di sini pitanya hanya sulur hias. Bentuk lapisan kainnya perkiraan.","keyakinan":F}]
B=lambda i,n,t,k,*kena:{"id":i,"nama":n,"teks":t,"keyakinan":k,"kena":[list(x) if isinstance(x,tuple) else [x] for x in kena]}
bagian=[
B("bulu","Tempat bulu","Bulu hias membuat pemakainya mudah dikenali di tengah debu dan keramaian.",F,"^kabuto_bulu"),
B("hidung","Pelindung hidung","Menahan tebasan mendatar ke wajah. Bisa dinaikkan, jadi pandangan tetap lapang saat memanah.",F,"^kabuto_hidung"),
B("puncak","Kancing puncak","Menutup titik temu semua rusuk di puncak helm.",F,"^kabuto_batok__emas"),
B("pita","Pita berhias","Pada helm aslinya berisi gelar sultan dalam tulisan Arab. Di model ini diganti sulur hias supaya tidak memalsukan tulisannya.",T,"^kabuto_batok__pita"),
B("batok","Batok kerucut","Bentuk runcing membuat pukulan dari atas tergelincir. Rusuknya menambah kaku tanpa menebalkan baja.",F,"^kabuto_batok"),
B("lapisan","Lapisan dalam","Memberi jarak antara baja dan kepala. Bentuknya di sini perkiraan.",P,"^kabuto_dalam"),
B("tirai","Tirai rantai","Melindungi leher tanpa mengunci kepala. Pemanah berkuda perlu menoleh ke samping dan ke belakang.",F,"^kabuto_tirai"),
B("topi","Topi kain","Menyerap keringat dan menjadi bantalan tambahan di bawah helm.",F,"^topi"),
B("tali_jawshan","Tali penutup","Zirahnya terbuka di depan, sehingga bisa dipakai tanpa bantuan orang lain.",F,("^jawshan__(kulit|emas)",{"z":[.05,1],"ax":[0,.085],"y":[-.64,-.29]})),
B("tali_bahu","Tali bahu","Menggantung badan zirah di pundak. Setelah sabuk dikencangkan, sebagian bebannya pindah ke pinggang.",F,"^jawshan__(kulit|emas)"),
B("lempeng_paha","Lempeng paha","Terbelah empat supaya bisa jatuh di kiri dan kanan pelana, dan menutup paha serta pinggul.",F,("^jawshan__(jawshan|merah)",{"y":[-2,-.645]})),
B("jawshan","Lempeng berjajar","Tiap lempeng menindih tetangganya, jadi pukulan ditahan dua lapis. Kalau ada yang rusak, cukup lempeng itu yang diganti.",F,"^jawshan"),
B("bahu","Lempeng bahu","Menggantung dari bahu dan diikat di atas siku. Ketiaknya tetap terbuka, supaya lengan bebas saat memanah.",T,"^bahu_"),
B("sabuk","Sabuk bulatan logam","Disebut hiyasa. Bahan dan hiasannya menunjukkan pangkat, sedangkan prajurit biasa memakai selempang kain.",T,"^hiyasa"),
B("gantungan","Tali gantungan","Dua tali membuat pedang tergantung miring di samping kuda, dan tidak terayun ke kaki.",F,"^gantungan"),
B("bilah","Bilah melengkung","Lengkungnya membantu mata pedang mengiris saat ditebaskan dari kuda yang berlari.",F,"^pedang__baja"),
B("palang","Palang pendek","Menahan pedang lawan supaya tidak meluncur ke tangan, tetapi cukup kecil agar tidak tersangkut.",F,("^pedang__emas",{"y":[.03,1]})),
B("gagang","Gagang","Kayu berbalut kulit untuk satu tangan, karena tangan lain memegang kendali atau perisai.",F,"^pedang__"),
B("sarung","Sarung pedang","Kayu berlapis kulit. Logam di mulut dan ujungnya menahan bagian yang paling cepat aus.",F,"^sarung"),
B("busur","Busur komposit","Tanduk menahan tekanan, urat menahan tarikan. Hasilnya busur pendek yang tetap kuat, dan mudah dipakai dari atas kuda.",T,"^busur"),
B("wadah","Wadah busur","Busurnya disimpan siap pakai, dengan tali terpasang. Bentuk wadah ini perkiraan.",P,"^wadah"),
B("panah","Tabung panah","Di pinggang kanan supaya mudah dijangkau tangan yang menarik tali busur. Bentuk dan jumlah panahnya perkiraan.",P,"^tabung"),
B("tiraz","Pita tiraz","Pita bertenun emas di lengan atas. Kain seperti ini diberikan penguasa, jadi menandai kedudukan pemakainya.",F,"^(qaba__tiraz|tirazlengan)"),
B("qaba","Mantel berisi","Lapisan tebal ini meredam benturan yang diteruskan lempeng, sekaligus memberi ganjalan supaya zirahnya tidak menekan badan.",F,"^qaba"),
B("rantai","Baju rantai","Menutup celah yang tidak dijangkau lempeng, terutama ketiak dan lengan bawah.",F,"^zirh"),
B("bot","Bot kulit","Kakinya dibiarkan ringan supaya leluasa mengendalikan kuda. Kekurangannya, tulang kering tidak terlindung logam.",F,"^khuff"),
B("linen","Pakaian linen","Menyerap keringat dan mencegah rantai menggesek kulit.",F,"^(sirwal|qamis)"),
B("tali_perisai","Tali pegangan","Satu tali untuk lengan, satu untuk tangan. Tali panjang di atasnya untuk menggantung perisai saat memanah.",F,"^perisai__(tali|kulit)"),
B("perisai","Perisai bundar","Bulat dan ringan supaya mudah dipindah dari sisi ke sisi kuda. Mukanya cembung agar panah dan pukulan tergelincir.",F,"^perisai")]
sumber=[
{"klaim":"Urutan pakai: baju rantai, lapisan berisi, lalu jawshan. Lempeng bahu tidak menutup ketiak dan diikat di atas siku. Prajurit dilatih memakainya sendiri. Pedang dan perisai di kiri.","judul":"The Mamluk Faris, terjemahan buku latihan","url":"http://the-mamluk-faris.blogspot.com/2005/06/know-your-weapons-know-your-enemy.html"},
{"klaim":"Zirah lempeng berjajar berpusat di badan. Baskom Baptistère de Saint Louis memperlihatkan zirah ini bersama helm bertirai rantai.","judul":"HAMA Association, zirah Mamluk","url":"https://hamaassociation.wordpress.com/2021/03/28/"},
{"klaim":"Helm al-Nasir Muhammad: dua belas rusuk, pelindung hidung geser, dua tempat bulu, tinggi 19 cm, 1,92 kg bersama rantainya.","judul":"Koregos, Mieke Van Raemdonck","url":"https://koregos.org/fr/mieke-van-raemdonck-un-casque-mamelouk-d-exception/"},
{"klaim":"Topi kuning atau merah, tiraz emas, bot kuning di musim dingin, sabuk bulatan logam, perisai kayu atau besi.","judul":"Ian Heath, prajurit Mamluk","url":"http://warfare.x10host.com/WRG/Middle_Ages_2-16-Mamluk-1366.htm"},
{"klaim":"Tulang kering tidak berzirah. Kebanyakan pedang yang tersisa lurus, yang melengkung muncul sejak awal abad ke-14.","judul":"Ian Heath, Mamluk berzirah","url":"http://warfare.6te.net/WRG/Middle_Ages_2-17-18-Mamluks_in_armour.htm"},
{"klaim":"Saracen adalah sebutan orang Eropa abad pertengahan untuk orang Muslim.","judul":"Wordorigins, Saracen","url":"https://www.wordorigins.org/big-list-entries/saracen"}]
json.dump({"judul":"Mamluk, sekitar 1300","info":"Penunggang kuda, disebut Saracen di Eropa","wilayah":"Mesir dan Suriah","langkah":langkah,"bongkar":bongkar,"sumber":sumber,"bagian":bagian},open('page/data/mamluk-1300.json','w'),ensure_ascii=False,indent=1)
