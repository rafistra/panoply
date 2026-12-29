from PIL import Image;import json,os,shutil
G='/home/claude/rd/g/';Z='/home/claude/zirah/page/gambar/';U='/home/claude/pb/u/'
def simpan(a,n,h=None,w=None,q=84):
    a=a.crop(a.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox())
    k=min((h/a.height if h else 9),(w/a.width if w else 9),1);a=a.resize((max(1,round(a.width*k)),max(1,round(a.height*k))),Image.LANCZOS);a.save(U+n+'.webp',quality=q,method=6);S[n]=a.size
S={}
for n,h,w in [('t_l8',1130,0),('t_penuh',1200,0),('t_dua',560,0),('t_topi',560,0),('q_bahu',900,0),('q_kepala',900,0),('q_dada',900,0),('q_tebas',900,0),('q_kai',1100,0),('k_badan',900,0),('k_serbu',900,0),('k_kain',900,0),('b_helm',1200,0),('b_utuh',700,0),('i_perisai_t',860,0),('i_perisai_t_b',860,0),('l_templar1283',1100,0)]+[('l_'+k,1000,0) for k in 'norman templar1170 richard templar sersan turkopol teutonik hospitaller hospitaller1250 ksatria panah milan mamluk mongol majapahit samurai masamune'.split()]+[('h_'+k,300,0) for k in 'templar teutonik panah hospitaller mamluk mongol samurai majapahit'.split()]:
    a=Image.open(G+n+'.png').convert('RGBA');simpan(a,n,h or None,w or None)
A={(a['zirah'],a['id']):a for a in json.load(open('/home/claude/zirah/page/data/inventaris.json'))['alat']}
def petak(z,p,n):
    im=Image.open(Z+z+'.webp').convert('RGBA');simpan(im.crop((p%5*300,p//5*300,p%5*300+300,p//5*300+300)),n)
for z,p in [('norman',10),('templar1170',8),('richard',9),('templar1283',5),('templar1300',10),('turkopol',8),('hospitaller1250',8),('ksatria',10),('milan',12),('masamune',10)]:petak(z,p,'h_'+z)
petak('templar',4,'h_sersan')
for z,p,n in [('ksatria',1,'gambeson'),('ksatria',6,'bajurantai'),('ksatria',7,'mitten'),('ksatria',8,'tudung'),('ksatria',9,'topibaja'),('ksatria',2,'topikain'),('ksatria',5,'celana'),('ksatria',12,'pedang'),('ksatria',14,'perisai_k'),('samurai',7,'sode'),('samurai',6,'do'),('samurai',10,'tachi'),('samurai',12,'yumi'),('mamluk',6,'jawshan'),('mamluk',11,'busurm'),('mamluk',14,'turs'),('mamluk',9,'saif'),('majapahit',7,'keris'),('majapahit',3,'zirahm'),('majapahit',8,'perisaim'),('norman',12,'perisain'),('panah',9,'buckler'),('panah',11,'silang'),('hospitaller',10,'perisaih'),('templar1170',10,'perisaip'),('templar1300',12,'perisaib'),('templar1300',11,'gada'),('templar1170',9,'tombak'),('templar1300',1,'kering'),('templar1300',6,'rompi'),('milan',13,'kapak'),('milan',8,'dadamilan'),('mongol',7,'busurmo'),('masamune',11,'katana'),('masamune',9,'menpo'),('templar',3,'bajuluar'),('templar',11,'lutut'),('templar1170',6,'jubah1170'),('templar',0,'jubahs')]:petak(z,p,'i_'+n)
for f in os.listdir('/home/claude/rd/u'):
    if f.startswith(('bk_','peta_dunia','peta_eropa_','lusuh','kertas')):shutil.copy('/home/claude/rd/u/'+f,U)
S.update({f[:-5]:Image.open(U+f).size for f in os.listdir(U)})
json.dump(S,open('/home/claude/pb/ukuran.json','w'));print(len(S),sum(os.path.getsize(U+f) for f in os.listdir(U))//1024,'KB')
