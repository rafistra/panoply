# Pakaian yang dipakai bersama: jubah, celana, pembebat betis, bot, dan sepatu kain dari medan jarak badan.
# Dijalankan dari toolkit.py tiap paket dengan exec sesudah assemble.py. Jala disimpan di lapis dengan nama 'bagian__bahan#n'; simpan_kain() menggabungkannya.
SIMP={}      # bidang luar yang dipakai antarpakaian: jubah, celana
def _nm(nm):
    i=1; a=nm
    while a in lapis: i+=1; a=f'{nm}#{i}'
    return a
def kain_(g,nm,f,n): jala(g,_nm(nm),f.astype(F4),n)
def jubah(nm='jubah',bahan='kain_jubah',kelim=-1.075,kerah='silang',bahan_kerah='kain_kerah',mekar=.030,lipit=0,gelombang=.0165,lengan=None,ujung=None,pita=.030,tebal=.0080,segitiga=10000,pinggang=.0065,leher=0.,kelim_pita=0.,longgar=0.,belah=0.,rapat=.0085,simpan_ke='luar_atas.npz',tanpa=False,pendek=None):
    """jubah dengan rok yang jatuh dari pinggul. pendek: lengan pendek, berakhir sekian meter di atas siku (s2 pada lengan(...) lalu diukur di sepanjang lengan atas). kelim: y tepi bawah. kerah: 'silang' (kiri menutup kanan), 'bulat', atau None. lipit: jumlah lipit rok (0 = bergelombang). lengan(s2,ang,no): jarak tambahan kain lengan, s2 = m dari siku ke arah tangan. ujung: s2 ujung lengan (None = pergelangan). belah: lebar belahan sisi di kelim"""
    with antre():
        m=irisan(kelim-.06,.16); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); d1=np.maximum(dT,Y+.106)
        bdn=g.S(g.tutup(d1,.060,.004,2,True),.010)-rapat-longgar*bump(Y,-.52,-.20,.06,.08)-.0013*np.sin(ang*13+1.5*no)*bump(Y,-.56,-.30,.05,.08)
        rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.56-Y)/.13); bw=np.clip((-.62-Y)/.50,0,1.2)
        if lipit: lp=np.clip(np.abs(((ang+.02*no)*lipit/(2*np.pi)+.03*np.sin(ang*5+no))%1-.42)*2,0,1); rk=jatuh_kain(g,rk.copy(),-.70)-rapat-mekar*bw-(gelombang*lp-.004)*np.clip((-.60-Y)/.20,0,1)**.7*(1+.5*bw)-.006*np.sin(ang*4+1.2*no)*bw
        else: lp=np.sin(ang*11+.9*no+.6*np.sin(ang*3))*.5+.5; rk=jatuh_kain(g,rk.copy(),-.70)-rapat-mekar*bw-(gelombang*lp-.004)*bw**.8
        bdn=(bdn*(1-w)+rk*w-pinggang*ss((-.50-Y)/.08)).astype(F4); del rk,lp,d1
        f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.022) for sg in(1,-1)]); uj=hj if ujung is None else (s2-ujung).astype(F4)
        if pendek is not None: f1=u_(P['elbow']-P['shoulder']); s2=(aX-P['elbow'][0])*f1[0]+(Y-P['elbow'][1])*f1[1]+(Z-P['elbow'][2])*f1[2]; ujung=-pendek; uj=(s2+pendek).astype(F4)
        lg=g.S(dA,.005)-.0088-(lengan(s2,ang,no) if lengan else .0050*ss((s2+.10)/.18)+.0016*(1+np.sin(Y*74+1.4*no+ang*2))); lg=np.where(aX>.12,lg if ujung is not None else np.maximum(lg,hj),.2).astype(F4)
        bd2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.006-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba,bd2; sel=np.where((lg<bdn-.001)&(aX>.12)&((s2>.0)|(pendek is not None)),uj,-.2)
        dp=Z>-.03
        if kerah=='silang':
            g1_=(X-(.062-.60*(-.135-Y)))*.857; g2_=((-.062+.60*(-.135-Y))-X)*.857; blk=Y-(-.100+leher-.10*np.clip(Z,-.08,.05)); buang=np.maximum(np.where(dp&(Y>-.30),-np.maximum(np.minimum(g1_,.05),np.minimum(g2_,.05)),-.05),blk)
            pt=np.where(dp&(Y<-.10)&(Y>-.56),np.abs(g1_-.013)-pita/2,.05); pd=np.where(dp&(Y<-.10)&(Y>-.232),np.abs(g2_-.013)-pita/2,.05); tk=np.where(~dp|(Y>-.13),np.abs(blk+.012)-.0145,.05); ker=mn(pt,np.maximum(pd,g1_),tk); del g1_,g2_,pt,pd,tk
        else: blk=Y-(-.112+leher-.20*np.clip(Z,-.08,.10)); buang=blk; ker=np.abs(blk+pita/2)-pita/2 if kerah else None
        bts=mx(buang,kelim-Y,sel)
        if belah: bts=np.maximum(bts,np.where(Y<-.72,belah*np.clip((-.72-Y)/(-.72-kelim),0,1)-np.abs(Z+.015)*(aX>.06)-.2*(aX<=.06),-.05))
        if not tanpa:
            kain_(g,f'{nm}__{bahan}',mx(jk,-(jk+tebal),bts),segitiga)
            if kerah: kain_(g,f'{nm}__{bahan_kerah}',mx(jk-.0034,-(jk+.0070),ker,bts-.0016),4000)
            if pita and pendek is not None: kain_(g,f'{nm}__{bahan_kerah}',mx(lg-.0020,-(lg+tebal),-(uj+.016),uj-.0010,.12-aX),1500)
            if pita and ujung is None: kain_(g,f'{nm}__{bahan_kerah}',mx(lg-.0022,-(lg+.0075),-(uj+.030),uj-.0010,.10-aX),1500)
            if kelim_pita: kain_(g,f'{nm}__{bahan_kerah}',mx(jk-.0022,-(jk+.0078),Y-(kelim+kelim_pita),(kelim-.0012)-Y,bts-.001),1900)
        np.savez(SINI+simpan_ke,jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h); SIMP['jubah']=(jk,g.lo.copy(),kelim)
def _di_jubah(g,Y):      # bidang jubah pada kisi lain, supaya celana tetap di dalamnya
    jr=np.full(g.n,-.2,F4)
    if 'jubah' in SIMP: jk,lo,kl=SIMP['jubah']; a0=int(round((g.lo[1]-lo[1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,jk.shape[1]-(a0+b0)); jr[:,b0:b0+nn]=jk[:,a0+b0:a0+b0+nn]; jr[Y<kl+.003]=-.2
    return jr
def celana(nm='celana',bahan='kain_celana',gembung=.013,atas=None,bawah=None,ikat=None,kerut=.0040,mekar=0.,segitiga=5600,pita=None):
    """celana longgar. ikat: y tempat kain ditarik rapat (misalnya di bawah lutut). bawah: y ujung. mekar: pelebaran ke ujung. pita: bahan tali di tempat ikat"""
    with antre():
        m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X); bawah=yA+.085 if bawah is None else bawah; kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4); sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2])
        if ikat is None: gem=gembung*bump(Y,bawah-.10 if mekar else bawah,yH+.02,.05,.22)+mekar*np.clip((yK+.10-Y)/(yK+.10-bawah),0,1)
        else: gem=gembung*bump(Y,ikat,yH+.02,.055,.22)+(gembung*.75+mekar)*np.clip((ikat-Y)/.05,0,1)**.7*(1 if bawah<ikat-.03 else 0)
        kr=(bump(Y,ikat,yH,.05,.12) if ikat else bump(Y,bawah-.05,yH,.05,.12))+(1. if bawah<(ikat or -9)-.03 else 0)*ss(((ikat or 0)-Y)/.04); kaki=kc-.0080-gem*(1+.10*no)-kr*(kerut*np.sin(sis*9+.8*no)+.0014*np.sin(sis*19+no)); kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.075))/.03)).astype(F4); kaki=np.maximum(kaki,_di_jubah(g,Y)+.0092).astype(F4)
        kain_(g,f'{nm}__{bahan}',mx(kaki,-(kaki+.0080),Y-(yW-.045 if atas is None else atas),bawah-Y),segitiga)
        if pita and ikat: kain_(g,f'{nm}__{pita}',mx(kaki-.0026,-(kaki+.0050),np.abs(Y-ikat)-.0075),1300)
        np.savez(SINI+'luar_bawah.npz',kaki=np.where(Y>bawah,kaki,.2).astype(F4),kc=kc,lo=g.lo,h=g.h); SIMP['celana']=(kaki,kc,sis,g,bawah)
def pembebat(nm='pembebat',bahan='kain_pembebat',atas=None,lebar=.052,tali='tali_kain',segitiga=6200,celana_di_dalam=True):
    """pita kain dililit miring dari pergelangan kaki ke bawah lutut; tiap putaran menindih putaran di bawahnya"""
    kaki,kc,sis,g,_=SIMP['celana']; Y=g.Y; atas=yK-.080 if atas is None else atas; no=irisan(yF-.04,-.50).no; at_=Y-atas; f_=((Y-yA)/lebar+sis/(2*np.pi)+.004*no)%1; ky=(np.minimum(kc-.0072,g.S(kaki,.004)-.0022) if celana_di_dalam else kc-.0072)-.0034*(1-f_)*ss(f_/.10); kain_(g,f'{nm}__{bahan}',mx(ky,-(ky+.0085),at_,(yA-.004)-Y),segitiga); SIMP['pembebat']=np.where(at_<0,ky,.2).astype(F4)
    if tali: kt_=ky-.0008; kain_(g,f'{nm}__{tali}',mx(kt_-.0016,-(kt_+.0040),np.abs(at_+.016)-.0062),1500)
def bot(nm='sepatu',bahan='kulit_bot',atas=-1.33,lis='lis_bot',sol='sol',tebal_sol=.0062,longgar=.0050,segitiga=6800,ujung_naik=0.,celana_masuk=True):
    """sepatu bot berlaras sampai y = atas, di luar celana"""
    with antre():
        m=irisan(yF-.04,min(atas+.08,-.51),('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X); kc=SIMP['celana'][0][:,:g.n[1]] if celana_masuk else dT; dl=np.minimum(dT,np.where(Y>yA+.05,kc,.2)); ft=g.S(g.tutup(dT,.064,.006,2,True),.008); bt=g.S(np.minimum(np.where(Y<yA+.06,ft,.2),dl).astype(F4),.008); kn=np.sin(np.arctan2(aX-J['ankle'][0],Z-J['ankle'][2])+.6)*.8; kerut=.0022*np.sin((Y-yA)*2*np.pi/.038+kn+1.1*no)*bump(Y,yA+.03,yA+.10,.03,.05)
        sp=np.minimum(bt-.0045-longgar*ss((Y-(yA+.02))/.12)-kerut,dl-.0052).astype(F4); sp=g.S(sp,.003); sp=np.maximum(sp,.0030-aX-.1*(Y<yA+.03)); at_=atas+.006*np.clip((Z-J['knee'][2])/.05,-1,1); kain_(g,f'{nm}__{bahan}',mx(sp,-(sp+.0055),Y-at_,(yF-.004)-Y),segitiga)
        if lis: kain_(g,f'{nm}__{lis}',np.maximum(np.hypot(sp+.0026,(Y-at_+.004)*.6)-.0046,-.2),1300)
        _sol(g,nm,sol,ft,dT,Y,tebal_sol,.0068); np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
def _sol(g,nm,sol,ft,dT,Y,teb,lebih): j0=int((yF-g.lo[1])/g.h); al=np.minimum(ft,dT)[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-lebih; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF+.0005))-teb; kain_(g,f'{nm}__{sol}',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),1700)
def sepatu(nm='sepatu',bahan='kulit_sepatu',tepi='tepi_sepatu',sol='sol',mulut=None,teb_sol=.0065):
    """sepatu rendah; mulut: y tepi atas di tumit"""
    with antre():
        m=irisan(yF-.04,yA+.09,('dT',)); g=m.g; Y,Z,dT=m.Y,m.Z,m.dT; fk=g.S(g.tutup(dT,.066,.006,2,True),.011); sp=g.S(np.minimum(fk,dT).astype(F4),.009)-.0100; mul=(yA+.012 if mulut is None else mulut)-.010*ss((Z-.02)/.04); kain_(g,f'{nm}__{bahan}',mx(sp,-(sp+.0066),Y-mul,(yF-.004)-Y),4200); kain_(g,f'{nm}__{tepi}',mx(sp-.0016,-(sp+.0050),np.abs(Y-mul+.004)-.0042),1700); _sol(g,nm,sol,fk,fk,Y,teb_sol,.0095); np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
def simpan_kain(f='kain.npy',tambah={}):
    o={}
    for n,q in lapis.items(): o.setdefault(n.split('#')[0],[]).append(tuple(q[:3]))
    for n,q in tambah.items(): o.setdefault(n,[]).append(tuple(q[:3]))
    o={n:sambung(L) for n,L in o.items()}; simpan(f,o); jumlah(o); return o
