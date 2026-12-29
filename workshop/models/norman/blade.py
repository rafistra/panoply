"""pedang dan sarung (ruang lokal: Y sepanjang bilah, titik nol di tengah gagang, X = mata pedang, Z = tebal). Dipakai paket panah dan norman"""
from helpers import *
def pedang(k,g,GP,LB,w0,runcing,palang,hulu,teb=.0026,parit=.6,lebar_parit=.30,logam='besi',gagang='kulit',xw=None):
    """GP setengah panjang gagang; LB panjang bilah; w0 setengah lebar pangkal; runcing: sisa lebar sebelum ujung; palang=(setengah panjang, tinggi, tebal); hulu=fungsi(k,yp)"""
    YB=GP+.010; f=lambda t:w0*(1-(1-runcing)*t)*np.where(t>.86,np.sqrt(np.clip((1-t)/.14,0,1))*.7+.3*np.clip((1-t)/.14,0,1),1)
    y=np.concatenate([np.linspace(YB-.006,YB+LB*.86,30),YB+LB*(1-.14*np.linspace(1,0,14)[1:]**1.4)]); t=np.clip((y-YB)/LB,0,1); w=np.maximum(f(t),.0004); q=np.sign(np.linspace(-1,1,21))*abs(np.linspace(-1,1,21))**.9; tb=teb*(1-.45*t); z=tb[:,None]*((1-abs(q)**2.6)[None]-.45*np.exp(-(q/lebar_parit)**4)[None]*np.clip((parit+.08-t)/.08,0,1)[:,None])*np.clip(w/.007,0,1)[:,None]
    A=kisi(np.stack([w[:,None]*q[None],np.repeat(y[:,None],21,1),z],-1)); A=A if A[1][:,2].sum()>0 else (A[0],-A[1],A[2][:,::-1]); k.tambah(g+'__baja',A); k.tambah(g+'__baja',(A[0]*[1,1,-1],A[1]*[1,1,-1],A[2][:,::-1]))
    pl,ph,pt=palang; x=np.linspace(-pl,pl,25); e=np.clip((pl-abs(x))/.004,0,1)**.5; m=loft(x,0*x,ph/2*(1-.25*(abs(x)/pl)**2)*(.55+.45*e),pt/2*(1-.15*abs(x)/pl)*(.55+.45*e),14,3.2); k.isi(g+'__'+logam,pindah(m,np.array([[0,1.,0],[-1,0,0],[0,0,1]]),(0,GP+.005,0)))
    y=np.linspace(-GP,GP,64); r=.0142-.0018*(y/GP)**2+.00055*abs(np.sin((y+GP)*np.pi/.0064)); k.isi(g+'__'+gagang,loft(y,0,r,r*.78,20)); hulu(k,-GP); return YB,(lambda yy:f(np.clip((yy-YB)/LB,0,1)))
def hulu_cakram(g,R=.0215,logam='besi'):
    def h(k,yp): r=np.array([0,R*.45,R*.55,R*.92,R,R,R*.92,R*.55,R*.45,0]); z=np.array([.0085,.0085,.0078,.0058,.0042,-.0042,-.0058,-.0078,-.0085,-.0085]); m=putar_bubut(r,z,36); k.isi(g+'__'+logam,pindah(m,np.array([[1.,0,0],[0,0,-1],[0,1,0]]),(0,yp-R+.002,0)))
    return h
def hulu_kacang(g,lb=.031,tg=.024,tb=.0105,logam='besi'):   # kacang brazil: alas datar, punggung melengkung seperti juring
    def h(k,yp):
        x=np.linspace(-1,1,31); a=np.arange(16)*2*np.pi/16; bw=-tg*np.sqrt(np.clip(1-abs(x)**2.3,0,1))-.0035; at_=0*x+.0*x**2; yc=(bw+at_)/2; hy=(at_-bw)/2; hz=tb*np.sqrt(np.clip(1-abs(x)**2.6,.03,1)); sq=lambda c,p:np.sign(c)*abs(c)**p
        S=np.stack([np.repeat((x*lb)[:,None],16,1),yp+yc[:,None]+hy[:,None]*sq(np.cos(a),.75),hz[:,None]*sq(np.sin(a),.85)],-1); m=luarkan(kisi(S,True)); k.tambah(g+'__'+logam,m)
        for e,s in((0,-1),(-1,1)): c=S[e].mean(0); q=np.vstack([S[e],c]); i=np.arange(16); f=np.stack([i,(i+1)%16,np.full(16,16)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); k.tambah(g+'__'+logam,(q,np.tile([s,0,0.],(17,1)),f if fn[0]*s>0 else f[:,::-1]))
    return h
def sarung(k,g,YB,LB,f,kulit='kulit',logam='besi',lil=(.03,.15),tali='tali',tz0=.0078):
    """hasil: fungsi lebar dan tebal, serta letak y lilitan tali"""
    y=np.linspace(YB+.003,YB+LB+.016,44); w=np.maximum(f(np.minimum(y,YB+LB*.94)),.009)+.0036; w=np.where(y>YB+LB*.90,w*np.clip((y[-1]-y)/(LB*.1),.10,1)**.5,w); tz=tz0-.0022*(y-y[0])/(y[-1]-y[0]); k.isi(g+'__'+kulit,loft(y,0,w,tz,26,2.3)); F=lambda yy:np.interp(yy,y,w); Gz=lambda yy:np.interp(yy,y,tz)
    yu=np.linspace(y[-1]-.055,y[-1]+.002,12); k.isi(g+'__'+logam,loft(yu,0,np.append(F(yu[:-1])+.0014,.003),np.append(Gz(yu[:-1])+.0014,.003),26,2.3))
    o=[]
    for y0 in lil: yl=y[0]+y0+np.array([-.0125,-.0118,.0118,.0125]); b=np.array([.0003,.0022,.0022,.0003]); k.isi(g+'__'+tali,loft(yl,0,F(yl)+b,Gz(yl)+b,26,2.3)); o.append(y[0]+y0)
    return F,Gz,o,y[0]
