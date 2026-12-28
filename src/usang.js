// ==== bekas pakai: goresan, penyok, karat tipis, debu, noda, dan lumpur, dihitung di permukaan tanpa mengubah bentuk ====
// seberapa lusuh tiap zirah, 0 sampai 1, diatur di src/tampilan.json
const LUSUH=/*LUSUH*/{},usTetap={value:1},usNilai={},usU=k=>usNilai[k]??={value:LUSUH[k]??0},sudahU=new WeakMap();
const US_ALAT=`varying vec3 vU;varying vec3 vUn;uniform sampler2D uUa,uUn;uniform float uUs,uUh,uUl;float usR=0.,usM=0.;vec3 usN=vec3(0.);
float usH(float a,float b,float x){return smoothstep(a,b,x);}
vec3 usB(){vec3 b=pow(abs(normalize(vUn)),vec3(5.));return b/(b.x+b.y+b.z);}
vec3 usA(vec3 b,vec3 p){return texture2D(uUa,p.zy).rgb*b.x+texture2D(uUa,p.xz).rgb*b.y+texture2D(uUa,p.xy).rgb*b.z;}
vec3 usP(vec3 b,vec3 p,float h){vec2 x=texture2D(uUn,p.zy,h).xy*2.-1.,y=texture2D(uUn,p.xz,h).xy*2.-1.,z=texture2D(uUn,p.xy,h).xy*2.-1.;return vec3(0.,x.y,x.x)*b.x+vec3(y.x,0.,y.y)*b.y+vec3(z.x,z.y,0.)*b.z;}`;
// c = warna (linear), l = noda lebar, k = noda sedang dan goresan, g = lumpur dari lantai
const US_AWAL=`{vec3 c=diffuseColor.rgb,b=usB(),l=usA(b,vU*1.15+.37),k=usA(b,vU*4.3);float tg=vU.y-uUl,g=usH(.62,.0,tg+(l.r-.5)*.42+(k.r-.5)*.16);`;
const US_AKHIR=`diffuseColor.rgb=mix(diffuseColor.rgb,c,uUs);}`;
const US_={
kain:`
 float tl=usH(.02,.0,vU.y-uUh);if(uUs>.6&&vU.y-uUh<.0135*k.g*k.g+.012*usH(.62,.9,usA(b,vU*vec3(9.,2.2,9.)).g))discard;
 float t=max(c.r,max(c.g,c.b)),pt=usH(.06,.34,t);vec3 db=vec3(.30,.215,.13),f=usA(b,vU*vec3(3.1,.75,3.1)+.6);
 c*=mix(vec3(1.),vec3(.84,.74,.56),pt*(.35+.65*f.r));                                   // menguning, tidak pernah putih bersih
 c=mix(c,db*(.75+.5*k.g),(.08+.34*usH(.30,1.,l.r*.6+f.r*.4))*mix(.42,.9,pt));           // debu jalan
 float q=l.r*.6+k.r*.4,ns=usH(.60,.80,q),tp=usH(.675,.69,q)*(1.-usH(.69,.735,q))*usH(.35,.7,f.r);c*=1.-pt*(.14*ns+.17*tp); // noda air dengan tepi lebih gelap
 float ks=usH(.62,.92,k.r)*usH(.25,.8,k.g)*usH(.35,.8,f.r);c*=1.-.42*ks*pt;              // jelaga dan minyak
 float kr=usH(-.32,-.16,vU.y)*usH(.15,.8,k.r*.7+.4*k.g)*(1.-usH(.0,.10,vU.y))*step(-90.,uUl);c=mix(c,c*vec3(.46,.37,.28),kr*.62*pt);  // gesekan rantai di leher dan bahu
 float gm=usH(.86,.20,tg+(f.r-.5)*.50+(k.r-.5)*.22);c=mix(c,vec3(.135,.086,.048)*(.65+.7*k.g),gm*(.46+.46*k.g));   // lumpur kering
 float pc=usH(.80,.87,usA(b,vU*7.7).g*.5+k.g*.5)*usH(.95,.25,tg);c=mix(c,vec3(.10,.063,.036),pc*.7);
 c=mix(c,c*vec3(.62,.52,.42),tl*.7);usN=usP(b,vU*3.1,4.)*.75;usR=.03;`,
rantai:`
 float kt=usH(.46,.80,l.r*.55+k.r*.45)*(.35+.65*k.g);vec3 sm=usA(b,vU*13.);kt=max(kt*.75,usH(.86,.95,sm.g)*.5*usH(.3,.7,l.r));
 c*=mix(vec3(.80,.77,.72),vec3(.52,.47,.41),usH(.25,.9,k.r*.5+l.r*.5));                    // minyak bercampur debu
 c=mix(c,vec3(.215,.088,.036)*(.6+.8*k.g),kt*.50);usM=-.55*kt;usR=.10+.30*kt;
 float gk=usH(.42,.95,g*.78+(k.r-.5)*.40+(sm.g-.5)*.42)*usH(.75,.0,tg);c=mix(c,vec3(.115,.074,.042)*(.6+.8*k.g),gk*.62);usM-=.6*gk;usR+=.35*gk;`,
besi:`
 vec3 s=usA(b,vU*vec3(6.,.85,6.)+.21),h=usA(b,vU*9.7+.53);float gr=max(k.b,h.b*.8),gd=usH(.40,.85,l.r*.4+k.r*.35+s.r*.25);
 c*=mix(vec3(.90,.89,.87),vec3(.50,.45,.39),gd);c*=1.-.22*usH(.5,.95,s.r)*k.g;
 float kt=usH(.70,.80,k.g*.42+k.r*.33+s.r*.25)*.9;kt=max(kt,usH(.93,.985,h.g)*.7*usH(.35,.7,k.r));
 c=mix(c,vec3(.23,.092,.036)*(.55+.9*h.g),kt*.68);usM=-.62*kt-.10*gd;usR=.06+.26*gd*(.5+.5*k.g)+.35*kt;
 c=mix(c,vec3(.125,.080,.045),usH(.45,.95,g*.8+(k.g-.5)*.5)*.65);usM-=.45*usH(.45,.95,g*.8+(k.g-.5)*.5);c=mix(c,min(c*1.7+.05,vec3(.92)),gr*.55*(1.-kt));usR-=gr*.10;
 usN=usP(b,vU*4.3,3.5)*.62+usP(b,vU*7.1+.53,0.)*.13;`,
kulit:`
 vec3 h=usA(b,vU*11.+.13);float a=usH(.45,.85,k.r*.5+h.r*.5);c*=mix(1.12,.55,usH(.3,.9,k.g*.5+h.g*.5));
 c=mix(c,vec3(.34,.215,.12),a*.14);c=mix(c,c*2.1+.02,max(k.b,h.b)*.55);c=mix(c,vec3(.24,.17,.105),.05+.12*l.r*k.g);c*=1.-.35*usH(.45,.9,h.r)*k.g;
 c=mix(c,vec3(.125,.080,.045),g*.55);usR=.10+.18*k.g;usN=usP(b,vU*11.+.13,1.)*.5;`,
kayu:`
 vec3 s=usA(b,vU*vec3(14.,1.4,14.));c*=mix(1.02,.46,usH(.3,.95,k.r*.5+s.r*.5));c=mix(c,vec3(.10,.065,.04),k.b*.6);c*=1.-.3*usH(.6,.95,k.g)*l.r;c=mix(c,vec3(.125,.080,.045),g*.5);usR=.05;usN=usP(b,vU*4.3,1.)*.35;`,
cat:`
 c*=mix(1.,.86,usH(.4,.9,k.r));usR=.02+.16*k.g+.12*l.r;usN=usP(b,vU*4.3,2.5)*.40;`,
bulu:`
 c=mix(c,vec3(.25,.18,.11),(.05+.13*usH(.5,.95,l.r))*(.6+.4*k.g));c=mix(c,vec3(.125,.080,.045)*(.7+.6*k.g),usH(.62,.0,tg+(l.r-.5)*.40+(k.r-.5)*.2)*.60);usR=.12*g;`};
// jenis bahan ditebak dari tekstur dan kilapnya, jadi tiap paket tidak perlu mendaftar sendiri
function jenisUsang(m,n){if(/manekin|tubuh|tangan$|janggut|braies|mata/.test(n))return null;const tk=m.userData.tk;if(tk==='rantai')return 'rantai';if(m.metalness>.5)return 'besi';if(/kayu|papan|gagangp|tanduk|punggung|perisai_belakang|busur/.test(n))return 'kayu';if(m.map)return 'cat';if(tk==='tenun'||tk==='gambeson'||tk==='kain'&&!/kulit/.test(n))return 'kain';return 'kulit'}
function usang(m,jenis,{v=usTetap,hem=-99,lantai=-99,atr='position'}={}){if(!jenis||sudahU.has(m))return m;const asal=m.onBeforeCompile,kunci=m.customProgramCacheKey.call(m),u={uUa:{value:tex('usang.jpg')},uUn:{value:tex('usang_n.jpg')},uUs:v,uUh:{value:hem},uUl:{value:lantai}};sudahU.set(m,u);
  m.onBeforeCompile=(s,r)=>{asal.call(m,s,r);Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vU;varying vec3 vUn;').replace('#include <begin_vertex>',`#include <begin_vertex>\nvU=${atr};vUn=normal;`);
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+US_ALAT).replace('#include <roughnessmap_fragment>',US_AWAL+US_[jenis]+US_AKHIR+'\n#include <roughnessmap_fragment>')
     .replace('#include <emissivemap_fragment>',`roughnessFactor=clamp(roughnessFactor+usR*uUs,.05,1.);metalnessFactor=clamp(metalnessFactor+usM*uUs,0.,1.);{vec3 q=usN-vUn*dot(usN,vUn);normal=normalize(normal+normalMatrix*q*uUs*(gl_FrontFacing?1.:-1.));}\n#include <emissivemap_fragment>`);
    if(!/uniform mat3 normalMatrix/.test(s.fragmentShader))s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform mat3 normalMatrix;')};
  m.customProgramCacheKey=()=>'us'+jenis+atr+'|'+kunci;m.needsUpdate=true;return m}
// satu zirah: tinggi lantai dan ujung kain diukur dari jala yang memakai bahan itu
function usangkan(o,k){const v=o.usang={value:LUSUH[k]??0},M=new Map(),kaku=new Set(['pedang','sarung','perisai',...Object.keys(o.j.benda??{})]),helm=new Set(o.bag),lepas=n=>helm.has(n)||kaku.has(n.name.split('__')[0])||/^(pedang|sarung|perisai)_(?!tangan)/.test(n.name);
  o.g.traverse(n=>{if(!n.isMesh||n===o.d)return;const m=n.material,g=n.geometry;g.boundingBox??g.computeBoundingBox();const y=g.boundingBox.min.y,q=M.get(m)??{y:99,n:n.name,kaku:lepas(n)};q.y=Math.min(q.y,y);M.set(m,q)});
  for(const [m,q] of M){const j=jenisUsang(m,q.n);usang(m,j,{v,hem:j==='kain'&&q.y<-1&&!/pinggir|lis/.test(q.n)?q.y:-99,lantai:q.kaku?-99:o.j.alas??-1.65})}}
// benda yang ditampilkan sendiri memakai bahan baru, jadi bekas pakainya dipasang ulang dengan ukuran yang sama
const usangBenda=(m,n,k,atr)=>{if(!LUSUH[k])return m;const q=sudahU.get(n.material);return usang(m,jenisUsang(m,n.name),{v:usU(k),hem:q?.uUh.value??-99,lantai:q?.uUl.value??-99,atr})};
// kuda dan perlengkapannya: lumpur di kaki, debu di bulu, kulit pelana yang aus
function usangKuda(G){let y=99;for(const n of G.children)if(n.name==='tapal'||n.name==='kuku'){n.geometry.computeBoundingBox();y=Math.min(y,n.geometry.boundingBox.min.y)}
  for(const n of G.children){const j=n.name==='mata'?null:/^(kuda|kuku|rambut)$/.test(n.name)?'bulu':n.name==='alas'?'kain':n.material.metalness>.5?'besi':'kulit';usang(n.material,j,{lantai:y})}return Promise.all(tunggu)}
