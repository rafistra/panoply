"""Menjalankan skrip workshop/models di Windows (juga jalan di Linux) tanpa memasang apa pun di /home/claude.
Pakai dari akar repo:  .venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/<id>/<skrip>.py [argumen]
Alamat lama /home/claude/zirah/... diarahkan ke folder .workshop/ (tidak masuk Git) yang isinya tautan ke repo, susunannya sama dengan tools/setup-workshop.sh."""
import builtins,io,os,runpy,subprocess,sys,tempfile,types
from pathlib import Path
REPO=Path(__file__).resolve().parents[2]; Z=REPO/'.workshop'/'zirah'; LAMA='/home/claude/zirah'
def taut(asal,ke):
    ke.parent.mkdir(parents=True,exist_ok=True)
    if ke.is_dir() or ke.exists(): return
    if os.name!='nt': os.symlink(asal,ke,asal.is_dir()); return
    if asal.is_dir(): subprocess.run(['cmd','/c','mklink','/J',str(ke),str(asal)],check=True,stdout=subprocess.DEVNULL)
    else: os.link(asal,ke)
def susun():
    for f in (REPO/'assets/site').iterdir():
        if f.is_dir(): taut(f,Z/'page'/f.name)
    for a,b in(('assets/parts','page/parts'),('assets/book','src/buku'),('workshop/models','bengkel'),('translations','bahasa')): taut(REPO/a,Z/b)
    sys.path[:0]=[str(REPO/'workshop/models/base'),str(REPO/'workshop/models')]
def alih(p):
    if isinstance(p,(str,os.PathLike)):
        q=os.fspath(p)
        if isinstance(q,str):
            q=q.replace('\\','/')
            if q.startswith(LAMA): return str(Z)+q[len(LAMA):]
            if q.startswith('/tmp/'): return os.path.join(tempfile.gettempdir(),q[5:])
            # berkas dasar dipanggil dengan nama saja dari folder kerja Z; tidak ditautkan supaya suntingan di repo selalu terbaca
            if '/' not in q and q.endswith('.py') and not os.path.lexists(q) and (REPO/'workshop/models/base'/q).exists(): return str(REPO/'workshop/models/base'/q)
    return p
def pasang():
    asli=builtins.open
    def buka(f,mode='r',*a,**k):
        if 'b' not in mode and len(a)<4 and any(c in mode for c in 'wax+'): k.setdefault('newline','\n')
        return asli(alih(f),mode,*a,**k)
    builtins.open=io.open=buka
    for m,n in((os,'chdir'),(os,'makedirs'),(os,'listdir'),(os.path,'exists'),(os.path,'isfile'),(os.path,'getmtime'),(os.path,'getsize')): f=getattr(m,n); setattr(m,n,lambda p,*a,f=f,**k:f(alih(p),*a,**k))
    if os.name=='nt': q=types.ModuleType('fcntl'); q.LOCK_EX=q.LOCK_NB=q.LOCK_UN=0; q.flock=lambda *a:None; sys.modules.setdefault('fcntl',q)
if __name__=='__main__':
    if not sys.flags.utf8_mode: sys.exit('jalankan dengan python -X utf8')
    susun(); pasang(); f=Path(sys.argv[1]).resolve(); sys.argv=sys.argv[1:]; sys.path.insert(0,str(f.parent)); runpy.run_path(str(f),run_name='__main__')
