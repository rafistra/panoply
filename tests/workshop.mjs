// memastikan skrip bengkel masih menemukan semua berkas di alamat lamanya, sesudah folder dipindah: node tests/workshop.mjs   (sekitar setengah menit)
// Perlu WSL di Windows. Pembandingnya susunan folder di 8f1b4b8. Sekali pakai: dihapus setelah semua folder pindah
import {spawnSync} from 'node:child_process';import {AKAR} from '../tools/serve.mjs';
const PINDAH=['bengkel/kirasir/en_kirasir.json'],UBAH=['bengkel/pustaka.py','bengkel/PANDUAN.md','bengkel/kirasir/data.py','bahasa/dictionary.py','bahasa/kumpul.py','rakit/kemas19.py'];   // alamat lama yang sengaja hilang, dan berkas yang isinya sengaja berubah
let buruk=0;const cek=(apa,ok,rinci='')=>{console.log(ok?'baik ':'SALAH',apa,ok?'':rinci);if(!ok)buruk++};
const git=spawnSync('git',['ls-tree','-r','8f1b4b8','--','page','src','bahasa','bengkel','rakit','gerak','padat','aset'],{cwd:AKAR,encoding:'utf8',maxBuffer:1<<26});
const L=git.stdout.trim().split('\n').map(b=>{const [m,f]=b.split('\t');return [f,m.split(' ')[2]]}).filter(([f])=>!/^aset\/(?!bagian_asli\/|gambar\/)/.test(f));
const kode=`import json,sys,os,hashlib,subprocess,tempfile,shutil
L=json.loads(r'''${JSON.stringify(L)}''');T=tempfile.mkdtemp(prefix='panoply-');H=dict(tulis=[],hilang=[],beda=[],jumlah=0)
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
finally:shutil.rmtree(T)
print(json.dumps(H))`;
const [c,...a]=process.platform==='win32'?['wsl.exe','--','python3','-I','-']:['python3','-I','-'];
const r=spawnSync(c,a,{cwd:AKAR,input:kode,encoding:'utf8',maxBuffer:1<<26});let H;try{H=JSON.parse(r.stdout)}catch{console.error('Python di WSL gagal:',r.error??'',r.stdout,r.stderr);process.exit(2)}
const ringkas=x=>`${x.length}: ${x.slice(0,6).join(', ')}`,lain=(x,boleh)=>x.filter(f=>!boleh.includes(f));
cek('skrip tautan bisa dijalankan dua kali',H.kode===0,H.teks);cek('berkas yang diperiksa',H.jumlah===1165,H.jumlah);
cek('alamat lama masih ada',!lain(H.hilang,PINDAH).length,ringkas(lain(H.hilang,PINDAH)));cek('tulisan lewat alamat lama sampai ke assets/',H.tulis.length===0,H.tulis);cek('isinya sama',!lain(H.beda,UBAH).length,ringkas(lain(H.beda,UBAH)));
console.log(buruk?buruk+' masalah':'semua baik');process.exit(buruk?1:0);
