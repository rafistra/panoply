import json
a=lambda w,t='tenun',u=.05,k=.6,r=.95,dua=True,**q:dict(jenis='anyam',tekstur=t,ubin=u,kuat=k,warna=w,kasar=r,dua=dua,**q); p=lambda w,r,**q:dict(jenis='polos',warna=w,kasar=r,**q)
B=dict(linen=a('#efe7d6',u=.06,k=.45),wolhose=a('#86683e',u=.045,k=.7),wol=a('#4c5f5a',u=.055,k=.75),pinggir=a('#a5803f',u=.03,k=.8),lapis=a('#cdb98e',u=.06,k=.6),
rantai=dict(jenis='anyam',tekstur='rantai',ubin=.036,kuat=1.25,logam=.9,kasar=.44,warna='#a2a6ad',dua=True),pita=a('#5c3a25','baja',.08,.5,.7),
kulit=a('#6b4024','baja',.1,.5,.66),kulitsepatu=a('#5a3820','baja',.1,.6,.68),sol=p('#2f1e13',.85),tali_kulit=a('#6e4428','baja',.1,.5,.62),
lilit=dict(jenis='ubin',peta='lilit.jpg',normal='lilit_n.jpg',kuat=.9,kasar=.96,dua=True),
besi=a('#8f9298','baja',.16,.4,.42,False,logam=1),baja=a('#c6c9ce','baja',.16,.22,.28,False,logam=1),perunggu=p('#a9803c',.38,logam=1),
kulitsarung=a('#3f2516','baja',.1,.5,.6),gagang=a('#4b2c1a','baja',.04,.6,.72),kayu=dict(jenis='ubin',peta='kayu.jpg',kasar=.7),muka=dict(jenis='ubin',peta='perisai.jpg',kasar=.72),papan=dict(jenis='ubin',peta='papan.jpg',kasar=.85),tepi=a('#8a5b33','baja',.08,.5,.75),bantal=a('#d9c79e',u=.06,k=.5),benang=p('#d8c9a4',.9))
if __name__=='__main__': json.dump(B,open('bahan.json','w'))
