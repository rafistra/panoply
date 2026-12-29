# titik lengan, tangan, bilah yang masuk ke badan zirah / sarung wakizashi / sarung katana di tiap saat
from toolkit import *
M,Bb,E,j=buka_glb(AKAR+'/page/armours/masamune/model.json'); q=json.load(open(SINI+'placement.json')); tb=np.load(SINI+'do_tabel.npz')
def lk(L,so): R=L**2/(8*so); a0=-L*.5/R; s=np.linspace(0,L+.028,120); a=(s-L*.5)/R; return np.stack([R*(np.cos(a0)-np.cos(a)),R*(np.sin(a)-np.sin(a0)),0*a],-1)
def dlm(Q,c,R,T,w,t):  # kedalaman di dalam batang
    q_=(Q-T)@R; d,i=cKDTree(c).query(q_); r=q_-c[i]; e=np.sqrt((r[:,0]/w)**2+(r[:,2]/t)**2); ok=(np.abs(r[:,1])<.004); return np.where(ok,(1-e)*t,-1)
def badan(Q):
    y=Q[:,1]; f=lambda n:np.interp(-y,-tb['yo'],tb[n]); s,c=Q[:,0],Q[:,2]+.02; z=np.where(c>=0,f('ZF'),f('ZB')); e=((np.abs(s)/f('AX'))**2.7+(np.abs(c)/z)**2.7)**(1/2.7); return np.where((y<-.40)&(y>-.61),(1-e)*np.hypot(s,c)/np.maximum(e,.1),-1)
def letak(b,t,R_,T_):
    K=j['benda'][b]; a=[k for k in K if k['t']<=t][-1]; n=[k for k in K if k['t']>t]; n=n[0] if n else a; w=0 if a is n else (t-a['t'])/(n['t']-a['t']); w=w if a.get('lin') else w*w*(3-2*w)
    D=lambda k:((Ro.from_quat(k['q']).as_matrix(),np.array(k['p'])) if not k.get('tulang') else (R_[ix[k['tulang']]]@Ro.from_quat(k['q']).as_matrix(),R_[ix[k['tulang']]]@np.array(k['p'])+T_[ix[k['tulang']]]))
    (Ra,Ta),(Rb,Tb)=D(a),D(n); o=Ro.from_matrix(Ra); return (o*Ro.from_rotvec((o.inv()*Ro.from_matrix(Rb)).as_rotvec()*w)).as_matrix(),Ta+(Tb-Ta)*w
cw,ck=lk(q['Lw'],q['soriw']),lk(q['L'],q['sori']); Rw,Tw=np.array(q['Rw']),np.array(q['Tw'])
for t in [float(x) for x in (sys.argv[1].split(',') if len(sys.argv)>1 else '7.3,7.5,7.7,8,11.1,11.2,11.28,11.35,11.45,11.55,11.62,11.66,11.72,11.78,11.85,11.92,12'.split(','))]:
    ps=pose_pada(j['gerak'],t); R_,T_=dunia(ps); L=np.concatenate([posekan(n,M[n],ps,Bb[n])[0] for n in M if n.startswith(('tangan','kote__'))]); Rs,Ts=letak('sarung',t,R_,T_); Rb,Tb=letak('katana',t,R_,T_); bl=M['katana__baja'][0]@Rb.T+Tb; hg=M['katana__tali_nila'][0]@Rb.T+Tb
    f=lambda x:round(float(x.max()*1000),1)
    bd_=badan(L); sb=(bl-Ts)@Rs; di_dalam=dlm(bl,ck,Rs,Ts,.0205,.0132)
    ki=L[L[:,0]>0]; print(t,'lengan->badan',f(bd_),L[bd_.argmax()].round(2),'| lengan->wakizashi',f(dlm(L,cw,Rw,Tw,.0205,.0132)),'| bilah->badan',f(badan(bl)),'bilah->wakizashi',f(dlm(bl,cw,Rw,Tw,.0205,.0132)),'bilah->tangan kiri mm',round(cKDTree(ki).query(bl)[0].min()*1000,1),'| gagang->badan',f(badan(hg)),'| ujung bilah di sarung s',round(float(cKDTree(ck).query(((bl[np.argmax((bl-Tb)@Rb[:,1])]-Ts)@Rs))[0]*1000),1),round(float(((bl[np.argmax((bl-Tb)@Rb[:,1])]-Ts)@Rs)[1]),3))
