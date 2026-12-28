import numpy as np, json, struct, base64, sys
from scipy import ndimage as N
def glb(p):
    b=base64.b64decode(json.load(open(p))['glb']); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+L]); B=b[28+L:]; o={}
    for n in j['nodes']:
        if 'mesh' not in n: continue
        q=j['meshes'][n['mesh']]['primitives'][0]
        def a(i,t,c): x=j['accessors'][i]; bv=j['bufferViews'][x['bufferView']]; return np.frombuffer(B,t,x['count']*c,bv.get('byteOffset',0)).reshape(-1,c)
        o[n['name']]=(a(q['attributes']['POSITION'],'<f4',3).astype(float),a(q['indices'],'<u2',1).reshape(-1,3))
    return o
H=glb('page/data/helm_salib_kuningan.json')
sv=H['salib'][0]; q=sv[(abs(sv[:,0])>.02)&(abs(sv[:,0])<.07)&(sv[:,2]>.09)]; ys=np.unique(q[:,1].round(4)); g=np.diff(ys); i=[k for k in range(len(g)) if ys[k]>.14 and ys[k]<.19]; k=max([k for k in i if ys[k]<.1707<ys[k+1]] or i,key=lambda k:g[k]); celah=(ys[k],ys[k+1]); print('celah',celah)
mb=H['muka_bawah'][0]; c=mb[(mb[:,0]<-.05)&(mb[:,0]>-.099)&(mb[:,1]>.045)&(mb[:,1]<.115)&(mb[:,2]>0)]; c=c[np.linalg.norm(c[:,:2]-[-.0835,.081],axis=1)<.030]; salib=c.mean(0); print('lubang salib',salib,len(c))
data={}
for s in('male',):
    lap,info=np.load(f'lapis2_{s}.npy',allow_pickle=True); M=np.load(f'medan2_{s}.npz'); lo,h,lo2,h2=M['lo'],float(M['h']),M['lo2'],float(M['h2']); kulit,sab,luar=M['kulit'],M['sab'],M['luar']
    at=lambda F,p,l,q:N.map_coordinates(F,((np.asarray(p)-l)/q).T,order=1,mode='constant',cval=.2)
    f=lambda F,p:at(F,p,lo,h) if F is sab else at(luar,p,lo2,h2) if F is luar else np.minimum(at(luar,p,lo2,h2),at(kulit,p,lo,h)); ff=None
    K=info['k']; hd=lap['tudung_rantai'][0]; hd=hd[(hd[:,1]>0)]; zm=(hd[:,2].min()+hd[:,2].max())/2; ym=sum(celah)/2; bz=(H['muka_atas'][0][:,2].max()+H['belakang_atas'][0][:,2].min())/2
    for sc in np.arange(1.0,1.2,.01):
        best=None
        for dz in np.arange(-.021,.0215,.003):
            T=np.array([0,-ym*sc,zm-bz*sc+dz]); mn=min(f(luar,H['bantalan'][0]*sc+T).min(),f(ff,H['muka_bawah'][0]*sc+T).min()+.002,f(ff,H['belakang_bawah'][0]*sc+T).min()+.002)
            if best is None or mn>best[0]: best=(mn,T,dz)
        if sc<1.005: print('   ',round(sc,2),'bantalan',round(f(luar,H['bantalan'][0]*sc+best[1]).min()*1000,1),H['bantalan'][0][f(luar,H['bantalan'][0]*sc+best[1]).argmin()].round(3),'muka',round(f(ff,H['muka_bawah'][0]*sc+best[1]).min()*1000,1),H['muka_bawah'][0][f(ff,H['muka_bawah'][0]*sc+best[1]).argmin()].round(3),'belakang',round(f(ff,H['belakang_bawah'][0]*sc+best[1]).min()*1000,1),H['belakang_bawah'][0][f(ff,H['belakang_bawah'][0]*sc+best[1]).argmin()].round(3),'dz',best[2])
        if best[0]>-.0092: break
    mn,T,dz=best; sc=float(sc); w=np.ptp(H['muka_bawah'][0][:,0])*sc; print(s,'skala',round(sc,3),'celah minimum mm',round(mn*1000,1),'dz',dz,'lebar helm',round(w,3))
    e=info['mata']; zs=sv[(abs(sv[:,0]-.03)<.012)&(abs(sv[:,1]-ym)<.02)][:,2].mean()*sc+T[2]; jarak=zs-e[2]-.012*K; tinggi=(celah[1]-celah[0])*sc; sud=2*np.degrees(np.arctan(tinggi/2/jarak)); print('  mata ke celah mm',jarak*1000,'tinggi celah mm',tinggi*1000,'sudut',sud)
    # rantai pengaman: dari lubang salib kanan pemakai ke dada
    A=salib*sc+T; grad=lambda p:np.array([f(ff,[p+np.eye(3)[a]*.004])[0]-f(ff,[p-np.eye(3)[a]*.004])[0] for a in range(3)])
    B=np.array([-.075*K,info['pinggang']+.004,.34])
    while f(sab,[B])[0]>.0035: B[2]-=.001
    t=np.linspace(0,1,120)[:,None]; out=np.array([-.45,0,.9]); C=(1-t)**3*(A-out*.010)+3*(1-t)**2*t*(A+out*.045+[0,-.05,0])+3*(1-t)*t*t*(B+[0,.22,.02])+t**3*B
    for _ in range(140):
        d=f(ff,C); push=np.clip(.0070-d,0,.004); 
        G=np.array([grad(p) for p in C]); G/=np.maximum(np.linalg.norm(G,axis=1,keepdims=True),1e-6); push[:6]=0; push[-3:]=0; C=C+G*push[:,None]; C[1:-1]=.5*C[1:-1]+.25*(C[2:]+C[:-2])
        if push.max()<1e-4: break
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); n=int(L[-1]/.0112); P=np.stack([np.interp(np.linspace(0,L[-1],n+1),L,C[:,a]) for a in range(3)],1); print('  mata rantai',n,'panjang',round(L[-1],3))
    V=[];Nn=[];F=[];o=0
    def torus(c,t,b,rl,rw,r,nu=12,nv=6):
        global o
        nn=np.cross(t,b); u=np.arange(nu)*2*np.pi/nu; w=np.arange(nv)*2*np.pi/nv; cc=c+np.outer(np.cos(u)*rl,t)+np.outer(np.sin(u)*rw,b); d=np.outer(np.cos(u)*rw,t)+np.outer(np.sin(u)*rl,b); d/=np.linalg.norm(d,axis=1,keepdims=True)
        N3=d[:,None]*np.cos(w)[None,:,None]+nn*np.sin(w)[None,:,None]; V.append((cc[:,None]+N3*r).reshape(-1,3)); Nn.append(N3.reshape(-1,3)); i,j=np.mgrid[0:nu,0:nv]; a=i*nv+j; b_=((i+1)%nu)*nv+j; c_=i*nv+(j+1)%nv; e_=((i+1)%nu)*nv+(j+1)%nv
        fa=np.concatenate([np.stack([a,b_,c_],-1).reshape(-1,3),np.stack([b_,e_,c_],-1).reshape(-1,3)]); p=V[-1]; fn=np.cross(p[fa[:,1]]-p[fa[:,0]],p[fa[:,2]]-p[fa[:,0]]); 
        if (fn*Nn[-1][fa[:,0]]).sum()<0: fa=fa[:,::-1]
        F.append(fa+o); o+=len(p)
    for i in range(n):
        t_=P[i+1]-P[i]; t_/=np.linalg.norm(t_); g_=grad((P[i]+P[i+1])/2)+[0,0,1e-3]; g_/=np.linalg.norm(g_); b1=np.cross(t_,g_); b1/=np.linalg.norm(b1); b2=np.cross(t_,b1); torus((P[i]+P[i+1])/2,t_,b1 if i%2 else (b1*.5+b2*.87),.0083,.0048,.0013)
    g_=np.array([(f(sab,[B+np.eye(3)[a]*.004])[0]-f(sab,[B-np.eye(3)[a]*.004])[0]) for a in range(3)]); g_/=np.linalg.norm(g_); up=np.array([0,1.,0])-g_[1]*g_; up/=np.linalg.norm(up); torus(B+g_*.003,up,np.cross(g_,up),.011,.011,.0021,18,8)
    lap['rantai']=(np.concatenate(V),np.concatenate(Nn),np.concatenate(F))
    np.save('rantai.npy',np.array(lap['rantai'],dtype=object),allow_pickle=True)
    # tulis GLB
    ch=[];acc=[];bv=[];mesh=[];nodes=[];bb=b''
    for nm in('manekin','braies','celana_rantai','ikat_lutut','gambeson','baju_rantai','topi_kain','topi_baja','tudung_rantai','jubah','sabuk','rantai'):
        v,nr,fa=lap[nm]; v=np.asarray(v,'<f4'); nr=np.round(nr/np.maximum(np.linalg.norm(nr,axis=1,keepdims=True),1e-9)*127).astype('i1'); nr=np.pad(nr,((0,0),(0,1))); i0=len(bv)
        for x,tg in((v.tobytes(),34962),(nr.tobytes(),34962),(np.asarray(fa,'<u2').tobytes(),34963)): bv.append({'buffer':0,'byteOffset':len(bb),'byteLength':len(x),'target':tg}|({'byteStride':4} if x is not None and len(bv)==i0+1 else {})); bb+=x+b'\0'*(-len(x)%4)
        a0=len(acc); acc+=[{'bufferView':i0,'componentType':5126,'count':len(v),'type':'VEC3','min':v.min(0).tolist(),'max':v.max(0).tolist()},{'bufferView':i0+1,'componentType':5120,'normalized':True,'count':len(v),'type':'VEC3'},{'bufferView':i0+2,'componentType':5123,'count':fa.size,'type':'SCALAR'}]
        mesh.append({'name':nm,'primitives':[{'attributes':{'POSITION':a0,'NORMAL':a0+1},'indices':a0+2}]}); nodes.append({'mesh':len(nodes),'name':nm})
    js=json.dumps({'asset':{'version':'2.0','generator':'pas2.py'},'extensionsUsed':['KHR_mesh_quantization'],'extensionsRequired':['KHR_mesh_quantization'],'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':mesh,'accessors':acc,'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]},separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
    B_=struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bb
    nm={'male':'laki','female':'perempuan'}[s]; open(f'{nm}.glb','wb').write(B_)
    json.dump({'glb':base64.b64encode(B_).decode(),'helm':{'skala':round(sc,3),'geser':[round(float(x),4) for x in T]},'mata':[round(float(x),4) for x in e],'alas':round(float(info['lantai']),4),'pinggang':round(float(info['pinggang']),4),'puncak':round(float(info['puncak']),4),'pandang':{'tinggi_mm':round(tinggi*1000,1),'jarak_mm':round(jarak*1000),'sudut':round(sud)}},open(f'page/data/manekin_{nm}.json','w')); print('  KB',len(B_)//1024)
