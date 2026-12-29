import re,os,sys,subprocess,json
R='/home/claude/rd/';ID=dict(l.split() for l in open(R+'id.txt').read().strip().split('\n'))
F={'A':'family=Marcellus&family=Figtree:wght@400;500;600','B':'family=Grenze+Gotisch:wght@400;500;600&family=Grenze:ital,wght@0,400;0,500;0,600;1,400','C':'family=Familjen+Grotesk:wght@400;500;600;700&family=Shantell+Sans:wght@400;500'}
A={'A':'a{color:#efe6d4;text-decoration:none}a:hover{color:#ffffff}','B':'a{color:#2b2018;text-decoration:none}a:hover{color:#8f2718}','C':'a{color:#1c2a35;text-decoration:none}a:hover{color:#b52c18}'}
S={};K_='\n.kertas{background-image:url(/_blob/'+ID.get('kertas','kertas')+');background-size:1280px 800px}'
for f in sorted(os.listdir(R+'b')):
    n=f[:-5];g=n[0];s=open(R+'b/'+f).read();ju,wh,isi=s.split('\n',2);w,h=wh.split('x')
    isi=re.sub(r'@@(\w+)',lambda m:'/_blob/'+ID[m[1]],isi)
    o=f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{ju}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{F[g]}&display=swap">
<style>
body{{margin:0}}
{A[g]}{K_ if g=='B' else ''}
</style>
</helmet>
{isi.strip()}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    open(R+f'k/project/{n}.dc.html','w').write(o);S[n]=(int(w),int(h))
# pratinjau lokal
S['Main']=(1280,800);K=sys.argv[1:] or list(S);css=''.join(f'@import url(f/node_modules/@fontsource/{p}.css);' for p in ['marcellus/400','figtree/400','figtree/500','figtree/600','grenze/400','grenze/500','grenze/600','grenze/400-italic','grenze-gotisch/400','grenze-gotisch/500','grenze-gotisch/600','familjen-grotesk/400','familjen-grotesk/500','familjen-grotesk/600','familjen-grotesk/700','shantell-sans/400','shantell-sans/500'])
inv={v:k for k,v in ID.items()}
for n in K:
    s=open(R+f'k/project/{n}.dc.html').read();b=s[s.index('</helmet>')+9:s.index('</x-dc>')];st=re.sub(r'/_blob/(\w+)',lambda m:'u/'+inv[m[1]]+'.webp',s[s.index('<style>')+7:s.index('</style>')]);w,h=S[n]
    b=re.sub(r'/_blob/(\w+)',lambda m:'u/'+inv[m[1]]+('.svg' if inv[m[1]].startswith('atlas') else '.webp'),b);open(R+f'pv_{n}.html','w').write(f'<meta charset=utf-8><style>{css}{st}</style>{b}')
    subprocess.run(['google-chrome','--headless','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files','--virtual-time-budget=3000',f'--screenshot=/tmp/pv_{n}.png',f'--window-size={max(w,500)},{h}',f'file://{R}pv_{n}.html'],capture_output=True)
