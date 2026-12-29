import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
from modelkit import *
q=np.load('/mnt/user-data/uploads/Zirah Richard I/hasil.npz'); g=lambda n:tuple(q[n+'|'+k] for k in 'vnfu'); p=lambda n:tuple(q[n+'|'+k] for k in 'vnf')
def satu(*L): 
    k=0;o=[[],[],[],[]]
    for m in L: [o[i].append(m[i]+(k if i==2 else 0)) for i in range(4)]; k+=len(m[0])
    return tuple(np.concatenate(x) for x in o)
M,B,E,j=buka_glb('mannequin_male'); GN={'celana_rantai':'celana__rantai','ikat_lutut':'celana__tali_kulit','gambeson':'gambeson__lapis','baju_rantai':'baju__rantai','sarung_tangan':'mitten__rantai','telapak':'mitten__kulit','topi_kain':'topi__linen','tudung_rantai':'tudung__rantai','perisai_tali':'perisai__tali'}
J={GN[n]:M[n] for n in GN}; BB={GN[n]:B[n] for n in B if n in GN}
J.update({'tunik__samit':satu(g('e_rok'),g('e_rok_atas')),'tunikatas__wolmerah':p('e_tunik_atas'),'tunikatas__sutra':p('tunik_tali'),'taji__emas':p('taji_emas'),'taji__kulit':p('taji_kulit'),
 'sabuk__sutra':p('sabuk_sutra'),'sabuk__emas':p('sabuk_emas'),'sabuk__sutra2':p('sabuk_ujung'),'sabuk__emas2':p('sabuk_ujung_emas'),'sarung__sisik':g('sarung_sisik'),'sarung__perak':p('sarung_tepi'),'sarung__emas':p('sarung_emas'),
 'pedang__bilah':p('pedang_bilah'),'pedang__emas':p('pedang_hulu'),'pedang__sutra':p('pedang_gagang'),'pedang__kawat':p('pedang_kawat'),'mantel__kainbiru':g('e_mantel'),'mantel__bis':p('mantel_bis'),'mantel__emas':p('mantel_bros'),'mantel__sutra':p('mantel_tali'),
 'perisai__muka':g('e_perisai_muka'),'perisai__kulit':p('perisai_belakang'),'perisai__emas':p('perisai_tepi'),
 'kabuto_kipas__emas':p('kabuto_kipas__emas'),'kabuto_singa__jambul':g('kabuto_singa__jambul'),'kabuto_singa__emas':p('kabuto_singa__emas'),'kabuto_pita__emas':p('e_kabuto_pita__emas'),'kabuto_muka__helm':p('e_kabuto_muka__baja'),'kabuto_muka__paku':p('kabuto_muka__paku'),'kabuto_batok__helm':p('e_kabuto_batok__baja'),'kabuto_dalam__lapis':p('e_kabuto_dalam__lapis')})
BB['tunikatas__wolmerah']='lengan'
# tali pinggang dinaikkan supaya sambungan badan dan rok tertutup
v,n_,f_=J['tunikatas__sutra']; v=v.copy(); v[:,1]=-.597+(v[:,1]+.607)*1.45; c=np.array([0,0,-.025]); k=1+.002/np.hypot(v[:,0],v[:,2]+.025)[:,None]; v[:,[0,2]]=(v-c)[:,[0,2]]*k+c[[0,2]]; J['tunikatas__sutra']=(v,n_,f_)
# bibir jaket berisi ditarik ke dalam baju rantai
def ringan(m,r):   # kurangi segitiga lapisan yang akhirnya tertutup
    import bpy; me=bpy.data.meshes.new('x'); me.from_pydata(np.asarray(m[0],float).tolist(),[],np.asarray(m[2]).tolist()); ob=bpy.data.objects.new('x',me); bpy.context.scene.collection.objects.link(ob); d=ob.modifiers.new('d','DECIMATE'); d.ratio=r; e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); V=np.array([q.co[:] for q in e.vertices]); F=np.array([t.vertices[:] for t in e.loop_triangles]); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V); [np.add.at(N,F[:,i],fn) for i in range(3)]; return V,u_(N),F
v,n_,f_=J['gambeson__lapis'][:3]; v=np.array(v,float); q_=v[:,1]<-1.004; v[q_,1]=-1.004+(v[q_,1]+1.004)*.07; J['gambeson__lapis']=ringan((v,n_,f_),.6); BB['gambeson__lapis']='lengan'
J['topi__linen']=ringan(J['topi__linen'],.45); BB.pop('topi__linen',None)
for n_ in J:   # buang UV yang tidak dipakai
    if n_.split('__')[1] in('rantai','tali_kulit','kulit','tali'): J[n_]=tuple(J[n_][:3])
# kulit badan dipisah dari manekin supaya bisa disembunyikan setelah tertutup rantai
mv,mn,mf=[np.asarray(x) for x in MANEKIN['manekin'][:3]]; y_=mv[mf][...,1]; kb=((y_>-.80)&(y_<-.185)).all(1); mb=BOBOT_M['manekin']; print('kulit badan',kb.sum(),list(MANEKIN))
def pilah(k): i,inv=np.unique(mf[k],return_inverse=True); return (mv[i],mn[i],inv.reshape(-1,3)),mb[i]
J['tubuh'],BB['tubuh']=pilah(kb); J['manekin'],BB['manekin']=pilah(~kb); BOBOT_M['manekin']=BB['manekin']
# rok atas: satu versi lengkap untuk langkah tunik, satu versi yang diselipkan ke bawah jaket berisi
import bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
bv=lambda *L:BVHTree.FromPolygons([Vector(p_) for p_ in np.concatenate([np.asarray(m[0],float) for m in L]).tolist()],np.concatenate([np.asarray(m[2])+sum(len(q[0]) for q in L[:i]) for i,m in enumerate(L)]).tolist())
kaki=[bv(m) for m in(J['celana__rantai'],MANEKIN['braies'],MANEKIN['manekin'])]
def dorong(v,jr=.004,dari=-1.35):
    v=np.array(v,float)
    for i in np.where(v[:,1]>dari)[0]:
        c=np.array([0,v[i,1],-.025]); d=v[i]-c; r=np.linalg.norm(d); d/=r; m=r
        lim=(.182 if v[i,1]>-.70 else .215 if v[i,1]>-.80 else .238)/max(abs(d[0]),1e-6) if v[i,1]>-.96 else r+.05
        for b_ in kaki:
            q0=min(r+.05,lim); h=b_.ray_cast(Vector(c+d*q0),Vector(-d),.05+q0-r+.03) if q0>0 else (None,)
            if h[0] is not None: m=max(m,q0-h[3]+jr)
        v[i]=c+d*m
    return v
def selip(v,jr=.006):
    b_=bv(J['gambeson__lapis']); v=np.array(v,float)
    for i in np.where(v[:,1]>-1.004)[0]:
        c=np.array([0,v[i,1],-.025]); d=v[i]-c; r=np.linalg.norm(d); d/=r; lim=min(.42,(.20 if v[i,1]>-.72 else .245)/max(abs(d[0]),1e-6)); h=b_.ray_cast(Vector(c+d*lim),Vector(-d),lim); 
        if h[0] is not None: v[i]=c+d*min(r,lim-h[3]-jr)
    return v
a_,b2=g('e_rok_atas'),g('e_rok'); a_=(dorong(a_[0]),)+a_[1:]; b2=(dorong(b2[0]),)+b2[1:]
SIAP=lambda:J.update({'tunikatas__samit':a_,'tunik__samit':satu((selip(b2[0]),)+b2[1:],(selip(a_[0])*[.996,1,.996],)+a_[1:])})
ht={'kabuto_kipas':(1,[0,.13,0],0,1),'kabuto_singa':(2,[0,.09,0],0,1),'kabuto_pita':(3,[0,0,.20],0,1),'kabuto_muka':(4,[0,-.03,.15],0,1),'kabuto_batok':(5,[0,.11,-.05],0,1),'kabuto_dalam':(5,[0,.0,0],0,1)}
# sarung dan sabuk sudah di letak pakainya; pedang memakai letak sarung lalu tangan kanan
# urutan: 1 celana 2 taji 3 tunik 4 gambeson 5 baju 6 mitten 7 pedang di sabuk 8 topi+tudung 9 mantel 10 helm 11 cabut 12 perisai
SIAP(); G,b=gerak_ksatria(7,11,12); b.pop('sarung',None); ekspor('richard',J,BB,ht,G,b)
import runpy; runpy.run_path('data.py')
