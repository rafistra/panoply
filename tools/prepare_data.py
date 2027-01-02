"""Menyiapkan web/public/ (model, tekstur, gambar) dan web/src/generated/ (JSON untuk kode). Jalankan lewat `npm run build:data`.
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
    abai=lambda d,n:{x for x in n if x=='comparison.json' or Path(d).name=='textures' and x.endswith('_n.png')}
    shutil.copytree('assets/site',O,ignore=abai);tulis(O/'.nojekyll','',False)

def taji():
    """Taji untuk Ksatria 1310: masuk ke resep manekin, teks bagian, dan benda celana."""
    m=baca('assets/site/data/mannequin_male.json');m['isi']=[x for x in m['isi'] if not x[0].startswith('taji')];k=[x[0] for x in m['isi']].index('ikat_lutut')+1
    m['isi'][k:k]=[['taji_emas','spurs-ksatria','taji_emas'],['taji_kulit','spurs-ksatria','taji_kulit']];Path(O/'data/mannequin_male.json').write_text(json.dumps(m,separators=(',',':')),newline='\n')
    d=baca('assets/site/data/ksatria-1310.json');d['bagian'].insert(0,{'id':'taji','nama':'Taji','teks':TAJI[0],'keyakinan':'ditafsirkan','kena':[['^taji']]});tulis(O/'data/ksatria-1310.json',d)

def inventaris():
    v=baca('assets/site/data/inventory.json')
    for a in v['alat']:
        if a['zirah']=='ksatria' and a['id']=='celana':a['jala']='^(celana_rantai|ikat_lutut|taji_)'
    L=[a for a in v['alat'] if a['zirah']!='kirasir'];i=next(n for n,a in enumerate(L) if a['zirah']=='milan')
    L[i:i]=[{**a,'zirah':'kirasir','petak':n} for n,a in enumerate(baca('assets/site/armours/kirasir/armour.json')['inventaris'])];ada={a['zirah'] for a in L}
    for z in baca('web/src/data/armours.json'):   # zirah yang bendanya hanya ditulis di armour.json
        if z not in ada and z not in('templar1170','templar1283','templar1300'):L+=[{**a,'zirah':z,'petak':n} for n,a in enumerate(baca(f'assets/site/armours/{z}/armour.json').get('inventaris',[]))]
    v['alat']=L;tulis(O/'data/inventory.json',v)
    u=baca('assets/site/data/exploded.json');u.update(URAI);u['_sumber'].update(USB);tulis(O/'data/exploded.json',u)

def bagian():
    """Bagian model yang pemakainya persis sama digabung menjadi satu berkas. -> {bagian: berkas gabungan}"""
    pemakai=collections.defaultdict(set)
    for f in urut(O.glob('armours/*/model.json'))+[O/'data/mannequin_male.json']:
        for _,b,_2 in baca(f).get('isi',[]):pemakai[b].add(f.as_posix())
    kelompok=collections.defaultdict(list)
    for b,u in pemakai.items():kelompok[tuple(sorted(u))].append(b)
    shutil.rmtree(O/'parts',ignore_errors=True);gabung={}
    for _,L in sorted(kelompok.items()):
        if len(L)==1:salin(BAGIAN/f'{L[0]}.json',O/'parts'/f'{L[0]}.json');continue
        nama='g-'+sorted(L)[0];tulis(O/'parts'/f'{nama}.json','{'+','.join(json.dumps(x)+':'+(BAGIAN/f'{x}.json').read_text(encoding='utf-8') for x in L)+'}',False)
        for x in L:gabung[x]=nama
    salin(BAGIAN/'skeleton.json',O/'parts/skeleton.json');return gabung

def pose():
    """Menyalin pose dari assets/book. -> nama pose kosong, yang tidak perlu berkas"""
    kosong=lambda f:f.stat().st_size<60 and '"jala": {}' in f.read_text(encoding='utf-8')
    polos={'kirasir','kirasir_mounted','mamluk','masamune','milan','mongol','norman','panah','richard','samurai','teutonik'}|{f.stem.removeprefix('pose_') for f in [*BUKU.glob('pose_*.json'),*O.glob('poses/*.json')] if kosong(f)}
    for f in polos:(O/'poses'/f'{f}.json').unlink(missing_ok=True)
    for f in urut(BUKU.glob('pose_*.json')):
        if f.name.startswith(('pose_mamluk','pose_mongol','pose_panah','pose_norman','pose_richard','pose_masamune','pose_teutonik','pose_kirasir_mounted_')):
            if f.stat().st_size>60:salin(f,O/'poses'/f.name[5:])
            else:(O/'poses'/f.name[5:]).unlink(missing_ok=True)
    return sorted(polos)

def ringkasan():
    """Isi armour.json yang dibutuhkan sebelum zirahnya dibuka, menurut urutan di web/src/data/armours.json"""
    kunci='id nama tahun tempat peta lambang urut ikut tunda datang sembunyi dekat atas_dekat ruang lambat bahan sub rambut'.split();L=[]
    for id_ in baca('web/src/data/armours.json'):
        z=baca(f'assets/site/armours/{id_}/armour.json')
        if z['id']!=id_:raise SystemExit(f"assets/site/armours/{id_}/armour.json memuat id {z['id']}, seharusnya {id_}")
        L.append({**{k:z[k] for k in kunci if k in z},'bongkar':bool(z.get('bongkar'))})
    return L

def berkas():
    for d in('helmets_teutonik','helmets_kirasir'):
        for f in(BUKU/d).iterdir():salin(f,O/'helmets'/f.name)
    for f in Path('assets/assembly').iterdir():salin(f,O/'assembly'/f.name)
    for f in 'base clips templar sersan hospitaller1250 hospitaller teutonik'.split():salin(f'assets/motion/{f}.json',O/'motion'/f'{f}.json')
    for f in BUKU.glob('*.webp'):
        if f.name.startswith('atlas_'):salin(f,O/'images'/f.name[6:])
        if f.name.startswith(('reference_','site_')):salin(f,O/('references' if f.name[0]=='r' else 'images')/f.name.split('_',1)[1])

def gambar():
    zirah='templar1170 templar1300 samurai majapahit mamluk mongol panah norman richard masamune milan kirasir hospitaller hospitaller1250 teutonik ksatria'.split()
    tetap=['map_world']+['background_'+x for x in 'europe battle japan japan_battle majapahit majapahit_battle mamluk mamluk_battle mongol mongol_battle china india nias ottoman joseon mexica mesopotamia anatolia egypt palmyra persia coast angkor hills pagoda steppe forest mountains sahara savanna nile rainforest highlands greece aegean'.split()]
    nama={x+s for x in tetap for s in('','_mobile')}|set('paper map_mexico map_europe_wide map_europe_mobile map_africa_wide map_africa_mobile templar_closed_helm templar_steel_cap pose_shoulder pose_head pose_chest pose_cut'.split())
    nama|={f.stem for f in Path('assets/images').glob('*.webp') if f.stem.startswith(('head_','figure_','helmet_')) or f.stem.startswith('pose_') and f.stem.split('_')[1] in zirah}
    for f in nama:salin(f'assets/images/{f}.webp',O/'pages'/f'{f}.webp')
    for d,w,g in [('grenze',400,'normal'),('grenze',500,'normal'),('grenze',600,'normal'),('grenze',400,'italic'),('grenze-gotisch',500,'normal'),('grenze-gotisch',600,'normal')]:
        for s in('latin-ext','latin'):salin(f'assets/fonts/{d}/{d}-{s}-{w}-{g}.woff2',O/'fonts'/f'{d}-{s}-{w}-{g}.woff2')
    for f in Path('assets/site/textures').glob('*_n.png'):Image.open(f).convert('RGB').save(O/'textures'/f'{f.stem}.webp',quality=96,method=6)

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
    subprocess.run([sys.executable,'tools/compress/glb_images.py',str(O/'data/helmet_brass_cross.json')],check=True);subprocess.run(['node','tools/compress/compress.mjs',str(O)],check=True)
    # tanpa cap, data dianggap belum lengkap. tools/build.mjs menulisnya lagi setelah semuanya selesai
    (WEB/'.stamp').unlink(missing_ok=True);tukar(O,WEB/'public');tukar(HASIL,WEB/'src/generated')
    shutil.rmtree(BARU);print('selesai: web/public/ dan web/src/generated/')

if __name__=='__main__':main()
