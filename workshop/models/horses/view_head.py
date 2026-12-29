from view import *; B='/home/claude/zirah/bengkel/horses/'
import json,base64; Z=np.load(B+'tutup_kepala.npz'); d=np.load(B+'hasil_diam.npz'); T=np.load(B+'tutup_kain.npz'); J=json.load(open('/home/claude/zirah/page/horses/barding_cloth.json'))
kk=np.frombuffer(base64.b64decode(J['tali']['diam']['kekang']),'<i2').reshape(-1,3)/8000; kd=np.frombuffer(base64.b64decode(J['tali']['diam']['kendali']),'<i2').reshape(-1,3)/8000
P=[(Z['kulit|v'],Z['kulit|f'],(40,70,120)),(Z['lapis|v'],Z['lapis|f'],(170,190,205)),(Z['tali|v'],Z['tali|f'],(30,45,75)),(Z['besi|v'],Z['besi|f'],(170,170,175))]
h=[(d[k+'|v'],d[k+'|f'],c) for k,c in dict(kuda=(60,95,150),mata=(10,10,15),besi_kekang=(165,167,170),busur=(38,60,96)).items()]; G=[]
for L in (h+P+[(d['kekang|v'],d['kekang|f'],(42,66,104))],h+P+[(T['diam'],T['f'],(225,230,235)),(kk,d['kekang|f'],(42,66,104)),(kd,d['kendali|f'],(42,66,104))]): G+=[lukis2(L,a,e,c=(0,1.65,.75),t=.75) for a,e in ((np.pi/2,.05),(.75,.1),(0.,.2),(-.9,-.1))]
jejer(G,4,'/tmp/k.png'); import cv2; cv2.imwrite('/tmp/k.jpg',cv2.resize(cv2.imread('/tmp/k.png'),(2000,1000),interpolation=cv2.INTER_AREA))
