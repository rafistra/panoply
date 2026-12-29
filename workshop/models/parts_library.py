"""Pustaka bagian: tiap zirah = resep yang menyebut bagian dari page/parts/.  Dijalankan dari mana saja.
  python3 parts_library.py daftar                       bagian yang ada dan dipakai siapa saja
  python3 parts_library.py pecah <id> [...]             model utuh hasil ekspor() -> resep; bagian yang sudah ada di pustaka dipakai lagi, yang baru ditambahkan
  python3 parts_library.py baru <idBaru> dari <id> helm=helmet-flat-top jubah=-   zirah baru dari resep lama; bagian ditukar (jenis=bagian) atau dibuang (jenis=-)
  python3 parts_library.py ganti <bagian> dari <id>     satu bagian diganti isinya dengan bagian sejenis dari model utuh, langsung berlaku di semua resep
  python3 parts_library.py bersih                       hapus bagian yang tidak dipakai resep mana pun
Resep (model.json): {"resep":1,"isi":[[nama jala di zirah, bagian, jala di bagian],...],"rangka":...,"gerak":...,"benda":...}.  Warna, lambang ada di armour.json; tingkat lusuh di web/src/data/wear.json."""
import json,base64,struct,hashlib,os,sys,glob,re,collections
import numpy as np
AKAR='/home/claude/zirah';BG=AKAR+'/page/parts';_CT={5126:'<f4',5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4'};_NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
TETAP={'skeleton','spurs-ksatria'}   # taji dipasang tools/prepare_data.py, jadi tidak ada di resep mana pun
NAMA=AKAR+'/bengkel/part_names.json'
# jenis bagian -> awal nama berkasnya
JENIS_EN=dict(celana='chausses',baju='shirt',mitten='mittens',topi='cap',topi_baja='steel-cap',tudung='coif',sarung='scabbard',pedang='sword',perisai='shield',busur='bow',helm='helmet',jubah='surcoat',sabuk='belt',mantel='mantle',taji='spurs',lutut='poleyns',manekin='mannequin',janggut='beard',sepatu='shoes',tombak='spear',gada='mace')
berkas=lambda id_:AKAR+'/page/data/mannequin_male.json' if id_=='ksatria' else f'{AKAR}/page/armours/{id_}/model.json'
def semua():return ['ksatria']+[os.path.basename(os.path.dirname(f)) for f in sorted(glob.glob(AKAR+'/page/armours/*/model.json'))]
def jenis(n):
    b=n.split('__')[0]
    if b.startswith('kabuto'):return 'helm'
    for p,j in(('celana','celana'),('ikat_lutut','celana'),('baju_rantai','baju'),('sarung_tangan','mitten'),('telapak','mitten'),('topi_kain','topi'),('topi_baja','topi_baja'),('tudung','tudung'),('sarung','sarung'),('sabuk_pedang','sarung'),('pedang','pedang'),('perisai','perisai'),('tarik','busur'),('busur','busur'),('lepas','busur')):
        if b.startswith(p):return j
    return b
def bongkar_glb(b):n=struct.unpack('<I',b[12:16])[0];return json.loads(b[20:20+n]),b[28+n:]
def isi_jala(g,D,nd):
    """satu jala apa adanya: {atribut:(accessor,bufferView,bytes)}, ditambah catatan node (tahap helm)"""
    q=g['meshes'][nd['mesh']]['primitives'][0];o={}
    for at,i in[*q['attributes'].items(),('I',q['indices'])]:
        a=dict(g['accessors'][i]);w=dict(g['bufferViews'][a.pop('bufferView')]);s=w.pop('byteOffset',0);w.pop('buffer');o[at]=(a,w,bytes(D[s:s+w['byteLength']]))
    return dict(a=o,node={k:v for k,v in nd.items() if k not in('mesh','name','skin')},kulit='skin' in nd)
def larik(x):a,w,b=x;c=_NC[a['type']];t=np.dtype(_CT[a['componentType']]);st=w.get('byteStride') or t.itemsize*c;return np.frombuffer(b,'u1')[:st*a['count']].reshape(a['count'],st)[:,:t.itemsize*c].copy().view(t).reshape(-1,c)
def bobot_padat(m):
    J,W=larik(m['a']['JOINTS_0']).astype(int),larik(m['a']['WEIGHTS_0']).astype(float)/255;B=np.zeros((len(J),64));np.add.at(B,(np.arange(len(J))[:,None],J),W);return B
def sama(x,y):
    """bentuk sama persis; arah permukaan dan bobot boleh berbeda sebesar pembulatan"""
    if x['kulit']!=y['kulit'] or x['a'].keys()!=y['a'].keys() or x['node']!=y['node']:return False
    for k in x['a']:
        if x['a'][k][2]==y['a'][k][2]:continue
        if k=='NORMAL':
            p,q=[larik(m['a'][k])[:,:3].astype(float) for m in(x,y)];c=(p*q).sum(1)/np.maximum(np.linalg.norm(p,axis=1)*np.linalg.norm(q,axis=1),1e-9)
            if c.min()<.999:return False
        elif k in('JOINTS_0','WEIGHTS_0'):
            if np.abs(bobot_padat(x)-bobot_padat(y)).max()>.021:return False
        else:return False
    return True
kunci=lambda m:hashlib.md5(m['a']['POSITION'][2]+m['a']['I'][2]).hexdigest()
def tulis(nama,J):
    """J: {nama jala: jala}. Isi yang kembar di dalam satu bagian disimpan sekali."""
    bb=bytearray();ada={};o={}
    for n,m in J.items():
        q={}
        for at,(a,w,b) in m['a'].items():
            if b not in ada:ada[b]=len(bb);bb.extend(b+b'\0'*(-len(b)%4))
            q[at]=[a,{**w,'byteOffset':ada[b]}]
        o[n]={'a':q,**({'node':m['node']} if m['node'] else {}),**({'kulit':1} if m['kulit'] else {})}
    os.makedirs(BG,exist_ok=True);json.dump({'jala':o,'b':base64.b64encode(bytes(bb)).decode()},open(f'{BG}/{nama}.json','w'),separators=(',',':'))
_kas={}
def baca(nama):
    if nama not in _kas:
        j=json.load(open(f'{BG}/{nama}.json'));D=base64.b64decode(j['b']);_kas[nama]={n:dict(a={at:(a,{k:v for k,v in w.items() if k!='byteOffset'},D[w['byteOffset']:w['byteOffset']+w['byteLength']]) for at,(a,w) in m['a'].items()},node=m.get('node',{}),kulit='kulit' in m) for n,m in j['jala'].items()}
    return _kas[nama]
def rakit(j):
    """resep -> glb utuh, sama dengan yang dirakit situs"""
    bb=bytearray();acc=[];bv=[];mesh=[];nodes=[]
    def tb(a,w,b):bv.append({'buffer':0,'byteOffset':len(bb),**w});bb.extend(b+b'\0'*(-len(b)%4));acc.append({'bufferView':len(bv)-1,**a});return len(acc)-1
    for n,bg,jl in j['isi']:
        m=baca(bg)[jl];q={at:tb(*x) for at,x in m['a'].items()};i=q.pop('I');mesh.append({'name':n,'primitives':[{'attributes':q,'indices':i}]});nodes.append({'mesh':len(mesh)-1,'name':n,**({'skin':0} if m['kulit'] else {}),**m['node']})
    r=baca('skeleton') if False else json.load(open(BG+'/skeleton.json'));s=len(nodes);nodes+=[{**x,**({'children':[c+s for c in x['children']]} if 'children' in x else {})} for x in r['tulang']];a,w=r['balik'];ib=tb(a,w,base64.b64decode(r['b']))
    js=json.dumps({'asset':{'version':'2.0','generator':'parts_library.py'},'extensionsUsed':['KHR_mesh_quantization'],'extensionsRequired':['KHR_mesh_quantization'],'scene':0,'scenes':[{'nodes':[*range(s),*[s+x for x in r['akar']]]}],'nodes':nodes,'skins':[{'joints':[s+x for x in r['sendi']],'inverseBindMatrices':ib,'skeleton':s+r['akar'][0]}],'meshes':mesh,'accessors':acc,'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]},separators=(',',':')).encode();js+=b' '*(-len(js)%4)
    return struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bytes(bb)
def rangka_dari(g,D):
    s=min(i for i,n in enumerate(g['nodes']) if 'mesh' not in n);k=g['skins'][0];a=dict(g['accessors'][k['inverseBindMatrices']]);w=dict(g['bufferViews'][a.pop('bufferView')]);o=w.pop('byteOffset',0);w.pop('buffer')
    return {'tulang':[{**x,**({'children':[c-s for c in x['children']]} if 'children' in x else {})} for x in g['nodes'][s:]],'akar':[i-s for i in g['scenes'][0]['nodes'] if i>=s],'sendi':[x-s for x in k['joints']],'balik':[a,w],'b':base64.b64encode(D[o:o+w['byteLength']]).decode()}
def pecah(ids):
    R={};J={};akar=None
    for id_ in ids:
        j=json.load(open(berkas(id_)));
        if 'glb' not in j:print(id_,'sudah berupa resep');continue
        g,D=bongkar_glb(base64.b64decode(j.pop('glb')));r=rangka_dari(g,D);f=BG+'/skeleton.json'
        if not os.path.exists(f):os.makedirs(BG,exist_ok=True);json.dump(r,open(f,'w'),separators=(',',':'))
        assert json.load(open(f))==json.loads(json.dumps(r)),(id_,'rangka badannya berbeda, tidak bisa memakai pustaka ini')
        assert [i for i,n in enumerate(g['nodes']) if 'mesh' in n]==list(range(len(g['meshes'])))
        R[id_]=j;J[id_]=[(nd['name'],isi_jala(g,D,nd)) for nd in g['nodes'] if 'mesh' in nd]
    # cari di pustaka dulu, lalu kelompokkan yang baru menurut jenis dan pemakainya
    ada=collections.defaultdict(list)
    for f in sorted(glob.glob(BG+'/*.json')):
        n=os.path.basename(f)[:-5]
        if n!='skeleton':[ada[kunci(m)].append((m,n,jl)) for jl,m in baca(n).items()]
    K=collections.defaultdict(list);letak={}
    for id_ in sorted(R,key=lambda i:i=='ksatria'):       # versi paket (lebih baru) jadi acuan, bukan ksatria
        for n,m in J[id_]:
            k=kunci(m);t=next(((bg,jl) for q,bg,jl in ada[k] if sama(q,m) and jenis(jl)==jenis(n)),None)
            if t:letak[id_,n]=t;continue
            c=next((c for c in K[k] if sama(c['m'],m) and jenis(c['n'])==jenis(n)),None)
            if c is None:c=dict(m=m,n=n,p=[]);K[k].append(c)
            c['p'].append((id_,n))
    G=collections.OrderedDict()
    for L in K.values():
        for c in L:G.setdefault((jenis(c['n']),tuple(sorted({i for i,_ in c['p']}))),[]).append(c)
    N=json.load(open(NAMA)) if os.path.exists(NAMA) else {}
    for (jn,pk),L in G.items():
        a=N.get(jn+'|'+'+'.join(pk)) or (f'{JENIS_EN.get(jn,jn)}-{pk[0]}' if len(pk)==1 else f'{JENIS_EN.get(jn,jn)}-{len(pk)}x-{pk[0]}');a=a.replace('_','-');b=a;i=2
        while os.path.exists(f'{BG}/{b}.json'):b=f'{a}-{i}';i+=1
        U={}
        for c in L:
            n=c['n'];assert n not in U,n;U[n]=c['m']
            for q in c['p']:letak[q]=(b,n)
        tulis(b,U);print('bagian baru',b,len(U),'jala, dipakai',', '.join(pk))
    for id_,j in R.items():
        json.dump({'resep':1,'isi':[[n,*letak[id_,n]] for n,_ in J[id_]],**j},open(berkas(id_),'w'),separators=(',',':'),ensure_ascii=False)
def resep(id_):return json.load(open(berkas(id_)))
def pemakai():
    P=collections.defaultdict(set)
    for i in semua():
        for _,b,_ in resep(i).get('isi',[]):P[b].add(i)
    return P
if __name__=='__main__':
    A=sys.argv[1:] or ['daftar']
    if A[0]=='pecah':pecah(A[1:])
    elif A[0]=='daftar':
        P=pemakai();t=h=0
        for f in sorted(glob.glob(BG+'/*.json')):
            n=os.path.basename(f)[:-5]
            if n=='skeleton':continue
            s=os.path.getsize(f);t+=s;h+=s*max(len(P[n])-1,0);print(f'{n:30}{s//1024:5} KB  {len(P[n])}x  {", ".join(sorted(P[n]))}')
        print(len(P),'bagian,',round(t/1e6,1),'MB; salinan yang tidak perlu lagi disimpan',round(h/1e6,1),'MB')
    elif A[0]=='baru':
        b_,_,a_=A[1:4];j=resep(a_);T=dict(x.split('=') for x in A[4:]);I=[];sudah=set();assert not os.path.exists(berkas(b_)),b_+' sudah ada'
        for n,b,jl in j['isi']:
            k=jenis(n)
            if k not in T:I.append([n,b,jl]);continue
            if k in sudah or T[k]=='-':continue
            sudah.add(k);I+=[[x,q,x] for q in T[k].split('+') for x in baca(q)]
        assert set(T)-{jenis(n) for n,*_ in j['isi']}==set(),'jenis tidak ada di resep asal';j['isi']=I;os.makedirs(os.path.dirname(berkas(b_)),exist_ok=True);json.dump(j,open(berkas(b_),'w'),separators=(',',':'),ensure_ascii=False);print('resep',b_,len(I),'jala. Lanjut: armour.json (teks, warna, sumber), web/src/data/armours.json, web/src/data/wear.json')
    elif A[0]=='ganti':
        b_,_,a_=A[1:4];g,D=bongkar_glb(base64.b64decode(resep(a_)['glb']));J={nd['name']:isi_jala(g,D,nd) for nd in g['nodes'] if 'mesh' in nd};L=dict(baca(b_));H=[n for n in L if n not in J];assert not H,('jala tidak ada di model baru',H);tulis(b_,{n:J[n] for n in L});print(b_,'diganti; berlaku untuk',', '.join(sorted(pemakai()[b_])),'- jatuhnya kain di pose dan gambar kecil perlu dihitung ulang')
    elif A[0]=='bersih':
        P=pemakai()
        for f in glob.glob(BG+'/*.json'):
            n=os.path.basename(f)[:-5]
            if n not in TETAP and not P[n]:os.remove(f);print('dihapus',n)
