"""python3 check_clipping.py <id> t,t,... : rusuk benda lain yang memotong segitiga kain (regex kain di argumen 3)"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *; import re
from numba import njit
@njit(cache=True)
def potong_(P,E,Q,F,lo,c,n,st,isi):
    o=[(0,0,0.,0.,0.)][:0]
    for k in range(len(E)):
        a,b=P[E[k,0]],P[E[k,1]]; i0=np.zeros(3,np.int64); i1=np.zeros(3,np.int64); luar=False
        for q in range(3):
            i0[q]=int(np.floor((min(a[q],b[q])-lo[q])/c)); i1[q]=int(np.floor((max(a[q],b[q])-lo[q])/c))
            if i1[q]<0 or i0[q]>=n[q]: luar=True
            i0[q]=max(i0[q],0); i1[q]=min(i1[q],n[q]-1)
        if luar: continue
        d=b-a; ada=False
        for x in range(i0[0],i1[0]+1):
            for y in range(i0[1],i1[1]+1):
                for z in range(i0[2],i1[2]+1):
                    h=(x*n[1]+y)*n[2]+z
                    for m in range(st[h],st[h+1]):
                        f=isi[m]; v0,v1,v2=Q[F[f,0]],Q[F[f,1]],Q[F[f,2]]; e1=v1-v0;e2=v2-v0; p=np.cross(d,e2); t=(e1*p).sum()
                        if abs(t)<1e-14: continue
                        s=a-v0; u=(s*p).sum()/t
                        if u<0 or u>1: continue
                        w=np.cross(s,e1); v=(d*w).sum()/t
                        if v<0 or u+v>1: continue
                        r=(e2*w).sum()/t
                        if 0<=r<=1: o.append((k,f,a[0]+r*d[0],a[1]+r*d[1],a[2]+r*d[2])); ada=True; break
                    if ada: break
                if ada: break
            if ada: break
    return o
def kotak(Q,F,c=.012):
    T=Q[F]; a,b=T.min(1),T.max(1); lo=a.min(0)-c; n=((b.max(0)-lo)/c).astype(np.int64)+2; i,j=((a-lo)/c).astype(np.int64),((b-lo)/c).astype(np.int64); H=[];I=[]
    for k in range(len(F)):
        g=np.stack(np.meshgrid(*[np.arange(i[k,q],j[k,q]+1) for q in range(3)],indexing='ij'),-1).reshape(-1,3); H.append((g[:,0]*n[1]+g[:,1])*n[2]+g[:,2]); I.append(np.full(len(g),k))
    H=np.concatenate(H);I=np.concatenate(I); o=np.argsort(H,kind='stable'); return lo,c,n,np.r_[0,np.cumsum(np.bincount(H,minlength=int(n.prod())))].astype(np.int64),I[o].astype(np.int64)
def pasang(id_,t):
    M,Bb,E,j=buka_glb(f'{AKAR}/page/armours/{id_}/model.json'); ps=pose_pada(j['gerak'],t); R_,T_=dunia(ps); O={}
    for n,m in M.items():
        V=m[0]; b=n.split('__')[0]
        if n in Bb: V=posekan(n,m,ps,Bb[n])[0]
        elif b in j['benda']:
            K=j['benda'][b]; a=[k for k in K if k['t']<=t] or K[:1]; a=a[-1]; z=[k for k in K if k['t']>t]; z=z[0] if z else a; f=lambda k:(lambda V:V@R_[ix[k['tulang']]].T+T_[ix[k['tulang']]] if k.get('tulang') else V)(Ro.from_quat(k['q']).apply(m[0])+k['p']); w=0 if z is a or z['t']==a['t'] else (t-a['t'])/(z['t']-a['t']); w=w if a.get('lin') else w*w*(3-2*w); V=f(a)*(1-w)+f(z)*w
        O[n]=(np.asarray(V,float),np.asarray(m[2],np.int64))
    return O
def tembus(id_,ts,kain='^(mantel__wolm|jubah__wol)',lawan='.',kecuali='^$',cetak=True):
    for t in ts:
        O=pasang(id_,t); S={}
        for k in O:
            if not re.search(kain,k): continue
            G=kotak(*O[k])
            for n in O:
                if n==k or n.split('__')[0]==k.split('__')[0] or not re.search(lawan,n) or re.search(kecuali,n): continue
                P,F=O[n]
                for A,B,g,s in((P,F,None,'>'),(O[k][0],O[k][1],n,'<')):
                    e=np.unique(np.sort(np.concatenate([B[:,[0,1]],B[:,[1,2]],B[:,[2,0]]]),1),axis=0); Q,FQ=O[k] if g is None else O[g]; GG=G if g is None else kotak(Q,FQ); r=potong_(A,e,Q,FQ,*GG)
                    if len(r): r=np.array(r); S[(k,n,s)]=(len(r),r[:,2:].min(0).round(2),r[:,2:].max(0).round(2))
        print(f'== {id_} t {t}'); [print('  ',a,v[0],v[1],v[2]) for a,v in sorted(S.items(),key=lambda q:-q[1][0])]
if __name__=='__main__': tembus(sys.argv[1],[float(a) for a in sys.argv[2].split(',')],*sys.argv[3:])
