# Penyusun armour.json untuk zirah Jepang. Teks ditulis berpasangan 'Indonesia|English'; yang masuk armour.json hanya sisi Indonesia, pasangannya dicatat di translations.txt di folder zirah (berkas sementara, tidak masuk Git); pindahkan baris barunya ke translations/additions.txt.
# Dijalankan dengan exec dari <id>/data.py. Satu baris `bagian` bisa sekaligus menjadi petak inventaris, supaya kalimatnya hanya ditulis sekali
import json,re,sys,base64,struct
T,D,K='terbukti','ditafsirkan','perkiraan'
LEWAT={'kena','jala','url','id','urut','ikut','lambang'}
DATANG=dict(shitagi=[0,.45,.05,1.1],lengandalam=[0,.45,.05,1.1],hakama=[0,-.25,.1,1.08],kyahan=[0,.05,.25,1.05],tabi=[0,-.05,.25,1.05],waraji=[0,-.05,.25,1.05],sepatu=[0,-.05,.25,1.05],suneate=[0,0,.32,1.05],betis=[0,0,.32,1.05],paha=[0,0,.32,1.05],haidate=[0,0,.32,1.05],kote=[0,.05,.25,1.08],tomo=[0,.05,.25,1.08],bahukain=[0,.05,.25,1.08],do=[0,.05,.38,1.12],rok=[0,-.05,.34,1.12],sabuk=[0,0,.25,1.12],obi=[0,0,.25,1.12],ketiak=[0,0,.25,1.1],akabe=[0,.30,.10,1.08],sode=[0,.22,.10,1.10],talisode=[0,.22,.10,1.10],tachi=[.30,.02,.05,1],pedang=[.30,.02,.05,1],katana=[.25,.05,.2,1],sarung=[.25,.05,.2,1],wakizashi=[.25,.05,.2,1],selempang=[0,0,.25,1.12],menpo=[0,-.03,.28,1.05],helm=[0,.42,.05,1.05],eboshi=[0,.35,.05,1.05],rambut=[0,.35,.05,1.05],tombak=[-.35,0,.12,1],naginata=[-.35,0,.12,1],yari=[-.35,0,.12,1],busur=[.35,0,.12,1],tabung=[0,.05,-.35,1],wadah=[-.05,.05,-.35,1],mantel=[0,.50,.05,1.10],lenganmantel=[0,.50,.05,1.10],doran=[-.20,0,-.25,1],bekal=[0,.30,.05,1.08],pelantak=[-.10,.10,-.30,1],senapan=[-.30,0,.20,1],sumbutangan=[.20,0,.15,1])
# ---- kalimat yang dipakai bersama
BAJU=('baju','Baju dan celana dalam','Baju lengan panjang dan celana longgar yang diserut di bawah lutut.','Kain menahan gesekan besi di kulit. Pakaian dalamnya tidak tersimpan bersama zirah, jadi bentuk dan warnanya perkiraan kami.','Pakai baju dalam',K)
SANDAL=('kaki','Pembebat betis dan sandal','Kain pembebat betis, kaus kaki belah, dan sandal jerami.','Sandal diikat sampai pergelangan supaya tidak lepas di lumpur. Bagian ini mengikuti kebiasaan zaman itu, bukan benda aslinya.','Ikat sandal',K)
CABUT=('katana','Mencabut katana','Tangan kiri memutar dan menarik sarung, tangan kanan menarik bilahnya.','Lengan saja tidak cukup panjang untuk mencabut bilah sepanjang ini, jadi sarung ikut ditarik mundur. Gerakannya perkiraan.','Cabut katana',K)
PEDANG=('katana','Sepasang pedang','Katana dan wakizashi diselipkan di pinggang kiri, mata pedang menghadap ke atas.|A katana and a wakizashi are tucked in at the left hip, edges facing up.','Pedangnya bukan bagian dari zirah ini. Kami menambahkannya memakai bentuk umum zaman itu.|The swords are not part of this armour. We added them in a shape common at the time.','Selipkan pedang',K)
b_baju=('baju','Baju dan celana dalam','Kain longgar di bawah besi. Warna dan potongannya perkiraan, karena pakaian dalamnya tidak tersimpan.',K,['^shitagi','^lengandalam','^hakama'],('pakaian','shitagi, hakama','^(shitagi|lengandalam|hakama)__','Rami atau sutra',.35,.05))
b_kaki=('kaki','Kaus kaki dan sandal','Kaus kaki belah di ibu jari, supaya tali sandal bisa lewat. Sandalnya dari jerami, murah dan mudah diganti.',K,['^kyahan','^tabi','^waraji'],('pakaian','kyahan, tabi, waraji','^(kyahan|tabi|waraji)__','Kain, jerami',.6,.15))
b_katana=('katana','Katana','Pedang panjang melengkung bermata satu. Diselipkan dengan mata ke atas supaya bisa ditarik dan ditebaskan dalam satu gerakan. Bentuknya contoh umum.|A long curved single-edged sword. It is worn edge up so it can be drawn and cut with in one motion. This one is a common type.',K,['^katana','^sarung'],('senjata','katana','^(katana|sarung)__','Baja, kayu berlak',.0,.1,dict(gulir=.6)))
b_waki=('wakizashi','Wakizashi','Pedang pendek pasangan katana. Dipakai saat pedang panjang patah atau tempatnya sempit. Contoh umum.|The short partner of the katana, for when the long sword broke or space was tight. A common type.',K,['^wakizashi'],('senjata','wakizashi','^wakizashi__','Baja, kayu berlak',.3,.15))
b_selempang=('selempang','Selempang pedang','Kain yang menahan kedua sarung pedang di pinggang. Letak dan warnanya perkiraan kami.|The cloth that holds both scabbards at the waist. Its position and colour are our estimate.',K,['^selempang'],None)
URUT11=['shitagi','kyahan','suneate','haidate','kote','do','obi','katana','menpo','helm','cabut']; IKUT11=dict(lengandalam='shitagi',hakama='shitagi',tabi='kyahan',waraji='kyahan',bahukain='kote',sarung='katana',wakizashi='katana',selempang='katana')
RUANG11=[[0,.45,.16],[7,.6,.16],[9.6,.58,.40],[10.6,.95,.42]]
def paket(id_,bahan,langkah,bagian,bongkar,tur,banding,sumber,urut,ikut,datang={},iv=(),**isi):
    """langkah: (id bagian untuk gambar kecil, nama, teks, kenapa, tombol, keyakinan). bagian: (id, nama, teks, keyakinan, pola jala, inventaris atau None) ; inventaris: (kat, sebutan, pola jala, bahan, azimut, elevasi[, tambahan]). bongkar: (id bagian atau (nama, teks, keyakinan)) urut tahap"""
    O='/home/claude/zirah/page/armours/'+id_+'/'; b=base64.b64decode(json.load(open(O+'model.json'))['glb']); n=struct.unpack('<I',b[12:16])[0]; N_=[x['name'] for x in json.loads(b[20:20+n])['nodes'] if '__' in x.get('name','')]; dipakai={x.split('__')[1] for x in N_}|set(N_); grup={'helm' if x.startswith('kabuto') else x.split('__')[0] for x in N_}
    ps={}
    def t(o,k=''):
        if k in LEWAT: return o
        if isinstance(o,str):
            if '|' not in o: return o
            a,e=o.split('|',1); ps[a]=e; return a
        if isinstance(o,dict): return {q:t(v,q) for q,v in o.items()}
        return [t(x,k) for x in o] if isinstance(o,(list,tuple)) else o
    def langkah_(jala): return min(urut.index(ikut.get(g,g))+1 for g in grup if (g==jala or re.search(jala,g+'__x')))
    B_=[dict(id=x[0],nama=x[1],teks=x[2],keyakinan=x[3],kena=[[q] if isinstance(q,str) else list(q) for q in x[4]]) for x in bagian if x[4]]; I=[]
    for x in [*bagian,*iv]:
        if not x[5]: continue
        v=x[5]; I.append(dict(id=id_+'_'+x[0],kat=v[0],nama=x[1],sebutan=v[1],jala=v[2],langkah=langkah_(v[2]),bahan=v[3],teks=x[2],keyakinan=x[3],az=v[4],el=v[5])|(v[6] if len(v)>6 else {}))
    I.sort(key=lambda a:a['langkah']); nomor={a['id'][len(id_)+1:]:i for i,a in enumerate(I)}; cari={x[0]:x for x in [*bagian,*iv]}
    z=dict(id=id_,nama='',tahun=0,tempat='',sub='',peta={},lambang='',pembuka='',bahan={n:v for n,v in bahan.items() if n in dipakai},urut=list(urut),ikut={a:b for a,b in ikut.items() if a in grup},datang={g:(datang.get(g) or DATANG[g]) for g in sorted(grup)})|isi
    z|=dict(langkah=[dict(nama=x[1],petak=nomor[x[0]],teks=x[2],kenapa=x[3],tombol=x[4],keyakinan=x[5]) for x in langkah])
    if bongkar: z['bongkar']=[dict(nama='Helm utuh',teks='Geser untuk melihat susunan helm ini dari luar ke dalam.')]+[dict(nama=x[1],teks=x[2],keyakinan=x[3]) for x in [cari[y] if isinstance(y,str) else (None,*y) for y in bongkar]]
    z|=dict(bagian=B_,tur=tur,inventaris=I,banding={k:dict(isi=v[0],kenapa=v[1],t=v[2]) for k,v in banding.items()},sumber=[dict(klaim=a,judul=b,url=c) for a,b,c in sumber]); z=t(z)
    json.dump(z,open(O+'armour.json','w'),ensure_ascii=False); open('/home/claude/zirah/bengkel/'+id_+'/translations.txt','w').write('\n'.join(a+'|'+b for a,b in ps.items())+'\n'); print(id_,'pasangan teks',len(ps))
