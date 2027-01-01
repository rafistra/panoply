# bentuk lempeng dada dan punggung (meter; x ke samping, s dari garis ketiak ke atas): dipakai armour.py untuk jala dan textures.py untuk lukisan
import numpy as np
BW,BA_,Y0,YC,YP=.110,.160,-.068,.098,.166      # setengah lebar bawah, setengah lebar di sudut atas, tepi bawah, tinggi sudut, tinggi puncak
GARIS=np.array([[0,YP],[BA_,YC],[BW,Y0],[-BW,Y0],[-BA_,YC]])
UK=.36      # sisi kotak lukisan (m); pusatnya di (0, (YP+Y0)/2)
def uv(x,s): return np.stack([.5+x/UK,.5-(s-(YP+Y0)/2)/UK],-1)
def jarak_tepi(x,s):      # jarak ke tepi segi lima, positif di dalam
    d=np.full(np.broadcast(x,s).shape,9.)
    for i in range(5): a,b=GARIS[i],GARIS[(i+1)%5]; e=(b-a)/np.linalg.norm(b-a); d=np.minimum(d,-(e[0]*(s-a[1])-e[1]*(x-a[0])))
    return d
def dalam(j):      # segi lima yang digeser ke dalam sejauh j
    L=[]
    for i in range(5): a,b=GARIS[i],GARIS[(i+1)%5]; e=(b-a)/np.linalg.norm(b-a); L.append((a+np.array([e[1],-e[0]])*j,e))
    o=[]
    for i in range(5): (p,e),(q,f)=L[i-1],L[i]; t=((q-p)[0]*f[1]-(q-p)[1]*f[0])/(e[0]*f[1]-e[1]*f[0]); o.append(p+e*t)
    return np.array(o)
