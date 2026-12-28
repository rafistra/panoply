import re,json,sys
sys.path.insert(0,'src');import badan
A=open('arsip/index_merah.html').read().split('\n'); g=lambda a,b:'\n'.join(A[a-1:b])
def tk(s,a,b,n=1):
    assert s.count(a)>=1,('tidak ada',a[:80]); return s.replace(a,b) if n==0 else s.replace(a,b,n)
mesin=g(81,217)  # sampai gerakSamurai
mesin=tk(mesin,"lampu(14,14,0,-8,0,.35,0xb04a40)","lampu(14,14,0,-8,0,.35,0x5a7cb8)")
mesin=tk(mesin,"if(label)$('msg').textContent=`${label} ${(n/1048576).toFixed(1)} MB`","if(label)muatan(`${label} ${(n/1048576).toFixed(1).replace('.',',')} MB`)")
# varian zirah ksatria
i=mesin.index("const ZIRAH={"); 
mesin=tk(mesin,"ksatria:{judul:'Ksatria, sekitar 1310',","ksatria:{ks:true,")
mesin=tk(mesin,"let D,Z=ZIRAH.ksatria,helmAsal,orang={},aktif='ksatria',org=null,mode='pakai',t=0","""ZIRAH.ksatria.DATANG.topi_besi=[0,.34,0,1];
ZIRAH.ksatria.DATANG.lutut=[0,.02,.22,1.03];ZIRAH.ksatria.TUNDA.lutut=1;
ZIRAH.templar={...ZIRAH.ksatria,dasar:'ksatria',bahan:{baja:{jenis:'anyam',tekstur:'baja',ubin:.11,kuat:.3,warna:'#b2b5ba',logam:1,kasar:.33},paku:{jenis:'polos',warna:'#8d9298',logam:1,kasar:.4},logam:{jenis:'polos',warna:'#9da0a4',logam:1,kasar:.4},sabuk:{jenis:'polos',warna:'#5f3a22',kasar:.62}},URUT:ZIRAH.ksatria.URUT.filter(n=>n!=='rantai'),IKUT:{...ZIRAH.ksatria.IKUT,lutut:'celana_rantai'},habis:10.01,ruang:t=>ZIRAH.ksatria.ruang(t>10?t+1:t),gerak:(o,t)=>gerakKsatria(o,t>10?t+1:t)};
ZIRAH.sersan={...ZIRAH.ksatria,dasar:'ksatria',helm:false,dalam:false,URUT:['celana_rantai','gambeson','baju_rantai','topi_kain','topi_baja','tudung_rantai','jubah','pedang','topi_besi'],tanpaTangan:1,dekat:t=>t>3.02&&t<6.02||t>8.02&&t<8.98,ruang:t=>[.36,.13+.10*halus(t-7.8)],gerak:(o,t)=>gerakKsatria(o,t+1)};
let D,Z=ZIRAH.ksatria,helmAsal,orang={},org=null,mode='layar',t=0""")
mesin=tk(mesin,"let D,Z=ZIRAH.ksatria,helmAsal","""// ---- paket zirah: semua isinya data, tidak ada kode khusus per zirah ----
const garis=(K,t)=>{let i=0;while(i<K.length-1&&K[i+1][0]<=t)i++;const A=K[i],B=K[i+1]??A,w=B===A?0:halus((t-A[0])/(B[0]-A[0]));return A.slice(1).map((x,j)=>x+(B[j+1]-x)*w)};
const PAKET=[...PAKET_DATA,...(self.__paketUji??[])];
for(const p of PAKET)ZIRAH[p.id]={paket:p.id,bahan:p.bahan??{},data:`../paket/${p.id}/zirah.json`,model:`../paket/${p.id}/model.json`,URUT:p.urut,IKUT:p.ikut??{},TUNDA:Object.fromEntries((p.tunda??[]).map(x=>[x,1])),DATANG:p.datang,sembunyi:p.sembunyi??{},dekat:t=>(p.dekat??[]).some(([a,b])=>t>a&&t<b),ruang:t=>garis(p.ruang,t),lambat:p.lambat,gerak:gerakPaket,helm:p.bongkar?undefined:false,dalam:false};
// bahan paket: {jenis:'anyam'|'polos'|'ubin', warna, kasar, logam, dua, ...}; nama yang tidak ada di paket memakai bahan bawaan
function bahanP(z,b,m){const s=z?.bahan?.[b+'__'+m]??z?.bahan?.[m];if(!s)return S_[m](b);const u=f=>f.includes('/')?f:`../paket/${z.paket}/`+f,o={color:s.warna??'#ffffff',roughness:s.kasar??.8,metalness:s.logam??0,side:s.dua?THREE.DoubleSide:THREE.FrontSide,vertexColors:!!s.warnaTitik};
  if(s.jenis==='anyam'){const x=bahan(s.tekstur??'tenun',s.ubin??.06,s.kuat??.5,o);if(s.tanda)capKain(x,s.tanda.map(q=>({...q,peta:ubinDatar(u(q.gambar))})));return x}
  if(s.jenis==='ubin'){if(s.peta)o.map=ubin(u(s.peta),true);if(s.normal){o.normalMap=ubin(u(s.normal));o.normalScale=new THREE.Vector2(s.kuat??1,s.kuat??1)}if(s.orm){o.roughnessMap=o.metalnessMap=ubin(u(s.orm))}}
  return new THREE.MeshStandardMaterial(o)}
const ubinDatar=f=>{const t=tex(f,true);t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;return t};
// lambang di kain: gambar beralfa diproyeksikan dari depan (sisi 1) atau belakang (sisi -1) pada kotak [x0,x1,y0,y1]
function capKain(m,L){const asal=m.onBeforeCompile;m.onBeforeCompile=s=>{asal(s);let p='',k='';L.forEach((q,i)=>{s.uniforms['uT'+i]={value:q.peta};s.uniforms['uQ'+i]={value:new THREE.Vector4(...q.kotak)};p+=`uniform sampler2D uT${i};uniform vec4 uQ${i};`;k+=`{vec2 e=(vP.xy-uQ${i}.xz)/(uQ${i}.yw-uQ${i}.xz);${q.sisi<0?'e.x=1.-e.x;':''}if(vA.z*${(q.sisi??1)<0?'-1.':'1.'}>.05&&e.x>0.&&e.x<1.&&e.y>0.&&e.y<1.){vec4 c=texture2D(uT${i},e);diffuseColor.rgb=mix(diffuseColor.rgb,c.rgb*al,c.a);}}`});s.fragmentShader=s.fragmentShader.replace('uniform sampler2D uN',p+'uniform sampler2D uN').replace('diffuseColor.rgb*=al;','diffuseColor.rgb*=al;'+k)};m.customProgramCacheKey=()=>'cap'+L.map(q=>q.sisi??1).join('_')}
// gerak paket: jalur pose berisi putaran tulang, dan benda yang menempel di badan atau di tulang tangan
function gerakPaket(o,t){for(const n in o.tulang)o.tulang[n].quaternion.set(0,0,0,1);const cari=J=>{let i=0;while(i<J.length-1&&J[i+1].t<=t)i++;const A=J[i],C=J[i+1]??A,x=C===A?0:Math.max(0,(t-A.t)/(C.t-A.t));return[A,C,A.lin?Math.min(1,x):halus(x)]};
  for(const J of o.j.gerak){const [A,C,w]=cari(J);for(const n of new Set([...Object.keys(A.pose),...Object.keys(C.pose)])){qa.fromArray(A.pose[n]??[0,0,0,1]);qb.fromArray(C.pose[n]??[0,0,0,1]);o.tulang[n].quaternion.slerpQuaternions(qa,qb,w)}}
  o.tulang.badan.updateMatrixWorld(true);
  for(const [n,J] of Object.entries(o.j.benda)){const d=o.kel[n];if(!d)continue;let [A,C,w]=cari(J);if((A.tulang??'')!==(C.tulang??''))C=A;d.quaternion.fromArray(A.q).slerp(qb.fromArray(C.q),w);d.position.fromArray(A.p).lerp(va.fromArray(C.p),w);
    if(A.tulang){o.tulang[A.tulang].matrixWorld.decompose(va,q0,vs_);d.position.applyQuaternion(q0).add(va);d.quaternion.premultiply(q0)}}}
let D,Z=ZIRAH.ksatria,helmAsal""")
mesin=mesin.replace("PAKET_DATA","/*PAKET*/[]")
mesin=tk(mesin,"??=S_[m](b);n.material=x;","??=bahanP(z,b,m);n.material=x;")
mesin=tk(mesin,"await Promise.all(tunggu);","""if(k==='ksatria'){const G=grup('topi_besi'),m=topiBesi();kel.topi_besi.add(m);G.userData.bahan.push(m.material);const L=grup('lutut'),BL=Object.fromEntries(['baja','paku','logam','sabuk'].map(m=>[m,bahanP(ZIRAH.templar,'lutut',m)]));for(const n of [...(await urai(await ambil('lutut.json'))).children])if(n.isMesh){n.material=BL[n.name.split('__')[1]];n.frustumCulled=false;kel.lutut.add(n);if(!L.userData.bahan.includes(n.material))L.userData.bahan.push(n.material)}}
  await Promise.all(tunggu);""")
mesin=tk(mesin,"// ---- memuat data ----",open('src/janggut.js').read()+"// ---- memuat data ----")
# bekas pakai pada para Templar
mesin=tk(mesin,"// ---- memuat data ----",open('src/usang.js').read().replace('/*LUSUH*/{}',json.dumps(json.load(open('src/tampilan.json'))['lusuh']))+"// ---- memuat data ----")
# pustaka bagian: resep dirakit di sini, bagian yang sudah diunduh dipakai lagi oleh zirah lain
mesin=tk(mesin,"async function urai(j){",open('src/pustaka.js').read()+"async function urai(j){if(j.isi)return (await loader.parseAsync(await rakit(j),'')).scene;")
mesin=tk(mesin,"m.customProgramCacheKey=()=>'tiga-arah';return m}","m.customProgramCacheKey=()=>'tiga-arah';m.userData.tk=nm;return m}")
mesin=tk(mesin,"// ---- memuat data ----","""// ---- varian Templar: kain, perisai, dan logam diganti, bentuknya sama ----
function kainSalib(warna,tanda){const m=bahan('tenun',.06,.55,{color:warna,roughness:.95,side:THREE.DoubleSide}),asal=m.onBeforeCompile;m.onBeforeCompile=s=>{asal(s);s.fragmentShader=s.fragmentShader.replace('diffuseColor.rgb*=al;',`diffuseColor.rgb*=al;{vec2 d=abs(vP.xy-vec2(0.,-.375));float a=max(d.x,d.y),k=min(d.x,d.y);if(a<.075&&k<.0125*(1.+1.1*a/.075)${tanda?'':'&&vP.z>0.'})diffuseColor.rgb=vec3(.46,.012,.014)*al;}`)};m.customProgramCacheKey=()=>'salib'+(tanda?2:'');return m}
// celana rantai sersan berhenti di mata kaki
function rantaiMataKaki(){const m=bahan('rantai',.036,1.25,{color:0x9ca0a7,metalness:.9,roughness:.44,side:THREE.DoubleSide}),asal=m.onBeforeCompile;m.onBeforeCompile=s=>{asal(s);s.fragmentShader=s.fragmentShader.replace('diffuseColor.rgb*=al;','diffuseColor.rgb*=al;{float a=atan(abs(vP.x)-.198,vP.z+.035);if(vP.y<-1.5285+.0022*sin(a*22.)+.004*sin(a*3.+1.))discard;}')};m.customProgramCacheKey=()=>'mk';return m}
const bajaPolos=()=>new THREE.MeshStandardMaterial({color:0x8d9298,metalness:.95,roughness:.35});
const perisaiT=()=>{const t=tex('perisai_templar.jpg',true);t.flipY=false;return new THREE.MeshStandardMaterial({map:t,roughness:.6})};
const BV={templar:{jubah:()=>kainSalib(0xf1ebdd),perisai_muka:perisaiT,perisai_paku:bajaPolos,sarung_logam:bajaPolos,salib:bajaPolos,paku_tutup:bajaPolos},sersan:{celana_rantai:()=>rantaiMataKaki(),jubah:()=>kainSalib(0x262120,1),sarung_logam:bajaPolos}};
B.topi_besi=()=>new THREE.MeshStandardMaterial({color:0x8a8e93,metalness:.95,roughness:.38,side:THREE.DoubleSide});
function topiBesi(){const p=[[.0005,.196],[.03,.193],[.062,.180],[.090,.155],[.106,.120],[.112,.082],[.113,.066],[.150,.050],[.186,.030],[.190,.027],[.186,.026],[.150,.045],[.112,.060],[.105,.080],[.098,.118],[.06,.170],[.0005,.186]].map(a=>new THREE.Vector2(...a)),g=new THREE.LatheGeometry(p,96);g.scale(1,1,1.14);g.rotateX(.05);g.translate(0,.004,-.024);g.computeVertexNormals();const m=new THREE.Mesh(g,B.topi_besi());m.name='topi_besi';m.frustumCulled=false;return m}
function dandan(o,k){if(!o.lap.topi_besi||o.varian===k)return;o.varian=k;if(o.usang)o.usang.value=LUSUH[k]??0;o.ubah??=(()=>{const L=[],nama=new Set([...Object.keys(BV.templar),...Object.keys(BV.sersan)]);o.g.traverse(n=>{if(n.isMesh&&nama.has(n.name))L.push({n,asli:n.material,ganti:{}})});return L})();
  for(const u of o.ubah){const f=BV[k]?.[u.n.name];if(f&&!u.ganti[k]){const m=u.ganti[k]=f();const q=sudahU.get(u.asli);if(o.usang)usang(m,jenisUsang(m,u.n.name),{v:o.usang,hem:q?.uUh.value??-99,lantai:q?.uUl.value??-99});for(const x of Object.values(o.lap))if(x.userData.bahan?.includes(u.asli))x.userData.bahan.push(m)}u.n.material=f?u.ganti[k]:u.asli}}
// ---- memuat data ----""")
# tata
ta=g(218,231)
ta=tk(ta,"if(i<0){x.visible=Z!==ZIRAH.ksatria||!(n==='tangan'&&t>=4||n==='tubuh'&&t>=3);continue}","if(i<0){x.visible=!Z.ks||!(n==='tangan'&&t>=4&&!Z.tanpaTangan||n==='tubuh'&&t>=3||LAPIS.has(n));continue}")
ta=tk(ta,"if(i<0){","if(Z.sembunyi?.[n]&&t>=Z.sembunyi[n][0]&&t<=Z.sembunyi[n][1]){x.visible=false;continue}\n    if(i<0){")
ta=tk(ta,"n==='gambeson'&&t>11.01","Z.ks&&n==='gambeson'&&t>(Z.habis??11.01)");ta=tk(ta,"if(n==='perisai'){","if(n==='perisai'&&!Z.paket){");ta=tk(ta,"if(n==='celana_rantai'){","if(n==='celana_rantai'&&Z.ks){")
ta="const LAPIS=new Set(['topi_besi','helm','rantai','perisai','lutut','sarung_tangan','telapak']);\n"+ta
ta=open('src/pasang.js').read().replace('/*CARA*/{}',open('src/cara.json').read())+ta
ta=tk(ta,"const p=halus(TUNDA[n]?(t-i-.6)/.4:t-i),a=DATANG[n]","const cr=o.cara?.[n];if(cr){const q=Math.min(1,Math.max(0,cr.tunda&&cr.m!=='N'?(n==='lutut'&&Z.ks?(t-i-.82)/.18:(t-i-.45)/.55):cr.m==='N'?(t-i-.75)/.25:t-i)),g=q>0&&q<1;x.visible=q>0;x.position.set(0,0,0);x.scale.setScalar(1);cr.u.gM.value=g&&gUmum.gS.value?MODE[cr.m]%10:0;cr.u.gP.value=q;for(const m of x.userData.bahan?.length?x.userData.bahan:[x.material])pudar(m,cr.m==='N'?q:Math.min(1,q*9));continue}\n    const p=halus(TUNDA[n]?(t-i-.6)/.4:t-i),a=DATANG[n]")
ta=tk(ta,"if(!br)Z.gerak(o,t);","aturTambahan(o,Z,t,br);if(!br){Z.gerak(o,t);lenganBantu(o,Z,t);titikLengan(o)}")
mesin=tk(mesin,"return {g,lap,tulang,kel,j,h,bag,ada,d,data}})()}","const o={g,lap,tulang,kel,j,h,bag,ada,d,data};await tambahan(o,k);berbayang(g);await medanBadan;if(k==='ksatria'||LUSUH[k]){usangkan(o,k);await Promise.all(tunggu)}siapGerak(o,k);return o})()}")
mesin=tk(mesin,"lantai:q?.uUl.value??-99});","lantai:q?.uUl.value??-99});o.tambal?.(u.n,m);")
ui=open('src/ui.js').read()
kt=g(256,277)
kt=kt[:kt.index("function tampilPilih()")]+A[276]+'\n'+A[277]+'\n'+A[278]
kt=tk(kt,"mode==='rak'||","mode==='layar'||mode==='dalam'||")
kt=tk(kt,"let cam=camera,sisi=0,x=cx,w=innerWidth,o=org,Dt=D;if(mode==='banding'){const W=innerWidth,A=W>=900?W-380:W;w=A/2;sisi=cx<w?0:1;if(cx>A)return null;x=cx-sisi*w;cam=kamB;o=sisiB[sisi].o;Dt=o.data}","let cam=camera,sisi=0,x=cx,w=innerWidth,o=org,Dt=D;if(mode==='banding'){const A=lebarB();w=A/2;sisi=cx<w?0:1;if(cx>A)return null;x=cx-sisi*w;cam=kamB;o=sisiSiap(sisi).o;Dt=sisiB[sisi].D}")
kt=tk(kt,"siapa:o.data.judul.split(',')[0]","siapa:Dt.nama")
kt="const kamB=new THREE.PerspectiveCamera(28,1,.08,60);\n"+kt
ui=tk(ui,"/*KETUK*/",kt)
su=g(319,332).replace("const jadi={}","").strip()
su=su[su.index("// benda disalin"):]
su=tk(su,"c=M[k]??=(m?S_[m](x):B[n.name]())","c=M[k]??=(m?bahanP(ZIRAH[a.zirah],x,m):(BV[a.zirah]?.[n.name]??B[n.name])())")
su=tk(su,"return jadi[a.id]={G,","return jadi[a.id]={zirah:ZIRAH[a.zirah].dasar??a.zirah,G,")
ui=tk(ui,"/*SUSUN*/","const jadi={};let benda=null;\n"+su)
da=g(363,401)
da=tk(da,"async function masuk(){if(!org)return;hapusPilih();$('petunjuk').hidden=true;const o=org;tuju=null;didalam=true;","async function masuk(){if(!org)return;const o=org;didalam=true;")
da=tk(da,"for(const i of ['geser','b1','b2'])$(i).hidden=true;$('b3').hidden=false;document.querySelector('header').hidden=true;$('lepas').ariaPressed='false';","")
da=tk(da,"teksDalam();ukur();","kunciTulis='';tulis();ukur();")
da=tk(da,"$('msg').textContent='';","")
i=da.index("function teksDalam()");j=da.index("let tarik=null")
da=da[:i]+"""function teksDalam(){const p=org.j.pandang;$('no').textContent='Geser layar untuk menoleh';$('jd').textContent=tanpa?'Tanpa helm':'Dari balik celah mata';
  isiTeks(tanpa?'Pandangan yang sama tanpa helm. Pakai lagi untuk merasakan bedanya.':`Celahnya setinggi ${Math.round(p.tinggi_mm)} mm, jadi yang terlihat hanya sekitar ${p.sudut}° dari atas ke bawah. Tanah di dekat kaki baru terlihat kalau menunduk.`,'perkiraan');
  tombol([tanpa?'Pakai helm':'Lepas helm','gr',()=>{tanpa=!tanpa;tulis()}],['Selesai','mr',()=>pergi('zirah/'+kz)])}
"""+da[j:]
ui=tk(ui,"/*DALAM*/",da)
ui=tk(ui,"/*POTRET*/{}",json.dumps(badan.MUKA))
uji=A[422-1]; i=[n for n,x in enumerate(A) if x.startswith('self.__p={')][0]
ui=tk(ui,"/*UJI*/","""const foto=(cam,N,M)=>{const w=renderer.domElement.width,h=renderer.domElement.height,pr=renderer.getPixelRatio();renderer.setPixelRatio(1);renderer.setSize(N,M,false);renderer.setViewport(0,0,N,M);renderer.setClearColor(0,0);renderer.render(scene,cam);const u=renderer.domElement.toDataURL();renderer.setPixelRatio(pr);renderer.setSize(w/pr,h/pr,false);return u};
self.__p={foto,lihat:(t_,az,e,y,h,x=0,o={})=>{const N=o.N??760,M=o.M??N,k=new THREE.PerspectiveCamera(o.fov??28,N/M,.02,60),d=h/2/Math.tan(k.fov*Math.PI/360),q=new V3(x,y,o.z??0);k.position.setFromSphericalCoords(d,Math.PI/2-e,az).add(q);k.lookAt(q);const br=o.bongkar;tata(org,Z,t_,!!br);const L=[],r=o.hanya&&new RegExp(o.hanya),b=o.buang&&new RegExp(o.buang);org.g.traverse(n=>{if(n.isMesh&&(r&&!r.test(n.name)||b&&b.test(n.name)||o.tanpaAlas&&n===org.d)){L.push([n,n.visible]);n.visible=false}});if(o.tanpaAlas)org.d.visible=false;bayang();const u=foto(k,N,M);for(const [n,v] of L)n.visible=v;return u},
  kecil:async(a,N=300)=>{const o=await muat(ZIRAH[a.zirah].dasar??a.zirah);for(const n in o.tulang)o.tulang[n].quaternion.set(0,0,0,1);const v=o.g.visible;o.g.visible=true;o.g.updateMatrixWorld(true);const s=susun(o,a);for(const q in orang)(await orang[q]).g.visible=false;s.G.visible=true;s.G.rotation.z=a.gulir??0;s.G.updateMatrixWorld(true);bayang();const K=s.kotak.clone().applyMatrix4(new THREE.Matrix4().makeRotationZ(a.gulir??0)),c=K.getCenter(new V3()),k=new THREE.PerspectiveCamera(18,1,.02,60),z=K.getSize(new V3()),d=Math.max(z.y,Math.hypot(z.x*Math.cos(a.az),z.z*Math.sin(a.az)))*.56/Math.tan(k.fov*Math.PI/360)+.1+Math.min(z.x,z.z)/2;k.position.setFromSphericalCoords(d,Math.PI/2-a.el,a.az).add(c);k.lookAt(c);const u=foto(k,N,N);s.G.visible=false;s.G.rotation.z=0;o.g.visible=v;return[u,s.ukuran]},
  pergi,tampil,setT,menuju,ketuk:(x,y)=>{const a=ketuk(x,y);if(mode==='banding')gambarB();else if(terpilih)letakTitik(camera,0,innerWidth);return a},gambar,area,keHenti,st:()=>({rute,mode,t,tuju,kz,siap:!!org&&$('tunggu').hidden}),org:()=>org,benda:()=>benda,THREE,scene,camera,kontrol,renderer,ukur,susun,D:()=>D,sisi:()=>sisiB,
  bidik:(az,e,z=1)=>{const q=kontrol.target;camera.position.setFromSphericalCoords(jarak*z,Math.PI/2-e,az).add(q);camera.lookAt(q);camera.updateMatrixWorld();renderer.render(scene,camera);if(terpilih)letakTitik(camera,0,innerWidth)}};""")
PK=json.load(open('src/paket.json')); ZP=[json.load(open(f'page/paket/{k}/zirah.json')) for k in PK]; SUB=json.load(open('src/sub.json'))
ringkas=[{**{q:z[q] for q in 'id nama tahun tempat peta lambang urut ikut tunda datang sembunyi dekat ruang lambat bahan'.split() if q in z},'bongkar':bool(z.get('bongkar'))}|({'sub':SUB[z['id']]} if z['id'] in SUB else {}) for z in ZP]
mesin=tk(mesin,"/*PAKET*/[]",json.dumps(ringkas,ensure_ascii=False,separators=(',',':')))
kepala=open('src/kepala.html').read().replace('/*ATLAS*/',''.join(f'.at-{k}{{background-image:url(gambar/{k}.webp)}}' for k in PK))
html=kepala+badan.html+"""<script type="module">
import * as THREE from './lib/three.module.min.js';
import {OrbitControls} from './lib/OrbitControls.js';
import {GLTFLoader} from './lib/GLTFLoader.js';
"""+mesin+'\n'+ta+'\n'+ui+"</script></body></html>\n"
html=tk(html,"// ==== lihat dari dalam ====",open('src/urai.js').read()+"\n// ==== lihat dari dalam ====")
_g=json.load(open('src/pose.json'));_js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'));_s=_g.pop('_s',{});html=tk(html,"// ==== lihat dari dalam ====",open('src/gerak.js').read()+"\nconst SG="+_js(_s)+";for(const [k,q] of Object.entries("+_js(_g)+"))Object.assign(DG[k],q);\n// ==== lihat dari dalam ====")
import os
if os.environ.get('EKSPOR'):html=tk(html,"// ==== lihat dari dalam ====",open('src/ekspor.js').read()+"\n// ==== lihat dari dalam ====");html=tk(html,"self.__p={foto,","self.__p={eksporP,foto,")
html=tk(html,"self.__p={foto," if not os.environ.get('EKSPOR') else "self.__p={eksporP,foto,","self.__p={"+('eksporP,' if os.environ.get('EKSPOR') else '')+"foto,baku:async i=>{const q=DK().pose[i],kk=kz+subK;siapA(org,DK());lepasB(org);lepasK(org);if(!q.kuda?.polos){const P=await Promise.all([ambilP(kk+'_'+q.id),ambilP(kk)]);pasangPose(org,DK(),q);pakaiB(org,...P)}else{keluarG();tata(org,Z,maks0(),false)}if(q.kuda)await pasangK(org,q,()=>true)},sub:s=>{subK=s},kudaUji:q=>pasangK(org,q,()=>true),pose:(q,az,e,y,h,N=500,M=500,x=0,z=0)=>{const G=DK();if(q!=='tetap')lepasB(org);if(q!=='tetap')siapA(org,G);if(q!=='tetap')pasangPose(org,G,typeof q==='number'?G.pose[q]:q);const k=new THREE.PerspectiveCamera(20,N/M,.02,60),d=h/2/Math.tan(k.fov*Math.PI/360),c=new V3(x,y,z);k.position.setFromSphericalCoords(d,Math.PI/2-e,az).add(c);k.lookAt(c);return[foto(k,N,M),laporA]},")
html=tk(html,"$('geser').hidden=m!=='bongkar'","$('geser').hidden=m!=='bongkar'&&m!=='urai';$('ur').hidden=!p")
html=tk(html,"m==='bongkar'||m==='alat'||m==='dalam'?' sedang'","m==='bongkar'||m==='alat'||m==='urai'||m==='dalam'?' sedang'")
html=tk(html,"if(mode==='alat'){if(!benda)return;bidik();tulis();return}","if(mode==='alat'||mode==='urai'){if(!benda)return;if(mode==='urai')aturU(benda,t);bidik();tulis();return}")
html=tk(html,"&&sebelum.endsWith('/'+k);hapusPilih()","&&sebelum.endsWith('/'+k)||tT[k]!=null&&sebelum.startsWith('urai/')&&[k,ZIRAH[k].dasar??k].includes(alat?.zirah);hapusPilih()")
html=tk(html,"w:Math.max(80,r.width),h:Math.max(80,r.height)}","w:Math.max(80,r.width),h:Math.max(80,r.height-(mode==='urai'&&lebar()?76:0))}")
html=tk(html,"const maks=()=>mode==='bongkar'?","const maks=()=>mode==='urai'?benda?.n??0:mode==='bongkar'?")
html=tk(html,"if(mode==='alat')return b.copy(benda.kotak);","if(mode==='alat'||mode==='urai')return b.copy(benda.kotak);")
html=tk(html,"al=mode==='alat',","al=mode==='alat'||mode==='urai',")
html=tk(html,"if(tuju!==null&&(mode==='pakai'||mode==='bongkar'))","if(tuju!==null&&(mode==='pakai'||mode==='bongkar'||mode==='urai')&&(mode!=='urai'||benda))")
html=tk(html,"i=mode==='pakai'||mode==='bongkar'?","i=mode==='pakai'||mode==='bongkar'||mode==='urai'?")
html=tk(html,"if(mode==='bongkar')$('t').value=t;","if(mode==='bongkar'||mode==='urai')$('t').value=t;")
html=tk(html,"  if(mode==='dalam')teksDalam()}","  if(mode==='urai'){const L=benda.D[Math.max(0,i-1)]?.q;$('no').textContent=i?`Bagian ${i} dari ${n}`:`${n} bagian`;$('jd').textContent=i?L.n:alat.nama;isiTeks(i?L.t:'Geser untuk melihat bagian-bagian terkecilnya.'+(benda.satu?' Yang ditampilkan hanya sisi kiri.':''),i?L.k??alat.keyakinan:null);tombol(i&&['Rakit','gr kecil',()=>menuju(0)],i<n?['Lanjut: '+kecil(benda.D[i].q.n),'mr',()=>menuju(i+1)]:(q=>q?['Lanjut: '+kecil(q.nama),'mr',()=>pergi('urai/'+q.id,true)]:['Selesai','mr',()=>pergi($('kb').dataset.ke)])(seLangkah()));return}\n  if(mode==='dalam')teksDalam()}")
html=tk(html,"a.langkah?['Lihat saat dipakai','mr',()=>{tMau=a.langkah;pergi('zirah/'+a.zirah)}]:null","[a.jala==='helm'?'Bongkar helm':'Urai bagiannya','mr',()=>pergi('urai/'+a.id)]")
html=tk(html,"$('tbb').firstChild.setAttribute('aria-label','Benda sebelumnya')","$('why').hidden=!a.langkah;$('why').textContent='Saat dipakai';$('tbb').firstChild.setAttribute('aria-label','Benda sebelumnya')")
html=tk(html,"$('why').onclick=()=>{why=!why;tulis()}","$('why').onclick=()=>{if(mode==='alat'){tMau=alat.langkah;pergi('zirah/'+alat.zirah);return}why=!why;tulis()};$('ur').onclick=async()=>{IV??=await ambil('inventaris.json');const a=alatDari(kz,Math.max(1,Math.min(maks(),Math.ceil(t-.03))));if(a)pergi('urai/'+a.id)}")
html=tk(html,"(mode==='alat'&&!benda)","((mode==='alat'||mode==='urai')&&!benda)")
html=tk(html,"const R=mode==='alat'?benda.G:o.g;","const R=mode==='alat'||mode==='urai'?benda.G:o.g;")
html=tk(html,"$('ls').replaceChildren(...daftarSumber.map(s=>{const li=el('li'),a=el('a','',s.judul);a.href=s.url;a.target='_blank';a.rel='noopener';li.append(s.klaim+' ',a);return li}));","$('ls').replaceChildren(...(mode==='urai'?sumberU():daftarSumber).map(s=>{if(s.judul2)return el('li','jdl',s.judul2);const li=el('li');li.append(s.klaim+' ');if(s.url){const a=el('a','',s.judul);a.href=s.url;a.target='_blank';a.rel='noopener';li.append(a)}else if(s.judul)li.append(el('em','',s.judul));return li}));")
html=tk(html,"berarti diisi oleh pembuat model.","berarti diisi oleh pembuat model, atau belum ada sumber khusus yang ditemukan.")
html=tk(html,".yakin{display:inline-block;","#ls .jdl{list-style:none;font-weight:700;margin:14px 0 4px -1.1em}#ls .jdl:first-child{margin-top:0}#ls em{font-style:normal;font-weight:600}.yakin{display:inline-block;")
html=tk(html,"const q=k?h.n.worldToLocal(k.point.clone()):null,b=Dt.bagian.find(b=>kena(b,h.n.name,q));","const q=k?h.n.worldToLocal(k.point.clone()):null,b=mode==='urai'?(d=>({id:'u'+h.n.userData.bg,nama:d.n,teks:d.t,keyakinan:d.k??alat.keyakinan}))(benda.D[h.n.userData.bg].q):Dt.bagian.find(b=>kena(b,h.n.name,q));")
html=tk(html,"'tur','dalam','benda'].includes(a)||","'tur','dalam','benda','urai'].includes(a)||")
html=tk(html,"tiga=['bandingkan','zirah','bongkar','tur','dalam','benda'].includes(a)","tiga=['bandingkan','zirah','bongkar','tur','dalam','benda','urai'].includes(a)")
html=tk(html,"benda:'inventaris'}[a]","benda:'inventaris',urai:'inventaris'}[a]")
html=tk(html,"sebelum=rute;rute=r;","sebelum=rute;rute=r;if(benda&&a!=='benda'&&a!=='urai'){benda.G.visible=false;benda=null}")
html=tk(html,"if(a==='benda')bukaAlat(b);","if(a==='benda')bukaAlat(b);if(a==='urai')bukaUrai(b);")
html=tk(html,"for(const i in jadi)if(jadi[i].zirah===k){","for(const i in jadiU)if(jadiU[i].zirah===k){if(benda===jadiU[i])benda=null;buang(jadiU[i].G);delete jadiU[i]}for(const i in jadi)if(jadi[i].zirah===k){")
html=tk(html,"Helm</button></div><div id=\"versi\"","Helm</button><button id=\"ur\" hidden>Urai bagian</button></div><div id=\"versi\"")
html=tk(html,"const z=zum,a=o.j.alas-.06,[l,c]=Z.ruang(t)","const z=zum,a=o.j.alas-.06,[l,c]=Z.ruang(t).map((x,i)=>x+lega(o,Z,t)[i])")
html=tk(html,"l=(otomatis?dt:lama*laju)*(mode==='bongkar'?1.1:","l=(otomatis?dt*1.3:lama*laju)*(mode==='bongkar'?1.1:mode==='urai'?1.3:mode==='pakai'&&laju<1.2&&s>0&&t%1<.9999&&utama(org,Z,Math.floor(t+1e-4))?lajuPakai(org,Z,t):")
html=tk(html,"m==='urai'||m==='dalam'?' sedang'","m==='urai'||m==='pose'||m==='dalam'?' sedang'")
html=tk(html,"if(!terpilih)$('titik').hidden=true;$('bulat')","if(m!=='pose')$('pilP').hidden=$('acuan').hidden=true;if(!terpilih)$('titik').hidden=true;$('bulat')")
html=tk(html,"tata(org,Z,t,mode==='bongkar');if(mode==='pakai')","if(mode==='pose'){bidik();tulis();return}tata(org,Z,t,mode==='bongkar');if(mode==='pakai')")
html=tk(html,"if(mode==='alat'||mode==='urai')return b.copy(benda.kotak);","if(mode==='pose'){const q=poseK(),[r,c]=q.ruang??DK().ruang;const kc=q.kuda?.zk&&innerHeight<720&&innerWidth<900&&innerWidth<innerHeight?.32:0;return b.set(new V3(-r,o.j.alas-.06-(q.kuda?.angkat??0),-r),new V3(r,c+kc,r))}if(mode==='alat'||mode==='urai')return b.copy(benda.kotak);")
html=tk(html,'tanpa,jalan,benda?.ukuran]','tanpa,jalan,benda?.ukuran,iP]')
html=tk(html,"  if(mode==='dalam')teksDalam()}","  if(mode==='pose')return tulisP();\n  if(mode==='dalam')teksDalam()}")
html=tk(html,"$('why').onclick=()=>{","$('why').onclick=()=>{if(mode==='pose')return bukaSumber();")
html=tk(html,"(mode==='urai'&&lebar()?76:0)","(lebar()?mode==='urai'?76:mode==='pose'?142:0:0)")
html=tk(html,'function ketuk(cx,cy){if(didalam||',"function ketuk(cx,cy){if(didalam||mode==='pose'||")
html=tk(html,"(mode==='urai'?sumberU():daftarSumber).map(s=>{","(mode==='urai'?sumberU():mode==='pose'?sumberG():daftarSumber).map(s=>{if(s.gambar){const li=el('li','gbr'),im=el('img');im.src=`ref/${s.gambar[0]}.webp`;im.alt=Dg(s.gambar[1]);li.append(im,el('small','',Dg(s.gambar[1])));return li}")
html=tk(html,"'tur','dalam','benda','urai'].includes(a)||","'tur','dalam','benda','urai','pose','kuda'].includes(a)||a==='pose'&&!DG[b]?.pose||a==='kuda'&&!DG[b+'_kuda']?.pose||")
html=tk(html,"tiga=['bandingkan','zirah','bongkar','tur','dalam','benda','urai'].includes(a)","tiga=['bandingkan','zirah','bongkar','tur','dalam','benda','urai','pose','kuda'].includes(a)")
html=tk(html,'r=LAMA[r]??r;',"r=(LAMA[r]??r).replace(/^gerak\\//,'pose/');")
html=tk(html,'sebelum=rute;rute=r;',"if(mode==='pose')keluarG();sebelum=rute;rute=r;")
html=tk(html,"if(a==='urai')bukaUrai(b);","if(a==='urai')bukaUrai(b);if(a==='pose')bukaPose(b);if(a==='kuda')bukaPose(b,'_kuda');")
html=tk(html,'^(tur|bongkar|dalam)','^(tur|bongkar|dalam|pose|kuda)',0)
html=tk(html,"(mode==='pakai'||mode==='bongkar'),ulang","(mode==='pakai'||mode==='bongkar'||mode==='pose'),ulang")
html=tk(html,"['dalam',Z.dalam]]","['dalam',Z.dalam],['pose',DG[k]?.pose],['kuda',DG[k+'_kuda']?.pose]]")
html=tk(html,"$('m_dalam').onclick=","$('m_pose').onclick=()=>pergi('pose/'+kz);$('m_kuda').onclick=()=>pergi('kuda/'+kz);$('m_dalam').onclick=")
html=tk(html,'<button id="m_putar"','<button id="m_pose" hidden>Lihat posenya</button><button id="m_kuda" hidden>Lihat kuda perangnya</button><button id="m_putar"')
html=tk(html,'<div id="geser" hidden>','<div id="mkP" role="group" hidden></div><div id="zkP" role="group" hidden></div><div id="pilP" role="group" hidden></div><button id="acuan" hidden><img alt=""><span></span></button><div id="geser" hidden>')
html=tk(html,',()=>{why=false;menuju(i+1)}]:D.tur?',",()=>{why=false;menuju(i+1)}]:DG[kz]?.pose?[Dw('Lihat posenya','See the poses'),'mr',()=>pergi('pose/'+kz)]:D.tur?")
html=tk(html,'</style>','#mkP{position:fixed;z-index:2;right:12px;top:10px;display:flex;gap:4px}#mkP[hidden]{display:none}#mkP small{display:none;color:#d5e0f2;font-size:14px}#mkP button{min-width:46px;min-height:44px;padding:0 5px;border-radius:10px;border:3px solid transparent;background:#3d639f;color:#fff;font:inherit;font-weight:800;font-size:15px}#mkP button[aria-pressed=true]{background:#fff;color:var(--tua);border-color:var(--merah)}#zkP{position:fixed;z-index:2;left:12px;right:12px;top:62px;display:flex;flex-wrap:wrap;gap:6px}#zkP[hidden]{display:none}#zkP small{display:none;color:#d5e0f2;font-size:14px}#zkP button{flex:1;min-height:44px;padding:0 6px;border-radius:10px;border:3px solid transparent;background:#3d639f;color:#fff;font:inherit;font-weight:800;font-size:16px}#zkP button[aria-pressed=true]{background:#fff;color:var(--tua);border-color:var(--kuning)}#zkP .mzK{margin:0;padding:4px 10px;border-radius:8px;background:#ffe7b3;color:#5a3a00;font-size:14px;line-height:1.3;font-weight:700}@media(max-height:719px) and (max-width:899px) and (orientation:portrait){#zkP{top:58px}#zkP .mzK{position:fixed;left:12px;bottom:308px}}\n#pilP{display:flex;gap:8px;padding:0 16px 12px;overflow-x:auto;scrollbar-width:none;position:relative}#pilP button{flex:none;min-height:54px;padding:6px 14px;border-radius:14px;border:3px solid #3d639f;background:#3d639f;color:#fff;text-align:left;font:inherit;line-height:1.2}#pilP small{display:block;font-size:13px;color:#d5e0f2}#pilP span{font-weight:700;font-size:16px;white-space:nowrap}#pilP [aria-current]{background:#fff;color:var(--tua);border-color:var(--merah)}#pilP [aria-current] small{color:var(--redup)}\n#acuan{position:fixed;z-index:2;right:14px;top:70px;width:80px;padding:4px;border:0;border-radius:12px;background:#fff;color:var(--tua);font:600 13px/1.2 inherit;font-family:inherit}#acuan img{display:block;width:100%;height:84px;object-fit:cover;border-radius:9px}#acuan span{display:block;font-size:12px;white-space:nowrap;padding:4px 0 2px}#ls .gbr{list-style:none;margin-left:-1.1em}#ls .gbr img{display:block;width:100%;max-width:420px;border-radius:12px}#ls .gbr small{display:block;margin-top:6px;color:var(--redup)}\n@media(min-width:900px){#pilP{grid-area:2/2/3/3;align-self:end;flex-wrap:wrap;justify-content:center;padding:0 0 6px;overflow:visible}#mkP{left:36px;right:auto;top:132px;width:104px;flex-direction:column}#mkP small{display:block}#mkP button{text-align:left;padding:0 12px;font-size:16px}#zkP{left:36px;right:auto;top:318px;width:104px;flex-direction:column;flex-wrap:nowrap}#zkP small{display:block}#zkP button{flex:none;text-align:left;padding:0 12px}#zkP .kp{margin-top:8px}#acuan{right:auto;left:36px;top:150px;width:176px}#acuan img{height:190px}}\n@media(max-height:520px) and (orientation:landscape){#pilP{grid-area:2/1;padding-bottom:8px}#pilP button{min-height:46px;padding:3px 12px}#mkP{right:auto;left:210px;top:8px}#zkP{left:14px;right:auto;top:62px;gap:3px;width:104px;flex-direction:column;flex-wrap:nowrap}#zkP button{flex:none;min-height:38px}#acuan{right:auto;left:14px;top:64px;width:76px}#acuan img{height:76px}}\n</style>')
html=tk(html,"else kontrol.target.set(0,(b.max.y+b.min.y)/2,0);","else{const g=mode==='pose'?poseK().ps??[0,0]:[0,0];kontrol.target.set(g[0],(b.max.y+b.min.y)/2,g[1])}")
# tukar bagian
html=tk(html,"(BV[a.zirah]?.[n.name]??B[n.name])());c.side=THREE.DoubleSide;return c}","(BV[a.zirah]?.[n.name]??B[n.name])());c.side=THREE.DoubleSide;return usangBenda(c,n,a.zirah)}")
html=tk(html,"bh1.set(n.material,c)}n.material=c}","bh1.set(n.material,c);usangBenda(c,n,a.zirah)}n.material=c}")
html=tk(html,"// ==== lihat dari dalam ====",open('src/tukar.js').read()+"\n// ==== lihat dari dalam ====")
html=tk(html,"if(mode==='pose'){bidik();tulis();return}","if(mode==='pose'){bidik();tulis();return}if(mode==='tukar'){tataTk();bidik();tulis();return}")
html=tk(html,"if(mode==='pose'){const q=poseK(),[r,c]=q","if(mode==='tukar'){const [r,c]=ruangTk();return b.set(new V3(-r,o.j.alas-.06,-.15),new V3(r,c,.15))}if(mode==='pose'){const q=poseK(),[r,c]=q")
html=tk(html,"tanpa,jalan,benda?.ukuran,iP]","tanpa,jalan,benda?.ukuran,iP,mode==='tukar'?tkT+Object.values(tkS):'']")
html=tk(html,"  if(mode==='pose')return tulisP();","  if(mode==='pose')return tulisP();if(mode==='tukar')return tulisTk();")
html=tk(html,"if(mode==='pose')return bukaSumber();","if(mode==='pose'||mode==='tukar')return bukaSumber();")
html=tk(html,"mode==='pose'?sumberG():daftarSumber)","mode==='pose'?sumberG():mode==='tukar'?sumberTk():daftarSumber)")
html=tk(html,"function ketuk(cx,cy){if(didalam||mode==='pose'||","function ketuk(cx,cy){if(didalam||mode==='pose'||mode==='tukar'||")
html=tk(html,"'tur','dalam','benda','urai','pose','kuda'].includes(a)||a==='pose'&&!DG[b]?.pose||a==='kuda'&&!DG[b+'_kuda']?.pose||","'tur','dalam','benda','urai','pose','tukar','kuda'].includes(a)||a==='pose'&&!DG[b]?.pose||a==='kuda'&&!DG[b+'_kuda']?.pose||a==='tukar'&&!TKA[b]||")
html=tk(html,"tiga=['bandingkan','zirah','bongkar','tur','dalam','benda','urai','pose','kuda'].includes(a)","tiga=['bandingkan','zirah','bongkar','tur','dalam','benda','urai','pose','tukar','kuda'].includes(a)")
html=tk(html,"if(a==='pose')bukaPose(b);","if(a==='pose')bukaPose(b);if(a==='tukar')bukaTukar(b);")
html=tk(html,"if(m!=='pose')$('pilP').hidden=$('acuan').hidden=true;","if(m!=='pose')$('pilP').hidden=$('acuan').hidden=$('zkP').hidden=$('mkP').hidden=true;if(m==='tukar')$('slot').replaceChildren(),slotKe=-1;")
html=tk(html,"$('slot').hidden=!p;","$('slot').hidden=!p&&m!=='tukar';")
html=tk(html,"m==='urai'||m==='pose'||m==='dalam'?' sedang'","m==='urai'||m==='pose'||m==='dalam'?' sedang':m==='tukar'?' tinggi'")
html=tk(html,"mode==='pose'?142:0:0)","mode==='pose'?subK?204:142:mode==='tukar'?96:0:0)")
html=tk(html,"tur:'peta',bongkar:'peta'","tukar:'peta',tur:'peta',bongkar:'peta'")
html=tk(html,"function tandaiVersi(){","{const b=el('button','tk',Dw('Tukar','Swap'));b.id='tkV';b.title=Dw('Tukar bagian','Swap parts');b.onclick=()=>pergi('tukar/'+(TKA[kz]?kz:'templar'));$('versi').append(b);const h=el('button','tk',Dw('Kuda','Horse'));h.id='kdV';h.title=Dw('Kuda perang','Warhorse');h.onclick=()=>pergi('kuda/'+kz);$('versi').append(h)}\nfunction tandaiVersi(){$('kdV').hidden=!DG[kz+'_kuda']?.pose;$('m_kuda').textContent=kz==='turkopol'?Dw('Lihat ia di atas kuda','See him on horseback'):Dw('Lihat kuda perangnya','See his warhorse');")
html=tk(html,"for(const b of $('versi').children)b.ariaPressed","0;$('tkV').hidden=!TKA[kz];if(mode==='pakai'&&kz==='turkopol'){$('versi').hidden=false}for(const b of $('versi').querySelectorAll('[data-v]'))b.hidden=!vs?.some(([v])=>v===b.dataset.v);if(p)for(const b of $('versi').querySelectorAll('[data-v]'))b.ariaPressed")
html=tk(html,"$('o_x').textContent=KET[versiT].x;","$('o_x').textContent=KET[versiT].x;$('o_tukar').href='#'+($('o_tukar').dataset.ke='tukar/'+(TKA[versiT]?versiT:'templar'));")
html=tk(html,"<h2>Pilih masanya</h2>",'<div class="jdT"><h2>Pilih masanya</h2><a id="o_tukar" href="#tukar/templar" data-ke="tukar/templar">Tukar bagian</a></div><p class="kdO"><a id="o_kuda" href="#kuda/templar" data-ke="kuda/templar">Lihat kuda perang Templar</a></p>')
html=tk(html,"</style>","#slot button{position:relative}#slot .tak{position:absolute;right:-3px;top:-3px;width:22px;height:22px;border-radius:50%;background:var(--kuning);color:#1c2f52;font:800 15px/22px inherit;font-style:normal;text-align:center}#slot .kosongT{width:34px;height:34px;color:#8a97ad}.cocok{margin:0 0 8px;padding:7px 11px;border-radius:10px;font-size:16px;line-height:1.35;background:#dff1e2;color:#17452a}.cocok[data-ok='0']{background:#ffe7b3;color:#5a3a00}body[data-mode=tukar] #slot{order:1}body[data-mode=tukar] #lembar{order:2}@media(max-width:899px) and (min-height:700px){body[data-mode=tukar] #lembar{height:326px}}@media(max-height:520px) and (orientation:landscape){body[data-mode=tukar] #ruang{grid-template-rows:minmax(0,1fr) auto auto}body[data-mode=tukar] #slot{grid-area:3/1}body[data-mode=tukar] #lembar{grid-area:1/2/4/3}body[data-mode=tukar] #slot button{width:48px;height:48px}body[data-mode=tukar] #slot .at{width:36px;height:36px}}@media(min-width:900px){body[data-mode=tukar] #pilP{flex-wrap:nowrap;gap:6px}body[data-mode=tukar] #pilP button{padding:5px 9px}body[data-mode=tukar] #pilP span{font-size:15px}}@media(max-width:400px){.masa button{font-size:14px!important;letter-spacing:-.02em}}@media(max-width:374px){.masa button{font-size:12.5px!important}}.jdT{display:flex;justify-content:space-between;align-items:center;gap:12px}.kdO{margin:0 0 6px}#versi [hidden]{display:none}.jdT a,.kdO a{font-weight:700;text-decoration:underline;padding:8px 0;color:inherit}</style>")
html=tk(html,"self.__p={","self.__p={tkS:()=>tkS,tk:async(s,az,e,y,h,x=0,N=520)=>{Object.assign(tkS,s);await isiTk(rute);const k=new THREE.PerspectiveCamera(28,1,.02,60),d=h/2/Math.tan(k.fov*Math.PI/360),q=new V3(x,y,0);k.position.setFromSphericalCoords(d,Math.PI/2-e,az).add(q);k.lookAt(q);return foto(k,N,N)},")
html=tk(html,"function ketuk(cx,cy){if(didalam||mode==='pose'||","function ketuk(cx,cy){if(mode==='pose')return ketukP(cx,cy);if(didalam||")
html=tk(html,"tombol([Dw('Tutup penjelasan','Close'),'gr',()=>hapusPilih()]);return}\n","tombol([Dw('Tutup penjelasan','Close'),'gr',()=>hapusPilih()]);if(mode==='pose'&&b.s?.length){$('why').hidden=false;$('why').textContent=Dw('Sumber','Sources')}return}\n") if "tombol([Dw('Tutup penjelasan','Close'),'gr',()=>hapusPilih()]);return}\n" in html else tk(html,"tombol(['Tutup penjelasan','gr',()=>hapusPilih()]);return}","tombol(['Tutup penjelasan','gr',()=>hapusPilih()]);if(mode==='pose'&&b.s?.length){$('why').hidden=false;$('why').textContent=Dw('Sumber','Sources')}return}")
html=tk(html,"function arahkan(){$('petunjuk').hidden=pernahKetuk||mode!=='pakai'||t<.99}","function arahkan(){const kd=mode==='pose'&&subK&&iP===0;$('petunjuk').textContent=kd?Dw('Ketuk kudanya untuk tahu alasannya','Tap the horse to learn why'):Dw('Ketuk zirahnya untuk tahu alasannya','Tap the armour to learn why');$('petunjuk').hidden=pernahKetuk||!(mode==='pakai'&&t>=.99||kd)}")
html=tk(html,"// ==== lihat dari dalam ====",open('src/susunan.js').read()+"\n// ==== lihat dari dalam ====");html=tk(html,"</style>",open('src/susunan.css').read()+"</style>")
import bahasa;html=bahasa.terjemahkan(html)
open('page/index.html','w',newline='\n').write(html);print(len(html))
