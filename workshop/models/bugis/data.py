# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/bugis'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Celana bergaris',0,'Celana longgar sampai bawah lutut, dari kain bergaris.','Penulis Prancis Nicolas Gervaise menyebut celana seperti ini pada 1688. Warna garisnya perkiraan kami.','Pakai celana',T),
L('Baju panjang',1,'Baju panjang berlengan sempit yang turun hampir sampai lutut.','Gervaise menggambarkan baju ini. Memakainya di bawah zirah adalah perkiraan kami.','Pakai baju',D),
L('Lamena',2,'Baju rantai kuningan dengan pelat di dada dan pinggul. Lamena adalah nama Bugis untuk baju zirah.','Rantai mengikuti gerak badan, sedangkan pelat menahan tusukan di depan.','Kenakan lamena',D),
L('Selempang lebar',3,'Kain lebar yang dililit di pinggang. Kedua ujungnya menjuntai sampai bawah lutut.','Selempang menahan zirah di pinggang dan menjadi tempat menyelipkan keris.','Lilitkan selempang',T),
L('Keris',4,'Keris bersarung emas yang diselipkan di sisi kanan.','Gervaise menulis bahwa orang Makassar memakainya di kanan. Bentuk hulunya tafsiran kami.','Selipkan kerisnya',D),
L('Ikat kepala',5,'Pita kain lebar yang diikat miring di atas rambut panjang.','Potret Arung Palakka, bangsawan Bugis abad ke-17, memperlihatkan ikat kepala seperti ini.','Ikat kain kepala',T),
L('Memegang tombak',6,'Tombak bermata daun yang lebar, dengan gagang merah.','Bentuk dan warna gagangnya mengikuti potret Arung Palakka. Panjang 200 cm perkiraan.','Ambil tombak',D),
L('Perisai rotan',7,'Perisai bundar ringan dari anyaman rotan.','Gervaise menyebut perisai anyaman yang ringan. Ukurannya perkiraan kami.','Angkat perisai',D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('rambut','Rambut panjang','Gervaise dan potret Arung Palakka sama-sama memperlihatkan rambut panjang.',T,'^rambut'),
b('simpul','Ujung ikat kepala','Dua ujung kain yang tegak di atas dahi. Bentuknya mengikuti potret.',D,'^ikat__kain_simpul'),
b('ikat','Ikat kepala','Kain putih bergaris merah. Teks lama juga menyebut helm, tetapi tidak menjelaskan bentuknya.',T,'^ikat'),
b('tembaga','Bilah tembaga','Bilah sepanjang kira-kira 24 cm di tepi kanan bukaan. Cara menutupnya tafsiran kami.',D,'^pelat__tembaga'),
b('cincin','Cincin pengikat','Setiap pelat diikat ke rantai di kanan dan kirinya.',D,'^pelat__cincin'),
b('pelat','Pelat kuningan','Ada 42 pelat di dada dan 8 di pinggul. Jumlahnya mengikuti lamena di museum Leiden.',T,'^pelat'),
b('rantai','Rantai kuningan','Bagian punggung tidak terlihat di foto museum, jadi punggung dari rantai polos adalah perkiraan.',D,'^zirah'),
b('ujung','Ujung selempang','Dua ujung lebar yang menjuntai sampai bawah lutut. Polanya perkiraan kami.',T,'^selempang__ujung_selempang'),
b('selempang','Selempang','Menutup pita rantai polos di antara pelat dada dan pelat pinggul.',T,'^selempang'),
b('keris','Keris','Hulu dan sarung emas menunjukkan kedudukan pemakainya. Panjangnya kira-kira 49 cm.',D,'^keris'),
b('baju','Baju panjang','Lengannya sempit sampai pergelangan. Bagian depannya terbelah supaya kaki bebas melangkah.',D,'^baju'),
b('celana','Celana bergaris','Betis dan kaki dibiarkan telanjang.',T,'^celana'),
b('mata','Mata tombak','Berbentuk daun lebar, seperti di potret.',D,'^tombak__(besi_tombak|rotan)'),
b('tombak','Gagang tombak','Kayu yang dicat merah.',D,'^tombak'),
b('pegangan','Pegangan perisai','Sisi dalam perisai tidak dijelaskan di sumber lama, jadi tali ini perkiraan.',K,'^perisai__tali_pegangan'),
b('perisai','Perisai rotan','Rotan melingkar dari tengah ke tepi dan diikat dengan bilah tipis.',D,'^perisai')]
tur=dict(t=6,henti=[['pelat','Kenapa pelatnya hanya di depan?',[0,-.40,.17],.30,.05,.75,'Foto museumnya hanya memperlihatkan sisi depan. Punggung dari rantai polos adalah perkiraan kami.'],['keris','Kenapa kerisnya di kanan?',[-.16,-.62,.12],-.75,.05,.60,'Begitulah yang ditulis Gervaise tentang orang Makassar. Di Jawa, keris biasanya diselipkan di punggung.'],['ikat','Kenapa tidak memakai helm?',[0,.06,.08],.45,.08,.50],['selempang','Kenapa selempangnya selebar itu?',[0,-.70,.15],.40,.05,.80]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='bugis_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('celana','pakaian','Celana bergaris Bugis','','^celana__',1,'Katun atau sutra','Celana longgar sampai bawah lutut.',T,.30,.05),
iv('baju','pakaian','Baju panjang Bugis','','^baju__',2,'Katun','Baju panjang berlengan sempit, terbelah di depan.',D,.30,.05),
iv('lamena','zirah','Lamena','waju lamena','^(zirah|pelat)__',3,'Kuningan, tembaga','Baju rantai dengan 50 pelat kuningan, mengikuti lamena di museum Leiden.',D,.30,.05),
iv('selempang','pakaian','Selempang lebar','','^selempang__',4,'Sutra','Lilitan lebar dengan dua ujung yang menjuntai.',T,.40,.05),
iv('keris','senjata','Keris Bugis','','^keris__',5,'Besi, emas','Keris bersarung emas di sisi kanan.',D,-.70,.10),
iv('ikat','helm','Ikat kepala Bugis','','^ikat__',6,'Katun','Pita kain lebar yang diikat miring, dengan dua ujung tegak.',T,.40,.10),
iv('tombak','senjata','Tombak Bugis','','^tombak__',7,'Kayu, besi','Tombak bermata daun lebar dengan gagang merah.',D,.3,.05,gulir=.6),
iv('perisai','senjata','Perisai rotan Bugis','','^perisai__',8,'Rotan','Perisai bundar bergaris tengah 70 cm. Ukurannya perkiraan.',D,.50,.05)]
banding=dict(
 semua=dict(isi='Bangsawan Bugis-Makassar di Sulawesi Selatan, sekitar tahun 1670.',kenapa='Saat itu Perang Makassar baru selesai. Pakaiannya dari catatan abad ke-17, sedangkan bentuk zirahnya dari benda yang lebih muda atau tidak bertanggal.',t=8),
 helm=dict(isi='Ikat kepala kain di atas rambut panjang.',kenapa='Sumber lama menyebut helm, tetapi tidak menjelaskan bentuknya. Kami tidak mau menebak.',t=6),
 badan=dict(isi='Baju rantai kuningan dengan pelat kecil di dada dan pinggul.',kenapa='Kuningan tidak berkarat di udara laut yang lembap.',t=3),
 perisai=dict(isi='Perisai bundar ringan dari anyaman rotan.',kenapa='Rotan liat dan ringan, jadi perisainya mudah digerakkan.',t=8),
 kaki=dict(isi='Celana selutut dan kaki telanjang.',kenapa='Pakaian ini cocok untuk udara panas dan untuk bertempur di perahu.',t=2),
 senjata=dict(isi='Tombak dan keris.',kenapa='Tombak dipakai lebih dulu, keris untuk jarak dekat.',t=7))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Bentuk lamena: 65 x 45,5 cm, susunan pelat, dan bilah tembaga (Leiden 522-1, lewat salinan foto).','Bugis Battle Armor, Wilwatikta Museum','http://wilwatiktamuseum.blogspot.com/2012/03/bugis-battle-armor.html'),
S('Pembanding: baju rantai dan pelat kuningan dari Sulawesi, abad ke-18.','Victoria and Albert Museum, IS.3-1952','https://collections.vam.ac.uk/item/O471445/'),
S('Baju panjang, celana bergaris, selempang lebar, keris di kanan, dan perisai anyaman.','N. Gervaise, An Historical Description of the Kingdom of Macasar (1688, terjemahan 1701)','https://archive.org/details/b3299784x'),
S('Rambut panjang, ikat kepala, dan tombak bermata daun.','Potret Arung Palakka, abad ke-17','https://commons.wikimedia.org/wiki/File:Radja_Palacca_(AMH-6157-NA).jpg'),
S('Baju zirah dan cara berperang di Sulawesi Selatan.','L. Y. Andaya, Nature of War and Peace among the Bugis-Makassar People (2004)','https://www.oxis.org/downloads/andaya-leonard/andaya-2004.pdf'),
S('Keris Bugis bersarung emas.','Roots, National Heritage Board Singapura','https://www.roots.gov.sg/Collection-Landing/listing/1079603')]
z=dict(id='bugis',nama='Bangsawan Bugis',tahun=1670,tempat='Sulawesi Selatan, sekitar 1670',sub='Sulawesi Selatan',
 peta=dict(w='nusantara',x='Bangsawan Bugis-Makassar sesudah Perang Makassar, dengan lamena kuningan, keris, tombak, dan perisai rotan.'),
 lambang='bugis makassar sulawesi gowa bone arung palakka lamena baju rantai mail plate pelat kuningan brass keris kris ikat kepala headcloth tombak spear perisai rotan rattan shield asia tenggara southeast asia indonesia',
 pembuka='Pakaiannya mengikuti catatan dan gambar abad ke-17. Bentuk zirahnya mengikuti benda museum yang lebih muda atau tidak bertanggal.',
 bahan=B,urut=['celana','baju','zirah','selempang','keris','ikat','tombak','perisai'],ikut=dict(rambut='celana',pelat='zirah'),tunda=['perisai'],
 datang=dict(celana=[0,-.15,.10,1.12],rambut=[0,.02,0,1.02],baju=[0,.34,.04,1.08],zirah=[0,.45,.06,1.08],pelat=[0,.45,.06,1.08],selempang=[0,0,.24,1.12],keris=[-.05,.24,.12,1],ikat=[0,.22,.02,1.05],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(braies=[.98,99],tubuh=[1.98,99]),dekat=[[5.02,6.02]],ruang=[[0,.45,.16],[6.4,.58,.42]],
 langkah=langkah,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/bugis/armour.json','w'),ensure_ascii=False)
