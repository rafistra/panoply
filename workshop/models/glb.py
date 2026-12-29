"""Penulis .glb kecil untuk satu benda, dengan peta gambar di dalamnya. Untuk melihat atau mengirim benda lepas; paket zirah tetap lewat ekspor() di modelkit.py."""
import io,json,struct
from pathlib import Path
import numpy as np
from PIL import Image
lin=lambda c:np.where(np.asarray(c,float)<=.04045,np.asarray(c,float)/12.92,((np.asarray(c,float)+.055)/1.055)**2.4)
def tulis_glb(f,H,bahan):
    """H: hasil Kaku().hasil(), nama 'bagian__bahan' -> (v,n,f,uv,warna titik).
    bahan: nama -> dict(warna=(r,g,b) sRGB 0..1, logam, kasar, peta=awalan berkas dari relief.peta, pagar=True kalau gambarnya berlubang)"""
    bb=bytearray(); bv=[]; ac=[]; me=[]; ml=[]; im=[]; mt=list(bahan)
    def tb(x,tg=None):
        while len(bb)%4: bb.append(0)
        bv.append({'buffer':0,'byteOffset':len(bb),'byteLength':len(x)}|({'target':tg} if tg else {})); bb.extend(x); return len(bv)-1
    def a(x,ct,ty,tg,**k): ac.append({'bufferView':tb(x.tobytes(),tg),'componentType':ct,'count':len(x),'type':ty}|k); return len(ac)-1
    def gambar(p,mutu): b=io.BytesIO(); Image.open(p).save(b,'WEBP',quality=mutu,method=4); im.append({'bufferView':tb(b.getvalue()),'mimeType':'image/webp'}); return {'index':len(im)-1}
    for n,b in bahan.items():
        p={'baseColorFactor':[*lin(b.get('warna',(1,1,1))).tolist(),1],'metallicFactor':b.get('logam',1.),'roughnessFactor':b.get('kasar',1.)}; m={'name':n,'pbrMetallicRoughness':p}
        if 'peta' in b: q=str(b['peta']); p['baseColorTexture']=gambar(q+'_c.png',86); m['normalTexture']=gambar(q+'_n.png',90); o=gambar(q+'_r.png',82); p['metallicRoughnessTexture']=o; m['occlusionTexture']=o|{'strength':.8}
        if b.get('pagar'): m|={'alphaMode':'MASK','alphaCutoff':.5}
        ml.append(m)
    for n,(v,nr,F,uv,c) in H.items():
        nb=n.split('__')[1]; v=v.astype('<f4'); q={'POSITION':a(v,5126,'VEC3',34962,min=v.min(0).tolist(),max=v.max(0).tolist()),'NORMAL':a(nr.astype('<f4'),5126,'VEC3',34962)}
        if 'peta' in bahan[nb]: q['TEXCOORD_0']=a(uv.astype('<f4'),5126,'VEC2',34962)
        if not np.allclose(c,1): q['COLOR_0']=a(lin(c).astype('<f4'),5126,'VEC3',34962)
        F=F.reshape(-1,1); i=a(F.astype('<u2'),5123,'SCALAR',34963) if len(v)<65536 else a(F.astype('<u4'),5125,'SCALAR',34963); me.append({'name':n,'primitives':[{'attributes':q,'indices':i,'material':mt.index(nb)}]})
    while len(bb)%4: bb.append(0)
    g={'asset':{'version':'2.0','generator':'modelkit.py'},'scene':0,'scenes':[{'nodes':list(range(len(me)))}],'nodes':[{'name':m['name'],'mesh':i} for i,m in enumerate(me)],'meshes':me,'materials':ml,'buffers':[{'byteLength':len(bb)}],'bufferViews':bv,'accessors':ac}
    if im: g|={'textures':[{'extensions':{'EXT_texture_webp':{'source':i}}} for i in range(len(im))],'images':im,'samplers':[{}],'extensionsUsed':['EXT_texture_webp'],'extensionsRequired':['EXT_texture_webp']}
    j=json.dumps(g).encode(); j+=b' '*(-len(j)%4); Path(f).write_bytes(struct.pack('<4sII',b'glTF',2,28+len(j)+len(bb))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(bb),b'BIN\0')+bytes(bb))
