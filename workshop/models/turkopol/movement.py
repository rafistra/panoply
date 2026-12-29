# pose dan gerak: lengan menjauh dari sarung, mengambil busur dan anak panah, memasang, menarik -> gerak.npy
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/turkopol'); from my_body import *; exec(open('/home/claude/zirah/bengkel/turkopol/my_tools.py').read())
G=np.load(D_+'genggam.npy',allow_pickle=True).item(); Zb,BK,dt=np.load(D_+'kaku_b.npy',allow_pickle=True); K,dtp=np.load(D_+'kaku_a.npy',allow_pickle=True); YN,HB_,LP,DT=dt['YN'],dt['HB'],dt['LP'],dt['DT']; NF=len(DT); JAUH=[0,-90.,0]
B=benda_('ik',lambda:[baju_tanpa_lengan('baju__rantai'),baju_tanpa_lengan('baju__pita'),D['tunik__wol'] if 0 else tanpa_lengan('tunik__wol')]+[K[n][:3] for n in('sabuk__kulit_sabuk','kabuto_mangkuk__besi','kabuto_bibir__besi_pita','selempang__tali_kulit')]+[(K[n][0]@dtp['RP'].T+dtp['TP'],None,K[n][2]) for n in('perisai__papan','perisai__muka')]+[(MANEKIN['manekin'][0],None,MANEKIN['manekin'][2][BOBOT_M['manekin'][MANEKIN['manekin'][2]].min(1)[:,0]>.97])],.005,(-.45,-1.0,-.40),(.45,.25,.40))
bk.at=B.at; _src=bk._p[bk._p.index('def ik('):bk._p.index("# ---- pedang di sarungnya")]; exec(_src.replace("abs(mw@u(mata))<.9","mw@u(mata)<.98").replace("np.arange(0,360,6)","np.arange(0,360,6 if mata is None else 3)"),bk.__dict__); ik=bk.ik      # kepalan tidak boleh berbalik arah
e3=np.eye(3); rel=lambda ps,tl,R,T:(lambda Rd,Td:(Rd[ix[tl]].T@R,Rd[ix[tl]].T@(T-Td[ix[tl]])))(*dunia(ps)); diam=lambda f:contextlib.redirect_stdout(io.StringIO())
def ik_(sd,g,titik,poros,kutub,mata=None):
    setg(G[g]); f_=io.StringIO()
    with contextlib.redirect_stdout(f_): p,E,w=ik(sd,titik,poros,kutub,mata)
    if VERB: print(f_.getvalue().rstrip())
    p=putarlengan(p,sd,PSI.get(sd,0)); return {**p,**G[g][sd]},E,w
VERB=0; PSI={'ki':0,'ka':0}
def putarlengan(p,sd,deg):     # putar lengan atas pada porosnya; siku mengimbangi sehingga tangan tetap di tempat
    if not deg: return p
    a0=u_((P['elbow']-P['shoulder'])*(1 if sd=='ki' else np.array([-1,1,1.]))); Q=sumbu(a0,deg); p=dict(p); p[f'lengan_{sd}']=p[f'lengan_{sd}']@Q; p[f'siku_{sd}']=Q.T@p[f'siku_{sd}']; return p
S_=lambda sd:P['shoulder']*(1 if sd=='ki' else np.array([-1,1,1.]))
def rangkabusur(nock,a,el,d,miring):      # arah bidik a (derajat ke kiri), el; miring: busur dimiringkan ke kanan
    a,el=W(a),W(el); f=np.array([np.sin(a)*np.cos(el),np.sin(el),np.cos(a)*np.cos(el)]); r=u_(np.cross(f,[0,1,0.])); up=np.cross(r,f); up=up*np.cos(W(miring))+r*np.sin(W(miring)); r=np.cross(f,up); Rb_=np.stack([-r,up,f],1); return Rb_,np.asarray(nock,float)+f*d-up*YN,f,up,r
KKI=[.9,-1.,-.1]; KKA=[-1.,-.15,-.12]
def bidikan(nock,a,el,d,miring=8,kka=KKA,kki=KKI,cant=25):
    Rb_,g,f,up,r=rangkabusur(nock,a,el,d,miring); h=u_((g-S_('ki'))*[1,1,1]); h=u_(h-up*(h@up)); mw=u_(.42*f+.58*h); p,E1,w1=ik_('ki','busur',g,up,kki,mw)
    ph=up*np.cos(W(cant))-r*np.sin(W(cant))*1.0; hka=u_(np.asarray(nock)+f*0-S_('ka')); q,E2,w2=ik_('ka','tali',np.asarray(nock)-ph*.012,ph,kka,f); ps={**p,**q}
    arw=np.array([-.0128-.0045,YN,0]); A=np.asarray(nock,float); D_a=Rb_@arw+g-A; D_a=u_(D_a); xf=u_(np.cross([.1,1.,.2],D_a)); RAw=np.stack([xf,np.cross(D_a,xf),D_a],1)
    return ps,(Rb_,g),(RAw,A),(E1,w1,E2,w2)
def periksa(ps,nm=''):
    V=kulitkan('tangan',ps)[0]; ki_=MANEKIN['tangan'][0][:,0]>0; print(nm,'jarak tangan ke zirah mm kiri/kanan',(B.at(V[ki_]).min()*1000).round(),(B.at(V[~ki_]).min()*1000).round())
def buka(g,sd,q=.35):   # jari agak terbuka sebelum menggenggam
    return {n:sumbu(*(lambda r:(r/max(np.linalg.norm(r),1e-9),np.degrees(np.linalg.norm(r))*q))(Ro.from_matrix(R).as_rotvec())) for n,R in G[g][sd].items()}
lr=lambda a,b,w:np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*w
if __name__=='__main__':
    VERB=1; PSI['ka']=float(os.environ.get('PSI','35'))
    I=lambda sd:{f'{q}_{sd}':np.eye(3) for q in('lengan','siku','hasta','tangan')}|{n:np.eye(3) for n in G['busur'][sd]}
    ez=lambda x:x*x*(3-2*x); trf=lambda R,T,**k:{'q':quat(R),'p':[round(float(x),5) for x in T]}|k; far=lambda t:{'t':t,'q':[0,0,0,1],'p':JAUH,'tulang':'badan'}; BU=[];PA=[];TK={i:[far(0)] for i in range(NF)}
    RBw,TBw=dt['RB'],dt['TB']; ax_=RBw[:,1]; RAw,TAw=dt['RA'],dt['TA']; dp=RAw[:,2]
    # ---- parameter bidikan: siap di depan pinggang, bidik setinggi dagu, tarik
    SIAP=dict(nock=[-.040,-.385,.370],a=42,el=-2,miring=42); BIDIK=dict(nock=[.050,-.170,.420],a=48,el=0,miring=10); TARIK=dict(nock=[-.095,-.165,.190],a=50,el=2,miring=8)
    def par(A,C,w): return {k:lr(A[k],C[k],w) for k in A}
    ps0=bidikan(d=HB_,kka=[-1,-.7,-.3],**SIAP)
    # ================= jalur dunia yang halus; lengan dihitung rapat dengan arah kepalan yang diteruskan =================
    iR=lambda A,C,w:(Ro.from_matrix(A)*Ro.from_rotvec((Ro.from_matrix(A).inv()*Ro.from_matrix(C)).as_rotvec()*w)).as_matrix()
    def jalur(Kp,t):      # Kp: (t,R,titik,kutub)
        i=max(j for j,k in enumerate(Kp) if k[0]<=t+1e-9); A=Kp[i]; C=Kp[min(i+1,len(Kp)-1)]; w=0 if A is C else (t-A[0])/(C[0]-A[0]); ts=np.array([k[0] for k in Kp]); Pq=np.array([np.r_[k[2],k[3]] for k in Kp]); q=__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator(ts,Pq)(t); return iR(A[1],C[1],w*w*(3-2*w)),q[:3],q[3:]
    def kepal(sd,ps): Rh,_=dunia(ps); m=np.eye(3) if sd=='ki' else np.diag([-1,1,1.]); return Rh[ix['tangan_'+sd]],m
    # ---- kiri
    ax_=RBw[:,1]; setg(G['busur']); p1,_,_=ik_('ki','busur',TBw,ax_,[.8,-.3,-.9]); H,_=kepal('ki',p1); mw=H@G['busur']['PM']; th1=np.arctan2(mw@RBw[:,0],mw@RBw[:,2]); Rs,Ts=ps0[1]; H,_=kepal('ki',ps0[0]); mw=H@G['busur']['PM']; th2=np.arctan2(mw@Rs[:,0],mw@Rs[:,2]); th2=th1+(th2-th1+np.pi)%(2*np.pi)-np.pi; print('putar kepalan kiri',np.degrees([th1,th2]).round())
    ob=np.array([.60,0,-.8]); Rm=Ro.from_euler('zxy',[-12,0,20],degrees=True).as_matrix(); k1=[.8,-.3,-.9]
    BP=[(11.30,RBw,TBw,k1),(11.39,RBw,TBw+ax_*.21,k1),(11.48,RBw,TBw+ax_*.45+ob*.06,[1,-.3,-.7]),(11.64,Rm,np.array([.45,-.33,.06]),[1.,-.9,-.5]),(11.86,Rs,Ts,KKI)]
    KI=[{'t':0,'pose':I('ki')},{'t':11,'pose':I('ki')},{'t':11.09,'pose':{**I('ki'),'lengan_ki':sumbu([0,0,1],24),'siku_ki':sumbu([1,0,0],12)}}]; p0,_,_=ik_('ki','busur',TBw+u_(np.array([.8,0,-.3]))*.05,ax_,k1); KI.append({'t':11.20,'pose':{**p0,**buka('busur','ki',.3)}}); BU=[]
    for t_ in np.linspace(11.30,11.86,29):
        R,T,kt=jalur(BP,t_); w=ez(np.clip((t_-11.40)/.40,0,1)); th=th1+(th2-th1)*w; VERB=int(round((t_-11.3)/.02))%4==0; p,E,w_=ik_('ki','busur',T,R[:,1],list(kt),R@np.array([np.sin(th),0,np.cos(th)])); KI.append({'t':round(float(t_),4),'pose':p,'lin':1}); BU.append((float(t_),p,R,T))
    # ---- kanan
    sg=.700; PSI_=PSI['ka']; PSI['ka']=0; oa=u_(np.array([-1,0,-.25])); kq=[-.7,-.1,-1.]; q1,_,_=ik_('ka','panah',TAw+dp*sg,dp,kq); fr=lambda po,mw_:np.stack([np.cross(po,mw_),po,mw_],1); H,m=kepal('ka',q1); mw=H@m@G['panah']['PM']; F1=fr(dp,mw-dp*(mw@dp)); H,m=kepal('ka',ps0[0]); po=H@m@G['tali']['PX']; mw=H@m@G['tali']['PM']; F2=fr(po,mw); g2=np.asarray(SIAP['nock'])-po*.012; print('putaran kepalan kanan',np.degrees(np.linalg.norm((Ro.from_matrix(F1).inv()*Ro.from_matrix(F2)).as_rotvec())).round())
    HP=[(11.44,F1,TAw+dp*sg,kq),(11.52,F1,TAw+dp*(sg+.18)+oa*.055,[-.6,-.25,-1]),(11.60,iR(F1,F2,.10),TAw+dp*(sg+.42)+oa*.16,[-.5,-.4,-1]),(11.76,iR(F1,F2,.6),np.array([-.42,-.36,.17]),[-.7,-.6,-.8]),(11.94,F2,g2,[-1,-.7,-.3])]
    KA=[{'t':0,'pose':I('ka')},{'t':11,'pose':I('ka')},{'t':11.10,'pose':I('ka')},{'t':11.22,'pose':{**I('ka'),'lengan_ka':sumbu([0,0,1],-24),'siku_ka':sumbu([1,0,0],12)}}]; q0,_,_=ik_('ka','panah',TAw+dp*sg+oa*.06,dp,kq,F1[:,2]); KA.append({'t':11.36,'pose':{**q0,**buka('panah','ka',.3)}}); PA=[]
    for t_ in np.linspace(11.44,11.94,26):
        F_,T,kt=jalur(HP,t_); w=ez(np.clip((t_-11.62)/.32,0,1)); PSI['ka']=PSI_*w; VERB=1; p,E,w_=ik_('ka','panah',T,F_[:,1],list(kt),F_[:,2])
        if w>0: p={**p,**{n:iR(G['panah']['ka'][n],G['tali']['ka'][n],w) for n in G['panah']['ka']}}
        KA.append({'t':round(float(t_),4),'pose':p,'lin':1})
        if t_<11.6401: PA.append((float(t_),p,RAw@np.eye(3) if t_<11.45 else F_@F1.T@RAw,T-(F_@F1.T@dp)*sg))
    PSI['ka']=PSI_; tA=PA[-1][0]; iA=len(PA)-1; PA.append((11.94,ps0[0],*ps0[2]))
    # ================= angkat dan tarik =================
    KI.append({'t':12.0,'pose':{n:R for n,R in ps0[0].items() if n.endswith('_ki')},'lin':1}); KA.append({'t':12.0,'pose':{n:R for n,R in ps0[0].items() if n.endswith('_ka')},'lin':1}); PA.append((12.0,ps0[0],*ps0[2])); BU.append((12.0,ps0[0],*ps0[1])); VERB=0; MAKS=[]
    n1=6; n2=10; t1,t2=12.38,12.94
    for i in range(1,n1+1): w=ez(i/n1); MAKS.append((12+(t1-12)*i/n1,par(SIAP,BIDIK,w),HB_,lr([-1,-.7,-.3],KKA,w)))
    for i in range(1,n2+1): w=i/n2; MAKS.append((t1+(t2-t1)*w,par(BIDIK,TARIK,ez(w)),HB_+(DT[-1]-HB_)*w,KKA))
    BT=[]
    for t_,pr,d,kk in MAKS:
        r=bidikan(d=d,kka=list(kk),**pr); KI.append({'t':t_,'pose':{n:R for n,R in r[0].items() if n.endswith('_ki')},'lin':1}); KA.append({'t':t_,'pose':{n:R for n,R in r[0].items() if n.endswith('_ka')},'lin':1}); PA.append((t_,r[0],*r[2])); BT.append((t_,r[0],*r[1]))
        periksa(r[0],f'{t_:.2f} d {d:.2f}')
    akhir=r; VERB=1; bidikan(d=DT[-1],kka=KKA,**TARIK); VERB=0
    sakelar=[t1+(t2-t1)*(i+.5)/9 for i in range(NF)]       # bingkai i dipakai sampai sakelar[i]
    bk_=lambda L,tl:[trf(*rel(ps,tl,R,T),t=round(t,4),tulang=tl,lin=1) for t,ps,R,T in L]
    allB=bk_(BU+BT,'tangan_ki'); pada=lambda t:min(allB,key=lambda q:abs(q['t']-t))
    benda={'perisai':[trf(dtp['RP'],dtp['TP'],t=0)],'wadah':[trf(dt['R1'],dt['T1'],t=0)],'tabung':[trf(dt['R2'],dt['T2'],t=0)]}
    benda['busur']=[trf(RBw,TBw,t=0),trf(RBw,TBw,t=11.2999)]+[q for q in allB if q['t']<sakelar[0]]+[far(round(sakelar[0],4))]
    kp=bk_(PA,'tangan_ka'); Qa,Qb=[Ro.from_quat(kp[i]['q']) for i in(iA,iA+1)]; ca=np.array(kp[iA]['p'])+Qa.apply([0,0,sg]); s1=.012; cb=np.array(kp[iA+1]['p'])+Qb.apply([0,0,s1]); mid=[]
    for w in np.linspace(0,1,13)[1:-1]: q_=Qa*Ro.from_rotvec((Qa.inv()*Qb).as_rotvec()*ez(w)); c_=lr(ca,cb,w); mid.append({'t':round(tA+(11.94-tA)*w,4),'tulang':'tangan_ka','q':q_.as_quat().round(5).tolist(),'p':(c_-q_.apply([0,0,sg+(s1-sg)*ez(w)])).round(5).tolist(),'lin':1})
    benda['panah']=[trf(RAw,TAw,t=0),trf(RAw,TAw,t=11.4399)]+kp[:iA+1]+mid+kp[iA+1:]
    for i in range(1,NF):
        a,b=sakelar[i-1],sakelar[i] if i<NF-1 else 99; L=[q for q in allB if a<q['t']<b]; benda[f'tarik{i:02d}']=[far(0),{**pada(a),'t':round(a,4)}]+L+([far(round(b,4))] if b<99 else [])
    np.save(D_+'gerak.npy',np.array([[KI,KA],benda],dtype=object),allow_pickle=True)
    for nm_,r_ in(('siap',ps0),('akhir',akhir)):      # jarak ujung busur ke zirah dan pedang
        fr=k_=(BK[NF-1] if nm_=='akhir' else {n:Zb[n] for n in Zb if n.startswith('busur')}); Q=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in fr.values()])@r_[1][0].T+r_[1][1]; O=np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in K.items() if n.startswith('sabuk')]+[titik_permukaan(D['baju__rantai'][0],D['baju__rantai'][2],.006)]); h_,j_=cKDTree(O).query(Q); i_=h_.argmin(); print('busur',nm_,'jarak terdekat mm',round(h_[i_]*1000),Q[i_].round(2))
    # tembus tangan dan lengan baju ke zirah di sepanjang gerak
    K1=D['tunik__wol']; lapis_['dl']=K1[:3]; bobot['dl']=bobot_lengan('tunik__wol',K1,-.45); far_=np.linalg.norm(np.abs(K1[0])-[.25,-.55,-.02],axis=1)<.20
    for t in np.r_[np.arange(11.05,12,.06),12,12.2,12.4,12.6,12.8,13]:
        q=pose_pada([KI,KA],t); V=kulitkan('tangan',q)[0]; k_=MANEKIN['tangan'][0][:,0]>0; L=kulitkan('dl',q)[0]; s_=lapis_['dl'][0][:,0]; ab=(np.abs(s_)>.24); print('t %.2f tangan %4.0f %4.0f  lengan baju %4.0f %4.0f'%(t,B.at(V[k_]).min()*1000,B.at(V[~k_]).min()*1000,B.at(L[ab&(s_>0)&(bobot['dl'][:,0]<.05)]).min()*1000,B.at(L[ab&(s_<0)&(bobot['dl'][:,0]<.05)]).min()*1000))
