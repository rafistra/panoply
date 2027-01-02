# bahan bersama zirah Jepang; tiap paket: from japan_materials lewat exec, lalu menambah atau mengganti
k_=lambda w,ks=.93,u=.045,t='weave',ku=.5:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)
p_=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
odoshi=lambda w,akhir=False:dict(jenis='ubin',peta='./odoshi'+('_end' if akhir else '')+'.jpg',normal='./odoshi'+('_end' if akhir else '')+'_n.jpg',orm='./odoshi'+('_end' if akhir else '')+'_r.jpg',kuat=1.0,logam=0,kasar=1,warna=w,dua=True)
def tali_rapat(**w): return {f'odoshi_{n}{a}':odoshi(x,bool(a)) for n,x in w.items() for a in('','_akhir')}      # tali_rapat(merah='#a33') -> bahan odoshi_merah dan odoshi_merah_akhir
UMUM=dict(kain_baju=k_('#4d5a63'),kain_kerah=k_('#d9cfb8'),kain_hakama=k_('#5f5647',.95,.06),kain_gading=k_('#e2d8c2',.95,.05),kain_kyahan=k_('#23283a',.95,.04),kain_nila=k_('#1c2747',.92,.04),kain_tabi=k_('#9c917c',.95,.05,'cloth',.4),jerami=k_('#c9a862',.95,.028,ku=1.2),
 kulit_hitam=k_('#262220',.72,.05,'cloth',.5),rantai=dict(jenis='anyam',tekstur='mail',ubin=.030,kuat=1.35,warna='#4b4a4d',logam=.85,kasar=.45,dua=True),
 lak=p_('#14110f',.0,.24,dua=True),lakkecil=p_('#16120f',.0,.27,dua=True),tepi_lak=p_('#1b1917',.1,.28),besi_gelap=p_('#4a3a33',.9,.45),emas=p_('#d9ab52',1,.32),kuningan=p_('#a8854a',1,.42),
 tali_hitam=k_('#1b1a1f',.88,.012,ku=.9),tali_putih=k_('#ddd5c2',.88,.012,ku=.9),tali_merah=k_('#a3271c',.88,.012,ku=.9),tali_nila=k_('#24325c',.88,.012,ku=.9),kain_putih=k_('#e4ddcb',.95,.05,ku=.45),baja=p_('#c9cdd4',1,.17),baja_gelap=p_('#6f7278',1,.34),pari=p_('#e6e0d0',0,.7))
