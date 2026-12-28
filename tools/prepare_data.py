"""Menyiapkan web/public/ (model, tekstur, gambar) dan web/src/generated/ (JSON untuk kode). Jalankan lewat `npm run bangun:data`.
Keduanya ditulis ke folder sementara dulu, dan baru ditukar setelah semua langkah berhasil."""
import collections,json,os,shutil,subprocess,sys,time
from pathlib import Path
from PIL import Image

AKAR=Path(__file__).resolve().parent.parent;os.chdir(AKAR);os.environ['PYTHONUTF8']='1';sys.path.insert(0,str(AKAR/'translations'))
from cuirassier_text import URAI,USB
from dictionary import TAJI,susun_kamus

WEB=Path('web');BARU=WEB/'.new';O=BARU/'public';HASIL=BARU/'generated';BAGIAN=Path('assets/parts');BUKU=Path('assets/book')
baca=lambda f:json.loads(Path(f).read_text(encoding='utf-8'))
def tulis(f,x,rapat=True):
    Path(f).parent.mkdir(parents=True,exist_ok=True);Path(f).write_text(json.dumps(x,ensure_ascii=False,separators=(',',':')) if rapat else x,encoding='utf-8',newline='\n')
def salin(dari,ke):
    Path(ke).parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(dari,ke)
# urutan berkas selalu menurut alamat bergaya '/', supaya Windows dan Linux menghasilkan isi yang sama
urut=lambda L:sorted(L,key=lambda f:Path(f).as_posix())

def dasar():
    abai=lambda d,n:{x for x in n if x=='banding.json' or Path(d).name=='tekstur' and x.endswith('_n.png')}
    shutil.copytree('assets/site',O,ignore=abai);tulis(O/'.nojekyll','',False)

def taji():
    """Taji untuk Ksatria 1310: masuk ke resep manekin, teks bagian, dan benda celana."""
    m=baca('assets/site/data/manekin_laki.json');m['isi']=[x for x in m['isi'] if not x[0].startswith('taji')];k=[x[0] for x in m['isi']].index('ikat_lutut')+1
    m['isi'][k:k]=[['taji_emas','taji-ksatria','taji_emas'],['taji_kulit','taji-ksatria','taji_kulit']];Path(O/'data/manekin_laki.json').write_text(json.dumps(m,separators=(',',':')),newline='\n')
    d=baca('assets/site/data/ksatria-1310.json');d['bagian'].insert(0,{'id':'taji','nama':'Taji','teks':TAJI[0],'keyakinan':'ditafsirkan','kena':[['^taji']]});tulis(O/'data/ksatria-1310.json',d)

def inventaris():
    v=baca('assets/site/data/inventaris.json')
    for a in v['alat']:
        if a['zirah']=='ksatria' and a['id']=='celana':a['jala']='^(celana_rantai|ikat_lutut|taji_)'
    L=[a for a in v['alat'] if a['zirah']!='kirasir'];i=next(n for n,a in enumerate(L) if a['zirah']=='milan')
    L[i:i]=[{**a,'zirah':'kirasir','petak':n} for n,a in enumerate(baca('assets/site/paket/kirasir/zirah.json')['inventaris'])];v['alat']=L;tulis(O/'data/inventaris.json',v)
    u=baca('assets/site/data/urai.json');u.update(URAI);u['_sumber'].update(USB);tulis(O/'data/urai.json',u)

def bagian():
    """Bagian model yang pemakainya persis sama digabung menjadi satu berkas. -> {bagian: berkas gabungan}"""
    pemakai=collections.defaultdict(set)
    for f in urut(O.glob('paket/*/model.json'))+[O/'data/manekin_laki.json']:
        for _,b,_2 in baca(f).get('isi',[]):pemakai[b].add(f.as_posix())
    kelompok=collections.defaultdict(list)
    for b,u in pemakai.items():kelompok[tuple(sorted(u))].append(b)
    shutil.rmtree(O/'bagian',ignore_errors=True);gabung={}
    for _,L in sorted(kelompok.items()):
        if len(L)==1:salin(BAGIAN/f'{L[0]}.json',O/'bagian'/f'{L[0]}.json');continue
        nama='g-'+sorted(L)[0];tulis(O/'bagian'/f'{nama}.json','{'+','.join(json.dumps(x)+':'+(BAGIAN/f'{x}.json').read_text(encoding='utf-8') for x in L)+'}',False)
        for x in L:gabung[x]=nama
    salin(BAGIAN/'rangka.json',O/'bagian/rangka.json');return gabung

def pose():
    """Menyalin pose dari assets/book. -> nama pose kosong, yang tidak perlu berkas"""
    kosong=lambda f:f.stat().st_size<60 and '"jala": {}' in f.read_text(encoding='utf-8')
    polos={'kirasir','kirasir_kuda','mamluk','masamune','milan','mongol','norman','panah','richard','samurai','teutonik'}|{f.stem.removeprefix('pose_') for f in [*BUKU.glob('pose_*.json'),*O.glob('pose/*.json')] if kosong(f)}
    for f in polos:(O/'pose'/f'{f}.json').unlink(missing_ok=True)
    for f in urut(BUKU.glob('pose_*.json')):
        if f.name.startswith(('pose_mamluk','pose_mongol','pose_panah','pose_norman','pose_richard','pose_masamune','pose_teutonik','pose_kirasir_kuda_')):
            if f.stat().st_size>60:salin(f,O/'pose'/f.name[5:])
            else:(O/'pose'/f.name[5:]).unlink(missing_ok=True)
    return sorted(polos)

def ringkasan():
    """Isi zirah.json yang dibutuhkan sebelum zirahnya dibuka, menurut urutan di web/src/data/armours.json"""
    kunci='id nama tahun tempat peta lambang urut ikut tunda datang sembunyi dekat ruang lambat bahan sub'.split();L=[]
    for id_ in baca('web/src/data/armours.json'):
        z=baca(f'assets/site/paket/{id_}/zirah.json')
        if z['id']!=id_:raise SystemExit(f"assets/site/paket/{id_}/zirah.json memuat id {z['id']}, seharusnya {id_}")
        L.append({**{k:z[k] for k in kunci if k in z},'bongkar':bool(z.get('bongkar'))})
    return L

def berkas():
    for d in('helm_teu','helm_kr'):
        for f in(BUKU/d).iterdir():salin(f,O/'helm'/f.name)
    for f in Path('assets/assembly').iterdir():salin(f,O/'rakit'/f.name)
    for f in 'dasar gerak z_templar z_sersan z_hospitaller1250 z_hospitaller z_teutonik'.split():salin(f'assets/motion/{f}.json',O/'gerak'/f'{f}.json')
    for f in BUKU.glob('*.webp'):
        if f.name.startswith('atlas_'):salin(f,O/'gambar'/f.name[6:])
        if f.name.startswith('ref_'):salin(f,O/'ref'/f.name[4:])
    for x in 'fh':salin(BUKU/f'gb_{x}_kirasir.webp',O/'gambar'/f'{x}_kirasir.webp')

def gambar():
    zirah='templar1170 templar1300 samurai majapahit mamluk mongol panah norman richard masamune milan kirasir hospitaller hospitaller1250 teutonik ksatria'.split()
    tetap='bk_eropa bk_tempur peta_dunia bk_jepang bk_jepang_tempur bk_majapahit bk_majapahit_tempur bk_mamluk bk_mamluk_tempur bk_mongol bk_mongol_tempur'.split()
    nama={x+s for x in tetap for s in('','_hp')}|set('kertas peta_eropa_l peta_eropa_hp t_dua t_topi q_bahu q_kepala q_dada q_tebas'.split())
    nama|={f.stem for f in Path('assets/images').glob('*.webp') if f.stem.startswith(('h_','l_','ht_')) or f.stem.startswith('q_') and f.stem[2:].split('_')[0] in zirah}
    for f in nama:salin(f'assets/images/{f}.webp',O/'buku'/f'{f}.webp')
    for d,w,g in [('grenze',400,'normal'),('grenze',500,'normal'),('grenze',600,'normal'),('grenze',400,'italic'),('grenze-gotisch',500,'normal'),('grenze-gotisch',600,'normal')]:
        for s in('latin-ext','latin'):salin(f'assets/fonts/{d}/{d}-{s}-{w}-{g}.woff2',O/'buku'/f'{d}-{s}-{w}-{g}.woff2')
    for f in Path('assets/site/tekstur').glob('*_n.png'):Image.open(f).convert('RGB').save(O/'tekstur'/f'{f.stem}.webp',quality=96,method=6)

def pindah(a,b,sabar):
    """Windows kadang masih mengunci folder sesaat setelah isinya ditulis, jadi dicoba lagi selama `sabar` detik."""
    batas=time.monotonic()+sabar
    while True:
        try:return a.rename(b)
        except PermissionError:
            if time.monotonic()>batas:raise
            time.sleep(.25)

def tukar(baru,lama,sabar=15):
    """Memasang folder baru. Kalau ada berkas yang terkunci, folder lama tetap utuh."""
    tua=lama.with_name('.old-'+lama.name);shutil.rmtree(tua,ignore_errors=True)
    if lama.exists():pindah(lama,tua,sabar)
    try:pindah(baru,lama,sabar)
    except OSError:
        if tua.exists():pindah(tua,lama,sabar)
        raise
    shutil.rmtree(tua,ignore_errors=True)

def main():
    shutil.rmtree(BARU,ignore_errors=True);dasar();taji();inventaris();gabung=bagian();polos=pose();berkas();gambar()
    kamus,awal,belum=susun_kamus();tulis(O/'data/en.json',kamus);print('belum diterjemahkan:',len(belum),belum[:12])
    for n,x in(('merged-parts',gabung),('empty-poses',polos),('armours',ringkasan()),('initial-dictionary',awal)):tulis(HASIL/f'{n}.json',x)
    subprocess.run([sys.executable,'tools/compress/gambar_glb.py',str(O/'data/helm_salib_kuningan.json')],check=True);subprocess.run(['node','tools/compress/padat.mjs',str(O)],check=True)
    # tanpa cap, data dianggap belum lengkap. tools/build.mjs menulisnya lagi setelah semuanya selesai
    (WEB/'.stamp').unlink(missing_ok=True);tukar(O,WEB/'public');tukar(HASIL,WEB/'src/generated')
    shutil.rmtree(BARU);print('selesai: web/public/ dan web/src/generated/')

if __name__=='__main__':main()
