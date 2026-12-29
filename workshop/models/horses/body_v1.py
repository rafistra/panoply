"""kuda perang 150 cm: siluet samping dari foto (px), lebar dari plat Ellenberger; Z maju, Y atas, meter, lantai Y=0"""
import numpy as np, sys
from scipy import ndimage as N
from scipy.interpolate import RBFInterpolator, PchipInterpolator as PC
S=1.5/224; pz=lambda x:(650-np.asarray(x,float))*S; py=lambda y:(603-np.asarray(y,float))*S
K=1.367e-3*1.0; Zp,Yp=float(pz(556)),float(py(321)); hz=lambda x:Zp+(np.asarray(x,float)-425)*K; hy=lambda y:Yp-(np.asarray(y,float)-212)*K
h=.0035; X0,Z0,Y0=-.0175,-1.24,-.01; nx,nz,ny=106,690,570
xs=X0+np.arange(nx)*h; zs=Z0+np.arange(nz)*h; ys=Y0+np.arange(ny)*h; ZZ,YY=np.meshgrid(zs,ys,indexing='ij')
def poli(P,hal=3):            # poligon mulus -> jarak bertanda 2D (positif di dalam)
    from skimage.draw import polygon2mask
    P=np.asarray(P,float); i=np.arange(len(P)+1); Q=np.vstack([P,P[:1]]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    from scipy.interpolate import CubicSpline
    f=PC(L,Q); q=f(np.linspace(0,L[-1],3000)); m=polygon2mask((nz,ny),(q-[Z0,Y0])/h); d=N.distance_transform_edt(m)-N.distance_transform_edt(~m); return N.gaussian_filter((d-.5*np.sign(d))*h,hal)
def peta(T,s=.02):             # titik kendali (z,y,nilai) -> peta mulus
    T=np.asarray(T,float); f=RBFInterpolator(T[:,:2],T[:,2],kernel='thin_plate_spline',smoothing=s*1e-3); g=f(np.c_[ZZ[::6,::6].ravel(),YY[::6,::6].ravel()]).reshape(ZZ[::6,::6].shape); g=N.zoom(g,(nz/g.shape[0],ny/g.shape[1]),order=1); return N.gaussian_filter(g,5)
def bul(d,R): u=np.clip(d/R,0,1); return np.sqrt(np.clip(1-(1-u)**2,0,1))
def tonjol(a,b,r,t,q=1):           # otot: kapsul lunak pada peta samping, menipis di kedua ujung
    a=np.array([pz(a[0]),py(a[1])]);b=np.array([pz(b[0]),py(b[1])]);e=b-a;L=np.sqrt(e@e)+1e-9;v=((ZZ-a[0])*e[0]+(YY-a[1])*e[1])/L; u=(v-L/2)/(L/2+r); w=((ZZ-a[0])*-e[1]+(YY-a[1])*e[0])/L/r
    if L<.004: return t*np.exp(-(((ZZ-a[0])**2+(YY-a[1])**2)/r**2))
    return t*np.exp(-w**2)*np.clip(1-u**2,0,1)**1.5
def tonjolh(a,b,r,t): to=lambda p:(650-hz(p[0])/S,603-hy(p[1])/S); return tonjol(to(a),to(b),r,t)
# ---------- badan dan leher
B=[(560,319),(570,320.5),(580,325),(590,330),(600,336),(610,344),(620,353.5),(630,363),(640,371),(650,377.5),(660,382),(670,385.5),(680,387.8),(690,388.6),(700,388.3),(710,387.4),(720,386),(730,384),(740,381.8),(750,379.6),(760,378.4),(770,378.4),(780,379.6),(790,382.5),(800,386.5),(810,391.5),(817,398),(822,408),(825.5,422),(826,437),(824,452),(820,465),(812,476),(798,480),(784,474),(774,464),(764,460),(752,463.5),(740,468.5),(728,473),(714,478),(700,481),(685,483),(668,484.3),(650,485.5),(635,487),(620,486),(607,482),(597,476),(590.5,469),(587.5,461),(586,450),(583,438),(577,426),(570,415),(563,402),(557,391),(552,380),(546,368),(541,352),(541,336),(548,325)]
dB=poli([(pz(a),py(b)) for a,b in B])
A=[(555,335,.052),(552,365,.066),(575,335,.045),(570,365,.078),(568,395,.076),(600,350,.05),(595,385,.095),(585,415,.105),(585,440,.128),(620,365,.055),(615,395,.105),(605,425,.155),(600,455,.185),(610,475,.17),(640,382,.055),(640,400,.125),(632,425,.196),(622,450,.226),(630,472,.20),(655,395,.10),(660,415,.19),(660,440,.238),(660,465,.232),(680,400,.16),(685,430,.262),(690,455,.27),(710,400,.185),(715,430,.282),(715,455,.283),(740,395,.19),(742,425,.262),(740,450,.265),(760,392,.215),(762,420,.262),(758,445,.232),(785,395,.215),(785,420,.264),(780,450,.232),(805,402,.18),(805,425,.246),(800,455,.228),(820,410,.11),(818,435,.205),(814,460,.20),(800,474,.20)]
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
def medan(A,ot,d,R):           # penampang elips: mulus melewati garis tengah
    u=N.gaussian_filter(np.clip(halus(d,R),0,2.5),1.2); Ab=np.clip(A,.012,.32)+ot*np.clip(d/.05,0,1)
    def f_(x): r=np.sqrt((x/Ab)**2+u**2)+1e-6; g=np.sqrt((x/Ab**2)**2+(u/R)**2)/r; f=(r-1)/np.maximum(g,2.2); return np.where(u>1,np.maximum(f,(u-1)*R),f)
    return f_
def smin(a,b,k): u=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-u)+a*u-k*u*(1-u)
# ---------- kepala (plat 6)
Hd=[(425,210),(455,219),(477,236),(500,261),(522,286),(547,309),(572,334),(601,363),(630,396),(655,426),(675,451),(690,474),(700,492),(705,515),(705,543),(699,561),(686,576),(665,588),(640,593),(615,593),(598,586),(588,570),(578,556),(560,543),(535,529),(510,516),(488,503),(468,494),(445,489),(420,484),(398,473),(380,455),(368,435),(361,412),(357,388),(356,362),(360,330),(368,290),(382,245),(402,218)]
dH=poli([(hz(a),hy(b)) for a,b in Hd],2)
AH=[(410,240,.058),(450,240,.068),(390,300,.060),(430,290,.080),(480,270,.078),(495,305,.092),(530,315,.076),(400,360,.074),(430,390,.090),(400,430,.066),(440,450,.068),(480,400,.080),(480,460,.058),(530,370,.066),(570,370,.050),(560,430,.052),(520,480,.040),(560,510,.038),(600,400,.045),(620,450,.047),(600,500,.044),(650,460,.046),(680,500,.054),(690,540,.052),(650,530,.054),(640,570,.045),(605,560,.043),(605,580,.032)]
wH=peta([(hz(a),hy(b),c) for a,b,c in AH],.005)
RH=[(450,240,.06),(520,300,.055),(600,370,.040),(670,460,.040),(700,530,.045),(640,590,.030),(560,530,.024),(480,490,.030),(400,460,.045),(360,390,.05),(380,280,.06)]
rH=np.clip(peta([(hz(a),hy(b),c) for a,b,c in RH],.005),.02,.07)
oh=(tonjolh((472,286),(522,290),.013,.011)+tonjolh((480,334),(520,336),.010,.004)     # rongga mata
 +tonjolh((468,250),(470,262),.016,-.009)+tonjolh((510,342),(585,410),.013,.0045)+tonjolh((440,318),(500,345),.008,.004)      # pelipis, tulang pipi
 +tonjolh((420,400),(450,430),.045,.004)+tonjolh((510,436),(596,476),.028,-.002)+tonjolh((590,350),(655,430),.010,-.003)
 +tonjolh((672,498),(700,520),.017,.009)+tonjolh((596,546),(690,572),.0065,-.0055)+tonjolh((610,575),(650,583),.012,.004))
mB=medan(wB,otot,dB,rB); mH=medan(wH,oh,dH,rH)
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
    if abs(x)<.14: t=smin(t,mH(x),.022)
    e=[(812,394.5),(822,400),(829,412),(831.5,428),(832,446)]                                   # tulang ekor
    for (p,q,r0,r1) in [(e[0],e[1],.030,.028),(e[1],e[2],.028,.024),(e[2],e[3],.024,.019),(e[3],e[4],.019,.013)]:
        A_=np.array([pz(p[0]),py(p[1])]);B_=np.array([pz(q[0]),py(q[1])]);E_=B_-A_;u=np.clip(((ZZ-A_[0])*E_[0]+(YY-A_[1])*E_[1])/(E_@E_),0,1);t=smin(t,np.sqrt((ZZ-A_[0]-u*E_[0])**2+(YY-A_[1]-u*E_[1])**2+x*x)-(r0+(r1-r0)*u),.012)
    p_=(ZZ-pz(752))*.97+(YY-py(462))*-.25; t=smin(t,np.sqrt((np.maximum(np.abs(p_)-.045,0))**2+x*x+((ZZ-pz(752))*.25+(YY-py(462))*.97)**2)-.040,.030)
    t=t+.012*np.exp(-(x/.022)**2)*np.exp(-((ZZ-pz(585))/.05)**2-((YY-py(462))/.08)**2)
    t=t+.020*np.exp(-(x/.022)**2)/(1+np.exp((ZZ-pz(812))/.010))/(1+np.exp((YY-py(424))/.02))
    # lubang hidung, sudut mulut
    n=np.sqrt(((ZZ-hz(686)-.25*(YY-hy(512)))/.0115)**2+((YY-hy(512))/.019)**2+((x-.056)/.018)**2)-1; t=smin(t,np.abs(n)*.0+ np.where(n<9,(n-.42)*.0115,9.),.006) if False else np.maximum(t,-(n*.0125+.0008))
    # kelopak: cangkang di sekitar bola mata, dibuka berbentuk almond
    cz,cy,cx=hz(503),hy(309),.0665; dz,dy=ZZ-cz,YY-cy; q=np.sqrt(dz**2+dy**2+(x-cx)**2); t=smin(t,q-.0238,.008)
    ca,sa=np.cos(-.42),np.sin(-.42); a1=dz*ca+dy*sa; a2=-dz*sa+dy*ca; m=np.sqrt((a1/.0185)**2+((a2+.001)/.0118)**2)-1
    if x>.06: t=np.maximum(t,-np.maximum(m*.0115,.0-(q-.0165)*0-1))
    return t
if __name__=='__main__':
    V=np.empty((nx,nz,ny),np.float32)
    for i,x in enumerate(xs): V[i]=medan_x(x)
    # cermin: x<0 memakai nilai |x|
    from skimage.measure import marching_cubes
    H_=1/(1+np.exp(-(ZZ-.62)/.02))*(YY>1.2); V=N.gaussian_filter(V,1.9)*(1-H_)+N.gaussian_filter(V,.7)*H_; v,f,_,_=marching_cubes(V,0,spacing=(h,)*3); v+=[X0,Z0,Y0]; v=v[:,[0,2,1]]
    # potong di x=0 lalu cermin
    import trimesh
    t=trimesh.Trimesh(v,f,process=False); t=trimesh.intersections.slice_mesh_plane(t,[1,0,0],[0,0,0]); v,f=np.array(t.vertices),np.array(t.faces); v[np.abs(v[:,0])<1e-5,0]=0
    m=v*[-1,1,1]; v2=np.vstack([v,m]); f2=np.vstack([f,f[:,::-1]+len(v)]); t=trimesh.Trimesh(np.round(v2,6),f2,process=True); t.merge_vertices(); c=t.split(only_watertight=False); t=max(c,key=lambda c:len(c.faces)); trimesh.repair.fix_normals(t)
    np.savez('/home/claude/zirah/bengkel/horses/badan.npz',v=t.vertices.astype(np.float32),f=t.faces.astype(np.int32)); print(len(t.vertices),len(t.faces),t.is_watertight,t.bounds)
