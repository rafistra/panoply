"""Cat perisai Templar yang sudah dipakai: bekas tebasan, cat terkelupas di tepi, retak halus, lumpur di ujung bawah. Sumber bersih ada di bengkel/weathering/asli/."""
import numpy as np,cv2,json,base64,os,sys;sys.path.insert(0,'/home/claude/zirah/bengkel');import parts_library as pustaka
os.chdir('/home/claude/zirah')
def jala(f,nama):
    j=json.load(open(f));b=base64.b64decode(j['glb']) if 'glb' in j else pustaka.rakit(j);n=int.from_bytes(b[12:16],'little');J=json.loads(b[20:20+n]);B=b[28+n:]
    m=J['meshes'][next(x['mesh'] for x in J['nodes'] if x.get('name')==nama)]['primitives'][0]
    def ac(i):
        a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];k={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];dt={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1',5122:'<i2'}[a['componentType']];sz=np.dtype(dt).itemsize*k;st=v.get('byteStride',sz);o=v.get('byteOffset',0)+a.get('byteOffset',0)
        x=np.stack([np.frombuffer(B,dt,k,o+i*st) for i in range(a['count'])]);return x/np.iinfo(dt).max if a.get('normalized') else x
    return ac(m['attributes']['POSITION']).astype(float),ac(m['attributes']['TEXCOORD_0']).astype(float),ac(m['indices']).reshape(-1,3)
def derau(h,w,sel,s):
    q=np.random.default_rng(s);o=np.zeros((h,w),np.float32);A=1.
    while sel>=2:
        o+=A*cv2.resize(q.random((int(h/sel)+2,int(w/sel)+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);A*=.55;sel/=2
    return (np.argsort(np.argsort(o.ravel()))/(o.size-1)).reshape(h,w).astype(np.float32)
hl=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def usang(id,f,nama,keluar,s,tebas):
    P,uv,T=jala(f,nama);I=cv2.imread(f'bengkel/weathering/asli/{id}.jpg');h0,w0=I.shape[:2];k=1024/max(h0,w0) if max(h0,w0)<1000 else 1;I=cv2.resize(I,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);h,w=I.shape[:2];I=(I.astype(np.float32)/255)
    A=np.c_[uv,np.ones(len(uv))];C=np.linalg.lstsq(A,P[:,:2],rcond=None)[0];sis=np.abs(A@C-P[:,:2]).max();mpx=abs(C[1,1])/h
    M=np.zeros((h,w),np.uint8);[cv2.fillConvexPoly(M,np.round(uv[t]*[w,h]*16).astype(np.int32),255,cv2.LINE_8,4) for t in T];M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((3,3)));mm=cv2.copyMakeBorder(M,1,1,1,1,cv2.BORDER_CONSTANT);d=cv2.distanceTransform(mm,cv2.DIST_L2,5)[1:-1,1:-1]*mpx
    gx,gy=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);Y=(gx*C[0,1]+gy*C[1,1]+C[2,1]);y0=P[:,1].min();q=np.random.default_rng(s);print(id,(h,w),'sisa uv',round(sis,4),'tepi maks',round(d.max(),3))
    px=lambda m_:m_/mpx;n1=derau(h,w,px(.16),s+1);n2=derau(h,w,px(.03),s+2);n3=derau(h,w,px(.008),s+3)
    kulit=np.array([.33,.50,.64],np.float32)*(.72+.45*n3[...,None]);kayu=np.array([.30,.44,.58],np.float32)*(.65+.5*derau(h,w,px(.02),s+4)[...,None])
    # kusam dan menguning
    I=I*(1-.20*hl(.35,.95,n1)[...,None])*np.array([.86,.95,.98]);
    # retak halus cat
    pt=q.random((int(1/(mpx*mpx*w*h)**0*w*h*mpx*mpx/.0085**2),2))*[w,h];sd=cv2.Subdiv2D((0,0,w+1,h+1));[sd.insert((float(a),float(b))) for a,b in pt];V,_=sd.getVoronoiFacetList([]);R=np.zeros((h,w),np.uint8);[cv2.polylines(R,[np.round(v*16).astype(np.int32)],True,255,1,cv2.LINE_AA,4) for v in V]
    R=cv2.remap(R,(gx*w+(n2-.5)*14).astype(np.float32),(gy*h+(n3-.5)*8).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)/255.;I*=1-.26*(R*hl(.55,.85,n1))[...,None]
    # tebasan dan benturan
    G=np.zeros((h,w),np.float32);Bb=np.zeros((h,w),np.float32);Kl=np.zeros((h,w),np.float32);dal=np.argwhere(d>.035);atas=np.argwhere((d>.004)&(d<.016)&(Y>P[:,1].max()-.10))
    for i in range(tebas):
        if i%3==0 and len(atas):c=atas[q.integers(len(atas))][::-1].astype(float);a=np.pi/2+q.normal(0,.35);L=px(q.uniform(.03,.085))
        else:c=dal[q.integers(len(dal))][::-1].astype(float);a=q.choice([.75,2.35])+q.normal(0,.3);L=px(q.uniform(.035,.15))
        t=np.linspace(-.5,.5,24);bk=q.normal(0,.014);X=np.c_[c[0]+np.cos(a)*t*L-np.sin(a)*bk*L*4*t*t,c[1]+np.sin(a)*t*L+np.cos(a)*bk*L*4*t*t];n_=np.array([-np.sin(a),np.cos(a)]);lb=px(q.uniform(.0011,.0024))*np.sqrt(np.clip(1-(2*t)**2,0,1))
        cv2.fillPoly(G,[np.round(np.r_[X+n_*lb[:,None],(X-n_*lb[:,None])[::-1]]*16).astype(np.int32)],1.,cv2.LINE_AA,4)
        kl=px(q.uniform(.003,.007))*np.sqrt(np.clip(1-(2*t)**2,0,1))*(.45+q.random(24)*1.1);kr=px(q.uniform(.002,.005))*np.sqrt(np.clip(1-(2*t)**2,0,1))*(.4+q.random(24)*1.1);cv2.fillPoly(Kl,[np.round(np.r_[X+n_*kl[:,None],(X-n_*kr[:,None])[::-1]]*16).astype(np.int32)],1.,cv2.LINE_AA,4)
    for i in range(tebas*7):
        c=dal[q.integers(len(dal))][::-1].astype(float);a=q.uniform(0,np.pi) if i%3 else q.normal(.9,.3);L=px(q.uniform(.015,.11));v=np.array([np.cos(a),np.sin(a)])*L/2;cv2.line(Bb,tuple(int(x) for x in np.round((c-v)*16)),tuple(int(x) for x in np.round((c+v)*16)),float(q.uniform(.25,.8)),1,cv2.LINE_AA,4)
    # cat terkelupas: paling banyak di tepi
    ke=n2*.62+n3*.18+n1*.20;am=.93-.40*np.exp(-d/.010)-.12*np.exp(-d/.05);K=np.maximum(hl(0,.018,ke-am),np.clip(Kl*1.0*hl(.18,.45,n3+.12),0,1));bay=cv2.GaussianBlur(K,(0,0),1.6);ddl=hl(0,.02,ke-am-.10)
    I=I*(1-.45*np.clip(bay-K,0,1)[...,None]*1.6);I=I*(1-K[...,None])+(kulit*(1-ddl[...,None])+kayu*ddl[...,None])*K[...,None]
    I=I*(1-Bb[...,None]*.55)+np.array([.30,.40,.47])*Bb[...,None]*.40;gl=cv2.GaussianBlur(G,(0,0),px(.0012));I=I*(1-.35*gl[...,None]);I=I*(1-G[...,None])+np.array([.055,.075,.10])*G[...,None];tp=np.clip(np.roll(G,2,0)-G,0,1);I=I*(1-.6*tp[...,None])+np.array([.50,.66,.78])*.6*tp[...,None]
    # debu, noda tangan, lumpur dari bawah
    db=np.array([.27,.40,.50]);a=.10+.26*hl(.45,.95,derau(h,w,px(.10),s+7));I=I*(1-a[...,None])+db*a[...,None]*(.8+.3*n3[...,None])
    t=(Y-y0)/(P[:,1].max()-y0);lm=np.clip(hl(.42,.0,t+(n1-.5)*.30+(n2-.5)*.10)*.85,0,1);cp=hl(.86,.90,derau(h,w,px(.013),s+8))*hl(.75,.15,t)*.8;a=np.maximum(lm*(.55+.45*n3),cp);I=I*(1-a[...,None])+np.array([.13,.20,.27])*a[...,None]*(.75+.5*n2[...,None])
    I*=1-.30*np.exp(-d/.012)[...,None]
    cv2.imwrite(keluar,(np.clip(I,0,1)*255).astype(np.uint8),[1,88]);return I,M
if __name__=='__main__':
    L=[usang('templar','page/data/mannequin_male.json','perisai_muka','page/textures/shield_templar.jpg',21,13),usang('templar1170','page/armours/templar1170/model.json','perisai__muka','page/armours/templar1170/shield.jpg',34,14),usang('templar1300','page/armours/templar1300/model.json','perisai__muka','page/armours/templar1300/shield.jpg',47,12),usang('turkopol','page/armours/turkopol/model.json','perisai__muka','page/armours/turkopol/shield.jpg',58,8)]
    cv2.imwrite('/tmp/ps.png',np.hstack([cv2.resize((np.clip(np.where(M[...,None]>0,I,.4),0,1)*255).astype(np.uint8),(int(I.shape[1]*900/I.shape[0]),900)) for I,M in L]))
