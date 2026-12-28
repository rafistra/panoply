"""gambar JPEG di dalam GLB ditulis ulang sebagai WebP dengan ukuran sisi yang sama"""
import json,base64,struct,io,sys
from PIL import Image
f=sys.argv[1]; d=json.load(open(f)); b=base64.b64decode(d['glb']); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); B=b[28+n:]; ib={x['bufferView'] for x in g['images']}; o=bytearray()
for i,w in enumerate(g['bufferViews']):
    s=B[w.get('byteOffset',0):][:w['byteLength']]
    if i in ib: q=io.BytesIO(); Image.open(io.BytesIO(s)).convert('RGB').save(q,'WEBP',quality=88,method=6); print(len(s)//1000,'->',len(q.getvalue())//1000); s=q.getvalue()
    while len(o)%4: o+=b'\0'
    w['byteOffset']=len(o); w['byteLength']=len(s); o+=s
for x in g['images']: x['mimeType']='image/webp'
while len(o)%4: o+=b'\0'
g['buffers'][0]['byteLength']=len(o); js=json.dumps(g,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); u=struct.pack('<III',0x46546C67,2,28+len(js)+len(o))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(o),0x4E4942)+bytes(o)
d['glb']=base64.b64encode(u).decode(); json.dump(d,open(f,'w',newline='\n'),separators=(',',':'))
