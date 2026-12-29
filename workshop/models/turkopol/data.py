import json,importlib.util as iu
_s=iu.spec_from_file_location('bh','/home/claude/zirah/bengkel/turkopol/materials.py'); _m=iu.module_from_spec(_s); _s.loader.exec_module(_m); BAHAN=_m.BAHAN
URUT=['celana','bot','tunik','baju','sabuk','wadah','tabung','topi','helm','perisai','tombak','ambil','tarik']
IKUT={'kemeja':'celana','tunikatas':'tunik','busur':'wadah','lidah_wadah':'wadah','lidah_tabung':'tabung','panah':'tabung','selempang':'perisai'}|{f'tarik{i:02d}':'tabung' for i in range(1,10)}
DATANG={'celana':[0,0,.2,1.1],'kemeja':[0,.45,0,1.1],'bot':[0,0,.25,1],'tunik':[0,.55,0,1.12],'tunikatas':[0,.55,0,1.12],'baju':[0,.55,0,1.12],'sabuk':[0,0,.2,1.25],'wadah':[.25,0,-.2,1],'lidah_wadah':[.25,0,-.2,1],'busur':[.25,0,-.2,1],'tabung':[-.25,0,-.2,1],'lidah_tabung':[-.25,0,-.2,1],'panah':[-.25,0,-.2,1],'topi':[0,.35,0,1],'helm':[0,.42,0,1],'perisai':[0,.05,-.35,1],'selempang':[0,.05,-.35,1],'tombak':[-.35,0,.1,1]}|{f'tarik{i:02d}':[0,0,0,1] for i in range(1,10)}
T,F,P='terbukti','ditafsirkan','perkiraan'
def L(nama,petak,teks,kenapa,tombol,k): return dict(nama=nama,petak=petak,teks=teks,kenapa=kenapa,tombol=tombol,keyakinan=k)
LANGKAH=[
 L('Kemeja dan celana',0,'Kemeja linen dan celana wol yang pas di kaki, lapisan paling dekat dengan kulit.','Lapisan ini hampir tidak terlihat di gambar sezaman, jadi potongannya diisi pembuat model.','Pakai kemeja dan celana',P),
 L('Bot tinggi merah',1,'Sepatu bot kulit yang naik sampai bawah lutut.','Dua ikon abad ke-13 dari Sinai menggambar bot seperti ini. Tanpa zirah, kakinya ringan di pelana.','Pakai bot',T),
 L('Tunik biru',2,'Baju wol selutut berlengan panjang, dengan pita emas di pergelangan dan tepi bawah.','Warna dan pitanya mengikuti ikon Santo Sergius. Turkopol biasa mungkin memakai kain yang lebih sederhana.','Pakai tunik',F),
 L('Baju rantai lengan pendek',3,'Baju dari cincin besi, lengannya berhenti di atas siku dan bawahnya di paha.','Lebih pendek daripada milik ksatria, jadi lengan bebas memanah. Tidak semua turkopol memilikinya.','Pakai baju rantai',F),
 L('Sabuk merah',4,'Sabuk kulit tipis di luar baju rantai.','Sabuk menahan sebagian berat rantai. Wadah busur dan tabung panah juga digantung di sini.','Kencangkan sabuk',T),
 L('Busur dan wadahnya',5,'Busur pendek dari kayu, tanduk, dan urat, dibawa dalam wadah kulit di pinggul kiri.','Talinya tetap terpasang supaya busur siap dipakai. Di ikon Sinai, busur juga dibawa di pinggul kiri.','Gantung wadah busur',T),
 L('Tabung panah kotak',6,'Tabung pipih yang melebar ke bawah, digantung di pinggul kanan. Mata panahnya di atas.','Sama dengan milik pemanah berkuda Muslim. Sisi mukanya lebih rendah supaya panah mudah diambil.','Gantung tabung panah',T),
 L('Topi linen',7,'Topi tipis bertali dagu, dipakai sebelum helm.','Topi menyerap keringat dan memberi bantalan antara kepala dan besi.','Pakai topi',P),
 L('Helm kerucut',8,'Helm besi runcing yang sederhana, dengan wajah terbuka.','Ikon menggambar para santo tanpa helm. Bentuk kerucut dipilih karena lazim di Timur Tengah masa itu.','Pakai helm',P),
 L('Perisai di punggung',9,'Perisai bundar kecil, digantung dengan tali yang menyilang di dada.','Memanah butuh dua tangan. Di ikon, perisainya juga berada di belakang bahu.','Gantung perisai',F),
 L('Tombak ringan',10,'Tombak bertangkai merah, panjangnya sekitar 2,1 meter.','Tidak semua turkopol memanah. Ada yang mengintai atau menyerang dengan tombak di samping ksatria.','Ambil tombak',F),
 L('Ambil busur dan anak panah',5,'Tangan kiri mencabut busur, tangan kanan mengambil satu anak panah.','Busur di kiri dan panah di kanan, jadi kedua tangan bisa bekerja hampir bersamaan.','Ambil busur',F),
 L('Tarik dan bidik',11,'Tali ditarik sampai dekat dagu, dan busur melengkung menyimpan tenaga.','Turkopol mengganggu musuh dari jauh sebelum ksatria menyerbu. Tarikan di sini dibuat agak pendek.','Tarik busur',F)]
BONGKAR=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.'),
 dict(nama='Tali dagu',teks='Tali kulit bergesper yang menahan helm saat kuda berlari dan kepala menoleh.',keyakinan=P),
 dict(nama='Kubah',teks='Satu lembar besi yang ditempa meruncing, dengan kancing kecil di puncak.',keyakinan=P),
 dict(nama='Pita bibir',teks='Pita besi berpaku yang memperkuat tepi bawah kubah.',keyakinan=P),
 dict(nama='Bantalan',teks='Kain berisi yang memberi jarak antara besi dan kepala.',keyakinan=P)]
def B(id,nama,teks,k,*kena): return dict(id=id,nama=nama,teks=teks,keyakinan=k,kena=[x if isinstance(x,list) else [x] for x in kena])
BAGIAN=[
 B('tali_dagu','Tali dagu','Menahan helm tetap di tempatnya saat kuda berlari dan kepala menoleh ke segala arah.',P,'^kabuto_dagu'),
 B('bibir','Pita bibir helm','Tepi bawah kubah paling mudah penyok, jadi diperkuat pita besi berpaku. Letak pakunya diisi pembuat model.',P,'^kabuto_bibir'),
 B('kubah','Kubah helm','Bentuk runcing membuat pukulan dari atas tergelincir. Tidak ada helm yang pasti milik turkopol, jadi di sini dipilih bentuk kerucut yang umum di Timur Tengah.',P,'^kabuto_mangkuk'),
 B('bantalan','Bantalan helm','Besi tidak menyentuh kepala langsung. Kain berisi ini meredam pukulan dan menyerap keringat.',P,'^kabuto_bantal'),
 B('topi','Topi linen','Topi tipis bertali dagu, sama seperti yang dipakai prajurit Eropa di bawah helm. Untuk turkopol tidak ada bukti langsung.',P,'^topi'),
 B('rantai','Baju rantai','Dua ikon Sinai menggambar baju berlengan pendek dengan pola sisik atau cincin. Para ahli berbeda pendapat, ada yang membacanya sebagai rantai dan ada yang sebagai zirah sisik. Di sini dipilih rantai.',F,'^baju__rantai'),
 B('tepi_rantai','Tepi baju rantai','Pinggirnya dilapisi pita supaya cincin tidak menggores lengan dan leher. Ikon menggambar tepi seperti ini, tetapi bahannya tidak diketahui.',F,'^baju__pita'),
 B('manset','Pita emas','Pita bersulam di pergelangan dan tepi bawah tunik. Di ikon, pita ini menandai pakaian yang mahal.',F,'^tunik__pinggir'),
 B('tunik','Tunik wol','Lengannya panjang dan sempit di pergelangan, supaya tidak tersangkut tali busur. Ikon menggambarnya biru tua.',F,'^tunik(atas)?__wol'),
 B('sabuk','Sabuk','Sabuk merah tipis terlihat jelas di ikon Santo Sergius dan Bakhus. Hiasan logamnya perkiraan.',F,'^sabuk'),
 B('gantungan','Tali gantungan','Menghubungkan wadah busur dan tabung panah ke sabuk. Pelukis ikon lupa menggambar talinya, jadi bentuk di sini perkiraan.',P,'^lidah_'),
 B('busur','Busur majemuk','Majemuk berarti dari beberapa bahan. Tanduk di sisi dalam tahan ditekan, urat di punggung tahan ditarik. Hasilnya pendek tetapi kuat.',T,'^busur','^tarik'),
 B('wadah','Wadah busur','Menampung separuh busur yang talinya sudah terpasang. Di ikon, hanya bagian atasnya yang terlihat. Bentuk bawahnya mengikuti wadah busur Asia.',F,'^wadah'),
 B('panah','Anak panah','Tiga helai bulu membuat terbangnya lurus. Mata panah di atas memudahkan memilih jenis yang dibutuhkan.',F,'^panah','^tabung__(kayu|bulu_panah_|benang|baja|gelap)'),
 B('garis','Garis hias','Garis krem bersudut ini meniru hiasan pada tabung panah di ikon Santo Sergius.',F,'^tabung__krem'),
 B('punggung_tabung','Dinding belakang','Dinding belakang lebih tinggi dan dilapisi kain merah. Panah terlihat dan mudah dicabut dari depan.',F,'^tabung__(merah|bis_emas)'),
 B('tabung','Tabung panah kotak','Bentuk pipih yang melebar ke bawah melindungi bulu panah. Ahli senjata David Nicolle menyamakannya dengan tabung panah pemanah berkuda Muslim.',T,'^tabung'),
 B('salib','Muka perisai','Ikon menggambar perisai bundar kecil berwarna emas dengan salib merah dan tepi gelap berhias bulatan. Salib merah di sini lambang umum tentara salib, bukan lambang khusus Templar.',T,'^perisai__muka'),
 B('tepi_perisai','Tepi dan paku','Tepi kulit menjaga papan supaya tidak pecah saat dipukul.',F,'^perisai__(tepi|kuningan)'),
 B('pegangan','Tali pegangan','Dua tali untuk lengan dan tangan kiri. Dipakai saat perisai digeser ke depan untuk bertarung dekat.',F,'^perisai__(tali_kulit|papan)'),
 B('selempang','Tali selempang','Menyilang dari bahu kanan ke sisi kiri. Dengan tali ini perisai tetap terbawa walau kedua tangan memegang busur.',F,'^selempang'),
 B('tombak','Tombak ringan','Kedua ikon menggambar tombak bertangkai merah atau kuning. Di gambar ada bendera bersalib, tetapi itu tanda santo, jadi tidak ditampilkan.',F,'^tombak'),
 B('lis_bot','Lis bot','Pinggir atas bot dihias pita kuning. Hiasan ini perkiraan.',P,'^bot__lis'),
 B('bot','Bot tinggi','Kulit merah sampai bawah lutut melindungi betis dari gesekan pelana dan tali sanggurdi.',T,'^bot'),
 B('celana','Celana wol','Hanya terlihat di celah antara tunik dan bot. Potongannya perkiraan.',P,'^celana'),
 B('kemeja','Kemeja linen','Lapisan dalam yang mudah dicuci. Tidak terlihat lagi sesudah tunik dipakai.',P,'^kemeja')]
def I(id,kat,nama,sebutan,jala,langkah,bahan,teks,k,az=.4,el=.1,**x): return dict(id='turkopol_'+id,kat=kat,nama=nama,sebutan=sebutan,jala=jala,langkah=langkah,bahan=bahan,teks=teks,keyakinan=k,az=az,el=el)|x
INV=[
 I('kemeja','pakaian','Kemeja dan celana','','^(kemeja|celana)__',1,'Linen, wol','Lapisan dalam. Potongannya perkiraan karena hampir tidak terlihat di gambar sezaman.',P),
 I('bot','pakaian','Bot tinggi merah','','^bot__',2,'Kulit','Naik sampai bawah lutut, seperti di dua ikon abad ke-13 dari Sinai.',T,.7,.12),
 I('tunik','pakaian','Tunik berpita emas','','^tunik(atas)?__',3,'Wol, benang emas','Biru tua dengan pita di pergelangan dan tepi bawah, mengikuti ikon Santo Sergius.',F,.3,.05),
 I('rantai','zirah','Baju rantai lengan pendek','','^baju__',4,'Besi','Lebih pendek dan ringan daripada milik ksatria, supaya lengan bebas memanah.',F,.35,.05),
 I('sabuk','pakaian','Sabuk merah','','^sabuk__',5,'Kulit, kuningan','Tempat menggantung wadah busur dan tabung panah.',F,.3,.25),
 I('busur','senjata','Busur majemuk','','^busur__',6,'Kayu, tanduk, urat','Busur pendek dari beberapa bahan, mudah dipindah ke kiri atau kanan leher kuda.',T,1.35,.05,gulir=.6),
 I('tabung','senjata','Tabung panah kotak','','^tabung__',7,'Kulit, kain','Pipih dan melebar ke bawah, dengan hiasan garis krem seperti di ikon Sinai.',T,-1.2,.10),
 I('topi','helm','Topi linen','','^topi__',8,'Linen','Alas tipis bertali dagu di bawah helm. Perkiraan.',P,.5,.1),
 I('helm','helm','Helm kerucut','','helm',9,'Besi, kain, kulit','Helm runcing sederhana. Ikon menggambar santonya tanpa helm, jadi bentuk ini perkiraan.',P,.6,.1),
 I('perisai','senjata','Perisai bundar bersalib','','^perisai__',10,'Kayu, kulit','Garis tengahnya 50 cm. Emas dengan salib merah, seperti di ikon Santo Sergius.',T,.35,.1),
 I('tombak','senjata','Tombak ringan','','^tombak__',11,'Kayu, besi','Senjata untuk menyerang dekat bersama pasukan ksatria.',F,.3,.1,gulir=.7),
 I('panah','senjata','Anak panah','','^panah__',13,'Kayu, bulu, besi','Panah berbulu tiga dengan mata besi yang tajam di dua sisi.',F,1.2,.2,gulir=.6),
 I('wadah','senjata','Wadah busur','','^wadah__',6,'Kulit','Wadah pipih untuk separuh busur dengan tali terpasang.',F,.2,.1)]
BANDING={'semua':dict(isi='Baju rantai pendek, bot kulit, dan busur. Jauh lebih ringan daripada ksatria.',kenapa='Tugasnya mengintai, mengganggu dari jauh, dan melindungi sisi barisan, jadi harus cepat.',t=13),
 'helm':dict(isi='Helm kerucut dengan wajah terbuka. Bagian ini perkiraan.',kenapa='Pemanah perlu melihat ke segala arah dan menarik tali sampai ke dekat wajah.',t=9),
 'badan':dict(isi='Baju rantai berlengan pendek sampai paha, di atas tunik wol.',kenapa='Lengan bawah dibiarkan bebas untuk memanah, dan beratnya tidak membebani kuda.',t=5),
 'perisai':dict(isi='Perisai bundar kecil yang digantung di punggung.',kenapa='Memanah butuh dua tangan, jadi perisai baru digeser ke depan saat bertarung dekat.',t=10),
 'kaki':dict(isi='Bot kulit tinggi, tanpa celana rantai.',kenapa='Kaki yang ringan memudahkan mengendalikan kuda dengan lutut.',t=5),
 'senjata':dict(isi='Busur majemuk dan tombak ringan.',kenapa='Busur dipakai dari jauh, tombak untuk menyerang bersama pasukan lain.',t=13)}
SUMBER=[
 dict(klaim='Ikon akhir abad ke-13 dari Negara-negara Tentara Salib menggambar Santo Sergius dengan baju rantai lengan pendek, perisai bundar, tombak, busur dalam wadah di pinggul kiri, dan tabung panah kotak. David Nicolle menilai perlengkapannya hampir pasti sama dengan turkopol.',judul='Biara Santa Katarina, Sinai, ikon Santo Sergius (catatan David Nicolle)',url='https://warfare.ueuo.com/13/Icon-Turcopole-St_Catherine_Sinai.htm'),
 dict(klaim='Ikon dua sisi dari abad ke-13 menggambar Santo Sergius dan Bakhus dengan bot tinggi, sabuk merah, tabung panah berhias, dan busur berujung tanduk. Timothy Dawson membaca bajunya sebagai zirah sisik.',judul='Biara Santa Katarina, Sinai, ikon Santo Sergius dan Bakhus',url='https://warfare.ueuo.com/13/Icon-Crusader_Sergius_Bacchus-St_Catherine_Sinai.htm'),
 dict(klaim='Turkopolier memimpin para turkopol dan, saat bersenjata, juga para sersan. Panji di barisan dibawa seorang turkopol.',judul='La Règle du Temple, edisi Henri de Curzon (1886), pasal 169 sampai 179',url='https://yorkritetexas.org/sandbox-kt/wp-content/uploads/sites/5/2022/10/La_regle_du_Temple-1.pdf'),
 dict(klaim='Kebanyakan turkopol membawa busur, ditambah tombak ringan dan pedang. Zirahnya tidak pasti. Di Siprus tahun 1192, tanah untuk turkopol menuntut satu orang berbaju rantai dengan dua kuda.',judul='Ian Heath, Armies and Enemies of the Crusades, bagian Turcopole',url='https://warfare.x10host.com/WRG/Crusades-14-Turcople.htm'),
 dict(klaim='Kumpulan pendapat ahli: turkopol adalah kavaleri ringan bayaran dari penduduk setempat, sebagian memanah, dan dipakai mengintai, menyergap, serta melindungi barisan.',judul='Mercenaries and Crusaders, bab tentang turkopol',url='https://real.mtak.hu/196159/1/Mercenaries_0206_v%C3%A9gleges.pdf'),
 dict(klaim='Turkopol dibayar, berbeda dari ksatria dan sersan yang menjadi saudara ordo. Kedudukannya di bawah sersan.',judul='Wikipedia, Turcopole',url='https://en.wikipedia.org/wiki/Turcopole')]
TUR=dict(t=11,henti=[['kubah','Kenapa helmnya sesederhana ini?',[.03,.12,.09],.45,.12,.75,'Belum ada helm yang pasti milik turkopol. Bentuk kerucut ini dipilih karena umum di Timur Tengah.'],['rantai','Rantai atau sisik?',[.05,-.36,.13],.35,.05,.7],['tabung','Kenapa bentuknya kotak?',[-.26,-.80,-.05],-1.35,.12,1.25],['busur','Kenapa busurnya pendek?',[.25,-.45,-.13],1.75,.08,1.1,'Busur pendek mudah dipindah ke kiri atau kanan leher kuda. Tanduk dan urat membuatnya tetap kuat.'],['salib','Kenapa perisainya di punggung?',[.02,-.38,-.24],2.9,.10,1.05,'Memanah butuh dua tangan. Di ikon, perisai bersalib ini juga berada di belakang bahu.']])
Z=dict(id='turkopol',nama='Turkopol Templar',tahun=1250,tempat='Suriah dan Palestina, sekitar 1250',sub='Suriah dan Palestina, Ordo Templar',peta=dict(w='eropa',x='Kavaleri ringan bayaran milik ordo, berbusur pendek dan berbaju rantai lengan pendek.'),
 lambang='turkopol turcopole templar ordo busur panah tombak kavaleri ringan bayaran sinai',pembuka='Turkopol adalah penunggang kuda ringan yang direkrut dan dibayar di Timur. Ia bekerja untuk ordo, tetapi bukan saudara ordo.',
 urut=URUT,ikut=IKUT,datang=DATANG,sembunyi={'braies':[.85,99],'kemeja':[3.05,99],'tubuh':[3.02,99],'tunikatas':[4.02,99]},dekat=[[7.02,9.02]],ruang=[[0,.40,.16],[5,.42,.18],[8,.42,.24],[9,.42,.30],[10,.44,.30],[10.4,.60,.52],[11,.60,.52],[13,.62,.42]],lambat=[11.01,13],
 langkah=LANGKAH,bongkar=BONGKAR,bagian=BAGIAN,tur=TUR,inventaris=INV,banding=BANDING,sumber=SUMBER,bahan=BAHAN)
if __name__=='__main__': json.dump(Z,open('/home/claude/zirah/page/armours/turkopol/armour.json','w'),ensure_ascii=False,separators=(',',':'))
