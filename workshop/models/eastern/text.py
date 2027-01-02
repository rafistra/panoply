"""Menyusun teks dua bahasa menjadi armour.json, content.js, stories.json, dan translations/.
    python3 workshop/models/run.py workshop/models/eastern/text.py <id> ...     (tanpa id: semua yang punya data.py; tambahkan --periksa untuk memeriksa saja tanpa menulis)
Sumbernya workshop/models/<id>/data.py. Tiap teks ditulis 'Indonesia|English'. Bentuk, bahan, dan urutan pasang dibaca dari parts.json buatan build.py."""
import sys,os,json,re,runpy
from pathlib import Path
import numpy as np
A=Path(__file__).resolve().parents[3]; M=A/'workshop/models'
sys.path[:]=[x for x in sys.path if Path(x or '.').resolve()!=Path(__file__).resolve().parent]      # weapons.py di sini bukan weapons.py milik modelkit
_s,_b=(runpy.run_path(str(Path(__file__).with_name(f))) for f in('standalone.py','parts.py')); mandiri,janggal,urai=_s['mandiri'],_s['janggal'],_b['urai']; UR,US={},{}
Y=dict(t='terbukti',d='ditafsirkan',p='perkiraan')
def dua(s):
    a=[x.strip() for x in s.split('|')]; assert len(a) in(1,2) and all(a),('teks harus Indonesia|English',s); return a if len(a)==2 else a*2
def L(grup,kat,nama,bahan,teks,q,a,y,s=(),k=None,sebutan='',jala=None,tb=None): return dict(grup=grup,kat=kat,nama=nama,bahan=bahan,teks=teks,q=q,a=a,y=y,s=list(s),k=k,sebutan=sebutan,jala=jala,tb=tb)
# ---- bagian yang sama di banyak zirah ----
def celana(teks,q,a,y='p',s=(),nama='Celana wol|Wool trousers',bahan='Wol|Wool',**k): return L('celana','pakaian',nama,bahan,teks,q,a,y,s,**k)
def sepatu(teks,q,a,y='p',s=(),nama='Sepatu kulit rendah|Low leather shoes',bahan='Kulit|Leather',grup='sepatu',**k): return L(grup,'pakaian',nama,bahan,teks,q,a,y,s,**k)
def bot(teks,q,a,y='p',s=(),nama='Sepatu bot kulit|Leather boots',bahan='Kulit|Leather',**k): return L('bot','pakaian',nama,bahan,teks,q,a,y,s,**k)
def lilit(teks,q,a,y='p',s=(),nama='Lilitan betis|Leg wraps',bahan='Wol|Wool',**k): return L('lilit','pakaian',nama,bahan,teks,q,a,y,s,**k)
TAHAP=dict(dalam=('Lapisan dalam|Lining','Lapisan kain atau kulit supaya logam tidak langsung mengenai kepala. Bagian seperti ini jarang selamat, jadi bentuknya perkiraan.|Cloth or leather, so the metal does not rest on the head. Parts like this rarely survive, so its shape is an estimate.','p'),
 rambut_dalam=('Lapisan dalam rambut|Inner layer of hair','Bagian dalam rambut. Kami membuatnya supaya rambut ini tampak penuh dari semua sisi.|The inside of the hair. We made it so the hair looks full from every side.','p'),
 tali=('Tali dagu|Chin strap','Tali kulit yang menahan helm saat kepala bergerak. Bentuknya perkiraan.|A leather strap that holds the helmet when the head moves. Its shape is an estimate.','p'))
IKUT=dict(janggut=('Janggut|Beard','Rambut dan janggut pada manekin ini perkiraan kami.|The hair and beard on this mannequin are our estimate.','p'),rambut=('Rambut|Hair','Rambut pada manekin ini perkiraan kami.|The hair on this mannequin is our estimate.','p'))
# ---- penyusun ----
def titik(V,ka=.35):
    c=np.median(V,0); d=np.array([np.sin(ka),0,np.cos(ka)]); n=V[np.argmax(V@d-1.6*np.abs(V[:,1]-c[1])-.4*np.abs(V[:,0]-c[0]-.03))]; return [round(float(x),3) for x in n]
def ruang_kamera(urut,G):
    # [langkah, setengah lebar, tinggi]: bingkai melebar saat topi atau senjata yang tinggi dipasang, supaya tidak terpotong
    # tombak yang sangat panjang (puncak di atas 2 m) tampak utuh di langkahnya sendiri; di langkah berikutnya kamera mendekat lagi, supaya orangnya tidak jadi kecil
    x,y=.45,.16; R=[[0,x,y]]
    for k,g in enumerate(urut):
        v=np.concatenate(G(g)) if G(g) else np.zeros((1,3)); a,b=max(x,round(float(np.abs(v[:,0]).max())+.02,2)),max(1. if y>2 else y,round(float(v[:,1].max())+.05,2))
        if (a,b)!=(x,y): R+=[[k,x,y],[round(k+.6,1),a,b]]; x,y=a,b
    return [r for j,r in enumerate(R) if j==0 or r!=R[j-1] and not(j==1 and r[0]==0)]
def susun(z,lapor):
    from modelkit import buka_glb,AKAR
    i=z['id']; P=json.load(open(M/i/'parts.json')); J,_,E,_=buka_glb(f'{AKAR}/page/armours/{i}/model.json'); V={n:np.asarray(m[0],float).reshape(-1,3) for n,m in J.items() if '__' in n}; K={}; P['ikut']={a:b for a,b in P['ikut'].items() if any(n.split('__')[0]==a for n in V)}; ID=lambda s,batas=None,apa='':catat(s,K,batas,apa,lapor,i)
    G=lambda g:[v for n,v in V.items() if (n.startswith('kabuto') if g=='helm' else n.split('__')[0]==g)]; lap={l['grup']:l for l in z['lapis']}
    if set(lap)==set(P['urut']): lap={g:lap[g] for g in P['urut']}; z['lapis']=list(lap.values())      # urutan pakai mengikuti modelnya
    if list(lap)!=P['urut']: lapor.append(f"{i}: lapis {list(lap)} tidak sama dengan urut {P['urut']}"); return None
    o=dict(id=i,nama=ID(z['n']),tahun=z['tahun'],tempat=ID(z['tempat']),sub=ID(z['p']),peta=dict(w=z['w'],x=ID(z['x'],170,'peta')),lambang=z['cari'],pembuka=ID(z['pembuka'],200,'pembuka'),bahan=P['bahan'],urut=P['urut'],ikut=P['ikut'],tunda=[g for g in P['urut'] if g=='perisai'])
    arah=dict(helm=[0,.30,0,1.02],pakaian=[0,.03,.20,1.10],zirah=[0,.05,.25,1.08],senjata=[-.25,.05,.15,1]); atas={'baju','tunik','kemeja','kaftan','berlapis','zupan','jaket','rantai','tudung','torque','grivna','leher','kerah'}
    def dt(g): l=lap[P['ikut'].get(g,g)]; return [0,.45,0,1.10] if g in atas else [.15,0,.32,1] if g=='perisai' else [0,-.12,.10,1.10] if g in('bot','sepatu','sandal','selop','lilit','celana','betis','kaki') else arah['helm' if g=='helm' else l['kat']]
    o['datang']={g:dt(g) for g in P['grup']}; o['sembunyi']=P['sembunyi']; h=P['urut'].index('helm') if 'helm' in lap else None
    if h is not None:
        o['dekat']=[[h+.02,h+1.02]]; top=max(float(v[:,1].max()) for v in G('helm'))
        if top>.24: o['atas_dekat']=round(top+.10,2)
    o['ruang']=z.get('ruang') or ruang_kamera(P['urut'],G)
    if h is not None and max(float(np.abs(v[:,0]).max()) for v in G('helm'))>.35: o['dekat']=[]      # topi yang sangat lebar: jangan didekati, sisinya terpotong
    o['langkah'],o['bagian'],o['inventaris']=[],[],[]; main={}
    for n,l in enumerate(z['lapis']):
        g=l['grup']; nm=dua(l['nama']); nama=ID(l['nama'],34,f'{g} nama'); tk,tk2=ID(l['teks'],110,f'{g} teks'),dua(l['teks']); ID(l['a'],150,f'{g} jawaban'); l['m']=mandiri(i,g,l['a']); a,a2=ID(l['m']),dua(l['m']); janggal(a) and l['m']==l['a'] and lapor.append(f'{i}.{g}: jawaban tidak berdiri sendiri: {a[:60]}')
        kerja=('Ambil ','Take the ') if l['kat']=='senjata' else ('Pasang ','Put on the ') if l['kat'] in('helm','zirah') else ('Pakai ','Put on the '); kc=lambda s:s if s[:1].isupper() and s.split()[0] in('SN-42',) else s[:1].lower()+s[1:]
        tb=l['tb'] or kerja[0]+kc(nm[0])+'|'+kerja[1]+kc(nm[1]); tb=tb if max(map(len,dua(tb)))<=34 else 'Pasang bagian ini|Add this piece'
        o['langkah'].append(dict(nama=nama,petak=n,teks=tk,kenapa=a,tombol=ID(tb),keyakinan=Y[l['y']])); gab=[tk2[0]+' '+a2[0],tk2[1]+' '+a2[1]]; bt=ID('|'.join(gab) if max(map(len,gab))<=210 else l['m'])
        ikt=[x for x,y in P['ikut'].items() if y==g and x not in IKUT and x not in z.get('tambahan',{})]
        if g!='helm': o['bagian'].append(dict(id=g,nama=nama,teks=bt,keyakinan=Y[l['y']],kena=[[f'^{x}__'] for x in [g]+ikt]))
        if l['sebutan']: K.setdefault(l['sebutan'],l['sebutan'])
        iv=dict(id=f'{i}_{g}',kat=l['kat'],nama=nama,sebutan=l['sebutan'],jala='helm' if g=='helm' else l['jala'] or (f'^({"|".join([g]+ikt)})__' if ikt else f'^{g}__'),langkah=n+1,bahan=ID(l['bahan']),teks=tk,keyakinan=Y[l['y']],az=.35,el=.08)
        pj=max((float(np.ptp(v[:,1])) for v in G(g)),default=0)
        if l['kat']=='senjata' and g!='perisai': iv['gulir']=.75 if g in('tombak','falx','pedang','spatha','sabel','gada','palu','cambuk','kapak','akinakes','belati','pisau') else .5
        o['inventaris'].append(iv); main[g]=n
        if g!='helm': UR[iv['id']]=urai(l,[g]+ikt,{n:(len(v),float(np.prod(np.sort(np.ptp(v,0))[1:]))) for n,v in V.items()},ID,Y,[f'{i}_{s}' for s in l['s']],z['w'])
    for g,t in {**{x:IKUT[x] for x in P['ikut'] if x in IKUT},**z.get('tambahan',{})}.items(): o['bagian'].append(dict(id=g,nama=ID(t[0]),teks=ID(t[1],210,g),keyakinan=Y[t[2]],kena=[[f'^{g}__']]))
    sh=z.get('tahap',{}); th={n[7:].split('__')[0]:e['tahap'] for n,e in E.items() if e and n.startswith('kabuto')}; ps={}
    if h is not None:
        kurang=[s for s in th if s not in sh and s not in TAHAP]
        if kurang: lapor.append(f'{i}: tahap helm tanpa teks: {kurang}'); return None
        ut=z.get('utuh') or ('Helm utuh|Whole helmet','Geser untuk melihat susunan helm ini dari luar ke dalam.|Drag to see how this helmet is built, from the outside in.'); o['bongkar']=[dict(nama=ID(ut[0]),teks=ID(ut[1]))]
        for s in sorted(th,key=lambda s:th[s]):
            t=sh.get(s) or TAHAP['rambut_dalam' if s=='dalam' and z.get('utuh') and 'dalam_kain' not in z else s]; b=dict(nama=ID(t[0],34,s),teks=ID(t[1],210,s),keyakinan=Y[t[2]]); o['bagian'].append(dict(id='helm_'+s,**b,kena=[[f'^kabuto_{s}(__|$)']]))
            if th[s] not in ps: ps[th[s]]=1; o['bongkar'].append(b)
    br=(lambda *a:next((x for x in a if x in lap),None)); pk=[l['grup'] for l in z['lapis'] if l['kat']=='zirah' and l['grup']!='perisai' and l['grup'] not in('betis','kaki','paha','lutut','sarungtangan','kerah','leher','tudung')]; sj=[l['grup'] for l in z['lapis'] if l['kat']=='senjata' and l['grup']!='perisai']
    wakil=dict(helm=br('helm'),badan=z.get('badan') or (pk[-1] if pk else br('tunik','kaftan','kemeja','jaket')),perisai=br('perisai'),kaki=br('betis','kaki','bot','sepatu','sandal','selop','umbai_kaki'),senjata=z.get('senjata') or (sj[0] if sj else None)); tiada=dict(helm=('Tanpa helm.|No helmet.'),perisai=('Ia tidak membawa perisai.|He carries no shield.'),kaki=('Kakinya telanjang.|He goes barefoot.'),senjata=('Tanpa senjata di tangan.|No weapon in hand.')); o['banding']=dict(semua=dict(isi=ID(z['semua'][0],110,'semua'),kenapa=ID(z['semua'][1],150,'semua'),t=len(lap)))
    for t,g in wakil.items():
        if g: l=lap[g]; o['banding'][t]=dict(isi=ID(l['teks']),kenapa=ID(l['m']),t=main[g]+1)
        else: o['banding'][t]=dict(isi=ID(z.get('tiada',{}).get(t) or tiada[t]),kenapa=ID(z['tanpa'][t],150,t),t=len(lap))
    for s in {s for l in z['lapis'] for s in l['s']}: k,j,u=z['sumber'][s]; US[f'{i}_{s}']=dict(klaim=ID(k),judul=ID(j),url=u)
    o['sumber']=[dict(klaim=ID(k),judul=ID(j),url=u) for k,j,u in z['sumber']]
    hd=[g for g in ([ 'helm'] if h is not None else [])+[wakil['badan']]+[g for g in pk if g!=wakil['badan']]+[g for g in lap if lap[g]['kat']=='pakaian' and g not in('celana','sepatu','bot','lilit','sandal','selop')] if g and G(g)][:4]; T=[]; hen=[]
    inti=next((x for x in('kubah','tempurung','ikal','haube') if x in th),None)      # bagian helm yang dituju kamera tur
    for g in hd:
        n=main[g]; kb=V.get(next((m for m in V if m.startswith(f'kabuto_{inti}')),''),None) if g=='helm' else None; p=titik(kb if kb is not None else np.concatenate(G(g))); T.append([n+1,*p,[.35,.1,1],dua(lap[g]['nama'])])
        hen.append([f'helm_{inti}' if g=='helm' and inti else g,ID(lap[g]['q']),p,.35,.08 if g!='helm' else .10,.62 if g=='helm' else .95,ID(lap[g]['a'])])
    o['tur']=dict(t=len(lap),henti=hen)
    S=z['S']; c=dict(n=dua(z['n']),p=dua(z['p']),**({} if z['tahun']<0 else dict(th=z.get('th') or str(z['tahun']))),bk=z.get('bk','europe'),**({'tokoh':1} if z.get('tokoh') else {}),u=[dua(z['lapis'][0]['nama']),dua(z['lapis'][-1]['nama'])],S=dict(q=dua(S['q']),a=dua(S['a']),k=S['k'],y=Y[S['y']],l=dua(S['l']),d=[[dua(j),dua(v)] for j,v in zip(('Kedudukan|Rank','Wilayah|Region','Senjata|Weapons','Dasar model|Based on'),z['d'])],s=S['s']),
        L=[dict(q=dua(z['buka'][0]),a=dua(z['buka'][1]),s=z['buka'][2])]+[dict(q=dua(l['q']),a=dua(l['a']),s=l['s'],**({'k':l['k']} if l['k'] else {})) for l in z['lapis']],T=T,X=dua(z['X']),KS=list(z['kisah']))
    ks={k:dict(j=dua(j),s=dua(s),t=dua(t),u=[dua(z['sumber'][u][1]),z['sumber'][u][2]]) for k,(j,s,t,u) in z['kisah'].items()}
    n=len(z['sumber']); pakai=[x for l in c['L'] for x in l['s']]+S['s']+[v[3] for v in z['kisah'].values()]; [lapor.append(f'{i}: nomor sumber {x} tidak ada') for x in pakai if not 0<=x<n]; [lapor.append(f'{i}: kisah {k} tidak ada') for k in [S['k']]+[l['k'] for l in z['lapis'] if l['k']] if k not in ks]
    for t in teks(o)+teks(c)+teks(ks):
        if '—' in t or re.search(r'(?<!\d)–|–(?!\d)',t): lapor.append(f'{i}: tanda pisah panjang: {t[:60]}')
    return o,c,ks,K
def teks(x): return [x] if isinstance(x,str) else [t for v in(x.values() if isinstance(x,dict) else x if isinstance(x,(list,tuple)) else []) for t in teks(v)]
def catat(s,K,batas,apa,lapor,i):
    a,b=dua(s)
    if batas and max(len(a),len(b) if apa!='peta' else 0)>batas: lapor.append(f'{i}: {apa} {len(a)}/{len(b)} huruf, batas {batas}: {a[:50]}')
    if K.get(a,b)!=b: lapor.append(f'{i}: dua terjemahan untuk "{a[:50]}"')
    K.setdefault(a,b); return a
def sisip(f,ganti,pola,akhir):
    """ganti: kunci -> baris utuh. Baris dengan kunci yang sama diganti, sisanya ditambah sebelum baris terakhir yang cocok dengan akhir"""
    B=(A/f).read_text(encoding='utf-8').split('\n'); ada=set()
    for n,b in enumerate(B):
        m=re.match(pola,b)
        if m and m[1] in ganti: B[n]=ganti[m[1]]; ada.add(m[1])
    return B,[v for k,v in ganti.items() if k not in ada]
def utama(ids):
    if ids and ids[0].startswith('--awal='):      # mulai lagi dari isi berkas pada suatu commit, supaya teks yang sudah diganti tidak tertinggal
        import subprocess; r=ids.pop(0)[7:]; [(A/f).write_bytes(subprocess.run(['git','show',f'{r}:{f}'],cwd=A,capture_output=True,check=True).stdout) for f in('web/src/data/content.js','web/src/data/stories.json','translations/additions.txt','translations/unchanged.txt')]
    hanya_periksa='--periksa' in ids; ids=[x for x in ids if x!='--periksa']
    ids=ids or sorted(p.parent.name for p in M.glob('*/data.py') if '\nsemua=(' in p.read_text(encoding='utf-8'))
    lapor=[]; C,KS,K={},{},{}; D=lambda s:json.dumps(s,ensure_ascii=False)
    for i in ids:
        z=runpy.run_path(str(M/i/'data.py'),init_globals=dict(L=L,celana=celana,sepatu=sepatu,bot=bot,lilit=lilit))['Z']; r=susun(z,lapor)
        if not r: continue
        o,c,ks,k=r; p=A/f'assets/site/armours/{i}/armour.json'; hanya_periksa or p.write_text(json.dumps(o,ensure_ascii=False,indent=1)+'\n',encoding='utf-8'); C[i]=f'{i}:'+json.dumps(c,ensure_ascii=False,separators=(',',':'))+','
        for q,v in ks.items(): assert q not in KS,('kunci kisah ganda',q); KS[q]=f' "{q}": '+D(v)+','
        for a,b in k.items():
            if K.get(a,b)!=b: lapor.append(f'{i}: terjemahan lain di zirah baru: {a[:60]}')
            K.setdefault(a,b)
    semua={}; T=A/'translations'
    for f in ['initial.txt']+[f'en_{n}.txt' for n in range(1,8)]+['additions.txt']: semua.update(b.split('|',1) for b in (T/f).read_text(encoding='utf-8').rstrip('\n').split('\n') if '|' in b)
    if hanya_periksa:      # tidak menulis apa pun: laporkan catatan, dan teks yang di situs sudah punya terjemahan lain (yang lama yang akan tampil)
        lapor+=[f'sudah ada terjemahan lain: {a[:70]} => {semua[a][:70]} | punyamu: {b[:70]}' for a,b in K.items() if a in semua and semua[a]!=b]; print('\n'.join(lapor)); print(len(C),'zirah,',len(KS),'kisah,',len(lapor),'catatan (hanya diperiksa)'); return C
    B,t=sisip('web/src/data/content.js',C,r'(\w+):\{',None); n=max(j for j,b in enumerate(B) if re.match(r'\w+:\{"n"',b)); B[n]=B[n].removesuffix('});').rstrip(',')+','; B[n+1:n+1]=t; n+=len(t); B[n]=B[n].rstrip(',')+'});'; (A/'web/src/data/content.js').write_text('\n'.join(B),encoding='utf-8')
    B,t=sisip('web/src/data/stories.json',KS,r' "(\w+)": \{',None); n=max(j for j,b in enumerate(B) if re.match(r' "\w+": \{',b)); B[n]=B[n].rstrip(',')+(',' if t else ''); B[n+1:n+1]=t; n+=len(t); B[n]=B[n].rstrip(','); (A/'web/src/data/stories.json').write_text('\n'.join(B),encoding='utf-8'); json.loads('\n'.join(B))
    p=A/'assets/site/data/exploded.json'; u=json.loads(p.read_text(encoding='utf-8')); S=u.pop('_sumber'); milik=lambda k:any(k.startswith(i+'_') for i in ids)
    u={k:v for k,v in u.items() if not milik(k)}; u.update({k:v for k,v in UR.items() if v}); u['_sumber']={**{k:v for k,v in S.items() if not milik(k)},**US}; p.write_text(json.dumps(u,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    sama=set((T/'unchanged.txt').read_text(encoding='utf-8').split('\n')); baru=[]; sm=[]
    for a,b in K.items():
        if a in semua:
            if semua[a]!=b: pass      # terjemahan yang sudah ada dipakai bersama
        elif a==b: sm+=[a] if a not in sama else []
        else: baru.append(f'{a}|{b}')
    for f,x in(('additions.txt',baru),('unchanged.txt',sm)):
        if x: p=T/f; p.write_text(p.read_text(encoding='utf-8').rstrip('\n')+'\n'+'\n'.join(x)+'\n',encoding='utf-8')
    print('\n'.join(lapor)); print(len(C),'zirah,',len(KS),'kisah,',len(baru),'terjemahan baru,',len(lapor),'catatan'); return C
if __name__=='__main__': utama(sys.argv[1:])
