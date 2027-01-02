# teks paket (bahasa Indonesia) dan bahan -> armour.json. Terjemahan Inggrisnya di translations/
import json,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/champa'); from materials import B
T,D,K='terbukti','ditafsirkan','perkiraan'; L=lambda nama,petak,teks,kenapa,tombol,y:dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=y)
langkah=[
L('Kain bawah pendek',0,'Kain ketat dengan lipatan halus mendatar, berakhir di atas lutut.','Lipatannya terlihat jelas di relief. Panjang pastinya perkiraan kami.','Pakai kain bawah',T),
L('Pita pinggul',1,'Pita bergaris tegak yang tampak di bawah tepi jaket.','Kami belum tahu apakah ini sabuk atau tepi lapisan dalam. Kami membuatnya sebagai sabuk kain.','Lilitkan pita',D),
L('Jaket lonceng',2,'Jaket longgar berlengan pendek. Bagian bawahnya melebar seperti lonceng.','Bentuknya kaku di relief, jadi mungkin kainnya tebal. Apakah jaket ini juga menahan senjata, belum pasti.','Kenakan jaket',T),
L('Helm bunga dan tudung leher',3,'Helm berkelopak dengan kenop runcing, disambung tudung yang menutup telinga dan leher.','Kelopak, garis tudung, dan pita di bawah dagu semuanya terlihat di relief. Bahannya perkiraan.','Pasang helm',T),
L('Memegang tombak',4,'Tombak bergagang tipis dengan mata kecil berbentuk daun.','Barisan prajurit di relief membawa tombak seperti ini. Panjang 200 cm adalah perkiraan.','Pegang tombaknya',D),
L('Perisai lengkung',5,'Perisai tinggi yang melengkung, dengan ujung bawah menekuk ke depan.','Tepi ganda dan bunga kecilnya mengikuti relief. Pegangan di baliknya perkiraan kami.','Angkat perisainya',D)]
b=lambda id,nama,teks,y,*kena:dict(id=id,nama=nama,teks=teks,keyakinan=y,kena=[list(k) if isinstance(k,tuple) else [k] for k in kena])
bongkar=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
dict(nama='Kenop',teks='Kenop runcing dengan cincin di puncak helm.',keyakinan=T),
dict(nama='Kelopak',teks='Kelopak yang melengkung ke bawah seperti bunga terbalik.',keyakinan=T),
dict(nama='Tudung leher',teks='Tudung bergaris yang menutup telinga dan tengkuk.',keyakinan=T),
dict(nama='Pita dagu',teks='Beberapa pita sejajar yang melingkar di bawah dagu.',keyakinan=D)]
bagian=[
b('kenop','Kenop helm','Sebagian helm di relief punya kenop bercincin seperti ini, sebagian lain hanya kuncup pendek.',T,'^kabuto_kenop'),
b('kelopak','Kelopak helm','Lima sampai delapan kelopak melengkung ke bawah, mirip bunga yang terbalik. Bahan dan warnanya perkiraan.',T,'^kabuto_kelopak'),
b('tudung','Tudung leher atas','Bergaris tegak dan melebar ke belakang. Garis itu bisa berarti kain berlipat atau bilah yang dijajar.',T,'^kabuto_tudung'),
b('dagu','Pita di bawah dagu','Beberapa pita sejajar turun dari tengkuk dan melingkar di bawah dagu. Sambungan depannya perkiraan.',D,'^kabuto_pita'),
b('jaket','Jaket lonceng','Lengannya berhenti di tengah lengan atas, jadi tangan bebas bergerak. Bukaan depan adalah tafsiran kami.',T,'^baju'),
b('pita','Pita pinggul','Garis tegaknya terlihat di relief, tepat di bawah tepi jaket.',D,'^pita'),
b('kain','Kain bawah','Betis dan kaki dibiarkan telanjang.',T,'^kain__'),
b('mata','Mata tombak','Kecil dan berbentuk daun. Besi dan ikatan rotannya perkiraan.',D,'^tombak__(besi_tombak|rotan)'),
b('tombak','Gagang tombak','Di relief, gagangnya disandarkan di bahu saat berjalan.',D,'^tombak'),
b('pegangan','Pegangan perisai','Bagian belakang perisai tidak terlihat di relief. Tali ini perkiraan kami.',K,'^perisai__tali_pegangan'),
b('perisai','Perisai lengkung','Prajurit Khmer di relief yang sama membawa perisai sejenis. Perisai ini saja tidak menunjukkan asal pemakainya.',D,'^perisai')]
tur=dict(t=5,henti=[['kelopak','Kenapa helmnya seperti bunga?',[0,.10,.05],.5,.12,.52,'Kami tidak tahu alasannya. Bentuk ini justru yang dipakai ahli untuk mengenali orang Cham di relief Bayon.'],['tudung','Apa yang melindungi lehernya?',[.09,-.03,-.04],1.5,.05,.50,'Tudung dua tingkat menutup telinga, tengkuk, dan bagian bawah dagu. Wajahnya tetap terbuka.'],['jaket','Apakah jaketnya zirah?',[0,-.45,.15],.35,.05,.85,'Belum pasti. Bentuknya kaku dan tebal di relief, tetapi batu tidak bisa memberi tahu bahannya.'],['pita','Apa garis di bawah jaketnya?',[0,-.75,.15],.4,.02,.50]])
iv=lambda id,kat,nama,sebutan,jala,langkah,bahan,teks,y,az=.5,el=.1,**k:dict(id='champa_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=y,az=az,el=el)|k
inventaris=[
iv('kain','pakaian','Kain bawah Champa','','^kain__',1,'Kain','Kain ketat berlipat halus, berakhir di atas lutut.',T,.30,.05),
iv('pita','pakaian','Pita pinggul','','^pita__',2,'Kain','Pita bergaris tegak yang tampak di bawah jaket.',D,.35,.20),
iv('jaket','zirah','Jaket lonceng','','^baju__',3,'Kain tebal','Jaket berlengan pendek yang melebar ke bawah. Ketebalan kainnya perkiraan.',D,.35,.08),
iv('helm','helm','Helm bunga Champa','','helm',4,'Kulit dan kain','Helm berkelopak dengan tudung leher dua tingkat. Bahannya perkiraan.',T,.75,.08),
iv('tombak','senjata','Tombak Champa','','^tombak__',5,'Kayu, besi','Tombak bergagang tipis dengan mata daun kecil.',D,.3,.05,gulir=.6),
iv('perisai','senjata','Perisai lengkung Champa','','^perisai__',6,'Kayu','Perisai tinggi melengkung dengan hiasan bunga kecil. Bahan dan ukurannya perkiraan.',D,.55,.05)]
banding=dict(
 semua=dict(isi='Prajurit jalan kaki yang lazim dikenali sebagai orang Cham, sekitar tahun 1200.',kenapa='Bentuknya mengikuti relief Bayon di Angkor, yang dipahat oleh orang Khmer.',t=6),
 helm=dict(isi='Helm berkelopak dengan tudung leher dua tingkat.',kenapa='Telinga dan leher tertutup, sedangkan wajah terbuka supaya mudah melihat dan bernapas.',t=4),
 badan=dict(isi='Jaket longgar berlengan pendek.',kenapa='Mungkin terbuat dari kain tebal. Fungsi pelindungnya masih tafsiran.',t=3),
 perisai=dict(isi='Perisai tinggi melengkung, kira-kira 100 kali 30 cm.',kenapa='Menutupi bahu sampai paha, bagian yang tidak dilindungi helm.',t=6),
 kaki=dict(isi='Kaki telanjang dengan kain bawah pendek.',kenapa='Ringan untuk berjalan jauh. Awak kapal di relief juga berpakaian serupa.',t=1),
 senjata=dict(isi='Satu tombak bermata kecil.',kenapa='Tombak adalah senjata yang paling sering terlihat di barisan ini.',t=5))
S=lambda klaim,judul,url:dict(klaim=klaim,judul=judul,url=url); W='https://commons.wikimedia.org/wiki/File:'
sumber=[
S('Badan utuh: helm bunga, tudung, jaket, kaki telanjang, dan perisai lengkung.','Relief Bayon, Angkor Thom (foto 2334986747)',W+'Le_Bayon_(Angkor_Thom)_(2334986747).jpg'),
S('Helm dan tudung dari dekat, pita di bawah jaket, lipatan kain, dan bunga kecil di perisai.','Relief Bayon, Angkor (foto 053)',W+'Angkor-053_hg.jpg'),
S('Awak kapal dengan helm bunga dan jaket, sebagian terlihat dari belakang.','Relief Bayon, Angkor Thom (foto 36)',W+'Angkor_Thom,_Bay%C3%B3n_36.jpg'),
S('Dasar mengenali orang Cham lewat penutup kepala, dan catatan bahwa orang Khmer dan Cham ada di kedua pihak.','M. Vickery, Bayon: New Perspectives Reconsidered, Udaya 7','https://www.yosothor.org/uploads/images/Udaya/UDAYA_ISSUES/Udaya_07/05_Michael%20Vickery_UDAYA07.pdf'),
S('Barisan prajurit yang diberi keterangan pasukan Champa.','Relief Bayon, Angkor Thom, foto 86',W+'Angkor_Thom-Bayon-86-Champa-Heer-2007-gje.jpg')]
z=dict(id='champa',nama='Prajurit Champa',tahun=1200,tempat='Champa, Vietnam tengah, sekitar 1200',sub='Champa, Vietnam tengah',
 peta=dict(w='khmer',x='Prajurit jalan kaki yang lazim dikenali sebagai orang Cham, dengan helm berbentuk bunga, jaket lonceng, dan perisai lengkung.'),
 lambang='champa cham bayon vietnam angkor prajurit infanteri infantry helm bunga flower helmet jaket jacket tombak spear perisai shield asia tenggara southeast asia',
 pembuka='Susunan ini mengikuti relief Candi Bayon dari sekitar tahun 1200. Relief itu dipahat orang Khmer, bukan orang Cham sendiri, dan semua warna di sini perkiraan.',
 bahan=B,urut=['kain','pita','baju','helm','tombak','perisai'],ikut={},tunda=['perisai'],
 datang=dict(kain=[0,0,.25,1.1],pita=[0,0,.20,1.15],baju=[0,.02,.22,1.10],helm=[0,.30,0,1.02],tombak=[-.25,.05,.15,1],perisai=[.12,0,.35,1]),
 sembunyi=dict(braies=[.98,99],tubuh=[2.98,99]),dekat=[[3.02,4.02]],ruang=[[0,.45,.16],[4.4,.58,.42]],
 langkah=langkah,bongkar=bongkar,bagian=bagian,tur=tur,inventaris=inventaris,banding=banding,sumber=sumber)
json.dump(z,open('/home/claude/zirah/page/armours/champa/armour.json','w'),ensure_ascii=False)
