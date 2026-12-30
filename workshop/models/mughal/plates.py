# empat pelat emas pada baju rantai (dua dada, dua samping), tiga tali bergesper ikan, selempang (patka) -> pelat.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; F=np.minimum(q['bz'],.2)
tabel=lambda *a:tabel_(F,lo,h,CZ,*a)
luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
rp=tabel(-.66,-.32,5,4)
def P0(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rp(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
tt=np.linspace(0,np.pi,400); c=P0(tt,-.47); Ls=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; ts=lambda s:np.interp(np.abs(s),Ls,tt)*np.sign(s); print('setengah lingkar dada',Ls[-1].round(3))
OF,TB=.0010,.0016
# pelat dada 18 x 25 cm, pelat samping 15-17 x 20 cm dengan tepi atas melengkung di bawah ketiak
yA_,yB_=-.338,-.588; sud=lambda a,v:0*a
def tepi(nm,S,u0,u1,v0,v1,n=20):      # bibir besi di keliling pelat
    k=lambda a,b_,m:np.linspace(a,b_,m)[:-1]; U=np.r_[k(u0,u1,n),np.full(n-1,u1),k(u1,u0,n),np.full(n-1,u0)]; V=np.r_[np.full(n-1,v0),k(v0,v1,n),np.full(n-1,v1),k(v1,v0,n)]; K.pipa(nm,S(U,V,OF+TB*.5),.0013,True,ns=6)
for sg in(1,-1):
    Sd=lambda u,v,o=0.,sg=sg:P0(ts(sg*(.0045+.178*u)),yA_+(yB_-yA_)*v,o); K.lembar('pelat__pelat_depan',Sd,np.linspace(0,1,17),np.linspace(0,1,15),OF,TB,luar,uv=lambda u,v:np.stack([u,v],-1)); tepi('pelat__besi',Sd,0,1,0,1)
    ya=lambda u:-.398-.034*np.sin(np.pi*np.clip(u,0,1))**1.2-.012*u; sw=lambda u,v:.222+(.142+.030*v)*u; Ss=lambda u,v,o=0.,sg=sg:P0(ts(sg*sw(u,v)),ya(u)+(-.598-ya(u))*v,o); K.lembar('pelat__pelat_samping',Ss,np.linspace(0,1,15),np.linspace(0,1,13),OF,TB,luar,uv=lambda u,v:np.stack([u,v],-1)); tepi('pelat__besi',Ss,0,1,0,1)
# ================= tiga tali kulit dengan gesper berbentuk ikan =================
for y0 in(-.378,-.462,-.546):
    of=OF+TB+.0003; K.lembar('pelat__tali_kulit',lambda t,v,y0=y0:P0(ts(t),y0+v*.0052),np.linspace(-.054,.054,17),np.linspace(-1,1,4),of,.0022,luar)
    for sg in(1,-1):
        s=np.linspace(0,1,23); w=np.interp(s,[0,.06,.18,.34,.55,.74,.82,.90,1],[.0008,.0034,.0062,.0074,.0062,.0030,.0026,.0062,.0096]); hh=np.interp(s,[0,.1,.35,.7,.82,1],[.0012,.0030,.0040,.0024,.0015,.0010]); x=.040+.058*s; p=P0(ts(sg*x),y0,of+.0010); n=u_(luar(p)); tn=u_(np.gradient(p,axis=0)); b=np.cross(n,tn); a=np.linspace(-1,1,9)
        ekr=np.where(s[:,None]>.90,(s[:,None]-.90)/.10*.0060*(1-np.abs(a))**1.0,0); S=p[:,None]+b[:,None]*(w[:,None]*a)[...,None]-tn[:,None]*ekr[...,None]+n[:,None]*(hh[:,None]*np.sqrt(np.clip(1-a**2,0,1)))[...,None]; m=kisi(S); K.tambah('pelat__emas',m[:3] if (m[1].reshape(S.shape)*n[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
        for si in(1,-1): c_=p[3]+n[3]*hh[3]*.86+b[3]*si*.0024; K.bola('pelat__besi',c_,.0009,(1,1,1),0); f0=p[8:14]+b[8:14]*(si*w[8:14]*.9)[:,None]; K.isi('pelat__emas',[Sj.pita(f0+b[8:14]*(si*.0022*np.sin(np.linspace(0,np.pi,6)))[:,None]+n[8:14]*.0008,b[8:14],.0009,.0020)])
        for i in(9,11,13): a_=np.linspace(-1,1,9); K.pipa('pelat__besi',p[i]+np.outer(a_*w[i]*.72,b[i])+np.outer(hh[i]*np.sqrt(1-(a_*.72)**2)+.0001,n[i])+np.outer(-.0016*(1-a_**2),tn[i]),.00042,ns=4)
        paku(K,'pelat__emas',P0(ts(sg*.0335),y0,of+.0022),luar(P0(ts(sg*.0335),y0)),.0026,.0016)
# ================= selempang: beberapa lilitan, simpul di depan kiri, dua ujung berbunga =================
YS=-.632; rs=tabel(-.72,-.56,2,3,.004); rk=tabel(-.99,-.60,3,2,.004)
def P1(f,t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=f(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
HS=.0245; lip=lambda v,t:.0030+.0050*np.sqrt(np.clip(1-v**2,0,1))+.0016*np.abs(np.sin((v*1.9+.22*np.sin(t*2+1)+.10*np.sin(t*5))*np.pi))
U,V=np.meshgrid(np.linspace(0,2*np.pi,109),np.linspace(-1,1,15),indexing='ij'); S=P1(lambda t,y:rs(t,np.full(np.shape(y),YS)),U,YS+HS*V,lip(V,U)); m=kisi(S); m=m if (m[1]*luar(m[0])).sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('selempang__patka',m[:3]); S2=P1(lambda t,y:rs(t,np.full(np.shape(y),YS)),U,YS+HS*V,.0008); m=kisi(S2); m=m if (m[1]*luar(m[0])).sum()<0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('selempang__patka',m[:3])
tk=W(9); c=P1(rs,tk,YS,.0135); n=u_(luar(c)); x_=np.cross([0,1.,0],n); K.bola('selempang__patka',c+n*.0010,.0150,(1.05,1.15,.72),2)
for s_,le,tg in((1,.300,.000),(-1,.262,-.0)):      # dua ujung yang menjuntai
    w=.043; t1=tk+s_*W(9.5); y0=YS-.004; o0=.0042 if s_>0 else .0085
    def Se(a,v,s_=s_,le=le,t1=t1,o0=o0): kb=np.interp(v,[0,.10,.30,1],[.20,.42,.86,1.]); y=y0-le*v; t=tk+(t1-tk)*np.clip(v/.22,0,1)**.7+a*w*kb/.150; lp=.0026*np.sin(a*np.pi*2.2+s_)*(1.25-v); return P1(rk,t,y,o0+.0030+lp+.0095*np.clip(1-v/.10,0,1))
    K.lembar('selempang__selempang',Se,np.linspace(-1,1,17),np.linspace(0,1,27),0.,.0014,luar,uv=lambda a,v:np.stack([.5+a*.5,v],-1)); a_=np.linspace(-1,1,25)
    for a0 in a_: p=Se(np.array([a0]),np.array([1.]))[0]; e=u_(luar(p)); K.pipa('selempang__benang',np.stack([p+e*.0008+[0,.002,0],p+e*.0012-[0,.008,0],p+e*.0010-[0,.017,0]]),[.0011,.0013,.0006],ns=5)
UB=('__pelat_depan','__pelat_samping','__selempang'); o={n:(m[:4] if n.endswith(UB) else m[:3]) for n,m in K.hasil().items()}; simpan('pelat.npy',o); jumlah(o)
