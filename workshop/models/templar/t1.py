exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','Templar','rt.py'),encoding='utf-8').read())
info={}; td=bvh('tudung_rantai'); mk=bvh('manekin'); T=titik(bpy.data.objects['tudung_rantai']); ytop=T[:,1].max()
# ================= HELM BULAT BERNASAL =================
nt=96; th=np.arange(nt)*2*np.pi/nt; CZ=float((T[T[:,1]>.03][:,2].max()+T[T[:,1]>.03][:,2].min())/2); st=np.sin(th); ct=np.cos(th)
def rr(t,y): h=ray(td,[.4*math.sin(t),y,CZ+.4*math.cos(t)],[-math.sin(t),0,-math.cos(t)],.5); return .4-h[2] if h else .08
Rb=np.array([max(rr(t,y) for y in(.018,.030,.045)) for t in th]); D=np.cos(th[:,None]-th[None]); sup=(Rb[None]*D).max(1); Rb=halusL(np.array([np.nanmin(sup/np.where(D[i]>.05,D[i],np.nan)) for i in range(nt)]),10)+.0075
yr=.030-.030*(1-ct)/2+.004*np.exp(-(th-np.pi)**2/.3); YT=ytop+.0195
def P(i,s,off=0.):   # s 0 bibir .. 1 puncak
    a=s*np.pi/2; R=(Rb[i]+off)*np.cos(a)**.90; y=yr[i]+(YT+off-yr[i])*np.sin(a)**.97; return np.stack([st[i]*R,y,CZ+ct[i]*R],-1)
s=np.concatenate([np.linspace(0,.75,20),np.linspace(.79,.985,9)]); S=np.stack([P(np.arange(nt),q) for q in s]); v,f=kisi(S,False,True); n=len(v); v=np.concatenate([v,[[0,YT+.0012,CZ]]]); f+=[((len(s)-1)*nt+j,(len(s)-1)*nt+(j+1)%nt,n) for j in range(nt)]
g=[ (lambda h:None if h is None else h)(ray(td,q+u_(q-[0,.03,CZ])*.06,-u_(q-[0,.03,CZ]),.2)) for q in v[::7]]; info['helm_sela_min']=round(min(h[2]-.06 for h in g if h),4)
o=luar(obj('kabuto_batok__besi',v,f,None,'besi',sudut=0)); tebal(o,.0020,1.); tumpul(o,.0005,2,50); terap(o)
# pita dahi
hh=np.linspace(-.0025,.0235,9); pr=np.array([-.0004,.0016,.0026,.0030,.0030,.0030,.0026,.0016,-.0004]); a=np.arange(nt); S=np.stack([np.stack([st*(Rb+.0020+p-.10*max(0,h)*.35),yr+h,CZ+ct*(Rb+.0020+p-.10*max(0,h)*.35)],-1) for h,p in zip(hh,pr)]); v,f=kisi(S,False,True); L=[(v,f)]; o=luar(obj('kabuto_pita__besi',v,f,None,'besi',sudut=0)); tebal(o,.0016,-1.); terap(o)
# hidung: menyatu dari pita, melebar ke bawah
zf=CZ+Rb[0]; nz=max((lambda h:h[0][2] if h else -9)(ray(mk,[0,y,.4],[0,0,-1],.5)) for y in np.linspace(-.075,.02,24)); info['hidung_z']=round(float(nz),4); info['bibir_z']=round(float(zf),4)
yy=np.linspace(yr[0]+.019,-.058,22); z0=max(zf+.0046,nz+.0075); z=np.interp(yy,[-.058,-.02,yr[0],yr[0]+.02],[z0+.0015,z0+.0005,zf+.0062,zf+.0052]); z=halusL(z,4,0,False); w=np.interp(yy,[-.058,-.050,-.030,.005,yr[0],yr[0]+.02],[.0120,.0165,.0150,.0118,.0140,.0190]); c=np.linspace(-1,1,9); S=np.stack([np.stack([w*q,yy,z-.0052*abs(q)**2+.0010*np.exp(-(q/.22)**2)],-1) for q in c],1); v,f=kisi(S); o=luar(obj('kabuto_hidung__besi',v,f,None,'besi',sudut=0)); 
if np.array(o.data.polygons[90].normal)@np.array(S2B(np.array([0,0,1.])))<0: luar(o,True)
tebal(o,.0030,-1.); tumpul(o,.0008,2,40); terap(o)
L=[]
for k in range(2,nt-1,6):
    if k in(0,nt): continue
    h=.0105; r=Rb[k]+.0046-.10*h*.35; L.append(bola([st[k]*r,yr[k]+h,CZ+ct[k]*r],.0031,(1,1,1),8,5))
for y in(yr[0]+.014,yr[0]+.003): 
    for x in(-.0065,.0065): L.append(bola([x,y,np.interp(y,yy[::-1],z[::-1])+.0002],.0024,(1,1,1),8,5))
v,f,_=gab(L); luar(obj('kabuto_pita__paku',v,f,None,'besi',sudut=0))
# bantalan dalam
S=np.stack([P(np.arange(nt),q,-.0030-.0012*(1+np.cos(th*14))) for q in np.linspace(.03,.62,12)]); v,f=kisi(S,False,True); o=luar(obj('kabuto_dalam__lapis',v,f,None,'lapis',sudut=0)); tebal(o,.0024,-1.); terap(o)
# ================= GADA TURKI (sumbu Y, titik nol di genggaman) =================
YB,Yk=-.115,.475; L=[pipa(np.stack([0*(q:=np.linspace(YB,Yk+.030,40)),q,0*q],1),np.interp(np.linspace(0,1,40),[0,.15,.3,1],[.0132,.0135,.0122,.0112]),ns=16)]; v,f,_=gab(L); luar(obj('gada__kayu',v,f,None,'kayu'))
def bubut(r,y,n=40): a=np.arange(n)*2*np.pi/n; S=np.stack([np.stack([ri*np.sin(a),0*a+yi,ri*np.cos(a)],-1) for ri,yi in zip(r,y)]); return kisi(S,False,True)
v,f=bubut([.0004,.0085,.0118,.0140,.0190,.0200,.0200,.0165,.0145,.0150,.0150,.0128],[Yk+.046,Yk+.045,Yk+.041,Yk+.036,Yk+.028,Yk+.010,Yk-.012,Yk-.030,Yk-.036,Yk-.040,Yk-.052,Yk-.054]); B0=[(v,f)]; b1=bubut([.0004,.0120,.0165,.0175,.0160,.0136],[YB-.006,YB-.005,YB-.001,YB+.004,YB+.010,YB+.012])
o=luar(obj('gada__besi',*gab(B0+[b1])[:2],None,'besi',sudut=50))
tt=np.linspace(0,6,17); yp=np.interp(tt,range(7),[-.034,-.022,-.005,.006,.016,.027,.034]); rp=halusL(np.interp(yp,[-.034,-.022,-.005,.006,.016,.027,.034],[.0150,.0265,.0360,.0375,.0362,.0290,.0170]),2,0,False); yp=yp+Yk; V=[]
for k in range(8):
    a=k*np.pi/4; d=np.array([np.sin(a),0,np.cos(a)]); t=np.array([np.cos(a),0,-np.sin(a)]); R=np.stack([.012+0*rp,rp-.004,rp],1); W_=np.stack([.0052+0*rp,.0032+0*rp,.0009+0*rp],1); up=np.array([0,1.,0]); A=np.stack([np.stack([d*R[i,j]+t*W_[i,j]+up*yp[i] for j in range(3)]+[d*R[i,j]-t*W_[i,j]+up*yp[i] for j in(2,1,0)]) for i in range(17)]); v,f=kisi(A,False,True); f+=[tuple(range(6)),tuple(96+i for i in range(6))[::-1]]; V.append((v,f))
o=luar(obj('gada_sirip__besi',*gab(V)[:2],None,'besi',sudut=25)); tumpul(o,.0007,2,25); terap(o)
q=np.linspace(0,1,260); hx=np.stack([np.sin(q*2*np.pi*21)*.0136,-.075+q*.150,np.cos(q*2*np.pi*21)*.0136],1); v,f=pipa(hx,.0037,ns=6,pip=(1,1)); luar(obj('gada__kulit',v,f,None,'kulit',sudut=0))
# ================= PELAT TULANG KERING =================
ck=bvh('celana_rantai','ikat_lutut'); C=titik(bpy.data.objects['celana_rantai'])
for sg,nm in((1,'ki'),(-1,'ka')):
    ys=np.linspace(-1.190,-1.530,30); Cc=[]
    for y in ys: m=(np.abs(C[:,1]-y)<.012)&(C[:,0]*sg>0); Cc.append([(C[m,0].max()+C[m,0].min())/2,(C[m,2].max()+C[m,2].min())/2])
    Cc=halusL(np.array(Cc),12,0,False); aa=np.linspace(-1,1,25)
    def rad(i,a): d=np.array([math.sin(a),0,math.cos(a)]); p=np.array([Cc[i,0],ys[i],Cc[i,1]]); h=ray(ck,p+d*.12,-d,.13); return .12-h[2] if h else .05
    lim=np.radians(74)*np.sqrt(np.clip(1-np.abs(np.linspace(-1,1,30))**9*.42,0,1)); A=lim[:,None]*aa[None]; R=np.array([[rad(i,A[i,j]) for j in range(25)] for i in range(30)]); R=np.maximum(halusL(halusL(R,6,0,False),4,1,False),R-.002)+.0030+.0040*np.exp(-(A/.20)**2)
    S=np.stack([Cc[:,None,0]+np.sin(A)*R,np.repeat(ys[:,None],25,1),Cc[:,None,1]+np.cos(A)*R],-1); v,f=kisi(S); o=luar(obj(f'kering_{nm}__besi',v,f,None,'besi',sudut=0)); p=o.data.polygons[len(o.data.polygons)//2]
    if np.array(p.normal)@S2B(np.array([0,0,1.]))<0: luar(o,True)
    tebal(o,.0019,1.); tumpul(o,.0006,2,40); terap(o); L=[];K=[]
    for y in(-1.262,-1.452):
        i=int(np.argmin(np.abs(ys-y))); an=np.linspace(lim[i]-.10,2*np.pi-lim[i]+.10,40); r=halusL(np.array([rad(i,a) for a in an]),3,0,False)+.0030; w=np.minimum(1,np.minimum(np.arange(40),np.arange(40)[::-1])/3.); re=np.array([np.interp(q,A[i],R[i]) if q<=lim[i] else np.interp(q-2*np.pi,A[i],R[i]) if q>=2*np.pi-lim[i] else 0 for q in an]); r=np.where(re>0,re+.0032,r); p=np.stack([Cc[i,0]+np.sin(an)*r,0*an+ys[i],Cc[i,1]+np.cos(an)*r],1); L.append(pita(p,[0,1,0],.017,.0022)); [K.append(bola(p[j]+u_(p[j]-[Cc[i,0],ys[i],Cc[i,1]])*.0012,.0030,(1,1,1),8,5)) for j in(1,38)]
        j=8; c=p[j]; tg=u_(p[j+1]-p[j-1]); nr=u_(c-[Cc[i,0],ys[i],Cc[i,1]]); q=np.linspace(0,2*np.pi,20,endpoint=False); fr=c+nr*.0022+np.cos(q)[:,None]*tg*.0095+np.sin(q)[:,None]*np.array([0,1,0])*.0125; K.append(pipa(fr,.0016,True,6)); K.append(pipa(np.array([c-tg*.0090+nr*.0030,c+nr*.0036,c+tg*.0100+nr*.0030]),.0012,ns=6))
    luar(obj(f'kering_{nm}__kulit',*gab(L)[:2],None,'kulit',sudut=40)); luar(obj(f'kering_{nm}__paku',*gab(K)[:2],None,'besi',sudut=0))
studio(); potret('l1.jpg',[(28,8,.03,.5),(90,4,.03,.5),(180,8,.03,.5),(0,-8,.0,.42)],N=560,k=4,hanya=('kabuto','tudung','manekin'))
for o in bpy.data.objects:
    if o.name.startswith('gada'): o.location=(1.2,0,0)
potret('l2.jpg',[(20,10,.18,.75,1.2),(35,25,.47,.16,1.2)],N=560,k=2,hanya=('gada',)); potret('l3.jpg',[(20,5,-1.35,.55),(150,5,-1.35,.55)],N=560,k=2,hanya=('kering','celana','ikat'))
for o in bpy.data.objects:
    if o.name.startswith('gada'): o.location=(0,0,0)
bpy.ops.wm.save_mainfile(); info['muka']={o.name:len(o.data.polygons) for o in bpy.data.objects if o.name.startswith(('kabuto','gada','kering'))}; result=info
