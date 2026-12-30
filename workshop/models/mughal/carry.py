# talwar terhunus (ruang sendiri, sumbu gagang = y), sarungnya di pinggul kiri, dan perisai dhal (ruang sendiri) -> bawaan.npy, pedang.npy, perisai.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; YS=-.632; luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
# ================= talwar: bilah melengkung bermata satu, gagang dengan cakram di pangkalnya =================
KP=Kaku(); LB,GP,RC=.780,.045,1.45; YB=GP+.012; em='pedang__emas'
def garis(s): s=np.asarray(s,float); a=s/RC; return np.stack([-RC*(1-np.cos(a)),YB+RC*np.sin(a),0*a],-1),np.stack([np.cos(a),np.sin(a),0*a],-1)      # titik tengah dan arah mata bilah
s=np.r_[np.linspace(-.006,.62,24),np.linspace(.62,LB,20)[1:]]; c,nx=garis(s); t=np.clip(s/LB,0,1); w=np.interp(t,[0,.45,.76,1],[.0168,.0156,.0160,.0150]); uj=np.clip((t-.80)/.20,0,1); mata=w-(2*w-.0008)*uj**2.0; pung=-w+0*uj; tb=.0029*(1-.45*t); u=np.linspace(0,1,9)
for s_ in(1,-1):
    X=pung[:,None]+(mata-pung)[:,None]*u; pr=np.interp(u,[0,.12,.30,.42,.70,1],[1,1.02,.74,.80,.55,.03]); S=c[:,None]+nx[:,None]*X[...,None]+np.array([0,0,1.])*(s_*tb[:,None]*pr*np.clip((mata-pung)[:,None]/.010,0.05,1))[...,None]; m=kisi(S); KP.tambah('pedang__baja',m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
S=np.stack([c+nx*pung[:,None]+np.array([0,0,1.])*(z_*tb*np.clip((mata-pung)/.010,.05,1))[:,None] for z_ in(-1,1)],1); m=kisi(S); KP.tambah('pedang__baja',m[:3] if (m[1].reshape(S.shape)*nx[:,None]).sum()<0 else (m[0],-m[1],m[2][:,::-1]))
y=np.linspace(-GP,GP,33); v=y/GP; balok(KP,em,y,.0098+.0040*np.exp(-(v/.42)**2)+.0010*np.abs(v)**3,.0088+.0034*np.exp(-(v/.42)**2)+.0008*np.abs(v)**3,2.1,nn=20)
for y0 in(-.0335,.0335): balok(KP,em,y0+np.array([-.0016,-.0010,.0010,.0016]),np.array([.0106,.0122,.0122,.0106]),np.array([.0094,.0110,.0110,.0094]),2.1,nn=18)
bubut(KP,em,-GP-np.array([-.0040,.0004,.0022,.0034,.0052,.0060,.0062,.0060,.0066,.0095,.0115,.0118]),[.0100,.0150,.0290,.0312,.0316,.0306,.0270,.0140,.0110,.0085,.0040,.0003],36); bubut(KP,em,-GP-np.array([.0115,.0125,.0150,.0170,.0172]),[.0030,.0042,.0040,.0014,.0002],14)
for i in range(16): a=i*2*np.pi/16; paku(KP,em,np.array([[.0250*np.cos(a),-GP-.0062,.0250*np.sin(a)]]),[0,-1.,0],.0024,.0014)
x=np.linspace(-.047,.047,33); a_=np.abs(x)/.047; balok(KP,em,x,.0062+.0040*np.exp(-(x/.012)**2)-.0014*np.sin(np.pi*a_)+.0050*np.clip((a_-.74)/.12,0,1)*np.sqrt(np.clip(1-np.clip((a_-.86)/.14,0,1)**2,.02,1)),.0066+.0032*np.exp(-(x/.014)**2)-.0010*np.sin(np.pi*a_)+.0040*np.clip((a_-.74)/.12,0,1)*np.sqrt(np.clip(1-np.clip((a_-.86)/.14,0,1)**2,.02,1)),2.1,nn=16,ke=lambda Q:np.stack([Q[...,1],GP+.0040-Q[...,0],Q[...,2]],-1))      # palang pendek berujung bulat
for s_ in(1,-1): t=np.linspace(0,1,14); pp=np.stack([np.interp(t,[0,.35,.7,1],[.0085,.0100,.0068,.0008]),YB-.004+.040*t],1); P_=np.concatenate([pp,(pp*[-1,1])[::-1]]); keping(KP,em,P_,.0012,.0052,lambda Q,s_=s_:np.stack([Q[:,0],Q[:,1],s_*Q[:,2]],1))      # lidah yang menjepit pangkal bilah
G=KP.hasil(); al=np.concatenate([m[0] for m in G.values()]); print('talwar cm',round((garis(LB)[0][1]-al[:,1].min())*100,1),'bilah',LB*100)
simpan('pedang.npy',{n:m[:3] for n,m in G.items()})
# ================= sarung: beludru merah, kerah dan ujung emas, dua gelang gantungan =================
KS=Kaku(); s=np.linspace(.004,LB+.014,44); c,nx=garis(s)
def badan(nm,s0,s1,n,tw,tt,pang=2.4,nn=20,ujung=False):
    s=np.linspace(s0,s1,n); c,nx=garis(s); f=np.clip((LB+.018-s)/.060,0,1); w=(np.interp(s,[0,LB*.8,LB],[.0205,.0190,.0175])+tw)*np.sqrt(np.clip(1-(1-f)**2.2*.93,.05,1)); tz=(.0088-.0022*np.clip(s/LB,0,1)+tt)*np.sqrt(np.clip(1-(1-f)**2.2*.75,.05,1)); a=np.linspace(0,2*np.pi,nn+1)[:-1]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=c[:,None]+nx[:,None]*(w[:,None]*sq(np.cos(a)))[...,None]+np.array([0,0,1.])*(tz[:,None]*sq(np.sin(a)))[...,None]; S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); KS.tambah(nm,mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
badan('sarung__beludru',.002,LB+.014,46,0,0); badan('sarung__emas',.0,.050,8,.0012,.0012); badan('sarung__emas',.047,.052,4,.0024,.0024); badan('sarung__emas',LB-.115,LB+.0155,18,.0012,.0012); badan('sarung__emas',LB-.118,LB-.113,4,.0024,.0024)
SG=(.090,.300)
badan('sarung__lubang',-.0006,.0004,3,-.0040,-.0034)
for s0 in SG:
    badan('sarung__emas',s0-.0085,s0+.0085,5,.0014,.0014); [badan('sarung__emas',s0+d-.0012,s0+d+.0012,3,.0026,.0026) for d in(-.0075,.0075)]; c0,n0=garis(s0); w=np.linspace(0,2*np.pi,15)[:-1]; o0=c0-n0*(.0205+.0060); T_=np.array([-n0[1],n0[0],0]); KS.pipa('sarung__emas',o0+np.outer(np.cos(w)*.0062,n0)+np.outer(np.sin(w)*.0062,T_),.0015,True,ns=6)
c1,n1=garis(LB+.0165); KS.bola('sarung__emas',c1,.0050,(1,1,1),1); G=KS.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.007) for m in G.values()])
B_=muat('kain.npy')|muat('pelat.npy'); X=np.concatenate([titik_permukaan(m[0],m[2],.007) for n,m in B_.items() if n.startswith(('jama','baju','pelat','selempang','celana'))]); ln=(X[:,0]>.215)&(X[:,1]>-.86)&(X[:,1]<-.2); kt=cKDTree(X[(X[:,0]>0)&~ln]); best=None
v2=np.concatenate([MANEKIN['tangan'][0]]+[m[0] for n,m in muat('lengan.npy').items() if n.endswith('#ki')]+[B_['lenganr__rantai'][0]]); v2=v2[v2[:,0]>.15]; f1=u_(P['hand']-P['elbow']); pr=(v2-P['elbow'])@f1; Rs,Rk_=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u0=v2-P['elbow']; u0=(u0@Rk_.T*bw+u0*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder']; ka=cKDTree(u0)
for yaw in(-16,-10,-4,2,8):
    for pit in(38,46,54,62):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([-up,dr,np.cross(-up,dr)],1)
        for zz in(0.,.03,.06):
            for x in np.arange(.150,.330,.004):
                T_=np.array([x,YS-.055,zz])-R@garis(SG[0])[0]; Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0035: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.010-dl)*25+max(0,yF+.10-low)*5+abs(pit-50)*.0006+abs(zz-.03)*.1+abs(yaw)*.0004
            if best is None or n_<best[0]: best=(n_,yaw,pit,zz,x,R,T_,dl,low)
_,yaw,pit,zz,x,Rt,Tt,dl,low=best; print('sarung yaw',yaw,'miring',pit,'z',zz,'x',round(x,3),'jarak lengan mm',round(dl*1000,1),'ujung y',round(low,3))
for n,m in G.items(): K.tambah(n,putar(m,Rt,Tt))
F=np.minimum(q['bz'],.2); rs=tabel_(F,lo,h,CZ,-.72,-.56,2,3,.004)
def Sb(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); y=YS+.0245*v; r=rs(t,np.full(np.shape(y),YS))+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
for s0 in SG:      # dua tali gantungan dari selempang ke gelang sarung
    c0,n0=garis(s0); p1=Rt@(c0-n0*(.0205+.0122))+Tt; t_=np.arctan2(p1[0],p1[2]-CZ); p0,pb,p00=Sb(t_,.55,.0098),Sb(t_,-.2,.0108),Sb(t_,-1.15,.0088); mid=(p00+p1)/2+u_(luar(p1))*.0040; c=Cs(range(5),np.array([p0,pb,p00,mid,p1]))(np.linspace(0,4,20));
    for _ in range(30): f_=sampel(F,lo,h,c); kr=np.maximum(.0042-f_,0)*(np.arange(20)>8); c=c+u_(luar(c))*(N.gaussian_filter1d(kr,1.2)*.9)[:,None]      # tali ditahan di luar rantai
    print('  tali ke rantai mm',round(float(sampel(F,lo,h,c)[9:].min())*1000,1)); lb=np.repeat(np.array([[np.cos(t_),0,-np.sin(t_)]]),20,0); K.isi('sarung__tali_kulit',[Sj.pita(c,lb,.0022,.0058)]); paku(K,'sarung__emas',Sb(t_,.40,.0112),luar(Sb(t_,.4)),.0048,.0024)
json.dump(dict(R=Rt.tolist(),T=Tt.tolist()),open(SINI+'placement.json','w')); o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ================= perisai dhal: kulit berpernis, cembung, garis tengah 52 cm; titik nol di puncak muka depan, Y sepanjang pegangan, Z keluar =================
KH=Kaku(); RP=.260; rr=np.r_[0,.0005,np.linspace(.02,.232,14),.240,.246,.252,.257,RP]; zf=lambda r:np.where(np.asarray(r)<.236,-.074*(np.asarray(r)/.236)**2.1,-.074-.0024*np.sin(np.clip((np.asarray(r)-.236)/.024,0,1)*np.pi*.5)+.0060*np.clip((np.asarray(r)-.242)/.018,0,1)**1.5); TK=.0048; a=np.linspace(0,2*np.pi,97)
arah=lambda m,s_:m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1])
U,V_=np.meshgrid(rr,a,indexing='ij'); X_,Y_=U*np.sin(V_),U*np.cos(V_); uv=np.stack([.5+X_/(2*RP),.5-Y_/(2*RP)],-1).reshape(-1,2); KH.tambah('perisai__muka',arah(kisi(np.stack([X_,Y_,zf(U)],-1)),1)+(uv,)); KH.tambah('perisai__kulit_dalam',arah(kisi(np.stack([X_,Y_,zf(U)-TK],-1)),-1))
KH.pipa('perisai__kulit_dalam',np.stack([(RP-.0004)*np.sin(a[:-1]),(RP-.0004)*np.cos(a[:-1]),0*a[:-1]+float(zf(RP))-TK/2],1),.0034,True,ns=8); KH.pipa('perisai__emas',np.stack([.2360*np.sin(a[:-1]),.2360*np.cos(a[:-1]),0*a[:-1]+float(zf(.2360))+.0004],1),.0015,True,ns=6)
def tonjolan(x,y,rb,tg,k=8):      # tonjolan emas: kelopak mendatar dan kubah di tengah
    r=np.hypot(x,y); n=np.array([0,0,1.]) if r<1e-6 else u_(np.array([-(float(zf(r+.002))-float(zf(max(r-.002,0))))/.004*x/r,-(float(zf(r+.002))-float(zf(max(r-.002,0))))/.004*y/r,1.])); e=u_(np.cross([0,1.,0],n)); R=np.stack([e,np.cross(n,e),n],1); T=np.array([x,y,float(zf(r))]); t=np.linspace(0,2*np.pi,6*k+1)[:-1]; rk=rb*(1-.16*np.abs(np.cos(k/2*t))**2); keping(KH,'perisai__emas',np.stack([rk*np.cos(t),rk*np.sin(t)],1),-.0016,.0016,lambda Q:Q@R.T+T,.0010)
    bubut(KH,'perisai__emas',[.0012,.0026,.0030,tg*.55,tg*.86,tg*.98,tg],[rb*.64,rb*.62,rb*.56,rb*.44,rb*.24,rb*.08,.0002],24,R@np.array([[1,0,0],[0,0,-1],[0,1.,0]]),T); paku(KH,'perisai__emas',np.array([[rb*.76*np.cos(q_),rb*.76*np.sin(q_),.0015] for q_ in np.arange(k)*2*np.pi/k+np.pi/k])@R.T+T,n,.0018,.0012)
    KH.pipa('perisai__besi',np.array([[x,y,float(zf(r))-TK-.0030],[x,y,float(zf(r))-TK+.0010]]),.0050,ns=10)
[tonjolan(sx*.066,sy*.066,.0270,.0150) for sx in(1,-1) for sy in(1,-1)]; tonjolan(0,0,.0330,.0170,12)
# di belakang: bantalan tangan dan dua tali pegangan yang digenggam jadi satu
pj=np.linspace(-1,1,13); A_,B2=np.meshgrid(pj,pj,indexing='ij'); X_,Y_=A_*.050,B2*.060; z0=zf(np.hypot(X_,Y_))-TK; th=.0095*(np.clip(1-np.abs(A_)**6,0,1)*np.clip(1-np.abs(B2)**6,0,1))**.5*(.86+.14*np.abs(np.sin(A_*2.5*np.pi)*np.sin(B2*2.5*np.pi))); KH.tambah('perisai__lapis',arah(kisi(np.stack([X_,Y_,z0+.0006-th-.0006],-1)),-1)+(np.stack([A_*.5+.5,B2*.5+.5],-1).reshape(-1,2),))
HG=-.056; t=np.linspace(0,1,29)
for sx in(1,-1):
    b=np.clip(np.sin(np.pi*t)*1.9,0,1); b=b*b*(3-2*b); y=.066*np.cos(np.pi*t); zr=float(zf(np.hypot(.066,.066)))-TK-.004; p=np.stack([sx*(.066*(1-b)+.0052*b),y,zr*(1-b)+HG*b],1); KH.pipa('perisai__tali_pegangan',p,.0060,ns=9)
    for sy in(1,-1): w=np.linspace(0,2*np.pi,15)[:-1]; KH.pipa('perisai__besi',np.stack([sx*.066+0*w,sy*.066+.0085*np.cos(w),zr-.0030+.0085*np.sin(w)],1),.0020,True,ns=6)
json.dump(dict(r=rr.tolist(),z=(zf(rr)-TK).tolist(),HG=HG,RP=RP),open(SINI+'shield.json','w')); UB=('__muka','__lapis'); o={n:(m[:4] if n.endswith(UB) else m[:3]) for n,m in KH.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
