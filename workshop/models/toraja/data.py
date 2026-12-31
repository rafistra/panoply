# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/toraja'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='toraja_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); H=lambda isi,kenapa,t:dict(isi=isi,kenapa=kenapa,t=t)
langkah=[
L('Celana pendek',0,'Celana longgar sampai sekitar lutut. Kaki dibiarkan telanjang.','Bentuknya terlihat di foto. Foto itu hitam putih, jadi warnanya perkiraan kami.','Pakai celana',T),
L('Ikat pinggang kain',1,'Kain lebar yang dililit beberapa kali di pinggang.','Di foto, ujung baju zirah jatuh di luar lilitan ini. Jadi kain dipakai lebih dulu.','Lilitkan kain',T),
L('Baju zirah serat dan kerang',2,'Rompi kaku dari tali serat, bertepi kain merah, dengan cakram kerang putih.','Bukaannya di depan. Museum mencatat bahwa baju ini pernah dipajang terbalik.','Kenakan bajunya',T),
L('Topi perang berjambul',3,'Topi rotan berbentuk kerucut, dengan papan lukis dan deretan bulu di puncaknya.','Topi aslinya tersimpan di museum yang sama. Kami mencocokkannya sendiri dengan topi di foto.','Pasang topinya',T),
L('Memegang tombak',4,'Tombak kayu bermata besi panjang, kira-kira 200 cm.','Tombaknya ada di foto, tetapi matanya kabur. Bentuk matanya mengikuti tombak lain dari koleksi yang sama.','Pegang tombaknya',D),
L('Perisai kayu berlukis',5,'Papan kayu 75 kali 35 cm, dilukis hitam, jingga, kuning, dan putih.','Di belakangnya ada satu gagang tegak, jadi perisai ini mudah digerakkan.','Angkat perisainya',T)]
bongkar=[dict(nama='Topi utuh',teks='Geser untuk melihat susunan topi ini dari luar ke dalam.'),
dict(nama='Deretan bulu',teks='Bulu hitam, cokelat, dan putih di belakang papan jambul.',keyakinan=D),
dict(nama='Papan jambul',teks='Papan lukis yang condong ke belakang kira-kira 45 derajat.',keyakinan=T),
dict(nama='Bilah lukis',teks='Dua bilah yang turun dari puncak ke pinggiran.',keyakinan=T),
dict(nama='Topi rotan',teks='Kerucut rotan dengan ban bergaris hitam, putih, dan merah.',keyakinan=T)]
bagian=[
b('papan','Papan jambul','Papan sempit yang condong ke belakang, dilukis pola silang dan segi tiga.',T,'^kabuto_jambul'),
b('bulu','Deretan bulu','Bulu hitam, cokelat, dan putih di belakang papan. Jenis burungnya belum pasti.',D,'^kabuto_bulu'),
b('bilah','Bilah lukis','Dua bilah turun dari puncak ke pinggiran kiri dan kanan, berpola kotak dan silang.',T,'^kabuto_bilah'),
b('topi','Topi rotan','Rotan dililit mendatar sampai membentuk kerucut tumpul. Ban bergaris menahannya di kepala.',T,'^kabuto_topi'),
b('cakram','Cakram kerang','Setiap cakram dijepit pasak tanduk di tengahnya. Museum menulis bahwa fungsi pastinya tidak diketahui.',T,'^baju__(kerang|pasak)'),
b('bulupunggung','Bulu di punggung','Baju aslinya punya sisa bulu di bagian ini. Jenis binatangnya belum pasti, dan susunan cakramnya mengikuti baju Toraja lain.',D,'^baju__bulu_gelap'),
b('ban','Ban kulit bawah','Ban kulit cokelat kemerahan di tepi bawah punggung, dijahit dengan rotan.',T,'^baju__kulit_ban'),
b('tepi','Tepi kain merah','Kain merah menutup semua tepi baju. Jahitannya memakai bilah rotan kuning.',T,'^baju__(kain_merah|benang_rotan)'),
b('baju','Baju serat','Tali serat dianyam rapat sampai kaku. Ini bukan baju kulit kerbau.',T,'^baju__serat'),
b('ikat','Ikat pinggang','Lilitannya tebal dan berkerut mendatar. Warnanya perkiraan.',T,'^ikat'),
b('celana','Celana pendek','Potongannya longgar, jadi kaki bebas bergerak.',T,'^celana'),
b('mata','Mata tombak','Mata besi panjang berbentuk daun dengan ikatan rotan.',D,'^tombak__(besi_tombak|rotan)'),
b('tombak','Gagang tombak','Kayu gelap yang lurus. Tiga tombak di koleksi ini panjangnya 184 sampai 210 cm.',T,'^tombak'),
b('gagang','Gagang perisai','Satu batang kayu tegak di tengah sisi belakang.',T,'^perisai__gagang_perisai'),
b('perisai','Perisai berlukis','Ada dua roset, bentuk tanduk kerbau, silang, dan orang bertombak. Kami tidak menebak maknanya.',T,'^perisai')]
tur=dict(t=5,henti=[['papan','Kenapa topinya setinggi itu?',[0,.24,-.05],.9,.12,.62,'Papan dan bulu membuat pemakainya tampak lebih tinggi. Alasan pastinya tidak tercatat di sumber yang kami baca.'],['cakram','Apakah kerangnya menahan senjata?',[0,-.42,.15],.35,.05,.62,'Belum pasti. Museum mencatat bahwa fungsi cakram ini tidak diketahui.'],['bulupunggung','Seperti apa punggungnya?',[0,-.32,-.14],2.75,.08,.62,'Bagian atasnya berbulu gelap dengan satu cakram besar. Susunan ini mengikuti baju Toraja lain yang difoto dari belakang.'],['ban','Dari apa baju ini dibuat?',[0,-.62,-.14],2.6,.02,.55]])
inventaris=[
iv('celana','pakaian','Celana pendek Toraja','','^celana__',1,'Kain','Celana longgar sampai sekitar lutut. Warnanya perkiraan.',T,.30,.05),
iv('ikat','pakaian','Ikat pinggang Toraja','','^ikat__',2,'Kain','Kain lebar yang dililit di pinggang, di bawah baju zirah.',T,.35,.15),
iv('baju','zirah','Baju zirah Toraja','','^baju__',3,'Serat, kerang, kain','Rompi serat kaku berhias cakram kerang. Benda aslinya berukuran 69 kali 42 cm.',T,.35,.08),
iv('topi','helm','Topi perang Toraja','','helm',4,'Rotan, kayu, bulu','Topi rotan kerucut dengan papan lukis yang condong ke belakang.',T,.75,.08),
iv('tombak','senjata','Tombak Toraja','','^tombak__',5,'Kayu, besi, rotan','Tombak bermata daun panjang. Bentuk matanya tafsiran.',D,.3,.05,gulir=.6),
iv('perisai','senjata','Perisai Toraja','','^perisai__',6,'Kayu','Papan kayu berlukis dengan satu gagang tegak di belakang.',T,.55,.05)]
banding=dict(
 semua=H('Prajurit Toraja dari Bituang, sekitar tahun 1912.','Foto pemakainya dan benda aslinya sama-sama tersimpan di museum.',6),
 helm=H('Topi rotan kerucut dengan papan jambul.','Rotan ringan, dan papannya membuat sosoknya tampak tinggi.',4),
 badan=H('Rompi serat kaku dengan cakram kerang.','Anyaman tali yang rapat menjadi lapisan tebal. Fungsi kerangnya belum diketahui.',3),
 perisai=H('Papan kayu 75 kali 35 cm.','Ukurannya kecil dan bergagang satu, jadi cepat dipindahkan.',6),
 kaki=H('Celana pendek dan kaki telanjang.','Kaki bebas untuk berjalan di pegunungan.',1),
 senjata=H('Satu tombak kira-kira 200 cm.','Pria di foto memegang tombak di tangan kanannya.',5))
W='https://hdl.handle.net/20.500.11840/'
sumber=[
S('Pria berpakaian perang: baju, topi, perisai, tombak, celana, dan ikat pinggang.','Wereldmuseum TM-ALB-0011-15, 1910 sampai 1916',W+'207748'),
S('Baju serat dan kerang dari Bituang, 69 kali 42 cm, serta arah pakainya.','Wereldmuseum TM-46-9',W+'145272'),
S('Topi kerucut dengan papan lukis dan bulu.','Wereldmuseum TM-46-41',W+'145217'),
S('Perisai kayu berlukis, 75 kali 35 cm.','Wereldmuseum TM-46-8',W+'145261'),
S('Tombak pembanding sepanjang 199 cm.','Wereldmuseum TM-46-29',W+'145203'),
S('Enam baju zirah Toraja, sebagian tampak belakang, dan perjalanan ke Bituang tahun 1911.','A. Grubauer, Unter Kopfjägern in Central-Celebes, 1913','https://archive.org/details/unterkopfjgern00grub')]
z=dict(id='toraja',nama='Prajurit Toraja',tahun=1912,tempat='Bituang, Sulawesi Selatan, sekitar 1912',sub='Bituang, Sulawesi Selatan',
 peta=dict(w='nusantara',x='Prajurit dari daerah Bituang dengan baju serat berhias cakram kerang, topi berjambul, dan perisai berlukis.'),
 lambang='toraja bituang bittuang sulawesi celebes serat fibre kerang shell topi hat jambul crest bulu feather perisai shield tombak spear infanteri infantry asia tenggara southeast asia indonesia',
 pembuka='Set ini mengikuti sebuah foto dari awal abad ke-20 dan benda asli dari koleksi yang sama. Benda itu dikumpulkan di masa penjajahan Belanda, dan cara memperolehnya tidak tercatat.',
 bahan=B,urut=['celana','ikat','baju','helm','tombak','perisai'],ikut={},tunda=['perisai'],
 datang=dict(celana=[0,-.15,.10,1.12],ikat=[0,0,.22,1.14],baju=[0,.02,.26,1.10],helm=[0,.28,0,1.02],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(braies=[.98,99],tubuh=[.98,99]),dekat=[[3.02,4.02]],ruang=[[0,.45,.16],[4.4,.58,.42]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/toraja/armour.json','w'),ensure_ascii=False)
