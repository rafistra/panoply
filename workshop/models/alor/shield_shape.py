# bentuk perisai lengan Alor: lembar kulit sempit hampir datar. Titik nol di tengah muka depan
import numpy as np
H=.467; TK=.0075; HG=-.052
lebar=lambda v:.0965+.004*np.asarray(v)
lengkung=lambda x,v:-.016*(np.asarray(x)/.097)**2+.010*np.abs(np.asarray(v))**2
def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); k=1-.10*np.abs(v)**14; x=u*lebar(v)*k; return np.stack([x,H*v*(1-.012*np.abs(u)**6),lengkung(x,v)],-1)
def dalam(x,y): v=np.clip(y/H,-1,1); return (np.abs(y)<H+.004)&(np.abs(x)<lebar(v)+.004)
def belakang(x,y): return lengkung(x,np.clip(y/H,-1,1))-TK-.003
