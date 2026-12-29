# Menggabungkan catatan riset (riset/notes.txt, riset/sources.txt) ke tiap bagian: teks, label bukti, dan kunci sumber.
import json,glob,re,os
H=os.path.dirname(os.path.abspath(__file__)); L={'t':'terbukti','d':'ditafsirkan','p':'perkiraan'}
def _situs():
    A={}
    def cari(o):
        if isinstance(o,dict):
            for s in o.get('sumber') or []:
                if isinstance(s,dict): A.setdefault(s['url'],s)
            for v in o.values(): cari(v)
        elif isinstance(o,list): [cari(v) for v in o]
    for f in glob.glob('/home/claude/zirah/page/data/*.json')+glob.glob('/home/claude/zirah/page/armours/*/armour.json'):
        if not f.endswith('/exploded.json'): cari(json.load(open(f)))
    return A
def terapkan(U):
    A=_situs(); S={}
    for b in open(H+'/research/sources.txt'):
        k,v=b.rstrip('\n').split('=',1); v=v.split('|')
        S[k]=dict(klaim=v[1],judul=v[2],url=v[0]) if len(v)==3 else {q:A[v[0]][q] for q in('klaim','judul','url')}
    lama=json.load(open(H+'/research/old_text.json')); C={}
    for b in open(H+'/research/notes.txt'):
        n,k,s,t=b.rstrip('\n').split('|'); n,_,i=n.partition('@'); C[lama[int(n)],i]=(L[k],[q for q in s.split(',') if q],t)
    pakai=set(); hit={}; belum=set()
    for i,u in U.items():
        akhir=None
        for p in u['p']:
            q=C.get((p['t'],i)) or C.get((p['t'],''))
            if q:
                p['k'],s,t=q; p['t']=t or p['t']; akhir=(p['k'],s)
            elif p['t'].startswith('Kembaran') and akhir: p['k'],s=akhir
            else: belum.add((i,p['n'],p['t'])); continue
            if s: p['s']=s; pakai|=set(s)
            assert (p['k']=='perkiraan')==(not s),(i,p['n'],p['k'],s)
            hit[p['k']]=hit.get(p['k'],0)+1
    print('bukti:',hit,'sumber dipakai',len(pakai),'tidak dipakai',set(S)-pakai); assert not belum,belum
    U['_sumber']={k:S[k] for k in S if k in pakai}
