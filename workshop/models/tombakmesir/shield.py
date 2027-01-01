# perisai kulit sapi 110 x 62 cm: alas lurus, sisi naik, lalu meruncing; dipakai carry.py dan export_model.py
import numpy as np
T_,B_=.560,-.540; LB=.310; ZG=-.052
def lebar(y): u=np.clip((y-B_)/(T_-B_),0,1); return LB*np.where(u<.42,1-.05*(u/.42)**2,.95*np.sqrt(np.clip(1-((u-.42)/.58)**2.15,0,1)))
def tepi():
    y=np.r_[np.linspace(B_+.012,T_-.10,40),T_-.10+.10*np.sin(np.linspace(0,np.pi/2,18))[1:]]; x=lebar(y); ki=np.stack([x,y],1); bw=np.stack([np.linspace(-LB+.012,LB-.012,28),np.full(28,B_)],1); return np.vstack([bw,ki,(ki*[-1,1])[::-1][1:]])
zf=lambda x,y:.026*(1-(np.asarray(x)/LB)**2)-.010*(np.asarray(y)/T_)**2
