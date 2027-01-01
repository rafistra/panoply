# senjata Jepang bersama: pedang gantung (tachi), pedang terselip (uchigatana/katana), naginata, tombak. Dijalankan dengan exec sesudah toolkit.py
K=Kaku(); exec(pinjam('weapons.py',[('W=np.radians; K=Kaku()','W=np.radians')],sampai='TS={}'))
def _pedang(nm,L,LT,sori,tsuba,ganti):      # jala pedang dalam sarungnya di ruang sendiri (y: gagang ke ujung). ganti: nama bahan asal -> bahan paket
    global K; s=K; K=Kaku(); tk=pedang(nm,L,LT,sori,tsuba); sarung(nm,tk,L,False); k=K; K=s; return {nm+'__'+ganti.get(n.split('__')[1],n.split('__')[1]):m for n,m in k.hasil().items() if not n.endswith('__baja')},tk,k
def lengan_siaga(JL,BB,sk,sa=None):      # titik lengan pada sikap siaga, supaya sarung pedang tidak menyentuhnya
    PO={**sk,**(sa or {})}; o=[posekan(n,tuple(JL[n][:3]),PO,bobot_untuk(n,JL[n],BB[n]) if isinstance(BB[n],str) else BB[n])[0] for n in BB if n in JL]+[posekan('tangan',MANEKIN['tangan'],PO,BOBOT_M['tangan'])[0]]; q=np.concatenate(o); return q[np.abs(q[:,0])>.17]
def tachi(JL,LN,nm='tachi',L=.70,LT=.24,sori=.022,tsuba=.0385,ganti={},tali='tali_hitam',sabuk=(.150,-.560),y0=-.600,z0=.030,a=(.095,.300),hias='emas',pit=(4,10,16,22,28),yaw=range(-14,15,4),mentah=None):
    """digantung di pinggul kiri dengan dua tali, mata bilah ke bawah. JL = semua yang sudah terpasang, LN = titik lengan pada sikap siaga"""
    M,tk=mentah or _pedang(nm,L,LT,sori,tsuba,ganti)[:2]; k=Kaku()
    for x in a: k.isi(nm+'__'+hias,batang(tk,[x-.012,x-.011,x+.011,x+.012],[.0206,.0218,.0214,.0202],[.0134,.0146,.0143,.0131],16))
    A=np.concatenate([m[0][::3] for m in M.values()]); Q=titik(JL,.005); Q=Q[(Q[:,0]>0)&(Q[:,1]<-.35)&(Q[:,1]>-1.15)]; kt=cKDTree(Q); ka=cKDTree(LN); best=None
    for yw in yaw:
        for pt in pit:
            dr=np.array([np.sin(W(yw))*np.cos(W(pt)),-np.sin(W(pt)),-np.cos(W(yw))*np.cos(W(pt))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([up,dr,np.cross(up,dr)],1)
            for x in np.arange(.15,.36,.004):
                T_=np.array([x,y0,z0])-R@tk(np.array(.12)); q=A@R.T+T_; d=kt.query(q,distance_upper_bound=.05)[0]
                if d.min()>.004 and (q[:,0]>.10).all(): break
            else: continue
            dl=np.minimum(ka.query(q,distance_upper_bound=.2)[0],.2).min(); n_=x+max(0,.012-dl)*20+abs(pt-12)*.0008
            if best is None or n_<best[0]: best=(n_,yw,pt,x,R,T_,dl)
    _,yw,pt,x,R,T_,dl=best; print(nm,'yaw',yw,'pitch',pt,'x',round(x,3),'jarak lengan mm',round(dl*1000,1)); sb=titik({n:m for n,m in JL.items() if n.startswith(('obi','do__','sabuk'))},.004); sb=sb[sb[:,0]>.05]; kd=cKDTree(sb)
    o={n:(m[0]@R.T+T_,m[1]@R.T,m[2]) for L_ in(M,k.hasil()) for n,m in L_.items()}; k2=Kaku()
    for x in a:
        c=R@tk(np.array(x),.0225,0.)+T_; s0=sb[kd.query([sabuk[0],sabuk[1],min(max(c[2],-.10),.10)])[1]]; s0=s0+u_(s0*[1,0,1])*.003; k2.pipa(nm+'__'+tali,Cs([0,1,2],np.array([s0,(s0+c)/2+[.004,-.006,0],c]))(np.linspace(0,2,14)),.0030,ns=6); k2.bola(nm+'__'+tali,s0,.0052,(1,1,1),1); k2.pipa(nm+'__'+hias,np.array([c-[0,.004,0],c+[0,.003,0]]),.0040,ns=8)
    for n,m in k2.hasil().items(): o[n]=sambung([o[n],m[:3]]) if n in o else m[:3]
    o2={}
    for n,m in M.items(): pass
    return {n:tuple(m[:3]) for n,m in (o|{}).items()}
def selip(JL,LN,T,nm='katana',L=.62,LT=.225,sori=.014,tsuba=.0375,ganti={},ikat='obi__kain_putih',titik0=(.140,-.545,.085),yaw=(25,35,45,55),pit=(8,14,20,26),maju=.10,lebar=.016,masuk=0.,hal=None,jarak=.0030):
    """diselipkan di sabuk dengan mata bilah ke atas; sepotong sabuk melintas di atas sarungnya. maju = bagian sarung (m dari gagang) yang berada di sabuk"""
    M,tk,_=_pedang(nm,L,LT,sori,tsuba,ganti); A=np.concatenate([m[0][::3] for m in M.values()]); Q=titik(JL if hal is None else hal,.005); Q=Q[(Q[:,1]<-.35)&(Q[:,1]>-1.15)&(Q[:,0]>-.15)]; kt=cKDTree(Q); ka=cKDTree(LN); best=None; out=u_(np.array([titik0[0],0,titik0[2]+.02])); tb=tabel_luar(Q,-.34,-1.16,120,110)
    for yw in yaw:
        for pt in pit:
            dr=np.array([np.sin(W(yw))*np.cos(W(pt)),-np.sin(W(pt)),-np.cos(W(yw))*np.cos(W(pt))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([-up,dr,np.cross(-up,dr)],1); B0=A@R.T-R@tk(np.array(maju))+np.array(titik0)
            for g_ in np.arange(-.03,.16,.003):
                q=B0+out*g_
                if kt.query(q,distance_upper_bound=.05)[0].min()<jarak: continue
                k=(q[:,1]<-.36)&(q[:,1]>-1.14)
                if (np.hypot(q[k,0],q[k,2]+.02)>tb(q[k,1],np.arctan2(q[k,0],q[k,2]+.02))-.001).all(): break
            else: continue
            dl=np.minimum(ka.query(q,distance_upper_bound=.2)[0],.2).min(); n_=g_+max(0,.010-dl)*20+abs(pt-14)*.0006
            if best is None or n_<best[0]: best=(n_,yw,pt,g_,R,np.array(titik0)+out*g_-R@tk(np.array(maju)),dl)
    _,yw,pt,g_,R,T_,dl=best; print(nm,'terselip yaw',yw,'pitch',pt,'keluar mm',round(g_*1000),'jarak lengan mm',round(dl*1000,1)); o={n:(m[0]@R.T+T_,m[1]@R.T,m[2]) for n,m in M.items()}
    c=tk(np.array(maju))@R.T+T_; t0=np.arctan2(c[0],c[2]+.02); S_=np.concatenate([tk(np.linspace(maju-.03,maju+.03,9),.0210*np.cos(x),.0140*np.sin(x)) for x in np.linspace(0,2*np.pi,15)[:-1]])@R.T+T_; ob=Q[np.abs(Q[:,1]-c[1])<.016]; kt2=np.concatenate([ob,S_[np.abs(S_[:,1]-c[1])<.016]])[:,[0,2]]
    from scipy.spatial import ConvexHull; H_=kt2[ConvexHull(kt2).vertices]; cl=np.vstack([H_,H_[:1]]); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(cl,axis=0),axis=1))]; x=np.linspace(0,s_[-1],400)[:-1]; C_=np.stack([np.interp(x,s_,cl[:,i]) for i in(0,1)],1); th=np.arctan2(C_[:,0],C_[:,1]+.02); d=(th-t0+np.pi)%(2*np.pi)-np.pi; i=np.argsort(d); d,C_=d[i],C_[i]; rC=np.hypot(C_[:,0],C_[:,1]+.02); ro=tb(c[1]+0*d,t0+d)+.0010; k=np.abs(d)<.95; w=ss((.95-np.abs(d[k]))/.35); r=rC[k]*w+ro[k]*(1-w)+.0022; q=np.stack([r*np.sin(t0+d[k]),c[1]+0*r,-.02+r*np.cos(t0+d[k])],1)[::3]; K2=Kaku(); K2.isi(ikat,[Sj.pita(q,[0,1,0],.0024,lebar)]); o['_ikat']=K2.hasil()[ikat][:3]; return o
def tongkat(k,nm,YP,YU,r,kayu='lak',n=30,w1=None): k.loft(nm+'__'+kayu,np.linspace(YP,YU,n),0.,np.interp(np.linspace(0,1,n),[0,.05,1],[r*.85,r,r*.94]),(w1 or 1.)*np.interp(np.linspace(0,1,n),[0,.05,1],[r*.85,r,r*.94]),nj=16)
def bilah_naginata(k,nm,yb,L=.45,lebar=.017,lengkung_=.045,besi='baja',tb=.0042):      # bilah lengkung bermata satu, mata ke +x (depan)
    t=np.r_[np.linspace(0,.86,26),np.linspace(.88,1,9)]; w=np.interp(t,[0,.12,.55,.80,.93,1],[.0120,.0125,.0150,.0190,.0140,.0004])*lebar/.017; x0=-lengkung_*t**2.2+.012*np.sin(np.pi*t)*.4; y=yb+L*t; th=tb*np.clip(1-.45*t,.1,1)*np.clip((1-t)/.05,.05,1)**.5
    P_=[np.stack([x0+w,y,0*t],1),np.stack([x0-w*.15,y,th],1),np.stack([x0-w*.85,y,th*.8],1),np.stack([x0-w,y,0*t],1),np.stack([x0-w*.85,y,-th*.8],1),np.stack([x0-w*.15,y,-th],1)]; c=np.stack([x0-w*.3,y,0*t],1)
    for i in range(6): S=np.stack([P_[i],P_[(i+1)%6]],1); m=kisi(S); k.tambah(nm+'__'+besi,m if (m[1].reshape(S.shape)*(S-c[:,None])).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
def cincin(k,nm,y,r,h,tb=.0022,nj=18): k.loft(nm,np.array([y-h/2-.0005,y-h/2,y+h/2,y+h/2+.0005]),0.,np.array([r-.001,r+tb,r+tb,r-.001]),np.array([r-.001,r+tb,r+tb,r-.001]),nj=nj)
def lilit(k,nm,y0,y1,r,pit=.0045,rt=.0016): y=np.linspace(y0,y1,int((y1-y0)/pit*10)+1); a=(y-y0)/pit*2*np.pi; k.pipa(nm,np.stack([(r+rt*.5)*np.cos(a),y,(r+rt*.5)*np.sin(a)],1),rt,ns=4)
