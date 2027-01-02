# helm berbulu dengan kuncir, pelat dahi beralis, tiang hiasan, telinga kecil, pelindung leher merah -> helm.npy
from toolkit import *
H=Helm(ax=.110,azf=.122,azb=.126,yp=.186); k=H.K; t6=np.linspace(0,2*np.pi,73)[:-1]; fs=np.linspace(0,W(89.3),20); k.tambah('kabuto_batok__bulu',putar_jala(H.B(t6[:,None],fs[None])+u_(H.luar(H.B(t6[:,None],fs[None])))*(.0035+.0012*np.sin(t6*23)[:,None,None]),H.luar)); k.tambah('kabuto_batok__lak',putar_jala(H.B(t6[:,None],fs[None],-.0026),lambda Q:-H.luar(Q)))
SL=lambda a,v:H.B(a,0*np.asarray(a,float))*[1,0,1]+np.stack(np.broadcast_arrays(0.,.050-(.050-H.yb)*np.asarray(v,float),0.*np.asarray(a,float)),-1); rs=lambda Q:(Q-H.C)*[1,0,1]; a=np.linspace(0,2*np.pi,73); k.lembar('kabuto_batok__lak_merah',SL,a,np.linspace(0,1,4),.0005,.0024,rs)
rn=np.random.default_rng(2); G=[]; kn=np.array([0,.100,-.137])      # bulu disisir ke belakang menuju kuncir
for i in range(430):
    t=rn.uniform(-np.pi,np.pi); f=np.arcsin(rn.uniform(.03,.985)); p=H.B(t,f,.004); s=np.linspace(0,1,6); L_=rn.uniform(.030,.055); d=u_(kn-p); q=p+np.outer(s*L_,d); dr=q-H.C; tt=np.arctan2(dr[:,0],dr[:,2]); ff=np.arcsin(np.clip(dr[:,1]/H.ay,0.02,.995)); b=H.B(tt,ff,.0045); q=b+u_(b-H.C)*(.0012+.0075*s**1.5*rn.uniform(.3,1.))[:,None]; G.append(q)
helai(k,'kabuto_batok__bulu',G,.0036); G=[]
b0=H.B(np.pi,np.arcsin((kn[1]-H.C[1])/H.ay),.002); ax_=u_(np.array([0,.34,-1.])); e1=np.array([1.,0,0]); e2=np.cross(ax_,e1); k.pipa('kabuto_hias__bulu',np.array([b0-ax_*.008,b0+ax_*.012,b0+ax_*.026]),[.028,.019,.0125],ns=14); r=np.linspace(0,4*2*np.pi,80); k.pipa('kabuto_hias__emas_tua',b0+np.outer(.024+.0022*r/(2*np.pi)*.9,ax_)+np.outer(np.cos(r)*.0138,e1)+np.outer(np.sin(r)*.0138,e2),.0016,ns=5)
for i in range(150):
    th=rn.uniform(0,2*np.pi); R=np.sqrt(rn.random()); s=np.linspace(0,1,7); L_=rn.uniform(.060,.092); d=np.cos(th)*e1+np.sin(th)*e2; G.append(b0+np.outer(.026+s*L_,ax_)+np.outer(R*(.0115+.040*s**1.4),d)-np.outer(.014*s**2,[0,1,0]))
helai(k,'kabuto_hias__bulu',G,.0034)
# pelat dahi beralis dan berkerut
def Sd(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=a*W(50); y=.118-.092*v-.010*(1-a**2)*v*0; q=H.B(t,0*t,.011+.010*v+.004*(1-v)); x=q[...,0]; n=np.stack([np.sin(t),0*t,np.cos(t)],-1); u=np.abs(x); ya=.058+.020*np.sin(np.clip((u-.012)/.055,0,1)*np.pi)-.30*np.clip(u-.045,0,1); o=.0070*np.exp(-((y-ya)/.0055)**2)*ss((u-.009)/.008)*ss((.076-u)/.012); o=o+.0035*np.exp(-((y-.088-.25*u)/.006)**2)*ss((.045-u)/.02)+.0045*np.exp(-(x/.009)**2-((y-.050)/.022)**2); return q*[1,0,1]+n*o[...,None]+np.stack([0*y,y,0*y],-1)
us=np.linspace(-1,1,57); vs=np.linspace(0,1,35); k.lembar('kabuto_visor__besi_dahi',Sd,us,vs,0.,.0022,rs); A_,V_=tepian(Sd,us,vs); q,_=tata(Sd,A_,V_,.0011,rs); k.pipa('kabuto_visor__besi_dahi',q,.0022,True,ns=6)
def tiang(p,h,w,nn): u=u_(np.array([nn[2],0,-nn[0]])); P_=[p+u*(sa*w)+nn*(sb*w*.55)+np.array([0,y,0]) for y in(0,h) for sa,sb in((-1,-1),(1,-1),(1,1),(-1,1))]; P_=np.array(P_); F=[[0,1,2],[0,2,3],[4,6,5],[4,7,6]]+[x for i in range(4) for x in([i,(i+1)%4,4+(i+1)%4],[i,4+(i+1)%4,4+i])]; V=P_[np.array(F)].reshape(-1,3); n=u_(np.cross(V[1::3]-V[::3],V[2::3]-V[::3])); c=P_.mean(0); s=np.sign((n*(V.reshape(-1,3,3).mean(1)-c)).sum(1)); f=np.arange(len(V)).reshape(-1,3); f[s<0]=f[s<0][:,::-1]; k.tambah('kabuto_tanduk__besi_dahi',(V,np.repeat(n*s[:,None],3,0),f))
q=Sd(np.array(0.),np.array(.42)); tiang(q+[0,0,.005],.072,.0080,np.array([0,0,1.]))
for sg in(1,-1): q=H.B(W(sg*78),W(20),.006); n=u_((q-H.C)*[1,0,1]); tiang(q,.032,.0055,n)
H.leher(lambda k_,nm,S,n,r:sisik(k_,nm,S,n,r,['odoshi_tosca']*4+['lak_merah'],nu=49,tepi='tepi_merah',mimi='tali_tosca'),5,lebar=.196,turun=.110,buka_=58,belakang=.010,depan=.140,y=.0,pang=.85)
# telinga kecil dengan bulatan emas
for sg in(1,-1):
    E=H.SS(-sg*1.,np.array(.10)); n=u_(np.array([sg*.55,.05,1.])); u=u_(np.cross([0,1,0],n)*1.); w=np.cross(n,u); r=np.linspace(0,2*np.pi,25); o=E+np.array([sg*.010,.006,.006]); k.isi('kabuto_fukigaeshi__lak_merah',list(lembar(lambda a,v:o+(np.asarray(v)[...,None]*(np.cos(a)[...,None]*u*.021+np.sin(a)[...,None]*w*.027))+n*(.006*np.asarray(v)**2)[...,None],r,np.linspace(.01,1,5),0.,.0026,lambda Q:n+0*Q))); k.pipa('kabuto_fukigaeshi__tepi_merah',o+n*.0075+np.outer(np.cos(r[:-1])*.021,u)+np.outer(np.sin(r[:-1])*.027,w),.0024,True,ns=6); k.isi('kabuto_fukigaeshi__emas_tua',list(lembar(lambda a,v:o+n*.0065+.0115*np.asarray(v)[...,None]*(np.cos(a)[...,None]*u+np.sin(a)[...,None]*w),r,np.linspace(.01,1,3),0.,.0020,lambda Q:n+0*Q)))
H.dalam('kain_kyahan'); H.dagu(np.concatenate([titik({'m':MANEKIN['manekin']},.003),titik(saring(muat('topeng.npy'),'menpo__topeng'),.003)]),'kain_krem',.0070)
D=H.hasil(); simpan('helm.npy',D); jumlah(D)
