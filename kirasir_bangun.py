# dipanggil dari bangun_uji.py: Kirasir sekitar 1620
_K={};exec(open('kirasir_isi.py').read(),_K);_js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
_z=json.load(open('page/paket/kirasir/zirah.json'));os.makedirs(O+'/paket/kirasir',exist_ok=True);os.makedirs(O+'/data',exist_ok=True)
for f in('model.json','zirah.json'):shutil.copy('page/paket/kirasir/'+f,O+'/paket/kirasir/')
for b in('besi','tepi','dalam','bilah'):
    if b in _z['bahan']:_z['bahan'][b]['usang']='pelat'
_z['bahan']['besi'].update(kasar=.46);_z['bahan']['kayu']['usang']='kayu'
_p={k:_z[k] for k in 'id nama tahun tempat peta lambang urut ikut tunda datang sembunyi dekat ruang lambat bahan'.split() if k in _z};_p.update(bongkar=True,sub='Eropa, kavaleri berat')
i=h.index('{"id":"milan"',h.index('const PAKET='));h=h[:i]+_js(_p)+','+h[i:]
i=h.index('.at-milan{');h=h[:i]+'.at-kirasir{background-image:url(gambar/kirasir.webp)}'+h[i:]
tk('"milan":{"doblet":"J"','"kirasir":{"kemeja":"A","celana":"K","stoking":"K","bot":"K","taji":"M","jaket":"J","gorget":"P","punggung":"M","dada":"M","paha":"M","lengan":"M","bahu":"M","gauntlet":"T","gantungan":"L0"},\n"milan":{"doblet":"J"')
tk("'panah','milan','mamluk'","'panah','milan','kirasir','mamluk'");tk("milan:'ksatria',mongol","milan:'kirasir',kirasir:'milan',mongol")
tk("KARAT={","KARAT={kirasir:.3,");tk("KAINU={","KAINU={kirasir:.5,");tk("LUSUH={","LUSUH={kirasir:1,")
tk("milan:['Pelat Milan',['milan'],170,180]","milan:['Pelat Milan',['milan'],170,180],kirasir:['Kirasir',['kirasir'],140,200]")
tk("milan:[[724,296,80],[224,226,42]]","milan:[[724,296,80],[224,226,42]],kirasir:[[440,392,80],[166,314,38]]");tk("[96,330,36]","[74,330,36]");tk("[118,344,146,320]","[96,344,146,320]")
tk("[714,372,584,401],","[714,372,584,401],[474,430,549,374],");tk("[206,292,150,308],","[206,292,150,308],[160,320,137,297],")
tk("milan:['Pelat Milan','Milanese plate']","milan:['Pelat Milan','Milanese plate'],kirasir:['Kirasir','Cuirassier']")
tk("['norman','ksatria','panah','milan']","['norman','ksatria','panah','milan','kirasir']")
tk('min="1050" max="1600" step="10"','min="1050" max="1650" step="10"');tk('<b id="thT"></b><span>1600</span>','<b id="thT"></b><span>1650</span>');tk("(tahunB-1050)/550","(tahunB-1050)/600")
i=h.index('\nmilan:{"n":["Zirah pelat Milan"');h=h[:i]+'\nkirasir:'+_js(_K['ISI'])+','+h[i:]
i=h.index('\nmaclodio:{');h=h[:i]+'\n'+''.join(k+':'+_js(v)+',' for k,v in _K['KIS'].items())+h[i:]
tk("// ==== tukar bagian: menyusun",B('kirasir.js').replace('/*SGK*/{}',_js(_K['SGK'])).replace('/*POSEK*/{}',_js(_K['POSEK'])).replace('/*POSEKK*/{}',_js(_K['POSEKK']))+"// ==== tukar bagian: menyusun")
tk('/*HTKR*/','kirasir:'+_js(_K['HTKR'])+',')
h=h.replace('dresses eighteen warriors','dresses nineteen warriors').replace('a Mamluk, a Mongol,','a cuirassier with a death’s-head helmet, a Mamluk, a Mongol,',1)
tk('KAMUS={"Ksatria Norman"','KAMUS={'+','.join(_js(k)+':'+_js(v) for k,v in {**{_z[k]:json.load(open('bengkel/kirasir/en_kirasir.json')).get(_z[k],_z[k]) for k in('nama','tempat','pembuka')},_z['peta']['x']:json.load(open('bengkel/kirasir/en_kirasir.json'))[_z['peta']['x']],'Eropa, kavaleri berat':'Europe, heavy cavalry'}.items())+',"Ksatria Norman"')
# ---- kuda kirasir ----
tk("y=org.j.alas-.05,r=subK?1.15:.8;","y=org.j.alas-.05-(mode==='pose'&&subK&&poseK().kuda?.angkat||0),r=subK?1.15:.8;")
i=h.index('</head>');h=h[:i]+'<style>@media(min-width:900px){.htS .fam.ht.tiga button{font-size:13px;letter-spacing:-.01em;padding-left:1px;padding-right:1px}}</style>'+h[i:]
tk("const BGK=[","const BGR="+_js(_K['BGR'])+";\nconst BGK=["+','.join(_js(x) for x in _K['BGKR'])+",")
tk(":kd&&kz==='ksatria'?{...x,...BGS[x.id]}:x",":kd&&kz==='ksatria'?{...x,...BGS[x.id]}:kd&&kz==='kirasir'?{...x,...BGR[x.id]}:x")
tk("bhnK={kuda:[.62,0],","bhnK={lis_alas:[.8,0],bantal:[.5,0],tali_ekor:[.6,0],kuningan:[.36,.75],sarung_pistol:[.55,0],kerah_sarung:[.55,0],tali_pistol:[.6,0],pistol_ki:[.42,.25],pistol_ka:[.42,.25],kuda:[.62,0],")
tk("kz!=='turkopol'&&kz!=='ksatria'","kz!=='turkopol'&&kz!=='ksatria'&&kz!=='kirasir'")
tk("const tk=kz==='turkopol',tg=tk?147:150;","const tk=kz==='turkopol',kr=kz==='kirasir',tg=kr?152:tk?147:150;")
tk("const T_=[[tk?['Kuda turkopol di model ini'","const T_=[[kr?['Kuda kirasir di model ini','Cuirassier’s horse, this model']:tk?['Kuda turkopol di model ini'")
tk("],tk?[Dw('Per turkopol','Per turcopole'),Dw('Satu','One')]","],kr?[Dw('Pistol di pelana','Pistols at the saddle'),Dw('Dua, laras sekitar 46 cm','Two, barrels of about 46 cm')]:tk?[Dw('Per turkopol','Per turcopole'),Dw('Satu','One')]")
tk("[Dw('Jenis kelamin','Sex'),tk?TD:","[Dw('Jenis kelamin','Sex'),tk||kr?TD:");tk("[Dw('Pakan','Feed'),tk?TD:","[Dw('Pakan','Feed'),tk||kr?TD:")
shutil.copy('page/kuda/k_diam.json',O+'/kuda/k_diam.json')
os.makedirs(O+'/pose',exist_ok=True)
for _f in('bidik','pedang'):shutil.copy(f'src/buku/pose_kirasir_kuda_{_f}.json',f'{O}/pose/kirasir_kuda_{_f}.json')
_a=set(json.loads(h[h.index('const POLOSP=new Set(')+21:h.index(');',h.index('const POLOSP=new Set('))]));tk('const POLOSP=new Set('+json.dumps(sorted(_a)),'const POLOSP=new Set('+json.dumps(sorted(_a|{'kirasir_kuda'})))
# data bersama
_e=json.load(open(O+'/data/en.json'));_e.update(json.load(open('bengkel/kirasir/en_kirasir.json')));_e.update(_K['EN2']);_e['Eropa, kavaleri berat']='Europe, heavy cavalry';json.dump(_e,open(O+'/data/en.json','w',newline='\n'),ensure_ascii=False,separators=(',',':'))
_v=json.load(open(O+'/data/inventaris.json'));_v['alat']=[a for a in _v['alat'] if a['zirah']!='kirasir'];_i=next(n for n,a in enumerate(_v['alat']) if a['zirah']=='milan')
_v['alat'][_i:_i]=[{**a,'zirah':'kirasir','petak':n} for n,a in enumerate(_z['inventaris'])];json.dump(_v,open(O+'/data/inventaris.json','w',newline='\n'),ensure_ascii=False,separators=(',',':'))
_u=json.load(open('page/data/urai.json'));_u.update(_K['URAI']);_u['_sumber'].update(_K['USB']);json.dump(_u,open(O+'/data/urai.json','w',newline='\n'),ensure_ascii=False,separators=(',',':'))
for _f in('f','h'):shutil.copy(f'src/buku/gb_{_f}_kirasir.webp',f'{O}/gambar/{_f}_kirasir.webp')
