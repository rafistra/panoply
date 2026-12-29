import sys,io,contextlib
from export_model import *
f=io.StringIO(); S={s:J['shoulder']*[1 if s=='ki' else -1,1,1] for s in('ki','ka')}; E={s:J['elbow']*[1 if s=='ki' else -1,1,1] for s in('ki','ka')}; H={s:J['hand']*[1 if s=='ki' else -1,1,1] for s in('ki','ka')}
BB=26; rng=np.random.default_rng(3); PG={s:pegang(s,G) for s in('ki','ka')}
def rk(a,b): # putaran terpendek
    v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c+1e-9)
def nilai(s,p,b,t,kut,pedang=False):
    ph=R_(0 if pedang else 30); t=u_(t-b*(t@b)); Y=np.cos(ph)*b+np.sin(ph)*t; Z=np.sin(ph)*b-np.cos(ph)*t; Rb=np.stack([np.cross(Y,Z),Y,Z],1); R,T=PG[s]; Rh=Rb@R.T; W=p-Rh@T
    a=E[s]-S[s]; b_=H[s]-E[s]; L1,L2=np.linalg.norm(a),np.linalg.norm(b_); d=W-S[s]; D=np.linalg.norm(d); kur=max(0,D-(L1+L2)*.985); D=min(D,(L1+L2)*.985); e=u_(d); x=(L1*L1-L2*L2+D*D)/(2*D); h=np.sqrt(max(0,L1*L1-x*x)); k=u_(kut-e*(kut@e)); El=S[s]+e*x+k*h; Wr=S[s]+e*D
    fa=u_(Wr-El); q1=rk(u_(a),u_(El-S[s])); q2=rk(q1@u_(b_),fa)@q1; tek=np.degrees(np.arccos(np.clip(fa@(Rh@u_(b_)),-1,1))); M=q2.T@Rh; q=Ro.from_matrix(M).as_quat(); tw=2*np.degrees(np.arctan2(q[:3]@u_(b_),q[3])); tw-=np.round(tw/360)*360
    return tek,tw,kur,El,Wr
def cari(s,p0,b0,t0,k0,rp=.05,rb=.25,rt=.8,rk_=.7,n=16000,syarat=None,pedang=False,zmaks=.02):
    best=None
    for i in range(n):
        w=1 if i<n//2 else .25; c=(p0,u_(b0),u_(t0),u_(k0)) if i<n//2 or best is None else best[1]
        p=c[0]+rng.normal(0,rp*w,3); b=u_(c[1]+rng.normal(0,rb*w,3)); t=u_(c[2]+rng.normal(0,rt*w,3)); k=u_(c[3]+rng.normal(0,rk_*w,3))
        tek,tw,kur,El,Wr=nilai(s,p,b,t,k,pedang); sg=1 if s=='ki' else -1
        q=max(0,tek-BB)*1.4+max(0,abs(tw)-55)*.6+max(0,np.degrees(np.arccos(np.clip(k@u_(k0),-1,1)))-35)*1.5+max(0,np.degrees(np.arccos(np.clip(t@u_(t0-b*(t0@b)),-1,1)))-15)*.35+max(0,El[2]-zmaks)*400+kur*3000+np.linalg.norm((p-p0)/rp)**2*2+np.degrees(np.arccos(np.clip(b@u_(b0),-1,1)))*1.+max(0,.27-sg*El[0])*800*(El[1]<-.2)+(syarat(p,b,t,El) if syarat else 0)
        if best is None or q<best[0]: best=(q,(p,b,t,k),tek,tw,El)
    q,(p,b,t,k),tek,tw,El=best; r=lambda v:[round(float(x),3) for x in v]; return dict(q=round(q,1),tek=round(tek),pun=round(tw),p=r(p),laras=r(b),atas=r(t),kutub=r(k),siku=r(El))
if __name__=='__main__':
    A=np.array
    def kini(n,s,p,b,t,k,ped=False):
        v=nilai(s,A(p,float),u_(A(b,float)),u_(A(t,float)),u_(A(k,float)),ped); print('kini',n,round(v[0]),round(v[1]),v[3].round(2))
    kini('KA','ka',[-.300,-.500,.265],[-.05,1.,.16],[.25,.16,-1.],[-1,-.2,-.6]); kini('KI','ki',[.372,-.700,.150],[.10,-.86,.50],[0,.50,.86],[.5,-.3,-1])
    kini('dua','ki',[.455,-.115,.10],[.42,.90,.12],[-.90,.42,-.1],[.6,-1,-.25]); kini('bid','ka',[-.185,-.235,.52],[.06,.05,1],[-.55,.83,0],[-.7,-1,-.1]); kini('biL','ki',[.335,-.64,.22],[.15,-.75,.62],[0,.62,.75],[.5,-.4,-1]); kini('ped','ka',[-.33,-.15,.395],[-.06,1,.1],[0,0,-1],[-.7,-1,-.1],True)
    for y,z,bb in((-.27,.50,40),(-.30,.47,38),(-.36,.44,34)):
        BB=bb; print('bid',y,cari('ka',A([-.20,y,z]),A([.03,.03,1]),A([-.55,.83,0]),A([-.7,-1,-.1]),rb=.05,rp=.03,zmaks=.2))
    BB=32; print('ped',cari('ka',A([-.33,-.18,.38]),A([-.06,1,.10]),A([0,0,-1]),A([-.7,-1,-.1]),pedang=True,rb=.10,zmaks=.12))
    BB=28; print('dua',cari('ki',A([.47,-.17,.16]),A([.30,.92,.10]),A([-.9,.42,-.1]),A([.6,-1,-.25]),rb=.15))
    print('dua2',cari('ki',A([.44,-.20,.24]),A([.15,.95,.10]),A([-.6,.2,-.6]),A([.6,-1,-.25]),rb=.15,zmaks=.06))
