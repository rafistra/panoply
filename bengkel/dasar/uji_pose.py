from pose import *
from lihat2 import render
import cv2
K_={'manekin':(190,200,210),'braies':(215,228,236),'celana_rantai':(95,95,100),'ikat_lutut':(40,70,120),'gambeson':(120,165,205),'baju_rantai':(110,108,108),'sarung_tangan':(120,118,118),'telapak':(60,100,160),'tudung_rantai':(95,95,100),'jubah':(225,232,236),'sabuk':(35,60,110),'sabuk_pedang':(50,90,170)}
pd,sr,ps=Sj.pedang(),Sj.sarung(),Sj.perisai()
def adegan(pose,pedang,shield,az,W=520,H=1000,sc=560,cy=-.62):
    pr=[(kulitkan(n,pose),c) for n,c in K_.items()]; tr=lambda m,R,T:(m[0]@R.T+T,m[1]@R.T,m[2]); pr+=[(tr(m,RS,TS),c) for m,c in zip(sr,((35,40,60),(170,175,180),(40,70,120)))]
    if pedang=='sarung': R1,T1=RS,TS
    else: R,T=dunia(pose); i=ix['tangan_ka']; R1,T1=R[i]@RP_,R[i]@TP+T[i]
    pr+=[(tr(m,R1,T1),c) for m,c in zip(pd,((205,200,195),(170,175,180),(40,60,95)))]
    if shield: pr+=[(tr(q,RSh,TSh),c) for q,c in((ps[0],(130,70,40)),(ps[2],(120,160,190)),(ps[3],(80,110,150)),(ps[4],(40,70,120)),(ps[5],(180,180,180)))]
    return render(pr,az,W,H,sc,cy)
if __name__=='__main__':
    a=[adegan(samping,'sarung',0,z,520,900,1100,-.72) for z in(-.3,.5,1.3,2.2)]; b=[adegan({**samping,**KA[0]},'t',0,z,520,900,1100,-.72) for z in(-.6,.4)]+[adegan({**samping,**KA[2]},'t',0,.3,520,900,900,-.55),adegan(AKHIR,'t',1,.7,520,900,900,-.55)]
    cv2.imwrite('t.jpg',np.vstack([np.hstack(a),np.hstack(b)]))
