from PIL import Image;import json,os,shutil
G='/home/claude/rd/g/';Z='/home/claude/zirah/page/images/';U='/home/claude/pb/u/'
def simpan(a,n,h=None,w=None,q=84):
    a=a.crop(a.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox())
    k=min((h/a.height if h else 9),(w/a.width if w else 9),1);a=a.resize((max(1,round(a.width*k)),max(1,round(a.height*k))),Image.LANCZOS);a.save(U+n+'.webp',quality=q,method=6);S[n]=a.size
S={}
# nama foto mentah di rd/g -> nama gambar di assets/images; l_ dan h_ menjadi figure_ dan head_
NAMA={'t_l8':'templar_step8','t_penuh':'templar_full','t_dua':'templar_closed_helm','t_topi':'templar_steel_cap','q_bahu':'pose_shoulder','q_kepala':'pose_head','q_dada':'pose_chest','q_tebas':'pose_cut','q_kai':'pose_kai','k_badan':'horse_body','k_serbu':'horse_charge','k_kain':'horse_cloth','b_helm':'helm_exploded','b_utuh':'helm_whole','i_perisai_t':'item_shield_templar','i_perisai_t_b':'item_shield_templar_back'}
nama_baru=lambda n:NAMA.get(n) or n.replace('l_','figure_',1).replace('h_','head_',1)
for n,h,w in [('t_l8',1130,0),('t_penuh',1200,0),('t_dua',560,0),('t_topi',560,0),('q_bahu',900,0),('q_kepala',900,0),('q_dada',900,0),('q_tebas',900,0),('q_kai',1100,0),('k_badan',900,0),('k_serbu',900,0),('k_kain',900,0),('b_helm',1200,0),('b_utuh',700,0),('i_perisai_t',860,0),('i_perisai_t_b',860,0),('l_templar1283',1100,0)]+[('l_'+k,1000,0) for k in 'norman templar1170 richard templar sersan turkopol teutonik hospitaller hospitaller1250 ksatria panah milan mamluk mongol majapahit samurai masamune'.split()]+[('h_'+k,300,0) for k in 'templar teutonik panah hospitaller mamluk mongol samurai majapahit'.split()]:
    a=Image.open(G+n+'.png').convert('RGBA');simpan(a,nama_baru(n),h or None,w or None)
A={(a['zirah'],a['id']):a for a in json.load(open('/home/claude/zirah/page/data/inventory.json'))['alat']}
def petak(z,p,n):
    im=Image.open(Z+z+'.webp').convert('RGBA');simpan(im.crop((p%5*300,p//5*300,p%5*300+300,p//5*300+300)),n)
for z,p in [('norman',10),('templar1170',8),('richard',9),('templar1283',5),('templar1300',10),('turkopol',8),('hospitaller1250',8),('ksatria',10),('milan',12),('masamune',10)]:petak(z,p,'head_'+z)
petak('templar',4,'head_sersan')
for z,p,n in [('ksatria',1,'gambeson'),('ksatria',6,'mail_shirt'),('ksatria',7,'mittens'),('ksatria',8,'coif'),('ksatria',9,'steel_cap'),('ksatria',2,'cloth_cap'),('ksatria',5,'chausses'),('ksatria',12,'sword'),('ksatria',14,'shield_ksatria'),('samurai',7,'sode'),('samurai',6,'do'),('samurai',10,'tachi'),('samurai',12,'yumi'),('mamluk',6,'jawshan'),('mamluk',11,'bow_mamluk'),('mamluk',14,'turs'),('mamluk',9,'saif'),('majapahit',7,'keris'),('majapahit',3,'armour_majapahit'),('majapahit',8,'shield_majapahit'),('norman',12,'shield_norman'),('panah',9,'buckler'),('panah',11,'crossbow'),('hospitaller',10,'shield_hospitaller'),('templar1170',10,'shield_templar1170'),('templar1300',12,'shield_templar1300'),('templar1300',11,'mace'),('templar1170',9,'spear'),('templar1300',1,'greaves'),('templar1300',6,'coat_of_plates'),('milan',13,'axe'),('milan',8,'breastplate_milan'),('mongol',7,'bow_mongol'),('masamune',11,'katana'),('masamune',9,'menpo'),('templar',3,'surcoat'),('templar',11,'poleyns'),('templar1170',6,'surcoat_templar1170'),('templar',0,'surcoat_sersan')]:petak(z,p,'item_'+n)
for f in os.listdir('/home/claude/rd/u'):
    if f.startswith(('background_','map_world','map_europe_','worn','paper')):shutil.copy('/home/claude/rd/u/'+f,U)
S.update({f[:-5]:Image.open(U+f).size for f in os.listdir(U)})
json.dump(S,open('/home/claude/pb/ukuran.json','w'));print(len(S),sum(os.path.getsize(U+f) for f in os.listdir(U))//1024,'KB')
