"""ZIR=<z> python3 clip_z.py : ayunan rok, sarung pedang, dan lengan perisai untuk zirah z. hasil di clip_<z>.pkl"""
import os; from shield import *; import create as BU
Z=os.environ.get('ZIR','templar'); RB=[i for i,n in enumerate(NM) if n.startswith('rok') or n=='gantung']; BER=Z!='sersan'
if __name__=='__main__':
    o=[]
    KK=pickle.load(open('selection.pkl','rb'))
    for k in KK:
        if k['n']=='menebas':        # tangan kiri yang kosong menyentuh pedang: diturunkan sedikit ke arah sikap berdiri
            q=k['q']=k['q'].copy(); qa=KK[0]['q'][0]
            for j in [i for i,n in enumerate(NM) if n.endswith('_ki') and n.startswith(('lengan','siku','hasta','tangan'))]:
                A=Ro.from_quat(q[:,j]); q[:,j]=(A*Ro.from_rotvec((A.inv()*Ro.from_quat(np.repeat(qa[None,j],len(q),0))).as_rotvec()*.48)).as_quat()
        D,X=dunia(k); n=len(D); t=[round(float(BU.tembusL(D,X,s).max()*1000),1) for s in('ki','ka')]
        D3,X3=np.concatenate([D]*3),np.concatenate([X]*3)
        for b in RB: D3[:,b]=D3[:,0]
        BU.MJ[0]=(.024 if k['n']=='berjalan' else .017) if Z in BU.KOP else .014; D3,A1,A2=BU.rok(D3,maju(D3,X3[:,0])); D=D3[n:2*n]; q=lokal(D); k2=dict(n=k['n'],q=q,r=k['r']); r=dict(k2,rok=q[:,RB])
        print(Z,k['n'],'lengan mm',t,'rok',np.degrees(A1.max()).round(),np.degrees(A2.max()).round())
        if BER: a=dict(berdiri={},berjalan={},menebas=dict(ikut=.45,dy=-.08,lam=.8,tarik=3.,sg=2.2))[k['n']]; r['p']=pasang(k2,**a)['q']
        o.append(r)
    pickle.dump((RB,o),open(f'clip_{Z}.pkl','wb'))
    import drawing as GB
    for r in o:
        for P in ([0,1] if BER else [0]):
            D,X=dunia(dict(q=r['p'] if P else r['q'],r=r['r'])); F=np.linspace(0,len(D)-1,7).astype(int); di='tangan' if r['n']=='menebas' else 'sarung'; R=[]
            for y in (0,-90,180): R.append(np.hstack([(GB.gambarP if P else (lambda v,D,X,*a:gambar(v,*a)))(pose(D[f],X[f],di),D[f],X[f],y,*((360,) if di=='tangan' else (270,))) for f in F]))
            cv2.imwrite(f'/tmp/kz_{Z}_{r["n"]}{"_p" if P else ""}.jpg',np.vstack(R))
