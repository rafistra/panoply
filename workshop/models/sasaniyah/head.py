# helm membulat empat lempeng bermotif bulu, pita kuningan bersilang, pita dahi dengan alis ganda, cadar rantai -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.10,.22,.34,.46,.58,.70,.80,.90,.97,1.]),np.array([0,.020,.045,.070,.094,.117,.139,.156,.171,.180,.1835]),np.array([1.,1.008,.998,.965,.905,.815,.690,.550,.360,.170,.030]),YR=.030,ZC=.002,AX=.1060,AF=.1250,AB=.1240); print('kepala ke helm mm',M.jarak_kepala())
for q in range(4): K.lembar('kabuto_mangkuk__perak_bulu',M,np.linspace(q*pi/2,(q+1)*pi/2,25),np.linspace(.10,.985,26),0.,.0016,M.luar,uv=lambda U,V:np.stack([U/(2*pi)*4,1-V*1.5],-1))
K.lembar('kabuto_mangkuk__besi',M,np.linspace(0,2*pi,97),np.linspace(0,.13,5),0.,.0014,M.luar); K.lembar('kabuto_dalam__kain_dalam',M,np.linspace(0,2*pi,49),np.linspace(.015,.90,14),-.0048,.0032,M.luar)
# dua pita kuningan bersilang dengan paku bulat besar
def pita_silang(a0,w=.019):
    v=np.r_[np.linspace(.04,.985,36),np.linspace(.985,.04,36)[1:]]; tt=np.r_[np.full(36,a0),np.full(35,a0+pi)]; p=N.gaussian_filter1d(M(tt,v,.0018),1.2,axis=0,mode='nearest'); T_=u_(np.gradient(p,axis=0)); X_=np.array([np.cos(a0),0,-np.sin(a0)]); Nn=u_(np.cross(T_,X_)); Nn*=np.sign((Nn*(p-[0,.05,0])).sum(1))[:,None]; x=np.linspace(-1,1,7); hg=.0014+.0016*(1-x**2); G=np.stack([p+X_*(w*a)+Nn*(h-(w*a)**2*3.) for a,h in zip(x,hg)],1); m=kisi(G); K.tambah('kabuto_pita__kuningan',m[:3] if (m[1].reshape(G.shape)*Nn[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    for a in(-1,1): K.pipa('kabuto_pita__kuningan',p+X_*(w*a)+Nn*(-w*w*3+.0006),.0017,ns=5)
    i=np.r_[np.linspace(6,len(p)//2-5,5),np.linspace(len(p)//2+5,len(p)-7,5)].round().astype(int)
    for a in(-.62,.62): paku(K,'kabuto_pita__kuningan',p[i]+X_*(w*a)+Nn[i]*(.0014-(w*a)**2*3),Nn[i],.0050,.0044)
pita_silang(0.); pita_silang(pi/2)
y1=M.YR+M.H; balok(K,'kabuto_pita__kuningan',y1+np.array([-.004,.001,.005,.007,.0125,.0180,.0200]),np.array([.022,.0215,.0120,.0062,.0092,.0066,.0010]),np.array([.022,.0215,.0120,.0062,.0092,.0066,.0010]),2.,nn=16)
# pita dahi, paku, dan alis ganda
t=np.linspace(0,2*pi,97); K.lembar('kabuto_pita__kuningan',M,t,np.linspace(.0,.165,5),.0018,.0016,M.luar); [K.pipa('kabuto_pita__kuningan',M(t[:-1],0*t[:-1]+s,.0036),.0019,True,ns=6) for s in(.004,.163)]
L_=lambda t_,s_,o:M(t_,0*t_+s_,o); a=(np.arange(30)+.5)/30*2*pi; paku(K,'kabuto_pita__kuningan',L_(a,.132,.0034),u_(L_(a,.132,.004)-L_(a,.132,0)),.0042,.0034)
for sg in(1,-1):
    for o,r in((0.,.0036),(.030,.0024)):
        u=np.linspace(0,1,24); ta=sg*(W(5)+W(50)*u); sa=.022+o+.052*np.sin(pi*np.clip(u*.90+.06,0,1))**.7; K.pipa('kabuto_pita__kuningan',N.gaussian_filter1d(M(ta,sa,.0054),1,axis=0,mode='nearest'),r*np.interp(u,[0,.3,1],[.85,1.1,.6]),ns=7)
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],.2),q['lo'],float(q['h'])); cadar(K,'kabuto_cadar__rantai_halus',M,KZ,.240,mata=(W(44),.050),lis='kabuto_cadar__kuningan',r=.0019,jarak=.0070,pinggang=.012,mekar=.052,jl=.0060,masuk=.0026)
o=K.hasil(); o={n:(m if 'bulu' in n else m[:3]) for n,m in o.items()}; simpan('kepala.npy',o); jumlah(o)
