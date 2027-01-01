# menyatukan bagian, memberi bobot tulang, menulis model.json. Dijalankan dengan exec sesudah toolkit.py
def bobot_jepang(JL,BS={}):      # BS = bobot bawaan bagian dari model samurai lama; jumlah titiknya harus sama
    BB={}
    for n,m in JL.items():
        g=n.split('__')[0]
        if n in BS and len(BS[n])==len(m[0]): BB[n]=BS[n]
        elif g in('shitagi','katabira','jubah'): BB[n]=bagi_badan(m,seperti_kulit(m))
        elif g in('lengandalam','bahukain'): BB[n]='lengan'
        elif g=='kote': BB[n]='tangan'
        elif g=='sode': x=np.asarray(m[0])[:,0]>0; B_=np.zeros((len(x),nb)); B_[x,ix['lengan_ki']]=1; B_[~x,ix['lengan_ka']]=1; BB[n]=B_
    return BB
def periksa_lengan(JL,BB,poses,benda):      # jarak benda ke lengan pada beberapa pose, mm
    for nm in benda:
        t=cKDTree(titik({n:m for n,m in JL.items() if n.startswith(nm)},.004)); print('  ',nm,'ke lengan mm',[(a,round(t.query(lengan_siaga(JL,BB,p))[0].min()*1000,1)) for a,p in poses])
def tegak_kanan(M,YP,r,NZ,NT,sa,GT=(-.345,-.470,.215),AR=(-.02,1.,.02),putar_=0.):      # tongkat panjang berdiri di kanan pemakai: pangkalnya di lantai, digenggam tangan kanan
    c,s=np.cos(W(putar_)),np.sin(W(putar_)); Ry=np.array([[c,0,s],[0,1,0],[-s,0,c]]); M={n:(m[0]@Ry.T,m[1]@Ry.T)+tuple(m[2:]) for n,m in M.items()}; return pegang_tombak(M,YP,r,NZ,NT,sa,GT,AR)
def cermin_pose(p): M_=np.diag([-1.,1,1]); return {(n[:-2]+('ki' if n.endswith('ka') else 'ka') if n[-3:] in('_ka','_ki') else n):M_@np.asarray(R)@M_ for n,R in p.items()}
def cermin_jala(m): return np.asarray(m[0])*[-1,1,1],np.asarray(m[1])*[-1,1,1],np.asarray(m[2])[:,::-1]
def tegak_kiri(M,yg,r,NZ,NT,sk,GT=(.345,-.500,.235),AR=(.02,1.,.02)):      # benda panjang tegak di tangan kiri: genggamannya di ketinggian yg pada ruang benda. Dihitung sebagai cermin tangan kanan
    G_=np.array(GT)*[-1,1,1]; J,PA=tegak_kanan_({n:cermin_jala(m) for n,m in M.items()},yg-(G_[1]-yF-.012),r,NZ,NT,cermin_pose(sk),G_,np.array(AR)*[-1,1,1]); return {n:cermin_jala(m) for n,m in J[0].items()},[{'t':x['t'],'pose':cermin_pose(x['pose'])} for x in J[1]],cermin_pose(PA)
def tegak_kanan_(*a): r=tegak_kanan(*a); return (r[0],r[1]),r[2]
def siaga_jalur(s,NZ): return [{'t':NZ+.1,'pose':{n:I3 for n in s}},{'t':NZ+.7,'pose':s}]
def pedang_masamune(NZ,NK,NH,**ganti):
    """dua pedang di sabuk beserta gerak menghunusnya, dipinjam dari zirah Masamune (ukuran badan zirahnya sama). NZ, NK, NH = langkah siaga, memasang pedang, dan menghunus (mulai 0).
    Hasil (jala, gerak, benda, pose(t)). Kelompoknya: katana, sarung, wakizashi, selempang"""
    M,_,_,j=buka_glb('/home/claude/zirah/page/armours/masamune/model.json'); D=ambil({n:m[:3] for n,m in saring(M,'katana','sarung','wakizashi','selempang').items()},**ganti); w=lambda t:round(float(NZ+t-4 if t<6 else NK+t-7 if t<9 else NH+t-11),4) if t else 0
    G=[[{**k,'t':w(k['t']),'pose':{n:Ro.from_quat(q).as_matrix() for n,q in k['pose'].items()}} for k in J] for J in j['gerak']]; return D,G,{n:[{**k,'t':w(k['t'])} for k in J] for n,J in j['benda'].items()}
def tembus(JL,BB,G,ts,lengan=('kote','lengan','bahukain','hitatare'),badan=('do__','obi','menpo','kabuto','selempang','wakizashi')):      # jarak lengan ke benda diam sepanjang gerak, mm
    t_=cKDTree(titik({n:m for n,m in JL.items() if n.startswith(badan)},.004)); o=[]
    for t in ts:
        PO=pose_pada(G,t); q=np.concatenate([posekan(n,tuple(JL[n][:3]),PO,bobot_untuk(n,JL[n],BB[n]) if isinstance(BB[n],str) else BB[n])[0] for n in BB if n.startswith('kote')]+[posekan('tangan',MANEKIN['tangan'],PO,BOBOT_M['tangan'])[0]]); q=q[np.abs(q[:,0])<.5]; d=t_.query(q)[0]; o.append((round(float(t),2),round(float(d.min())*1000,1)))
    print('  lengan ke badan mm',o)
def bobot_lengan_longgar(m,lebar=.02):      # lengan baju yang longgar: bobotnya menurut letak di sepanjang lengan, sama untuk satu lingkaran, supaya bentuknya tidak robek saat siku ditekuk
    a,b,c=[P[n] for n in('shoulder','elbow','hand')]; La,Lb=np.linalg.norm(b-a),np.linalg.norm(c-b)
    def letak(p): p=np.abs(p)*[1,0,0]+p*[0,1,1]; u1=(p-a)@u_(b-a); u2=(p-b)@u_(c-b); k=ss(((p-b)@u_(u_(b-a)+u_(c-b)))/.03+.5); return u1*(1-k)+(La+u2)*k
    V=np.concatenate([np.asarray(MANEKIN[n][0]) for n in('manekin','tangan')]); B=np.concatenate([np.asarray(BOBOT_M[n]) for n in('manekin','tangan')]); q=np.abs(V)*[1,0,0]+V*[0,1,1]; d1=np.linalg.norm(np.cross(q-a,u_(b-a)),axis=1); d2=np.linalg.norm(np.cross(q-b,u_(c-b)),axis=1); k=(np.minimum(d1,d2)<.075)&(q[:,0]>.15); uv=letak(V); p=np.asarray(m[0]); up=letak(p); O=np.zeros((len(p),nb))
    for sg in(1,-1):
        kk=k&(V[:,0]*sg>0); g=np.linspace(-.06,La+Lb+.06,80); W_=np.exp(-((g[:,None]-uv[kk][None])/lebar)**2/2)+1e-12; R=W_@B[kk]; R/=R.sum(1,keepdims=True); j=p[:,0]*sg>0; O[j]=np.stack([np.interp(up[j],g,R[:,i]) for i in range(nb)],1)
    return O
