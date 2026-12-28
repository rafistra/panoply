// memastikan skrip bengkel masih menemukan semua berkas di alamat lamanya, sesudah folder dipindah: node tests/workshop.mjs   (sekitar setengah menit)
// Perlu WSL di Windows. Pembandingnya susunan folder di 8f1b4b8. Sekali pakai: dihapus setelah semua folder pindah
import {spawnSync} from 'node:child_process';import {AKAR} from '../tools/serve.mjs';
const PINDAH=['bengkel/kirasir/en_kirasir.json'],UBAH=['bengkel/pustaka.py','bengkel/PANDUAN.md','bengkel/kirasir/data.py','bahasa/dictionary.py','bahasa/kumpul.py','rakit/kemas19.py','gerak/bukti.py','gerak/ringkas.mjs'];   // alamat lama yang sengaja hilang, dan berkas yang isinya sengaja berubah
let buruk=0;const cek=(apa,ok,rinci='')=>{console.log(ok?'baik ':'SALAH',apa,ok?'':rinci);if(!ok)buruk++};
const git=spawnSync('git',['ls-tree','-r','8f1b4b8','--','page','src','bahasa','bengkel','rakit','gerak','padat','aset'],{cwd:AKAR,encoding:'utf8',maxBuffer:1<<26});
const L=git.stdout.trim().split('\n').map(b=>{const [m,f]=b.split('\t');return [f,m.split(' ')[2]]}).filter(([f])=>!/^aset\/(?!bagian_asli\/|gambar\/)/.test(f));
const kode=`import json,sys,os,hashlib,subprocess,tempfile,shutil
L=json.loads(r'''${JSON.stringify(L)}''');T=tempfile.mkdtemp(prefix='panoply-');H=dict(coba={},tulis=[],hilang=[],beda=[],jumlah=0)
try:
    # tiruan pemasangan lama yang tautannya sudah putus
    os.mkdir(T+'/zirah')
    for d in('page','src','rakit','gerak','bengkel'):os.symlink('/tidak/ada/'+d,T+'/zirah/'+d)
    env={**os.environ,'LAMA':T,'TANPA_C':'1'}
    for _ in range(2):
        r=subprocess.run(['bash','tools/setup-workshop.sh'],env=env,stdin=subprocess.DEVNULL,capture_output=True,text=True)
        H['kode']=r.returncode;H['teks']=(r.stdout+r.stderr)[-800:]
        if r.returncode:break
    for f,h in L:
        q=T+'/zirah/'+f
        for a,b in(('aset/bagian_asli/','/bagian_asli/'),('aset/gambar/','/pb/u/')):
            if f.startswith(a):q=T+b+f[len(a):]
        H['jumlah']+=1
        if not os.path.isfile(q):H['hilang'].append(f);continue
        d=open(q,'rb').read()
        if hashlib.sha1(b'blob %d\\0'%len(d)+d).hexdigest()!=h:H['beda'].append(f)
    # menulis lewat alamat lama harus sampai ke assets/
    for lama,baru in(('rakit/hasil19','assembly'),('gerak/hasil/situs','motion'),('page/bagian','parts'),('page/paket','site/paket')):
        n='/uji-tautan.tmp'
        try:
            open(T+'/zirah/'+lama+n,'w').close();ok=os.path.isfile('assets/'+baru+n)
        except OSError:ok=False
        finally:
            if os.path.exists('assets/'+baru+n):os.remove('assets/'+baru+n)
        if not ok:H['tulis'].append(lama)
    # alamat '..' di skrip gerak. Skripnya dijalankan dari salinan teks yang alamat lamanya diganti, dan hasilnya ditulis ke folder sementara
    Z=T+'/zirah/';baca=lambda f:open(f,encoding='utf-8').read().replace('/home/claude/zirah/page/data/urai.json',T+'/urai.json').replace('/home/claude',T)
    def coba(nama,f):
        try:x=f();H['coba'][nama]='' if x in(None,True) else str(x)
        except Exception as e:H['coba'][nama]=repr(e)[:300]
    def urai():
        import types;B=types.ModuleType('bukti');B.__file__=os.path.realpath(Z+'gerak/bukti.py');sys.modules['bukti']=B;keluar=sys.stdout;sys.stdout=sys.stderr
        try:exec(baca(B.__file__),B.__dict__);exec(baca(Z+'gerak/urai.py'),{'__name__':'__main__'})
        finally:sys.stdout=keluar
        return os.path.getsize(T+'/urai.json')>1e5
    def ringkas():
        n=Z+'gerak/hasil/dasar0.json';open(n,'w').close();s=baca(Z+'gerak/ringkas.mjs');a=s.split("f==='dasar'?",1)[1].split(':D+f',1)[0];open(eval(a,{'D':Z+'gerak/hasil/situs/'})).close()
    coba('urai.py',urai);coba('ringkas.mjs menemukan dasar0.json',ringkas)
    # pasang ulang setelah berkas baru disalin ke repo, ada tautan basi, dan gcc gagal
    def ulang(**e):
        r=subprocess.run(['bash','tools/setup-workshop.sh'],env={**env,**e},stdin=subprocess.DEVNULL,capture_output=True,text=True);return r.returncode==0 or f'kode {r.returncode}: '+(r.stdout+r.stderr)[-300:]
    k=Z+'rakit/petak.py'
    def kembar():
        os.remove(k);shutil.copyfile('workshop/assembly/petak.py',k) if os.path.exists('workshop/assembly') else None;x=ulang();return x if x is not True else os.path.islink(k)
    def basi():os.symlink('/tidak/ada',Z+'rakit/basi.webp');x=ulang();return x if x is not True else not os.path.lexists(Z+'rakit/basi.webp')
    def beda():
        os.remove(k);open(k,'w').write('belum disalin');x=ulang();return x is not True and open(k).read()=='belum disalin'
    def gcc():
        os.remove(k);os.mkdir(T+'/bin');open(T+'/bin/gcc','w').write('#!/bin/sh\\nexit 1\\n');os.chmod(T+'/bin/gcc',0o755);return ulang(TANPA_C='',PATH=T+'/bin:'+os.environ['PATH'])
    coba('berkas yang sudah disalin ke repo diganti tautan',kembar);coba('tautan basi dibersihkan',basi);coba('berkas yang belum disalin tidak dihapus',beda);coba('gcc gagal tidak membatalkan tautan',gcc)
finally:shutil.rmtree(T)
print(json.dumps(H))`;
const [c,...a]=process.platform==='win32'?['wsl.exe','--','python3','-I','-']:['python3','-I','-'];
const r=spawnSync(c,a,{cwd:AKAR,input:kode,encoding:'utf8',maxBuffer:1<<26});let H;try{H=JSON.parse(r.stdout)}catch{console.error('Python di WSL gagal:',r.error??'',r.stdout,r.stderr);process.exit(2)}
const ringkas=x=>`${x.length}: ${x.slice(0,6).join(', ')}`,lain=(x,boleh)=>x.filter(f=>!boleh.includes(f));
cek('skrip tautan bisa dijalankan dua kali',H.kode===0,H.teks);cek('berkas yang diperiksa',H.jumlah===1165,H.jumlah);
cek('alamat lama masih ada',!lain(H.hilang,PINDAH).length,ringkas(lain(H.hilang,PINDAH)));for(const [n,x] of Object.entries(H.coba))cek(n,!x,x);cek('tulisan lewat alamat lama sampai ke assets/',H.tulis.length===0,H.tulis);cek('isinya sama',!lain(H.beda,UBAH).length,ringkas(lain(H.beda,UBAH)));
console.log(buruk?buruk+' masalah':'semua baik');process.exit(buruk?1:0);
