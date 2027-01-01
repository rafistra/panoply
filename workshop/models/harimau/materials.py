_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_harimau=_u('stripes.jpg',normal='stripes_n.jpg',kuat=.5,logam=0,kasar=.93,dua=True),kulit_muka=_u('face.jpg',normal='face_n.jpg',kuat=.7,logam=0,kasar=.62,dua=True),
 kain_tepi=_k('#3a2416',.93,.02,ku=.45),kain_putih=_k('#dcd3bf',.93,.03,ku=.45),kain_dalam=_k('#6b5130',.94,.03,ku=.4),cat_hitam=_p('#241a14',0,.8),kain_sabuk=_k('#8e6a24',.9,.022,ku=.5),sol=_p('#cfc4ab',0,.92),
 rotan_muka=_u('shield.jpg',normal='shield_n.jpg',kuat=.9,logam=0,kasar=.58,dua=True),rotan_belakang=_u('shield_back.jpg',normal='shield_n.jpg',kuat=.9,logam=0,kasar=.62,dua=True),rotan_tepi=_p('#8a5f2c',0,.62),rotan_gelang=_p('#a5773a',0,.58),
 rambut_merah=_k('#a32519',.88,.010,ku=.9),kayu=_k('#6d4a2c',.66,.05,'cloth',.25),tali_hitam=_p('#2a211b',0,.8),
 baja=_p('#b6babd',1,.27),besi=_p('#5e6062',1,.48),kuningan=_p('#b8914a',1,.36),lak_merah=_p('#9c2117',0,.28),tali_biru=_k('#2c4f86',.85,.010,ku=.8))
