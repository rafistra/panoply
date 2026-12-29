"""kuda perang 150 cm: siluet samping dari foto (px), lebar dari plat Ellenberger; Z maju, Y atas, meter, lantai Y=0"""
import numpy as np, sys
from scipy import ndimage as N
from scipy.interpolate import RBFInterpolator, PchipInterpolator as PC
S=1.5/224; pz=lambda x:(650-np.asarray(x,float))*S; py=lambda y:(603-np.asarray(y,float))*S
K=1.367e-3*1.0; Zp,Yp=float(pz(556)),float(py(321)); hz=lambda x:Zp+(np.asarray(x,float)-425)*K; hy=lambda y:Yp-(np.asarray(y,float)-212)*K
import os
KEP=os.environ.get('KEPALA')=='1'; h,X0,Z0,Y0,nx,nz,ny=(.0018,-.009,.44,1.15,80,336,446) if KEP else (.0035,-.0175,-1.24,-.01,106,690,570); sk=.0035/h
xs=X0+np.arange(nx)*h; zs=Z0+np.arange(nz)*h; ys=Y0+np.arange(ny)*h; ZZ,YY=np.meshgrid(zs,ys,indexing='ij')
def poli(P,hal=3):            # poligon mulus -> jarak bertanda 2D (positif di dalam)
    from skimage.draw import polygon2mask
    P=np.asarray(P,float); i=np.arange(len(P)+1); Q=np.vstack([P,P[:1]]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    from scipy.interpolate import CubicSpline
    f=PC(L,Q); q=f(np.linspace(0,L[-1],3000)); m=polygon2mask((nz,ny),(q-[Z0,Y0])/h); d=N.distance_transform_edt(m)-N.distance_transform_edt(~m); return N.gaussian_filter((d-.5*np.sign(d))*h,hal*sk)
def peta(T,s=.02):             # titik kendali (z,y,nilai) -> peta mulus
    T=np.asarray(T,float); f=RBFInterpolator(T[:,:2],T[:,2],kernel='thin_plate_spline',smoothing=s*1e-3); g=f(np.c_[ZZ[::6,::6].ravel(),YY[::6,::6].ravel()]).reshape(ZZ[::6,::6].shape); g=N.zoom(g,(nz/g.shape[0],ny/g.shape[1]),order=1); return N.gaussian_filter(g,5*sk)
def bul(d,R): u=np.clip(d/R,0,1); return np.sqrt(np.clip(1-(1-u)**2,0,1))
def tonjol(a,b,r,t,q=1):           # otot: kapsul lunak pada peta samping, menipis di kedua ujung
    a=np.array([pz(a[0]),py(a[1])]);b=np.array([pz(b[0]),py(b[1])]);e=b-a;L=np.sqrt(e@e)+1e-9;v=((ZZ-a[0])*e[0]+(YY-a[1])*e[1])/L; u=(v-L/2)/(L/2+r); w=((ZZ-a[0])*-e[1]+(YY-a[1])*e[0])/L/r
    if L<.004: return t*np.exp(-(((ZZ-a[0])**2+(YY-a[1])**2)/r**2))
    return t*np.exp(-w**2)*np.clip(1-u**2,0,1)**1.5
def tonjolh(a,b,r,t): to=lambda p:(650-hz(p[0])/S,603-hy(p[1])/S); return tonjol(to(a),to(b),r,t)
# ---------- badan dan leher
B=[(560,319),(570,320.5),(580,325),(590,330),(600,336),(610,344),(620,353.5),(630,363),(640,371),(650,377.5),(660,382),(670,385.5),(680,387.8),(690,388.6),(700,388.3),(710,387.4),(720,386),(730,384),(740,381.8),(750,379.6),(760,378.4),(770,378.4),(780,379.6),(790,382.5),(800,386.5),(810,391.5),(817,398),(822,408),(825.5,422),(826,437),(824,452),(820,465),(812,476),(798,480),(784,474),(774,464),(764,460),(752,463.5),(740,468.5),(728,473),(714,478),(700,481),(685,483),(668,484.3),(650,485.5),(635,487),(620,486),(607,482),(597,476),(590.5,469),(587.5,461),(586,450),(583,438),(577,426),(570,415),(563,402),(557,391),(552,380),(546,368),(541,352),(541,336),(548,325)]
dB=poli([(pz(a),py(b)) for a,b in B])
A=[(555,335,.052),(552,365,.056),(575,335,.045),(570,365,.070),(568,395,.072),(600,350,.05),(595,385,.095),(585,415,.105),(585,440,.128),(620,365,.055),(615,395,.105),(605,425,.155),(600,455,.185),(610,475,.17),(640,382,.055),(640,400,.125),(632,425,.196),(622,450,.226),(630,472,.20),(655,395,.10),(660,415,.19),(660,440,.238),(660,465,.232),(680,400,.16),(685,430,.262),(690,455,.27),(710,400,.185),(715,430,.282),(715,455,.283),(740,395,.19),(742,425,.262),(740,450,.265),(760,392,.215),(762,420,.262),(758,445,.232),(785,395,.215),(785,420,.264),(780,450,.232),(805,402,.18),(805,425,.246),(800,455,.228),(820,410,.11),(818,435,.205),(814,460,.20),(800,474,.20)]
wB=peta([(pz(a),py(b),c) for a,b,c in A])
R=[(560,340,.06),(560,370,.07),(600,340,.075),(600,360,.085),(580,420,.10),(588,455,.10),(620,370,.09),(650,385,.10),(640,480,.13),(690,395,.16),(690,475,.20),(740,390,.17),(735,460,.18),(790,390,.17),(822,430,.12),(810,470,.09),(770,455,.10)]
rB=np.clip(peta([(pz(a),py(b),c) for a,b,c in R]),.05,.24)
otot=(tonjol((643,386),(612,450),.050,.010)+tonjol((662,392),(650,452),.034,-.006)       # tulang belikat, alur belakangnya
 +tonjol((655,448),(628,474),.050,.016)+tonjol((606,446),(620,474),.036,.010)+tonjol((640,440),(636,462),.018,-.004)   # trisep, ujung bahu
 +tonjol((592,418),(610,448),.024,-.008)+tonjol((560,382),(592,446),.020,-.007)           # alur leher
 +tonjol((566,345),(604,415),.040,.007)+tonjol((590,348),(632,396),.030,-.004)
 +tonjol((750,398),(776,412),.050,.008)+tonjol((772,392),(806,420),.060,.010)             # tulang pinggul, bokong
 +tonjol((808,408),(806,470),.030,.010)+tonjol((794,420),(792,472),.018,-.006)+tonjol((766,430),(778,474),.042,.012)+tonjol((752,432),(766,462),.028,-.014)
 +tonjol((700,466),(760,440),.030,-.004)+sum(tonjol((674+7*i,412+i*.6),(684+7.6*i,466-i*1.8),.013,.0007) for i in range(9)))
halus=lambda d,R:np.where(d<R,1-d/R,0.)
def medan(A,ot,d,R,tp=.05):           # penampang elips: mulus melewati garis tengah
    u=N.gaussian_filter(np.clip(halus(d,R),0,2.5),1.2*sk); Ab=np.clip(A,.012,.32)+ot*np.clip(d/tp,0,1)
    def f_(x): r=np.sqrt((x/Ab)**2+u**2)+1e-6; g=np.sqrt((x/Ab**2)**2+(u/R)**2)/r; f=(r-1)/np.maximum(g,2.2); return np.where(u>1,np.maximum(f,(u-1)*R),f)
    return f_
def smin(a,b,k): u=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-u)+a*u-k*u*(1-u)
# ---------- kepala (plat 6)
Hd=[(425,209),(455,217),(477,233),(500,258),(522,283),(547,307),(572,333),(601,363),(630,396),(655,427),(676,453),(691,476),(701,494),(707,515),(708,538),(704,556),(694,571),(680,581),(666,587),(645,594),(622,595),(603,588),(592,575),(583,561),(570,549),(552,540),(533,530),(510,517),(488,504),(470,496),(450,491),(425,487),(400,475),(381,457),(368,436),(361,412),(357,388),(356,362),(360,330),(368,290),(382,245),(402,218)]
dH=poli([(hz(a),hy(b)) for a,b in Hd],1.6)
AH=[(410,235,.060),(450,235,.068),(395,290,.062),(430,285,.078),(475,262,.074),(500,275,.082),(500,308,.096),(535,322,.076),(470,320,.090),(400,355,.077),(430,385,.084),(392,420,.075),(430,450,.074),(470,395,.076),(475,455,.056),(505,350,.082),(530,372,.069),(570,372,.056),(556,405,.060),(545,440,.047),(520,480,.036),(560,512,.036),(595,392,.051),(612,432,.053),(596,480,.043),(640,440,.054),(625,520,.050),(660,470,.058),(684,500,.060),(698,535,.055),(660,535,.057),(640,565,.045),(600,552,.042),(615,582,.034),(650,585,.036)]
wH=peta([(hz(a),hy(b),c) for a,b,c in AH],.003)
RH=[(450,232,.050),(500,268,.034),(540,310,.026),(580,350,.022),(640,415,.024),(680,470,.034),(706,525,.046),(690,570,.034),(645,592,.022),(605,585,.018),(570,548,.018),(530,526,.018),(480,500,.024),(425,484,.032),(378,450,.032),(360,395,.034),(362,330,.045),(385,250,.055)]
rH=np.clip(peta([(hz(a),hy(b),c) for a,b,c in RH],.003),.014,.06)
def jalur(P,r,t,ujung=.18):    # punggungan sepanjang kurva (px plat), menipis di ujung; r boleh (r_atas,r_bawah)
    P=np.array([(hz(a),hy(b)) for a,b in P],float); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    if len(P)>2: from scipy.interpolate import CubicSpline as CS; q=CS(s_,P)(np.linspace(0,s_[-1],60))
    else: q=P[0]+(P[1]-P[0])*np.linspace(0,1,40)[:,None]
    ra,rb=r if isinstance(r,tuple) else (r,r); D_=np.full(ZZ.shape,9.); U_=np.zeros(ZZ.shape); Sg=np.zeros(ZZ.shape); n=len(q)-1
    m=(ZZ>q[:,0].min()-.08)&(ZZ<q[:,0].max()+.08)&(YY>q[:,1].min()-.08)&(YY<q[:,1].max()+.08); z,y=ZZ[m],YY[m]; d_=np.full(z.shape,9.); u_=np.zeros(z.shape); g_=np.zeros(z.shape)
    for i in range(n):
        e=q[i+1]-q[i]; w=np.clip(((z-q[i,0])*e[0]+(y-q[i,1])*e[1])/(e@e),0,1); a,b=z-q[i,0]-w*e[0],y-q[i,1]-w*e[1]; d=np.hypot(a,b); k=d<d_; d_=np.where(k,d,d_); u_=np.where(k,(i+w)/n,u_); g_=np.where(k,np.sign(e[0]*b-e[1]*a),g_)
    rr=np.where(g_>0,ra,rb); tp=np.clip(np.minimum(u_,1-u_)/ujung,0,1); tp=tp*tp*(3-2*tp) if ujung else 1.; o=np.zeros(ZZ.shape); o[m]=t*np.exp(-(d_/rr)**2)*tp; return o
cakram=lambda p,r,t,ax=1.: t*np.exp(-(((ZZ-hz(p[0]))**2+((YY-hy(p[1]))*ax)**2)/r**2))
oh=(jalur([(470,306),(478,287),(498,275),(520,283),(533,305)],(.010,.013),.0080,.35)          # busur tulang di atas mata
 +cakram((456,266),.019,-.0075)                                                               # lekuk di atas mata
 +jalur([(410,296),(440,308),(470,326),(490,336)],.015,.0045,.45)                             # lengkung pipi di belakang mata
 +jalur([(484,338),(512,345),(536,332)],.011,.0030,.4)                                        # tepi bawah rongga mata
 +jalur([(490,338),(522,360),(552,392),(580,428)],(.009,.020),.0050,.45)                      # punggung tulang pipi
 +jalur([(494,372),(526,400),(558,436)],.024,-.0028,.4)                                       # cekung di bawahnya
 +cakram((420,398),.058,.0060)+jalur([(480,340),(488,390),(478,440),(452,478)],(.008,.024),.0026,.3)   # otot rahang dan tepi depannya
 +jalur([(512,436),(556,470),(594,516)],.024,-.0034,.4)+jalur([(545,345),(600,410),(648,476)],.016,.0018,.4)
 +jalur([(580,372),(612,408),(644,450)],.011,-.0016,.4)
 +cakram((662,472),.026,.0050)+cakram((692,552),.026,.0040)+cakram((630,583),.017,.0045)+jalur([(586,518),(602,545),(606,566)],.012,.0030,.4)
 +jalur([(505,440),(532,421),(560,425),(588,413),(612,421)],.0032,.0010,.4)+jalur([(560,425),(576,440),(604,450)],.0030,.0009,.4)+jalur([(502,462),(505,440),(498,415),(480,396)],.0032,.0009,.4)   # pembuluh
 +jalur([(476,276),(498,265),(522,273)],.0032,.0010,.4))
mB=medan(wB,otot,dB,rB); mH=medan(wH,oh,dH,rH,.020)
# ---------- kaki: tiap ketinggian (px): depan, belakang, tengah-x (m), setengah lebar (m), pangkat
KD=[(436,618,634,.135,.020),(446,612,642,.142,.050),(458,608.5,646.5,.148,.072),(471,608,646,.150,.080),(484,609.5,642.5,.148,.074),(497,613.5,641.5,.143,.064),(510,618.5,641.8,.137,.055),(520,621.5,641.8,.133,.048),(527,623,642.2,.130,.045),(533,624,643,.128,.046),(539,625,642.6,.127,.045),(545,627.2,641.6,.126,.039),(552,628.6,640.8,.125,.031),(562,629.2,641.2,.124,.0285),(569,629,642.5,.123,.032),(575,628,643.8,.122,.037),(580,626.4,643.2,.122,.036),(585,623.4,640.8,.122,.032),(590,620.5,639,.122,.036),(593,619.3,638.6,.122,.044)]
KB=[(412,790,800,.140,.020),(426,780,810,.142,.070),(444,774,818,.150,.098),(465,774,820.5,.156,.100),(480,781,821,.156,.080),(493,791,822.5,.148,.066),(503,798.5,825.5,.141,.056),(511,804,829.5,.136,.047),(516,807,831.4,.133,.042),(522,808.8,831.8,.131,.0415),(530,811.5,831.4,.129,.041),(538,814.6,830.8,.127,.037),(546,817.4,830.6,.125,.0315),(558,819,830.8,.123,.029),(569,819,832.2,.121,.032),(575,818.2,833.8,.120,.037),(580,816.8,833.2,.120,.036),(585,814.6,831,.120,.032),(590,812.4,829.2,.120,.036),(594,811,828.6,.120,.043)]
def kaki(T,pang=2.25):
    T=np.array(T,float); y=py(T[:,0])[::-1]; f=lambda c:PC(y,c[::-1],extrapolate=True); zf,zb,xc,hw=f(pz(T[:,1])),f(pz(T[:,2])),f(T[:,3]),f(T[:,4]); lo,hi=y[0],y[-1]
    yy=np.clip(ys,lo,hi); a,b=zf(yy),zb(yy); c,hd=(a+b)/2,(a-b)/2; X=xc(yy); w=hw(yy)
    def f_(x):
        r=(np.abs((ZZ-c)/hd)**pang+np.abs((x-X)/w)**pang)**(1/pang); q=np.minimum(hd,w); return np.maximum((r-1)*q*.92,np.maximum(lo-YY,YY-hi))
    return f_
fD,fB=kaki(KD),kaki(KB)
def alur(x,p,r,t): return tonjol(p[0],p[1],r,t)
detD=alur(0,((637.3,548),(638,570)),.008,.0045)+alur(0,((630,498),(633,524)),.012,.003)-alur(0,((626,533),(627,540)),.014,.003)-alur(0,((642,532),(642,536)),.012,.003)
detB=alur(0,((827.3,544),(828,570)),.008,.0045)+alur(0,((823,486),(827,508)),.010,.007)+alur(0,((806,492),(814,512)),.012,.003)
def medan_x(x):
    b=mB(x); 
    t=smin(b,fD(x)+detD,.030); t=smin(t,fB(x)+detB,.034)
    if abs(x)<.14: t=smin(t,mH(x),.006+.016/(1+np.exp(-(YY-hy(300))/.018)))
    e=[(812,394.5),(822,400),(829,412),(831.5,428),(832,446)]                                   # tulang ekor
    for (p,q,r0,r1) in [(e[0],e[1],.030,.028),(e[1],e[2],.028,.024),(e[2],e[3],.024,.019),(e[3],e[4],.019,.013)]:
        A_=np.array([pz(p[0]),py(p[1])]);B_=np.array([pz(q[0]),py(q[1])]);E_=B_-A_;u=np.clip(((ZZ-A_[0])*E_[0]+(YY-A_[1])*E_[1])/(E_@E_),0,1);t=smin(t,np.sqrt((ZZ-A_[0]-u*E_[0])**2+(YY-A_[1]-u*E_[1])**2+x*x)-(r0+(r1-r0)*u),.012)
    p_=(ZZ-pz(752))*.97+(YY-py(462))*-.25; t=smin(t,np.sqrt((np.maximum(np.abs(p_)-.045,0))**2+x*x+((ZZ-pz(752))*.25+(YY-py(462))*.97)**2)-.040,.030)
    t=t+.012*np.exp(-(x/.022)**2)*np.exp(-((ZZ-pz(585))/.05)**2-((YY-py(462))/.08)**2)
    t=t+.020*np.exp(-(x/.022)**2)/(1+np.exp((ZZ-pz(812))/.010))/(1+np.exp((YY-py(424))/.02))
    if zs[-1]<.7: return t
    # lubang hidung: koma besar, pinggirnya menonjol, masuk ke dalam dan ke atas
    from scipy.interpolate import CubicSpline as CS
    P_=np.array([(685,489,.0060),(695,497,.0090),(698,510,.0108),(692,522,.0104),(681,528,.0078),(671,526,.0045)],float); tt=np.linspace(0,1,6); Q_=CS(tt,P_)(np.linspace(0,1,36)); n=np.full(ZZ.shape,9.); mk=(ZZ>hz(640))&(YY<hy(455))&(YY>hy(565)); z_,y_=ZZ[mk],YY[mk]; n_=np.full(z_.shape,9.)
    for a,b,r in Q_: n_=np.minimum(n_,np.hypot(z_-hz(a),y_-hy(b))-r)
    n[mk]=n_
    bibir=np.exp(-((n-.0030)/.0055)**2)*.0040; t=t-bibir/(1+np.exp(-(x-.034)/.004))
    dalam=np.maximum(n+np.maximum(.056-x,0)*.42,.020-x); t=-smin(-t,dalam+.0008,.0045) if x>.012 else t
    # celah mulut
    M=[(700,574),(682,578),(660,573),(636,563),(614,552),(597,545)]; m=np.full(ZZ.shape,9.)
    for a,b in zip(M[:-1],M[1:]):
        A_=np.array([hz(a[0]),hy(a[1])]);B_=np.array([hz(b[0]),hy(b[1])]);E_=B_-A_;u=np.clip(((ZZ-A_[0])*E_[0]+(YY-A_[1])*E_[1])/(E_@E_),0,1); m=np.minimum(m,np.hypot(ZZ-A_[0]-u*E_[0],YY-A_[1]-u*E_[1]))
    t=t-.0022*np.exp(-((m-.0062)/.0040)**2)+.0070*np.exp(-(m/.0022)**2)
    # mata: kelopak tebal melingkari bola mata, terbuka berbentuk almond
    cz,cy,cx=hz(501),hy(309),.0700; dz,dy=ZZ-cz,YY-cy; q=np.sqrt(dz**2+dy**2+(x-cx)**2); t=smin(t,q-.0262,.010)
    ca,sa=np.cos(-.50),np.sin(-.50); a1=dz*ca+dy*sa; a2=-dz*sa+dy*ca; at=.0132*np.clip(1-(np.abs(a1+.001)/.0225)**2.0,0,1)**.75; bw=.0100*np.clip(1-(np.abs(a1-.002)/.0225)**2.0,0,1)**.8
    buka=np.where(a2>0,a2-at,-a2-bw); buka=np.where(np.abs(a1)>.0220,.003+np.abs(a1)-.0220,buka)
    if x>.05:
        t=t-.0016*np.exp(-((buka-.0030)/.0022)**2)*(q<.045)+.0016*np.exp(-((buka-.0078)/.0016)**2)*(a2>0)*(q<.045)
        t=-smin(-t,np.maximum(buka,.0205-q) if False else buka,.0012)
    return t
if __name__=='__main__':
    V=np.empty((nx,nz,ny),np.float32)
    for i,x in enumerate(xs): V[i]=medan_x(x)
    # cermin: x<0 memakai nilai |x|
    from skimage.measure import marching_cubes
    H_=1/(1+np.exp(-(ZZ-.62)/.02))*(YY>1.2); V=N.gaussian_filter(V,1.9*sk)*(1-H_)+N.gaussian_filter(V,1.0 if KEP else .7)*H_; v,f,_,_=marching_cubes(V,0,spacing=(h,)*3); v+=[X0,Z0,Y0]; v=v[:,[0,2,1]]
    # potong di x=0 lalu cermin
    import trimesh
    t=trimesh.Trimesh(v,f,process=False); t=trimesh.intersections.slice_mesh_plane(t,[1,0,0],[0,0,0]); v,f=np.array(t.vertices),np.array(t.faces); v[np.abs(v[:,0])<1e-5,0]=0
    m=v*[-1,1,1]; v2=np.vstack([v,m]); f2=np.vstack([f,f[:,::-1]+len(v)]); t=trimesh.Trimesh(np.round(v2,6),f2,process=True); t.merge_vertices(); c=t.split(only_watertight=False); t=max(c,key=lambda c:len(c.faces)) if not KEP else trimesh.util.concatenate([q for q in c if len(q.faces)>400]); trimesh.repair.fix_normals(t)
    if KEP and (t.face_normals*(t.triangles_center*[1,0,0]))[:, 0].sum()<0: t.invert()
    np.savez('/home/claude/zirah/bengkel/horses/'+('kepala.npz' if KEP else 'badan.npz'),v=t.vertices.astype(np.float32),f=t.faces.astype(np.int32)); print(len(t.vertices),len(t.faces),t.is_watertight,t.bounds)
