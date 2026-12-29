# bentuk bersama zirah dada: garis leher, garis lubang lengan, dan permukaan luar dasar kulit
import numpy as np
from scipy import ndimage as N
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def yleher(x,z):
    x=np.abs(x); d=np.interp(x,[0,.02,.040,.056,.068,.077,.30],[-.236,-.232,-.216,-.190,-.155,-.105,.30]); b=np.interp(x,[0,.03,.050,.064,.074,.080,.30],[-.182,-.179,-.170,-.154,-.130,-.100,.30]); w=ss((z+.075)/.05); return d*w+b*(1-w)
xlengan=lambda y:np.interp(-np.asarray(y,float),[.10,.165,.20,.25,.30,.345,.372,.392],[.127,.125,.120,.116,.119,.130,.146,.30])
AD,AB=np.radians(66),np.radians(116)     # tepi panel depan dan belakang di sisi badan
class Jaket:
    def __init__(s): q=np.load('/tmp/maja_jaket.npz'); s.f=q['jk']; s.lo=q['lo']; s.h=float(q['h'])
    def at(s,p): p=np.asarray(p,float); return N.map_coordinates(s.f,((p-s.lo)/s.h).reshape(-1,3).T,order=1,mode='nearest').reshape(p.shape[:-1])
    def grad(s,p): e=.006; p=np.asarray(p,float); q=np.stack([s.at(p+np.eye(3)[i]*e)-s.at(p-np.eye(3)[i]*e) for i in range(3)],-1); return q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9)
    def tembak(s,p,n,off=0.,a=.05,b=-.05,m=90):   # dari luar ke dalam sepanjang n sampai jarak off
        p,n=np.broadcast_arrays(np.asarray(p,float),np.asarray(n,float)); t=np.linspace(a,b,m); d=s.at(p[...,None,:]+t[:,None]*n[...,None,:])-np.asarray(off,float)[...,None]*np.ones(m); i=np.argmax(d<=0,-1); i=np.where((d<=0).any(-1),np.maximum(i,1),m-1); f1=np.take_along_axis(d,i[...,None]-1,-1)[...,0]; f2=np.take_along_axis(d,i[...,None],-1)[...,0]; w=np.clip(f1/np.where(abs(f1-f2)<1e-9,1,f1-f2),0,1); tt=t[i-1]+(t[i]-t[i-1])*w; return p+n*tt[...,None]
