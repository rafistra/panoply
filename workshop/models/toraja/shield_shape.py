# bentuk perisai Toraja, dipakai carry.py dan export_model.py. Titik nol di tengah muka depan, y ke atas, z keluar
import numpy as np
H=.375; TK=.0110; HG=-.052
lebar=lambda v:.175-.004*np.abs(v)**2
lengkung=lambda x,v:-.012*(np.asarray(x)/.175)**2-.006*np.asarray(v)**2
def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); x=u*lebar(v); y=H*v+.010*(1-u**2)*np.sign(v)*np.abs(v)**5-.010*np.sign(v)*np.abs(v)**5; return np.stack([x,y,lengkung(x,v)],-1)
def dalam(x,y): v=np.clip(y/H,-1,1); return (np.abs(y)<H+.006)&(np.abs(x)<lebar(v)+.004)
def belakang(x,y): return lengkung(x,np.clip(y/H,-1,1))-TK-.003
