# Alat tambahan untuk 60 paket Romawi, tetangga, dan lawannya: scutum, lorica segmentata, pelapis bahu rantai, sabuk militer, senjata legiun, dan panji.
# Dipakai dari workshop/models/<id>/build.py dengan exec. Dasarnya greek/kit.py (yang menjalankan eastern/kit.py) ditambah alat kain dari africa/kit.py. Semua ukuran dalam meter.
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
_asli={n:getattr(Zirah,n) for n in('sandal','tali_badan')}
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read().replace("exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))",''),'africa/kit.py','exec'))
Zirah.sandal_afrika=Zirah.sandal; Zirah.mulut=False
for _n,_f in _asli.items(): setattr(Zirah,_n,_f)
BAHAN.update(besi_terang=_m('#a7abb0',.34,.14,.35),besi_kusam=_m('#74777c',.50,.15,.5),perunggu_timah=_m('#bdb7a2',.28,.15,.2),perak_sepuh=_p('#d6cfbd',1,.28),emas_sepuh=_p('#d2a247',1,.26),bulu_serigala=POLA['bulu']('#7d7264'),bulu_beruang=POLA['bulu']('#3f2c1f'),bulu_singa=POLA['bulu']('#a9814c'),bulu_elang=_w('#8b6a4a',.10,.3,.95,'steel'),kayu_perisai=_p('#9a764c',0,.66),jala_rami=_p('#a08c66',0,.85),tanah=_p('#6b5636',0,.9))
KET=lambda *a:np.broadcast_arrays(*[np.asarray(x,float) for x in a])
def saring_kaku(s,awalan,pilih):      # bagian kaku: sisakan segitiga yang titik tengahnya memenuhi pilih(titik)
    for n in [n for n in s.K.Z if n.startswith(awalan)]:
        L=[]
        for m in s.K.Z[n]:
            f=np.asarray(m[2]); k=pilih(np.asarray(m[0])[f].mean(1))
            if k.any(): L.append((m[0],m[1],f[k])+tuple(m[3:]))
        if L: s.K.Z[n]=L
        else: del s.K.Z[n]
    return s
def satu_kaki(s,awalan,sisi=1): return s.saring_kaku(awalan,lambda c:c[:,0]*sisi>0)
Zirah.saring_kaku=saring_kaku; Zirah.satu_kaki=satu_kaki
# ---------------- gambar muka perisai ----------------
class Cat:
    """pelukis dalam meter: (0,0) di tengah, x ke kiri pemandang negatif, y ke atas. Wm, Hm = lebar busur dan tinggi perisai"""
    def __init__(s,Wm,Hm,dasar,px=900): s.Wm,s.Hm=Wm,Hm; h=int(px); w=max(int(px*Wm/Hm),64); s.im=kanvas(w,h,dasar); s.d=ImageDraw.Draw(s.im); s.k=s.im.height/Hm
    def p(s,Q): return [(s.im.width/2+x*s.k,s.im.height/2-y*s.k) for x,y in Q]
    def poli(s,Q,w,tepi=None,t=.003): s.d.polygon(s.p(Q),fill=w); tepi and s.garis(list(Q)+[Q[0]],tepi,t)
    def garis(s,Q,w,t=.004): q=s.p(Q); r=t*s.k/2; s.d.line(q,fill=w,width=max(int(2*r),1),joint='curve'); [s.d.ellipse([x-r,y-r,x+r,y+r],fill=w) for x,y in q] if r>1 else None
    def bulat(s,c,r,w,tepi=None,t=.003): Q=[(c[0]+r*np.cos(a),c[1]+r*np.sin(a)) for a in np.linspace(0,2*np.pi,61)]; s.d.polygon(s.p(Q),fill=w) if w else None; tepi and s.garis(Q,tepi,t)
    def simpan(s,f,**k): simpan_cat(s.im,f,**{**dict(aus=.35),**k})
    def putar(s,Q,c=(0,0),a=0.,sk=1.,cm=1): q=np.array(Q,float)*[cm*sk,sk]; ca,sa=np.cos(W(a)),np.sin(W(a)); return [(c[0]+x*ca-y*sa,c[1]+x*sa+y*ca) for x,y in q]
    def petir(s,c,a,L,w,lebar=.030,tepi=None):      # kilat berliku berujung panah, mengarah ke sudut a (derajat, 90 = ke atas) sepanjang L
        b=lebar; P=[(-.16*b,0),(-.55*b,.36*L),(-.12*b,.33*L),(-.50*b,.68*L),(-.95*b,.66*L),(0,L),(.95*b,.66*L),(.20*b,.68*L),(.55*b,.33*L),(.12*b,.36*L),(.16*b,0)]; s.poli(s.putar(P,c,a-90),w,tepi)
    def sayap(s,c,w,L=.30,arah=1,atas=1,n=5,sela=None,sk=1.):      # sayap terkembang: bulu melengkung bertumpuk; arah kiri/kanan, atas/bawah
        for i in range(n):
            t=np.linspace(0,1,18); l=L*(1-.15*i); a=W(74-i*3+t**1.6*46); m=np.cumsum(np.stack([np.cos(a),np.sin(a)],1),0)*l/18+[.050*i*L/.30,-.020*i]; q=np.stack([-np.sin(a),np.cos(a)],1); b=L*.055*np.sin(np.pi*np.clip(t*.86+.12,0,1))**.7; P=np.concatenate([m+q*b[:,None],(m-q*b[:,None])[::-1]])*[arah,atas]*sk; s.poli([(c[0]+x,c[1]+y) for x,y in P],w); sela and s.garis([(c[0]+x*arah*sk,c[1]+y*atas*sk) for x,y in m[1:-1]],sela,.0022)
    def bintang(s,c,r,w,n=8,dalam=.42,a0=90): s.poli([(c[0]+(r if i%2==0 else r*dalam)*np.cos(W(a0)+i*np.pi/n),c[1]+(r if i%2==0 else r*dalam)*np.sin(W(a0)+i*np.pi/n)) for i in range(2*n)],w)
    def bulan(s,c,r,w,a=90,tebal=.45): t=np.linspace(-np.pi*.80,np.pi*.80,41); P=[(r*np.sin(x),-r*np.cos(x)) for x in t]; r2=r*(1-tebal*.5); o=r*tebal*.62; P2=[(r2*np.sin(x)*.93,-r2*np.cos(x)+o) for x in t[::-1]]; s.poli(s.putar(P+P2,c,a-90),w)
    def daun(s,c,r,w,n=22,lb=.016,pj=.040,buka=24,batang=None):      # karangan daun melingkar, terbuka di atas
        for sg in(1,-1):
            A=np.linspace(-90,90-buka,n//2)
            for i,a in enumerate(A):
                p=(c[0]+sg*r*np.cos(W(a)),c[1]+r*np.sin(W(a)))
                for z in(1,-1): q=np.linspace(0,1,9); b=lb*np.sin(np.pi*q**.8); P=list(np.c_[q*pj,b/2])+list(np.c_[q*pj,-b/2])[::-1]; s.poli([(p[0]+sg*x,p[1]+y) for x,y in s.putar(P,(0,0),a+90-z*26)],w)
            batang and s.garis([(c[0]+sg*r*np.cos(W(a)),c[1]+r*np.sin(W(a))) for a in A],batang,.003)
    def bingkai(s,jarak,t,w,bentuk=None,n=121):      # garis sejajar tepi; bentuk(v) = pengali setengah lebar
        b=bentuk or (lambda v:0*v+1); v=np.sin(np.linspace(-np.pi/2,np.pi/2,n)); H=s.Hm/2-jarak; x=np.maximum(s.Wm/2*b(v*H/(s.Hm/2))-jarak,0); s.garis([(-a,y*H) for a,y in zip(x,v)]+[(a,y*H) for a,y in zip(x[::-1],v[::-1])]+[(-x[0],-H)],w,t)
# ---------------- bentuk perisai ----------------
def scutum(W_=.66,H_=1.02,lengkung=.20,bentuk='persegi',p=2.6,potong=.88,tegak=0.,w=None):
    """muka perisai lengkung setabung. W_ = lebar lurus dari tepi ke tepi, lengkung = dalamnya busur (0 = datar). bentuk: 'persegi', 'lonjong', 'tumpul' (lonjong dipotong atas dan bawah), 'segienam', 'kupu' (bersisi lurus menyempit)"""
    c=W_/2; datar=lengkung<1e-4; R=1e3 if datar else (c*c+lengkung**2)/(2*lengkung); th=np.arcsin(min(c/R,1.)) if lengkung<=c else np.pi-np.arcsin(c/R); La=R*th
    wf=w or dict(persegi=lambda v:0*v+1,lonjong=lambda v:np.clip(1-np.abs(v)**p,3e-4,1)**(1/p),tumpul=lambda v:np.clip(1-(np.abs(v)*potong)**p,3e-4,1)**(1/p),segienam=lambda v:1-(1-potong)*np.clip((np.abs(v)-.34)/.66,0,1)*1.,kupu=lambda v:1-(1-potong)*np.abs(v))[bentuk]
    def S(u,v): u,v=KET(u,v); a=u*wf(v)*th; return np.stack([R*np.sin(a),v*H_/2,R*np.cos(a)-R-tegak*v**2],-1)
    S.zf=lambda x,y:np.sqrt(np.maximum(R*R-np.minimum(np.abs(x),c)**2,0))-R-tegak*(np.asarray(y)/(H_/2))**2; S.w=wf; S.La=La; S.H=H_; S.c=c; S.uv=lambda u,v:np.stack(KET(.5+np.asarray(u)*wf(np.asarray(v,float))*.5,.5-np.asarray(v)*.5),-1); S.R=R; return S
def zmuka(S):      # tinggi muka perisai di (x,y); bentuk lain dicari dari kisi
    if hasattr(S,'zf'): return S.zf
    from scipy.interpolate import NearestNDInterpolator,LinearNDInterpolator; a=np.linspace(-1,1,61); U,V=np.meshgrid(a,a,indexing='ij'); Q=S(U,V).reshape(-1,3); _,i=np.unique(np.round(Q[:,:2],5),axis=0,return_index=True); Q=Q[i]; f=LinearNDInterpolator(Q[:,:2],Q[:,2]); g=NearestNDInterpolator(Q[:,:2],Q[:,2])
    def h(x,y): x,y=KET(x,y); z=f(x,y); return np.where(np.isnan(z),g(x,y),z)
    S.zf=h; return h
def lonjong_datar(W_,H_,cekung=.05,tegak=.02,p=2.): return scutum(W_,H_,cekung,'lonjong',p=p,tegak=tegak)
def bundar_(R=.4,cembung=.06,pang=2.):
    def S(u,v): u,v=KET(u,v); r=np.maximum(np.abs(u),np.abs(v)); a=np.arctan2(u,v); return np.stack([R*r*np.sin(a),R*r*np.cos(a),-cembung*r**pang],-1)
    S.zf=lambda x,y:-cembung*np.minimum(np.hypot(x,y)/R,1)**pang; S.uv=lambda u,v:(lambda Q:np.stack([.5+Q[...,0]/(2*R),.5-Q[...,1]/(2*R)],-1))(S(u,v)); S.bulat=R; S.H=2*R; S.La=S.c=R; S.w=lambda v:np.sqrt(np.clip(1-np.asarray(v,float)**2,0,1)); return S
_DATAR={}
def papan_perisai(K,S,muka='muka',dalam='kayu_perisai',tepi='tepi_perisai',TK=.007,rt=.0042,nu=41,nv=61,genggam=.046,datar=True,tali='kayu',lebar_g=.135,bilah=(),nm='perisai',rg=.0105,kulit=None,paku_tepi=None):
    """papan perisai dengan muka bergambar. datar: pegangan mendatar di balik umbo (lengan turun lurus); bila tidak, pegangan tegak. bilah: y (bagian setengah tinggi) bilah penguat di belakang. Hasil (dalam, belakang, titik genggam)"""
    lr=lambda Q:0*Q+[0,0,1.]; uv=getattr(S,'uv',None) or (lambda u,v:np.stack(KET(np.asarray(u)*.5+.5,.5-np.asarray(v)*.5),-1)); z=zmuka(S)
    if hasattr(S,'bulat'):
        R=S.bulat; a=np.linspace(0,2*np.pi,97); r=np.r_[.0008,np.linspace(.04,1,26)]; S0=lambda a,r:(lambda a,r:np.stack([R*r*np.sin(a),R*r*np.cos(a),z(R*r*np.sin(a),R*r*np.cos(a))],-1))(*KET(a,r)); u0=lambda a,r:(lambda Q:np.stack([.5+Q[...,0]/(2*R),.5-Q[...,1]/(2*R)],-1))(S0(a,r)); K.lembar(f'{nm}__{muka}',S0,a,r,-.0008,.0010,lr,uv=u0,tepi=False); K.lembar(f'{nm}__{dalam}',S0,a,r,-TK,TK-.0010,lr,uv=u0,tepi=False); kl=S0(a[:-1],0*a[:-1]+1)
    else:
        a=np.linspace(-1,1,nu); b=np.sin(np.linspace(-np.pi/2,np.pi/2,nv)) if float(S.w(np.array(1.)) if hasattr(S,'w') else 1)<.3 else np.linspace(-1,1,nv); K.lembar(f'{nm}__{muka}',S,a,b,-.0008,.0010,lr,uv=uv,tepi=False); K.lembar(f'{nm}__{dalam}',S,a,b,-TK,TK-.0010,lr,uv=uv,tepi=False)
        f=np.linspace(-1,1,nu)[1:-1]; kl=np.concatenate([S(0*b-1,b),S(f,0*f+1),S(0*b+1,b)[::-1],S(-f,0*f-1)]); d=np.linalg.norm(np.diff(kl,axis=0),axis=1); kl=kl[np.r_[True,d>1e-3]]
    if tepi: K.pipa(f'{nm}__{tepi}',kl-[0,0,TK/2],max(rt,TK*.62),True,ns=8)
    if paku_tepi: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([kl,kl[:1]]),axis=0),axis=1))]; x=np.linspace(0,L[-1],int(L[-1]/.055))[:-1]; p=np.stack([np.interp(x,L,np.r_[kl[:,i],kl[0,i]]) for i in range(3)],1); p=p+u_((kl.mean(0)-p)*[1,1,0])*.014; p[:,2]=z(p[:,0],p[:,1]); paku(K,f'{nm}__{paku_tepi}',p,[[0,0,1.]],.0040,.0024)
    for q in bilah: y0=q*S.H/2; wy=(S.c if hasattr(S,'c') else .3)*float(S.w(np.array(q)))*.90; x=np.linspace(-wy,wy,25); balok(K,f'{nm}__kayu',x,0*x+.013,0*x+.0026,4.,z=z(x,0*x+y0)-TK-.0024,nn=12,ke=lambda Q:np.stack([Q[...,1],y0+Q[...,0],Q[...,2]],-1))
    zg=float(z(0.,0.))-TK-genggam; e=np.linspace(0,1,33); b_=ss(np.clip(np.sin(np.pi*e)*2.4,0,1)); t=lebar_g*np.cos(np.pi*e); x,y=(t,0*t) if datar else (0*t,t*.68); zz=(z(x,y)-TK-.002)*(1-b_)+zg*b_; K.pipa(f'{nm}__{tali}',np.stack([x,y,zz],1),rg,ns=10)
    _DATAR.clear(); datar and _DATAR.update(aktif=True); D,B_=dalam_dari(S); return D,(lambda X,Y:z(X,Y)-TK-.004),[0,0,zg]
_cari_lama=cari_letak
def cari_letak(titik,dalam,ZB,HZ,r,NZ,NP,sk,hadap=50,letak=None,poros=None,putar_=None,nama_='pegangan perisai',bawah=None,tegak=5.):
    """pegangan mendatar: lengan kiri turun lurus, buku jari ke depan, perisai tegak"""
    if not _DATAR: return _cari_lama(titik,dalam,ZB,HZ,r,NZ,NP,sk,hadap=hadap,letak=letak,poros=poros,putar_=putar_,nama_=nama_,bawah=bawah,tegak=tegak)
    GS=rancang(r,nama_)
    def masuk(L): k=(L[:,2]<.12)&(L[:,2]>-.40); k[k]=dalam(L[k,0],L[k,1]); d=np.full(len(L),-1.); d[k]=L[k,2]-ZB(L[k,0],L[k,1]); return d
    bb=bawah if bawah else -.50; yt=[max(y,yF+.03-bb) for y in(-.66,-.70,-.73)]; gps=letak or [[x,y,z] for x in(.30,.34,.37) for y in sorted(set(yt)) for z in(.10,.14,.18)]
    KI,Rm,Tm,El,gp,po=cari_pegangan(None,masuk,GS,titik,gps,poros or [[-.6,0,1.],[-.6,.1,1.],[-.3,0,1.]],[[.5,-1,-.5],[.3,-1,-.8],[.8,-1,-.3]],HZ,(-1,0,0),hadap=hadap if hadap!=50 else 62,tegak=8.); return Rm,Tm,pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,NP,sk),KI
def perisai_siap(K,S,hadap=None,**k):      # kamus perisai= untuk selesai()
    dl,bl,HZ=papan_perisai(K,S,**k); q=dict(K=K,dalam=dl,belakang=bl,HZ=HZ,r=k.get('rg',.0105),bawah=-S.H/2); hadap and q.update(hadap=hadap); return q
def titik_muka(S,o=0.): z=zmuka(S); return lambda x,y,q=0.:(lambda x,y,q:np.stack([x,y,z(x,y)+o+q],-1))(*KET(x,y,q))
# ---------------- umbo dan rusuk ----------------
def umbo(K,S,bahan='besi',r=.060,h=.058,flens=.034,c=(0,0),paku_=8,puncak=0.,nm='perisai',pr=None,tebal=.0014,kotak=None,garis_=True,dasar=.0006,uv=False):
    """umbo berkubah di atas muka. flens: lebar pinggiran bundar; kotak=(setengah lebar, setengah tinggi): pelat persegi seperti scutum Romawi; puncak: tonjolan kerucut di tengah; pr(q): profil kubah 0..1"""
    F=titik_muka(S); f=pr or (lambda q:np.clip(1-q**2.5,0,1)**.5)
    if kotak:
        bx,by=kotak; n=41; gx=np.sin(np.linspace(-np.pi/2,np.pi/2,n))*.25+np.linspace(-1,1,n)*.75; U,V=np.meshgrid(gx,gx,indexing='ij'); X,Y=U*bx,V*by; d=np.hypot(X,Y); hh=np.where(d<r,h*f(np.clip(d/r,0,1))+puncak*np.clip(1-d/(r*.35),0,1)**2,0)+.0020*np.exp(-((d-r*1.10)/.0030)**2)*garis_+.0014*np.exp(-((np.maximum(np.abs(X)-bx,np.abs(Y)-by)+.008)/.0022)**2)*garis_
        Q=F(X+c[0],Y+c[1],hh+dasar+tebal)
        for T_,sg in((Q,1),(F(X+c[0],Y+c[1],dasar*.5),-1)): m=kisi(T_); K.tambah(f'{nm}__{bahan}',(m[0],m[1],m[2]) if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
        e=np.concatenate([F(gx*bx+c[0],0*gx-by+c[1],dasar),F(0*gx+bx+c[0],gx*by+c[1],dasar)[1:],F(-gx*bx+c[0],0*gx+by+c[1],dasar)[1:],F(0*gx-bx+c[0],-gx*by+c[1],dasar)[1:-1]]); K.pipa(f'{nm}__{bahan}',e,.0012,True,ns=5)
        if paku_: P=[(x*bx*.88,y*by*.90) for x in(-1,1) for y in(-1,0,1)]; P=np.array(P); paku(K,f'{nm}__{bahan}',F(P[:,0]+c[0],P[:,1]+c[1],dasar+tebal),[[0,0,1.]],.0048,.0028)
    else:
        q=np.r_[.004,np.linspace(.08,.97,14),1.,1.03,1.03+flens/r*.5,1.03+flens/r]; a=np.linspace(0,2*np.pi,49); A,Q_=np.meshgrid(a,q,indexing='ij'); X,Y=r*Q_*np.sin(A),r*Q_*np.cos(A); H_=np.where(Q_<=1,h*f(np.clip(Q_,0,1))+puncak*np.clip(1-Q_/.35,0,1)**1.5,0)+dasar+tebal; T_=F(X+c[0],Y+c[1],H_); m=kisi(T_); K.tambah(f'{nm}__{bahan}',m[:3] if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1])); R1=r*q[-1]; K.pipa(f'{nm}__{bahan}',F(R1*np.sin(a[:-1])+c[0],R1*np.cos(a[:-1])+c[1],dasar*.5),.0014,True,ns=5)
        if paku_: t=np.arange(paku_)*2*np.pi/paku_+.3; q=r*1.03+flens*.55; paku(K,f'{nm}__{bahan}',F(q*np.sin(t)+c[0],q*np.cos(t)+c[1],dasar+tebal),[[0,0,1.]],.0044,.0026)
def spina(K,S,bahan='kayu_perisai',w0=.008,h0=.007,w1=.036,h1=.040,L1=.17,v0=.92,pelat=None,pw=.085,ph=.055,nm='perisai'):
    """rusuk kayu tegak yang menebal di tengah seperti biji jelai (umbo kayu). pelat = bahan pelat besi yang menyilang di atasnya"""
    H2=S.H/2; z=zmuka(S); b=lambda y:np.exp(-np.abs(np.asarray(y)/L1)**2.4); w=lambda y:w0+(w1-w0)*b(y); h=lambda y:h0+(h1-h0)*b(y); y=np.linspace(-v0*H2,v0*H2,81); a=np.linspace(-1,1,13); A,Y=np.meshgrid(a,y,indexing='ij'); uj=np.clip((v0*H2-np.abs(Y))/.03,.02,1)**.5; X=A*w(Y)*(.4+.6*uj); Q=np.stack([X,Y,z(X,Y)+h(Y)*uj*np.sqrt(np.clip(1-A**2,0,1))+.0004],-1); m=kisi(Q); K.tambah(f'{nm}__{bahan}',m[:3] if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    F=lambda x,y,o=0.:(lambda x,y,o:np.stack([x,y,z(x,y)+np.maximum(h(y)*np.sqrt(np.clip(1-(x/w(y))**2,0,1)),.0)+.0008+o],-1))(*KET(x,y,o))
    if pelat:
        x=np.linspace(-pw,pw,41); y=np.linspace(-ph,ph,15); K.lembar(f'{nm}__{pelat}',lambda a,b:F(a,b),x,y,0.,.0014,lambda Q:0*Q+[0,0,1.]); P=np.array([(sx*(pw-.014),sy*(ph-.016)) for sx in(1,-1) for sy in(1,-1)]); paku(K,f'{nm}__{pelat}',F(P[:,0],P[:,1],.0014),[[0,0,1.]],.0060,.0036)
    return F
def tepi_logam(K,S,bahan,atas=True,bawah=True,rv=.34,nm='perisai',TK=.007,r=.0052):      # sengkang logam di tepi atas dan bawah (Polybios VI.23)
    for sg,ada in((1,atas),(-1,bawah)):
        if ada: v=np.sin(np.linspace(0,1,40)*np.pi/2)*(1-rv)+rv; L=np.concatenate([S(0*v-1,sg*v),S(np.linspace(-1,1,25),0*np.linspace(0,1,25)+sg),S(0*v+1,sg*v)[::-1]]); d=np.linalg.norm(np.diff(L,axis=0),axis=1); L=L[np.r_[True,d>1e-3]]; K.pipa(f'{nm}__{bahan}',L-[0,0,TK/2],r,ns=8)
def lambang(K,S,bahan,pts,c=(0,0),teb=.0012,nm='perisai',cm=False,o=.0006):      # lempeng logam datar di muka perisai
    F=titik_muka(S)
    for sg in((1,-1) if cm else (1,)): _keping_ms(K,f'{nm}__{bahan}',np.array([(c[0]+x*sg,c[1]+y) for x,y in pts],float),0.,teb,lambda Q:F(Q[:,0],Q[:,1],Q[:,2]+o),.0005)
def _keping_ms(kk,nm,pts,z0,z1,ke=lambda q:q,miring=.0006):      # sama dengan keping() Mughal (nama itu dipakai ulang oleh kit Yunani)
    p=np.asarray(pts,float); ar=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if ar>0 else p[::-1]; n=len(p); e=np.roll(p,-1,0)-p; nn=u_(np.stack([e[:,1],-e[:,0]],1)); nv=u_(nn+np.roll(nn,1,0)); q=p-nv*miring; f=telinga(q)
    def kirim(A,N_,f): a=ke(A); b=ke(A+N_*1e-4); no=u_(b-a); c=np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]); k=(c*no[f[:,0]]).sum(1)<0; f=f.copy(); f[k]=f[k][:,::-1]; kk.tambah(nm,(a,no,f))
    kirim(np.column_stack([q,np.full(n,z1)]),np.tile([0,0,1.],(n,1)),f); kirim(np.column_stack([p,np.full(n,z0)]),np.tile([0,0,-1.],(n,1)),f); A=[];N_=[];F=[]
    for i in range(n): j=(i+1)%n; k=len(A)*4; A.append([[*p[i],z0],[*p[j],z0],[*q[j],z1],[*q[i],z1]]); N_.append(np.tile(u_(np.array([nn[i,0],nn[i,1],.3])),(4,1))); F+=[[k,k+1,k+2],[k,k+2,k+3]]
    kirim(np.concatenate(A),np.concatenate(N_),np.array(F))
_keping_yn=keping
def keping(K,nm,a,*r,**k): return (_keping_yn if callable(a) else _keping_ms)(K,nm,a,*r,**k)
for _f in('relief','cuirass','helmets','weapons','standards','gladiators','late','masks'): exec(compile(open(f'/home/claude/zirah/bengkel/roman/{_f}.py').read(),f'roman/{_f}.py','exec'))
Zirah.batas_lengan=.118; Zirah.otot_nu=77; Zirah.otot_nv=65
POLA['email']=lambda c:{**POLA['polos'](c),'kasar':.22}
_motif_lama=Zirah.motif_kain
def _motif_halus(s,nm,skala=.27,halus=0):      # halus>0: arah proyeksi diratakan dulu sebanyak itu, supaya corak di kain berlipat tidak terpotong-potong
    if not halus: return _motif_lama(s,nm,skala)
    kk=nm not in s.J and nm in s.K.Z; m0=s.K.hasil()[nm] if kk else s.J[nm]; V,Nn,F_=(np.asarray(a) for a in m0[:3]); q=np.round(V,5); _,iv=np.unique(q,axis=0,return_inverse=True); iv=iv.reshape(-1); F=iv[F_]; n=int(iv.max())+1; n_=np.cross(V[F_[:,1]]-V[F_[:,0]],V[F_[:,2]]-V[F_[:,0]]); M=np.zeros((n,3))
    for k in range(3): np.add.at(M,F[:,k],n_)
    from scipy.sparse import coo_matrix
    e=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr(); d=1/np.maximum(np.asarray(A.sum(1)).ravel(),1)
    M=np.abs(M)/np.maximum(np.linalg.norm(M,axis=1,keepdims=True),1e-9)      # dua sisi kain dianggap searah
    for _ in range(halus): M=.5*M+.5*(A@M)*d[:,None]
    ax=np.argmax(M[F].mean(1)*[1.,.45,1.],1); w=s.W.get(nm); idx=[];F2=[];uv=[];o=0
    for k,(a,b) in enumerate(((2,1),(0,2),(0,1))):
        f=F_[ax==k]
        if not len(f): continue
        u,i2=np.unique(f,return_inverse=True); idx.append(u); F2.append(i2.reshape(-1,3)+o); o+=len(u); uv.append(np.stack([V[u,a],-V[u,b]],1)/skala)
    idx=np.concatenate(idx); m1=(V[idx],Nn[idx],np.vstack(F2),np.vstack(uv))+((np.asarray(m0[4])[idx] if m0[4] is not None else None,) if kk and len(m0)>4 else ())
    if kk: s.K.Z[nm]=[m1]; return s
    s.J[nm]=m1
    if isinstance(w,np.ndarray): s.W[nm]=w[idx]
    s.kunci=hashlib.sha1((s.kunci+'motif'+nm+str(halus)).encode()).hexdigest(); return s
Zirah.motif_kain=_motif_halus
