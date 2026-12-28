# dipanggil dari bangun_uji.py: taji ksatria, lalu gabungkan berkas bagian yang selalu dimuat bersama, dan pose yang kosong
import json,base64,struct,collections,glob
S='aset/bagian_asli/';D_='page/data/'
# taji dari model Richard I (bertaji satu paku)
if not os.path.exists(S+'taji-ksatria.json'):
    g=base64.b64decode(json.load(open('page/paket/richard/model.json'))['glb']);n=struct.unpack('<I',g[12:16])[0];G=json.loads(g[20:20+n]);bin_=g[28+n:]
    out=b'';J={}
    for m in G['meshes']:
        if m['name'] not in('taji__emas','taji__kulit'):continue
        A={}
        for k,ai in {**m['primitives'][0]['attributes'],'I':m['primitives'][0]['indices']}.items():
            a=dict(G['accessors'][ai]);v=dict(G['bufferViews'][a.pop('bufferView')]);o=v.pop('byteOffset',0)+a.pop('byteOffset',0);v.pop('buffer',None);w=bin_[o:o+v['byteLength']];v['byteOffset']=len(out);out+=w+b'\0'*(-len(w)%4);A[k]=[a,v]
        nd=next(x for x in G['nodes'] if x.get('name')==m['name']);J[m['name'].replace('__','_')]={'a':A,**({'node':{k:nd[k] for k in('translation','scale','rotation') if k in nd}} if any(k in nd for k in('translation','scale','rotation')) else {}),**({'kulit':1} if 'skin' in nd else {})}
    json.dump({'jala':J,'b':base64.b64encode(out).decode()},open(S+'taji-ksatria.json','w',newline='\n'),separators=(',',':'));print('taji',{k:v.get('node') for k,v in J.items()},len(out))
M=json.load(open('aset/manekin_laki.json'));M['isi']=[x for x in M['isi'] if not x[0].startswith('taji')];k=[x[0] for x in M['isi']].index('ikat_lutut')+1;M['isi'][k:k]=[['taji_emas','taji-ksatria','taji_emas'],['taji_kulit','taji-ksatria','taji_kulit']];json.dump(M,open(O+'/data/manekin_laki.json','w',newline='\n'),separators=(',',':'))
d=json.load(open(D_+'ksatria-1310.json'));T1='Taji memberi aba-aba pada kuda lewat tumit, jadi kedua tangan tetap bebas. Yang emas menandai seorang ksatria. Sekitar 1300, taji satu paku seperti ini masih dipakai bersama taji beroda.';E1='Spurs tell the horse what to do through the heels, so both hands stay free. Gold ones marked a knight. Around 1300, single-point spurs like these were still worn alongside spurs with a wheel.'
d['bagian'].insert(0,{'id':'taji','nama':'Taji','teks':T1,'keyakinan':'ditafsirkan','kena':[['^taji']]});json.dump(d,open(O+'/data/ksatria-1310.json','w',newline='\n'),ensure_ascii=False,separators=(',',':'))
e=json.load(open(D_+'en.json'));e['Taji']='Spurs';e[T1]=E1;json.dump(e,open(O+'/data/en.json','w',newline='\n'),ensure_ascii=False,separators=(',',':'))
v=json.load(open(D_+'inventaris.json'))
for a in v['alat']:
    if a['zirah']=='ksatria' and a['id']=='celana':a['jala']='^(celana_rantai|ikat_lutut|taji_)'
json.dump(v,open(O+'/data/inventaris.json','w',newline='\n'),ensure_ascii=False,separators=(',',':'))
# gabungkan bagian yang pemakainya persis sama
pk=collections.defaultdict(set)
for f in glob.glob(O+'/paket/*/model.json')+[O+'/data/manekin_laki.json']:
    x=json.load(open(f))
    for _,bg,_2 in x.get('isi',[]):pk[bg].add(f)
sg=collections.defaultdict(list)
for bg,u in pk.items():sg[tuple(sorted(u))].append(bg)
shutil.rmtree(O+'/bagian',ignore_errors=True);os.makedirs(O+'/bagian');GB={}
for k,L in sorted(sg.items()):
    if len(L)==1:shutil.copy(S+L[0]+'.json',O+'/bagian/');continue
    nm='g-'+sorted(L)[0]
    open(f'{O}/bagian/{nm}.json','w',newline='\n').write('{'+','.join(json.dumps(x)+':'+open(S+x+'.json').read() for x in L)+'}')
    for x in L:GB[x]=nm
shutil.copy(S+'rangka.json',O+'/bagian/');print('bagian',len(pk),'->',len(os.listdir(O+'/bagian')))
tk("const r=await fetch(`bagian/${n}.json`);if(!r.ok)throw new Error(n+': '+r.status);const baca=r.body.getReader(),bg=[];for(;;){const {done,value}=await baca.read();if(done)break;bg.push(value);hit(value.length)}\n    const j=JSON.parse(await new Blob(bg).text()),s=atob(j.b)","const g=GBG[n],j=g?(await berkasBg(g,hit))[n]:await berkasBg(n,hit),s=atob(j.b)")
tk("const kasBg=new Map();","const kasBg=new Map(),GBG="+json.dumps(GB,separators=(',',':'))+",kasGb=new Map();\nfunction berkasBg(n,hit){if(!kasGb.has(n)){const p=(async()=>{const r=await fetch(`bagian/${n}.json`);if(!r.ok)throw new Error(n+': '+r.status);const baca=r.body.getReader(),bg=[];for(;;){const {done,value}=await baca.read();if(done)break;bg.push(value);hit(value.length)}return JSON.parse(await new Blob(bg).text())})();kasGb.set(n,p);p.catch(()=>kasGb.delete(n));if(!GBGB.has(n))p.then(()=>kasGb.delete(n),()=>{})}return kasGb.get(n)}\nconst GBGB=new Set(Object.values(GBG));")
# pose dasar yang kosong tidak perlu berkas
KS_=[]
for f in glob.glob('src/buku/pose_*.json')+glob.glob(O+'/pose/*.json'):
    if os.path.getsize(f)<60 and '"jala": {}' in open(f).read():KS_.append(os.path.basename(f).replace('pose_','')[:-5])
KS_=sorted(set(KS_)|{'kirasir','mamluk','masamune','milan','mongol','norman','panah','richard','samurai','teutonik'})
tk('kasP[n]??=fetch(`pose/${n}.json`)','kasP[n]??=POLOSP.has(n)?Promise.resolve({skala:16000,jala:{}}):fetch(`pose/${n}.json`)');tk("const KSZ={tanpa","const POLOSP=new Set("+json.dumps(KS_)+");\nconst KSZ={tanpa")
for f in KS_:
    if os.path.exists(O+'/pose/'+f+'.json'):os.remove(O+'/pose/'+f+'.json')
