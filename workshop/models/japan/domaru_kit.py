# Alat untuk keluarga do-maru (domaru, haramaki, haraate, mogami): lengan kain berpelat, pelat tulang kering, tali, daun bahu, simpul. Dijalankan dengan exec sesudah toolkit.py, helmet.py, clothing.py
def kain_dasar(tanpa_rantai=True,tangan=False,**ganti):      # (pakaian, lengan berpelat); rantainya menjadi kain, dan pelat punggung tangan dibuang
    d={n:tuple(m[:3]) for n,m in (dasar('kain')|dasar('kote')).items()}; siap_kain(d); ko=saring(d,'kote')|{n:tuple(m[:3]) for n,m in dasar('bahu').items()}; w=P['hand']; f=u_(P['hand']-P['elbow'])
    def potong_tangan(m): c=np.asarray(m[0])[np.asarray(m[2])].mean(1); c=np.abs(c)*[1,0,0]+c*[0,1,1]; return potong(m,(c-w)@f<-.004)
    if not tangan: ko={n:potong_tangan(m) for n,m in ko.items() if n!='kote__kulit_nila'}
    if tanpa_rantai: ko=ambil(ko,rantai='kain_kesemek',kulit_nila='kain_kesemek')
    return {n:m for n,m in d.items() if not n.startswith('kote')},ambil({n:m for n,m in ko.items() if len(m[2])},**ganti)
class Kaki:      # permukaan satu kaki: K(t,y,o), t = sudut dari depan, ke arah luar positif
    def __init__(s,Q,sg,y0=-1.57,y1=-1.02,ny=56,nt=60):
        q=Q[(Q[:,0]*sg>0)&(Q[:,1]>y0-.02)&(Q[:,1]<y1+.02)]*[sg,1,1]; s.sg=sg; yg=np.linspace(y0,y1,ny); c=[]; 
        for y in yg: p=q[np.abs(q[:,1]-y)<.012]; c.append([(p[:,0].min()+p[:,0].max())/2,(p[:,2].min()+p[:,2].max())/2])
        c=np.array(c); c=np.stack([g1(c[:,i],4.) for i in(0,1)],1); s.c=lambda y:np.stack([np.interp(y,yg,c[:,i]) for i in(0,1)],-1); tg=np.linspace(-np.pi,np.pi,nt+1)[:-1]; d=q[:,[0,2]]-s.c(q[:,1]); th=np.arctan2(d[:,0],d[:,1]); r=np.hypot(*d.T); R=np.zeros((ny,nt))
        for i,y in enumerate(yg):
            k=np.abs(q[:,1]-y)<.012
            for j,x in enumerate(tg): e=k&(np.abs((th-x+np.pi)%(2*np.pi)-np.pi)<.16); R[i,j]=r[e].max() if e.any() else 0
        R=np.where(R>0,R,R.max(1,keepdims=True)*.9); R=np.maximum(R,N.gaussian_filter(R,(1.5,1.5),mode=('nearest','wrap'))); s.f=tabel(yg,np.r_[tg,np.pi],np.c_[R,R[:,:1]])
    def __call__(s,t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=s.f(y,(t+np.pi)%(2*np.pi)-np.pi)+o; c=s.c(y); return np.stack([s.sg*(c[...,0]+r*np.sin(t)),y,c[...,1]+r*np.cos(t)],-1)
    def luar(s,Q): c=s.c(Q[...,1]); return np.stack([Q[...,0]-s.sg*c[...,0],0*Q[...,0],Q[...,2]-c[...,1]],-1)
def tulang_kering(k,nm,KK,lak='lak',tepi='tepi_lak',tali='tali_nila',lutut=True,y0=-1.252,y1=-1.520,ikat=(-1.30,-1.455)):
    """pelat tulang kering tiga bilah berengsel, dengan pelindung lutut tinggi (o-tateage) kalau lutut=True. KK = Kaki"""
    for mid,hw in((0,35),(70,31),(-70,31)):
        S=lambda a,v,mid=mid,hw=hw:KK(W(mid+np.asarray(a,float)*hw),y0+(y1-y0)*np.asarray(v,float)-(.014*np.cos(np.asarray(a)*1.5) if mid==0 else 0*np.asarray(a))*(np.asarray(v,float)-.5)*2*0,.0036+.0016*(1-np.asarray(a,float)**2)); us=np.linspace(-1,1,13); vs=np.linspace(0,1,11); k.lembar(nm+'__'+lak,S,us,vs,0.,.0022,KK.luar); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0011,KK.luar); k.pipa(nm+'__'+tepi,q,.0020,True,ns=5)
    for a in(36.5,-36.5):
        for y in np.linspace(y0-.03,y1+.03,4): q=KK(W(a),y,.0072); k.pipa(nm+'__besi_gelap',np.array([q+[0,.009,0],q-[0,.009,0]]),.0024,ns=6)
    for y in ikat: a=np.linspace(W(100),W(260),21); q=KK(a,y,.0050); k.pipa(nm+'__'+tali,q,.0034,ns=6); simpul(k,nm+'__'+tali,KK(W(180),y,.0078),KK.luar(KK(W(180),np.array([y]))) [0],[0,1,0],.022,.0026,.9,6)
    if lutut:
        S=lambda a,v:KK(W(66)*np.asarray(a,float),y0+.006+(.148-.050*np.abs(a)**2.2)*np.asarray(v,float),.0075+.026*np.clip(np.asarray(v,float),0,1)**1.7); us=np.linspace(-1,1,25); vs=np.linspace(0,1,11); k.lembar(nm+'__'+lak,S,us,vs,0.,.0022,KK.luar); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0011,KK.luar); k.pipa(nm+'__'+tepi,q,.0024,True,ns=6)
def daun(k,nm,c,n,w,h,muka_,tepi,hias=None,atas=(0,1,0)):      # gyoyo: pelat berbentuk daun yang menggantung di ujung tali bahu
    n=u_(np.array(n,float)); y=np.array(atas,float); y=u_(y-n*(y@n)); x=np.cross(y,n); lw=lambda v:np.interp(v,[0,.12,.35,.62,.85,1],[.55,.80,1.,.86,.52,.06]); S=lambda a,v:np.asarray(c)+x*(np.asarray(a,float)*w*lw(np.asarray(v,float)))[...,None]+y*(h*(.5-np.asarray(v,float))+0*np.asarray(a,float))[...,None]+n*(.006*(1-np.asarray(a,float)**2)+0*np.asarray(v,float))[...,None]
    rl=lambda Q:n+0*Q; us=np.linspace(-1,1,11); vs=np.linspace(0,1,15); k.lembar(nm+'__'+muka_,S,us,vs,0.,.0026,rl,uv=lambda U,V:np.stack([.5+U*.3,1-V*.9],-1)); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0013,rl); k.pipa(nm+'__'+tepi,q,.0019,True,ns=6)
    if hias: p=S(np.array(0.),np.array(.38))+n*.003; k.bola(nm+'__'+hias,p,.0085,(1,1,.35),2); [k.bola(nm+'__'+hias,p+x*np.cos(t)*.0085+y*np.sin(t)*.0085,.0042,(1,1,.45),1) for t in np.arange(8)*np.pi/4]
def rumbai(k,nm,p,d,L=.045,r=.0075): d=u_(np.array(d,float)); s=np.linspace(0,1,7); k.bola(nm,p,r*.95,(1,1,1),1); k.pipa(nm,np.asarray(p)+np.outer(s*L,d),r*np.interp(s,[0,.12,.25,.9,1],[.8,.62,1.,1.35,1.2]),ns=10)
def agemaki(k,nm,c,n,s=.046,r=.0042):      # simpul silang di punggung: dua lingkar samping, satu lingkar atas, dua ekor berumbai
    n=u_(np.array(n,float)); y=np.array([0,1.,0]); y=u_(y-n*(y@n)); x=np.cross(y,n); t=np.linspace(0,2*np.pi,25); c=np.asarray(c,float)
    for d,l,w in((x,s,.42),(-x,s,.42),(y,s*.62,.45)): e=np.cross(n,d); k.pipa(nm,c+np.outer((1-np.cos(t))/2*l,d)+np.outer(np.sin(t)*l*w*np.sin(t/2),e)+np.outer(r+.0015*np.sin(t),n),r,ns=6)
    for i,(a,b) in enumerate(((x,y),(-x,y),(y,x),(y,-x))): q=np.linspace(-1,1,7); k.pipa(nm,c+np.outer(q*s*.24,a)+b*s*.11+np.outer(r*1.9+r*.7*np.cos(q*np.pi+i*np.pi),n),r,ns=6)
    for sg in(1,-1): z=np.linspace(0,1,9); q=c+np.outer(sg*(.004+.012*z),x)-np.outer(.008+z*.085,y)+np.outer(r+0*z,n); k.pipa(nm,q,r*.95,ns=6); rumbai(k,nm,q[-1],-y+x*sg*.06,.050,.0085)
def tali_sode(JS,KTb,S,a=(-.45,.45),tali='tali_merah'):      # tali dari tepi atas pelindung bahu ke tali bahu, dibuat untuk sisi kiri lalu dicerminkan. KTb = TaliBahu
    k=Kaku()
    for i,x in enumerate(a): p=S(np.array(x),np.array(.02))+[0,.003,0]; u=np.linspace(KTb.p0,KTb.p1,80); q=KTb(u,1.); j=np.abs(q[:,2]-p[2]*.75).argmin(); e=KTb(u[j],.6)+KTb.luar(KTb(u[j],.6)[None])[0]*.05; m=(p+e)/2+[0,.010,0]; k.pipa('talisode__'+tali,Cs([0,1,2],np.array([e,m,p]))(np.linspace(0,2,13)),.0030,ns=6); k.bola('talisode__'+tali,e,.0050,(1,1,1),1); k.bola('talisode__'+tali,p,.0050,(1,1,1),1)
    duakali(JS,k)
def bobot_talisode(JL,BB,x0=.125,x1=.205):
    for n,m in JL.items():
        if n.startswith('talisode'): x=np.asarray(m[0])[:,0]; w=ss((np.abs(x)-x0)/(x1-x0)); B_=np.zeros((len(x),nb)); B_[:,0]=1-w; B_[x>0,ix['lengan_ki']]=w[x>0]; B_[x<0,ix['lengan_ka']]=w[x<0]; BB[n]=B_
def kulit_bingkai(k,nm,S,us,vs,muka_='kulit_motif',tepi='emas',off=.0022,teb=.0036,rt=.0019,uv=lambda U,V:np.stack([U*2,V*.35],-1),ruj=None): ruj=ruj or rd; k.lembar(nm+'__'+muka_,S,us,vs,off,teb,ruj,uv=uv); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,off+teb*.6,ruj); k.pipa(nm+'__'+tepi,q,rt,True,ns=6)
def pelat_ketiak(k,nm,T,muka_,tepi,t0=(62,104),y=(-.352,-.402)):      # waki-ita kiri dan kanan
    for sg in(1,-1): S=lambda a,v,sg=sg:T(W(sg*((t0[0]+t0[1])/2+np.asarray(a,float)*(t0[1]-t0[0])/2)),y[0]-.012*np.abs(a)**2*0+(y[1]-y[0])*np.asarray(v,float)+.016*np.abs(a)**2*(1-np.asarray(v,float)),.0062); kulit_bingkai(k,nm,S,np.linspace(-1,1,15),np.linspace(0,1,5),muka_,tepi,0.,.0026)
def proyeksi(H,Q,o=0.):      # titik Q ditarik dari pusat helm ke permukaan mangkuk H
    d=np.asarray(Q,float)-H.C; lo,hi=np.full(d.shape[:-1],.2),np.full(d.shape[:-1],3.); az=np.where(d[...,2]>0,H.azf,H.azb)
    for _ in range(40): s=(lo+hi)/2; f=np.hypot(s*d[...,0]/H.ax,s*d[...,2]/az)-H.r(np.clip(s*d[...,1]/H.ay,0,1)); f=np.where(s*d[...,1]>H.ay,1.,f); lo,hi=np.where(f<0,s,lo),np.where(f<0,hi,s)
    q=H.C+d*((lo+hi)/2)[...,None]; return q+u_(q-H.C)*o
