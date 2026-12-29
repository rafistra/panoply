import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import modelkit as _b
SINI='/home/claude/zirah/bengkel/masamune/'
class _M: pass
def medan(d0=False):
    f=SINI+'medan.npz'
    if not os.path.exists(f):
        with antre(): m=medan_badan(.004)
        np.savez(f,d0=m.d0,dA=m.dA,dT=m.dT,eA=m.eA,no=m.no)
    q=np.load(f); m=_M(); m.g=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); m.X,m.Y,m.Z=m.g.X,m.g.Y,m.g.Z
    for n in('dA','dT','eA','no')+(('d0',) if d0 else ()): setattr(m,n,q[n])
    m.ang=np.arctan2(m.X,m.Z+.01); return m
def irisan(y0,y1,nama_=('dA','dT','eA','no')):   # sebagian kisi badan antara y0 dan y1, hemat memori
    f=np.load(SINI+'medan.npz'); lo=np.array([-.47,yF-.04,-.40]); i0,i1=[int(round((y-lo[1])/.004)) for y in(y0,y1)]; m=_M()
    for n in nama_: a=f[n]; i1=min(i1,a.shape[1]); setattr(m,n,a[:,max(i0,0):i1].copy()); s=a.shape; del a
    i0=max(i0,0); lo[1]+=i0*.004; m.g=Grid(lo,lo+(np.array([s[0],i1-i0,s[2]])-.5)*.004,.004); assert tuple(m.g.n)==(s[0],i1-i0,s[2]); m.X,m.Y,m.Z=m.g.X,m.g.Y,m.g.Z; return m
bump=lambda y,a,b,h1=.05,h2=.05:ss((y-a)/h1)*ss((b-y)/h2)
def sampel(F,lo,h,p,cval=.2): p=np.asarray(p,float); return N.map_coordinates(F,((p-lo)/h).reshape(-1,3).T,order=1,mode='constant',cval=cval).reshape(p.shape[:-1])
def radius(F,lo,h,c,d,r1=.34,r0=.0,n=230,ambang=0.):
    """jarak terluar dari pusat c (...,3) searah d (...,3) tempat medan F menjadi <= ambang"""
    c,d=np.broadcast_arrays(np.asarray(c,float),np.asarray(d,float)); r=np.linspace(r1,r0,n); f=sampel(F,lo,h,c[...,None,:]+d[...,None,:]*r[:,None]); k=(f<=ambang); i=np.argmax(k,-1); ada=k.any(-1); i0=np.maximum(i-1,0)
    f1=np.take_along_axis(f,i[...,None],-1)[...,0]; f0=np.take_along_axis(f,i0[...,None],-1)[...,0]; w=np.clip((f0-ambang)/np.maximum(f0-f1,1e-9),0,1); return np.where(ada,r[i0]+(r[i]-r[i0])*w,r0)
def potong(m,k):
    f=np.asarray(m[2])[k]; u_i,f2=np.unique(f,return_inverse=True); return (np.asarray(m[0])[u_i],np.asarray(m[1])[u_i],f2.reshape(-1,3))+tuple(None if q is None else np.asarray(q)[u_i] for q in m[3:])
def simpan(nm,L): np.save(SINI+nm,np.array(L,dtype=object),allow_pickle=True)
def muat(nm): return np.load(SINI+nm,allow_pickle=True).item()

# ---------- pembentuk bagian kaku ----------
def cembung(p,n,w,h,nj=7,dasar=.0015,ujung=True):
    """bilah berpenampang busur menyusuri p dengan arah luar n; w setengah lebar, h tinggi busur"""
    p=np.asarray(p,float); n=np.asarray(n,float); t=u_(np.gradient(p,axis=0)); n=u_(n-t*(n*t).sum(1,keepdims=True)); s=np.cross(t,n); L=np.linspace(0,1,len(p)); e=np.sqrt(np.clip(np.minimum(np.arange(len(p)),np.arange(len(p))[::-1])/2.2+.08,0,1)) if ujung else np.ones(len(p))
    w=np.broadcast_to(np.asarray(w,float),(len(p),))*e; h=np.broadcast_to(np.asarray(h,float),(len(p),))*(.35+.65*e); a=np.linspace(0,np.pi,nj)
    R=np.stack([p+s*(w*np.cos(x))[:,None]+n*(h*np.sin(x)**.8)[:,None] for x in a]+[p-s*(w*.9)[:,None]-n*dasar,p+s*(w*.9)[:,None]-n*dasar],1); a_,nn,f=kisi(R,True); c=np.repeat(p+n*(h*.3)[:,None],R.shape[1],0); m=(a_,nn,f) if ((a_-c)*nn).sum()>0 else (a_,-nn,f[:,::-1]); o=[m]
    for i,sg in((0,-1),(-1,1)):
        q=np.vstack([R[i],R[i].mean(0)]); j=np.arange(R.shape[1]); f=np.stack([j,(j+1)%len(j),np.full(len(j),len(j))],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); d=t[i]*sg; o.append((q,np.tile(d,(len(q),1)),f if fn@d>0 else f[:,::-1]))
    return o
def tata(S,a,v,off,rujuk):      # titik di permukaan S digeser off ke arah luar
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); q=S(a,v); n=normal(S,a,v); s=np.sign((n*rujuk(q)).sum(-1,keepdims=True)); return q+n*s*(off[...,None] if np.ndim(off) else off),n*s
def tepian(S,us,vs):            # garis keliling lembar
    P_=np.concatenate([np.stack([us,us*0+vs[0]],1),np.stack([vs*0+us[-1],vs],1)[1:],np.stack([us,us*0+vs[-1]],1)[::-1][1:],np.stack([vs*0+us[0],vs],1)[::-1][1:-1]]); return P_[:,0],P_[:,1]
_OV=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1.]]); _OF=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]])
def biji(k,nm,c,r,sk=(1,1,1)): k.tambah(nm,(_OV*np.array(sk)*r*1.18+c,_OV.copy(),_OF))
def tirai(k,nm,S,H,rujuk,nu=11,kolom=(-.45,0,.45),teb=.0022,tumpuk=.0060,tindih=.14,mimi=.93,silang=2,rt=.0022,rm=.0030,lak='lak',nila='tali_nila',moegi='tali_moegi',ubah=None,jarakx=.030,sampai_akhir=True,ujung_bawah=None):
    """papan-papan berlak bertingkat (ita-mono) dengan tali jarang (sugake): S(a,v), a -1..1, H batas tingkat dalam v. Papan bawah menindih papan atas dari luar."""
    n=len(H)-1; us=np.linspace(-1,1,nu); W_=np.linalg.norm(np.diff(S(us,us*0+H[-1]),axis=0),axis=1).sum()/2
    offk=lambda V,a,t:tumpuk*(1-np.clip((V-a)/t,0,1))+.0004
    for i in range(n):
        a,b=H[i],H[i+1]; t=b-a; vs=np.linspace(a,b+t*tindih*(i<n-1),4); of=lambda V,a=a,t=t:offk(V,a,t)
        if ujung_bawah and i==n-1: S_=lambda A,V,a=a,t=t:S(A,V+np.clip((V-a)/t,0,1)*ujung_bawah(A)); 
        else: S_=S
        k.lembar(nm+'__'+lak,S_,us,vs,of,teb,rujuk)
        for V in((vs[0],) if i<n-1 else (vs[0],vs[-1])): q,_=tata(S_,us,us*0+V,of(np.array(V))+teb*.5,rujuk); k.pipa(nm+'__tepi_'+lak.replace('lakkecil','lak'),q,.0019,ns=4)
        for c in kolom:
            q,_=tata(S_,c,a+t*.17,of(a+t*.17)+teb+.0004,rujuk); biji(k,nm+'__'+nila,q,.0042)
            if i<n-1:
                for s_ in(-1,1): vv=np.linspace(a+t*.50,b+t*.03,3); q,_=tata(S_,c+s_*.0036/W_,vv,of(vv)+teb+np.array([.0002,.0012,-.0008]),rujuk); k.pipa(nm+'__'+nila,q,rt,ns=4)
        if silang and i==n-1:
            m_=int(2*W_/.013)
            for r in range(silang):
                for c in np.linspace(-.80,.80,m_): q,_=tata(S_,c,a+t*(.47+.27*r),of(a+t*(.47+.27*r))+teb+.0002,rujuk); biji(k,nm+'__'+nila,q,.0033,(1.25,.8,1.))
        if mimi:
            for s_ in(-1,1):
                vv=np.linspace(a+t*.10,b-t*(.04 if i<n-1 else .30),4); q,_=tata(S_,s_*mimi,vv,of(vv)+teb+.0012,rujuk); k.pipa(nm+'__'+moegi,q,rm,ns=5); q,_=tata(S_,s_*mimi,a+t*.17,of(a+t*.17)+teb+.0018,rujuk); k.bola(nm+'__'+moegi,q,rm*1.6,(1,1,1),0)
def simpul(k,nm,c,n,atas,s=.03,r=.0028,ekor=1.,ns=7,miring=0.):
    """simpul pita: dua lingkar dan dua ekor, rebah pada bidang bernormal n"""
    n=u_(np.array(n,float)); y=np.array(atas,float); y=u_(y-n*(y@n)); x=np.cross(y,n); c=np.asarray(c,float); t=np.linspace(0,1,15)
    for sg in(1,-1):
        L=c+np.outer(np.sin(np.pi*t)*s,sg*x)+np.outer(np.sin(2*np.pi*t)*s*.34-np.sin(np.pi*t)*s*.22+sg*miring*np.sin(np.pi*t)*s,y)+np.outer(np.sin(np.pi*t)*r*1.2+r*.3,n); k.pipa(nm,L,r,ns=ns)
        T=c+np.outer(t*s*.55*(1+.3*np.sin(3*t)),sg*x)-np.outer(t**1.1*s*1.35*ekor,y)+np.outer(r*.4+0*t,n); k.pipa(nm,T,r,ns=ns); k.bola(nm,T[-1],r*1.35)
    k.bola(nm,c+n*r*.8,r*2.3,(1,1,1),1)
def tambang(k,nm,p,r,pilin=.030,ns=6,tutup=False):   # tali pilin dua utas
    p=np.asarray(p,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); t=u_(np.gradient(p,axis=0)); a=np.cross(t,[.0,1,.05]); a=u_(a); b_=np.cross(t,a)
    for f0 in(0,np.pi): w=2*np.pi*L/pilin+f0; k.pipa(nm,p+a*(np.cos(w)*r*.62)[:,None]+b_*(np.sin(w)*r*.62)[:,None],r*.78,ns=ns,tutup=False)
def jumlah(D): 
    for n,m in D.items(): print('   ',n,len(m[2]))
    print('  total',sum(len(m[2]) for m in D.values()))
