# bagian kaku Hospitaller ±1250: sabuk, helm beratap datar, perisai merah bersalib putih -> kaku.npy
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from shared import *
D_='/home/claude/zirah/bengkel/hospitaller1250/'; P_='/home/claude/zirah/page/armours/hospitaller1250/'; os.makedirs(P_,exist_ok=True)
dj=dict(np.load(D_+'jubah.npz')); M=lama()[0]
with antre(): Dr=Benda([M[n] for n in('baju_rantai','tudung_rantai')],.004,(-.36,-1.0,-.30),(.36,-.02,.30)); DA=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F'])]+[M[n] for n in('baju_rantai','tudung_rantai','celana_rantai')],.005,(-.50,-1.62,-.44),(.50,.05,.40))
DA.d=np.abs(DA.d); dj=ratakan(rapikan_tepi(dj,LEHER,Dr),GARIS,Dr,gap=.0045); dj=dorong_rantai(dj,np.load(D_+'gerak.npy',allow_pickle=True)[0],tuple(t-1 for t in (10.09,10.15,10.21,10.28,10.4,10.52,10.76,11,11.4,12))); np.savez(D_+'jubah2.npz',**dj); J=kain_jala(dj,'jubah',D=DA)
with antre(): D=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F']),potong(M['baju_rantai'],lama()[1]['baju_rantai'][:,0][M['baju_rantai'][2]].mean(1)>.5),M['tudung_rantai'],M['sabuk_pedang']],.004,(-.30,-1.0,-.30),(.30,-.05,.30))
k=Kaku(); sabuk_pinggang(k,D,'jubah','sabuk',ujung=.18); J.update({n:m[:3] for n,m in k.hasil().items() if n not in J})
GL='/home/claude/zirah/bengkel/teutonik/helmet/out3/helmet_f7_steel_cross.glb'; hj,ht=helm(GL,.1673,miring=6.5); J.update(hj); atlas(GL,P_)
w=.038; perisai_tekstur(P_+'shield.jpg',(.46,.075,.055),[[(-w,.3),(w,.3),(w,-.6),(-w,-.6)],[(-.4,.075+w),(.4,.075+w),(.4,.075-w),(-.4,.075-w)]],(.86,.83,.75),rng=np.random.default_rng(41))
np.save(D_+'kaku.npy',np.array([J,ht],dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in J.items() if 'kabuto' not in n},sum(len(m[2]) for m in J.values()))
