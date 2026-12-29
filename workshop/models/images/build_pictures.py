import sys,re,os,subprocess
import laptop
try:import mobile as hp
except ModuleNotFoundError:pass
import sample as contoh,figures as tokoh,cultures2 as budaya2
from toolkit import LAYAR,PAKAI,R
IDF=R+'id.txt';ID=dict(l.split() for l in open(IDF).read().strip().split('\n')) if os.path.exists(IDF) else {}
F='family=Grenze+Gotisch:wght@400;500;600&family=Grenze:ital,wght@0,400;0,500;0,600;1,400'
css=''.join(f'@import url(f/node_modules/@fontsource/{q}.css);' for q in ['grenze/400','grenze/500','grenze/600','grenze/400-italic','grenze-gotisch/400','grenze-gotisch/500','grenze-gotisch/600'])
ST='body{margin:0}\na{color:#2b2018;text-decoration:none}a:hover{color:#8f2718}\n.kertas{background-image:url(@@paper);background-size:1280px 800px}'
pakai=set()
for n,(ju,w,h,isi) in LAYAR.items():
    pakai|=set(re.findall(r'@@(\w+)',isi));s=lambda t:re.sub(r'@@(\w+)',lambda m:'/_blob/'+ID.get(m[1],m[1]),t)
    open(R+f'k/project/{n}.dc.html','w').write(f'<!doctype html>\n<html lang="id">\n<head>\n<meta charset="utf-8">\n<title>{ju}</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{F}&display=swap">\n<style>\n{s(ST)}\n</style>\n</helmet>\n{s(isi)}\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{{"$preview":{{"width":{w},"height":{h}}}}}\'>\nclass Component extends DCLogic {{\nrenderVals() {{ return {{}}; }}\n}}\n</script>\n</body>\n</html>\n')
    l=lambda t:re.sub(r'@@(\w+)',r'u/\1.webp',t);open(R+f'pv_{n}.html','w').write(f'<meta charset=utf-8><style>{css}{l(ST)}</style>{l(isi)}')
pakai|={'kertas'};open(R+'pakai.txt','w').write('\n'.join(sorted(pakai)))
K=[a for a in sys.argv[1:]] or list(LAYAR)
from concurrent.futures import ThreadPoolExecutor
def foto(n):
    _,w,h,_=LAYAR[n];subprocess.run(['google-chrome','--headless','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files','--virtual-time-budget=4000',f'--user-data-dir=/tmp/cr_{n}',f'--screenshot=/tmp/pb_{n}.png',f'--window-size={max(w,500)},{h}',f'file://{R}pv_{n}.html'],capture_output=True)
if K!=['-']:
    with ThreadPoolExecutor(2) as e:list(e.map(foto,[k for k in K if k in LAYAR]))
print(len(LAYAR),'layar',len(pakai),'gambar')
