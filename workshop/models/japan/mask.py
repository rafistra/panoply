# topeng setengah wajah berhidung dan pelindung lehernya, bentuk sama dengan topeng Masamune. Dijalankan dengan exec sesudah toolkit.py
def topeng(lak_leher='lak',tali='tali_nila',kumis=True,tingkat=4,muka_='topeng'):
    g=dict(globals()); exec(pinjam('head.py',[("silang=1,teb=.0020,tumpuk=.0046,rm=.0024,rt=.0018,",f"silang=1,teb=.0020,tumpuk=.0046,rm=.0024,rt=.0018,lak='{lak_leher}',"),("np.linspace(0,1,4),rt,nu=29",f"np.linspace(0,1,{tingkat+1}),rt,nu=29")],sampai='# ================= kabuto'),g); K=g['K']; lapis=g['lapis']
    D=saring({n:m[:3] for n,m in K.hasil().items()},'menpo'); D=ambil(D,lak=muka_,tali_nila=tali,tali_moegi=tali,tali_hitam=tali,tepi_lak_emas='tepi_topeng',tepi_lak=muka_); a='menpo__'+muka_; D[a]=sambung([lapis['menpo__lak'][:3],D[a]]) if a in D else lapis['menpo__lak'][:3]
    if not kumis: D={n:m for n,m in D.items() if not n.endswith('__sabut')}
    return D
