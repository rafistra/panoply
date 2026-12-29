# lapisan lunak Mamluk: linen, bot, baju rantai, mantel berisi -> mam_a.npy, mam_medan.npz
R_=open('skeleton.py').read(); exec(R_[:R_.index("# ---- sarung tangan rantai")])
import gc; lapis={}; body=trimesh.Trimesh(v,Fb,process=False); aw=wa[Fb].mean(1)>.5
g=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); X,Y,Z=g.X,g.Y,g.Z
d0=bertanda(g,body); eA=tapis(g,body,aw,d0); eT=tapis(g,body,~aw,d0); dl=d0<0; dA=np.where(dl&(eA<eT),d0,eA); dT=np.where(dl&(eT<=eA),d0,eT); del dl,eT
rng=np.random.default_rng(8); no=N.zoom(rng.standard_normal(tuple(a//6+2 for a in g.n)).astype(np.float32),6,order=1)[tuple(slice(0,a) for a in g.n)]; no=g.S(no,.025); no/=no.std(); ang=np.arctan2(X,Z+.01)
bump=lambda y,a,b,h1=.05,h2=.05:ss((y-a)/h1)*ss((b-y)/h2)
rok=lambda y1:ss((yW-Y)/(yW-y1)); slit=lambda y0,lb:np.where(Y<y0,(.004+lb*(y0-Y))-np.abs(X),-1.)
def jatuh(f,y0):
    i=int((y0-g.lo[1])/g.h)+1; f[:,:i]=np.minimum.accumulate(f[:,:i][:,::-1],axis=1)[:,::-1]; return f
kel=lambda off:np.maximum(*[(sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]-off for sg in(1,-1)])
dekat=eA<.09
mg=lambda o,bf:np.where(dekat&(np.abs(X)>.16)&(dA-.0095<bf),kel(o),-1.).astype(np.float32)
# celana sirwal: longgar di paha, dimasukkan ke bot
kk=np.minimum(g.S(g.tutup(dT,.016,.004,1,True),.004),dT+.002)
def pisah(nm,F,gap,own,it=3):   # dorong lapisan luar sampai jarak minimum dari lapisan di bawahnya
    m=list(lapis[nm]); V=m[0].copy(); T=m[2]; q=lambda A,p:N.map_coordinates(A,((p-g.lo)/g.h).T,order=1,mode='nearest'); V0=V.copy(); luar=q(own,V)>-.0035
    for _ in range(it):
        def kur(p): f=q(F,p); G=np.stack([q(F,p+d)-q(F,p-d) for d in np.eye(3)*g.h],1); G/=np.linalg.norm(G,axis=1)[:,None]+1e-9; return G*np.clip(gap-f,0,.006)[:,None],np.clip(gap-f,0,.006)
        D_,b=kur(V); D_[~luar]=0; c=V[T].mean(1); Dc,bc=kur(c); W_=np.zeros(len(V)); 
        for j in range(3):
            k=(bc>b[T[:,j]])&luar[T].all(1); o=np.argsort(bc[k]); i=T[k,j][o]; D_[i]=Dc[k][o]
        V+=D_
    print('  pisah',nm,'digeser maks mm',round(np.linalg.norm(V-V0,axis=1).max()*1000,1),'titik',int((np.linalg.norm(V-V0,axis=1)>1e-4).sum())); m[0]=V; lapis[nm]=tuple(m)
sis=np.arctan2(np.abs(X)-J['knee'][0],Z-J['knee'][2]); gem=.021*bump(Y,yK-.055,yH+.02,.06,.25)
kaki=kk-.0055-gem*(1+.12*no)-bump(Y,yK-.06,yH,.05,.12)*(.0040*np.sin(sis*8+.8*no)+.0018*np.sin(sis*17+no)); kaki=np.maximum(g.S(kaki,.004),.0035-np.abs(X)-.10*ss((Y-(yC-.05))/.03))
jala(g,'sirwal__linen',mx(kaki,-(kaki+.0090),Y-(yH+.075),(yA+.05)-Y),9000)
# bot khuff: tinggi, ujung depannya naik di bawah lutut
fk=np.minimum(g.S(g.tutup(dT,.055,.006,2,True),.008),dT+.001); wf_=ss((yA+.075-Y)/.05); bt=np.minimum(kk,fk)*(1-wf_)+fk*wf_-.0118-.0012*no*ss((Y-yA)/.05); bt=np.minimum(g.S(bt,.004),kaki*0+kk-.0085)
tk=(Y-yA)/(yK-yA); axx=lambda i:J['ankle'][i]+(J['knee'][i]-J['ankle'][i])*tk; ph=np.arctan2(np.abs(X)-axx(0),Z-axx(2)); at_=Y-(yK-.085+.045*np.maximum(np.cos(ph),0)**2)
kf_=kaki.astype(np.float32); jala(g,'khuff__kuning',mx(bt,-(bt+.0090),at_,yF-.004-Y),7000)
jala(g,'khuff__kulit',mn(mx(bt-.0024,-(bt+.0065),np.abs(at_+.006)-.0050),mx(bt-.0022,-(bt+.012),Y-(yF+.006),yF-.008-Y),mx(bt-.0024,-(bt+.0065),np.abs(np.abs(ph)-1.57)*.05-.0027,at_,(yF+.01)-Y)),5200)
pisah('khuff__kuning',kf_,.0015,bt); del fk,wf_,bt,tk,ph,at_,sis,gem,kaki; gc.collect()
# badan pakaian atas
tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.106*k),.060,.004,2,True),.010),g.S(dT,.006)+.008); rk=g.tutup(np.maximum(dT,Y-(yH+.03)),.14,.012,3,True)
celah=lambda w:w*ss((-.335*k-Y)/.08)-eA
q_=np.minimum(np.maximum(tT-.0055-.0012*no,celah(.030)),g.S(dA,.004)-.0050-.0010*no); kr=lambda a:Y-(a*k-.16*np.clip(Z,-.06,.10))
jala(g,'qamis__linen',mx(q_,-(q_+.0090),kr(-.112),(yC-.10)-Y,mg(-.004,tT),np.where(np.abs(X)<.12,slit(yC-.03,.05),-1.)),9000)
hemR=yK+.045*k; bd=np.minimum(tT,rk+.002)-.0105-.022*rok(hemR)*(1+.10*no); bd=jatuh(bd,yH+.02); bd=np.maximum(bd,celah(.043)).astype(np.float32); ln=g.S(dA,.004)-.0095; gb=g.S(np.minimum(bd,ln),.005); gb=np.minimum(gb,np.minimum(bd,ln)+.002)
lip=np.clip(.0012+.0012*no+.0018*np.sin(ang*15+1.5*no)*ss((yW-Y)/.25),0,.005); hb=gb-.0040-lip
jala(g,'zirh__rantai',mx(hb,-(hb+.0095),kr(-.140),hemR-Y,mg(-.012,bd),np.where(np.abs(X)<.12,slit(yC-.07,.055),-1.)),15000); _b=np.minimum(np.where(np.abs(X)<.12,np.maximum(q_,slit(yC-.03,.05)),q_),kf_); pisah('qamis__linen',d0,.0015,q_); pisah('zirh__rantai',_b.astype(np.float32),.0022,hb); del _b,q_,rk,gb,ln; gc.collect()
# mantel berisi: menutup sampai di atas lutut, rantainya tersisa di bawah dan di pergelangan
hemQ=yK+.150*k; lg=hb-.0085-.0010*no; pj=rok(hemQ); no2=g.S(no,.06); no2/=no2.std(); cb=np.minimum(g.S(np.minimum(hb,np.maximum(bd-.004-lip,-1)),.007),hb+.001)-.0095-.010*pj-pj**.8*(.0060*np.sin(ang*10+.9*no2)+.0025*np.sin(ang*21+no2)); cb=np.minimum(cb,hb-.0065)
cb=np.where(Y<yW,np.maximum(cb,.052*ss((-.335*k-Y)/.08)-eA),np.maximum(cb,.047*ss((-.335*k-Y)/.08)-np.where((np.abs(X)<.18)&(dA-.0095>bd),eA,9)))
cb=cb.astype(np.float32); buka=np.where(np.abs(X)<.16,slit(yC-.05,.050),-1.); sl=mg(-.115,bd); kq=kr(-.128)
jala(g,'qaba__lapis',mx(cb,-(cb+.0095),kq,hemQ-Y,sl,buka),17000); pisah('qaba__lapis',hb.astype(np.float32),.0018,cb)
def tekan(nm,F,gap,it=8):   # tarik lapisan dalam yang keluar dari mantel di daerah yang tertutup mantel
    m=list(lapis[nm]); V=m[0].copy(); q=lambda A,p:N.map_coordinates(A,((p-g.lo)/g.h).T,order=1,mode='nearest'); kk_=(np.abs(V[:,0])>.12)&(np.abs(V[:,0])<.215)&(V[:,1]<-.20)&(V[:,1]>-.46); n=0
    for _ in range(it): f=q(F,V); G=np.stack([q(F,V+d)-q(F,V-d) for d in np.eye(3)*g.h],1); G/=np.linalg.norm(G,axis=1)[:,None]+1e-9; b=np.where(kk_,np.clip(f+gap,0,.006),0); n=max(n,int((b>0).sum())); V-=G*b[:,None]
    print('  tekan',nm,n); m[0]=V; lapis[nm]=tuple(m)
tekan('zirh__rantai',cb,.0035); tekan('qamis__linen',cb,.0060)
# pita emas: tiraz di lengan atas, tepi mantel, dan tepi lengan
S0,E0=J['shoulder'],J['elbow']; f1=(E0-S0)/np.linalg.norm(E0-S0); L1=np.linalg.norm(E0-S0); su=np.minimum(*[((sg*X-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2])*1. if sg>0 else ((-X-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2]) for sg in(1,-1)])
su=np.where(X>0,(X-S0[0])*f1[0],(-X-S0[0])*f1[0])+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2]; ln_=np.where((np.abs(X)>.175)&(eA<.034)&(eA-.010<dT),0.,.05)
kl=mx(cb-.0014,-(cb+.0075))
jala(g,'qaba__tiraz',mn(mx(kl,np.abs(su-.62*L1)-.0190+ln_),mx(kl,np.abs(hemQ+.012-Y)-.0095,np.where(np.abs(X)<.16,buka,-1.)),mx(kl,np.where(ln_<.01,np.abs(sl+.011)-.0085,.05)),mx(kl,np.abs(kq+.007)-.0065)),9000)
pisah('qaba__tiraz',cb,.0008,cb-.0014)
hit=np.maximum(cb,kq).astype(np.float32); np.savez_compressed('mam_medan.npz',hit=hit,lo=g.lo,h=g.h,yW=yW,yH=yH,yK=yK,yF=yF)
np.save('mam_a.npy',np.array(lapis,dtype=object),allow_pickle=True)
