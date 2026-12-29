R_=open('rangka.py').read(); exec(R_[:R_.index("# ---- sarung tangan rantai")])
import struct,base64
from scipy.spatial.transform import Rotation as Ro
K_=np.load('sam_kain.npy',allow_pickle=True).item(); Zr_,EX=np.load('sam_zirah.npy',allow_pickle=True)
i=R_.index("tg=MW[:"); j=R_.index("# ---- bobot pakaian"); exec(R_[i:j])
i=j; j=R_.index("for n in('gambeson','baju_rantai')"); exec(R_[i:j]); i=R_.index("# ---- pose ----"); exec(R_[i:])
at=lambda p:np.full(np.asarray(p).reshape(-1,3).shape[0],.2)
ps_=open('pose.py').read(); i=ps_.index('CG=PX=PM'); j=ps_.index("# ---- pedang di sarungnya"); exec(ps_[i:j])
out={n:lapis_[n] for n in('manekin','tangan','braies')}
for n,m in K_.items(): out[n]=m; lapis_[n]=m
for n,m in Zr_.items(): out[n]=m; lapis_[n]=m[:3]
bobot['hitatare__kain']=bobotkan('hitatare__kain','lengan')
for n in K_:
    if n.startswith('kote'): bobot[n]=bobotkan(n,'tangan')
for sd in('ki','ka'):
    for n in Zr_:
        if n.startswith('sode_'+sd): B=np.zeros((len(Zr_[n][0]),nb)); x=np.abs(Zr_[n][0][:,0]); w=np.clip((x-.118)/.055,0,1) if n.endswith('tali') else np.ones(len(x)); B[:,ix['lengan_'+sd]]=w; B[:,0]=1-w; bobot[n]=B
SG_=20
siaga={}
for sd,sg in(('ki',1),('ka',-1)): siaga[f'lengan_{sd}']=sumbu([0,0,1],sg*SG_); siaga[f'siku_{sd}']=sumbu([0,0,1],-sg*8)
exec(open('genggaman.py').read()); GB_=rancang(.0137,'busur'); GA_=rancang(.0045,'panah',rapat=1); setg(GB_); ki_=ik('ki',[.405,-.620,.285],[.03,1,.04],[[.8,-1,-.3],[1,-.5,-.6],[.6,-1,.1]])[0]; setg(GA_); ka_=ik('ka',[-.425,-.750,.130],[.06,-.30,.95],[[-1,-.4,-.5],[-.8,-1,-.3],[-1,0,-1]])[0]
akhir={**ki_,**ka_,**GB_['ki'],**GA_['ka']}
def pegang(sd):
    setg(GB_ if sd=='ki' else GA_); m=np.diag([1. if sd=='ki' else -1.,1,1]); lb,mj=m@PX,m@PM; return np.stack([np.cross(lb,mj),lb,mj],1),(CG@m)-pos[ix['tangan_'+sd]]
acc=[];bv=[];mesh=[];nodes=[];bb=b''
def tb(x,tg=None,st=None):
    global bb
    bv.append({'buffer':0,'byteOffset':len(bb),'byteLength':len(x)}|({'target':tg} if tg else {})|({'byteStride':st} if st else {})); bb+=x+b'\0'*(-len(x)%4); return len(bv)-1
def ac(i,ct,n,t,**k): acc.append({'bufferView':i,'componentType':ct,'count':n,'type':t}|k); return len(acc)-1
nt=0
for nm,m in out.items():
    v_,nr,fa=m[:3]; fa=np.asarray(fa); v_=np.asarray(v_,'<f4'); assert len(v_)<65536,nm; assert np.isfinite(v_).all(),nm; nr=np.nan_to_num(np.asarray(nr,float)); L=np.linalg.norm(nr,axis=1,keepdims=True); nr=np.where(L>1e-9,nr/np.maximum(L,1e-9),[0,1,0]); nr=np.pad(np.round(nr*127).astype('i1'),((0,0),(0,1))); nt+=len(fa); mat=nm.split('__')[-1]
    at_={'POSITION':ac(tb(v_.tobytes(),34962),5126,len(v_),'VEC3',min=v_.min(0).tolist(),max=v_.max(0).tolist()),'NORMAL':ac(tb(nr.tobytes(),34962,4),5120,len(v_),'VEC3',normalized=True)}
    if mat in('sane','egawa'): at_['TEXCOORD_0']=ac(tb(np.asarray(m[3],'<f4').tobytes(),34962),5126,len(v_),'VEC2')
    if mat=='sane': c=np.concatenate([np.round(np.clip(m[4],0,1)*255),np.full((len(v_),1),255)],1).astype('u1'); at_['COLOR_0']=ac(tb(c.tobytes(),34962),5121,len(v_),'VEC4',normalized=True)
    if nm in bobot:
        B=bobot[nm]; o=np.argsort(-B,axis=1)[:,:4]; w=np.take_along_axis(B,o,1); w/=w.sum(1,keepdims=True); q=np.floor(w*255).astype(int); q[:,0]+=255-q.sum(1); o=np.where(q>0,o,0)
        at_['JOINTS_0']=ac(tb(o.astype('u1').tobytes(),34962),5121,len(v_),'VEC4'); at_['WEIGHTS_0']=ac(tb(q.astype('u1').tobytes(),34962),5121,len(v_),'VEC4',normalized=True)
    ix_=ac(tb(fa.astype('<u2').tobytes(),34963),5123,fa.size,'SCALAR'); mesh.append({'name':nm,'primitives':[{'attributes':at_,'indices':ix_}]}); e=EX.get(nm.split('__')[0]); nodes.append({'mesh':len(mesh)-1,'name':nm}|({'skin':0} if nm in bobot else {})|({'extras':{'tahap':e[0],'geser':e[1],'mulai':e[2],'selesai':e[3]}} if e else {}))
b0=len(nodes)
for i in range(nb):
    c=[b0+j for j in range(nb) if induk[j]==i]; nodes.append({'name':nama[i],'translation':[round(float(x),6) for x in(pos[i]-(pos[induk[i]] if induk[i]>=0 else 0))]}|({'children':c} if c else {}))
im=np.tile(np.eye(4),(nb,1,1)); im[:,3,:3]=-pos; ib=ac(tb(im.astype('<f4').tobytes()),5126,nb,'MAT4')
js=json.dumps({'asset':{'version':'2.0','generator':'sam_ekspor.py'},'extensionsUsed':['KHR_mesh_quantization'],'extensionsRequired':['KHR_mesh_quantization'],'scene':0,'scenes':[{'nodes':list(range(b0+1))}],'nodes':nodes,'skins':[{'joints':list(range(b0,b0+nb)),'inverseBindMatrices':ib,'skeleton':b0}],'meshes':mesh,'accessors':acc,'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]},separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
B_=struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bb; open('samurai.glb','wb').write(B_)
qt=lambda R:[round(float(x),5) for x in Ro.from_matrix(R).as_quat()]; pk=lambda p:{n:qt(R) for n,R in p.items()}
pg={}
for n,sd in(('yumi','ki'),('panah','ka')):
    R,T=pegang(sd); R=R@np.diag([-1,-1,1]) if n=='panah' else R
    if n=='yumi':   # putar busur pada porosnya sampai tali bebas dari lengan
        RD,TD=dunia(akhir); h_=ix['tangan_ki']; bj=np.concatenate([kulitkan(q,akhir)[0] for q in('hitatare__kain','kote__kain','kote__besi','kote__emas','manekin','sode_ki__sane')]+[Zr_[q][0] for q in Zr_ if q.startswith(('do__','waidate','tachi'))]); bj=bj[bj[:,0]>0]; sy=np.linspace(-.70,1.42,240); tl=Zr_['yumi__putih'][0]; za,zb=[tl[np.argsort(abs(tl[:,1]-y))[:4],2].mean() for y in(-.728,1.458)]; L_=np.stack([0*sy,sy,za+(zb-za)*(sy+.728)/2.186],1); c_=[]
        for an in range(-90,91,5):
            Q_=RD[h_]@R@Ro.from_euler('y',an,degrees=True).as_matrix(); d=cKDTree(bj).query(L_@Q_.T+RD[h_]@T+TD[h_])[0].min(); c_.append((an,round(d*1000)))
        an=min((a for a,d in c_ if d>=14),key=abs,default=max(c_,key=lambda x:x[1])[0]); print('putar busur',an,c_); R=R@Ro.from_euler('y',an,degrees=True).as_matrix()
    pg[n]={'tulang':'tangan_'+sd,'q':qt(R),'p':[round(float(x),5) for x in T]}
json.dump({'glb':base64.b64encode(B_).decode(),'mata':[round(float(x),4) for x in info['mata']],'alas':round(float(info['lantai'])-.007,4),'helm':{'skala':1,'geser':[0,0,0]},'pose':{'siaga':pk(siaga),'akhir':pk(akhir)},'pegang':pg},open('page/data/manekin_samurai.json','w')); print('segitiga',nt,'KB',len(B_)//1024)
