# armour.json Hospitaller ±1250: dari paket ±1300, tanpa pelindung lutut, helm datar dari paket Teutonik, kain hitam
import json,copy
P='/home/claude/zirah/page/armours/'; H=json.load(open(P+'hospitaller/armour.json')); T=json.load(open(P+'teutonik/armour.json')); I_='hospitaller1250'; TB,D,K='terbukti','ditafsirkan','perkiraan'
z=copy.deepcopy(H); z.update(id=I_,nama='Hospitaller, awal',tahun=1250,tempat='Tanah Suci, sekitar 1250',peta=dict(w='eropa',x='Tanah Suci, sekitar 1250. Kain hitam bersalib putih, sebelum ordo ini memakai merah.'),
 lambang='hospitaller awal santo yohanes yerusalem akko ordo salib putih baju hitam 1250 helm besar datar',pembuka='Sebelum memakai merah, ordo ini berperang dengan kain hitam. Mari pasang zirahnya, sekitar tahun 1250.')
z['urut']=[u for u in H['urut'] if u!='lutut']; z['datang'].pop('lutut'); z['bahan']['wol']=dict(H['bahan']['wol'],warna='#262629'); z['bahan']['helm']=copy.deepcopy(T['bahan']['helm'])
g=lambda t:round(t-1,2) if 1.5<t<90 else t
z['sembunyi']={k:[g(a) for a in v] for k,v in H['sembunyi'].items()}; z['dekat']=[[g(a) for a in v] for v in H['dekat']]; z['ruang']=[[g(v[0]),*v[1:]] for v in H['ruang']]; z['lambat']=[9,10]
L=[l for l in H['langkah'] if l['nama']!='Pelindung lutut']; N={l['nama']:l for l in L}
for l in L: l['petak']-=l['petak']>1
N['Celana rantai'].update(teks='Dua kaki rantai terpisah yang menutup sampai telapak, diikat di bawah lutut.')
N['Baju luar merah'].update(nama='Baju luar hitam',teks='Kain hitam lebar tanpa lengan sampai betis, dengan salib putih di dada.',kenapa='Jubah biara yang sempit menghambat gerak. Tahun 1248 paus mengizinkan baju luar lebar bersalib di daerah berbahaya. Hitam adalah warna pakaian ordo ini.',tombol='Pasang baju luar',keyakinan=D)
N['Helm berpuncak kerucut'].update(nama='Helm besar beratap datar',teks='Helm tertutup dari pelat besi dengan puncak datar.',kenapa='Bentuk yang umum pada pertengahan abad ke-13. Puncak runcing baru banyak digambar sesudah 1290-an.',tombol='Pasang helm',keyakinan=D)
N['Perisai merah'].update(teks='Kayu berlapis kulit, merah dengan salib putih, walau kain luarnya hitam.',kenapa='Rahib Matthew Paris menggambar panji ordo ini merah bersalib putih pada 1240-an. Perisainya kami samakan dengan panji itu.',keyakinan=D)
z['langkah']=L; z['bongkar']=copy.deepcopy(T['bongkar'])
kab=lambda b:any('kabuto' in q[0] for q in b['kena']); B=[b for b in H['bagian'] if b['id'] not in('lutut','sabuk_lutut') and not kab(b)]; M={b['id']:b for b in B}
M['salib_dada'].update(nama='Salib putih',teks='Sumbernya berbeda pendapat. Sebagian ahli melihat salib berujung delapan sudah dipakai awal abad ke-13, sebagian lagi menyebut salibnya masih lurus. Di sini dipilih yang lurus.',keyakinan=K)
M['jubah'].update(nama='Baju luar hitam',teks='Aturan 1248 menyebut baju luar lebar bersalib di dada, tanpa menyebut warnanya. Hitam dipilih karena jubah ordo ini hitam. Merah untuk perang baru diatur pada 1259.',keyakinan=D)
M['perisai'].update(teks='Papan kayu berlapis kulit. Merah bersalib putih mengikuti panji ordo dalam naskah Matthew Paris, 1240-an. Bentuknya umum untuk masa ini.',keyakinan=D)
M['celana'].update(teks='Diikat di bawah lutut supaya beratnya tidak menarik ke bawah. Pelat lutut sudah ada pada masa ini, tetapi belum dipakai semua ksatria.',keyakinan=TB)
kb=[copy.deepcopy(b) for b in T['bagian'] if kab(b)]; next(b for b in kb if b['id']=='puncak').update(nama='Kenapa puncaknya datar?',teks='Satu pelat datar paling mudah dibuat dan dipaku. Kelemahannya, pukulan dari atas jatuh telak. Karena itu helm masa sesudahnya dibuat meruncing.',keyakinan=D)
z['bagian']=B[:3]+kb+B[3:]
z['tur']=dict(t=9,henti=[['puncak','Kenapa puncaknya datar?',[0,.15,.03],.45,.3,.95],['celah','Kenapa sesempit ini?',[.045,0,.15],.42,.05,.66],['lubang','Untuk apa lubang ini?',[.08,-.095,.11],.8,0.,.58],['salib_dada','Mana salib Maltanya?',[0,-.40,.12],.20,.05,1.0]])
V=[v for v in H['inventaris'] if v['id']!='hospitaller_lutut']; W={v['id'][12:]:v for v in V}
for v in V: v['id']=v['id'].replace('hospitaller_',I_+'_'); v['langkah']-=v['langkah']>1
W['jubah'].update(nama='Baju luar hitam',teks='Hitam dengan salib putih di dada. Potongannya lebar supaya lengan dan kaki bebas bergerak.')
W['helm'].update(nama='Helm besar beratap datar',sebutan='great helm',teks='Puncaknya datar, bentuk umum pertengahan abad ke-13.')
W['perisai'].update(nama='Perisai merah ordo',teks='Warna dan salibnya mengikuti panji ordo dalam naskah 1240-an.')
z['inventaris']=V
z['banding']=dict(semua=dict(isi='Rantai dari kepala sampai kaki, helm datar, dan kain hitam bersalib putih.',kenapa='Merah untuk perang baru diatur pada 1259. Sebelumnya warna ordo ini hitam.',t=11),
 helm=dict(isi='Helm tertutup dengan puncak datar.',kenapa='Mudah dibuat, tetapi pukulan dari atas tidak tergelincir.',t=9),
 badan=dict(isi='Baju rantai di atas jaket berisi, ditutup kain hitam yang lebar.',kenapa='Rantai menahan sayatan, jaket meredam benturan, kain menandai ordonya.',t=7),
 perisai=dict(isi='Perisai kayu runcing ke bawah, merah bersalib putih.',kenapa='Mengikuti panji ordo yang digambar pada 1240-an.',t=11),
 kaki=dict(isi='Celana rantai yang diikat di bawah lutut, tanpa pelat.',kenapa='Pelat lutut sudah ada, tetapi belum dipakai semua ksatria.',t=1),
 senjata=dict(isi='Pedang satu tangan berhulu roda.',kenapa='Dipakai setelah serbuan tombak, saat jarak sudah dekat.',t=10))
S=[s for s in H['sumber'] if 'oleyn' not in s['judul'] and 'Daubernon' not in s['klaim'] and 'sugarloaf' not in s['klaim']]
S[0]=dict(klaim='Pada 1248 paus mengizinkan baju luar lebar dengan salib di dada, hanya di daerah berbahaya. Sebelumnya saudara bersenjata memakai jubah hitam yang sempit di atas zirah. Baju luar merah untuk perang diatur pada 1259.',judul=S[0]['judul'],url=S[0]['url'])
S.insert(1,dict(klaim='Matthew Paris menggambar panji ordo ini, merah dengan salib putih, dalam naskah yang disiapkan pada 1240-an.',judul="D'A. J. D. Boulton, The Coat of Arms (Heraldry Society)",url='https://www.theheraldrysociety.com/wp-content/uploads/2020/09/Boulton-paper.pdf'))
S.insert(3,dict(klaim='Rekonstruksi David Nicolle: jubah sempit diganti baju luar hitam, dengan salib berujung delapan. Ia menempatkan salib itu sejak awal abad ke-13.',judul='Knight Hospitaller (1) 1100–1306, Osprey Warrior 33',url='https://epdf.pub/knight-hospitaller-1-1100-1306-warrior.html'))
S.append(next(s for s in T['sumber'] if s['judul']=='Modern Chivalry, Great Helms')); z['sumber']=S
json.dump(z,open(P+I_+'/armour.json','w'),ensure_ascii=False,indent=1)
