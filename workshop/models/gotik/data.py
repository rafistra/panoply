# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/gotik'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Jaket pengisi dan kaus kaki',0,'Jaket linen berlapis yang pas badan dan kaus kaki wol panjang.','Pelat baja menekan kulit, jadi perlu lapisan empuk. Pakaian aslinya tidak tersisa, warnanya tebakan kami.','Pakai jaket pengisi',K),
L('Rantai di celah pelat',1,'Cincin besi hanya di ketiak, siku, leher, dan pinggul.','Di sendi tidak bisa dipasang pelat kaku. Rantai menutup celahnya. Rantai aslinya tidak tersisa.','Pasang rantai',D),
L('Sepatu besi dan pelindung betis',2,'Sepatu berbilah dengan ujung sepanjang jarum, dan tabung baja di betis.','Zirah dipasang dari bawah ke atas. Ujung runcing meniru sepatu mode zaman itu.','Pasang pelindung kaki',T),
L('Pelindung paha dan lutut',3,'Pelat paha beralur, lima bilah berkerawang di atasnya, dan pelindung lutut bersayap.','Belakang paha dibiarkan terbuka supaya ksatria bisa duduk di pelana.','Pasang pelindung paha',T),
L('Pelat dada dan punggung',4,'Tiga lapis pelat di dada, tiga di punggung, dan bilah melebar di pinggul.','Lapisannya bisa bergeser sedikit, jadi badan masih bisa membungkuk.','Pasang pelat badan',T),
L('Pelat lengan dan siku',5,'Dua tabung baja beralur dan pelat siku besar dengan kenop kuningan.','Pelat siku diikat tali kulit, jadi bisa bergeser waktu lengan ditekuk.','Pasang pelat lengan',T),
L('Pelindung bahu',6,'Sepasang pelat bahu yang sengaja tidak sama. Sayap belakangnya beralur seperti kipas.','Sisi kanan dipotong lebih terbuka supaya ada tempat untuk tombak.','Pasang pelindung bahu',T),
L('Pelindung dagu',7,'Pelat tinggi untuk dagu dan leher, dengan ujung runcing di dada.','Helmnya hanya menutup sampai hidung. Pelat ini menutup sisanya.','Pasang pelindung dagu',T),
L('Helm sallet',8,'Helm bulat dengan ekor panjang di tengkuk dan penutup mata bercelah tunggal.','Ekornya membelokkan pukulan dari belakang tanpa menghalangi leher bergerak.','Pakai helm',T),
L('Sarung tangan pelat',9,'Bilah kecil di jari, pelat buku jari kuningan, dan manset runcing.','Tangan paling dekat dengan senjata lawan, tetapi tetap harus bisa menggenggam.','Pakai sarung tangan',T),
L('Pedang panjang',10,'Pedang Jerman bergagang panjang yang bisa dipegang dua tangan.','Zirah ini tidak punya pedang pasangan. Kami mengikuti pedang di New York yang sedikit lebih muda.','Pegang pedang',D)]
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini.'),
dict(nama='Tali dagu',teks='Tali kulit supaya helmnya tidak bergeser. Tali aslinya tidak tersisa.',keyakinan=K),
dict(nama='Penutup mata',teks='Pelat yang berputar di dua poros. Celahnya satu, lebarnya kira-kira 16 cm.',keyakinan=T),
dict(nama='Tempurung dan ekor',teks='Ditempa dari satu keping baja, dari dahi sampai ujung ekor.',keyakinan=T),
dict(nama='Lapisan dalam',teks='Kain berisi yang ditahan sebaris paku. Kainnya sendiri tidak tersisa.',keyakinan=D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bagian=[
b('visor','Penutup mata','Penutup ini bisa diangkat. Waktu diturunkan, dunia hanya terlihat lewat satu celah selebar kira-kira 8 mm.',T,'^kabuto_visor'),
b('tempurung','Tempurung dan ekor','Permukaannya licin dan miring, jadi mata senjata mudah tergelincir.',T,'^kabuto_(tempurung|dalam)'),
b('tali_helm','Tali dagu','Bentuk talinya tebakan kami.',K,'^kabuto_tali'),
b('dagu','Pelindung dagu','Baut kecil di dada mengunci pelat ini, jadi pukulan di wajah diteruskan ke pelat dada.',T,'^dagu'),
b('sandaran','Sandaran tombak','Kait kuningan ini menahan tombak berat waktu menyerang dari atas kuda.',T,'^dada__emas_tua'),
b('kerawang','Hiasan bunga bakung','Baja dilubangi sampai seperti renda, lalu dikunci paku berlapis emas.',T,'^(dada|paha)__lubang'),
b('dada','Pelat dada','Alur mengipas dari pinggang. Alur itu mempertegas pinggang ramping dan membuat pelat tipis lebih kaku.',T,'^dada'),
b('punggung','Pelat punggung','Alurnya menyempit ke pinggang, lalu mekar lagi menjadi ekor runcing di belakang pinggul.',T,'^punggung'),
b('bahu','Pelindung bahu','Kiri dan kanan berbeda. Sisi kanan lebih terbuka untuk tombak, sisi kiri lebih tertutup.',T,'^bahu'),
b('siku','Pelat siku','Lengkung lebarnya menutup lipatan siku dari samping. Kenop runcing di ujungnya berlapis emas.',T,'^lenganatas'),
b('lengan','Pelat lengan bawah','Tabung dari dua belahan dengan alur memanjang.',T,'^lengan__'),
b('sarung','Sarung tangan pelat','Lima bilah di punggung tangan bergerak mengikuti pergelangan. Pelat buku jarinya berpuncak empat.',T,'^sarung'),
b('pedang','Pedang panjang','Panjangnya kira-kira 127 cm, dengan bilah 96 cm. Beratnya hanya sekitar 1,8 kg.',D,'^pedang'),
b('paha','Pelindung paha dan lutut','Tepi luarnya naik sampai pinggul. Di lutut ada sayap berbentuk hati.',T,'^paha'),
b('betis','Pelindung betis dan sepatu','Dari tumit ke ujung kira-kira 44 cm. Tumitnya sendiri tidak tertutup baja.',T,'^betis'),
b('rantai','Rantai','Kami memasang rantai hanya di celah. Letak persisnya tebakan kami.',D,'^rantai'),
b('wambais','Jaket pengisi','Zirah digantung dan diikat pada jaket seperti ini, jadi beratnya terbagi ke badan.',D,'^wambais'),
b('celana','Kaus kaki wol','Merah redup hanya tebakan. Belakang paha memang tidak berpelat.',K,'^celana')]
tur=dict(t=11,henti=[['dada','Untuk apa alur sebanyak ini?',[0,-.45,.15],.30,.08,.80],['visor','Bagaimana ia melihat keluar?',[0,-.02,.13],.45,.08,.50],['bahu','Kenapa bahunya tidak sama?',[0,-.30,.12],0,.12,.85],['punggung','Bisakah ia duduk?',[0,-.55,-.15],2.8,.08,1.0,'Bisa. Belakang paha tidak berpelat, dan pelat pinggul belakang berhenti di atas pelana.'],['betis','Bisakah ia berjalan dengan sepatu ini?',[.15,-1.45,.15],.9,.15,.95]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='gotik_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('wambais','pakaian','Jaket pengisi dan kaus kaki','','^(wambais|celana)__',1,'Linen, wol','Lapisan empuk yang pas badan di bawah pelat.',K,.4,.05),
iv('rantai','zirah','Rantai celah','','^rantai__',2,'Cincin besi','Potongan rantai untuk ketiak, siku, leher, dan pinggul.',D,.4,.08),
iv('betis','zirah','Sepatu besi dan pelindung betis','sabaton','^betis__',3,'Baja, kuningan','Sepatu berbilah berujung jarum dan tabung betis yang polos.',T,.8,.12),
iv('paha','zirah','Pelindung paha dan lutut Gotik','','^paha__',4,'Baja, kuningan, kulit','Pelat paha beralur dengan bilah berkerawang dan sayap lutut.',T,.5,.08),
iv('badan','zirah','Pelat badan Gotik','','^(dada|punggung)__',5,'Baja, kuningan, kulit','Dada dan punggung tiga lapis dengan bilah pinggul.',T,.35,.08),
iv('lengan','zirah','Pelat lengan Gotik','','^(lengan|lenganatas)__',6,'Baja, kuningan, kulit','Dua pasang tabung beralur dan pelat siku berkenop.',T,2.6,.08),
iv('bahu','zirah','Pelindung bahu Gotik','','^bahu__',7,'Baja, kuningan','Sepasang pelat bahu yang tidak sama, dengan sayap kipas.',T,2.7,.12),
iv('dagu','helm','Pelindung dagu','bevor','^dagu__',8,'Baja, kuningan, kulit','Pelat dagu dan leher yang dikunci ke dada.',T,.5,.08),
iv('helm','helm','Helm sallet berekor','sallet','helm',9,'Baja, kuningan','Helm bulat dengan ekor panjang dan penutup mata bercelah.',T,.9,.10),
iv('sarung','zirah','Sarung tangan pelat Gotik','','^sarung__',10,'Baja, kuningan, kulit','Bilah jari, pelat buku jari kuningan, dan manset runcing.',T,.9,.10),
iv('pedang','senjata','Pedang panjang Jerman','','^pedang__',11,'Baja, kayu, kulit','Pedang sepanjang 127 cm untuk satu atau dua tangan.',D,.2,.05)]
banding=dict(
 semua=dict(isi='Zirah ksatria berkuda buatan Lorenz Helmschmid di Augsburg, sekitar 1485.',kenapa='Beratnya 21,25 kg. Baja dibuat tipis, lalu dikuatkan dengan alur.',t=11),
 helm=dict(isi='Helm sallet berekor dan pelindung dagu terpisah.',kenapa='Kepala bisa menoleh lebih bebas, dan penutup matanya bisa diangkat.',t=9),
 badan=dict(isi='Pelat dada dan punggung tiga lapis yang beralur.',kenapa='Alur membuat baja tipis lebih kaku tanpa menambah berat.',t=5),
 perisai=dict(isi='Tanpa perisai.',kenapa='Pelat baja sudah menahan sebagian besar senjata, jadi tangan kiri bebas.',t=10),
 kaki=dict(isi='Kaki tertutup baja, kecuali belakang paha dan tumit.',kenapa='Bagian yang terbuka menempel pada pelana dan sanggurdi.',t=4),
 senjata=dict(isi='Pedang panjang untuk satu atau dua tangan.',kenapa='Ujungnya dipakai menusuk celah di antara pelat.',t=11))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url)
sumber=[
S('Zirah A 62: pembuat, ukuran, berat, bahan, dan perdebatan tentang pemiliknya.','Kunsthistorisches Museum Wina: Reiterharnisch','https://www.khm.at/en/artworks/reiterharnisch-kueriss-514252'),
S('Latihan calon ksatria, pembuatan zirah pesanan, dan surat Adipati Albert.','Kunsthistorisches Museum Wina: Iron Men','https://ironmen.khm.at/en/'),
S('Foto zirah A 62 dari depan.','Wikimedia Commons: HJRK A 62, Dilge','https://commons.wikimedia.org/wiki/File:HJRK_A_62_a_-_Dilge,_c._1485.jpg'),
S('Bentuk sepatu besi berujung panjang.','Wikimedia Commons: HJRK A 62, sepatu besi','https://commons.wikimedia.org/wiki/File:HJRK_A_62_-_Armoured_shoes_of_Maximilian_I,_1485.jpg'),
S('Berat zirah dan kebebasan bergerak pemakainya.','The Met: The Function of Armor','https://www.metmuseum.org/essays/the-function-of-armor-in-medieval-and-renaissance-europe'),
S('Zirah Gotik lain untuk ksatria dan kudanya dari masa yang sama.','Wallace Collection: Equestrian armour','https://wallacecollection.org/art/collection/collection-highlights/equestrian-armour'),
S('Ukuran dan berat pedang panjang Jerman, sekitar 1500 sampai 1525.','The Met: Sword 1988.26','https://www.metmuseum.org/art/collection/search/27169')]
z=dict(id='gotik',nama='Ksatria Gotik',tahun=1485,tempat='Augsburg, Jerman, sekitar 1485',sub='Eropa',
 peta=dict(w='eropa',x='Ksatria berkuda dengan zirah pelat beralur, helm sallet berekor, dan sepatu besi berujung panjang.'),
 lambang='gotik gothic augsburg jerman germany lorenz helmschmid maximilian habsburg wina vienna innsbruck 1485 sallet bevor sabaton alur fluted plate zirah pelat pedang panjang longsword ksatria knight',
 pembuka='Lorenz Helmschmid membuat zirah ini di Augsburg sekitar 1485. Bajanya tipis, ringan, dan penuh alur.',
 bahan=B,urut=['wambais','rantai','betis','paha','dada','lengan','bahu','dagu','helm','sarung','pedang'],ikut=dict(celana='wambais',punggung='dada',lenganatas='lengan'),tunda=[],
 datang=dict(wambais=[0,.45,.05,1.1],celana=[0,-.05,.2,1.05],rantai=[0,.40,.05,1.05],betis=[0,-.05,.28,1.03],paha=[0,.05,.32,1.03],dada=[0,.05,.42,1.03],punggung=[0,.05,-.42,1.03],lengan=[0,-.25,.15,1.02],lenganatas=[0,-.25,.15,1.02],bahu=[0,.40,.05,1.05],dagu=[0,.10,.35,1.03],helm=[0,.46,.05,1.05],sarung=[0,-.28,.12,1.02],pedang=[-.30,.10,.15,1]),
 sembunyi=dict(tubuh=[1.05,99],braies=[.98,99]),dekat=[[7.02,9.02]],ruang=[[0,.38,.16],[10.4,.55,.42]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/gotik/armour.json','w'),ensure_ascii=False)
for l in langkah: assert len(l['nama'])<=34 and len(l['teks'])<=125 and len(l['kenapa'])<=170,(l['nama'],len(l['teks']),len(l['kenapa']))
for x in bagian: assert len(x['teks'])<=210,x['id']
for x in banding.values(): assert len(x['isi'])<=110 and len(x['kenapa'])<=150
