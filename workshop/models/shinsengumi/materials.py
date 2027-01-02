from pathlib import Path
exec((Path(__file__).parents[1]/'japan/materials.py').read_text(encoding='utf-8'))
B=UMUM|dict(kain_kimono=k_('#3d4a5c',.95,.04),kain_obi=k_('#5b5348',.93,.035),tali_hakama=k_('#26272c',.93,.03),kain_baju=k_('#2f3744',.95,.04),kain_kerah=k_('#1b2130',.94,.035),kain_hakama=k_('#54535a',.95,.05),kain_kyahan=k_('#1b2744',.95,.04),kain_tabi=k_('#222b42',.95,.05,'cloth',.4),kain_kesemek=k_('#1e2a44',.95,.04),kain_haori=k_('#5f97a2',.93,.045),kain_putih=k_('#e6e1d3',.95,.05,ku=.45),
 kulit_nila=k_('#3a2c20',.75,.05,'cloth',.4),lakkrisan=p_('#4b4643',.9,.46,dua=True),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.026,kuat=1.5,warna='#4a4543',logam=.85,kasar=.48,dua=True),besi=p_('#4b4643',.9,.46),kulit_coklat=k_('#6a4a30',.75,.05,'cloth',.5),rambut=p_('#15120f',0,.55))
