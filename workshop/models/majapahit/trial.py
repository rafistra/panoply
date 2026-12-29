import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
def gabung(A,B):
    o=dict(A)
    for n,m in B.items():
        if n in o: a=o[n]; o[n]=tuple(np.concatenate([a[i],m[i]]) for i in(0,1))+(np.concatenate([a[2],m[2]+len(a[0])]),)
        else: o[n]=m
    return o
L=np.load('/tmp/maja_kain.npy',allow_pickle=True).item(); import os
for f in('/tmp/maja_k1.npy','/tmp/maja_k2.npy','/tmp/maja_k3.npy'):
    if os.path.exists(f): L=gabung(L,np.load(f,allow_pickle=True).item())
Q=json.load(open('/tmp/maja_keris.json')); ekspor('majapahit',L,benda={'keris':[{'t':0,'q':quat(np.array(Q['R'])),'p':Q['T']}]})
u=['cawat','kain','sabuk','zirah','ikat','warangka']
json.dump(dict(id='majapahit',nama='x',tahun=1350,tempat='x',peta=dict(w='nusantara',x='x'),pembuka='',urut=u,datang={n:[0,0,.1,1.1] for n in u+['keris']},ruang=[[0,.42,.2]],sembunyi={'braies':[.7,99]},ikut={'keris':'warangka'},bahan={'kawung':{'jenis':'ubin','peta':'kawung.jpg','normal':'kawung_n.png','kuat':.6,'kasar':.9,'dua':True},'sabuk':{'jenis':'ubin','peta':'belt.jpg','normal':'sabuk_n.png','kuat':.6,'kasar':.9,'dua':True},'rumbai':{'jenis':'polos','warna':'#c9a35c','kasar':.9},'pamor':{'jenis':'ubin','peta':'pamor.jpg','normal':'pamor_n.png','kuat':.7,'logam':.75,'kasar':.42},'emas':{'jenis':'polos','warna':'#c99a45','logam':1,'kasar':.38},'tanduk':{'jenis':'polos','warna':'#2a1a12','kasar':.35},'kayu':{'jenis':'polos','warna':'#5b3018','kasar':.45},'kuningan':{'jenis':'anyam','tekstur':'steel','ubin':.12,'kuat':.35,'warna':'#a47c3c','logam':1,'kasar':.46},'lidah':{'jenis':'polos','warna':'#5e2417','kasar':.5},'tepi':{'jenis':'polos','warna':'#2c150c','kasar':.7},'tali':{'jenis':'polos','warna':'#a03a22','kasar':.85},'katun':{'jenis':'anyam','tekstur':'weave','warna':'#e4d8bd','kasar':.95,'dua':True},'nila':{'jenis':'anyam','tekstur':'weave','warna':'#27304a','kasar':.95,'dua':True},'zirah__kulit':{'jenis':'anyam','tekstur':'fur','ubin':.1,'warna':'#4a2616','kasar':.7,'dua':True}},langkah=[dict(nama=str(i),petak=0,teks='',kenapa='',tombol='',keyakinan='terbukti') for i in u],bagian=[],sumber=[],inventaris=[dict(id='p',kat='senjata',nama='P',jala='^zirah__',az=.3,el=.1)]),open('/home/claude/zirah/page/armours/majapahit/armour.json','w'))
