from senjata import *
from lihat2 import render
p=pedang();s=sarung();q=perisai();lukis()
C=[(200,195,190),(170,175,180),(40,60,95)]
r=lambda P,az,W=420,sc=900,cy=.33:render(P,az,W,1000,sc,cy)
A=[(m,c) for m,c in zip(p,C)]; B=[(m,c) for m,c in zip(s,((35,40,60),(170,175,180),(40,70,120)))]
S=[(q[0],(130,70,40)),(q[2],(120,160,190)),(q[3],(80,110,150)),(q[4],(40,70,120)),(q[5],(180,180,180))]
cv2.imwrite('t.jpg',np.hstack([r(A,.3,300),r(A,.3,300,3200,-.02),r(A,1.3,240,3200,-.02),r(B,.3,240),r(S,.5,620,1200,-.12),r(S,2.6,620,1200,-.12)]))
print([len(m[2]) for m in p+s],[len(q[i][2]) for i in(0,2,3,4,5)])
