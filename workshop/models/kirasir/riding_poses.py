"""Pose Kirasir di atas kuda (POSEKK), dibaca duduk.py. Teks dan pose yang tampil di situs ada di web/src/data/poses.json."""
import math
def pis(p,laras,atas,ph=30):
    n=lambda v:[x/math.sqrt(sum(y*y for y in v)) for x in v]; dot=lambda a,b:sum(x*y for x,y in zip(a,b)); b=n(laras); t=[x-y*dot(atas,b) for x,y in zip(atas,b)]; t=n(t); c,s=math.cos(math.radians(ph)),math.sin(math.radians(ph)); Y=[c*x+s*y for x,y in zip(b,t)]; Z=[s*x-c*y for x,y in zip(b,t)]; X=[Y[1]*Z[2]-Y[2]*Z[1],Y[2]*Z[0]-Y[0]*Z[2],Y[0]*Z[1]-Y[1]*Z[0]]; r=lambda v:[round(x,4) for x in v]; return {'p':p,'d':r(Y),'e':r(X)}
G=['Wallhausen, 1616 (domain publik, dipotong)','Wallhausen, 1616 (public domain, cropped)']
EN2={'Eropa Tengah dan Italia':'Central Europe and Italy'}
DK_={'pinggul':[0,0,0,0],'dada':[0,0,0],'kepala':[0,0,1],'kaki':{'ki':[.350,.150,14,-3,.200,34],'ka':[-.350,.150,-14,-3,.200,-34]}}
_KP=['alas','lis_alas','dudukan','busur','bantal','perut','besi','dada','kuningan','tali_ekor','sarung_pistol','kerah_sarung','tali_pistol','kekang','besi_kekang']
_KN=_KP+['tali_n','sanggurdi_n','kendali_n']
LRK,DZK=.775,.279
KIRI_K={**pis([.118,-.493,.333],[.046,.821,.568],[.287,.424,-.859]),'kosong':1}
KIK=[.517,-.841,-.16]
POSEKK={'az':-.8,'ruang':[1.25,.42],'pose':[
{'id':'badan','jenis':0,'n':['Kuda 152 cm','Horse, 152 cm'],'j':['Kudanya','The horse'],'t':['Kuda kuat setinggi 15 hand, ukuran terendah menurut buku perang Inggris tahun 1632. Warna abu-abunya pilihan kami.','A strong horse of 15 hands, the lowest size allowed by an English war manual of 1632. The grey coat is our choice.'],'k':'terbukti','s':['kk_cruso','kk_tinggi'],'az':-1.15,'ruang':[1.5,.44],'ps':[.34,-.72],'kuda':{'m':'k_diam','pakai':[],'polos':True,'sendiri':False,'di':[.74,-.80],'ukur':1.524,'alasX':.42}},
{'id':'pelana','jenis':0,'n':['Pelana dan dua sarung pistol','Saddle and two holsters'],'j':['Perlengkapan','Tack'],'t':['Pelananya lebih rendah daripada pelana ksatria. Sepasang sarung pistol tergantung di depannya.','The saddle is lower than a knight’s. A pair of pistol holsters hangs in front of it.'],'k':'terbukti','s':['kr_pedang','kk_cruso'],'az':-.95,'ruang':[1.25,.42],'ps':[0,-.05],'kuda':{'m':'k_diam','pakai':_KP+['pistol_ki','pistol_ka','tali_kaki','sanggurdi','kendali'],'polos':True,'sendiri':True,'di':[0,0]},'g':['kirasir_pedang',G]},
{'id':'bidik','jenis':0,**DK_,**pis([-.200,-.330,.520],[.03,.12,1],[-.34,.92,-.15]),'ka':[-.91,-.36,-.18],'kiri':KIRI_K,'ki':KIK,'n':['Menembak','Firing'],'j':['Menyerang','Attack'],'t':['Lengan kanan lurus ke depan, tangan kiri memegang kendali. Sarung pistol kanannya kosong.','The right arm is straight out, the left hand holds the reins. The right holster is empty.'],'k':'terbukti','s':['kr_bidik','kr_pedang'],'g':['kirasir_bidik',G],'az':-.95,'ruang':[1.3,.55],'ps':[0,.05],'kuda':{'m':'k_diam','pakai':_KN+['pistol_ki'],'angkat':LRK,'di':[0,DZK]}},
{'id':'pedang','jenis':0,**DK_,'p':[-.316,-.239,.409],'d':[-.053,.994,.097],'e':[1,.06,0],'pedang':1,'ka':[-.394,-.896,-.204],'kiri':KIRI_K,'ki':KIK,'n':['Pedang tegak','Sword raised'],'j':['Setelah menembak','After the shots'],'t':['Kedua pistol kembali ke sarungnya. Pedang tegak di tangan kanan, kendali di tangan kiri.','Both pistols are back in their holsters. The sword stands upright in the right hand, the reins are in the left.'],'k':'terbukti','s':['kr_pedang','kk_cruso'],'g':['kirasir_pedang',G],'az':-1.2,'ruang':[1.35,.95],'ps':[0,.08],'kuda':{'m':'k_diam','pakai':_KN+['pistol_ki','pistol_ka'],'angkat':LRK,'di':[0,DZK]}}]}
def b(n,t,r,e,k='ditafsirkan',s=None): 
    EN2[n[0]]=n[1]; EN2[t[0]]=t[1]; return {'n':n[0],'t':t[0],'r':r,'e':e,'k':k,**({'s':s} if s else {})}
