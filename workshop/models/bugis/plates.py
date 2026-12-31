# pelat kuningan dan penutup lamena, keris, selempang lebar -> pelat.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; F=np.minimum(q['bz'],.2); luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
rp=tabel_(F,lo,h,CZ,-.80,-.25,2.5,3)
def P0(t,y,o=0.,f=rp): t,y,o=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float),np.asarray(o,float)); r=f(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
tt=np.linspace(0,np.pi,400); c=P0(tt,-.45); Ls=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; ts=lambda s:np.interp(np.abs(s),Ls,tt)*np.sign(s); print('setengah lingkar dada',Ls[-1].round(3))
# ================= tiap sisi 6, 6, 5, dan 4 pelat di badan, lalu 4 pelat di pinggul =================
Y0,H1=-.272,.0432; KOL=((.0040,.040,6,0.),(.0530,.034,6,0.),(.0960,.034,5,.020),(.1390,.032,4,.012)); n=0
def pelat(sg,s0,w,ya,yb,miring=0.):
    S=lambda u,v:P0(ts(sg*(s0+w*u)),ya(u)+(yb-ya(u))*v,.0010+.0016*v); K.lembar('pelat__pelat_kuningan',S,np.linspace(0,1,7),np.linspace(0,1,5),0.,.0013,luar)
    for u in(.10,.90):
        for v in(.12,.88): p=S(np.array(u),np.array(v)); e=np.linspace(0,2*np.pi,11)[:-1]; nn=u_(luar(p)); tn=u_(np.cross([0,1.,0],nn))*np.sign(u-.5)*sg; K.pipa('pelat__cincin',p+nn*.0014+tn*.0040+np.outer(np.cos(e)*.0042,tn)+np.outer(np.sin(e)*.0030,nn),.0008,True,ns=4)      # cincin yang mengikat pelat ke rantai
for sg in(1,-1):
    for s0,w,nr,mr in KOL:
        for i in range(nr): a=Y0-H1*(6-nr+i); pelat(sg,s0,w,(lambda u,a=a,mr=mr,i=i:a-mr*np.asarray(u)*(i==0)),a-H1-.0016); n+=1
    for j in range(4): s0=.034+.046*j; pelat(sg,s0,.034,lambda u:-.650+0*np.asarray(u),-.702); n+=1
print('pelat',n)
S=lambda u,v:P0(ts(-.0015-.018*u),Y0-.250*v,.0030+.0004*np.sin(np.pi*u)); K.lembar('pelat__tembaga',S,np.linspace(0,1,5),np.linspace(0,1,17),0.,.0012,luar)      # bilah tembaga di tepi kanan pemakai
for y in Y0-H1*np.array([.55,1.9,3.2,4.5]):
    paku(K,'pelat__cincin',P0(ts(.0130),y,.0030),luar(P0(ts(.0130),y)),.0056,.0036); paku(K,'pelat__cincin',P0(ts(-.0105),y,.0045),luar(P0(ts(-.0105),y)),.0044,.0030); s=np.r_[np.linspace(-.0105,.0130,9)]; K.pipa('pelat__cincin',P0(ts(s),y,.0062+.0010*np.sin(np.linspace(0,np.pi,9))),.0011,ns=5)
# ================= keris: ruang lokal, y=0 mulut sarung, ujung ke y negatif, hulu ke atas dan menekuk ke x =================
KR=Kaku(); yy=np.linspace(0,-.365,24); KR.loft('keris__emas_keris',yy[::-1],0.,np.interp(-yy[::-1],[0,.05,.34,.365],[.0165,.0150,.0110,.0120]),np.interp(-yy[::-1],[0,.05,.365],[.0085,.0078,.0062]),nj=18)
u=np.linspace(-1,1,21); a=np.linspace(0,2*np.pi,17); w=np.where(u>0,.046,.036)*u; yt=.012+.016*np.abs(u)**2.2; yb=-.018+.024*np.abs(u)**1.6; te=.0100*np.sqrt(np.clip(1-.82*np.abs(u)**3,0,1)); S=np.stack([np.repeat(w[:,None],17,1),((yt+yb)/2)[:,None]+((yt-yb)/2)[:,None]*np.sin(a),te[:,None]*np.cos(a)],-1); S=np.concatenate([S[:1]*0+S[:1].mean(1,keepdims=True),S,S[-1:]*0+S[-1:].mean(1,keepdims=True)]); KR.tambah('keris__emas_keris',mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
KR.loft('keris__emas_keris',np.array([-.384,-.378,-.368,-.352]),0.,[.0140,.0185,.0165,.0112],[.0060,.0075,.0072,.0066],nj=18)
for y0 in(-.050,-.056,-.330): e=np.linspace(0,2*np.pi,25)[:-1]; KR.pipa('keris__emas_keris',np.stack([.0162*np.interp(-y0,[0,.36],[1,.72])*np.cos(e),0*e+y0,.0092*np.interp(-y0,[0,.36],[1,.80])*np.sin(e)],1),.0013,True,ns=5)
t=np.linspace(0,1,26); c=Cs([0,.35,.62,1],np.array([[0,.012,0],[.002,.044,0],[.010,.074,0],[.050,.092,0]]))(t); KR.pipa('keris__emas_keris',c,np.interp(t,[0,.06,.12,.4,.75,.92,1],[.0085,.0110,.0088,.0100,.0128,.0110,.0040]),ns=14); KR.bola('keris__emas_keris',[0,.014,0],.0125,(1,.55,.9),2)
KH=KR.hasil(); sr=np.concatenate([titik_permukaan(m[0],m[2],.004) for m in KH.values()]); Fk=np.minimum(F,q['jk'])
A,B_=P0(-W(38),-.515,.022),P0(-W(66),-.840,.022,lambda t,y:rp(t,np.maximum(y,-.70))+0*np.asarray(y)); Yk=u_(A-B_); Nk=luar(P0(-W(52),-.62)); Zk=u_(Nk-Yk*(Nk@Yk)); Rk=np.stack([np.cross(Yk,Zk),Yk,Zk],1); To=A.copy()
for _ in range(200):
    d=sampel(Fk,lo,h,sr@Rk.T+To).min()
    if d>.0050: break
    To=To+Zk*.0015
print('keris ke baju mm',round(d*1000,1),'letak',To.round(3)); [K.tambah(n,putar(m,Rk,To)) for n,m in KH.items()]
# ================= selempang sangat lebar yang menutup pita rantai di pinggang dan menjepit keris =================
KS=Kain(); g=Grid([-.24,-.70,-.24],[.24,-.47,.26],.0032); G=np.stack([g.X,g.Y,g.Z],-1); f_=(sampel(F,lo,h,G)-.0044).astype(F4); dk=np.full(g.n,.2,F4); k_=(np.abs((G-To)@Rk[:,2])<.07)&(np.abs((G-To)@Rk[:,0])<.09); dk[k_]=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.0025) for m in KH.values()])@Rk.T+To).query(G[k_])[0]-.0030
U=np.minimum(f_,dk); hl=np.minimum(g.S(g.tutup(U,.070,.006,2,True),.006),U-.0012); an=np.arctan2(g.X,g.Z-CZ); v=(g.Y+.583-.007*np.sin(an*2+1))/.052; tb=.0034+.0050*np.sqrt(np.clip(1-v**2,0,1))+.0020*np.abs(np.sin((v*2.3+.28*np.sin(an*2+1)+.12*np.sin(an*5))*np.pi)); sl=g.S((hl-tb).astype(F4),.0015)
KS.buat(g,'selempang__kain_selempang',mx(sl,-(sl+.0062),np.abs(v)*.052-.052),11000)
rk=tabel_(np.minimum(F,q['jk']),lo,h,CZ,-.995,-.50,3,2,.004); tk=W(26); cc=P0(tk,-.585,.018,rk); nn=u_(luar(cc)); K.bola('selempang__kain_selempang',cc+nn*.001,.018,(1.25,1.15,.62),3)
YU=-1.130
for s_,yb in((1,YU),(-1,YU+.075)):
    w=.070; o0=.0070 if s_>0 else .0120; t1=tk+s_*W(9)
    def Se(a,v,s_=s_,yb=yb,o0=o0,t1=t1): y=-.590+(yb+.590)*v; kb=np.interp(v,[0,.10,.30,1],[.22,.45,.85,1.]); t=tk+(t1-tk)*np.clip(v/.25,0,1)**.7+a*w*kb/.180; lp=.0060*np.sin(a*np.pi*2.6+s_)*(1.15-.4*v); return P0(t,y,o0+.0055+lp+.0100*np.clip(1-v/.10,0,1),lambda t,y:rk(t,np.maximum(y,-.985)))
    K.lembar('selempang__ujung_selempang',Se,np.linspace(-1,1,29),np.linspace(0,1,37),0.,.0015,luar,uv=lambda a,v:np.stack([.5+a*.5,v],-1))
o=K.hasil(); o={n:(m[:4] if n.endswith('__ujung_selempang') else m[:3]) for n,m in o.items()}
for n,m in KS.o.items(): o[n]=sambung([m[:3],o[n]]) if n in o else m[:3]
simpan('pelat.npy',o); jumlah(o)
