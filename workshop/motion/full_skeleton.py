"""rangka lengkap + bobot tubuh di pose ikat yang sama dengan zirah. hasil: gerak/skeleton.npz"""
import os,sys; os.chdir('/home/claude/zirah'); sys.path.insert(0,'/home/claude/zirah')
import io,contextlib,json
sys.argv=['x','male']
src=open('skeleton.py').read().split('# ---- arah tangan kiri ----')[0]
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(src)
R=json.load(open('mh/makehuman/data/rigs/default.mhskel')); JN=R['joints']; jt=lambda b,e='head':v[np.array(JN[f'{b}____{e}'])].mean(0)
sisi=lambda n,p:p*np.array([1 if n.endswith('ki') else -1,1,1])
N_=['pinggul','perut','dada','leher','kepala']; I_=[-1,0,1,2,3]
hip=J['upper-leg'].copy(); knee=J['knee'].copy(); ank=J['ankle'].copy()
P_=[np.array([0,(hip[1]+jt('spine05')[1])/2,jt('spine05')[2]]),jt('spine04'),jt('spine02'),jt('neck01'),jt('head')]
P_=[np.array([0,p[1],p[2]]) for p in P_]
for sd in('ki','ka'):
    o=len(N_); N_+=[f'selangka_{sd}']; I_+=[2]; P_+=[sisi(sd,jt('clavicle.L'))]
    b=nama.index('lengan_'+sd)
    for i in range(b,b+19): 
        N_.append(nama[i]); I_.append(o if i==b else o+1+(induk[i]-b)); P_.append(pos[i])
    o=len(N_); toe=jt('toe1-1.L'); N_+=[f'paha_{sd}',f'betis_{sd}',f'kaki_{sd}',f'jarik_{sd}',f'lutut_{sd}']; I_+=[0,o,o+1,o+2,o]; P_+=[sisi(sd,hip),sisi(sd,knee),sisi(sd,ank),sisi(sd,np.array([toe[0],toe[1],toe[2]])),sisi(sd,knee)]
P_=np.array(P_); ix2={n:i for i,n in enumerate(N_)}
def peta(b):
    sd='_ki' if b.endswith('.L') else '_ka' if b.endswith('.R') else ''; n=b[:-2] if sd else b
    if n in('root','pelvis','spine05'): return 'pinggul'
    if n in('spine04','spine03'): return 'perut'
    if n in('spine02','spine01','breast'): return 'dada'
    if n.startswith('neck'): return 'leher'
    if n in('clavicle','shoulder01'): return 'selangka'+sd
    if n.startswith('upperleg'): return 'paha'+sd
    if n.startswith('lowerleg'): return 'betis'+sd
    if n=='foot': return 'kaki'+sd
    if n.startswith('toe'): return 'jarik'+sd
    if n.startswith(('upperarm','lowerarm','wrist','metacarpal','finger')): return None
    return 'kepala'
T=np.zeros((len(v),len(N_)))      # bagian yang bukan lengan
for b_,q in W.items():
    t=peta(b_)
    if t: q=np.array(q); T[q[:,0].astype(int),ix2[t]]+=q[:,1]
bb=np.unique(Fb); s_=T.sum(1); print('titik tubuh',len(bb),'tanpa bobot non-lengan',(s_[bb]<.02).sum())
np.savez('gerak/skeleton.npz',nama=np.array(N_),induk=np.array(I_),pos=P_,v=v[bb],T=T[bb],s=s_[bb],wa=wa[bb],yW=yW,yC=yC,yF=yF)
for n,i,p in zip(N_,I_,P_):
    if 'jari' not in n or 'jarik' in n: print(n,N_[i] if i>=0 else '-',p.round(3))
print('pinggang',yW,'selangkang',yC,'lantai',yF)
