"""kuda ringan turkopol: kuda yang sama, dirampingkan dan diturunkan ke 147 cm, warna pasir (ikon Sinai).  python3 light.py [diam|serbu] ; hasil page/horses/light_<pose>.json dan hasil_r_<pose>.npz"""
import sys,os,json,shutil,base64; sys.path.insert(0,'/home/claude/zirah/bengkel/horses'); import numpy as np, export_model as E
from pose import *; D_='/home/claude/zirah/bengkel/horses/'; SY,SZ,SX=.98,.97,.93; LR,DZ=.722,.268
def sang(v):     # sanggurdi tidak ikut menyempit
    v=v.copy()
    for sg in(1,-1): m=v[:,0]*sg>0; c=(v[m,0].min()+v[m,0].max())/2; v[m,0]=c+(v[m,0]-c)*1.13
    return v
def lengkung(v): v=np.asarray(v,float); x,y,z=v.T; k=SX-.055*ss(1.22,1.50,y)*ss(.04,.30,z); return np.stack([x*k,y*SY,z*SZ],1)
def balik(p): p=np.asarray(p,float); y,z=p[1]/SY,p[2]/SZ; k=SX-.055*float(ss(1.22,1.50,np.array(y)))*float(ss(.04,.30,np.array(z))); return np.array([p[0]/k,y,z])
_sm=E.semua
def _semua(vb,fb,kepala=lambda P:P,ujung_kendali=None,**k):      # 'lepas': simpul kendali dikaitkan ke papan depan pelana
    if not isinstance(ujung_kendali,str): return _sm(vb,fb,kepala,ujung_kendali=ujung_kendali,**k)
    from saddle import Tubuh,pita,mulus,betul,tabung
    O,r=_sm(vb,fb,kepala,**k); tb=Tubuh(vb,fb); L=[]; kait=[np.array([.118,1.600,.020]),np.array([.100,1.665,.034]),np.array([.055,1.705,.040]),np.array([0,1.716,.042])]
    for (v,f),sd in zip(O['kendali'],(1,-1)):
        g=np.array([sd,1,1.]); a=v[:6].mean(0); w=np.array([.150*sd,1.30,.36]); q=mulus(np.array([a,a*.55+w*.45+[sd*.045,-.05,0],w,np.array([.150*sd,1.47,.13])]+[p*g for p in kait]),90); m=q[:,2]>.08; d,_=tb.k.dorong(q,.010); q=np.where(m[:,None],d,q)
        for _ in range(4): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
        n=np.tile([sd*1.,.2,0.],(90,1)); n[-18:]=np.linspace([sd*1.,.2,.1],[0,.35,1.],18); L.append(betul(*pita(q,n,.015,.003)))
    k_=np.array([0,1.716,.047]); t_=np.linspace(0,1,14)[:,None]; L+=[betul(*tabung(np.array([[.012,1.722,.047],[0,1.712,.052],[-.012,1.722,.047]]),.0065)),betul(*pita(k_+t_*np.array([.022,-.075,.020]),np.tile([0,.2,1.],(14,1)),.013,.003))]; O['kendali']=L; return O,r
E.semua=_semua
def penunggang(pose):
    sys.path.insert(0,'/home/claude/zirah/rapi'); from base import baca; H=baca('turkopol_kuda',pose); off=np.array([0,-1.6511-LR,DZ]); T={}
    c=H['bot__sol']; r=c['r']
    for nm,sd in (('ki',1),('ka',-1)):
        k=(np.sign(r[:,0])==sd); q=c['p'][k]-off; b=(r[k][:,2]>.05)&(r[k][:,2]<.13); m=q[b].mean(0); a,b_=q[q[:,2].argmax()],q[q[:,2].argmin()]; T[nm]=(balik([m[0],q[b][:,1].min()-.007,m[2]]),a-b_)
    m=H['tangan']; h=(m['p'][(m['r'][:,0]>0)&(m['r'][:,1]<-.80)]-off).mean(0); return ('lepas' if pose=='panah' else balik(h)),T
def buat(nm,tg=None,tapak=None):
    d='/tmp/kr/'; os.makedirs(d,exist_ok=True); E.KL=d; h=D_+f'hasil_{nm}.npz'; shutil.copy(h,'/tmp/kr/simpan.npz')
    try: E.tulis(nm,DIAM if nm=='diam' else serbu(),tg,tapak); shutil.move(h,D_+f'hasil_r_{nm}.npz')
    finally: shutil.copy('/tmp/kr/simpan.npz',h)
    Z=dict(np.load(D_+f'hasil_r_{nm}.npz')); [Z.__setitem__(k,(sang if k.startswith('sanggurdi') else (lambda x:x))(lengkung(Z[k]))) for k in Z if k.endswith('|v')]; np.savez(D_+f'hasil_r_{nm}.npz',**Z)
    J=json.load(open(d+E.BK_.get(nm,nm)+'.json')); g=lambda b,t:np.frombuffer(base64.b64decode(b),t)
    for k,b in J['bagian'].items():
        p=lengkung(g(b['p'],'<i2').reshape(-1,3)/8000.); p=sang(p) if k.startswith('sanggurdi') else p; n=g(b['n'],np.int8).reshape(-1,3)/127.*[1/SX,1/SY,1/SZ]; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; c=g(b['c'],np.uint8).reshape(-1,3).astype(float)
        if k=='kuda':
            L=(c.mean(1)/54.)[:,None]; y=p[:,1:2]; q=np.array([146,98,60.])*np.clip(L,.05,1.7)**.62; q=q*(1-.16*(1-ss(.10,.45,y)))
            c=q
        if k=='rambut': L=(c.mean(1)/22.)[:,None]; c=np.array([104,64,38.])*np.clip(L,.4,1.6)**.8
        b.update(p=E.b64(np.round(p*8000).astype('<i2')),n=E.b64(np.round(n*127).astype(np.int8)),c=E.b64(np.round(np.clip(c,0,255)).astype(np.uint8)))
    f=f'/home/claude/zirah/page/horses/light_{E.BK_.get(nm,nm)}.json'; json.dump(J,open(f,'w'),separators=(',',':')); v=Z['kuda|v']; print('r_'+nm,os.path.getsize(f)//1000,'KB gumba',v[(np.abs(v[:,2]-.05)<.1)][:,1].max().round(3))
if __name__=='__main__':
    for nm in sys.argv[1:]:
        nm,_,p=nm.partition(':'); h,T=penunggang(p) if p else (None,None); print(h,T); buat(nm,h,T)
