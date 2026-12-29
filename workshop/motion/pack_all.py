"""python3 gerak/pack_all.py <z ...> : rangka lengkap untuk beberapa zirah. results/base.json (bagian yang sama) + results/z_<z>.json, sim_<z>.pkl"""
import sys,os; sys.path.insert(0,'/home/claude/zirah/gerak'); sys.path.insert(0,'/home/claude/zirah/rakit')
from pack_motion import *; from scipy.spatial.transform import Rotation as Ro; from scipy.sparse import coo_matrix,diags
import base64
NML={'celana__rantai':'celana_rantai','celana__tali':'ikat_lutut','baju__rantai':'baju_rantai','mitten__rantai':'sarung_tangan','mitten__kulit':'telapak','tudung__rantai':'tudung_rantai','sarung_sabuk__sabuk':'sabuk_pedang','pedang__bilah':'pedang_bilah','pedang__besi':'pedang_logam','pedang__gagang':'pedang_gagang','sarung__kulit':'sarung_kulit','sarung__logam':'sarung_logam','sarung__sabuk':'sarung_tali','perisai__kayu':'perisai_belakang','perisai__muka':'perisai_muka','perisai__tepi':'perisai_tepi','perisai__sabuk':'perisai_tali','perisai__paku':'perisai_paku'}
LAP={'celana_rantai':'celana_rantai','ikat_lutut':'ikat_lutut','baju_rantai':'baju_rantai','sarung_tangan':'sarung_tangan','telapak':'telapak','tudung_rantai':'tudung_rantai','sabuk_pedang':'sabuk_pedang'}
BERSAMA={'celana_rantai','ikat_lutut','sarung_tangan','telapak','braies','pedang_bilah','pedang_logam','pedang_gagang','sarung_kulit','sarung_logam','sarung_tali','perisai_muka','perisai_belakang','perisai_tepi','perisai_tali','perisai_paku'}
KAKU.update(topi_besi='kepala',lambang=None); LN=[i for i,x in enumerate(NM) if x.startswith(('lengan','siku','hasta','tangan'))]
# tinggi mulai belahan jubah (depan, belakang); None berarti tertutup sampai bawah
BELAH={'templar':None,'sersan':None,'hospitaller1250':(-9,-9),'hospitaller':(-9,-9),'teutonik':(-1.0,-.96)}
BUKA=dict(teutonik=(-.945,-1.24))   # belahan yang membuka perlahan: tepi kiri dan kanan bersatu di atas, lepas di bawah
def bacaS():
    j=json.load(open('/home/claude/uji_b/data/shoes.json')); o=[]
    for q in j['L']:
        P=np.frombuffer(base64.b64decode(q['p']),'<i2').reshape(-1,3)/j['s']+np.array(j['o']); N=np.frombuffer(base64.b64decode(q['n_']),'i1').reshape(-1,3)/127; o.append(dict(lap='sepatu',nama='sepatu__'+q['m'],kulit=False,vis=True,mw=np.eye(4).ravel().tolist(),A=dict(position=P.astype(np.float32),normal=N.astype(np.float32)),I=np.frombuffer(base64.b64decode(q['i']),'<u2').reshape(-1,3),W=P,m=dict(peta=False,vc=False)))
    return o
def rata(p,I,U0,k,n=40):       # ratakan bobot sepanjang jala
    _,uq=np.unique(np.round(p,5),axis=0,return_inverse=True); uq=uq.ravel(); nu=uq.max()+1; t=uq[np.asarray(I).reshape(-1,3)]; e=np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(nu,nu)).tocsr(); A.data[:]=1; A=diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
    c=np.bincount(uq); U=np.zeros((nu,U0.shape[1])); np.add.at(U,uq,U0); U/=c[:,None]; K=np.zeros(nu); np.add.at(K,uq,k); K=(K/c)[:,None]
    for _ in range(n): U=U*(1-K)+(A@U)*K
    return U[uq]
def dekat(kr,W,p,k,sg): d,j=kr.query(p,k=k); w=np.exp(-((d-d[:,:1])/sg)**2); w/=w.sum(1,keepdims=True); return np.einsum('ij,ijk->ik',w,W[j]),d
def rusuk(p,I): _,u=np.unique(np.round(p,4),axis=0,return_inverse=True); u=u.ravel(); t=u[np.asarray(I).reshape(-1,3)]; e,c=np.unique(np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1),axis=0,return_counts=True); return u,t,e,np.isin(u,np.unique(e[c==1]))
def rapikan(p,I):              # sudut runcing di lubang lengan diratakan
    # bibir bawah lubang lengan mencuat 2 cm dari sisi badan: ditarik masuk, lalu diratakan
    x=np.abs(p[:,0]); k=ss((-.24-p[:,1])/.09)*(1-ss((-.42-p[:,1])/.06)); q=p.copy(); q[:,0]=np.sign(p[:,0])*np.where(x>.168,x*(1-k)+(.168+(x-.168)*.2)*k,x)
    return rata(q,I,q,.45*k*ss((x-.12)/.04),8)
def benang(p,I,W):             # jahitan tepi yang terpisah dari kain mengikuti kain terdekat
    from scipy.sparse.csgraph import connected_components as cc
    u,t,e,b=rusuk(p,I); n=u.max()+1; _,k=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),directed=False); k=k[u]; h=np.bincount(k); utm=np.isin(k,np.where(h>.2*h.max())[0]); print('   bagian kain',np.sort(h)[::-1][:8]); W=W.copy()
    if (~utm).any(): W[~utm],_=dekat(cKDTree(p[utm]),W[utm],p[~utm],4,.004)
    return W
DLM={}
def dalam(SIM,IT):             # seberapa jauh tiap titik berada di balik jubah; di layar titik itu digambar sedikit lebih ke belakang
    p,I=IT; _,u=np.unique(np.round(p,4),axis=0,return_inverse=True); u=u.ravel(); t=u[np.asarray(I).reshape(-1,3)]; e,c=np.unique(np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1),axis=0,return_counts=True); b=np.isin(u,np.unique(e[c==1])); jk=cKDTree(p); tp=cKDTree(p[b])
    for l,n,q,W,_ in SIM:
        if n in('baju_rantai','tudung_rantai','gambeson'):
            d=jk.query(q)[0]; g=tp.query(q)[0]; k=ss((g-d-.002)/.014)*(1-ss((d-.045)/.03))*(1-ss((W[:,LN].sum(1)-.55)/.3)); DLM[n]=k
        elif n=='manekin': DLM[n]=1-ss((q[:,1]+.10)/.05)
        elif n=='celana_rantai': DLM[n]=1-ss((-q[:,1]-1.0)/.2)
def satu(z):
    SIM=[]; MM=[]; BHN={}; KK={}; bel=BELAH[z]
    for m in baca(z)['L']+(bacaS() if z=='sersan' else []):
        n=m['nama']; l=m['lap']
        if not m['vis'] or l in('topi_kain','topi_baja','topi','mantel'): continue
        c=NML.get(n,n); BHN[c]=n
        if l in('pedang','perisai'): KK[c]=m; continue
        mw=np.array(m['mw']).reshape(4,4).T; A=dict(m['A'])
        if np.abs(mw-np.eye(4)).max()>1e-5: A['position']=(A['position']@mw[:3,:3].T+mw[:3,3]).astype(np.float32); A['normal']=(A['normal']@np.linalg.inv(mw[:3,:3])).astype(np.float32)
        L={'jubah__lambang':'lambang','jubah__sabuk':'sabuk','jubah__besi':'sabuk','jubah__wol':'jubah'}.get(n,LAP.get(c,l))
        if l=='sarung' : L='sarung'; KK.setdefault('sarung_mw',mw)
        m={**m,'A':A,'lap':L,'nama':c}; p=A['position'].astype(float); I=np.asarray(m['I']).reshape(-1,3).astype(int)
        if l=='manekin': s=(p[I][:,:,1]>-.42).all(1) if z=='sersan' else (p[I][:,:,1]>-.09).all(1)&(p[I][:,:,2]>-.03).all(1); I=I[s]   # di balik helm cukup wajahnya
        if l=='gambeson': y=p[I][:,:,1].max(1); x=np.abs(p[I][:,:,0]).min(1); I=I[(y<-.74)|((x>.235)&(y<-.56))]     # yang tertutup rantai dibuang supaya tidak mengintip di ketiak
        if L in KAKU and L!='lambang' and L!='sabuk_pedang': W=bobotL(m,p)
        elif L in('lambang','sabuk','sabuk_pedang'): W=None
        else: W=bobotL({**m,'lap':'celana' if L in('sepatu',) else L},p)
        if L=='jubah' and bel is not None:       # jubah tanpa belahan: kiri dan kanan disambung di atas belahannya
            a=np.abs(p[:,0]); 
            for ys,sis in((bel[0],p[:,2]+.03>0),(bel[1],p[:,2]+.03<=0)):
                h=.095*ss((p[:,1]-ys)/.10)+1e-6; f=ss((p[:,0]+h)/(2*h))
                if z in BUKA: h=.095; g=ss((BUKA[z][0]-p[:,1])/(BUKA[z][0]-BUKA[z][1])); f=ss((p[:,0]+h)/(2*h))*(1-g)+(p[:,0]>0)*g
                for s_ in(1,2):
                    for q in range(1,5):
                        ki,ka=IX[f'rok{s_}{q}_ki'],IX[f'rok{s_}{q}_ka']; t=W[:,ki]+W[:,ka]; W[:,ki]=np.where(sis,t*f,W[:,ki]); W[:,ka]=np.where(sis,t*(1-f),W[:,ka])
        SIM.append([L,c,p,W,I]); MM.append(m)
    ib=next(i for i,s in enumerate(SIM) if s[1]=='baju_rantai'); rp,rW=SIM[ib][2],SIM[ib][3]; ok=rW[:,LN].sum(1)<.7; kr=cKDTree(rp[ok]); rW=rW[ok]
    ij=next(i for i,s in enumerate(SIM) if s[0]=='jubah'); l,n,p,W,I=SIM[ij]
    V,_=dekat(kr,rW,p,60,.028); k=ss((p[:,1]+.62)/.08)[:,None]; V[:,LN]*=ss((p[:,1]+.36)/.16)[:,None]; V/=V.sum(1,keepdims=True); W=W*(1-k)+V*k
    ket=lambda p:.7*(1-ss((np.minimum(*[np.linalg.norm((p-[sx*.185,-.30,-.03])*[1,.8,1],axis=1) for sx in(1,-1)])-.10)/.10))
    p=rapikan(p,I) if z in('templar','sersan') else p; SIM[ij][2]=p; MM[ij]['A']['position']=p.astype(np.float32); IT=(p,I); W=benang(p,I,rata(p,I,W,ket(p),60)); SIM[ij][3]=W; jk=cKDTree(p); jW=W
    for s in SIM:
        l,n,p,W,I=s
        if n in('baju_rantai','tudung_rantai','gambeson'):
            U,d=dekat(jk,jW,p,10,.010); k=(ss((.026-d[:,0])/.012)*ss((p[:,1]+.62)/.06)*(1-ss((W[:,LN].sum(1)-.30)/.25))*(1-ss((p[:,1]+(.17 if n[0]=='t' else 0))/.05)))[:,None]; s[3]=rata(p,I,W*(1-k)+U*k,ket(p),40) if n!='tudung_rantai' else W*(1-k)+U*k
        elif l in('sabuk','sabuk_pedang','lambang'): s[3],_=dekat(jk,jW,p,16,.012)
    dalam(SIM,IT); pickle.dump((NM,IN,PS,[tuple(s) for s in SIM]),open(f'gerak/sim_{z}.pkl','wb')); return SIM,MM,BHN,KK
def letak(z,KK):
    bd=json.load(open('rakit/results/body.json')); o={}
    for nm,L,b,lt in(('tangan',('lengan_ka','siku_ka','hasta_ka','tangan_ka'),'tangan_ka',bd['lt']['ksatria.pedang']),('perisai',('lengan_ki','siku_ki'),'siku_ki',bd['lt']['templar.perisai'])):
        lg=bd['lg']['pedang' if nm=='tangan' else 'perisai']; D=np.eye(3); X=PS[IX[L[0]]].copy(); pr=None
        for t in L:
            if pr is not None: X=X+D@(PS[IX[t]]-PS[IX[pr]])
            D=D@Ro.from_quat(lg[t]).as_matrix(); pr=t
        o[nm]=(b,D.T@Ro.from_quat(lt['q']).as_matrix(),D.T@(np.array(lt['p'])-X))
    mw=KK['sarung_mw']; o['sarung']=('gantung',mw[:3,:3],mw[:3,3]-PS[IX['gantung']]); return o
if __name__=='__main__':
    zz=sys.argv[1:] or list(BELAH); DS={}
    for z in ['templar']+[q for q in zz if q!='templar']:
        SIM,MM,BHN,KK=satu(z); 
        if z=='templar': LT=letak(z,KK); pickle.dump((LT,[(n,KK[n]['A']['position'].astype(float),KK[n]['I']) for n in('pedang_bilah','pedang_logam','pedang_gagang')]),open('gerak/sword.pkl','wb'))
        import cover as TU; TTP=TU.tutup(SIM); J={}
        for m,(l,n,p,W,I) in zip(MM,SIM):
            if n in BERSAMA and z!='templar': continue
            if n in TTP: I=I[TTP[n]]
            pk=np.unique(I); ub=np.full(len(p),-1); ub[pk]=np.arange(len(pk)); m2={**m,'A':{k:v[pk] for k,v in m['A'].items()},'I':ub[I]}; q={**kemasG(m2,W[pk]),'l':l}; q.update(d=b64(np.round(DLM[n][pk]*255).astype('u1'))) if n in DLM else None; (DS if n in BERSAMA else J)[n]=q
        if z=='templar':
            for n in BERSAMA:
                if n in KK: q=kemasM({**KK[n],'kulit':False}); q['l']=n.split('_')[0]; DS[n]=q
            json.dump(dict(perisai=[IX[LT['perisai'][0]],np.round(LT['perisai'][1],5).tolist(),np.round(LT['perisai'][2],5).tolist()],pedang={k:[IX[b],np.round(R,5).tolist(),np.round(p,5).tolist()] for k,(b,R,p) in LT.items() if k!='perisai'},tulang=[[n,int(i),*[round(float(x),5) for x in p]] for n,i,p in zip(NM,IN,PS)],j=DS),open('gerak/results/base0.json','w'),separators=(',',':'))
        json.dump(dict(bhn={a:b for a,b in BHN.items() if a!=b},j=J),open(f'gerak/results/z0_{z}.json','w'),separators=(',',':')); tri=lambda J:sum(len(base64.b64decode(q['i']))//6 for q in J.values()); print(z,'segitiga',tri(J),'+ bersama',tri(DS),os.path.getsize(f'gerak/results/z0_{z}.json')//1000,'KB')
