# pelat baja pada baju rantai menurut Met 36.25.362: dua kolom empat bilah di depan, satu kolom di tiap sisi, tiga kolom di punggung; enam gesper; sabuk pedang -> pelat.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; F=np.minimum(q['bz'],.2); FZ=np.minimum(q['zr'],.2); luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
r1=tabel_(F,lo,h,CZ,-.80,-.30,5,4); r2=tabel_(FZ,lo,h,CZ,-.42,-.160,3,3); rp=lambda t,y:(lambda w:r1(t,y)*(1-w)+r2(t,y)*w)(ss((np.asarray(y)+.385)/.05))
def P0(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rp(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
def sudut(x,y,blk=False):      # sudut titik yang berjarak mendatar x dari garis tengah depan (atau punggung)
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float)); t=np.arcsin(np.clip(x/.15,-.9,.9))
    for _ in range(12): t=.5*t+.5*np.arcsin(np.clip(x/rp(np.pi-t if blk else t,y),-.95,.95))
    return np.pi-t if blk else t
tt=np.linspace(0,np.pi,400); c=P0(tt,-.50); Ls=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; ts=lambda s:np.interp(np.abs(s),Ls,tt)*np.sign(s); print('setengah lingkar dada',Ls[-1].round(3))
OF,TB,LP=.0012,.0014,.0060; UB=.24; NP={}
def bilah(kol,Sx,y0,y1,rx=lambda a,b:a,nu=9):      # satu bilah: Sx(a,y) -> sudut; tepi atasnya menindih bilah di atasnya
    ya,yb=y0+LP,y1; r_=.0035
    def S(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=ya+(yb-ya)*b; a2=a*(1-.045*np.abs(2*b-1)**8); return P0(Sx(a2,y),y)
    of=lambda b:OF+.0022*np.clip(1-b*1.0,0,1)
    def uv(a,b): y=ya+(yb-ya)*b; t=Sx(a,y); return np.stack([t*.155/UB,y/UB],-1)
    K.lembar('pelat__pelat',S,np.linspace(-1,1,nu),np.linspace(0,1,6),of,TB,luar,uv=uv); NP[kol]=NP.get(kol,0)+1
    for a in((-.86,.86) if nu<9 else (-.92,-.46,0,.46,.92)):      # paku kecil di dekat tepi bawah
        p=S(np.array([a]),np.array([.86])); K_n=u_(luar(p)); paku(K,'pelat__perak',p+K_n*(float(of(.86))+TB),K_n,.0019,.0010)
Y0,Y1=-.362,-.632; e=np.linspace(Y0,Y1,5)
for sg in(1,-1):
    for i in range(4): w=lambda y:.0022+(.128-.006*np.sin(np.pi*np.clip((y-Y1)/(Y0-Y1),0,1))); bilah('depan',lambda a,y,sg=sg,w=w:sudut(sg*(.0022+(a*.5+.5)*(w(y)-.0022)),y),e[i],e[i+1],nu=13)
    es=np.linspace(-.440,-.700,5)
    for i in range(4): bilah('samping',lambda a,y,sg=sg:ts(sg*(.262+.025*a)),es[i],es[i+1],nu=5)
yb=lambda n,a,b:np.linspace(a,b,n+1); lt=lambda y:np.interp(y,[-.745,-.68,-.58,-.45,-.18],[.036,.030,.0255,.032,.0475]); ls=lambda y:np.interp(y,[-.745,-.68,-.58,-.45,-.21],[.028,.026,.0245,.028,.0325]); cs_=lambda y:lt(y)+ls(y)+.022
b=yb(15,-.180,-.745)
for i in range(15): bilah('punggung tengah',lambda a,y:sudut(a*lt(y),y,True),b[i],b[i+1],nu=7)
for sg in(1,-1):
    for i in range(1,15): bilah('punggung sisi',lambda a,y,sg=sg:sudut(sg*(cs_(y)+a*ls(y)),y,True),b[i],b[i+1],nu=7)
print('bilah',NP,'jumlah',sum(NP.values()))
# ================= enam gesper: dua di rantai dada, empat di atas bilah =================
def gesper(y0,o0):
    K.lembar('pelat__tali_kulit',lambda x,v:P0(sudut(x,y0),y0+v*.0070),np.linspace(-.046,.052,15),np.linspace(-1,1,3),o0,.0022,luar); of=o0+.0024
    p=np.array([P0(sudut(x,y0),y0+v,of+.0012) for x,v in((-.016,-.0105),(-.016,.0105),(.010,.0105),(.010,-.0105))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],4)[:-1] for i in range(4)]); K.pipa('pelat__besi',p,.0015,True,ns=6); K.pipa('pelat__besi',np.array([P0(sudut(x,y0),y0,o) for x,o in((-.016,of+.0014),(0.,of+.0024),(.0115,of+.0026))]),.0011,ns=5)
    for x in(-.038,.036,.045): c=P0(sudut(x,y0),y0,of-.0002); paku(K,'pelat__tembaga',c[None],luar(c),.0026,.0014)
for y0 in(-.225,-.300): gesper(y0,.0010)
for i in range(4): gesper((e[i]+e[i+1])/2-.003,OF+.0022+TB)
# ================= sabuk pedang sempit dengan keping baja =================
YS=-.672; rs=tabel_(F,lo,h,CZ,-.76,-.58,3,3)
F2=np.minimum(F,.2)
def B(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r=np.maximum(rs(t,np.full(t.shape,YS)),0)+o; return np.stack([r*np.sin(t),YS+.0125*v,CZ+r*np.cos(t)],-1)
TBL=np.linspace(0,2*np.pi,73); NAIK=lambda t:.0052*(np.abs(np.mod(t+np.pi,2*np.pi)-np.pi)>1.15)+.0040*(np.abs(np.mod(t+np.pi,2*np.pi)-np.pi)<=1.15)*0
hs=N.gaussian_filter1d(NAIK(TBL[:-1]),2,mode='wrap'); naik=lambda t:np.interp(np.mod(t,2*np.pi),TBL,np.r_[hs,hs[:1]])
K.lembar('sabuk__kulit_hitam',lambda t,v:B(t,v)+u_(luar(B(t,v)))*naik(t)[...,None],TBL,np.linspace(-1,1,5),.0010,.0026,luar)
for t in np.radians([22,40,58,-22,-40,-58,80,100,120,-80,-100,-120,145,-145,170]):
    n=u_(luar(B(t,0.))); x_=np.cross([0,1.,0],n); ke=lambda Q,t=t,n=n,x_=x_:B(t,0.,.0038+float(naik(np.array(t))))+Q[:,:1]*x_+Q[:,1:2]*[0,1.,0]+Q[:,2:]*n; keping(K,'sabuk__baja',bulatkan(.017,.019,.006),-.0002,.0014,ke); paku(K,'sabuk__baja',ke(np.array([[0,0,.0012]])),n,.0030,.0018)
a=np.linspace(-.115,.105,2); p=np.array([B(t,v,.0062) for t,v in((-.115,-1.25),(-.115,1.25),(.105,1.25),(.105,-1.25))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],5)[:-1] for i in range(4)]); K.pipa('sabuk__baja',p,.0021,True,ns=7); K.pipa('sabuk__baja',np.array([B(t,0.,o) for t,o in((-.115,.0064),(.0,.0072),(.115,.0076))]),.0015,ns=6)
o={n:(m[:4] if n.endswith('__pelat') else m[:3]) for n,m in K.hasil().items()}; simpan('pelat.npy',o); jumlah(o)
