"""gerak cabut pedang: seperti gerak_ksatria, tetapi tangan kanan dihitung ulang supaya tidak menembus kain perut"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from shared import *
import modelkit as bk
def gerakku(D,t1,t2,t3,cetak=True):
    """D: Benda berisi kain dan rantai badan (tanpa lengan). Hasil sama dengan gerak_ksatria"""
    G,b=gerak_ksatria(t1,t2,t3); M,Bb,_,j=lama(); Q=json.load(open(AKAR+'/scabbard.json')); A0,dr,Zv=[np.array(Q[q]) for q in('mulut','arah','luar')]; RS=np.stack([np.cross(dr,Zv),dr,Zv],1); TS=A0-dr*(Sj.YB+.004); hilt=lambda s:TS-dr*s
    g=rancang(.0195,'pedang'); setg(g); R=G[0]; a=t2-1; nm=['mitten','lengan']; bk.at=lambda p:np.full(np.asarray(p).reshape(-1,3).shape[0],.2)
    Bm,Bl=[bobot_untuk('x',M[n],Bb[n]) for n in('sarung_tangan','baju_rantai')]; im=(M['sarung_tangan'][0][:,0]<0); il=(Bl[:,0]<.03)&(M['baju_rantai'][0][:,0]<0)
    mt=(M['sarung_tangan'][0][im][::3],M['sarung_tangan'][1][im][::3],None); ml=(M['baju_rantai'][0][il][::3],M['baju_rantai'][1][il][::3],None); wm,wl=Bm[im][::3],Bl[il][::3]
    Bg=Benda([(Ro.from_quat(j['sarung']['q']).apply(M['sarung_kulit'][0])+np.array(j['sarung']['p']),0,M['sarung_kulit'][2])],.005,(-.1,-1.3,-.3),(.45,-.3,.4))
    def dalam(ps,sel=1): p,q=posekan('_x',mt,ps,wm)[0],posekan('_x',ml,ps,wl)[0]; q=q[(q[:,0]>-.16)]; f=lambda x:np.maximum(0,.004-D.at(x)) if len(x) else np.zeros(1); return f(p).max(),f(q).max(),np.maximum(0,.002-Bg.at(p)).max()
    nilai=[]
    b0=(P['hand']-P['elbow'])*[-1,1,1]
    def bungkus(ps,tw):   # puntiran dibagi tiga ruas, arahnya selalu satu jurusan (negatif) supaya tangan tidak berputar balik di tengah gerak
        if tw<=20: return ps,tw
        s,R1=ps['hasta_ka'],ps['lengan_ka']; Rh=R1@ps['siku_ka']@s@ps['tangan_ka']; tn=tw-360; sn=sumbu(b0,tn/3); lc=ps['siku_ka']@s.T@sn; return {**ps,'siku_ka':lc,'hasta_ka':sn,'tangan_ka':(R1@lc@sn).T@Rh},tn
    def cari(titik,poros,jari,dekat=None,lb=1.,sasar=None):
        q0=u_(np.cross(poros,[.3,.2,1])); q1=np.cross(poros,q0); best=None
        for fi in np.radians(np.arange(0,180,7.5)):
            mw=q0*np.cos(fi)+q1*np.sin(fi)
            for kt in([-.2,0,1],[-.4,.5,1],[-1,0,.3],[-1,.4,.3],[-1,-.4,.3],[-.5,-1,.2],[-1,-.6,-.3],[-.3,-1,-.5],[-.6,.8,.4],[-1,1,.6]):
                c=bk.ik1('ka',titik,poros,kt,mw); tk=float(c[1].split()[1]); pt=float(c[1].split()[3]); kr=float(c[1].split()[5][:-2])
                if tk>85 or kr>12: continue
                ps,pt=bungkus(c[2],pt); ps={**ps,**jari}; e=dalam(ps); z=sum(np.degrees(np.linalg.norm((Ro.from_matrix(np.asarray(ps[n])).inv()*Ro.from_quat(dekat[n]) if np.asarray(dekat[n]).shape==(4,) else Ro.from_matrix(np.asarray(ps[n])).inv()*Ro.from_matrix(np.asarray(dekat[n]))).as_rotvec())) for n in c[2]) if dekat else 0
                y=e[0]*4000+e[1]*3000+e[2]*2500*lb+tk*.35+max(0,tk-55)*1.5+(0 if sasar is None else abs(pt-sasar)*1.2)+max(0,-pt-200)*2+kr*4+z*.10
                if best is None or y<best[0]: best=(y,ps,e,tk,pt,z)
        if cetak: print('   tangan',np.round(titik,2),'masuk mm (tangan, lengan, sarung)',np.round(np.array(best[2])*1000,1),'tekuk',best[3],'puntir',best[4],'jarak pose',round(best[5]),'biaya',round(best[0]))
        nilai.append(best[0]); return best[1]
    mat=lambda v:np.asarray(v,float) if np.asarray(v).shape==(3,3) else Ro.from_quat(v).as_matrix()
    jr=lambda i:{k:mat(v) for k,v in R[i]['pose'].items() if k.startswith('jari')}
    if cetak: print('   asal',[np.round(np.array(dalam({n:(np.asarray(v) if np.asarray(v).shape==(3,3) else Ro.from_quat(v).as_matrix()) for n,v in R[i]['pose'].items()}))*1000,1).tolist() for i in range(1,6)])
    A_=[{n:mat(v) for n,v in R[i]['pose'].items()} for i in range(1,6)]; k2=cari(hilt(.11)-dr*.007,dr,jr(2),A_[1],0); k1=cari(hilt(0)-dr*.007,dr,jr(1),k2,0)
    buka={n:(Ro.from_quat([0,0,0,1]) if 0 else Ro.from_rotvec((Ro.from_matrix(np.asarray(v)) if np.asarray(v).shape==(3,3) else Ro.from_quat(v)).as_rotvec()*(.35 if not n.startswith('jari1') else .1))).as_matrix() for n,v in jr(1).items()}
    k0=cari(hilt(0)-dr*.007+np.array([-.075,-.01,.070]),u_(dr+np.array([-.25,.0,0])),buka,k1,0)
    kp=[cari(np.array(t),u_(np.array(p)),buka,k0,0,s_) for t,s_ in(([-.13,-.665,.235],-120),([-.235,-.735,.205],-60)) for p in([[.35,-.88,-.31]] if s_<-300 else [[0,-.3,1],[.3,-.6,.7],[-.3,-.6,.7],[0,-1,.2],[.6,-.7,.2],[.5,.2,.8],[-.6,-.3,.6]])]
    km,kj=[kp[o+int(np.argmin(nilai[3+o:10+o]))] for o in(0,7)]
    R[1:4]=[{'t':a+.09,'pose':kj,'lin':1},{'t':a+.15,'pose':km,'lin':1},{'t':a+.21,'pose':k0},{'t':a+.28,'pose':k1,'lin':1},{'t':a+.4,'pose':k2,'lin':1},{'t':a+.52,'pose':R[3]['pose']}]
    return G,b
def medan_jubah(d): return penghalang(lengan=False,tambah=[(d['X'],nor(d['X'],d['F']),d['F'])])
if __name__=='__main__':
    d=np.load('/home/claude/zirah/bengkel/teutonik/jubah.npz')
    with antre(): D=medan_jubah(d)
    G,b=gerakku(D,8,11,12); np.save('/tmp/tkh/G.npy',np.array([G,b],dtype=object),allow_pickle=True)
