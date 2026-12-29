# katana, wakizashi, sarung, selempang yang menahannya -> senjata.npy, placement.json
from toolkit import *
from scipy.spatial import ConvexHull
W=np.radians; K=Kaku()
def lengkung(R,L):
    def titik(s,x=0.,z=0.): s=np.asarray(s,float); a=(s-L*.5)/R; a0=-L*.5/R; return np.stack([R*(np.cos(a0)-np.cos(a))+x*np.cos(a),R*(np.sin(a)-np.sin(a0))-x*np.sin(-a)*-1*0+x*np.sin(a)*-1+0*a,0*a+z],-1)
    return titik
def batang(tk,s,w,t,nj=16,pang=2.2):   # penampang superelips menyusuri lengkung
    s=np.asarray(s,float); w,t=[np.broadcast_to(np.asarray(q,float),s.shape) for q in(w,t)]; a=np.arange(nj)*2*np.pi/nj; c=np.sign(np.cos(a))*abs(np.cos(a))**(2/pang); d=np.sign(np.sin(a))*abs(np.sin(a))**(2/pang)
    S=np.stack([tk(s,w*c_,t*d_) for c_,d_ in zip(c,d)],1); v_,n,f=kisi(S,True); cc=np.repeat(tk(s),nj,0); o=[(v_,n,f) if ((v_-cc)*n).sum()>0 else (v_,-n,f[:,::-1])]; T=u_(np.gradient(tk(s),axis=0))
    for e,sg in((0,-1),(-1,1)):
        q=np.vstack([S[e],S[e].mean(0)]); k_=np.arange(nj); f=np.stack([k_,(k_+1)%nj,np.full(nj,nj)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); d_=T[e]*sg; o.append((q,np.tile(d_,(nj+1,1)),f if fn@d_>0 else f[:,::-1]))
    return o
def pedang(nm,L,LT,sori,tsuba=.0385):   # Y: gagang -> ujung, 0 di tsuba; mata bilah di sisi -X (sisi cembung)
    R=(L**2)/(8*sori); tk=lengkung(R,L); s=np.concatenate([np.linspace(.0,L-.036,22),L-.036+.036*np.linspace(0,1,9)[1:]]); q=s/L; w=.0158-.0050*q; t=.0036-.0011*q; k_=np.clip((s-(L-.036))/.036,0,1); e=-w+1.92*w*k_**1.9; pg=w*.30; pg=np.maximum(pg,e+(w-e)*.55); t=t*np.sqrt(np.clip(1-k_**3,.02,1))
    P_=[tk(s,e,0*s),tk(s,pg,t),tk(s,w,t*.72),tk(s,w*1.06,0*s),tk(s,w,-t*.72),tk(s,pg,-t)]; c=np.array(tk(s,w*.2))
    for i in range(6):
        S=np.stack([P_[i],P_[(i+1)%6]],1); m=kisi(S); m=m if (m[1].reshape(S.shape)*(S-c[:,None])).sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah(nm+'__baja',m)
    K.isi(nm+'__emas',batang(tk,[-.001,.0,.024,.025],[.0160,.0166,.0166,.0160],[.0044,.0050,.0050,.0044],12,3))
    a=np.linspace(0,2*np.pi,41)[:-1]; r_=tsuba*(1+.0*a); 
    K.isi(nm+'__besi_gelap',batang(tk,[-.0085,-.0078,-.0042,-.0035],[tsuba-.0015,tsuba,tsuba,tsuba-.0015],[tsuba*.93-.0015,tsuba*.93,tsuba*.93,tsuba*.93-.0015],32,2.4))
    for a,b_ in((-.0035,-.0008),(-.0112,-.0085)): K.isi(nm+'__emas',batang(tk,[a,b_],[.0205,.0205],[.0135,.0135],16))
    s=np.linspace(-.012-LT,-.012,16); q=(s+.012+LT)/LT; wg=.0172-.0022*np.sin(np.pi*q); tg=.0120-.0014*np.sin(np.pi*q); K.isi(nm+'__pari',batang(tk,s,wg-.0014,tg-.0014,14)); 
    K.isi(nm+'__besi_gelap',batang(tk,[-.0125,-.013,-.0235,-.024],[.0176,.0186,.0180,.0172],[.0126,.0134,.0130,.0122],16)); e0=-.012-LT; K.isi(nm+'__besi_gelap',batang(tk,[e0-.004,e0-.001,e0+.018,e0+.0185],[.0130,.0182,.0186,.0176],[.0085,.0128,.0132,.0124],16))
    # lilitan tali gagang: dua pita berlawanan arah, silang di tengah tiap sisi
    s0,s1=e0+.016,-.022; pit=.0305; n=int((s1-s0)/pit*14)
    for sg in(1,-1):
        u_a=np.linspace(0,1,n); y=s0+(s1-s0)*u_a; f=sg*2*np.pi*(y-s0)/pit+np.pi/2; ww=np.interp(y,s,wg)+.0004; tt=np.interp(y,s,tg)+.0006+(.0009 if sg>0 else 0)*np.abs(np.sin(f)); pp=tk(y,ww*np.cos(f),tt*np.sin(f)); T=u_(np.gradient(pp,axis=0)); N_=u_(pp-tk(y)); K.isi(nm+'__tali_nila',[Sj.pita(pp,np.cross(T,N_),.0020,.0050)])
    for z in(1,-1): c=tk((s0+s1)/2-.01*z,0.,z*.0118); K.bola(nm+'__emas',c,.0050,(.8,2.6,.42),1)
    return tk
def sarung(nm,tk,L,knop=True):
    e=L+.028; s=np.concatenate([np.linspace(.002,e-.012,20),[e-.006,e-.002,e]]); w=np.interp(s,[0,e],[.0205,.0172]); t=np.interp(s,[0,e],[.0132,.0108]); w=np.concatenate([w[:-3],w[-3:]*[.94,.75,.45]]); t=np.concatenate([t[:-3],t[-3:]*[.94,.75,.45]]); K.isi(nm+'__lak',batang(tk,s,w,t,18)); K.isi(nm+'__tepi_lak',batang(tk,[.0008,.0015,.010,.0108],[.0205,.0214,.0214,.0205],[.0132,.0140,.0140,.0132],18))
    if knop: c=tk(.078,0.,.0140); K.pipa(nm+'__tepi_lak',np.array([c+[-.002,-.010,-.002],c+[0,-.004,.005],c+[0,.004,.005],c+[-.002,.010,-.002]]),.0045,ns=8)
TS={}; SP=dict(katana=(.625,.245,.0140),wakizashi=(.40,.140,.0070))
D=muat('badan.npy'); tahan=[n for n in D if n.startswith(('do__','haidate','obi','suneate'))]; Q=np.concatenate([titik_permukaan(D[n][0],D[n][2],.0035) for n in tahan]+[titik_permukaan(muat('kain.npy')['hakama__kain_hakama'][0],muat('kain.npy')['hakama__kain_hakama'][2],.005)]); Q=Q[(Q[:,0]>-.12)&(Q[:,1]<-.40)&(Q[:,1]>-1.05)]
def awan(nm,L,LT,sori,hanya_sarung=False):   # titik luar pedang di ruang lokal
    tk=lengkung(L**2/(8*sori),L); s=np.linspace(.0 if hanya_sarung else -.012-LT,L+.028,90); a=np.linspace(0,2*np.pi,14)[:-1]; o=[tk(s,.0205*np.cos(x),.0132*np.sin(x)) for x in a]
    if not hanya_sarung: b_=np.linspace(0,2*np.pi,28)[:-1]; o.append(np.stack([tk(np.array(-.006),.0385*np.cos(x),.036*np.sin(x)) for x in b_]))
    return np.concatenate(o),tk
def cari(nm,titik0,yaws,pitches,rint,maju=.03):
    """arah bilah dan geseran keluar terkecil supaya pedang bebas dari semua yang sudah terpasang"""
    L,LT,sori=SP[nm]; A,tk=awan(nm,L,LT,sori); best=None; kt=cKDTree(rint)
    for y_ in yaws:
        for p_ in pitches:
            dr=np.array([np.sin(W(y_))*np.cos(W(p_)),-np.sin(W(p_)),-np.cos(W(y_))*np.cos(W(p_))]); up=u_(np.array([0,1.,0])-dr*dr[1]); X=-up; Zz=np.cross(X,dr); 
            if Zz[0]<0: pass
            R=np.stack([X,dr,Zz],1); out=u_(np.array([titik0[0],0,titik0[2]+.02])); B0=A@R.T
            for g_ in np.arange(0,.14,.003):
                T=np.array(titik0)+out*g_-R@tk(np.array(maju)); d=kt.query(B0+T,distance_upper_bound=.05)[0].min()
                Pt=B0+T; rq_=np.hypot(Pt[:,0],Pt[:,2]+.02); 
                if d>.0026 and luar(Pt): break
            else: continue
            nilai=g_+.0004*abs(p_-10)

            if best is None or nilai<best[0]: best=(nilai,g_,y_,p_,R,T,d)
    print(nm,'geser keluar mm',round(best[1]*1000),'yaw',best[2],'pitch',best[3],'jarak mm',round(best[6]*1000,1)); return best[4],best[5],A,tk
gr=np.linspace(-.40,-1.05,101); TB=np.zeros((101,120)); ii=np.round((gr[0]-Q[:,1])/(gr[0]-gr[1])).astype(int).clip(0,100); jj=(np.arctan2(Q[:,0],Q[:,2]+.02)%(2*np.pi)/(2*np.pi)*120).astype(int)%120; np.maximum.at(TB,(ii,jj),np.hypot(Q[:,0],Q[:,2]+.02))
def luar(Pt,s=0.): i=np.round((gr[0]-Pt[:,1])/(gr[0]-gr[1])).astype(int); ok=(i>=0)&(i<101); j=(np.arctan2(Pt[:,0],Pt[:,2]+.02)%(2*np.pi)/(2*np.pi)*120).astype(int)%120; return bool((np.hypot(Pt[ok,0],Pt[ok,2]+.02)>TB[i[ok],j[ok]]+s).all())
Rk,Tk,Ak,tk=cari('katana',[.150,-.540,.080],[40],[20],Q,.135)      # sudut hasil pencarian: paling dekat ke badan, masih bebas dari rok
def letak_w(t1,y_,p_,mj):
    L_,LT_,so=SP['wakizashi']; A,tk=awan('wakizashi',L_,LT_,so); dr=np.array([np.sin(W(y_))*np.cos(W(p_)),-np.sin(W(p_)),-np.cos(W(y_))*np.cos(W(p_))]); up=u_(np.array([0,1.,0])-dr*dr[1]); X=-up; R=np.stack([X,dr,np.cross(X,dr)],1); return R,np.array(t1)-R@tk(np.array(mj)),A,tk
WK=json.load(open(SINI+'placement_w.json')) if os.path.exists(SINI+'placement_w.json') else [[.060,-.500,.140],76,14,.09]
Rw,Tw,Aw,tw=letak_w(*WK)      # hasil search_w.py: bebas dari badan, tangan kiri, katana, dan sarungnya selama ditarik
LT_={}
for nm,(L,LT,sori) in SP.items(): t_=pedang(nm,L,LT,sori,.0385 if nm=='katana' else .031); sarung('sarung' if nm=='katana' else 'sarungkecil',t_,L)
Dk=K.hasil(); KK=Kaku(); taruh=lambda R,T,m:(np.asarray(m[0])@R.T+T,np.asarray(m[1])@R.T,m[2])
O={}
for n,m in Dk.items():
    if n.startswith('sarungkecil'): KK.tambah(n.replace('sarungkecil','wakizashi'),taruh(Rw,Tw,m))
    elif n.startswith('wakizashi') and not n.endswith('__baja'): KK.tambah(n,taruh(Rw,Tw,m))
    elif n.startswith(('katana','sarung')): O[n]=m[:3]
# selempang yang melintas di atas kedua sarung, ujungnya masuk ke lilitan pertama
sab=np.concatenate([titik_permukaan(D[n][0],D[n][2],.004) for n in D if n.startswith('do__')]); y0=-.534
def irisan_y(P_,b=.018): return P_[np.abs(P_[:,1]-y0)<b][:,[0,2]]
def ruas(nm,R,T,a,b_): L_,_,so=SP[nm]; k_=lengkung(L_**2/(8*so),L_); s=np.linspace(a,b_,12); x=np.linspace(0,2*np.pi,15)[:-1]; return np.concatenate([k_(s,.0205*np.cos(t),.0132*np.sin(t)) for t in x])@R.T+T
def silang(nm,R,T): L_,_,so=SP[nm]; k_=lengkung(L_**2/(8*so),L_); s=np.linspace(.0,L_,400); return s[np.argmin(np.abs((k_(s)@R.T+T)[:,1]-y0))]
sk_,sw_=silang('katana',Rk,Tk),silang('wakizashi',Rw,Tw); print('selempang melintasi sarung di',sk_.round(3),sw_.round(3))
sw_=.060; pw=Rw@tw(np.array(sw_))+Tw; pk=Rk@tk(np.array(sk_))+Tk; thw,thk=[np.arctan2(p[0],p[2]+.02) for p in(pw,pk)]; print('sudut wakizashi, katana',np.degrees([thw,thk]).round(),'tinggi',pw[1].round(3),pk[1].round(3))
SK_,SW_=ruas('katana',Rk,Tk,sk_-.035,sk_+.035),ruas('wakizashi',Rw,Tw,sw_-.035,sw_+.035); rp_=D['obi__tali_biru'][0]; rt_=np.arctan2(rp_[:,0],rp_[:,2]+.02); rp_=rp_[(np.abs(rp_[:,1]+.57)<.016)&(np.abs(rt_-thw)<.45)]; ob=np.concatenate([irisan_y(sab),rp_[:,[0,2]]]); pt=np.concatenate([ob,SK_[:,[0,2]],SW_[:,[0,2]]])
hl_=ConvexHull(pt); H_=pt[hl_.vertices]; t=np.arctan2(H_[:,0],H_[:,1]+.02); H_=H_[np.argsort(t)]; cl=np.vstack([H_,H_[:1]]); s_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(cl,axis=0),axis=1))]); sg_=np.linspace(0,s_[-1],240); C_=np.stack([np.interp(sg_,s_,cl[:,i]) for i in(0,1)],1)[:-1]; C_=N.gaussian_filter1d(C_,.9,axis=0,mode='wrap'); ce=np.array([0,-.02]); C_=ce+(C_-ce)*(1+.0050/np.linalg.norm(C_-ce,axis=1))[:,None]
ysel=lambda x,z:y0+(pw[1]-y0)*np.exp(-((np.arctan2(x,z+.02)-thw)/.30)**2)   # selempang turun mengikuti letak wakizashi
KK.isi('selempang__kain_nila',[Sj.pita(np.stack([np.append(C_[:,0],C_[0,0]),ysel(np.append(C_[:,0],C_[0,0]),np.append(C_[:,1],C_[0,1])),np.append(C_[:,1],C_[0,1])],1),[0,1,0],.0026,.0150)])
# sageo: tali sarung dililit dan disimpul pada sarung itu sendiri, jadi ikut bergerak bersamanya
K2=Kaku(); w_=np.linspace(0,2*np.pi*4,97); sg=np.linspace(.176,.200,97); a_=np.cos(w_); b_=np.sin(w_); K2.pipa('sarung__tali_biru',tk(sg,.0215*np.sign(a_)*np.abs(a_)**(2/2.2),.0143*np.sign(b_)*np.abs(b_)**(2/2.2)),.0030,ns=5); simpul(K2,'sarung__tali_biru',tk(np.array(.188),0.,.0165),[0,0,1],[-1,0,0],.024,.0026,1.,5)
O|={n:m[:3] for n,m in K2.hasil().items()}
O|={n:m[:3] for n,m in KK.hasil().items()}; simpan('senjata.npy',O); jumlah(O); json.dump(dict(R=Rk.tolist(),T=Tk.tolist(),L=SP['katana'][0],LT=SP['katana'][1],sori=SP['katana'][2],Rw=Rw.tolist(),Tw=Tw.tolist(),Lw=SP['wakizashi'][0],soriw=SP['wakizashi'][2]),open(SINI+'placement.json','w'))
