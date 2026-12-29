"""benda badan, lengan, kaki dari zirah Eropa. kunci: (lapis, keras, [(zirah, lap, pola jala)], id inventaris)"""
from dasar import *
I_={}
def b(k,n,L,a,keras=0): I_[k]=dict(lapis=n,keras=keras,L=[(l.split('.')+['.'])[:3] if isinstance(l,str) else l for l in L],a=a)
b('norman.kemeja',10,['norman.kemeja'],'norman_kemeja'); b('norman.tunik',12,['norman.tunik','norman.tunikatas'],'norman_tunik'); b('turkopol.tunik',12,['turkopol.tunik','turkopol.tunikatas'],'turkopol_tunik'); b('panah.kemeja',10,['panah.kemeja'],'panah_kemeja'); b('kirasir.kemeja',10,['kirasir.kemeja'],'kirasir_kemeja')
b('norman.empuk',20,['norman.empuk'],'norman_empuk'); b('ksatria.gambeson',20,['ksatria.gambeson'],'gambeson'); b('richard.gambeson',20,['richard.gambeson'],'richard_gambeson'); b('panah.aketon',20,['panah.aketon','panah.aketonatas'],'panah_aketon'); b('milan.doblet',20,['milan.doblet'],'milan_doblet'); b('kirasir.jaket',20,['kirasir.jaket'],'kirasir_jaket')
b('norman.baju',30,['norman.baju','norman.bajuatas'],'norman_rantai'); b('turkopol.baju',30,['turkopol.baju'],'turkopol_rantai'); b('ksatria.baju',30,['ksatria.baju_rantai'],'baju'); b('milan.rok',30,['milan.rok','milan.kerah'],'milan_rok')
b('templar1300.rompi',40,['templar1300.rompi','templar1300.rompiatas'],'templar1300_rompi',1); b('milan.dada',40,['milan.dada'],'milan_dada',1); b('kirasir.dada',40,['kirasir.punggung','kirasir.dada','kirasir.gorget'],'kirasir_dada',1)
b('templar1170.jubah',50,['templar1170.jubah','templar1170.jubahlengan','templar1170.jubahisi'],'templar1170_jubah'); b('richard.tunik',50,['richard.tunik','richard.tunikatas'],'richard_tunik'); b('ksatria.jubah',50,['ksatria.jubah','ksatria.sabuk'],'jubah')
for z in 'hospitaller1250 hospitaller templar1300 teutonik'.split(): b(z+'.jubah',50,[z+'.jubah'],z+'_jubah')
b('templar1283.jubah',50,['templar1283.jubah'],'templar1283_jubah')
b('richard.mantel',60,['richard.mantel'],'richard_mantel'); b('teutonik.mantel',60,['teutonik.mantel'],'teutonik_mantel'); b('templar1283.mantel',60,['templar1283.mantel'],'templar1283_mantel')
b('ksatria.lengan',54,['ksatria.sarung_tangan','ksatria.telapak'],'mitten'); b('hospitaller.lengan',54,['hospitaller.mitten'],'hospitaller_mitten'); b('milan.lengan',55,['milan.lengan','milan.bahu','milan.gauntlet'],'milan_lengan',1); b('kirasir.lengan',55,['kirasir.lengan','kirasir.bahu','kirasir.gauntlet'],'kirasir_lengan',1)
b('norman.kaki',5,['norman.hose','norman.sepatu','norman.winingas','norman.braies'],'norman_hose'); b('turkopol.kaki',5,['turkopol.celana','turkopol.bot','turkopol.braies'],'turkopol_bot'); b('panah.kaki',5,['panah.hose','panah.sepatu','panah.talihose','panah.braies'],'panah_hose'); b('templar1283.kaki',5,['templar1283.hose','templar1283.sepatu','norman.braies'],'templar1283_hose')
b('ksatria.kaki',5,['ksatria.celana_rantai','ksatria.ikat_lutut','ksatria.taji_emas','ksatria.taji_kulit','ksatria.braies'],'celana'); b('hospitaller.kaki',5,['hospitaller.celana','hospitaller.braies','hospitaller.lutut'],'hospitaller_celana'); b('teutonik.kaki',5,['teutonik.celana','teutonik.braies'],'teutonik_celana'); b('richard.kaki',5,['richard.celana','richard.taji','richard.braies'],'richard_celana'); b('templar1300.kaki',5,['templar1300.celana','templar1300.lutut','templar1300.kering','templar1300.braies'],'templar1300_kaki')
b('ksatria.kakit',5,['ksatria.celana_rantai','ksatria.ikat_lutut','templar1300.lutut','ksatria.braies'],'lutut_t')
b('milan.kaki',5,['milan.hose','milan.sepatu','milan.sabaton','milan.greave','milan.cuisse','milan.poleyn'],'milan_cuisse'); b('kirasir.kaki',5,['kirasir.stoking','kirasir.celana','kirasir.bot','kirasir.taji'],'kirasir_bot'); b('kirasir.paha',42,['kirasir.paha'],'kirasir_paha',1)
KEPALA=dict(ksatria='tudung_rantai',hospitaller='tudung',hospitaller1250='tudung',norman='tudung ventail',panah='tudung',richard='tudung',templar1170='tudung',templar1300='tudung tudungb',teutonik='tudung')
def ambilL(L):
    O=[]
    for z,l,p in L:
        q=[m for m in baca(z)['L'] if m['lap']==l]; assert q,(z,l); O+=[(z,m) for m in q]
    return O
if __name__=='__main__':
    for k,v in I_.items():
        n=t=0
        for z,m in ambilL(v['L']):
            M=np.array(m['mw']).reshape(4,4).T; e=0 if m['kulit'] else np.abs(m['A']['position']@M[:3,:3].T+M[:3,3]-m['W']).max(); s=np.abs(M-np.eye(4)).max(); n+=len(m['W']); t+=len(m['I'])
            if s>1e-4 or e>1e-4: print('  mw',z,m['lap'],m['nama'],round(float(s),4),round(float(e),5))
        print(k,n,t)
