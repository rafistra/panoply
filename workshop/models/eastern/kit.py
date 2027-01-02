# Alat bersama 39 paket Eropa Timur: lapisan kain dan rantai, sisik dan lamelar, pelindung kaku, lalu penyusunan dan ekspor.
# Dipakai dari workshop/models/<id>/build.py:  from eastern.kit import *
# Jalankan dari akar repo: python -X utf8 workshop/models/run.py workshop/models/<id>/build.py
# Semua ukuran dalam meter. Tiap lapisan dibuat di atas lapisan sebelumnya, jadi urutan pemanggilan = urutan pakai.
import os
exec(compile(open('/home/claude/zirah/bengkel/mughal/toolkit.py').read().replace("bengkel/mughal/'","bengkel/eastern/'"),'mughal/toolkit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/assemble.py').read(),'assemble.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/carry_kit.py').read(),'carry_kit.py','exec'))
SH,EL,HD=[np.array(P[k],float) for k in('shoulder','elbow','hand')]
AF1,AF2=u_(EL-SH),u_(HD-EL); AL1,AL2=float(np.linalg.norm(EL-SH)),float(np.linalg.norm(HD-EL)); ALL=AL1+AL2      # panjang lengan atas, lengan bawah, dan jumlahnya
def _medan_tipis():      # medan jarak badan sebagai berkas terpisah, supaya bisa dibaca sebagian dengan cepat
    for n in('dT','dA','no'):
        f=SINI+n+'.npy'
        if not os.path.exists(f): np.save(f,np.load(SINI+'medan.npz')[n].astype(np.float32))
_medan_tipis(); _baca=lambda n:np.load(SINI+n+'.npy').astype(np.float32)
def _medan():
    if not _MD: _MD.update({n:np.load(SINI+n+'.npy',mmap_mode='r') for n in('dT','dA')})
    return _MD
def sepanjang_lengan(aX,Y,Z):      # jarak dari sendi bahu menyusuri lengan (m), untuk sisi mana pun
    a=(aX-SH[0])*AF1[0]+(Y-SH[1])*AF1[1]+(Z-SH[2])*AF1[2]; b=(aX-EL[0])*AF2[0]+(Y-EL[1])*AF2[1]+(Z-EL[2])*AF2[2]; return np.where(b>0,AL1+b,np.minimum(a,AL1)).astype(F4)
def bobot_titik(P_):      # bobot kulit terdekat untuk titik mana pun (tengah sisik, pelat kecil); bagian badan di bawah ketiak tidak ikut lengan
    if not hasattr(bobot_titik,'t'):
        a,_,f=MANEKIN['manekin'][:3]; f=np.asarray(f); L=np.linalg.norm(np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]),axis=1)/2; i=np.repeat(np.arange(len(f)),np.maximum(3,(L/.0015**2).astype(int))); w=np.random.default_rng(0).dirichlet([1,1,1],len(i)); bobot_titik.t=(cKDTree(np.einsum('kj,kjd->kd',w,a[f[i]])),w,BOBOT_M['manekin'][f[i]])
    t,w,bm=bobot_titik.t; P_=np.asarray(P_,float); d,k=t.query(P_,k=24); h=1/(d+.004)**2; h/=h.sum(1,keepdims=True); return np.einsum('nk,nkj,nkjb->nb',h,w[k],bm[k])
def _bilah(K,nm,F,luar,teb,n=7,bahan='besi',pita='kulit',letak=(-.90,0.,.90),paku_=None,lebar=.82,tinggi=.97,w=.030):      # bilah tegak di atas alas kulit, dengan pita mendatar
    for i in range(n):
        a0=-.94+1.88*(i+.5)/n; h=.94/n*lebar; K.lembar(f'{nm}__{bahan}',lambda u,v,a0=a0,h=h:F(a0+h*np.asarray(u),tinggi*np.asarray(v)),np.linspace(-1,1,5),np.linspace(-1,1,21),teb+.0004,.0016,luar)
    for b in letak:
        K.lembar(f'{nm}__{pita}',lambda u,v,b=b:F(.985*np.asarray(u),b+w*np.asarray(v)),np.linspace(-1,1,33),np.linspace(-1,1,3),teb+.0021,.0018,luar)
        if paku_: a=-.94+1.88*(np.arange(n)+.5)/n; p=F(a,0*a+b); q=u_(luar(p)); paku(K,f'{nm}__{paku_}',p+q*(teb+.0039),q,.0030,.0018)
class Iris: pass
class KulitJalan(Kulit):      # lempeng menyusuri permukaan baris demi baris, supaya tidak memendek di lekuk pinggang
    def __init__(s,K): s.F,s.lo,s.h=K.F,K.lo,K.h
    def tempel(s,p,off=0.,ulang=5):
        p=np.asarray(p,float)
        if p.ndim!=4: return Kulit.tempel(s,p,off,ulang)
        q=[Kulit.tempel(s,p[:,0],off,ulang)]
        for i in range(1,p.shape[1]):
            v=(p[:,i]-p[:,i-1])/2; L=np.linalg.norm(v,axis=-1,keepdims=True); c=q[-1]
            for _ in range(2): n=s.n(c); d=v-n*(v*n).sum(-1,keepdims=True); c=Kulit.tempel(s,c+d/np.maximum(np.linalg.norm(d,axis=-1,keepdims=True),1e-9)*L,off,2)
            q.append(c)
        return np.stack(q,1)
class Zirah:
    """satu paket. B = medan jarak ke lapisan terluar badan dan kaki, L = ke lapisan terluar lengan; keduanya diperbarui tiap kali lapisan ditambah"""
    def __init__(s,id_):
        s.id=id_; s.D=f'/home/claude/zirah/bengkel/{id_}/'; s.K=Kaku(); s.J={}; s.W={}; s.HT={}; s.lo=np.array([-.47,yF-.04,-.40]); s.h=.004; s._B=s._L=None; s._dari=None; s.kunci='awal'; s.no=np.load(SINI+'no.npy',mmap_mode='r'); s.dT=np.load(SINI+'dT.npy',mmap_mode='r'); s.dA=np.load(SINI+'dA.npy',mmap_mode='r'); s.CZ=-.015; s.tahan=[]
    # B dan L dibaca hanya bila perlu: dari medan badan, atau dari tembolok lapisan terakhir
    def _isi(s):
        if s._B is None:
            if s._dari: s._B,s._L=[np.load(s._dari+k+'.npy').astype(np.float32) for k in('.B','.L')]
            else: s._B,s._L=_baca('dT'),_baca('dA')
    @property
    def B(s): s._isi(); return s._B
    @B.setter
    def B(s,v): s._isi(); s._B=v
    @property
    def L(s): s._isi(); return s._L
    @L.setter
    def L(s,v): s._isi(); s._L=v
    def iris(s,y0,y1=.16):
        i0=max(int(round((y0-s.lo[1])/s.h)),0); i1=min(int(round((y1-s.lo[1])/s.h)),s.B.shape[1]); lo=s.lo+[0,i0*s.h,0]; o=Iris(); n=s.B.shape; o.g=Grid(lo,lo+(np.array([n[0],i1-i0,n[2]])-.5)*s.h,s.h); o.X,o.Y,o.Z=o.g.X,o.g.Y,o.g.Z; o.B,o.L,o.no=[a[:,i0:i1] for a in(s.B,s.L,s.no)]; o.dT=s.dT[:,i0:i1]; o.aX=np.abs(o.X); o.ang=np.arctan2(o.X,o.Z+.01); return o
    def _ambil(s,nm,sumber='_k'):      # pindahkan hasil jala() ke paket; nama yang sama digabung
        m=tuple(np.asarray(a) for a in lapis.pop(sumber)[:3]); s.J[nm]=sambung([s.J[nm][:3],m]) if nm in s.J else m
    def kulit(s,nm,g,f,n): jala(g,'_k',f.astype(F4),n); s._ambil(nm)
    # ---------------- baju: tunik, kaftan, mantel, baju rantai ----------------
    def baju(s,nm,bahan,hem=-1.02,lengan=.50,tebal=.0066,jarak=.0016,longgar=.0035,lengan_prof=None,kibar=.040,lipat=.019,nl=9,pinggang=-.56,leher=-.104,kerah=0.,dekolte=.10,buka=None,buka_y=None,ikat=None,cekik=.0075,belah=(),tepi=None,tepi_w=.010,tepi_di=('leher','hem','lengan','buka'),kerut=.0014,n=20000,leher_lebar=0.,miring=0.,hem_prof=None,potong=None,tepi2=None,tepi2_w=.004):
        """hem: y tepi bawah; lengan: panjang dari sendi bahu (m, 0 = tanpa lengan); buka: None | 'belahan' | 'tengah' | 'silang' | 'samping'; belah: [(arah, y mulai)] arah depan/belakang/samping;
        lengan_prof: [(jarak, kelonggaran)]; kerah: tinggi kerah tegak; hem_prof(ang): tambahan tinggi tepi bawah menurut sudut; potong(X,Y,Z) > 0 = bagian yang dibuang"""
        o=s.iris(min(hem-.07,-.50)); g,X,Y,Z,aX,ang,no,B,L=o.g,o.X,o.Y,o.Z,o.aX,o.ang,o.no,o.B,o.L; off=tebal+jarak; top=leher+kerah; d1=np.maximum(B,Y-(top-.002)).astype(F4)
        bas=g.S(g.tutup(d1,.060,.004,2,True),.010); bdn=np.minimum(bas,d1+.004)-off-longgar*ss((top-.02-Y)/.10)
        if kerut: bdn=bdn-kerut*.9*np.sin(ang*13+1.5*no)*bump(Y,-.56,-.30,.05,.08)
        if hem<pinggang-.03:
            rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((pinggang-Y)/.14); bw=np.clip((pinggang-.06-Y)/.42,0,1); lp=np.sin(ang*nl+.9*no+.7*np.sin(ang*3))*.5+.5; rk=jatuh_kain(g,rk.copy(),-.70)-off-longgar-kibar*bw-(lipat*lp-.2*lipat)*bw**.8; bdn=bdn*(1-w)+rk*w; del rk,w,lp,bw
        if ikat is not None: bdn=bdn+cekik*np.exp(-((Y-ikat)/.026)**2)-.35*cekik*np.exp(-((Y-ikat-.055)/.030)**2)
        bdn=np.minimum(bdn,B-off).astype(F4)
        sa=sepanjang_lengan(aX,Y,Z); ada=lengan>.02; mulut=ada and getattr(s,'mulut',False)      # mulut: ujung lengan lebar terbuka, dan rok memberi jarak pada lengan
        if ada:
            pr=lengan_prof or [(0,longgar),(ALL,longgar*.6)]; lo_=np.interp(sa,[a for a,_ in pr],[b for _,b in pr]).astype(F4); lg=g.S(L,.005)-off-lo_-kerut*(1+np.sin(Y*74+1.4*no+ang*2)); lg=np.minimum(lg,L-off).astype(F4); ujung=(sa-lengan).astype(F4); lg=np.where(aX>.10,lg,.2).astype(F4); lb_=np.maximum(lg,ujung)
            b2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,(.014 if mulut else .006)-g.S(np.minimum(L-.004,lb_),.003)),bdn); k=.020
            if mulut: b2=np.where((Y<-.36)&(aX>.10),np.minimum(b2,np.maximum(bdn,B-.0012)),b2).astype(F4); lb_=np.where((Y<-.36)&(aX>.10),np.minimum(np.maximum(lb_,.006-b2),np.maximum(lb_,L-.0012)),lb_).astype(F4)      # celah di bawah ketiak tidak pernah masuk ke kulit
            kh=np.clip(.5+.5*(lb_-b2)/k,0,1); jk=lb_*(1-kh)+b2*kh-k*kh*(1-kh); jk=np.where(Y<(-.36 if mulut else -.42),np.minimum(b2,lb_),jk).astype(F4); jk=np.minimum(g.S(jk,.0035),jk+.002).astype(F4); del kh,lo_
        else: b2=bdn; lb_=None; jk=bdn
        ny=top-dekolte*np.clip(Z,-.08,.05)*(1 if kerah<.03 else .35)-miring*Z; blk=(Y-ny).astype(F4)
        if leher_lebar: blk=np.maximum(blk,np.where(Y>-.22,leher_lebar-np.hypot(X,(Z+.02)*.9),-9.)).astype(F4)
        if not ada: rl=.170; blk=np.maximum(blk,np.where(Y>-.36,(aX-rl+.030*ss((Y+.36)/.08)*np.cos(np.clip((Y+.26)/.10,-1,1)*1.57)),-.05)).astype(F4)
        if potong: blk=np.maximum(blk,potong(X,Y,Z)).astype(F4)
        yb=hem if buka_y is None else buka_y; V=np.full(g.n,-.05,F4); xo=None
        if buka=='belahan': V=np.where((Z>0)&(Y>yb),.0075*np.clip((Y-yb)/.06,0,1)-aX,-.05); xo=0*Y
        elif buka in('tengah','silang','samping'):
            xo=0*Y if buka=='tengah' else np.interp(Y,[-.62,-.40,-.24,-.13],[-.085,-.080,-.050,-.012]).astype(F4) if buka=='silang' else np.interp(Y,[-.60,-.27,-.20,-.13],[.130,.118,.075,.030]).astype(F4); V=np.where((Z>-.02)&(Y>yb),.0011-np.abs(X-xo),-.05)
        for arah,y0 in belah:
            lb=.0015+.060*np.clip((y0-Y)/.5,0,1); q=(lb-aX if arah!='samping' else lb-np.abs(Z+.02)); q=np.where(Y<y0,q,-.05); q=np.where(Z>0,q,-.05) if arah=='depan' else np.where(Z<0,q,-.05) if arah=='belakang' else np.where(aX>.05,q,-.05); V=np.maximum(V,q)
        hm=(hem+(hem_prof(ang) if hem_prof else 0)-Y).astype(F4); buang=mx(blk,V,hm).astype(F4); tb=(tebal*np.clip(np.sqrt(sum(d*d for d in np.gradient(jk,g.h))),1,1.7)).astype(F4)
        if mulut: buang=np.maximum(buang,np.where((aX>.14)&(lb_<.010),sa-lengan+tebal*1.5,-.05)).astype(F4)
        s.kulit(f'{nm}__{bahan}',g,mx(jk,-(jk+tb),buang),n)
        for tepi_,tepi_w,tb_ in ([(tepi,tepi_w,0.)] if tepi else [])+([(tepi2,tepi2_w,.0008)] if tepi2 else []):      # tepi2: pinggir kedua yang lebih sempit, di luar tepi
            bd=[]
            if 'leher' in tepi_di: bd.append(np.abs(blk+tepi_w*.5)-tepi_w*.5)
            if 'hem' in tepi_di: bd.append(np.abs(hm+tepi_w*.5)-tepi_w*.5)
            if 'lengan' in tepi_di and ada: bd.append(mx(np.abs(sa-lengan+tepi_w*.5)-tepi_w*.5,.14-aX,lb_-.016) if not mulut else mx(np.abs(sa-lengan+tebal*1.5+tepi_w*.5)-tepi_w*.5,.14-aX,lb_-.005))
            if 'buka' in tepi_di and xo is not None: bd.append(np.where((Z>-.02)&(Y>yb-.012),np.abs(X-xo)-tepi_w-(.006 if buka=='belahan' else 0),.05))
            if 'belah' in tepi_di:
                for arah,y0 in belah:
                    if arah!='samping': lb=.0015+.060*np.clip((y0-Y)/.5,0,1); bd.append(np.where((Y<y0+.01)&((Z>0) if arah=='depan' else (Z<0)),aX-lb-tepi_w,.05))
            s.kulit(f'{nm}__{tepi_}',g,mx(jk-.0019-tb_,-(jk+tb*.72),mn(*bd) if len(bd)>1 else bd[0],buang-.0009-tb_*.5),int(n*.42))
        for n_ in [f'{nm}__{bahan}']+([f'{nm}__{tepi}'] if tepi else [])+([f'{nm}__{tepi2}'] if tepi2 else []):      # di bawah ketiak: bagian badan ikut badan, bagian lengan ikut lengan
            m=s.J[n_]; v=np.asarray(m[0]); W_=seperti_kulit(m)
            if ada: da=np.abs(sampel(lb_,g.lo,g.h,v)+tebal/2); db=np.abs(sampel(np.where((Y<-.36)&(not mulut),bdn,b2).astype(F4),g.lo,g.h,v)+tebal/2); q=ss((da-db)/.012+.5); q=np.where(np.abs(v[:,0])<.10,1,q)
            else: q=np.ones(len(v))
            q=q*ss((-.380-v[:,1])/.030); W_=W_*(1-q)[:,None]; W_[:,0]+=q; s.W[n_]=W_
        if '_badan' not in s.W: v=np.asarray(MANEKIN['manekin'][0]); q=sampel(np.maximum(jk,np.where((aX>.14)&(sa>lengan-.16),.01,buang+.004) if mulut else buang+.004).astype(F4),g.lo,g.h,v); s.W['_badan']=(nm,(q<-.0005)&(v[:,1]>g.lo[1]+.01))      # bagian manekin yang tertutup penuh oleh baju pertama
        dl=np.maximum(blk,hm); B[...]=np.minimum(B,np.maximum(b2,dl));
        if ada: L[...]=np.minimum(L,np.maximum(lb_,blk))
        s.atas=jk; return s
    # ---------------- celana, pembalut, sepatu ----------------
    def celana(s,nm,bahan,bawah=-1.49,atas=None,prof=((-.72,.006),(-.95,.009),(-1.10,.007),(-1.20,.002),(-1.55,.0015)),tebal=.0076,lipat=.0030,n=11500,gombrong=0.):
        """prof: (y, kelonggaran). gombrong > 0 membuat kain jatuh menggembung di atas ikatan bawah"""
        atas=yW-.045 if atas is None else atas; o=s.iris(min(bawah-.06,-1.0),-.48); g,X,Y,Z,aX,no,B=o.g,o.X,o.Y,o.Z,o.aX,o.no,o.B; B0=B.copy()
        kk=np.minimum(g.S(g.tutup(B,.030,.006,2,True),.006),B+.004); pj=g.tutup(np.maximum(B,Y-(yH+.06)).astype(F4),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=g.S(np.minimum(kk,pj*wq+kk*(1-wq)),.004).astype(F4); del pj,wq,kk
        sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); y_=np.array([a for a,_ in prof][::-1]); q_=np.array([b for _,b in prof][::-1]); gm=np.interp(Y,y_,q_).astype(F4)
        if gombrong: gm=gm+gombrong*np.exp(-np.clip((Y-bawah-.05)/.10,0,9)**2)*ss((Y-bawah)/.04)
        f=kc-tebal-.0010-gm*(1+.10*no)-np.clip(gm/.008,0,2.2)*lipat*(.7*np.sin(sis*8+.8*no)+.3*np.sin(sis*17+no)); f=np.maximum(g.S(f.astype(F4),.004),.0035-aX-.10*ss((Y-(yC-.130))/.03)); f=np.where(Y>-.72,np.minimum(f,B0-.0024),f).astype(F4)
        tb=(tebal*np.clip(np.sqrt(sum(d*d for d in np.gradient(f,g.h))),1,2.4)).astype(F4) if lipat>=.008 else tebal      # lipatan dalam: kain tetap tebal walau medannya curam
        s.W['_celana']=(nm,None); s.kulit(f'{nm}__{bahan}',g,mx(f,-(f+tb),Y-atas,bawah-Y),n); B[...]=np.minimum(B,mx(f,Y-atas,bawah-Y)); return s
    def selubung_kaki(s,nm,bahan,atas,bawah=yA-.004,tebal=.0062,naik=.0036,gel=0.,n=8000,tutup_=.020,pola=None):
        """lapisan ketat di tungkai: stoking rantai, kaus kaki, pembalut. gel = jarak lilitan (m), 0 = polos"""
        o=s.iris(bawah-.06,atas+.06); g,X,Y,Z,aX,no,B=o.g,o.X,o.Y,o.Z,o.aX,o.no,o.B; f=np.minimum(g.S(g.tutup(B,tutup_,.005,2,True),.005),B+.002)-naik; sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2])
        if gel: q=((Y-yA)/gel+sis/(2*np.pi)+.004*no)%1; f=f-.0017*(1-q)*ss(q/.08)
        f=np.maximum(f,.0035-aX).astype(F4); at=atas(aX,Z) if callable(atas) else atas; s.kulit(f'{nm}__{bahan}',g,mx(f,-(f+tebal),Y-at,bawah-Y),n); B[...]=np.minimum(B,mx(f,Y-at,bawah-Y)); return s
    def sepatu(s,nm,bahan,tinggi=.058,sol='sol',tebal=.0046,jarak=.0012,longgar=0.,tepi=None,tepi_w=.007,lancip=0.,naik=0.,tumit=0.,miring=.02,n=6500,depan_naik=0.):
        """tinggi dari mata kaki. lancip = panjang tambahan ujung (m), naik = ujung terangkat, tumit = tinggi hak, depan_naik = bagian depan lebih tinggi (bot berkuda)"""
        at=yA+tinggi; o=s.iris(yF-.04,at+.06); g,X,Y,Z,aX,B=o.g,o.X,o.Y,o.Z,o.aX,o.B; jarak=jarak+(.0016 if tinggi>.10 else 0); n=int(n*1.3) if tinggi>.10 else n; off=tebal+jarak; kaki=g.S(g.tutup(B,.064,.006,2,True),.013)-.0030; btg=g.S(g.tutup(B,.030,.005,2,True),.007); w=ss((Y-(yA+.035))/.05); f=np.minimum(kaki*(1-w)+btg*w,B+.02-.0182*ss((Y-(yA-.046))/.030))-off-longgar*ss((Y-yA-.03)/.10)
        if lancip:
            k=(Y<yF+.05)&(Y>yF+.008)&(s.dT[:,:g.n[1]]<0); zt=Z[k].max(); xt=aX[k&(Z>zt-.012)].mean(); a=np.array([xt,yF+.030,zt-.035]); b=np.array([xt,yF+.022+naik,zt+lancip]); ab=b-a; t=np.clip(((aX-a[0])*ab[0]+(Y-a[1])*ab[1]+(Z-a[2])*ab[2])/(ab@ab),0,1); q=np.sqrt((aX-a[0]-t*ab[0])**2*.55+(Y-a[1]-t*ab[1]-naik*.0*t)**2+(Z-a[2]-t*ab[2])**2)-(.028*(1-t)**.8+.0045); k_=.022; h=np.clip(.5+.5*(q-f)/k_,0,1); f=q*(1-h)+f*h-k_*h*(1-h)
        f=np.maximum(f,.003-aX).astype(F4); mul=at-miring*ss((Z+.02)/.05)*(1 if not depan_naik else -depan_naik/max(miring,1e-6)); bw=yF-.004-tumit*0
        s.kulit(f'{nm}__{bahan}',g,mx(f,-(f+(tebal if tinggi<.10 else .0078)),Y-mul,bw-Y),n)
        if tinggi>.03:      # celana di dalam bot ditarik sedikit ke kaki supaya tidak muncul di kulit bot
            for k_ in [k for k in s.J if k.split('__')[0]!=nm and not k.startswith(nm)]:
                m=s.J[k_]; v=np.array(m[0],float); d_=sampel(f.astype(F4),g.lo,g.h,v*[1,1,1]); bt=sampel((Y-mul).astype(F4),g.lo,g.h,v); dk=np.maximum(sampel(s.dT,s.lo,s.h,v)-.0008,0); q=ss((-bt-.006)/.014)*(np.abs(d_)<.03)*(v[:,1]<at); v-=np.asarray(m[1])*np.minimum(np.clip(d_+tebal+.0042,0,.0060)*q,dk)[:,None]; s.J[k_]=(v,)+tuple(m[1:])
                if tinggi>.15 and s.W.get('_celana',(0,))[0]==k_.split('__')[0]: fc=np.asarray(m[2]); q_,u_k=potong_(s.J[k_],(bt[fc]>-.034).any(1)); s.J[k_]=tuple(q_); k_ in s.W and isinstance(s.W[k_],np.ndarray) and s.W.__setitem__(k_,s.W[k_][u_k])      # bagian celana yang jauh di dalam bot dibuang
        if tepi: s.kulit(f'{nm}__{tepi}',g,mx(f-.0014,-(f+tebal*.8),np.abs(Y-mul+tepi_w*.6)-tepi_w*.6),1700)
        j0=int((yF-g.lo[1])/g.h); al=f[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0026; a3=np.repeat(al[:,None,:],g.n[1],1); q=np.abs(Y-(yF-.0005))-.0048; s.kulit(f'{nm}__{sol}',g,np.sqrt(np.maximum(a3+.003,0)**2+np.maximum(q+.003,0)**2)-.003+np.minimum(np.maximum(a3+.003,q+.003),0),2200)
        v=np.asarray(MANEKIN['manekin'][0]); s.W['_kaki']=(nm,v[:,1]<sampel((Y-mul).astype(F4),g.lo,g.h,np.c_[v[:,0],np.full(len(v),at),v[:,2]])*-1+at-.006)
        B[...]=np.minimum(B,np.maximum(f,Y-mul)); return s
    # ---------------- sabuk kain atau kulit mengikuti badan ----------------
    def sabuk(s,nm,bahan,y=-.590,w=.0125,tebal=.0034,logam=None,ujung=.16,t0=0.,keping=0,lilit=0,miring=0.,jns_keping='bulat',besar=1.):
        """sabuk selebar 2w dengan gesper di sudut t0, ujung menjuntai, dan keping hias sebanyak `keping`. lilit > 0: selempang kain berlipat"""
        K=s.K; CZ=s.CZ; F_=np.minimum(s.B,.2); a=np.linspace(0,2*np.pi,145); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); R=[]
        for v in np.linspace(-1,1,5): c=np.stack([0*a,y+w*v+miring*np.sin(a),0*a+CZ],-1); r=radius(F_,s.lo,s.h,c,d,.42); r[-1]=r[0]; r=np.r_[np.maximum(N.gaussian_filter1d(r[:-1],3,mode='wrap'),r[:-1]-.0008),0]; r[-1]=r[0]; R.append(r)
        k=(R[4]-R[0])/2; k=N.gaussian_filter1d(k[:-1],6,mode='wrap'); k=np.r_[k,k[0]]; R=np.max([r-v*k for r,v in zip(R,np.linspace(-1,1,5))],0)+.0008
        def Sb(t,v,o=0.): t,v,o=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float),np.asarray(o,float)); r=np.interp(np.mod(t,2*np.pi),a,R)+np.interp(np.mod(t,2*np.pi),a,k)*np.clip(v,-1.1,1.1)+o; return np.stack([r*np.sin(t),y+w*v+miring*np.sin(t),CZ+r*np.cos(t)],-1)
        luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; s.Sb=Sb; s.ys=y; s.luar=luar; s.sabuk_teb=tebal
        if lilit:
            f=lambda t,v:Sb(t,v,.0030*np.abs(np.sin(v*np.pi*lilit+.35*np.sin(3*t)))+.004*(1-np.asarray(v)**2)); K.lembar(f'{nm}__{bahan}',f,np.linspace(0,2*np.pi,121),np.linspace(-1,1,lilit*6+1),0.,tebal,luar); p=Sb(t0,0,.010); K.bola(f'{nm}__{bahan}',p,w*.72,(1.1,.95,.7),2)
            for q in(-.05,.04): s._juntai(f'{nm}__{bahan}',t0+q,y-w*.3,y-ujung*(1+2*q),.0060,w*.62)
        else:
            K.lembar(f'{nm}__{bahan}',Sb,np.linspace(0,2*np.pi,121),np.linspace(-1,1,5),0.,tebal,luar)
            if logam:
                b=besar; r0=.10*b; p=np.array([Sb(t0+x,v,.0068) for x,v in((r0,-1.14),(r0,0),(r0,1.14),(.4*r0,1.40),(-.45*r0,1.28),(-.45*r0,0),(-.45*r0,-1.28),(.4*r0,-1.40))]); K.pipa(f'{nm}__{logam}',Cs(np.arange(9),np.vstack([p,p[:1]]),bc_type='periodic')(np.linspace(0,8,41)[:-1]),.0024*b,True,ns=8); K.pipa(f'{nm}__{logam}',np.array([Sb(t0+x,0,q) for x,q in((-.05*b,.0108),(.02,.0098),(r0,.0102))]),.0018*b,ns=7)
            if ujung: s._juntai(f'{nm}__{bahan}',t0-.42,y-w*.8,y-ujung,.0050,w*.86);
            if ujung and logam: s._juntai(f'{nm}__{logam}',t0-.42,y-ujung+.020,y-ujung-.002,.0042,w*.92,.0042)
            if keping and logam:
                for i in range(keping):
                    t=t0+.28+(2*np.pi-.28-.62)*i/max(keping-1,1); p=Sb(t,0,tebal+.0004); u=u_(Sb(t+.03,0)-Sb(t-.03,0)); tg=Sb(t,.5)-Sb(t,-.5); tg=u_(tg-u*(tg@u)); n=u_(np.cross(u,tg)); n=n*np.sign((n*luar(p)).sum())
                    if jns_keping=='bulat': paku(K,f'{nm}__{logam}',p,n,w*.66,.0026)
                    else: globals()['keping'](K,f'{nm}__{logam}',np.array([[1,.7],[.8,.9],[-.8,.9],[-1,.7],[-1,-.7],[-.8,-.9],[.8,-.9],[1,-.7]])*w*.80,-.0010,.0022,lambda q,p=p,n=n,u=u,tg=tg:p+q[:,:1]*u+q[:,1:2]*tg+q[:,2:]*n,.0005)
        return s
    def _juntai(s,nm,t,y0,y1,off,w,tb=.0024,n=16):      # ujung sabuk yang jatuh mengikuti baju
        y=np.linspace(y0,y1,n); d=np.array([np.sin(t),0,np.cos(t)]); p=np.stack([np.sin(t)*.05+0*y,y,s.CZ+np.cos(t)*.05+0*y],1); r=N.maximum_filter1d(radius(np.minimum(s.B,.2),s.lo,s.h,p,np.broadcast_to(d,p.shape),.36),3); q=N.gaussian_filter1d(p+d*(r+off)[:,None],.8,axis=0,mode='nearest'); s.K.isi(nm,[Sj.pita(q,np.repeat([[np.cos(t),0,-np.sin(t)]],n,0),tb,w)])
    # ---------------- sisik dan lamelar ----------------
    def _keping(s,nm,KL,C,Dn,w,h,cara,nt,na,badan=False,**k):      # lempeng kecil + bobot menurut tengahnya
        K2=Kaku(); lempeng(K2,'x',KulitJalan(KL),C,Dn,w,h,*cara,nt=nt,na=na,**k); m=K2.hasil()['x']; n=len(C); q=len(m[0])//n; ct=m[0].reshape(n,q,3).mean(1); W_=bobot_titik(ct); b=(ct[:,1]<-.392)&(badan|(sampel(s.dT,s.lo,s.h,ct)<sampel(s.dA,s.lo,s.h,ct)-.002)); W_[b]=0; W_[b,0]=1; W_=np.repeat(W_,q,0); m=(m[0],m[1],m[2],m[3])
        if nm in s.J: s.J[nm]=sambung([s.J[nm],m]); s.W[nm]=np.concatenate([s.W[nm],W_])
        else: s.J[nm]=m; s.W[nm]=W_
    def _licin(s,F_,off=.0005): g=Grid(s.lo,s.lo+(np.array(F_.shape)-.5)*s.h,s.h); q=g.S(F_,.006); return Kulit(np.minimum(q,F_+.001)-off,s.lo,s.h)
    def badan_lempeng(s,nm,bahan,y0,y1=-.200,min_=5,w=.030,h=.045,step=None,jenis='sisik',teb=.0011,nt=4,na=3,leher=lambda p:p[:,1]<-.150-.30*p[:,2],celah=None,tali=None,bulat=None,lengan_batas=.186,ragam=None,cembung=.0010,rng=None,t_dari=None,pilih=None,kali=None,miring=0.):
        """baris sisik (tepi bawah di luar) atau lamelar (tepi atas di luar) melingkari badan dari y0 sampai y1. step = jarak antarbaris di sepanjang permukaan. celah(p): titik yang dilewati, misalnya bukaan depan"""
        o_=s.iris(y0-.03,-.085); g_=o_.g; q_=g_.S(g_.tutup(o_.B,.060,.004,2,True),.012); KL=Kulit(np.minimum(q_,o_.B+.001)-.0005,g_.lo,g_.h); step=step or h*.62; CZ=s.CZ; a=np.linspace(-np.pi,np.pi,181); ys=np.arange(y0-.012,-.118,.005); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); R=np.array([radius(KL.F,KL.lo,KL.h,np.broadcast_to([0,y,CZ],d.shape),d,.42) for y in ys]); R=N.gaussian_filter(R,(1.2,2.),mode=('nearest','wrap')); P_=np.stack([R*np.sin(a),np.repeat(ys[:,None],181,1),CZ+R*np.cos(a)],-1); S_=np.concatenate([np.zeros((1,181)),np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=-1),0)]); S_=N.gaussian_filter1d(S_,6,axis=1,mode='wrap')
        rng=rng or np.random.default_rng(5); nr=int(np.ceil((np.interp(y1,ys,S_.min(1)))/step))+2; cara=(.0006,.0046) if jenis=='sisik' else (.0046,.0006); bulat=(.55 if jenis=='sisik' else 0.) if bulat is None else bulat; C=[];D_=[]; off=h if jenis=='sisik' else h
        for k in range(nr):
            if pilih and not pilih(k): continue
            s0=off+k*step; y_=np.array([np.interp(s0,S_[:,j],ys) for j in range(181)]); q=np.stack([np.stack([np.interp(y_[j],ys,P_[:,j,i]) for i in range(3)]) for j in range(181)]); mek=np.array([np.interp(y_[j]-h*.85,ys,R[:,j])/np.interp(y_[j],ys,R[:,j]) for j in range(181)]); mek=np.clip(N.gaussian_filter1d(mek,3,mode='wrap'),1,1.3); ok=(y_<y1)&leher(q)&((q[:,1]<-.345)|(np.abs(q[:,0])<lengan_batas));
            if celah is not None: ok&=~celah(q)
            if t_dari is not None: ok&=t_dari(a)
            if not ok.any(): continue
            if ok.all(): seg=[q[:-1]]; tt=True
            else:
                r0=int(np.argmin(ok)); o2=np.roll(ok[:-1],-r0%180) if not ok[r0] else ok[:-1]; q2=np.roll(q[:-1],-r0,axis=0); o2=np.roll(ok[:-1],-r0); e=np.flatnonzero(np.diff(np.r_[0,o2.astype(int),0])); seg=[q2[i:j] for i,j in zip(e[::2],e[1::2]) if j-i>2]; tt=False
            for sg in seg:
                L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([sg,sg[:1]]) if tt else sg,axis=0),axis=1))]; lb=L[-1]; m=max(1,int(round(lb/w)))
                if m<min_ and not tt: continue
                x=((np.arange(m)+(.5*(k%2) if jenis=='sisik' else 0)+(0 if tt else .5*(1-(k%2) if jenis=='sisik' else 1)))*lb/m); x=x[x<=lb] if not tt else x%lb; v=np.vstack([sg,sg[:1]]) if tt else sg; c=np.stack([np.interp(x,L,v[:,i]) for i in range(3)],1); C.append(c); D_.append(lb/m*np.interp(np.arctan2(c[:,0],c[:,2]-CZ),a,mek))
                if tali: p=KL.tempel(v[:-1] if tt else v,.0052); s._pipa_badan(f'{nm}__{tali}',N.gaussian_filter1d(p,1.,axis=0,mode='wrap' if tt else 'nearest')[::2]-[0,h*.10,0],.0011,tt)
        C=np.concatenate(C); wd=np.concatenate(D_); n0=KL.n(C); dn=u_(np.array([0,-1.,0])-n0*(n0@np.array([0,-1.,0]))[:,None]+np.stack([C[:,0],0*C[:,0],C[:,2]-CZ],1)*np.where(C[:,1:2]>-.24,3.,0)); print('  ',nm,'lempeng badan',len(C)); s._keping(f'{nm}__{bahan}',KL,C,dn,wd*(kali or (1.02 if jenis=='sisik' else 1.10)),h,cara,nt,na,bulat=bulat,teb=teb,cembung=cembung,miring=miring if jenis=='sisik' else .0010,ragam=ragam,rng=rng,badan=True); return s
    def tali_bahu(s,nm,bahan,x=.098,y0=-.300,lebar=.016,teb=.0030,logam=None,off=.0030,lebar_x=0.):
        """dua tali lebar dari dada melewati bahu ke punggung, mengikuti lapisan terluar"""
        U=s._licin(np.minimum(s.B,.2),0.).F; a=np.linspace(W(8),W(172),41); c0=np.array([x,y0,-.030])
        for sg in(1,-1):
            d=np.stack([0*a,np.sin(a),np.cos(a)],1); c=np.broadcast_to(c0*[sg,1,1],d.shape); rr=np.max([radius(U,s.lo,s.h,c+[q,0,0],d,.148) for q in(-lebar,0,lebar)],0); rr=np.maximum(N.gaussian_filter1d(rr,1.6,mode='nearest'),rr-.001); p=c+d*(rr+off+teb/2)[:,None]; m=Sj.pita(p,np.repeat([[1.,0,0]],41,0),teb,lebar); W_=bobot_titik(m[0]); k=f'{nm}__{bahan}'; W_[:]=W_*.0+W_; m=(m[0],m[1],m[2],np.zeros((len(m[0]),2)))
            if k in s.J: s.J[k]=sambung([s.J[k],m]); s.W[k]=np.concatenate([s.W[k],W_])
            else: s.J[k]=m; s.W[k]=W_
            if logam: [paku(s.K,f'{nm}__{logam}',p[i]+d[i]*(teb/2),d[i],.0042,.0026) for i in(2,38)]
        return s
    def _pipa_badan(s,nm,p,r,tutup):
        m=sambung(pipa(p,r,tutup,4)); m=(m[0],m[1],m[2],np.zeros((len(m[0]),2))); W_=bobot_titik(m[0]); b=m[0][:,1]<-.392; W_[b]=0; W_[b,0]=1
        if nm in s.J: s.J[nm]=sambung([s.J[nm],m]); s.W[nm]=np.concatenate([s.W[nm],W_])
        else: s.J[nm]=m; s.W[nm]=W_
    def jalan_lengan(s): p=np.array([[.060,-.215,-.030],[.120,-.243,-.032],SH+[0,-.004,0],SH+AF1*.09,SH+AF1*.17,EL,EL+AF2*.13,HD]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; L-=L[2]; return Cs(L,p),L
    def lengan_lempeng(s,nm,bahan,s0=-.085,s1=.17,w=.028,h=.042,step=None,jenis='sisik',teb=.0011,nt=4,na=3,setengah=None,tali=None,bulat=None,cembung=.0010,naik=.0052,ragam=None):
        """baris lempeng melingkari bahu dan lengan, dari s0 (dekat leher, negatif) sampai s1 menyusuri lengan. setengah = sudut (derajat) yang tertutup di sisi luar; None = penuh di bawah ketiak"""
        U=np.minimum(s.B,s.L); KL=s._licin(U,naik); f,_=s.jalan_lengan(); step=step or h*.62; n=int((s1-s0-h)/step)+1; cara=(.0006,.0046) if jenis=='sisik' else (.0046,.0006); bulat=(.55 if jenis=='sisik' else 0.) if bulat is None else bulat
        for sg in(1,-1):
            C=[];D_=[];wd=[]
            for k in range(n):
                x=s0+k*step; c=f(x); t=u_(f(x,1)); u=u_(np.array([.25,1.,0])-t*(t@np.array([.25,1.,0]))); v=np.cross(t,u); mx_=W(setengah) if setengah else np.interp(x,[s0,.02,.085,.11],[W(92),W(112),W(150),np.pi]); a=np.linspace(-mx_,mx_,61); m=np.array([sg,1,1.]); d=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v; c2=np.broadcast_to(c,d.shape); r=radius(KL.F,s.lo,s.h,c2*m,d*m,.20); r=N.gaussian_filter1d(r,2.,mode='wrap' if mx_>3.1 else 'nearest'); q=c+d*r[:,None]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; j=max(1,int(round(L[-1]/w))); z=(np.arange(j)+.5*((k%2) if jenis=='sisik' and mx_>3.1 else 1))*L[-1]/j; C.append(np.stack([np.interp(z,L,q[:,i]) for i in range(3)],1)*m); D_.append(np.broadcast_to(t*m,(j,3))); wd.append(np.full(j,L[-1]/j))
                if tali: s._pipa_badan(f'{nm}__{tali}',(KL.tempel(q*m,.0050)+t*m*h*.10)[::3],.0011,False)
            C,D_,wd=np.concatenate(C),np.concatenate(D_),np.concatenate(wd); s._keping(f'{nm}__{bahan}',KL,C,D_,wd*(1.02 if jenis=='sisik' else 1.08),h,cara,nt,na,bulat=bulat,teb=teb,cembung=cembung,miring=0. if jenis=='sisik' else .0010,ragam=ragam)
        return s
    def tambah_medan(s,nama_,badan=True,h=None):      # benda kaku yang sudah jadi ikut menjadi lapisan terluar, supaya lapisan berikutnya tidak menembusnya
        M=[m for n,m in {**s.J,**s.K.hasil()}.items() if n.startswith(tuple(nama_))]; kaku=set(s.K.hasil()); s.kunci=hashlib.sha1((s.kunci+'medan').encode()+b''.join(np.asarray(m[0],np.float32).tobytes() for m in M)).hexdigest(); A=np.concatenate([titik_permukaan(m[0],m[2],.0035) for m in M]); g=Grid(s.lo,s.lo+(np.array(s.B.shape)-.5)*s.h,s.h); ij=np.round((A-g.lo)/g.h).astype(int); ok=((ij>=0)&(ij<np.array(s.B.shape))).all(1); ku=np.zeros(s.B.shape,bool); ku[tuple(ij[ok].T)]=True; e=(N.distance_transform_edt(~ku)*g.h-.002).astype(F4); s.B=np.minimum(s.B,e) if kaku&{n for n in kaku if n.startswith(tuple(nama_))} else np.minimum(s.B,np.where(s.dA<s.dT-.004,.2,e)); s.L=s.L if kaku&{n for n in kaku if n.startswith(tuple(nama_))} else np.minimum(s.L,np.where(s.dA<s.dT+.004,e,.2)); return s
    # ---------------- pelindung kaku di badan, lengan, dan kaki ----------------
    def zirah_dada(s,nm,bahan,y0=-.600,y_leher=-.205,y_ketiak=-.375,ruang=.006,teb=.0016,relief=None,tepi=.0028,belakang=True,sisi=86.,lonjong=None,jns_tepi=None,nu=49,nv=37,kembang=0.,y_leher_b=-.165,bahu=.145,bawah=None):
        """zirah dada dan punggung dari lembar logam. relief(t,y): tonjolan (m). y0 tepi bawah; y_leher bagian tengah leher depan; sisi = sudut belahan samping (derajat); bawah(t): tambahan tinggi tepi bawah"""
        bd=np.minimum(s.B,.2); T=TabungBadan(bd,s.lo,s.h,s.CZ,y0-.03,-.150,ruang,*(lonjong or (None,None)),halus=(3.5,4.)); s.T=T; rel=relief or (lambda t,y:0*t); K=s.K; yb=lambda t:y0+(bawah(t) if bawah else 0*t); G=[]
        def muka_(depan):
            def F(a,b):
                a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); th=W(sisi)*a; t=th if depan else np.pi-th; xa=np.abs(a); lh=y_leher if depan else y_leher_b; yt=np.interp(xa,[0,.22,.40,.52,.60,.68,.80,1.],[lh,lh+.004,lh+.030 if depan else lh+.006,-.178,-.190,-.235,y_ketiak+.03,y_ketiak]); y=yb(t)+(yt-yb(t))*(b+1)/2; r=T.r(t,y)+rel(t,y)+kembang*np.clip((y0+.05-y)/.05,0,1)**2; x=r*np.sin(t); return np.stack([x,y,T.CZ+r*np.cos(t)],-1)
            return F
        for d in((True,False) if belakang else (True,)): g_=pelat_tepi(K,nm,muka_(d),0.,T.luar,bahan,nu=nu,nv=nv,sudut=(.0,.0),teb=teb,gulung=tepi,jns_gulung=jns_tepi); G.append(g_)
        s.GD=G; return G
    def tungkai(s,y0,y1,lebih=.004,sisi=1):      # permukaan halus di sekeliling tungkai kiri (sisi=1) untuk pelindung tulang kering dan lutut; x = jarak dari y0 ke bawah
        a=np.array([np.interp(y0,[yA,yK,yH],[J['ankle'][0],J['knee'][0],J['upper-leg'][0]]),y0,np.interp(y0,[yA,yK,yH],[J['ankle'][2],J['knee'][2],J['upper-leg'][2]])]); b=np.array([np.interp(y1,[yA,yK,yH],[J['ankle'][0],J['knee'][0],J['upper-leg'][0]]),y1,np.interp(y1,[yA,yK,yH],[J['ankle'][2],J['knee'][2],J['upper-leg'][2]])]); f,u,v=sumbu_anggota(a,b,[.10,0,1.]); return TabungAnggota(np.minimum(s.B,.2),s.lo,s.h,a,f,u,v,0.,float(np.linalg.norm(b-a)),lebih),float(np.linalg.norm(b-a))
    def pelindung_kaki(s,nm,bahan,y0=-1.060,y1=-1.545,sudut=118.,teb=.0014,lebih=.0045,relief=None,tepi=.0020,jns_tepi=None,tali=None,lutut=.0,bilah=None,nu=31,nv=41,n_tali=3,hias=None):
        """pelindung tulang kering kiri dan kanan. sudut = setengah lebar yang tertutup; relief(a,x); lutut = naiknya tepi atas di tengah; tali = bahan tali pengikat di belakang"""
        T,L=s.tungkai(y0,y1,lebih); rel=relief or (lambda a,x:0*a); K2=Kaku()
        def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x0=-lutut*np.clip(1-np.abs(a)*1.5,0,1)**.7; x=x0+(L-x0)*(1-b)/2; return T(W(sudut)*a,np.clip(x,0,L))+(np.minimum(x,0)[...,None])*T.d+T.luar(T(W(sudut)*a,np.clip(x,0,L)))/np.maximum(np.linalg.norm(T.luar(T(W(sudut)*a,np.clip(x,0,L))),axis=-1,keepdims=True),1e-9)*rel(a,x)[...,None]
        pelat_tepi(K2,nm,F,0.,T.luar,bahan,nu=nu,nv=nv,sudut=(.03,.03),teb=teb,gulung=tepi,jns_gulung=jns_tepi)
        if bilah: _bilah(K2,nm,F,T.luar,teb,**bilah)
        if hias: hias(K2,F,T)
        if tali:
            for x in np.linspace(.16,.84,n_tali)*L:
                t=np.linspace(W(sudut-10),2*np.pi-W(sudut-10),25); q=T(t,0*t+x,-lebih+.0016+(lebih+teb)*np.clip(1-np.minimum(np.arange(25),np.arange(25)[::-1])/4,0,1)); K2.isi(f'{nm}__{tali}',[Sj.pita(q,np.repeat(T.d[None],25,0),.0022,.0070)])
        for n,m in K2.hasil().items(): s.K.tambah(n,m); s.K.tambah(n,cermin([m])[0])
        return s
    def lengan_tabung(s,x0,x1,lebih=.004):      # permukaan di sekeliling lengan bawah kiri, x dari siku
        ue=u_(AF1-AF2); ue=u_(ue-AF2*(ue@AF2)); su=np.array([1.,0,0]); su=u_(su-AF2*(su@AF2)); uk=u_(ue*.35+su*.95); L_=np.where(np.abs(s.lo[0]+s.h*np.arange(s.L.shape[0]))[:,None,None]>.14,s.L,.2).astype(F4); return TabungAnggota(L_,s.lo,s.h,EL,AF2,uk,np.cross(AF2,uk),x0,x1,lebih)
    def pelindung_lengan(s,nm,bahan,x0=-.045,x1=None,sudut=100.,teb=.0014,lebih=.0040,siku=.0,tepi=.0018,jns_tepi=None,tali='kulit',relief=None,dalam=None,bilah=None,penuh=False,nu=31,nv=35,lancip=.45):
        """pelindung lengan bawah (kiri dicerminkan ke kanan). siku = panjang ujung runcing menutupi siku; dalam = bahan pelat sisi dalam pergelangan; penuh = tabung tertutup"""
        x1=AL2-.020 if x1 is None else x1; T=s.lengan_tabung(max(x0,-.05),x1+.02,lebih); rel=relief or (lambda a,x:0*a); K2=Kaku(); sd=W(179 if penuh else sudut)
        def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=(1-b)/2; x=x0+(x1-x0)*v+(0 if not siku else siku*np.abs(a)**1.6*np.clip(1-v/.30,0,1)); lb=np.interp(v,[0,.10,.3,1],[lancip,.72,1.,.92]) if siku else 1.+0*v; q=T(sd*a*lb,np.maximum(x,T.x0)); q=q+np.minimum(x-T.x0,0)[...,None]*T.d; n=T.luar(q); return q+n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9)*(rel(a,x)+.006*np.clip(1-v/.25,0,1)*(siku>0))[...,None]
        s.GL=pelat_tepi(K2,nm,F,0.,T.luar,bahan,nu=nu,nv=nv,sudut=(.02,.02),teb=teb,gulung=tepi,jns_gulung=jns_tepi)
        if bilah: _bilah(K2,nm,F,T.luar,teb,**bilah)
        if dalam:
            H=lambda a,b:T(np.pi+W(180-sudut-6)*np.asarray(a),x1-.085+.085*(1-np.asarray(b))/2); pelat_tepi(K2,nm,H,.0002,T.luar,dalam,nu=17,nv=11,sudut=(.03,.03),teb=teb,gulung=tepi,jns_gulung=jns_tepi)
        if tali and not penuh:
            for x in((x0+(x1-x0)*q) for q in((.30,.86) if not dalam else (.34,))): t=np.linspace(W(sudut-8),2*np.pi-W(sudut-8),21); q=T(t,0*t+x,-lebih+.0018+(lebih+teb)*np.clip(1-np.minimum(np.arange(21),np.arange(21)[::-1])/4,0,1)); K2.isi(f'{nm}__{tali}',[Sj.pita(q,np.repeat(AF2[None],21,0),.0022,.0065)])
        s._anggota(K2,'hasta_'); return s
    def _anggota(s,K2,tulang):      # benda kaku sisi kiri, dicerminkan ke kanan, mengikuti satu tulang lengan
        for n,m in K2.hasil().items():
            c=cermin([m])[0]; B_=np.zeros((2*len(m[0]),nb)); B_[:len(m[0]),ix[tulang+'ki']]=1; B_[len(m[0]):,ix[tulang+'ka']]=1; q=sambung([m[:4],c[:4]])
            if n in s.J: s.J[n]=sambung([s.J[n],q]); s.W[n]=np.concatenate([s.W[n],B_])
            else: s.J[n]=q; s.W[n]=B_
    def sarung_tangan(s,nm,bahan,tebal=.0016,lengan=.05):
        m,b=sarung_kulit(tebal,None,lengan); s.J[f'{nm}__{bahan}']=m; s.W[f'{nm}__{bahan}']=b; return s
exec(compile(open('/home/claude/zirah/bengkel/eastern/materials.py').read(),'eastern/materials.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/eastern/helmets.py').read(),'eastern/helmets.py','exec'))
# Tembolok: lapisan yang masukannya tidak berubah dibaca dari cache/ (tidak masuk Git). Kuncinya berantai, jadi mengubah satu lapisan menghitung ulang semua lapisan di atasnya.
import hashlib, pickle, marshal
CACHE=os.path.expanduser(os.environ.get('TMPDIR','/tmp'))+'/lapisan/'; os.makedirs(CACHE,exist_ok=True)
def _sidik(x):
    if callable(x) and hasattr(x,'__code__'): return ('f',marshal.dumps(x.__code__.replace(co_filename='',co_firstlineno=1,co_linetable=b'')),[_sidik(c.cell_contents) for c in x.__closure__ or ()],_sidik(x.__defaults__))
    if isinstance(x,np.ndarray): return x.tobytes()
    if isinstance(x,dict): return [(k,_sidik(v)) for k,v in sorted(x.items())]
    if isinstance(x,(list,tuple)): return [_sidik(v) for v in x]
    return x if isinstance(x,(int,float,str,bytes,bool,type(None))) else repr(x)
def _tembolok(nm,f):
    import functools,inspect; src=_sidik(f)
    @functools.wraps(f)
    def g(s,*a,**k):
        Z=getattr(s,'Z',s); diri=() if Z is s else (s.AX,s.AF,s.AB,s.CZ,s.Yb,s.Yt,s.pang,s.condong,_sidik(s.rim),s.v_(np.linspace(0,1,9)).tolist(),s.r_(np.linspace(0,1,9)).tolist()); Z.kunci=hashlib.sha1(pickle.dumps((Z.kunci,nm,src,diri,_sidik(a),_sidik(k)))).hexdigest(); p=CACHE+Z.id+'.'+Z.kunci[:16]
        if os.path.exists(p+'.pkl'):
            J,W_,HT,nK=pickle.load(open(p+'.pkl','rb')); Z._B=Z._L=None; Z._dari=p
            for n,m in J.items(): Z.J[n]=m
            Z.W.update(W_); Z.HT.update(HT); [Z.K.tambah(n,m) for n,ms in nK for m in [ms]]; return s
        J0=dict(Z.J); K0=Z.K; Z.K=s.K=Kaku(); r=f(s,*a,**k); baru=Z.K.hasil(); Z.K=s.K=K0; [K0.tambah(n,m) for n,m in baru.items()]
        J={n:m for n,m in Z.J.items() if J0.get(n) is not m}; np.save(p+'.B.npy',Z.B.astype(np.float16)); np.save(p+'.L.npy',Z.L.astype(np.float16)); pickle.dump((J,{n:w for n,w in Z.W.items()},dict(Z.HT),list(baru.items())),open(p+'.pkl','wb')); return r
    return g
for _n in('baju','celana','selubung_kaki','sepatu','tudung','rambut','badan_lempeng','lengan_lempeng'): setattr(Zirah,_n,_tembolok(_n,getattr(Zirah,_n)))
Helm.tirai=_tembolok('tirai',Helm.tirai)
exec(compile(open('/home/claude/zirah/bengkel/eastern/weapons.py').read(),'eastern/weapons.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/eastern/export.py').read(),'eastern/export.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/eastern/paint.py').read(),'eastern/paint.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/eastern/extras.py').read(),'eastern/extras.py','exec'))
