# lempeng persegi kecil di baju rantai, pelindung lengan, dan pelindung kaki -> zirah.npy, lengan.npy, kaki.npy
from toolkit import *
K=Kaku(); KN=muat('kain.npy'); R=Rompi(jarak=.0016,leher=lambda z:-.128-.24*z,XB=.158,pinggang=.004)
n=9; lw=7/n; hb=.0560; SB=-.645-R.YL; sela=.0042; ub=np.linspace(0,1,5)
def keping(k,c0,s0,w,h):
    F=lambda a,b:R.F(k,c0+w*(a-.5),s0+h*b); Nn=lambda a,b:R.N(k,c0+w*(a-.5),s0+h*b); relief_(K,'zirah__lempeng',F,Nn,ub,ub,lambda A,B:-.0050+.0036*(1-(2*A-1)**4)*(1-(2*B-1)**4),.0048)
for j in range(7):
    s0=SB+hb*j; y=R.YL+s0
    for k in(0,1):
        for i in range(n):
            c0=-3.5+lw*(i+.5); 
            if y>-.420 and abs(c0)>2.4-max(y+.34,0)*6: continue
            p=R.F(k,np.array([c0-lw*.46,c0+lw*.46]),np.array([s0,s0])); L=np.linalg.norm(p[1]-p[0])/.92; w=lw*(1-sela/L); keping(k,c0,s0,w,hb-sela)
# kancing depan di garis tengah
k0=0 if R.F(0,np.array(0.),np.array(.0))[2]>R.F(1,np.array(0.),np.array(.0))[2] else 1; s=SB+hb*(np.arange(7)+.5-.5); s=np.r_[s,SB+hb*7]
o={nm:m_ for nm,m_ in K.hasil().items()}; simpan('zirah.npy',o); jumlah(o)
# ---- pelindung lengan: satu pelat dari siku ke pergelangan, diikat dua tali
K=Kaku(); B=Lengan(R,sudut=100,panjang=.640,mulai=.004); E0=P['elbow']; s=np.linspace(0,B.panjang,300); m=B.F(0*s,s); se=float(s[np.argmin(np.linalg.norm(m-(E0+(m-E0)*0),axis=1))]); s0,s1=se-.045,B.panjang-.030; print('siku s',round(se,3),'ujung',round(s1,3))
ujung=lambda a:(.050*(np.abs(a)**2.4)); F=lambda a,b:B.F(a*(1-.10*(1-b)),s0+ujung(a)+(s1-s0-ujung(a))*b); Nn=lambda a,b:B.N(a*(1-.10*(1-b)),s0+ujung(a)+(s1-s0-ujung(a))*b); us=np.linspace(-.92,.92,27); vs=np.linspace(0,1,30); f_=lambda A,B_:.0035+.010*np.exp(-((B_-.10)/.14)**2)*(1-A*A)+.0022*(1-np.abs(A))**.8
relief_(K,'lengan__baja_ukir',F,Nn,us,vs,f_,.0017); g=np.concatenate([di_permukaan(F,Nn,us,0*us,f_(us,0*us)+.0009),di_permukaan(F,Nn,0*vs+.92,vs,f_(0*vs+.92,vs)+.0009)[1:],di_permukaan(F,Nn,us[::-1],0*us+1,f_(us[::-1],0*us+1)+.0009)[1:],di_permukaan(F,Nn,0*vs-.92,vs[::-1],f_(0*vs-.92,vs[::-1])+.0009)[1:-1]]); K.pipa('lengan__kuningan',g,.0023,True,ns=6)
LG=awan_titik(KN['kemeja__kain_kemeja'][:3],h=.004); LG=LG[LG[:,0]>.15]; PL=awan_titik(K.hasil()['lengan__baja_ukir'][:3],h=.004)
for v in(.34,.84): a0,a1=F(np.array(-.9),np.array(v)),F(np.array(.9),np.array(v)); ax=u_(F(np.array(0.),np.array(v+.05))-F(np.array(0.),np.array(v-.05))); c=(a0+a1)/2; q=np.concatenate([LG,PL]); q=q[(np.abs((q-c)@ax)<.05)&(np.linalg.norm(q-c,axis=1)<.085)]; l,nn,_=lingkar(q,c,ax,.014,off=.0016,ikut=0.); sabuk(K,'lengan__kulit_lis',l,nn,.014,.0024); j=int(np.argmax(nn@np.array([.3,0,1.]))); K.pipa('lengan__kuningan',l[j]+nn[j]*.0042+np.outer([1,1,-1,-1],ax)*.0095+np.outer([1,-1,-1,1],np.cross(ax,nn[j]))*.0075,.0019,True,ns=6)
o={}
for nm,m_ in K.hasil().items():
    mc=cermin([m_[:3]])[0]; o[nm]=(np.vstack([m_[0],mc[0]]),np.vstack([m_[1],mc[1]]),np.vstack([m_[2],np.asarray(mc[2])+len(m_[0])]),np.vstack([m_[3],m_[3]])) if 'ukir' in nm else sambung([m_[:3],tuple(mc)])
simpan('lengan.npy',o); jumlah(o)
# ---- kaki: rantai dari tengah paha sampai bawah lutut, pelat lutut, dan pelindung betis
K=Kaku(); T=np.concatenate([titik_permukaan(KN['celana__kain_celana'][0],KN['celana__kain_celana'][2],.004),titik_permukaan(KN['bot__kulit_bot'][0],KN['bot__kulit_bot'][2],.004),titik_permukaan(MANEKIN['manekin'][0],MANEKIN['manekin'][2],.005)]); S=ruas_kaki(Kaku(),'x',T,-.800,-1.560,3); Nk=lambda a,y:np.stack(np.broadcast_arrays(np.sin(np.asarray(a,float)),0*np.asarray(y,float),np.cos(np.asarray(a,float))),-1); print('yK',round(float(yK),3),'yA',round(float(yA),3))
t=np.linspace(0,2*pi,37); relief_(K,'kaki__rantai_halus',S,Nk,t,np.linspace(-.840,yK-.100,13),.0035,.0034,uv=False,tepi=(1,1,0,0))
def pelat(nm,w,y0,y1,o,nu=21,nv=15,lis=True,sudut=.18,a0=0.):
    F=lambda a,b:S(a0+w*a*(1-sudut*np.abs(2*b-1)**4),y0+(y1-y0)*b); Nn=lambda a,b:Nk(a0+w*a*(1-sudut*np.abs(2*b-1)**4),y0+(y1-y0)*b); u,v=np.linspace(-1,1,nu),np.linspace(0,1,nv); relief_(K,nm,F,Nn,u,v,o,.0016)
    if lis: g=np.concatenate([di_permukaan(F,Nn,u,0*u,o(u,0*u)+.0008),di_permukaan(F,Nn,0*v+1,v,o(0*v+1,v)+.0008)[1:],di_permukaan(F,Nn,u[::-1],0*u+1,o(u[::-1],0*u+1)+.0008)[1:],di_permukaan(F,Nn,0*v-1,v[::-1],o(0*v-1,v[::-1])+.0008)[1:-1]]); K.pipa('kaki__kuningan',g,.0020,True,ns=6)
for y0 in(-.865,-.922,-.979): [pelat('kaki__lempeng',W(17),y0-.0,y0-.053,lambda a,b:.0072+.0022*(1-a**4)*(1-(2*b-1)**4),5,5,False,0.,W(x)) for x in(-38,0,38)]
pelat('kaki__baja_ukir',W(66),yK+.072,yK+.018,lambda a,b:.0088+.0060*(1-a*a)+.004*b,sudut=.10); pelat('kaki__baja_ukir',W(66),yK-.030,yK-.084,lambda a,b:.0088+.0060*(1-a*a)+.004*(1-b),sudut=.10); pelat('kaki__baja_ukir',W(72),yK+.034,yK-.044,lambda a,b:.0140+.0135*np.sqrt(np.clip(1-a*a,0,1))*np.sqrt(np.clip(1-(2*b-1)**2*.8,0,1)),nv=17,sudut=.30)
pelat('kaki__baja_ukir',W(80),yK-.108,yA+.062,lambda a,b:.0040+.0074*np.clip(1-np.abs(a)/.9,0,1)**1.2,nv=25,sudut=.14)
TK=awan_titik(*[m[:3] for m in K.hasil().values()],h=.005)
Q=np.concatenate([TK,T[T[:,0]>0]])
for y in(yK-.155,yA+.105): q=Q[(np.abs(Q[:,1]-y)<.02)&(Q[:,0]>.004)]; l,nn,_=lingkar(q,np.array([q[:,0].mean(),y,q[:,2].mean()]),np.array([0,1.,0]),.015,off=.0016); sabuk(K,'kaki__kulit_lis',l,nn,.015,.0024)
o={}
for nm,m_ in K.hasil().items():
    mc=cermin([m_[:3]])[0]; o[nm]=(np.vstack([m_[0],mc[0]]),np.vstack([m_[1],mc[1]]),np.vstack([m_[2],np.asarray(mc[2])+len(m_[0])]),np.vstack([m_[3],m_[3]])) if ('ukir' in nm or 'lempeng' in nm) else sambung([m_[:3],tuple(mc)])
simpan('kaki.npy',o); jumlah(o)
