"""berkas b_<z>.json: jala bertulang + bidang jari-jari (dalam/luar) tiap benda badan"""
import ctypes,os,sys; from body_catalog import *
O_=D+'results/'; b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode(); C=ctypes.CDLL(D+'surfaces.so'); P_=lambda a,t:a.ctypes.data_as(ctypes.POINTER(t))
NA,NB,NK=120,196,30; Y0=-.30; DB=.008      # badan: 30 baris belahan atas, lalu tiap 8 mm ke bawah
LA,LB=36,72; T0=-.08; DL=.01
S=np.array([.186,-.275,-.033]); E=S+[.065,-.243,-.002]; H=E+[.064,-.238,.104]; L1=np.linalg.norm(E-S); L2=np.linalg.norm(H-E)
def kb(p):
    x,y,z=p[:,0],p[:,1],p[:,2]+.02; a=(np.arctan2(x,z)/(2*np.pi)*NA)%NA; h=np.hypot(x,z); up=np.maximum(y-Y0,0); r=np.hypot(h,up); return a,np.where(y<Y0,NK+(Y0-y)/DB,NK-np.arctan2(up,h)/(np.pi/2)*NK),r
def kl(p,s):       # lengan: s=1 kiri (+x), -1 kanan
    q=p*np.array([s,1,1]); e1=(E-S)/L1; e2=(H-E)/L2; t1=(q-S)@e1; t2=(q-E)@e2; d=u_((e1+e2)[None])[0]; b2=(q-E)@d>0; t=np.where(b2,L1+t2,t1); pr=np.where(b2[:,None],E+t2[:,None]*e2,S+t1[:,None]*e1); v=q-pr; e=np.where(b2[:,None],e2,e1); u=np.array([1.,0,0])-e*e[:,:1]; u=u_(u); w=np.cross(e,u); return (np.arctan2((v*w).sum(1),(v*u).sum(1))/(2*np.pi)*LA)%LA,(t-T0)/DL,np.linalg.norm(v,axis=1)
KI=list(range(1,20)); KA=list(range(20,39))
def bobot(m):
    n=len(m['W']); 
    if not m['kulit']: return np.zeros(n),np.zeros(n)
    i=m['A']['skinIndex'].astype(int); w=m['A']['skinWeight']; w=w/w.sum(1,keepdims=True); return (w*((i>=1)&(i<20))).sum(1),(w*(i>=20)).sum(1)
def bidang(Ms):
    F=[(np.full((a,b),9.,np.float32),np.zeros((a,b),np.float32)) for a,b in((NA,NB),(LA,LB),(LA,LB))]
    for m in Ms:
        p=m['A']['position'].astype(float); wi,wa=bobot(m); I=np.ascontiguousarray(m['I'],np.int32)
        for q,(k,w,(a_,b_)) in enumerate(((kb,1-wi-wa,(NA,NB)),(lambda p:kl(p,1),wi,(LA,LB)),(lambda p:kl(p,-1),wa,(LA,LB)))):
            ok=(w>.15).astype(np.uint8)
            if not ok.any(): continue
            a,b,r=[np.ascontiguousarray(x,np.float32) for x in k(p)]; C.raster(len(I),P_(I,ctypes.c_int),P_(a,ctypes.c_float),P_(b,ctypes.c_float),P_(r,ctypes.c_float),P_(ok,ctypes.c_ubyte),a_,b_,P_(F[q][0],ctypes.c_float),P_(F[q][1],ctypes.c_float))
    return F
def kemasF(F):
    o=[]
    for mn,mx in F:
        ada=(mx>0).any(0)
        if not ada.any(): o.append(0); continue
        a,b=np.where(ada)[0][[0,-1]]; f=lambda x:b64(np.round(np.where(mx[:,a:b+1]>0,x[:,a:b+1],0)*2e4).astype('<u2')); o.append([int(a),int(b)+1,f(mn),f(mx)])
    return o
def kemasM(m):
    A=m['A']; n=len(m['W']); q=dict(p=b64(np.round(A['position']*18000).astype('<i2')),n=b64(np.round(u_(A['normal'].astype(float))*127).astype('i1')),i=b64(m['I'].reshape(-1).astype('<u2')))
    if m['kulit']:
        w=A['skinWeight'].astype(float); w=w/w.sum(1,keepdims=True); W=np.round(w*255).astype(int); W[np.arange(n),W.argmax(1)]+=255-W.sum(1); q['b']=b64(np.where(W>0,A['skinIndex'],0).astype('u1')); q['w']=b64(W.astype('u1'))
    if 'uv' in A and m['m']['peta']: a=A['uv'].min(0);b_=A['uv'].max(0); q['u']=b64(np.round((A['uv']-a)/np.maximum(b_-a,1e-6)*65535).astype('<u2')); q['ur']=[float(x) for x in (*a,*b_)]
    if 'color' in A and m['m']['vc']: q['c']=b64(np.round(np.clip(A['color'][:,:3],0,1)*255).astype('u1'))
    return q
if __name__=='__main__':
    B={}
    def masuk(k,L,F=None):
        J={}
        for z,m in L:
            n=m['nama']
            while n in J: n+='~'
            J[n]={**kemasM(m),**({'z':z} if z!=k.split('.')[0] else {})}
        B.setdefault(k.split('.')[0],{})[k.split('.')[1]]=dict(j=J,f=kemasF(bidang([m for _,m in L])))
    for k,v in I_.items(): masuk(k,ambilL(v['L']))
    # manekin utuh, celana dalam, dan bidang tudung bawaan tiap badan
    masuk('dasar.kulit',ambilL([('milan','manekin','.')])); masuk('dasar.braies',ambilL([('ksatria','braies','.')]))
    json.dump({z:kemasF(bidang([m for m in baca(z)['L'] if m['lap'] in l.split()])) for z,l in KEPALA.items()},open(O_+'layers_head.json','w'),separators=(',',':'))
    for z,x in B.items(): json.dump(x,open(O_+f"layers_{dict(dasar='base').get(z,z)}.json",'w'),separators=(',',':')); print(z,os.path.getsize(O_+f"layers_{dict(dasar='base').get(z,z)}.json")//1000,'KB',list(x))
    print(os.path.getsize(O_+'layers_head.json')//1000)
