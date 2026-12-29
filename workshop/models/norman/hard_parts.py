# bagian kaku ksatria Norman -> kaku.npy, placement.json.   python3 hard_parts.py
from helpers import *; import blade as bilah,placement as letak
D={}; [D.update(muat_lapis(f'kain_{x}.npy')) for x in'abcd']; k=Kaku(); T0=time.time(); tik=lambda s:print('--',s,round(time.time()-T0),flush=True)
tk=max(os.path.getmtime(f'kain_{x}.npy') for x in'abcd')
def benda_(nm,L,h,lo,hi,paksa=False):
    f=f'/tmp/norman_B_{nm}.npz'
    if not paksa and os.path.exists(f) and os.path.getmtime(f)>tk: q=np.load(f); B=Benda.__new__(Benda); B.g=Grid(q['lo'],q['hi'],h); B.d=q['d']; return B
    with antre(): B=Benda(L() if callable(L) else L,h,lo,hi)
    np.savez(f,d=B.d,lo=np.array(lo),hi=np.array(hi)); return B
def tanpa_lengan(n): m=D[n]; b_=bobot_untuk(n,m,'lengan')[:,0]; return potong(m,(b_[m[2]].min(1)>.80)&(m[0][m[2]].mean(1)[:,1]<-.30))
B=benda_('badan',lambda:[tanpa_lengan('baju__rantai'),tanpa_lengan('baju__pita'),D['tunik__wol'],D['hose__wolhose']],.004,(-.40,-1.30,-.38),(.40,-.30,.36)); tik('B')
Bk=benda_('kepala',lambda:[D['tudung__rantai'],D['coif__linen'],D['ventail__rantai'],D['ventail__pita'],D['baju__rantai'],MANEKIN['manekin']],.003,(-.21,-.46,-.24),(.21,.20,.24)); tik('Bk')
def uvtab(L,sv=.5,pusat=0.):   # uv untuk batang: u keliling (dicerminkan supaya tanpa sambungan), v memanjang y
    o=[]
    for m in L: a=np.abs(np.arctan2(m[0][:,0]-pusat,m[0][:,2]))/np.pi; o.append((m[0],m[1],m[2],np.stack([a*.5,m[0][:,1]/sv],1)))
    return o
# ================= lilitan kaki (winingas) =================
mk=np.load('/tmp/norman_kaki.npy',mmap_mode='r'); g=Grid((-.47,yF-.04,-.40),(.47,.16,.40),.004); PI2=2*np.pi
AN,KN=np.array(J['ankle']),np.array(J['knee']); sumbuk=lambda y:(AN+(KN-AN)*((np.asarray(y)-yA)/(yK-yA))[...,None])*[1,0,1]+[0,0,-.004]
ph=np.linspace(0,PI2,73); ys=np.arange(yA+.01,yK+.01,.004); rr=np.arange(.115,.020,-.0006); wl,pt=.066,.043; y0,y1=yA+.066,yK-.062; NP=(y1-y0)/pt+1.; U1=NP*PI2
for sg in(1,-1):
    ax=sumbuk(ys)*[sg,1,1]; PH,YS=np.meshgrid(ph,ys,indexing='ij'); dr=np.stack([np.sin(PH)*sg,0*PH,np.cos(PH)],-1); P_=ax[None]*[1,0,1]+np.stack([0*YS,YS,0*YS],-1); q=P_[None]+rr[:,None,None,None]*dr[None]; f=ambil(mk,g,q.reshape(-1,3)).reshape(q.shape[:-1])<0; R=rr[np.argmax(f,0)]; R=N.maximum_filter(R,3,mode='nearest'); R=np.maximum(N.gaussian_filter1d(N.gaussian_filter1d(R[:-1],1.6,axis=0,mode='wrap'),1.2,axis=1),R[:-1]-.0004); R=np.r_[R,R[:1]]
    yc=lambda U:y0+pt*np.clip(U/PI2-.75,0,NP-1.)      # setengah putaran awal dan akhir mendatar
    def S(U,V,sg=sg,R=R):
        y=yc(U)+V*wl/2; r=N.map_coordinates(R,[(U%PI2)/(PI2/72),np.clip((y-ys[0])/.004,0,len(ys)-1)],order=1,mode='nearest'); naik=np.clip((U/PI2-.55)/.2,0,1); r=r+.0009+.0030*ss((yA+.080-y)/.014)+.0019*ss((U/PI2-.68)/.05)*ss((1.05-U/PI2)/.1)+(.0026*ss((-.02-V)/.35))*naik+.0005*np.sin(U*3+V*2)+.0014*ss((U/PI2-(NP-.25))/.12)
        a=sumbuk(y)*[sg,1,1]; return np.stack([a[...,0]+r*np.sin(U)*sg,y,a[...,2]+r*np.cos(U)],-1)
    c_=sumbuk(np.array(-1.35))*[sg,0,1]; ak=(np.ceil(NP+.65-.25)+.22)*PI2; us=np.linspace(-np.pi/2,ak,int((ak/PI2+.25)*34)); k.lembar('winingas__lilit',S,us,np.linspace(-1,1,7),0.,.0015,lambda q,c_=c_:(q-c_)*[1,0,1],uv=lambda U,V:np.stack([U*.055/.060,(V+1)/2],-1))
    # kait perunggu kecil di ujung lilitan, sisi luar betis
    u0=us[-1]; s1=lambda u:S(np.array([u]),np.array([0.]))[0]; c=s1(u0-.05); t=u_(s1(u0)-s1(u0-.12)); n=u_((c-sumbuk(c[1])*[sg,1,1])*[1,0,1]); up=np.cross(n,t); up*=np.sign(up[1]); Rt=np.stack([t,up,n],1); 
    k.isi('winingas__perunggu',pindah(loft(np.array([-.026,-.024,.024,.026]),0,[.003,.0045,.0045,.003],[.0008,.0013,.0013,.0008],16,3),Rt,c+n*.0032)); k.isi('winingas__perunggu',pindah(putar_bubut([.0002,.003,.0055,.0062,.0055],[.0030,.0028,.0016,.0004,-.0006],20),np.stack([t,n,-up],1),c+n*.0040))
    for s_ in(-1,1): q_=np.array([c+up*s_*.024+n*.0034,c+up*s_*.029+n*.0030,c+up*s_*.031+n*.0012,c+up*s_*.028-n*.0002]); k.pipa('winingas__perunggu',Cs(range(4),q_)(np.linspace(0,3,10)),.0011,False,6)
tik('winingas'); B=letak.bidang(('h_b','tb'))
# ================= sabuk pinggang di atas rantai =================
YS=yW-.004; NS=170; m,ps,ds=lilit(B,lambda t:YS+.002*np.cos(t),.030,.0034,.0006,NS); k.tambah('sabuk__tali_kulit',m)
def di_sabuk(th): i=int(round((th%PI2)/PI2*NS))%NS; t=u_(ps[(i+1)%NS]-ps[i-1]); n=u_(np.cross(t,[0,1.,0])); n=n if n@ds[i]>0 else -n; return ps[i],t,n
c,t,n=di_sabuk(W(8)); gesper(k,'sabuk__besi',c+n*.0042,n,t,.0185,.0125,.0022)
uj=[di_sabuk(a)[0]+di_sabuk(a)[2]*.0040 for a in np.linspace(W(5.5),W(-7),8)]; c1,t1,n1=di_sabuk(W(-9)); e=c1+n1*.0052; P0=[*uj,e+[0,-.003,0]]+[e+[-.012-.003*i,-.020-.022*i,.001] for i in range(7)]; p=Cs(range(len(P0)),np.array(P0))(np.linspace(0,len(P0)-1,60))
for _ in range(10): f=B.at(p[32:]); p[32:]+=B.grad(p[32:])*np.clip(.0030-f,-.003,.003)[:,None]; p[30:-1]=(p[30:-1]*2+p[29:-2]+p[31:])/4
w=ss((np.arange(60)-30)/14)[:,None]; k.tambah('sabuk__tali_kulit',pita_(p,u_(np.array([0,1.,0])*(1-w)+np.array([1.,.15,0])*w),.0028,.0128)); e=p[-1]; k.bola('sabuk__besi',p[-4]+[0,0,.002],.0032,(1,1,.5),2)
# ================= pedang dan sarung =================
P=Kaku(); YB,F,Gz,li,ys_=letak.buat(P); GP,LB=letak.GP,letak.LB
yl=ys_+np.array([-.002,0,.012,.014]); P.isi('sarung__besi',loft(yl,0,F(yl+.003)+[.0006,.0018,.0018,.0004],Gz(yl+.003)+[.0006,.0018,.0018,.0004],26,2.3)); HP=P.hasil(); q=json.load(open('placement.json')); R,Ts=np.array(q['R']),np.array(q['T']); BS=B
for n,m in HP.items(): k.isi(n,[(m[0],m[1],m[2],m[3],m[4])] if n.startswith('pedang') else [m])
Sr=[]
for y_,dt in zip(li,(W(-12),W(24))):   # dua gantungan dari sabuk, ruang badan -> ruang sarung
    a=R@np.array([F(y_)*np.sign(R[1,0]),y_,0])+Ts; th=np.arctan2(a[0],a[2]+.01)+dt; c,t,n=di_sabuk(th); m_,p,_=tali_di(BS,a,c+n*.0028+[0,-.008,0],.017,.0028,.0006,24); Sr.append(m_); a_=np.linspace(0,PI2,22,endpoint=False); q=c+np.cos(a_)[:,None]*np.array([0,.0188,0])+np.sin(a_)[:,None]*n*.0046+n*.0008; Sr.append(pita_(np.concatenate([q,q[:1]]),t,.0024,.0090,True))
for m_ in Sr: k.tambah('sarung__tali_kulit',((m_[0]-Ts)@R,m_[1]@R,m_[2]))
tik('pedang')
# ================= helm kerucut berpelindung hidung (Olmütz) =================
X0,ZH,CZ,Y0,HK,TB=.0958,.1130,.0,.030,.200,.0018; pp,qq=1.75,.86
def Db(th,v,tb=0.): th,v=np.broadcast_arrays(np.asarray(th,float),np.asarray(v,float)); h=np.clip(v,0,1); r=np.clip(1-h**pp,0,1)**qq; s,c=np.sin(th),np.cos(th); return np.stack([(X0+tb)*r*s,Y0+(HK+tb)*h,CZ+(ZH+tb)*r*c],-1)
lu=lambda q:q-np.array([0,.05,CZ]); th_=np.linspace(0,PI2,81); vs=np.concatenate([np.linspace(0,.9,20),1-.1*np.linspace(1,0,9)[1:]**1.5]); vs[-1]=.9985
k.lembar('kabuto_mangkuk__besi',Db,th_,vs,-TB,TB,lu,tepi=False); 
q=Db(th_[:-1],0.)-u_(Db(th_[:-1],0.)*[1,0,1])*TB/2; k.pipa('kabuto_mangkuk__besi',q,TB*.62,True,8); k.bola('kabuto_mangkuk__besi',[0,Y0+HK-.0016,CZ],.0030,(1,.8,1),2)
mv_=MANEKIN['manekin'][0]; hd=mv_[(np.abs(mv_[:,0])<.012)&(mv_[:,1]>-.07)&(mv_[:,1]<.03)&(mv_[:,2]>.05)]; print('hidung z maks',hd[hd[:,2].argmax()].round(4)); LN=.060
wn=lambda s:.0130+.0230*np.clip(1-s/.30,0,1)**2.2+.0030*ss((s-.55)/.45)
zn=max(0.,hd[:,2].max()+.0085-ZH)
def Sn(U,V):   # V: 0 di bibir helm, 1 di ujung bawah
    x=U*wn(V)*np.where(V>.93,np.sqrt(np.clip(1-((V-.93)/.075)**2,.05,1)),1); z=CZ+ZH*np.sqrt(np.clip(1-(x/X0)**2,0,1)); z=z+(x**2*2.2)*V*0+zn*ss(V/.75); return np.stack([x,Y0-LN*V,z],-1)
k.lembar('kabuto_mangkuk__besi',Sn,np.linspace(-1,1,13),np.concatenate([[-.02],np.linspace(0,1,18)]),-TB,TB,lambda q:q*0+[0,0,1.])
e=Sn(np.array(0.),np.array(.95)); q=np.array([[0,.006,-.0012],[0,-.002,-.0016],[0,-.0060,.0006],[0,-.0062,.0044],[0,-.0022,.0062],[0,.0018,.0060]])+e; k.pipa('kabuto_mangkuk__besi',Cs(range(6),q)(np.linspace(0,5,24)),.0015,False,8)    # kait kecil di ujung pelindung hidung
# pita kulit dan bantalan linen
def Dp(U,V): p=Db(U,.0,-.0018); return p+np.stack([0*U,-.0015+.026*V,0*U],-1)+(Db(U,.13*np.clip(V,0,1),-.0018)-Db(U,0*V,-.0018))*[1,0,1]
k.lembar('kabuto_pita__kulit',Dp,th_,np.linspace(0,1,5),-.0012,.0012,lu)
for a in W(np.array([28,62,90,118,152,208,242,270,298,332])): p=Db(a,.055); n=u_(np.array([np.sin(a)/X0,.0,np.cos(a)/ZH])); k.bola('kabuto_pita__besi',p+n*.0002,.0026,(1,1,1)); k.bola('kabuto_pita__besi',p-n*.0052,.0022,(1,1,1))
def Dl(U,V): f=np.cos(V*np.pi/2*.985)**.8; gb_=.0022*np.abs(np.sin(U*4))**.5*np.sin(np.pi*np.clip(V*1.15,0,1)); y=Y0+.006+.098*np.sin(V*np.pi/2); return np.stack([(.0880+gb_)*f*np.sin(U),y+gb_,CZ+(.1072+gb_*.5)*f*np.cos(U)],-1)
k.lembar('kabuto_bantal__bantal',Dl,np.linspace(0,PI2,57),np.linspace(0,1,12),-.0012,.0022,lu); q=Dl(np.linspace(0,PI2,81)[:-1],0.); k.pipa('kabuto_bantal__bantal',q,.0021,True,6)
def talidagu():
    kp=Dp(np.array(np.pi/2-.10),np.array(.35))-[.0022,0,0]; Pt=[kp,[.0895,.022,.012],[.0890,-.02,.020],[.086,-.062,.032],[.075,-.112,.055],[.042,-.150,.085],[0,-.162,.095]]; Pt+=[np.array(q)*[-1,1,1] for q in Pt[:-1][::-1]]
    p=Cs(np.arange(len(Pt)),np.array(Pt,float))(np.linspace(0,len(Pt)-1,96)); w=np.clip(np.minimum(np.arange(96),np.arange(96)[::-1])/10-.35,0,1)[:,None]
    for _ in range(50):
        d=Bk.at(p); p=p+Bk.grad(p)*np.clip(.0020-d,-.006,.006)[:,None]*np.where(d[:,None]<.0020,1,w)*.7; p[1:-1]=.5*p[1:-1]+.25*(p[2:]+p[:-2]); p[0],p[-1]=Pt[0],Pt[-1]
    d=Bk.at(p); n=u_(np.where((d<.03)[:,None],Bk.grad(p),p*[1,0,0])); k.tambah('kabuto_dagu__tali_kulit',pita_(p,np.cross(np.gradient(p,axis=0),n),.0026,.0062)); j=26; t=u_(p[j+1]-p[j-1]); gesper(k,'kabuto_dagu__besi',p[j]+n[j]*.0026,n[j],t,.0086,.0072,.0014); print('dagu mm',(d[8:-8].min()*1000).round(1),(d[8:-8].max()*1000).round(1))
talidagu(); tik('helm')
# ================= tali di empat sudut kotak dada =================
for sx in(1,-1):
    for y_,bw in((-.200,-1),(-.390,-1)):
        x=.089*sx; z=.30
        while Bk.at(np.array([[x,y_,z]]))[0]>.0008: z-=.001
        c=np.array([x,y_,z]); n=Bk.grad(c[None])[0]; k.bola('ventail__tali_kulit',c+n*.0012,.0042,(1,1,.7),2)
        for dx,l in((-.006,.040),(.007,.052)):
            q=np.array([c+n*.002,c+n*.004+[dx*.8,-.008,0],c+n*.003+[dx*1.4,-l*.5,0],c+n*.002+[dx*1.1,-l,0]]); q=Cs(range(4),q)(np.linspace(0,3,22))
            for _ in range(12): d=Bk.at(q[3:]); q[3:]+=Bk.grad(q[3:])*np.clip(.0020-d,-.004,.004)[:,None]*.8; q[1:-1]=(q[1:-1]*2+q[:-2]+q[2:])/4
            k.pipa('ventail__tali_kulit',q,.0017,False,6)
H_=k.hasil(); print({n:len(m[2]) for n,m in H_.items()},sum(len(m[2]) for m in H_.values())); np.save('kaku.npy',np.array(H_,dtype=object),allow_pickle=True); tik('selesai')
