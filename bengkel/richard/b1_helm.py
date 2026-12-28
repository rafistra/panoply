exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
bahan2(); CZ=.002; YB,YT=-.168,.150
_y=[YB,-.10,.045,YT]; A=lambda y:np.interp(y,_y,[.1165,.1145,.1110,.1045]); B=lambda y:np.interp(y,_y,[.1430,.1400,.1340,.1260])
def P(th,y,off=0.):   # permukaan helm: th 0 = depan, + = kiri pemakai
    th,y=np.broadcast_arrays(np.asarray(th,float),np.asarray(y,float)); s,c=np.sin(th),np.cos(th); a,b=A(y)+off,B(y)+off; r=1/((np.abs(s)/a)**2.15+(np.abs(c)/b)**2.15)**(1/2.15)+.0050*np.exp(-((th+np.pi)%(2*np.pi)-np.pi)**2/.09); return np.stack([r*s,y,CZ+r*c],-1)
def gelang(y0,y1,off,t,th0=None,th1=None,n=144,lem=.0010):   # pita melingkar berpenampang cembung
    full=th0 is None; th=np.linspace(0,2*np.pi,n,endpoint=False) if full else np.linspace(th0,th1,n); h=(y1-y0); pr=[(0,0),(.10,.75),(.30,1),(.70,1),(.90,.75),(1,0),(.9,-.4),(.1,-.4)]; S=np.stack([P(th,y0+a*h,off+b*t) for a,b in pr],1); v,f=kisi(S,full,True)
    if not full: f+=[tuple(range(8)),tuple((n-1)*8+i for i in range(8))[::-1]]
    return v,f
# ---- alat potong: celah mata dan lubang napas
C=[]
for sg in(1,-1):
    th=np.linspace(RD(9),RD(60),14)*sg; hh=.0062*np.sqrt(np.clip(1-((np.abs(th)-RD(34.5))/RD(26))**6,.15,1)); S=np.stack([np.stack([P(th,-.002+s*hh,o) for s,o in((-1,.02),(1,.02),(1,-.02),(-1,-.02))],1)],0)[0]; v,f=kisi(S,False,True); f+=[(0,1,2,3),tuple(13*4+i for i in(3,2,1,0))]; C.append((v,f))
    for a,y in((38,-.082),(38,-.098),(38,-.114),(30.5,-.098),(45.5,-.098),(24,-.124),(38,-.130),(52,-.124)): p=P(RD(a)*sg,y); d=u_(p*[1,0,1]-[0,0,CZ]); C.append(pipa(np.stack([p+d*.02,p-d*.02]),.0027,ns=10))
v,f,_=gab(C); al=luar(obj('_alat',v,f,None,None,'_bantu')); al.hide_render=True; al.hide_set(True)
# ---- batok dan pelat muka
th=np.linspace(0,2*np.pi,144,endpoint=False); ys=np.concatenate([np.linspace(YB,.02,17),np.linspace(.04,YT,8)]); S=P(th[None],ys[:,None]); v,f=kisi(S,False,True); n0=len(v); R_=np.array([.985,.93,.70,.40,.0]); top=[]
S2=np.stack([np.stack([P(th,YT)[:,0]*k,np.full(144,YT+.0075*(1-k**2)+.0015),CZ+(P(th,YT)[:,2]-CZ)*k],-1) for k in R_[:-1]]); w,g=kisi(S2,False,True); V=np.concatenate([v,w,[[0,YT+.009,CZ]]]); F=f+[tuple(i+n0 for i in q) for q in g]+[((len(ys)-1)*144+j,(len(ys)-1)*144+(j+1)%144,n0+(j+1)%144,n0+j)[::-1] for j in range(144)]+[(n0+3*144+j,len(V)-1,n0+3*144+(j+1)%144) for j in range(144)]
o=luar(obj('kabuto_batok__baja',V,F,None,'baja')); tebal(o,.0018); potong(o,al); terap(o); o.data.set_sharp_from_angle(angle=RD(32))
th=np.linspace(-RD(104),RD(104),110); ys=np.linspace(YB+.004,.046,22); v,f=kisi(P(th[:,None],ys[None],.0021)); o=luar(obj('kabuto_muka__baja',v,f,None,'baja')); 
if (np.array(o.data.polygons[len(o.data.polygons)//2].normal)@np.array(S2B(P(0,-.05)-[0,-.05,CZ])))<0: luar(o,True)
tebal(o,.0019); potong(o,al); terap(o); o.data.set_sharp_from_angle(angle=RD(32))
# ---- pita emas: alis, tepi bawah, tepi atas, hidung, bingkai celah mata
L=[gelang(.030,.054,.0022,.0032),gelang(YB-.001,YB+.015,.0024,.0028),gelang(YT-.013,YT+.0022,.0004,.0030)]
yy=np.linspace(YB+.010,.036,26); q=RD(np.array([-5.2,-4.4,0,4.4,5.2])); hh=np.array([-.0008,.0022,.0036,.0022,-.0008]); L.append(kisi(np.stack([P(q[j],yy,.0042+hh[j]) for j in range(5)],1)))
for sg in(1,-1):
    n=72; t=np.linspace(0,2*np.pi,n,endpoint=False); ia,ib=RD(26.5),.0078; ith=RD(34.5)+ia*np.sign(np.cos(t))*np.abs(np.cos(t))**.55; iy=-.002+ib*np.sign(np.sin(t))*np.abs(np.sin(t))**.75
    kx=np.cos(t); oth=np.where(kx>0,RD(34.5)+RD(41)*kx,RD(34.5)+RD(28.5)*np.sign(kx)*np.abs(kx)**.6); oy=-.002+.0270*np.sign(np.sin(t))*np.where(kx>0,(1-np.abs(kx))**.92,np.abs(np.sin(t))**.55); oy=np.where(kx>.0,-.002+np.sign(np.sin(t))*.027*(1-kx),oy)
    R=[(0,-.0010),(0,.0030),(.14,.0042),(.50,.0026),(.84,.0036),(1,.0026),(1,-.0010)]; S=np.stack([P((ith*(1-a)+oth*a)*sg,iy*(1-a)+oy*a,.0040+b) for a,b in R],1); L.append(kisi(S,True,False))
# paku berbaris di pita alis dan bingkai
for a in np.arange(12,360,24): p=P(RD(a),.042,.0050); L.append(bola(p,.0036,seg=8,rg=4))
for a in np.arange(0,360,30): p=P(RD(a+9),YB+.0075,.0048); L.append(bola(p,.0024,seg=8,rg=4))
v,f,_=gab(L); luar(obj('kabuto_pita__emas',v,f,None,'emas',sudut=40))
# paku besi pelat muka
L=[bola(P(RD(a)*sg,y,.0040),.0028,seg=8,rg=4) for sg in(1,-1) for a,y in((100,.020),(100,-.02),(100,-.06),(100,-.10),(100,-.14))]; v,f,_=gab(L); luar(obj('kabuto_muka__paku',v,f,None,'baja'))
# ---- pelat singa setengah lingkaran di atas helm
HL,HT,Y0=.116,.104,YT+.0095; n=49; ph=np.linspace(0,np.pi,n); rr=np.linspace(0,1,9)[1:]; L=[]
for sx in(1,-1):
    S=np.stack([np.stack([np.full(n,sx*(.0026+.0012*(1-r**4))),Y0-.002+HT*r*np.sin(ph),CZ+HL*r*np.cos(ph)],-1) for r in rr]); v,f=kisi(S); c=len(v); v=np.concatenate([v,[[sx*.0038,Y0-.002,CZ]]]); f=f+[(j,j+1,c) for j in range(n-1)]; uv=np.stack([.5-(v[:,2]-CZ)/.240,(v[:,1]-(Y0-.008))/.120],1); L.append((v,f if sx>0 else [q[::-1] for q in f],uv))
v,f,uv=gab(L); o=obj('kabuto_singa__jambul',v,f,uv,'jambul')
b=bmesh.new(); b.from_mesh(o.data)
for q in b.faces:
    if q.normal.x*q.calc_center_median().x<0: q.normal_flip()
b.to_mesh(o.data); b.free()
p=np.stack([0*ph,Y0-.002+(HT+.001)*np.sin(ph),CZ+(HL+.001)*np.cos(ph)],1); L=[pipa(p,.0046,ns=8)]
zz=np.linspace(-HL-.004,HL+.004,30); pr=[(-.013,-.0040),(-.013,-.0010),(-.0065,.0010),(-.0058,.0080),(.0058,.0080),(.0065,.0010),(.013,-.0010),(.013,-.0040)]; yk=YT+.0015+.0075*(1-(zz/.126)**2); S=np.stack([np.stack([np.full(30,a),yk+bb,CZ+zz],-1) for a,bb in pr],1); v,f=kisi(S,False,True); f+=[tuple(range(8)),tuple(29*8+i for i in range(8))[::-1]]; L.append((v,f))
for z in np.linspace(-.095,.095,7):
    for sx in(1,-1): L.append(bola([sx*.0098,YT+.0015+.0075*(1-(z/.126)**2)+.0004,CZ+z],.0022,seg=8,rg=4))
v,f,_=gab(L); luar(obj('kabuto_singa__emas',v,f,None,'emas',sudut=40))
# ---- kipas: bilah logam memancar, panjang di depan dan belakang, pendek di puncak (stempel 1198)
L=[]
for i,a in enumerate(np.linspace(RD(7),RD(173),37)):
    n_=u_(np.array([0,np.sin(a)/HT,np.cos(a)/HL])); arah=u_(np.array([0,np.sin(a)*.94+.05,np.cos(a)*1.02])); d=u_(arah*.75+n_*.25); p0=np.array([0,Y0-.002+HT*np.sin(a),CZ+HL*np.cos(a)]); l=.030+.062*abs(np.cos(a))**1.8; lengk=np.array([0,-.10*l*abs(np.cos(a)),0]); s=np.linspace(0,1,7); tg=np.cross([1.,0,0],d); w=np.array([.0030,.0034,.0040,.0044,.0042,.0032,.0008]); tb=np.array([.0022,.0018,.0016,.0015,.0014,.0012,.0006]); c=p0+d*(s*l)[:,None]+lengk*(s**2)[:,None]-d*.002; S=np.stack([c+tg*w[:,None],c+np.array([1.,0,0])*tb[:,None],c-tg*w[:,None],c-np.array([1.,0,0])*tb[:,None]],1); v,f=kisi(S,False,True); f+=[(0,1,2,3),(27,26,25,24)]; L.append((v,f))
v,f,_=gab(L); luar(obj('kabuto_kipas__emas',v,f,None,'emas',sudut=25))
# ---- lapisan empuk di dalam
th=np.linspace(0,2*np.pi,96,endpoint=False); ys=np.linspace(.034,.118,9); al_=np.abs(np.sin(th*9)); S=[P(th,y,-.0045-.0035*(1-al_**.6)) for y in ys]+[np.stack([P(th,.118)[:,0]*k,np.full(96,.118+.020*(1-k*k)),CZ+(P(th,.118)[:,2]-CZ)*k],-1) for k in(.88,.66,.36,.03)]; v,f=kisi(np.array(S),False,True); o=luar(obj('kabuto_dalam__lapis',v,f,None,'lapis')); tebal(o,.0050); terap(o)
potret('lihat_helm.jpg',[(28,8,.06,.62),(90,3,.06,.62),(0,3,.06,.62),(150,25,.06,.62)],N=700,k=2,hanya=('kabuto','tudung','baju'))
bpy.ops.wm.save_mainfile(); result={o.name:len(o.data.polygons) for o in bpy.data.objects if o.name.startswith('kabuto')}
from mathutils import Vector as _V
for n in('kabuto_batok__baja','kabuto_muka__baja','kabuto_dalam__lapis','kabuto_pita__emas'):
    b=bvh(n); r=[]
    for a in(20,34,48):
        for y in(-.002,.015):
            p=P(RD(a),y); d=u_(p*[1,0,1]-[0,0,CZ]); h=b.ray_cast(_V(p+d*.05),_V(-d),.09); r.append(None if h[0] is None else round(h[3]*1000))
    result[n+'?']=r
