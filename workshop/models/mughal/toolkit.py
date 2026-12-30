# alat bersama paket Mughal: isi guanyu/toolkit.py dengan folder sendiri
# jalankan dari akar repo: .venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/mughal/<skrip>.py
exec(compile(open('/home/claude/zirah/bengkel/guanyu/toolkit.py').read().replace("bengkel/guanyu/'","bengkel/mughal/'"),'guanyu/toolkit.py','exec'))
F4=np.float32; W=np.radians
mrk=lambda S,ct,m:m if ((m[0].reshape(S.shape)-ct)*m[1].reshape(S.shape))[1:-1].sum()>0 else (m[0],-m[1],m[2][:,::-1])
_a7=np.linspace(0,2*np.pi,8)[:-1]
def paku(kk,nm,P_,N_,r=.0030,h=.0019):      # kepala paku bulat, ringan segitiganya
    P_=np.atleast_2d(P_); N_=np.broadcast_to(np.atleast_2d(N_),P_.shape)
    for p,n in zip(P_,u_(N_)):
        a=u_(np.cross(n,[.31,.87,.38])); b=np.cross(n,a); rg=lambda q:np.cos(_a7+q)[:,None]*a+np.sin(_a7+q)[:,None]*b; v=np.vstack([p+rg(0)*r-n*.0006,p+rg(.45)*r*.72+n*h*.72,[p+n*h]]); no=np.vstack([u_(rg(0)+n*.25),u_(rg(.45)+n*.9),[n]]); i=np.arange(7); j=(i+1)%7; f=np.concatenate([np.stack([i,j,7+i],1),np.stack([j,7+j,7+i],1),np.stack([7+i,7+j,0*i+14],1)]); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); k=(c*no[f[:,0]]).sum(1)<0; f[k]=f[k][:,::-1]; kk.tambah(nm,(v,no,f))
def telinga(p):      # segitiga dari poligon sederhana berlawanan arah jarum jam (potong telinga)
    I=list(range(len(p))); o=[]; kr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    while len(I)>3:
        for k in range(len(I)):
            a_,b_,c_=I[k-1],I[k],I[(k+1)%len(I)]
            if kr(p[a_],p[b_],p[c_])<=1e-12: continue
            if any(kr(p[a_],p[b_],p[i])>=0 and kr(p[b_],p[c_],p[i])>=0 and kr(p[c_],p[a_],p[i])>=0 for i in I if i not in(a_,b_,c_)): continue
            o.append([a_,b_,c_]); I.pop(k); break
        else: break
    return np.array(o+[I])
def keping(kk,nm,pts,z0,z1,ke=lambda q:q,miring=.0006):      # keping datar dari garis tepi 2D, bertepi miring; ke(q) memindahkan titik (n,3) ke tempatnya
    p=np.asarray(pts,float); ar=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if ar>0 else p[::-1]; n=len(p); e=np.roll(p,-1,0)-p; nn=u_(np.stack([e[:,1],-e[:,0]],1)); nv=u_(nn+np.roll(nn,1,0)); q=p-nv*miring; f=telinga(q)
    def kirim(A,N_,f):
        a=ke(A); b=ke(A+N_*1e-4); no=u_(b-a); c=np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]); k=(c*no[f[:,0]]).sum(1)<0; f=f.copy(); f[k]=f[k][:,::-1]; kk.tambah(nm,(a,no,f))
    kirim(np.column_stack([q,np.full(n,z1)]),np.tile([0,0,1.],(n,1)),f); kirim(np.column_stack([p,np.full(n,z0)]),np.tile([0,0,-1.],(n,1)),f)
    A=[];N_=[]; F=[]
    for i in range(n): j=(i+1)%n; k=len(A)*4; A.append([[*p[i],z0],[*p[j],z0],[*q[j],z1],[*q[i],z1]]); N_.append(np.tile(u_(np.array([nn[i,0],nn[i,1],.3])),(4,1))); F+=[[k,k+1,k+2],[k,k+2,k+3]]
    kirim(np.concatenate(A),np.concatenate(N_),np.array(F))
def balok(kk,nm,y,w,t,pang=3.,z=0.,x=0.,uv=None,nn=24,ke=None):      # badan berpenampang superelips sepanjang y, ujungnya tertutup; ke = pemindah titik
    a=np.linspace(0,2*np.pi,nn+1)[:-1]; y,w,t,x,z=[np.broadcast_to(np.asarray(v,float),np.shape(y)).astype(float) for v in(y,w,t,x,z)]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=np.stack([x[:,None]+w[:,None]*sq(np.cos(a)),np.repeat(y[:,None],nn,1),z[:,None]+t[:,None]*sq(np.sin(a))],-1); u=uv(S.reshape(-1,3)) if uv else None
    if ke: S=ke(S)
    S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); m=mrk(S,S.mean(1,keepdims=True),kisi(S,True))
    if uv: u=u.reshape(len(y),nn,2); u=np.concatenate([u[:1],u,u[-1:]]).reshape(-1,2)
    kk.tambah(nm,m[:3]+((u,) if uv else ()))
def bubut(kk,nm,y,r,ns=20,R=np.eye(3),T=0.,sisi=2.):      # benda putar sepanjang y; sisi<2 membuat penampangnya bersudut empat
    y,r=np.asarray(y,float),np.asarray(r,float); a=np.linspace(0,2*np.pi,ns+1); sq=lambda v:np.sign(v)*np.abs(v)**(2/sisi); S=np.stack([r[:,None]*sq(np.cos(a)),np.repeat(y[:,None],ns+1,1),r[:,None]*sq(np.sin(a))],-1); m=kisi(S); m=m if (m[1]*(m[0]*[1,0,1])).sum()>0 else (m[0],-m[1],m[2][:,::-1]); kk.tambah(nm,(m[0]@np.asarray(R).T+T,m[1]@np.asarray(R).T,m[2]))
def putar(m,R,T=0.): return (np.asarray(m[0])@R.T+T,np.asarray(m[1])@R.T)+tuple(m[2:])
def tabel_(F,lo,h,CZ,y0,y1,sy,st,naik=.0035):      # jarak permukaan rantai dari sumbu badan, dihaluskan supaya pelat tidak ikut lipatan
    from scipy.interpolate import RegularGridInterpolator as RG; al=np.linspace(0,2*np.pi,145); Dr=np.stack([np.sin(al),0*al,np.cos(al)],-1); ys=np.arange(y1,y0,-.006)[::-1]; R=np.array([radius(F,lo,h,np.broadcast_to([0,y,CZ],Dr.shape),Dr,.36) for y in ys])[:,:-1]; R3=np.concatenate([R]*3,1); S=N.gaussian_filter(N.maximum_filter(R3,(3,3)),(sy,st),mode='nearest'); kur=N.gaussian_filter(N.maximum_filter(np.maximum(R3-S,0),(9,9)),(3,4),mode='nearest'); S=S+np.minimum(kur,naik); n=R.shape[1]; S=S[:,n:2*n+1]; print('  sisa mm',round(np.maximum(R-S[:,:-1],0).max()*1000,1)); f=RG((ys,al),S,bounds_error=False,fill_value=None); return lambda t,y:f(np.stack(np.broadcast_arrays(np.clip(y,ys[0],ys[-1]),np.mod(np.asarray(t,float),2*np.pi)),-1)).reshape(np.broadcast(t,y).shape)
