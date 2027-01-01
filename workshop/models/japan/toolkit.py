# Alat bersama semua paket zirah Jepang yang baru (domaru, haramaki, haraate, mogami, ashigaru, nanban, niodo, tatami, shinsengumi, tanko, keiko, menko).
# Tiap paket punya toolkit.py pendek: ID='domaru', lalu menjalankan berkas ini dengan exec. Bagian dasar dipinjam dari tadakatsu/ dan model samurai lama.
# Sebelum paket pertama: run.py tadakatsu/<cloth, legs, kote, shoulders, mask, body>.py (hasilnya .npy, tidak masuk Git).
import os
TD='/home/claude/zirah/bengkel/tadakatsu/'
exec(compile(open(TD+'toolkit.py').read().replace("bengkel/tadakatsu/'","bengkel/'+ID+'/'"),'tadakatsu/toolkit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/assemble.py').read(),'assemble.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/carry_kit.py').read(),'carry_kit.py','exec'))
g1=lambda a,s=2.5,**q:N.gaussian_filter1d(a,s,mode=q.get('mode','nearest')); arah=lambda p:np.stack([np.sin(p),0*p,np.cos(p)],-1); OO=np.array([0,0,-.02]); rd=lambda Q:(Q-OO)*[1,0,1]
def _di(tmp,f):      # jalankan f dengan SINI sementara diarahkan ke folder lain, supaya medan jarak tidak dihitung ulang tiap paket
    def g(*a,**k):
        global SINI; s=SINI; SINI=tmp
        try: return f(*a,**k)
        finally: SINI=s
    return g
irisan=_di(TD,irisan); medan=_di(TD,medan); _medan=_di(TD,_medan)
dasar=lambda f:np.load(TD+f+'.npy',allow_pickle=True).item()
def ambil(L,**ganti):      # bagian dari kumpulan jala, bahannya diganti: ambil(D,kain_baju='rami') -> nama baru; kunci yang tidak disebut tetap
    o={}
    for n,m in L.items(): g,b=n.split('__'); k=g+'__'+ganti.get(b,b); o[k]=sambung([o[k],m]) if k in o else tuple(m)
    return o
def saring(L,*awal): return {n:m for n,m in L.items() if n.startswith(awal)}
def samurai_lama(*awal):      # jala dan bobot dari model samurai 1300: hitatare, kote, suneate, eboshi, sepatu, tachi, yumi
    M,Bb,_,_=buka_glb('mannequin_samurai'); return saring({n:m[:3] for n,m in M.items()},*awal),saring(Bb,*awal)
def batang_tubuh(Q,batas=.0): m=_medan(); return Q[sampel(m['dT'],_LO,.004,Q)<sampel(m['dA'],_LO,.004,Q)-batas]      # titik kain di badan saja, tanpa lengan
def titik(L,h=.005,*awal): return np.concatenate([titik_permukaan(np.asarray(m[0]),np.asarray(m[2]),h) for n,m in L.items() if not awal or n.startswith(awal)])
# ================= badan: permukaan S(t,y), t = sudut dari depan (kiri pemakai positif) =================
class Badan:
    """penampang lonjong tiap tinggi: AX setengah lebar, ZF ke depan, ZB ke belakang. Diambil dari zirah Tadakatsu, lalu boleh diubah; kain di dalamnya selalu tertutup"""
    def __init__(s,kain=None,ruang=.0035,ubah=None,pang=2.7,bibir=.007,yb=-.584):
        q=np.load(TD+'do_tabel.npz'); s.yo=q['yo']; s.AX,s.ZF,s.ZB=[q[n].copy() for n in('AX','ZF','ZB')]; s.n=pang; s.bibir=bibir; s.yb=yb
        if ubah: s.AX,s.ZF,s.ZB=[np.asarray(a,float) for a in ubah(s.yo,s.AX,s.ZF,s.ZB)]
        if kain is not None:
            kain=batang_tubuh(kain)
            for _ in range(8):
                p=kain[(kain[:,1]<-.20)&(kain[:,1]>-.64)&(np.abs(kain[:,0])<np.interp(-kain[:,1],[.20,.36,.42],[.125,.150,.30]))]; t=np.arctan2(p[:,0],p[:,2]+.02); r=np.hypot(p[:,0],p[:,2]+.02); k=r+ruang-np.linalg.norm(rd(s(t,p[:,1])),axis=1)
                if k.max()<2e-4: break
                i=np.clip(np.round((s.yo[0]-p[:,1])/(s.yo[0]-s.yo[1])).astype(int),0,len(s.yo)-1); z=np.abs(t)
                for A,m in((s.ZF,z<W(50)),(s.AX,(z>=W(40))&(z<W(140))),(s.ZB,z>W(130))):
                    d=np.zeros(len(s.yo)); np.maximum.at(d,i[m],np.maximum(k[m],0)); A+=np.maximum(g1(N.maximum_filter1d(d,3),1.2),d*.9)
            print('badan: kain paling menonjol mm',round(k.max()*1000,1))
    def __call__(s,t,y,tam=0.):
        t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); f=lambda q:np.interp(-y,-s.yo,q); a,c=np.sin(t),np.cos(t); z=np.where(c>=0,f(s.ZF),f(s.ZB)); r=1/((np.abs(a)/f(s.AX))**s.n+(np.abs(c)/z)**s.n)**(1/s.n)+tam+s.bibir*ss((s.yb-y)/.022); return np.stack([r*a,y,-.02+r*c],-1)
    def sudut(s,x,y,dep=True):      # sudut tempat permukaan berjarak x dari garis tengah
        t=np.linspace(0,np.pi/2,120); y=np.atleast_1d(np.asarray(y,float)); return np.array([np.interp(xx,s(t if dep else np.pi-t,yy)[:,0],t) for yy,xx in zip(y,np.broadcast_to(x,y.shape))])
    def lebar(s,dep,y0,y1,tabel_):      # potongan atas dada atau punggung, lebarnya mengikuti tabel_ (-y, setengah lebar). Hasil S(a,v)
        yy=np.linspace(y0,y1,30); t=np.minimum(s.sudut(np.interp(-yy,*tabel_),yy,dep),W(88)); f=lambda y:np.interp(-np.asarray(y,float),-yy,t)
        def S(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=y0+(y1-y0)*v; return s(a*f(y) if dep else np.pi-a*f(y),y)
        S.sudut=f; return S
    def keliling(s,t0,t1,y0,y1,tam=None):      # potongan keliling dari sudut t0 sampai t1. tam(a,v): tambahan jarak, misalnya ujung yang menindih
        def S(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); return s(t0+(t1-t0)*(a+1)/2,y0+(y1-y0)*v,tam(a,v) if tam else 0.)
        return S
    def titik(s,x,y,o=0.,dep=True): t=s.sudut(np.array([abs(x)]),np.array([y]),dep)[0]*np.sign(x or 1); return s(t if dep else np.pi-t,y,o)
# ================= sisik bertali dan papan =================
def silang(k,nm,S,a,v,off,rujuk,w,h=.0042,tb=.0011):      # jahitan silang (hishinui): dua pita pendek bersilang, a = daftar letak mendatar, w = setengah lebar dalam parameter a
    for c in np.atleast_1d(a):
        for sg in(-1,1):
            q,n=tata(S,np.array([c-w,c+w]),np.array([v-sg*h,v+sg*h]),off,rujuk); d=u_(q[1]-q[0]); s_=np.cross(n[0],d)*tb; V=np.array([q[0]-s_,q[0]+s_,q[1]+s_,q[1]-s_]); k.tambah(nm,(V,np.stack([n[0],n[0],n[1],n[1]]),np.array([[0,1,2],[0,2,3]]) if np.cross(V[1]-V[0],V[2]-V[0])@n[0]>0 else np.array([[0,2,1],[0,3,2]])))
def sisik(k,nm,S,n,rujuk,tali,nu=25,lebar=.0085,tumpuk=.0046,teb=.0030,tindih=.12,tepi='tepi_lak',mimi=None,hishi=None,H=None,tutup=True):
    """n tingkat sisik kecil berlak yang diikat tali rapat (kebiki). S(a,v): a -1..1, v 0..1. tali = nama bahan, atau daftar bahan tiap tingkat dari atas.
    mimi = tali tepi kiri dan kanan; hishi = (bahan, baris) jahitan silang di tingkat terbawah, tingkat itu memakai bahan <tali>_akhir"""
    H=np.linspace(0,1,n+1) if H is None else H; us=np.linspace(-1,1,nu); Wd=np.linalg.norm(np.diff(S(us,us*0+H[-1]),axis=0),axis=1).sum()/2; m=max(1,round(2*Wd/lebar/16))
    for i in range(n):
        a,b=H[i],H[i+1]; t=b-a; akhir=hishi and i==n-1; vs=np.linspace(a,b+t*tindih*(i<n-1),4); of=lambda V,a=a,t=t:tumpuk*(1-np.clip((V-a)/t,0,1))+.0004; bh=tali if isinstance(tali,str) else tali[i]; bh+='_akhir' if akhir else ''
        k.isi(nm+'__'+bh,muka(S,us,vs,of,teb,rujuk,uv=lambda U,V,a=a,t=t:np.stack([(U+1)/2*m,(1-np.clip((V-a)/(t*(1+tindih)),0,1))*.91],-1)))
        q,_=tata(S,us,us*0+vs[-1],of(np.array(vs[-1]))+teb*.5,rujuk); k.pipa(nm+'__'+tepi,q,.0016,ns=4)
        if i==0 and tutup: q,_=tata(S,us,us*0+a,of(np.array(a))+teb*.5,rujuk); k.pipa(nm+'__'+tepi,q,.0017,ns=4)
        if mimi:
            for sg in(-1,1): vv=np.linspace(a+t*.02,b-t*(.03 if i<n-1 else .42),4); q,_=tata(S,sg*(1-.0035/Wd),vv,of(vv)+teb*.7,rujuk); k.pipa(nm+'__'+mimi,q,.0032,ns=6)
        if akhir:
            c=int(2*Wd/.0125)
            for r in range(hishi[1]): silang(k,nm+'__'+hishi[0],S,np.linspace(-.90,.90,c),a+t*(.66+.20*r),teb+float(of(a+t*(.66+.20*r)))+.0005,rujuk,.0042/Wd,t*.055)
    return H
def papan(k,nm,S,n,rujuk,lak='lak',tali='tali_nila',kolom=(-.45,0,.45),nu=25,tumpuk=.0050,teb=.0024,tindih=.10,tepi='tepi_lak',H=None,hishi=None,rt=.0021,jarak=.0040,gulung=.0019,uv=None):
    """n papan utuh (ita-mono) bertingkat dengan tali jarang berpasangan (sugake); tepi tiap papan digulung sedikit"""
    H=np.linspace(0,1,n+1) if H is None else H; us=np.linspace(-1,1,nu); Wd=np.linalg.norm(np.diff(S(us,us*0+H[-1]),axis=0),axis=1).sum()/2; ofk=lambda V,a,t:tumpuk*(1-np.clip((V-a)/t,0,1))+.0004
    for i in range(n):
        a,b=H[i],H[i+1]; t=b-a; vs=np.linspace(a,b+t*tindih*(i<n-1),4); of=lambda V,a=a,t=t:ofk(V,a,t); k.isi(nm+'__'+(lak if isinstance(lak,str) else lak[i]),muka(S,us,vs,of,teb,rujuk,uv=uv))
        for V in((vs[0],vs[-1]) if i in(0,n-1) else (vs[0],)): q,_=tata(S,us,us*0+V,of(np.array(V))+teb*.5,rujuk); k.pipa(nm+'__'+tepi,q,gulung,ns=4)
        for c in kolom:
            for s_ in(-1,1):
                cc=c+s_*jarak/Wd; q,_=tata(S,cc,a+t*.24,of(a+t*.24)+teb+.0003,rujuk); biji(k,nm+'__'+tali,q,.0027)
                if i<n-1: vv=np.linspace(a+t*.55,b+t*.22,3); q,_=tata(S,cc,vv,np.array([of(a+t*.55)+teb+.0002,ofk(b,b,t)+teb+.0014,ofk(b+t*.22,b,t)+teb+.0004]),rujuk); k.pipa(nm+'__'+tali,q,rt,ns=4)
        if hishi and i==n-1:
            for r in range(hishi[1]): silang(k,nm+'__'+hishi[0],S,np.linspace(-.88,.88,int(2*Wd/.0150)),a+t*(.52+.24*r),teb+float(of(a+t*(.52+.24*r)))+.0005,rujuk,.0042/Wd,t*.055)
    return H
def tabel_luar(Q,y0,y1,nt=72,ny=58):      # jari-jari terluar titik Q di sekeliling badan, fungsi (y, sudut)
    t=np.arctan2(Q[:,0],Q[:,2]+.02); r=np.hypot(Q[:,0],Q[:,2]+.02); g=np.linspace(y0,y1,ny); G=np.zeros((ny,nt)); iy=np.round((y0-Q[:,1])/(g[0]-g[1])).astype(int); it=np.round((t%(2*np.pi))/(2*np.pi/nt)).astype(int)%nt; k=(iy>=0)&(iy<ny); np.maximum.at(G,(iy[k],it[k]),r[k]); G=N.maximum_filter(G,(3,3),mode=('nearest','wrap')); f=tabel(-g,np.arange(nt+1)*2*np.pi/nt,np.concatenate([G,G[:,:1]],1)); return lambda y,t:f(-np.asarray(y,float),np.mod(t,2*np.pi))
def rok(k,nm,T,sudut_,Y0,Y1,w0,w1,halang,pasang,ruang=.0055,lengkung=.018,mekar=.03,yt=-.594,tali=None,kolom_tali=(-.80,-.28,.28,.80),rt=.0026,sela=.0045):
    """panel kusazuri yang tergantung dari tepi badan T. sudut_ = daftar sudut tengah (derajat); halang = titik lapisan di bawahnya; pasang(S,rujuk,j) membuat isi panel. Hasil: daftar S(a,v)"""
    Y0s,Y1s=Y0,Y1; Tg=tabel_luar(batang_tubuh(halang),-.60,np.min(Y1)-.02); PN=[]; vv=np.linspace(0,1,31); yf=yt if callable(yt) else (lambda t:yt)      # Y0, Y1 boleh daftar per panel; yt boleh fungsi sudut: tali lalu keluar dari balik tepi pelat
    for j,tc in enumerate(sudut_):
        Y0=Y0s[j] if np.ndim(Y0s) else Y0s; Y1=Y1s[j] if np.ndim(Y1s) else Y1s
        tc=W(tc); d=arah(np.array(tc)); t=np.array([np.cos(tc),0,-np.sin(tc)]); mid=T(tc,yf(tc)-.011,0.); o0=float((mid-OO)@d)+sela; butuh=np.zeros(31); o=np.linspace(.08,.36,280); wj=(w0[j] if np.ndim(w0) else w0),(w1[j] if np.ndim(w1) else w1)
        for i,v_ in enumerate(vv):
            w=wj[0]+(wj[1]-wj[0])*v_; y=Y0+(Y1-Y0)*v_
            for a_ in np.linspace(-1,1,9): oo=o-lengkung*abs(a_)**2; r=np.hypot(oo,a_*w); kk=np.where(r>Tg(y+0*o,tc+np.arctan2(a_*w,oo))+ruang)[0]; butuh[i]=max(butuh[i],o[kk[0]] if len(kk) else .36)
        m=np.maximum(butuh,o0+mekar*vv); pt=[(0.,o0)]; i=0
        while i<30: sl=(m[i+1:]-pt[-1][1])/(vv[i+1:]-pt[-1][0]); q=int(np.argmax(sl))+i+1; pt.append((vv[q],m[q])); i=q
        ot=np.interp(vv,*np.array(pt).T); ot=np.maximum(g1(ot,1.5),ot)
        def S(a,v,d=d,t=t,ot=ot,wj=wj,Y0=Y0,Y1=Y1): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); return OO+d*(np.interp(v,vv,ot)-lengkung*np.abs(a)**2)[...,None]+t*(a*(wj[0]+(wj[1]-wj[0])*v))[...,None]+np.array([0,1.,0])*(Y0+(Y1-Y0)*v)[...,None]
        rr=lambda Q,d=d:d+0*Q; PN.append(S); pasang(S,rr,j)
        if tali:      # yurugi: tali penggantung dari tepi badan zirah
            for a in kolom_tali: q1,_=tata(S,a,.035,.0082,rr); t0=np.arctan2(q1[0],q1[2]+.02); t0=tc+np.clip((t0-tc+np.pi)%(2*np.pi)-np.pi,-.4,.4)*.96; y_=float(yf(t0)); dl=callable(yt); q0=T(t0,y_+(.012 if dl else 0),-.0012 if dl else .0052); q2=T(t0,y_-.012,.0012 if dl else .0066); k.pipa(nm+'__'+tali,np.array([q0,q2,(q2+q1)/2+d*.002,q1]),rt,ns=5); dl or biji(k,nm+'__'+tali,q0,.0036)
    return PN
# ================= tali bahu (watagami) =================
class TaliBahu:
    """pita di atas bahu kiri dari dada ke punggung: S(ph,b), b -1..1 melintang. Mengikuti titik kain Q, mulai dari tepi dada (yd) sampai tepi punggung (yp)"""
    def __init__(s,T,Q,yd,yp,XT=.112,XL=.024,ruang=.0045,od=.0065,op=.0065):
        s.c=np.array([-.300,-.020]); s.XT,s.XL=XT,XL; a=T.titik(XT,yd,od); b=T.titik(XT,yp,op,False); s.p0,s.p1=[np.arctan2(q[1]-s.c[0],q[2]-s.c[1])%(2*np.pi) for q in(a,b)]; s.p0=s.p0-2*np.pi if s.p0>np.pi*1.5 else s.p0; s.ph=np.linspace(s.p0,s.p1,46); s.tepi=[s._garis(Q[(np.abs(Q[:,0]-XT-XL*.8*sg)<XL*.45)&(Q[:,1]>-.42)],a,b,ruang) for sg in(-1,1)]
    def _garis(s,p,a,b,ruang):
        an=np.arctan2(p[:,1]-s.c[0],p[:,2]-s.c[1]); an=np.where(an<-np.pi/2-.3,an+2*np.pi,an); r=np.hypot(p[:,1]-s.c[0],p[:,2]-s.c[1]); R=np.array([max(r[np.abs(an-x)<W(4)],default=.05) for x in s.ph]); r0,r1=[np.hypot(q[1]-s.c[0],q[2]-s.c[1]) for q in(a,b)]; f=np.linspace(0,1,46); R=np.maximum(R+ruang,0); R[0],R[-1]=r0,r1
        x=np.stack([R*np.cos(s.ph),R*np.sin(s.ph)],1); ok=[0]      # tali ditarik lurus: selubung cembung dari sisi luar
        for i in range(1,46):
            while len(ok)>1:
                u1,u2=x[ok[-1]]-x[ok[-2]],x[i]-x[ok[-2]]
                if u1[0]*u2[1]-u1[1]*u2[0]<0: ok.pop()
                else: break
            ok.append(i)
        q=x[ok]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; z=np.stack([np.interp(np.linspace(0,L[-1],200),L,q[:,i]) for i in(0,1)],1); R=np.interp(s.ph,np.arctan2(z[:,1],z[:,0])+np.where(np.arctan2(z[:,1],z[:,0])<-np.pi/2-.3,2*np.pi,0),np.hypot(*z.T)); k=g1(R,1.4); e=np.minimum(f,1-f); return np.where(e>.04,np.maximum(k,R-.0015),R)
    def __call__(s,a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r0,r1=[np.interp(a,s.ph,R) for R in s.tepi]; r=(r0+r1)/2+(r1-r0)/2*b*1.15; return np.stack([s.XT+s.XL*b,s.c[0]+r*np.sin(a),s.c[1]+r*np.cos(a)],-1)
    def luar(s,Q): return (Q-np.array([0,s.c[0],s.c[1]]))*[0,1,1]
    def di(s,f): return s.p0+(s.p1-s.p0)*f
def duakali(k,KK):      # salin isi KK (sisi kiri) ke k beserta cerminannya
    for n,L in KK.Z.items():
        for m in L: k.Z.setdefault(n,[]).extend([m,(m[0]*mir,m[1]*mir,np.asarray(m[2])[:,::-1],m[3],m[4])])
# ================= pelindung bahu besar (sode), kiri; ikut lengan atas =================
def sode(k,nm,halang,isi,lebar=.150,tinggi=.315,naik=.050,lengkung=.050,ruang=.007,geser=-.004,miring=0.,sempit=1.):
    """papan lengkung yang rebah di sisi luar lengan atas. halang = titik lengan baju dan kote; isi(S,rujuk) membuat permukaannya. Hasil S"""
    S0,E0=P['shoulder'],P['elbow']; f=u_(np.array([E0[0]-S0[0]+miring,E0[1]-S0[1],0.])); n=np.array([-f[1],f[0],0.]); z=np.array([0,0,1.]); q=halang-S0; q=q[(q@f>-naik)&(q@f<tinggi-naik)&(q@n>-.02)&(halang[:,0]>.12)]; o=max(0,float((q@n+lengkung*((q@z-geser)/lebar)**2).max()))+ruang; print(nm,'jarak dari sendi bahu cm',round(o*100,1))
    def S(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); return S0+n*(o-lengkung*np.abs(a)**2)[...,None]+f*(v*tinggi-naik)[...,None]+z*(a*lebar*(1-(1-sempit)*np.clip(v,0,1)**1.2)+geser)[...,None]
    isi(S,lambda Q:n+0*Q); return S
# ================= penyusunan akhir =================
BN={'kote':'tangan','lengandalam':'lengan','bahukain':'lengan'}
def longgar_pinggul(JL,d=.0045,nama='hakama__kain_hakama'):      # celana dilonggarkan di bokong supaya kulit tidak menembus; tepi pinggangnya tetap
    v,n,f=[np.asarray(a) for a in JL[nama][:3]]; w=ss((-.63-v[:,1])/.05)*ss((v[:,1]+1.02)/.08)*ss((.02-v[:,2])/.04); JL[nama]=(v+u_(n*[1,.3,1])*(d*w)[:,None],n,f)
def siap_kain(JL,kote='kote__kain_kesemek',rantai='kote__rantai',baju='kain_baju'):
    """perapian kain yang sama untuk semua zirah Sengoku: kain di bawah rantai dan serpihan kecil dibuang, pangkal lengan baju ikut badan, titik kembar disatukan"""
    global BW
    g=dict(globals(),JL=JL)
    if kote in JL:
        exec(pinjam('export_model.py',[('kote__kain_hitam',kote),('kote__rantai_hitam',rantai)],dari='_vl=v[BW',sampai='def besar(m,k)'),g)
    exec(pinjam('export_model.py',[('shitagi__kain_kuning','shitagi__'+baju),('lengandalam__kain_kuning','lengandalam__'+baju)],dari='def besar(m,k)',sampai="JL['kote__kain_hitam']=besar"),g); a,b=JL['shitagi__'+baju],JL['lengandalam__'+baju]
    if kote in JL: JL[kote]=g['besar'](JL[kote],70)
    f=np.asarray(b[2]); d=cKDTree(np.asarray(a[0])[np.unique(a[2])]).query(np.asarray(b[0])[f].mean(1))[0]; k=d<.022; JL['shitagi__'+baju]=tuple(np.concatenate([a[i],b[i]]) for i in(0,1))+(np.concatenate([a[2],f[k]+len(a[0])]),); JL['lengandalam__'+baju]=potong(b[:3],~k)
    for n in('shitagi__'+baju,'lengandalam__'+baju): JL[n]=satukan(JL[n])
    if 'hakama__kain_hakama' in JL: longgar_pinggul(JL)
def satukan(m): v_,nn,f=m[:3]; _,i,g=np.unique(np.round(np.concatenate([v_,np.asarray(nn)*.02],1),5),axis=0,return_index=True,return_inverse=True); i=np.asarray(i); f=g.ravel()[np.asarray(f)]; p,q=np.unique(f,return_inverse=True); return v_[i[p]],nn[i[p]],q.reshape(-1,3)
def dorong(JL,n,jala_=None,jarak=.0015):      # kain yang kalah dalam dari celana dalam manekin didorong ke luar
    g=dict(globals(),JL=JL); s=open(TD+'export_model.py').read(); s=s[s.index('def dorong('):s.index("dorong('hakama__kain_hakama'")]; exec(compile(s,'tadakatsu/export_model.py','exec'),g); g['dorong'](n,jala_ or MANEKIN['braies'],jarak)
def halang_lengan(JL,*awal,h=.006):      # medan jarak badan zirah, supaya siku yang dicari ik() menghindar
    import modelkit as _bk2
    with antre(): b=Benda([JL[n][:3] for n in JL if n.startswith(awal)],h,(-.40,-1.0,-.35),(.40,.0,.35))
    _bk2.at=b.at
def simpan_model(id_,JL,BB,HT,gerak,benda={},uv=(),batas=290000,**k):      # koordinat gambar hanya untuk bahan bergambar (uv = awalan nama bahan)
    for n in list(JL): JL[n]=tuple(JL[n][:4]) if n.split('__')[1].startswith(tuple(uv)) and len(JL[n])>3 else tuple(JL[n][:3])
    print('segitiga per grup',{g_:sum(len(m[2]) for n,m in JL.items() if n.split('__')[0].split('_')[0]==g_) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})}); ekspor(id_,JL,BB,HT,gerak,benda,batas=batas,**k)
W=np.radians
def paku(k,nm,q,n,r,h):      # kepala paku kecil, delapan segitiga tiap paku
    for c in np.atleast_2d(q): biji(k,nm,c,r)
# ================= pelat badan utuh =================
def garis(*p): x,y=np.array(p,float).T; f=PchipInterpolator(x,y); return lambda q:f(np.clip(np.abs(q),x[0],x[-1]))      # kurva halus lewat titik (sudut derajat, y), setangkup kiri-kanan
def pelat_badan(k,nm,T,tm,atas,bawah,bahan,teb=.0030,tam=None,nu=49,nv=33,belakang=False,tepi=('lak',.0030),bibir_atas=.005,off=0.,dalam=None):
    """pelat dada atau punggung: sudut -tm..tm (derajat) dari tengah, tepi atas dan bawah = fungsi sudut. tam(t,y,x): timbulan. Hasil S(a,v)"""
    def S(a,v):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); d=a*tm; y0,y1=atas(d),bawah(d); y=y0+(y1-y0)*v; t=W(d)+(np.pi if belakang else 0.); q=T(t,y); o=bibir_atas*(1-ss(v*(y0-y1)/.016)); o=o+(tam(d,y,q[...,0]) if tam else 0.); return q+np.stack([np.sin(t),0*t,np.cos(t)],-1)*o[...,None]
    us=np.linspace(-1,1,nu); vs=np.linspace(0,1,nv)**1.0; L=list(lembar(S,us,vs,off,teb,rd)); k.isi(nm+'__'+bahan,[m for i,m in enumerate(L) if i!=1]); k.isi(nm+'__'+(dalam or bahan),[list(lembar(S,np.linspace(-1,1,min(nu,41)),np.linspace(0,1,min(nv,25)),off-.0012*(nu>60),teb,rd))[1]])
    if tepi: A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,off+teb*.5,rd); k.pipa(nm+'__'+tepi[0],q,tepi[1],True,ns=7)
    return S
def helai(k,nm,G,r0=.0028,ns=3):      # segumpal bulu: daftar garis, tiap garis menjadi jumbai yang meruncing
    for q in G: n=len(q); k.pipa(nm,q,r0*np.interp(np.linspace(0,1,n),[0,.15,.7,1],[.7,1.,.8,.12]),ns=ns)
def sabuk_kain(k,nm,T,y0,y1,o=.0078,x0=-22,panjang=.095,lebar=.0090):      # kain yang dililitkan di pinggang, diikat simpul di depan
    Sob=lambda p,v:T(p,y0+(y1-y0)*np.asarray(v),o+.0022*np.sin(np.pi*np.asarray(v))+.0007*np.sin(np.asarray(v)*19+2*np.sin(p*2))); k.lembar(nm,Sob,np.linspace(-np.pi,np.pi,65),np.linspace(0,1,6),0.,.0022,rd); c=T(W(x0),(y0+y1)/2,o+.0052); d=u_((c-OO)*[1,0,1]); k.bola(nm,c,.0120,(1.25,1.,.8),2); tx=np.array([d[2],0,-d[0]])
    for sg in(1,-1):
        s=np.linspace(0,1,14); q=c+np.outer(s*.024,sg*tx)-np.outer(s**1.05*panjang,[0,1,0])+np.outer(.002+.016*s,d); k.isi(nm,[Sj.pita(q,tx,.0024,np.float64(lebar))]); s=np.linspace(0,1,15); q=c+np.outer(np.sin(np.pi*s)*.040,sg*tx)+np.outer(np.sin(2*np.pi*s)*.012-np.sin(np.pi*s)*.008,[0,1,0])+np.outer(.001+.004*np.sin(np.pi*s),d); k.isi(nm,[Sj.pita(q,np.cross(np.gradient(q,axis=0),d),.0024,np.float64(lebar*.9))])
from scipy.interpolate import PchipInterpolator
class GambarPelat:      # bidang datar (x,y) yang ditempelkan di depan atau belakang pelat badan T, untuk lambang
    def __init__(s,T,belakang=False,y0=-.24,y1=-.60,X=.15): s.T,s.b=T,belakang; yg=np.linspace(y0,y1,24); xg=np.linspace(-X,X,61); s.f=tabel(-yg,xg,np.array([[np.sign(x)*T.sudut(np.array([abs(x)]),np.array([y]),not belakang)[0] for x in xg] for y in yg]))
    def __call__(s,x,y,o=.0045): t=s.f(-np.asarray(y,float),np.asarray(x,float)); t=np.pi-t if s.b else t; return s.T(t,np.asarray(y,float))+np.stack([np.sin(t),0*t,np.cos(t)],-1)*o
    def cakram(s,k,nm,x,y,r,o=.0045,teb=.0012,r0=0.): a=np.linspace(0,2*np.pi,33); v=np.linspace(r0/r if r0 else .01,1,4); S=lambda a,v:s(x+r*np.asarray(v,float)*np.sin(a),y+r*np.asarray(v,float)*np.cos(a),o); k.isi(nm,list(lembar(S,a,v,0.,teb,rd))[:1]); q,_=tata(S,a[:-1],1.,teb*.3,rd); k.pipa(nm,q,teb*.6,True,ns=5)
def superkotak(k,nm,c,R,uk,p=.28,n=17):      # kotak bersudut bulat; R = sumbu lokal per kolom, uk = setengah ukuran
    a=np.linspace(-np.pi,np.pi,4*(n-1)//2+1); b=np.linspace(-np.pi/2,np.pi/2,n); f=lambda x:np.sign(x)*np.abs(x)**p; A_,B_=np.meshgrid(a,b,indexing='ij'); q=np.stack([uk[0]*f(np.cos(B_))*f(np.cos(A_)),uk[1]*f(np.sin(B_)),uk[2]*f(np.cos(B_))*f(np.sin(A_))],-1)@np.asarray(R).T+c; m=kisi(q); s=np.sign((m[1]*(m[0]-c)).sum()); k.tambah(nm,(m[0],m[1]*s,m[2] if s>0 else m[2][:,::-1]))
