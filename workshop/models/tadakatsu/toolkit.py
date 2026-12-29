# alat bersama paket Tadakatsu: isi masamune/toolkit.py dengan folder sendiri, ditambah bilah kiritsuke, pelat krisan, dan pelat karuta
# jalankan dari akar repo: .venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/tadakatsu/<skrip>.py
import os
ZB='/home/claude/zirah/bengkel/'
exec(compile(open(ZB+'masamune/toolkit.py').read().replace("bengkel/masamune/'","bengkel/tadakatsu/'"),'masamune/toolkit.py','exec'))
def pinjam(f,ganti=(),dari=None,sampai=None):
    """sumber skrip Masamune, dipotong dan diganti namanya; jalankan dengan exec(pinjam(...)). Tiap teks yang diganti harus ada."""
    s=open(ZB+'masamune/'+f).read().replace('from toolkit import *',''); a=s.index(dari) if dari else 0; s=s[a:s.index(sampai,a) if sampai else None]
    for x,y in ganti: assert x in s,(f,x); s=s.replace(x,y)
    return compile(s,'masamune/'+f,'exec')
from scipy.interpolate import RegularGridInterpolator as RG
def tabel(x,y,T_): f=RG((x,y),T_,bounds_error=False,fill_value=None); return lambda a,b_:f(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b_,float)),-1)).reshape(np.broadcast(a,b_).shape)
muka=lambda *a,**k:[m for i,m in enumerate(lembar(*a,**k)) if i!=1]      # lembar tanpa sisi dalam; bahannya dua muka
def bilah(k,nm,S,H,rujuk,nu=25,kolom=(-.6,0,.6),teb=.0022,tumpuk=.0046,tindih=.12,lebar_sisik=.0085,bahan='lak_sane',tali='tali_hitam',bawah=True,luncur=None,tepi='tepi_lak'):
    """bilah besi kiritsuke (tepi atas terpotong seperti kepala sisik) bertingkat, tali berpasangan yang jarang (sugake). S(a,v), a -1..1; H batas tingkat dalam v; bilah bawah menindih yang atas dari luar"""
    n=len(H)-1; us=np.linspace(-1,1,nu); W_=np.linalg.norm(np.diff(S(us,us*0+H[-1]),axis=0),axis=1).sum()/2
    offk=lambda V,a,t:tumpuk*(1-np.clip((V-a)/t,0,1))+.0004
    for i in range(n):
        a,b=H[i],H[i+1]; t=b-a; vs=np.linspace(a,b+t*tindih*(i<n-1),4); of=lambda V,a=a,t=t:offk(V,a,t); m=max(1,round(2*W_/lebar_sisik/8))
        k.isi(nm+'__'+bahan,muka(S,us,vs,of,teb,rujuk,uv=lambda U,V,a=a,t=t,m=m:np.stack([(U+1)/2*m,1-np.clip((V-a)/(t*(1+tindih)),0,1)],-1)))
        q,_=tata(S,us,us*0+vs[-1],of(np.array(vs[-1]))+teb*.5,rujuk); k.pipa(nm+'__'+tepi,q,.0015,ns=3)
        for c in kolom:
            for s_ in(-1,1):
                cc=c+s_*.0040/W_; q,_=tata(S,cc,a+t*.24,of(a+t*.24)+teb+.0003,rujuk); biji(k,nm+'__'+tali,q,.0026)
                if i<n-1: vv=np.linspace(a+t*.55,b+t*.22,3); q,_=tata(S,cc,vv,np.array([of(a+t*.55)+teb+.0002,offk(b,b,t)+teb+.0014,offk(b+t*.22,b,t)+teb+.0004]),rujuk); k.pipa(nm+'__'+tali,q,.0022,ns=3)
            if i==n-1 and bawah:
                for r_ in(.45,.72):
                    for s_ in(-1,1): q,_=tata(S,c+s_*.0040/W_,a+t*r_,of(a+t*r_)+teb+.0002,rujuk); biji(k,nm+'__'+tali,q,.0026,(1.2,.8,1))
def krisan(k,nm,c,n,atas,r=.026,h=.009,kelopak=16,nj=64):
    """pelat cembung berbentuk bunga krisan 16 kelopak, tengahnya di c, menghadap n"""
    n=u_(np.asarray(n,float)); y=np.asarray(atas,float); y=u_(y-n*(y@n)); x=np.cross(y,n); t=np.linspace(0,2*np.pi,nj+1); q=np.array([0,.17,.22,.30,.45,.65,.82,.93,1.]); g=np.abs(np.cos(t*kelopak/2)); R_=r*(1-.085*(1-g**.45))
    H_=h*np.sqrt(np.clip(1-(q*.96)**2,0,1))[:,None]+.0016*np.clip((q-.20)/.12,0,1)[:,None]*(g[None]**.6-.75)*np.sin(np.clip(q,0,1)*np.pi*.5)[:,None]+.0016*(q[:,None]<.2)
    G=np.asarray(c,float)+(q[:,None]*R_[None]*np.cos(t))[...,None]*x+(q[:,None]*R_[None]*np.sin(t))[...,None]*y+H_[...,None]*n; m=kisi(G); m=m if (m[1]@n).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah(nm,m)
    B_=np.stack([G[-1],G[-1]-n*.0030],0); m=kisi(B_); e=(np.cos(t)[:,None]*x+np.sin(t)[:,None]*y); m=m if (m[1].reshape(2,-1,3)*e).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah(nm,m)
    G2=np.asarray(c,float)-n*.0008+(q[[0,8],None]*R_[None]*np.cos(t))[...,None]*x+(q[[0,8],None]*R_[None]*np.sin(t))[...,None]*y; m=kisi(G2); m=m if (m[1]@n).sum()<0 else (m[0],-m[1],m[2][:,::-1]); k.tambah(nm,m)
def karuta(k,nm,S,a0,a1,v0,v1,off,rujuk,teb=.0016,lengkung=.0010):
    """satu pelat kecil persegi dengan tepi dan empat jahitan silang"""
    us=np.linspace(a0,a1,3); vs=np.linspace(v0,v1,3); T_=lambda V:off+lengkung*np.sin(np.pi*np.clip((V-v0)/(v1-v0),0,1)); k.isi(nm+'__lakkecil',muka(S,us,vs,T_,teb,rujuk))
