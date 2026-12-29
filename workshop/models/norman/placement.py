# mencari letak pedang di pinggul kiri pada medan rantai (hb) -> scabbard.json (untuk menekan rantai), placement.json
from helpers import *; import blade as bilah
def bidang(nama):   # medan badan tanpa lengan sebagai Benda
    B=Benda.__new__(Benda); B.g=Grid((-.47,yF-.04,-.40),(.47,.16,.40),.004); B.d=np.minimum.reduce([np.load(f'/tmp/norman_{n}.npy') for n in nama]); return B
GP,LB=.050,.775
def buat(P): YB,f=bilah.pedang(P,'pedang',GP,LB,.0275,.60,(.090,.0100,.0090),bilah.hulu_kacang('pedang',.0315,.0245,.0110),teb=.0026,parit=.86,lebar_parit=.42,gagang='gagang'); return (YB,)+tuple(bilah.sarung(P,'sarung',YB,LB,f,kulit='kulitsarung',tali='tali_kulit',lil=(.026,.150)))
if __name__=='__main__':
    B=bidang(('hb','tb')); P=Kaku(); YB,F,Gz,li,ys=buat(P); HP=P.hasil(); Vs=np.concatenate([m[0][::7] for n,m in HP.items() if n.startswith('sarung')])-[0,ys,0]; Vs=Vs[Vs[:,1]<.70]; Vh=HP['pedang__besi'][0][::3]-[0,ys,0]; best=None
    for th in W(np.arange(56,73,4)):
        er=np.array([np.sin(th),0,np.cos(th)]); et=np.array([np.cos(th),0,-np.sin(th)])
        for rk in W(np.arange(22,42,4)):
            for co in np.arange(-.05,.45,.05):
                for pu in W(np.arange(-24,25,8)):
                    n_=er*np.cos(pu)+et*np.sin(pu); h=np.array([n_[2],0,-n_[0]]); Yv=u_(np.array([0,-np.cos(rk),0])+h*np.sin(rk)+n_*co); Yv=Yv if Yv[2]<0 else None
                    if Yv is None: continue
                    X_=u_(np.cross(Yv,n_)); Z_=np.cross(X_,Yv); R=np.stack([X_,Yv,Z_],1); T=np.array([0,yW-.064,-.01])+er*.34
                    a,b=Vs@R.T+T,Vh@R.T+T
                    for _ in range(60):
                        s=min(B.at(a).min()+.013,B.at(b).min()-.0055)
                        if s<.0005: break
                        d=er*max(s*.9,.0004); a=a-d; b=b-d; T=T-d
                    c=np.abs(B.at(a)).mean()+.3*max(0,Yv[0]-.30)
                    if best is None or c<best[0]: best=(c,R,T,np.degrees(th),np.degrees(rk),co,np.degrees(pu),B.at(a).min(),B.at(b).min())
    c,R,T=best[:3]; print('celah rata',c,best[3:],'mulut',T.round(3),'arah',R[:,1].round(3),'luar',R[:,2].round(3)); json.dump(dict(mulut=T.tolist(),arah=R[:,1].tolist(),luar=R[:,2].tolist()),open('scabbard.json','w')); json.dump(dict(R=R.tolist(),T=(T-R@[0,ys,0]).tolist(),GP=GP,YB=YB,LB=LB,ys=ys),open('placement.json','w'))
