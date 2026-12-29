# badan dua bagian (nimai-do) dari bilah kiritsuke: atas depan 3, atas belakang 4, bawah 5 tingkat; kusazuri kulit 7 panel x 5 tingkat; tali pinggang -> badan.npy
from toolkit import *
exec(pinjam('body.py',sampai='# ================= suneate')); D=muat('kaki.npy'); arah=lambda p:np.stack([np.sin(p),0*p,np.cos(p)],-1)
exec(pinjam('body.py',dari='# ================= badan zirah',sampai='cp=np.array([0,-.45,-.02])'))
_ks=np.linspace(-np.pi,np.pi,200); _q=Sdo(_ks,-.50+0*_ks,.004); print('keliling badan cm',round(np.linalg.norm(np.diff(_q,axis=0),axis=1).sum()*100,1))
rd=lambda Q:(Q-np.array([0,-.45,-.02]))*[1,0,1]
YS,YB2=-.418,-.608       # ketiak dan tepi bawah
def lebar_atas(y,dep): return np.interp(-np.asarray(y,float),*(([.29,.34,.385,.418],[.122,.128,.142,.166]) if dep else ([.21,.30,.37,.418],[.118,.132,.146,.166])))
def Sbag(dep,y0,y1,penuh):
    yy=np.linspace(y0,y1,30); mk_=W(91) if dep else W(90)
    if penuh: T0,T1=(lambda y:np.full(np.shape(y),-W(95.) if dep else W(89.))),(lambda y:np.full(np.shape(y),W(87.5) if dep else W(269.)))
    else:
        t=np.minimum(sudut(lebar_atas(yy,dep),yy,dep),W(88)); f=lambda y:np.interp(-np.asarray(y,float),-yy,t); T0,T1=((lambda y:-f(y)),(lambda y:f(y))) if dep else ((lambda y:np.pi-f(y)),(lambda y:np.pi+f(y)))
    of=.0034 if dep and penuh else 0.
    def S(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=y0+(y1-y0)*v; A,B=T0(y),T1(y); t=A+(B-A)*(a+1)/2; return Sdo(t,y,of*ss((-t-W(78))/W(8)) if dep and penuh else 0.)
    return S
BG=[]
for dep,y0,n in((True,-.300,3),(False,-.214,4)):
    S=Sbag(dep,y0,YS-.013,False); H=np.linspace(0,1,n+1); bilah(K,'do',S,H,rd,nu=21,kolom=np.linspace(-.82,.82,7 if dep else 7),bawah=False,tumpuk=.0040)
    us=np.linspace(-1,1,61); q,_=tata(S,us,us*0+.0,.0052,rd); q=q[np.abs(q[:,0])<.0725]; K.pipa('do__emas',q,.0030,ns=6)                      # tepi atas maki-e emas
    for s_ in(-1,1): v_=np.linspace(0,1.,14); q,_=tata(S,s_*1.,v_,.0030,rd); K.pipa('do__tepi_lak',q,.0034,ns=6)
    BG.append((dep,S,H))
for dep in(True,False):
    S=Sbag(dep,YS,YB2,True); H=np.linspace(0,1,6); bilah(K,'do',S,H,rd,nu=37,kolom=np.linspace(-.90,.90,11),tumpuk=.0040)
    for s_ in(-1,1): v_=np.linspace(0,1.,14); q,_=tata(S,s_*1.,v_,.0030,rd); K.pipa('do__tepi_lak',q,.0032,ns=6)
# tali yang menyeberang dari bilah dada dan punggung ke bilah pinggang
for dep,S,H in BG:
    t=1-H[-2]; Wd=np.linalg.norm(S(1.,1.)-S(-1.,1.))/2*1.15; yt_=lambda v:(-.300 if dep else -.214)+(YS-.013-(-.300 if dep else -.214))*v
    for c in np.linspace(-.78,.78,6):
        for s_ in(-1,1):
            v0=H[-2]+t*.42; q0,n0=tata(S,c+s_*.0040/Wd,v0,.0058,rd); th_=np.arctan2(q0[0],q0[2]+.02); q1=Sdo(th_,YS-.001,.0088 if not dep else .0088); q2=Sdo(th_,YS-.0100,.0070); K.pipa('do__tali_hitam',np.array([q0,q1,q2]),.0022,ns=3); biji(K,'do__tali_hitam',q0,.0026)
# engsel besi di sisi kiri pemakai
for y in np.linspace(YS-.022,YB2+.020,5):
    for j in(-1,0,1): s_=y+j*.0085+np.array([-.0038,.0038]); K.pipa('do__besi_gelap',Sdo(W(88.3)+0*s_,s_,.0058),.0042,ns=8)
    for t in(82.5,94.): K.bola('do__besi_gelap',Sdo(W(t),y,.0052),.0026,(1,1,1),0)
# tali penutup di sisi kanan (hikiawase)
for y in(YS-.030,-.515):
    q=Sdo(-np.linspace(W(76),W(108),9),y+0*np.arange(9),.0118); K.pipa('do__tali_hitam',q,.0026,ns=6)
    for t in(W(76),W(108)): K.bola('do__besi_gelap',Sdo(-t,y,.0085),.0046,(1,1,1),1)
simpul(K,'do__tali_hitam',Sdo(-W(84),YS-.030,.0125),[-.97,0,.2],[0,1,0],.026,.0024,1.,6)
# ---- pelat bahu (watagami) bertepi emas ----
exec(pinjam('body.py',dari='Fa=N.gaussian_filter(jb,1.)',sampai='# dua ruas berengsel',ganti=[('fzd(-.336)','fzd(-.318)')]))
pm=W(118); us=np.linspace(ph_[0],ph_[-1],34); vs=np.linspace(-1,1,6); KW.lembar('do__lak',Sw,us,vs,0.,.0030,rw); A_,V_=tepian(Sw,us,vs); q,_=tata(Sw,A_,V_,.0018,rw); KW.pipa('do__emas',q,.0024,True,ns=6)
z_=lambda x,y,o=0.:Sdo(sudut(np.array([x]),np.array([y]))[0],y,o)
for dx in(-.012,.012):
    a=z_(XT+dx,-.352,.0082); q,_=tata(Sw,ph_[0]+W(9),dx/XL,.0055,rw); KW.pipa('do__tali_hitam',np.array([q+[0,0,-.003],q+[0,0,.0010],(q+a)/2+[0,0,.0036],a]),.0028,ns=5); KW.bola('do__emas',a,.0044,(1,1,1),1)
simpul(KW,'do__tali_hitam',z_(XT,-.352,.0100),[.25,0,1],[0,1,0],.019,.0025,.8,6)
for n,L in KW.Z.items():
    for m in L: K.Z.setdefault(n,[]).extend([m,(m[0]*mir,m[1]*mir,np.asarray(m[2])[:,::-1],m[3],m[4])])
# ================= kusazuri: 7 panel x 5 tingkat, tinggi 23 cm =================
exec(pinjam('body.py',dari='# ================= rok kusazuri',sampai='def Slk(p,v)',ganti=[('Dh=K.hasil()','Dh=D'),('-.655,-.955','-.655,-.885'),('for j in range(9)','for j in range(7)'),('W(40*j)','W(360/7*j)'),('.0610,.0705','.0760,.0880'),('W(17.5)','W(22.5)'),('.0105*abs(a_)**2.2','.0190*abs(a_)**2.'),('.0105*np.abs(a)**2.2','.0190*np.abs(a)**2.'),
 ("tirai(K,'do',S,np.linspace(0,1,7),rr,nu=9,kolom=(-.46,0,.46),tindih=.12,mimi=.92,silang=2,teb=.0022,tumpuk=.0052,rm=.0030)","bilah(K,'do',S,np.linspace(0,1,6),rr,nu=11,kolom=(-.80,-.40,0,.40,.80),teb=.0022,tumpuk=.0050)"),('(-.92,-.35,.35,.92)','(-.88,-.42,.42,.88)'),('W(14.5)','W(18.5)'),("'do__tali_moegi' if abs(a)>.5 else 'do__tali_nila'","'do__tali_hitam'"),('do__tali_nila','do__tali_hitam')]))
exec(pinjam('body.py',dari='def Slk(p,v)',sampai='# ================= selempang',ganti=[('do__kulit_asap','do__kulit_hitam')]))
# ================= tali pinggang kain putih (uwa-obi), seperti di potret =================
def Sob(p,v): p,v=np.broadcast_arrays(np.asarray(p,float),np.asarray(v,float)); return Sdo(p,-.556-.030*v,.0112+.0022*np.sin(np.pi*v)+.0007*np.sin(v*19+2*np.sin(p*2)))
K.lembar('obi__kain_putih',Sob,np.linspace(-np.pi,np.pi,65),np.linspace(0,1,6),0.,.0022,rd)
t0=W(-20); c=Sdo(t0,-.571,.0150); d=u_(c-[0,c[1],-.02]); K.bola('obi__kain_putih',c,.0130,(1.25,1.,.8),2); tx=np.array([d[2],0,-d[0]])
for sg in(1,-1):
    s=np.linspace(0,1,15); q=c+np.outer(np.sin(np.pi*s)*.046,sg*tx)+np.outer(np.sin(2*np.pi*s)*.014-np.sin(np.pi*s)*.010,[0,1,0])+np.outer(.001+.004*np.sin(np.pi*s)-.006*s*(1-s),d); K.isi('obi__kain_putih',[Sj.pita(q,np.cross(np.gradient(q,axis=0),d),.0026,.0085)])
    s=np.linspace(0,1,14); q=c+np.outer(s*.026,sg*tx)-np.outer(s**1.05*.088,[0,1,0])+np.outer(.002+.010*s,d); K.isi('obi__kain_putih',[Sj.pita(q,tx,.0024,.0090+.0*s[0])])
Dk={n:m for n,m in K.hasil().items()}; simpan('badan.npy',Dk); jumlah(Dk); np.savez(SINI+'do_tabel.npz',yo=yo,AX=AX,ZF=ZF,ZB=ZB)
