"""busur silang, sekitar 1300: ruang lokal Y = arah anak panah (kacang pelepas di y=0), Z = atas, X = kanan pemakai"""
from helpers import *
YD,YB_=.262,-.500                       # ujung depan dan pantat gagang
ZA=.0225                                # tinggi bidang atas gagang
def penampang(y): return np.interp(y,[YB_,YB_+.03,-.30,-.09,-.045,.045,.09,YD-.05,YD],[.0150,.0172,.0184,.0200,.0232,.0232,.0200,.0185,.0182]),np.interp(y,[YB_,YB_+.03,-.30,-.09,-.045,.045,.09,YD-.05,YD],[.0135,.0150,.0160,.0200,.0265,.0265,.0225,.0205,.0205])
YP,ZP=.247,.0010                        # pusat busur (di takik ujung depan)
KT=.0310                                # tinggi tali di atas sumbu gagang saat dikokang
ys_=.340
def lengkung(tarik):                    # garis tengah lengan busur: x>=0
    s=np.linspace(0,.352,40); u=s/.352; k0=(1.35 if not tarik else 2.75); sud=np.cumsum(np.where(u<.10,.15,1)*np.where(u>.80,-.55 if not tarik else -.25,1.)*k0)*(s[1]-s[0]); x=np.cumsum(np.cos(sud))*(s[1]-s[0]); x-=x[0]; y=-np.cumsum(np.sin(sud))*(s[1]-s[0]); y-=y[0]; return x,YP+y
def busur(k,nm,tarik):
    x,y=lengkung(tarik); xx=np.concatenate([-x[::-1][:-1],x]); yy=np.concatenate([y[::-1][:-1],y]); u=np.abs(np.concatenate([-np.linspace(0,1,40)[::-1][:-1],np.linspace(0,1,40)]))
    tb=np.interp(u,[0,.08,.5,.9,1],[.0165,.0160,.0125,.0080,.0058]); lb=np.interp(u,[0,.08,.45,.85,.95,1],[.0200,.0200,.0215,.0130,.0095,.0075]); zz=ZP+.0055*u**1.5
    M=np.array([[0,1.,0],[1,0,0],[0,0,-1]])      # loft (y'->x, x'->y)
    def lf(sel,dw,dt,ny=16): return pindah(loft(xx[sel],yy[sel]-YP,tb[sel]+dw,lb[sel]+dt,ny,2.6),M,(0,YP,0))
    a=lf(slice(None),0,0); 
    for m in a: m[0][:,2]+=np.interp(np.abs(m[0][:,0]),xx[39:],zz[39:])
    k.isi(nm+'__kulitkayu',a)
    for sg in(1,-1):                     # ujung tanduk bertakik dan lilitan urat
        s=(xx*sg>x[-5]); m_=pindah(loft(np.sort(xx[s]) if sg>0 else np.sort(xx[s]),(yy[s]-YP),tb[s]+.0012,lb[s]+.0012,14,2.4),M,(0,YP,0)); [m[0].__setitem__((slice(None),2),m[0][:,2]+np.interp(np.abs(m[0][:,0]),xx[39:],zz[39:])) for m in m_]; k.isi(nm+'__tanduk',m_)
        for i in(12,24): j=39+sg*i; t=np.array([xx[j+1]-xx[j-1],yy[j+1]-yy[j-1],0]); t/=np.linalg.norm(t); n_=np.array([-t[1],t[0],0]); a=np.linspace(0,2*np.pi,20,endpoint=False); [k.pipa(nm+'__urat',np.array([xx[j],yy[j],zz[j]])+t*d+(tb[j]+.0006)*np.sign(np.cos(a))[:,None]*abs(np.cos(a))[:,None]**.8*n_+(lb[j]+.0006)*(np.sign(np.sin(a))*abs(np.sin(a))**.8)[:,None]*np.array([0,0,1.]),.0011,True,5) for d in(-.0022,0,.0022)]
    # tali
    xt,yt=x[-3],y[-3]; zt=ZP+.0055+.001; uj=np.array([[-xt,yt-.004,zt],[xt,yt-.004,zt]]); r0=.0030
    if tarik: P_=np.array([uj[0],[-.0165,-.0010,KT],[-.010,-.0062,KT],[.010,-.0062,KT],[.0165,-.0010,KT],uj[1]]); L=np.concatenate([np.linspace(P_[i],P_[i+1],n,endpoint=False) for i,n in enumerate((26,3,4,3,26))]+[P_[-1:]])
    else: ym=yt-.006; L=np.stack([np.linspace(-xt,xt,41),0*np.linspace(0,1,41)+yt-.004-.002*(1-np.linspace(-1,1,41)**2),np.interp(np.abs(np.linspace(-xt,xt,41)),[0,.03,xt],[ZA+.0036,ZA+.0036,zt])],1)
    k.pipa(nm+'__tali',L,r0,ns=8); tg=[L[len(L)//2-3:len(L)//2+4]]; k.pipa(nm+'__urat',np.array([q for q in L if abs(q[0])<(.030 if tarik else .036)]),r0+.0007,ns=8)
    for sg,p,q in((-1,L[0],L[2]),(1,L[-1],L[-3])):                      # simpul mata di ujung
        j=39+sg*37; a=np.linspace(0,2*np.pi,18,endpoint=False); t=np.array([xx[j+1]-xx[j-1],yy[j+1]-yy[j-1],0]); t/=np.linalg.norm(t); n_=np.array([-t[1],t[0],0]); k.pipa(nm+'__tali',np.array([xx[j],yy[j],zz[j]])+(tb[j]+.0030)*np.cos(a)[:,None]*n_+(lb[j]+.0030)*np.sin(a)[:,None]*np.array([0,0,1.]),r0*.85,True,7)
    print('tali',nm,'panjang',round(np.linalg.norm(np.diff(L,axis=0),axis=1).sum(),4),'ujung',np.round([xt,yt],3)); return yt
def buat():
    k=Kaku()
    # gagang: bidang atas rata beralur, penampang membulat
    y=np.concatenate([np.linspace(YB_,-.06,26),np.linspace(-.05,.05,12),np.linspace(.06,YD,20)]); w,t=penampang(y); w=w*np.interp(y,[YB_,YB_+.012],[.80,1]); a=np.linspace(0,2*np.pi,33)[:-1]; c,s=np.cos(a),np.sin(a); c=np.sign(c)*abs(c)**.62; s=np.sign(s)*abs(s)**.62
    Zb=np.where(s[None]>0,s[None]*ZA,s[None]*(2*t[:,None]-ZA)); X_=w[:,None]*c[None]; al=(abs(X_)<.0045)&(s[None]>.8)&(y[:,None]>-.016); S=np.stack([X_,np.repeat(y[:,None],32,1),Zb-al*.0030],-1); m=luarkan(kisi(S,True),np.zeros(3)); cc=np.repeat(np.stack([0*y,y,0*y],1),32,0); m=m if ((m[0]-cc)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); uv=np.stack([np.repeat((a/(2*np.pi))[None],len(y),0),np.repeat(((y-YB_)/.80)[:,None],32,1)],-1).reshape(-1,2); k.tambah('busur__kayu',(*m,uv))
    for e,sg in((0,-1),(-1,1)): q=np.vstack([S[e],S[e].mean(0)]); i=np.arange(32); f=np.stack([i,(i+1)%32,np.full(32,32)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); k.tambah('busur__kayu',(q,np.tile([0,sg,0.],(33,1)),f if fn[1]*sg>0 else f[:,::-1],q[:,[0,2]]*6))
    # kacang pelepas (tanduk rusa): silinder dengan takik tali dan celah anak panah; dudukannya logam gelap
    r=.0150; a=np.linspace(0,2*np.pi,41)[:-1]
    for x0,x1 in((-.0125,-.0042),(.0042,.0125)):
        rr=np.where((a>W(74))&(a<W(112)),r*.62,r); cz=ZA-.0060; S=np.stack([np.stack([0*a+x,rr*np.cos(a),cz+rr*np.sin(a)],-1) for x in(x0,x1)]); m=kisi(S,True); c0=np.array([(x0+x1)/2,0,cz]); k.tambah('busur__tulang',m if ((m[0]-c0)*m[1]*[0,1,1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
        for x,sg in((x0,-1),(x1,1)): q=np.vstack([S[0 if sg<0 else 1],[[x,0,cz]]]); i=np.arange(40); f=np.stack([i,(i+1)%40,np.full(40,40)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); k.tambah('busur__tulang',(q,np.tile([sg,0,0.],(41,1)),f if fn[0]*sg>0 else f[:,::-1]))
    k.isi('busur__tulang',pindah(loft(np.array([-.0044,.0044]),0,.0042,.0042,20),np.array([[0,1.,0],[1,0,0],[0,0,-1]]),(0,0,ZA-.006)))
    for sg in(1,-1): k.lembar('busur__tulang',lambda U,V,sg=sg:np.stack([sg*(.0150+.0045*V),.026*U,0*U+ZA-.0006],-1),np.linspace(-1,1,9),np.linspace(0,1,3),0.,.0014,lambda q:q*0+[0,0,1.])   # pelat tanduk di tepi dudukan
    for y0 in(.030,-.030): [k.bola('busur__besi',np.array([sg*.0175,y0,ZA]),.0024,(1,1,.5)) for sg in(1,-1)]
    # poros kacang dan pelatuk: kepala pasak di sisi gagang
    for y0,z0,r_ in((0,ZA-.006,.0032),(-.040,-.010,.0036)): [k.bola('busur__besi',np.array([sg*(.0230 if y0==0 else .0228),y0,z0]),r_,(.55,1,1),2) for sg in(1,-1)]
    # pelatuk panjang
    p=Cs(np.arange(8),np.array([[0,-.030,-.018],[0,-.040,-.031],[0,-.060,-.0325],[0,-.100,-.0290],[0,-.16,-.0262],[0,-.23,-.0252],[0,-.290,-.0300],[0,-.325,-.0400]]))(np.linspace(0,7,46)); wd=np.interp(np.linspace(0,7,46),[0,2,5,6.6,7],[.0050,.0048,.0060,.0075,.0055]); k.tambah('busur__besi',pita_(p,[1,0,0],.0062,wd)); 
    # sandaran tanduk untuk anak panah, pasak tali pengikat
    k.isi('busur__tanduk',loft(np.array([YD-.012,YD-.011,YD-.002,YD-.001]),0,np.array([.009,.010,.010,.009]),np.array([.0018,.0025,.0025,.0018]),12,3,z=ZA+.0008))
    # sanggurdi besi: lengkung lebar 11 cm, panjang 13 cm dari ujung
    a=np.linspace(0,np.pi,26); yS=YD+.004; L=np.concatenate([[[.0205,yS-.012,-.004]],[[.0215,yS+.006,-.004]],np.stack([.0540*np.cos(a)*(1-.0*a),yS+.052+.066*np.sin(a)**.85,0*a-.004],1),[[-.0215,yS+.006,-.004]],[[-.0205,yS-.012,-.004]]]); L=Cs(np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))],L)(np.linspace(0,np.linalg.norm(np.diff(L,axis=0),axis=1).sum(),60)); k.tambah('busur__besi',pita_(L,[0,0,1],.0058,np.interp(np.linspace(-1,1,60),[-1,-.6,0,.6,1],[.0045,.0048,.0095,.0048,.0045])))
    # tali rami pengikat busur dan sanggurdi: dari lubang gagang (y=.185) menyilang ke depan busur
    for sg in(1,-1):
        for d in range(5):
            o=(d-2)*.0036; P=np.array([[sg*.0205,.186+o*.4,.000+o*.5],[sg*.0225,.206,.013+o*.35],[sg*(.026+abs(o)),YP-.004,.0250+.0008*d],[sg*(.0290+o),YP+.0185,.0130],[sg*(.0290+o),YP+.0190,-.010],[sg*(.026+abs(o)),YP-.004,-.0230-.0008*d],[sg*.0225,.206,-.014-o*.35],[sg*.0205,.186-o*.4,-.001-o*.5]]); k.pipa('busur__rami',Cs(np.arange(8),P)(np.linspace(0,7,40)),.00185,ns=6)
    a=np.linspace(0,2*np.pi,24,endpoint=False)
    for d in range(5): w_,t_=penampang(.176+d*.0036); q=np.stack([(w_+.0012)*np.sign(np.cos(a))*abs(np.cos(a))**.62,0*a+.176+d*.0036,np.where(np.sin(a)>0,abs(np.sin(a))**.62*(ZA+.0012),-abs(np.sin(a))**.62*(2*t_-ZA+.0012))],1); k.pipa('busur__rami',q,.0018,True,6)
    busur(k,'lepas',False); yt=busur(k,'tarik',True)
    k.isi('baut_silang__x',[]) if False else None; anak(k,'baut',np.array([0,-.0023,ZA+.0024]),np.array([0,1.,0]),.345)
    return k
def anak(k,nm,p0,arah,PJ,puntir=0.):       # anak panah silang: batang kayu gemuk, dua sirip kulit/kayu, mata besi bersoket
    arah=u_(np.array(arah,float)); a=u_(np.cross(arah,[.0,.0,1.]) if abs(arah[2])<.9 else np.cross(arah,[1.,0,0])); b=np.cross(a,arah); c,s=np.cos(puntir),np.sin(puntir); a,b=a*c+b*s,b*c-a*s; R=np.stack([a,arah,np.cross(a,arah)],1)
    y=np.array([0,.001,.017,.05,PJ*.35,PJ*.7,PJ-.062]); w_=np.array([.0036,.0039,.0040,.0056,.0066,.0066,.0056]); L=loft(y,0,w_,w_,12); k.isi(nm+'__kayupanah',pindah(L,R,p0))
    y=np.array([PJ-.075,PJ-.074,PJ-.050,PJ-.038,PJ-.022,PJ]); L=loft(y,0,np.array([.0064,.0070,.0066,.0072,.0080,.0006]),np.array([.0064,.0070,.0066,.0072,.0080,.0006]),8,1.5); k.isi(nm+'__besi',pindah(L,R,p0))
    for sg in(1,-1):
        S=lambda U,V,sg=sg:np.stack([sg*(.0045+.0125*V*np.sin(np.clip(U,0,1)*np.pi*.93+.12)**.7),.022+.095*U,0*U],-1); L=list(lembar(S,np.linspace(0,1,9),np.linspace(0,1,3),-.0005,.0010,lambda q:q*0+[0,0,1.])); k.isi(nm+'__sirip',pindah(L,R,p0))
if __name__=='__main__':
    k=buat(); H=k.hasil(); print({n:len(m[2]) for n,m in H.items()}); np.save('silang.npy',np.array(H,dtype=object),allow_pickle=True)
