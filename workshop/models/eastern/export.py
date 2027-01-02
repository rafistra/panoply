# Menyatukan bagian, memasang benda di kedua tangan, menyusun gerak, dan menulis model.json. Dijalankan dari kit.py dengan exec.
import json as _json
def cari_letak(titik,dalam,ZB,HZ,r,NZ,NP,sk,hadap=50,letak=None,poros=None,putar_=range(-50,81,10),nama_='pegangan perisai',bawah=None,tegak=5.):
    """letak perisai di tangan kiri. HZ = titik genggam di ruang perisai; sumbu y perisai = arah pegangan. Hasil (R,T,jalur,KI)"""
    GS=rancang(r,nama_); setg(GS); best=None; HZ=np.asarray(HZ,float)
    for gp in letak or ([.34,-.52,.22],[.36,-.55,.20],[.38,-.52,.16],[.32,-.52,.27],[.30,-.50,.31],[.36,-.58,.18],[.40,-.56,.12],[.34,-.56,.26],[.28,-.48,.33]):
        for po in poros or ([0,1,0],[.12,1,.06],[-.12,1,0],[.05,1,-.12]):
            with contextlib.redirect_stdout(io.StringIO()): r_=ik('ki',gp,po,[[.9,-1,-.1],[1,-.45,-.3],[1,-.3,.1],[.6,-1,-.5]])
            KI={**r_[0],**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; Rh=R[i]; gw=Rh@(GS['CG']-pos[i])+T[i]; Y_=u_(Rh@GS['PX']); Y_=Y_*np.sign(Y_[1]); M0=Rh@GS['PM']; M0=u_(M0-Y_*(M0@Y_)); pts=titik(KI)
            for ro in putar_:
                Z_=sumbu(Y_,ro)@M0; Rm=np.stack([np.cross(Y_,Z_),Y_,Z_],1); Tm=gw-Rm@HZ; L=(pts-Tm)@Rm; k=(L[:,2]<.12)&(L[:,2]>-.35); k[k]=dalam(L[k,0],L[k,1]); ms=np.full(len(L),-1.); ms[k]=L[k,2]-ZB(L[k,0],L[k,1]); masuk=max(ms.max(),0); hd=np.degrees(np.arctan2(Z_[0],Z_[2])); low=(Tm+Rm@np.array([0,bawah,0]))[1] if bawah else 0; b=masuk*400+(ms>0).sum()*.03+abs(hd-hadap)*.02+abs(Z_[1])*tegak+max(0,.30-gp[0])*4+max(0,yF+.02-low)*40
                if best is None or b<best[0]: best=(b,gp,po,ro,masuk,(ms>0).sum(),hd,KI,Rm,Tm,r_)
    b,gp,po,ro,masuk,nl,hd,KI,Rm,Tm,r_=best; print('  perisai',gp,po,'putar',ro,'masuk mm',round(masuk*1000,1),'titik',int(nl),'hadap',round(float(hd)))
    KD=ik('ki',(np.array(gp)-Rm[:,2]*.07).tolist(),po,[(r_[1]-P['shoulder']).tolist()])[0]; nk={n:I3 for n in GS['ki']}|{'hasta_ki':I3,'tangan_ki':I3}
    return Rm,Tm,[{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NP,'pose':sk|nk},{'t':NP+.45,'pose':KD|buka(GS['ki'],.35)},{'t':NP+.70,'pose':KI|buka(GS['ki'],.55)},{'t':NP+.9,'pose':KI}],KI
def _badan(s,urut):      # memisah manekin: 'tubuh' di bawah baju pertama, 'telapak_kaki' di dalam sepatu; masing-masing disembunyikan begitu lapisannya selesai dipakai
    mm,bm=MANEKIN['manekin'],BOBOT_M['manekin']; f=np.asarray(mm[2]); ik=getattr(s,'ikut',{}); M_={};B_={}; sisa=np.ones(len(f),bool); SB={}; no=lambda g:urut.index(ik.get(g,g) if g not in urut else g)+.98
    for k,n in(('_badan','tubuh'),('_kaki','telapak_kaki')):
        if k in s.W:
            g,mask=s.W[k]; q=mask[f].all(1)&sisa
            if q.any(): a,u=potong_(mm,q); M_[n]=a[:3]; B_[n]=bm[u]; sisa&=~q; SB[n]=[no(g),99]
    if '_celana' in s.W: SB['braies']=[no(s.W['_celana'][0]),99]
    elif '_badan' in s.W: SB['braies']=[no(s.W['_badan'][0]),99]
    for a_,b_ in getattr(s,'tertutup',{}).items(): SB[a_]=[no(b_),99]
    a,u=potong_(mm,sisa); M_['manekin']=a[:3]; B_['manekin']=bm[u]; return M_,B_,SB
def _searah(m):      # putar segitiga yang membelakangi arah normalnya, misalnya benda putar yang dicerminkan
    V,N,F=m[:3]; F=np.asarray(F).reshape(-1,3); f=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); b=(f*N[F].sum(1)).sum(1)<0; return m if not b.any() else (V,N,np.where(b[:,None],F[:,::-1],F))+tuple(m[3:])
def _selesai(s,urut,siaga_sesudah,kanan=None,kiri=None,perisai=None,buka_=16,tekuk=8,tutup=None,batas=260000,uv=(),siaga_kiri=None):
    """urut: daftar grup menurut langkah. siaga_sesudah: nama grup terakhir sebelum senjata.
    kanan: dict(K=Kaku, nama, r, titik, poros, lantai=y pangkal di ruang benda bila berdiri di lantai, mata=arah mata bilah)
    kiri: sama, untuk benda yang dipegang tangan kiri (busur); perisai: dict(K, dalam, belakang, HZ, r, hadap, bawah)"""
    JL=dict(s.J); [JL.update({n:(sambung([JL[n][:4] if len(JL[n])>3 else tuple(JL[n][:3])+(np.zeros((len(JL[n][0]),2)),),m[:4]]) if n in JL else m)}) for n,m in s.K.hasil().items()]
    BB={}; lgn=[]
    for n in JL:
        g=n.split('__')[0]; w=s.W.get(n,s.W.get(g))
        if isinstance(w,np.ndarray):
            if len(w)<len(JL[n][0]): w=np.concatenate([w,np.repeat(np.eye(nb)[:1],len(JL[n][0])-len(w),0)])
            BB[n]=w; lgn.append(n)
        elif w=='baju': BB[n]=ke_badan(JL[n],bagi_badan(JL[n],seperti_kulit(JL[n])),-.43) if JL[n][0][:,1].min()<-.60 and False else bagi_badan(JL[n],seperti_kulit(JL[n])); lgn.append(n)
        elif w=='tudung': BB[n]=seperti_kulit(JL[n])
    buruk=[n for n,m in JL.items() if not np.isfinite(np.asarray(m[0])).all()]; assert not buruk,('ada NaN di',buruk)
    NZ=float(urut.index(siaga_sesudah)+1); sk,sa=siaga(buka_,tekuk); MB,BM,SB=_badan(s,urut); HB=np.minimum(getattr(s,'BT',s.B),.2); _bk.at=lambda p:sampel(HB,s.lo,s.h,p)
    gerak=[]; PA=sa; KIp=sk
    def taruh(d,sd,NL):
        nonlocal_={}; G=rancang(d['r'],d['nama']); GT=np.array(d['titik'],float); AR=u_(np.array(d.get('poros',(-.02,1.,.02)),float)); mata=np.array(d.get('mata',(-.25,0,1.)),float); mata=u_(mata-AR*(AR@mata)); R=np.stack([mata,AR,np.cross(mata,AR)],1); T=GT+(AR*((yF+.006-GT[1])/AR[1]-d['lantai']) if 'lantai' in d else 0)
        kw={} if d.get('bebas') else {}
        if sd=='ka': J_,PP=pegang_kanan(GT,AR,G,NZ,NL,sa,**kw)
        else:
            setg(G); K_=[[.35,-1,-.35],[.55,-1,-.30],[1,-.4,-.4],[.8,-1,-.4],[1,0,-.6],[.5,-1,-.8]]; AK,El,_=ik('ki',list(GT),list(AR),K_); DK,_,_=ik('ki',(GT+[-.03,-.01,-.07]).tolist(),list(AR),[(El-P['shoulder']).tolist()]+K_); nk={n:I3 for n in G['ki']}|{'hasta_ki':I3,'tangan_ki':I3}; PP=AK|G['ki']; J_=[{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NL,'pose':sk|nk},{'t':NL+.45,'pose':DK|buka(G['ki'],.25)},{'t':NL+.72,'pose':AK|buka(G['ki'],.45)},{'t':NL+.9,'pose':PP}]
        assert all(np.isfinite(m[0]).all() for m in d['K'].hasil().values()),('ada NaN di benda',[n for n,m in d['K'].hasil().items() if not np.isfinite(m[0]).all()])
        for n,m in d['K'].hasil().items(): JL[n]=(m[0]@R.T+T,m[1]@R.T)+tuple(m[2:])
        return J_,PP
    if kanan: j_,PA=taruh(kanan,'ka',float(urut.index(kanan['grup']))); gerak.append(j_)
    else: gerak.append([{'t':NZ+.1,'pose':{n:I3 for n in sa}},{'t':NZ+.7,'pose':sa}])
    if kiri: j_,KIp=taruh(kiri,'ki',float(urut.index(kiri['grup']))); gerak.append(j_)
    elif perisai:
        d=perisai; pos_b=[n for n in lgn if n in BB]; brg=np.concatenate([titik_permukaan(m[0],m[2],.011) for n,m in JL.items() if n not in BB]); MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}; acak=np.random.default_rng(1); pil={n:acak.permutation(len(MJ[n][0]))[:2600] for n in ['manekin','tangan']+pos_b}; sub={n:((np.asarray(MJ[n][0])[pil[n]],np.asarray(MJ[n][1])[pil[n]],np.zeros((1,3),int)),BJ[n][pil[n]]) for n in pil}
        titik=lambda KI:np.concatenate([posekan('_'+n,m,KI,b)[0] for n,(m,b) in sub.items()]+[brg]); Rm,Tm,j_,KIp=cari_letak(titik,d['dalam'],d['belakang'],d['HZ'],d['r'],NZ,float(urut.index('perisai')),sk,**{k:v for k,v in d.items() if k in('hadap','letak','poros','putar_','bawah','tegak')}); gerak.append(j_)
        for n,m in d['K'].hasil().items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
        if d.get('tali_lengan'):      # tali kedua melingkari lengan bawah, letaknya dihitung dari pose akhir
            R_,T_=dunia(KIp); i,k=ix['hasta_ki'],ix['tangan_ki']; w0=R_[k]@(pos[k]-pos[k])+T_[k] if False else T_[k]; e0=T_[ix['siku_ki']]; f=u_(w0-e0); c=w0-f*.115; lc=(c-Tm)@Rm; x_=Rm[:,1]; zb=float(d['belakang'](np.array([lc[0]]),np.array([lc[1]]))[0])+.003; ra=.052; a=np.linspace(0,np.pi,17); tpi=np.stack([lc[0]+0*a,lc[1]+(ra+.012)*np.cos(a),np.minimum(zb+.0,zb)-np.sin(a)**.7*max(abs(lc[2]-zb)+ra,.05)],1); p=tpi@Rm.T+Tm; q=sambung([Sj.pita(p,np.repeat([Rm[:,0]],17,0),.0030,.0130)]); nm=f"perisai__{d['tali_lengan']}"; JL[nm]=sambung([JL[nm][:3],q]) if nm in JL else q
    if kanan and kanan.get('dua_tangan') is not None:      # tangan kiri ikut memegang senjata yang sama
        d=kanan['dua_tangan']; G=rancang(d['r'],d['nama']); GT=np.array(d['titik'],float); AR=u_(np.array(d['poros'],float)); setg(G); K_=[[.35,-1,-.35],[.55,-1,-.30],[1,-.4,-.4],[.8,-1,-.4],[1,0,-.6]]; AK,_,_=ik('ki',list(GT),list(AR),K_); NL=float(urut.index(kanan['grup'])); nk={n:I3 for n in G['ki']}|{'hasta_ki':I3,'tangan_ki':I3}; gerak.append([{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NL,'pose':sk|nk},{'t':NL+.75,'pose':AK|buka(G['ki'],.45)},{'t':NL+.92,'pose':AK|G['ki']}])
    elif not kiri and not perisai: gerak.append([{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}])
    # pemeriksaan jarak benda tangan kanan ke baju
    if kanan:
        pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.005) for n in kanan['K'].hasil()])); q=[(round(float(pt.query(posekan('_c',JL[n],PA,BB[n])[0][::3])[0].min()*1000),1),n) for n in lgn if n in BB]; print('  benda kanan ke baju mm',sorted(q)[:3])
    HT=dict(sorted(s.HT.items(),key=lambda a:a[1][0])); HT={n:(i+1,)+tuple(v[1:]) for i,(n,v) in enumerate(HT.items()) if any(k.split('__')[0]==n for k in JL)}; HT={n:(i+1,)+tuple(v[1:]) for i,(n,v) in enumerate(HT.items())}; print('  urutan bongkar:',' '.join(HT))
    bh=s.BH; UB=tuple('__'+k for k,b in bh.items() if b.get('jenis')=='ubin')+tuple(uv)
    for n in list(JL):
        m=JL[n]; JL[n]=tuple(m) if n.endswith('__rambut') else tuple(m[:4]) if n.endswith(UB) and len(m)>3 else tuple(m[:3])
    for n in list(JL):      # jala yang terlalu besar untuk satu bagian dibelah
        if len(JL[n][0])>65000:
            f=np.asarray(JL[n][2]); h=len(f)//2
            for i,k in enumerate((np.arange(len(f))<h,np.arange(len(f))>=h)):
                a,u=potong_(JL[n],k); g,b=n.split('__'); nn=f'{g}{"" if i==0 else "_2"}__{b}'; B_=BB.get(n); BB_=None if B_ is None else B_[u]
                if i==0: a0,b0=a,BB_
                else: JL[nn]=a; BB.update({nn:BB_} if BB_ is not None else {})
            JL[n]=a0; BB.update({n:b0} if b0 is not None else {})
    print('  ',{g:sum(len(m[2]) for n,m in JL.items() if n.split('__')[0].split('_')[0]==g) for g in sorted({n.split('__')[0].split('_')[0] for n in JL})}); tk={n.split('__')[1] for n in JL if '__' in n}; 'rambut' in tk and bh.setdefault('rambut',dict(jenis='polos',warna=bh.get('rambut_kepala',{}).get('warna','#3a2a1e'),logam=0,kasar=.62,warnaTitik=True)); [bh.setdefault(k,dict(BAHAN[k])) for k in tk if k in BAHAN]; kr=sorted(tk-set(bh)); assert not kr,('bahan belum ada di materials.json',kr)
    JL={n:_searah(m) for n,m in JL.items()}
    bh={k:v for k,v in bh.items() if k in tk}; ekspor(s.id,JL|MB,BB|BM,HT,gerak,{},batas=batas); grup=sorted({('helm' if n.startswith('kabuto') else n.split('__')[0]) for n in JL if '__' in n}); print('  grup:',' '.join(grup)); ikut={g:max((u for u in urut if g.startswith(u)),key=len) for g in grup if g not in urut and any(g.startswith(u) for u in urut)}
    sisa=[g for g in grup if g not in urut and g not in ikut]; print('  grup tanpa langkah (isi ikut=):',sisa) if sisa else None
    _json.dump(dict(id=s.id,bahan=bh,urut=urut,sembunyi=SB,ikut=ikut|(s.ikut if hasattr(s,'ikut') else {}),grup=grup,tahap=[n[7:] for n in HT],jala=sorted(n for n in JL if '__' in n),siaga=NZ),open(s.D+'parts.json','w'),ensure_ascii=False,indent=1)
Zirah.selesai=_selesai
