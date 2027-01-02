# bentuk perisai Champa, dipakai carry.py dan export_model.py. Titik nol di tengah muka depan, y ke atas, z keluar
import numpy as np
H=.500; TK=.0075; HG=-.056
lebar=lambda v:np.where(v>0,.112+.040*np.abs(v)**2.6,.112+.016*np.abs(v)**2.2-.030*np.abs(v)**9)
lengkung=lambda x,v:-.060*(np.asarray(x)/.14)**2+np.where(v>0,.078*np.abs(v)**2.8,.125*np.abs(v)**3.0)
def S(u,v):      # u -1..1 melebar, v -1..1 bawah ke atas. Tepi atas cekung, tepi bawah membulat
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); x=u*lebar(v); y=H*v+.030*(u**2-.5)*np.clip(v,0,1)**6+.045*u**2*np.clip(-v,0,1)**6; return np.stack([x,y,lengkung(x,v)],-1)
def dalam(x,y): v=np.clip(y/H,-1,1); return (np.abs(y)<H+.020)&(np.abs(x)<lebar(v)+.007)
def belakang(x,y): return lengkung(x,np.clip(y/H,-1,1))-TK-.004
