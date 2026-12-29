from pose import *
import struct,base64
Mj=json.load(open('page/data/mannequin_male.json')); lapis_['rantai']=tuple(np.load('rantai.npy',allow_pickle=True))
pd,sr,ps=Sj.pedang(),Sj.sarung(),Sj.perisai(); Sj.lukis()
for n,m in zip(('pedang_bilah','pedang_logam','pedang_gagang'),pd): lapis_[n]=m
for n,m in zip(('sarung_kulit','sarung_logam','sarung_tali'),sr): lapis_[n]=m
for n,i in(('perisai_muka',0),('perisai_belakang',2),('perisai_tepi',3),('perisai_tali',4),('perisai_paku',5)): lapis_[n]=ps[i]
mv,mn_,mf=lapis_['manekin']; mf=np.asarray(mf); yy=mv[:,1][mf]; dl_=((yy<-.215)&(yy>-.58)).all(1)|((yy<-.215).all(1)&(np.abs(mv[:,0][mf])>.235).all(1)&(yy>-.76).all(1)); B0=bobot['manekin']
for n,f in(('manekin',mf[~dl_]),('tubuh',mf[dl_])): z=np.unique(f); r_=np.full(len(mv),-1); r_[z]=np.arange(len(z)); lapis_[n]=(mv[z],mn_[z],r_[f]); bobot[n]=B0[z]
urut=['manekin','tubuh','tangan','braies','celana_rantai','ikat_lutut','gambeson','baju_rantai','sarung_tangan','telapak','topi_kain','topi_baja','tudung_rantai','jubah','sabuk','sabuk_pedang','rantai','pedang_bilah','pedang_logam','pedang_gagang','sarung_kulit','sarung_logam','sarung_tali','perisai_muka','perisai_belakang','perisai_tepi','perisai_tali','perisai_paku']
acc=[];bv=[];mesh=[];nodes=[];bb=b''
def tb(x,tg=None,st=None):
    global bb
    bv.append({'buffer':0,'byteOffset':len(bb),'byteLength':len(x)}|({'target':tg} if tg else {})|({'byteStride':st} if st else {})); bb+=x+b'\0'*(-len(x)%4); return len(bv)-1
def ac(i,ct,n,t,**k): acc.append({'bufferView':i,'componentType':ct,'count':n,'type':t}|k); return len(acc)-1
nt=0
for nm in urut:
    v_,nr,fa=lapis_[nm]; v_=np.asarray(v_,'<f4'); nr=np.asarray(nr,float); nr=np.round(nr/np.maximum(np.linalg.norm(nr,axis=1,keepdims=True),1e-9)*127).astype('i1'); nr=np.pad(nr,((0,0),(0,1))); nt+=len(fa)
    at_={'POSITION':ac(tb(v_.tobytes(),34962),5126,len(v_),'VEC3',min=v_.min(0).tolist(),max=v_.max(0).tolist()),'NORMAL':ac(tb(nr.tobytes(),34962,4),5120,len(v_),'VEC3',normalized=True)}
    if nm=='perisai_muka': at_['TEXCOORD_0']=ac(tb(np.asarray(ps[1],'<f4').tobytes(),34962),5126,len(v_),'VEC2')
    if nm in bobot:
        B=bobot[nm]; o=np.argsort(-B,axis=1)[:,:4]; w=np.take_along_axis(B,o,1); w/=w.sum(1,keepdims=True); q=np.floor(w*255).astype(int); q[:,0]+=255-q.sum(1); o=np.where(q>0,o,0)
        at_['JOINTS_0']=ac(tb(o.astype('u1').tobytes(),34962),5121,len(v_),'VEC4'); at_['WEIGHTS_0']=ac(tb(q.astype('u1').tobytes(),34962),5121,len(v_),'VEC4',normalized=True)
    ix_=ac(tb(np.asarray(fa,'<u2').tobytes(),34963),5123,np.asarray(fa).size,'SCALAR'); mesh.append({'name':nm,'primitives':[{'attributes':at_,'indices':ix_}]}); nodes.append({'mesh':len(mesh)-1,'name':nm}|({'skin':0} if nm in bobot else {}))
b0=len(nodes)
for i in range(nb):
    c=[b0+j for j in range(nb) if induk[j]==i]; nodes.append({'name':nama[i],'translation':[round(float(x),6) for x in(pos[i]-(pos[induk[i]] if induk[i]>=0 else 0))]}|({'children':c} if c else {}))
im=np.tile(np.eye(4),(nb,1,1)); im[:,3,:3]=-pos; ib=ac(tb(im.astype('<f4').tobytes()),5126,nb,'MAT4')
js=json.dumps({'asset':{'version':'2.0','generator':'export_model.py'},'extensionsUsed':['KHR_mesh_quantization'],'extensionsRequired':['KHR_mesh_quantization'],'scene':0,'scenes':[{'nodes':list(range(b0+1))}],'nodes':nodes,'skins':[{'joints':list(range(b0,b0+nb)),'inverseBindMatrices':ib,'skeleton':b0}],'meshes':mesh,'accessors':acc,'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]},separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
B_=struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bb; open('laki.glb','wb').write(B_)
from scipy.spatial.transform import Rotation as Ro
qt=lambda R:[round(float(x),5) for x in Ro.from_matrix(R).as_quat()]; tr=lambda R,T:{'q':qt(R),'p':[round(float(x),5) for x in T]}; ps_=lambda p:{n:qt(R) for n,R in p.items()}
alf=[]   # gagang berputar di genggaman supaya bilah sejajar sarungnya
for i in range(3):
    R,T=dunia({**samping,**KA[i]}); M_=(R[ix['tangan_ka']]@RP_).T@RS; an=np.degrees(np.arctan2(M_[0,2],M_[0,0])); an=(an+90)%180-90; alf.append(round(float(an),2)); print('putar gagang',an, 'selisih posisi mm',np.linalg.norm(R[ix['tangan_ka']]@TP+T[ix['tangan_ka']]-hilt([0,.11,.22][i]))*1000)
Mj|={'glb':base64.b64encode(B_).decode(),'pose':{'samping':ps_(samping),'perisai':ps_(KI),'kanan':[ps_(p) for p in KA],'putar':alf+[0,0]},'sarung':tr(RS,TS),'genggam':tr(RP_,TP),'perisai':tr(RSh,TSh)|{'arah':[round(float(x),4) for x in Zs]}}
json.dump(Mj,open('page/data/mannequin_male.json','w')); print('segitiga',nt,'KB',len(B_)//1024)
