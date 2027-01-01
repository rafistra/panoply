import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import bagianGabung from '../generated/merged-parts.json';
import RINGKAS from '../generated/armours.json';
import USANG from '../data/wear.json';
import {aksi} from '../actions.js';
import {u_Z,helmAsal,u_helmAsal,u_org,u_mode,u_t,u_tuju,u_jarak,u_zum,u_dekat,u_kotor} from '../state.js';
import {V3,BHS,Dw,muatKamus,daftarkan,scene,berbayang,HPr,LODR,tunggu,tex,bahan,B,S_,ubin,buka64,tambahan} from './base.js';

// ==== bekas pakai: goresan, penyok, karat tipis, debu, noda, dan lumpur, dihitung di permukaan tanpa mengubah bentuk ====
// seberapa lusuh tiap zirah, 0 sampai 1, diatur di web/src/data/wear.json: lusuh, karat, dan kain
const {lusuh:LUSUH,karat:KARAT,kain:KAINU}=USANG,setelUs=(v,k)=>{v.value=LUSUH[k]??0;(v.karat??={value:1}).value=KARAT[k]??1;(v.kain??={value:1}).value=v.value*(KAINU[k]??1);(v.tangan??={value:0}).value=k==='ksatria'?1:0;return v},usTetap={value:1},usNilai={},usU=k=>usNilai[k]??=setelUs({},k),sudahU=new WeakMap();
const US_ALAT=`varying vec3 vU;varying vec3 vUn;uniform sampler2D uUa,uUn;uniform float uUs,uUh,uUl,uUk;float usR=0.,usM=0.;vec3 usN=vec3(0.);
float usH(float a,float b,float x){return smoothstep(a,b,x);}
${HPr?LODR.replaceAll('lodR','lodU').replaceAll('sisiR','sisiU')+`vec3 usB(){vec3 b=pow(abs(normalize(vUn)),vec3(5.));return sisiU(b/(b.x+b.y+b.z));}
vec3 usA(vec3 b,vec3 p){float d=lodU(p);vec3 r=vec3(0.);if(b.x>0.)r+=textureLod(uUa,p.zy,d).rgb*b.x;if(b.y>0.)r+=textureLod(uUa,p.xz,d).rgb*b.y;if(b.z>0.)r+=textureLod(uUa,p.xy,d).rgb*b.z;return r;}
vec3 usP(vec3 b,vec3 p,float h){float d=lodU(p)+h;vec3 r=vec3(0.);if(b.x>0.){vec2 x=textureLod(uUn,p.zy,d).xy*2.-1.;r+=vec3(0.,x.y,x.x)*b.x;}if(b.y>0.){vec2 y=textureLod(uUn,p.xz,d).xy*2.-1.;r+=vec3(y.x,0.,y.y)*b.y;}if(b.z>0.){vec2 z=textureLod(uUn,p.xy,d).xy*2.-1.;r+=vec3(z.x,z.y,0.)*b.z;}return r;}`:`vec3 usB(){vec3 b=pow(abs(normalize(vUn)),vec3(5.));return b/(b.x+b.y+b.z);}
vec3 usA(vec3 b,vec3 p){return texture2D(uUa,p.zy).rgb*b.x+texture2D(uUa,p.xz).rgb*b.y+texture2D(uUa,p.xy).rgb*b.z;}
vec3 usP(vec3 b,vec3 p,float h){vec2 x=texture2D(uUn,p.zy,h).xy*2.-1.,y=texture2D(uUn,p.xz,h).xy*2.-1.,z=texture2D(uUn,p.xy,h).xy*2.-1.;return vec3(0.,x.y,x.x)*b.x+vec3(y.x,0.,y.y)*b.y+vec3(z.x,z.y,0.)*b.z;}`}`;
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
 kt*=uUk;c*=mix(vec3(.80,.77,.72),vec3(.52,.47,.41),usH(.25,.9,k.r*.5+l.r*.5));                    // minyak bercampur debu
 c=mix(c,vec3(.215,.088,.036)*(.6+.8*k.g),kt*.50);usM=-.55*kt;usR=.10+.30*kt;
 float gk=usH(.42,.95,g*.78+(k.r-.5)*.40+(sm.g-.5)*.42)*usH(.75,.0,tg);c=mix(c,vec3(.115,.074,.042)*(.6+.8*k.g),gk*.62);usM-=.6*gk;usR+=.35*gk;`,
besi:`
 vec3 s=usA(b,vU*vec3(6.,.85,6.)+.21),h=usA(b,vU*9.7+.53);float gr=max(k.b,h.b*.8),gd=usH(.40,.85,l.r*.4+k.r*.35+s.r*.25);
 c*=mix(vec3(.90,.89,.87),vec3(.50,.45,.39),gd);c*=1.-.22*usH(.5,.95,s.r)*k.g;
 float kt=usH(.70,.80,k.g*.42+k.r*.33+s.r*.25)*.9;kt=max(kt,usH(.93,.985,h.g)*.7*usH(.35,.7,k.r));
 kt*=uUk>.99?1.:uUk*(1.-usH(.08,.25,c.r-c.b));c=mix(c,vec3(.23,.092,.036)*(.55+.9*h.g),kt*.68);usM=-.62*kt-.10*gd;usR=.06+.26*gd*(.5+.5*k.g)+.35*kt;
 c=mix(c,vec3(.125,.080,.045),usH(.45,.95,g*.8+(k.g-.5)*.5)*.65);usM-=.45*usH(.45,.95,g*.8+(k.g-.5)*.5);c=mix(c,min(c*1.7+.05,vec3(.92)),gr*.55*(1.-kt));usR-=gr*.10;
 usN=usP(b,vU*4.3,3.5)*.62+usP(b,vU*7.1+.53,0.)*.13;`,
pelat:`
 vec3 s=usA(b,vU*vec3(5.,.8,5.)+.21),h=usA(b,vU*8.3+.53),m=usA(b,vU*2.35+.11);float gr=max(k.b,max(h.b,m.b)*.9),gd=usH(.34,.80,l.r*.45+k.r*.30+s.r*.25);
 c=mix(c,min(c,vec3(.36)),.88);c*=mix(vec3(1.,.985,.955),vec3(.50,.465,.42),gd);c*=1.-.30*usH(.5,.95,s.r)*k.g;   // besi kusam, minyak dan debu
 float kt=usH(.765,.85,k.g*.42+k.r*.30+m.r*.28)*.8;kt=max(kt,usH(.94,.99,h.g)*.7*usH(.42,.74,k.r));kt*=.45+.55*usH(.45,.80,l.r);
 float hl=.7*usH(.62,.80,k.g*.42+k.r*.30+m.r*.28);c=mix(c,c*vec3(.86,.70,.55),hl*.55);usM=-.10*hl-.10*gd;     // bayang cokelat di sekitar karat
 c=mix(c,vec3(.112,.043,.018)*(.45+1.1*h.g),kt*.86);usM-=.95*kt;usR=.04+.20*gd*(.5+.5*k.g)+.10*hl+.40*kt;    // bercak karat
 float lp=usH(.45,.95,g*.8+(k.g-.5)*.5);c=mix(c,vec3(.125,.080,.045),lp*.6);usM-=.45*lp;                    // lumpur di kaki
 c=mix(c,min(c*1.9+.05,vec3(.80)),gr*.42*(1.-kt));usR-=gr*.10;                                               // baret yang memantul terang
 usN=usP(b,vU*3.1,3.2)*.85+usP(b,vU*8.3+.53,0.)*.24;`,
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
US_.rantaiT=US_.rantai;
// cat perisai yang sudah lama dipakai: kusam, tergores, terkelupas kecil sampai ke kayu
US_.catL=`
 vec3 h=usA(b,vU*9.1+.31),m=usA(b,vU*2.6+.17);float gr=max(k.b,max(h.b*.8,m.b)),kt=usH(.34,.82,l.r*.45+k.r*.30+m.r*.25);
 c*=mix(vec3(.97,.955,.92),vec3(.66,.60,.51),kt);c=mix(c,vec3(.17,.12,.07),.10+.16*usH(.55,.95,m.r)*k.g);
 float kl=usH(.80,.86,k.g*.45+h.g*.30+m.g*.25);c=mix(c,vec3(.24,.165,.095)*(.6+.7*h.r),kl*.85);
 c=mix(c,mix(c*.55,vec3(.40,.31,.20),.5),gr*.32);usR=.10+.22*kt+.15*kl;usN=usP(b,vU*4.3,2.)*.45+usP(b,vU*9.1+.31,0.)*.25;`;
US_.jpPernis=`
 vec3 h=usA(b,vU*8.3+.53),m=usA(b,vU*2.35+.11);float gr=max(k.b,max(h.b,m.b)*.9),kt=usH(.36,.84,l.r*.45+k.r*.30+m.r*.25);
 c=mix(c,vec3(.060,.049,.037),.10+.38*kt);float kl=usH(.80,.86,k.g*.45+h.g*.30+m.g*.25);c=mix(c,vec3(.085,.034,.016)*(.6+.9*h.r),kl*.85);
 c=mix(c,vec3(.17,.15,.125),gr*.34*(1.-kl));c=mix(c,vec3(.125,.080,.045),g*.26);usR=.07+.26*kt+.30*kl-.03*gr;usM=-.25*kl;usN=usP(b,vU*4.3,2.5)*.40+usP(b,vU*8.3+.53,0.)*.16;`;
US_.jpSane=`
 vec3 h=usA(b,vU*9.7+.53),m=usA(b,vU*2.35+.11);float tl=usH(.055,.15,max(c.r,max(c.g,c.b))),kt=usH(.34,.84,l.r*.45+k.r*.30+m.r*.25),gr=max(k.b,h.b*.8),kl=usH(.79,.86,k.g*.45+h.g*.30+m.g*.25);
 float t=dot(c,vec3(.30,.55,.15));vec3 s=mix(c,vec3(t)*vec3(1.55,1.12,.80),.12+.24*kt)*mix(1.,.74,usH(.35,.9,k.r*.6+h.r*.4));s=mix(s,vec3(.27,.20,.125),.05+.13*kt*k.g);s=mix(s,s*1.45+vec3(.035,.02,.012),usH(.80,.95,h.g)*.5);
 vec3 p=mix(c,vec3(.055,.045,.034),.10+.36*kt);p=mix(p,vec3(.085,.036,.018)*(.6+.9*h.r),kl*.75);p=mix(p,vec3(.15,.13,.11),gr*.28);
 c=mix(p,s,tl);usR=mix(.06+.24*kt+.25*kl,.03,tl);usN=usP(b,vU*4.3,2.5)*.28;`;
US_.jpEmas=`
 vec3 h=usA(b,vU*9.7+.53),m=usA(b,vU*2.6+.17);float gd=usH(.32,.82,l.r*.40+k.r*.35+m.r*.25),kl=usH(.74,.86,k.g*.45+h.g*.30+m.g*.25),gr=max(k.b,h.b*.8);
 c*=mix(vec3(.86,.83,.78),vec3(.40,.345,.27),gd);c=mix(c,vec3(.23,.095,.042)*(.6+.8*h.r),kl*.60);c=mix(c,c*1.6+.03,gr*.35);usR=.10+.20*gd+.12*kl;usM=-.18*gd-.10*kl;usN=usP(b,vU*8.3+.53,0.)*.16;`;
US_.jpKulit=`
 vec3 h=usA(b,vU*9.1+.31),m=usA(b,vU*2.6+.17);float kt=usH(.34,.84,l.r*.45+k.r*.30+m.r*.25),kl=usH(.76,.88,k.g*.45+h.g*.30+m.g*.25),gr=max(k.b,h.b*.8);
 c*=mix(vec3(.93,.88,.78),vec3(.56,.47,.35),kt);c=mix(c,vec3(.33,.225,.125)*(.75+.5*h.r),.06+.55*kl);c=mix(c,c*.52,gr*.45);usR=.06+.10*k.g;usN=usP(b,vU*4.3,2.)*.40+usP(b,vU*9.1+.31,0.)*.18;`;
US_.jpTali=`
 vec3 h=usA(b,vU*11.+.13);float kt=usH(.30,.85,l.r*.5+k.r*.5),t=dot(c,vec3(.30,.55,.15));c=mix(c,vec3(t)*vec3(1.5,1.12,.80),.10+.22*kt);c*=mix(1.,.62,usH(.35,.9,k.r*.6+h.r*.4));
 c=mix(c,vec3(.27,.20,.125),.05+.12*kt*k.g);usR=.08;usN=usP(b,vU*11.+.13,1.)*.35;`;
US_.jpKain=`
 float kt=usH(.30,.95,l.r*.6+k.r*.4),t=max(c.r,max(c.g,c.b));c=mix(c,vec3(.30,.215,.13)*(.75+.5*k.g),(.035+.11*kt)*mix(.55,1.,usH(.06,.34,t)));
 c*=mix(1.,.80,usH(.5,.9,k.r)*k.g);float gm=usH(.62,.10,tg+(l.r-.5)*.40+(k.r-.5)*.22);c=mix(c,vec3(.135,.086,.048)*(.65+.7*k.g),gm*(.14+.22*k.g));usR=.03;`;
const JP_={kain:'jpKain',kerah:'jpKain',besi:'jpPernis',sane:'jpSane',emas:'jpEmas',egawa:'jpKulit',tali:'jpTali',putih:'jpTali',bulu_panah:'jpTali',sutra:'jpKain',bambu:'kayu',rotan:'kayu',baja:'besi',bulu:'bulu'},MJ_={katun:'jpKain',tenun:'jpKain',sabuk:'jpKain',nila:'jpKain',rumbai:'jpTali',tali:'jpTali',emas:'jpEmas',pamor:'besi',kayu:'kayu',tanduk:'kayu',rotan:'kayu',tali_perisai:'kulit',lilit:'kulit',kulit_tali:'kulit',lontar:'jpKulit',kerang:'cat',lempeng:'kulit',lidah:'kulit',tepi:'kulit',kulit:'kulit',rambut:null},MM_={linen:'jpKain',lapis:'jpKain',tiraz:'jpKain',merah:'jpTali',tali:'jpTali',putih:'jpTali',bulu_panah:'jpTali',kuning:'jpKulit',kulit:'kulit',tali_kulit:'kulit',hitam:'jpKulit',emas:'jpEmas',kuninglah:'jpEmas',pita:'jpEmas',rantai:'rantai',jawshan:'besi',baja:'besi',tanduk:'kayu',bambu:'kayu',turs:'catL'},MG_={sutra:'jpKain',wol:'jpKain',kempa:'jpKain',kempa_topi:'jpKain',sutra_biru:'jpKain',sutra_panel:'jpKain',sutra_kuning:'jpKain',brokat:'jpKain',lapisan:null,kulit_bot:'kulit',sabuk_kulit:'kulit',kulit_gagang:'kulit',kulit_sarung:'kulit',kulit_wadah:'kulit',lamelar:'besi',baja:'besi',baja_gelap:'besi',perunggu:'jpEmas',pita:'jpEmas',bis:'jpTali',tali_merah:'jpTali',kulit_kayu:'kayu',lak_merah:'kayu'},PN_={wol:'jpKain',linen:'jpKain',lapis:'jpKain',bis:'jpKain',tali:'jpTali',rami:'jpTali',kulit:'kulit',sol:'kulit',tali_kulit:'kulit',besi:'besi',baja:'besi',kayu:'kayu',kayupanah:'kayu',kulitkayu:'kayu',tanduk:'kayu'},NR_={wolhose:'jpKain',wol:'jpKain',linen:'jpKain',pinggir:'jpKain',lapis:'jpKain',lilit:'jpKain',bantal:'jpKain',benang:'jpTali',kulitsepatu:'kulit',sol:'kulit',pita:'kulit',tali_kulit:'kulit',gagang:'kulit',kulitsarung:'kulit',kulit:'kulit',tepi:'kulit',perunggu:'jpEmas',rantai:'rantai',besi:'besi',baja:'besi',muka:'catL',papan:'kayu',kayu:'kayu'},RI_={rantai:'rantai',lapis:'jpKain',linen:'jpKain',samit:'jpKain',wolmerah:'jpKain',sutra:'jpKain',sutra2:'jpKain',kainbiru:'jpKain',jambul:'jpKain',tali_kulit:'kulit',kulit:'kulit',tali:'kulit',emas:'jpEmas',emas2:'jpEmas',bis:'jpEmas',kawat:'jpEmas',perak:'jpEmas',sisik:'jpEmas',muka:'catL',helm:'besi',paku:'besi',bilah:'besi'},MS_={lak:'jpPernis',tepi_lak:'jpPernis',lakkecil:'jpPernis',lak_merah:'jpPernis',besi_gelap:'jpPernis',ikada:'jpSane',rantai_hitam:'rantaiM',baja:'besi',emas:'jpEmas',emas_daun:'jpEmas',perak:'jpEmas',kulit_asap:'jpKulit',jerami:'jpTali',sabut:null,pari:null},TD_={...MS_,lakkrisan:'jpPernis',lak_tanduk:'jpPernis',lak_singa:'jpPernis',lak_sane:'jpPernis',lak_kebiki:'jpPernis',lak_raden:'jpPernis',besi_karat:'jpPernis',rantai:'rantaiM',kuningan:'jpEmas',kulit_nila:'jpKulit',kulit_hitam:'jpKulit',tepi_kulit_hitam:'jpKulit',rumbai_merah:'jpTali'},GY_={sisik:'besi',lajur:'besi',besi:'besi',besi_gelap:'besi',baja:'besi',kulit_dalam:'kulit',tepi_kulit:'kulit',kulit_sabuk:'kulit',kulit_sepatu:'kulit',tepi_sepatu:'kulit',sol:'kulit',tali_kulit:'jpTali',benang:'jpTali',tali_kain:'jpKain',pita_ungu:'jpKain',perunggu:'jpEmas',emas:'jpEmas',lak_hitam:'jpPernis',lak_merah:'jpPernis',bulu_putih:null,rambut:null,rambut_kepala:null},VK_={rantai:'rantai',besi:'besi',besi_gelap:'besi',baja:'besi',wol_tunik:'jpKain',wol_celana:'jpKain',wol_lilitan:'jpKain',pita_tenun:'jpKain',linen:'jpKain',tali_wol:'jpTali',benang:'jpTali',kulit_sepatu:'kulit',tepi_sepatu:'kulit',sol:'kulit',kulit_sabuk:'kulit',tali_kulit:'kulit',kulit_sarung:'kulit',kulit_tepi:'kulit',gagang:'kulit',perunggu:'jpEmas',perak:'jpEmas',perak_polos:'jpEmas',garis_hias:'jpEmas',muka:'catL',papan:'kayu',kayu:'kayu',rambut:null,rambut_kepala:null},VD_={rantai:'rantai',rantai_tangan:'rantai',besi:'besi',baja:'besi',bilah:'besi',wol_mantel:'jpKain',wol_celana:'jpKain',pita_tenun:'jpKain',linen:'jpKain',kulit_sepatu:'kulit',tepi_sepatu:'kulit',sol:'kulit',kulit_sabuk:'kulit',tali_kulit:'kulit',kulit_sarung:'kulit',gagang:'kulit',kuningan:'jpEmas',emas:'jpEmas',lembar:'jpEmas',perunggu:'jpEmas',perunggu_hias:'jpEmas',tanduk:null,muka:'catL',muka_gelap:null,papan:'kayu',kayu:'kayu',rambut:null,rambut_kepala:null},MU_={rantai:'rantai',rantai_wajik:'rantai',besi:'besi',baja:'besi',kubah_ukir:'besi',sutra:'jpKain',pelisir:'jpKain',pita_bunga:'jpKain',sutra_celana:'jpKain',patka:'jpKain',selempang:'jpKain',beludru:'jpKain',lapis:'jpKain',kulit_sepatu:'kulit',sol:'kulit',tali_kulit:'kulit',kulit_dalam:'kulit',benang:'jpTali',sulam:'jpTali',sulam_tangan:'jpTali',tali_pegangan:'jpTali',emas:'jpEmas',pelat_depan:'jpEmas',pelat_samping:'jpEmas',pelat_lengan:'jpEmas',pita_dahi:'jpEmas',muka:'catL',lubang:null,bulu:null,rambut:null,rambut_kepala:null},LEGIUNER_={wol_tunik:'jpKain',pinggir:'jpKain',wol_fokal:'jpKain',wol_celana:'jpKain',pinggir_celana:'jpKain',kulit_sandal:'kulit',sol:'kulit',tali_kulit:'kulit',kulit_sabuk:'kulit',kulit_sarung:'kulit',besi:'besi',besi_gelap:'besi',besi_paku:'besi',baja:'besi',kuningan:'jpEmas',umbo:'jpEmas',lapis:'jpKain',tulang:'jpKulit',kayu_gagang:'kayu',kayu:'kayu',papan:'kayu',muka:'catL',rambut:null,rambut_kepala:null},DENDRA_={linen:'jpKain',pinggir:'jpKain',linen_balut:'jpKain',kulit_sepatu:'kulit',sol:'kulit',tali_kulit:'kulit',perunggu:'jpEmas',perunggu_tua:'jpEmas',kelim:'kulit',lubang:null,taring:'jpKulit',topi:'kulit',tali_topi:'kulit',flanel:'jpKain',bilah:'jpEmas',emas:'jpEmas',gading:'jpKulit',kayu_gagang:'kayu'},VISBY_={wol_tunik:'jpKain',wol_kaus:'jpKain',linen_jaket:'jpKain',pinggir:'jpKain',lapis:'jpKain',kulit_sepatu:'kulit',sol:'kulit',rantai:'besi',kulit_zirah:'kulit',kulit_tepi:'kulit',tali_kulit:'kulit',paku:'besi',besi:'besi',besi_gelap:'besi',besi_topi:'besi',kulit_tangan:'kulit',baja:'besi',kayu:'kayu',kayu_gagang:'kayu'},GOTIK_={wol_celana:'jpKain',linen_wambais:'jpKain',pinggir:'jpKain',tali_wambais:'jpKain',rantai:'besi',baja:'besi',baja_gelap:'besi',emas:'jpEmas',emas_tua:'jpEmas',lubang:null,kulit:'kulit',lapis:'jpKain',kulit_tangan:'kulit',bilah:'besi',kulit_gagang:'kulit',kulit_sarung:'kulit'},HUSAR_={wol_zupan:'jpKain',pinggir:'jpKain',wol_celana:'jpKain',kulit_kuning:'kulit',sol:'kulit',rantai:'besi',baja:'besi',baja_gelap:'besi',emas:'jpEmas',emas_pola:'jpEmas',lambang:'jpEmas',kulit:'kulit',kulit_merah:'kulit',lapis:'jpKain',macan:null,sutra:'jpKain',beludru:'jpKain',bulu:null,lubang:null,bilah:'besi',besi:'besi',kulit_hitam:'kulit'},NIAS_={tenun:'jpKain',kain_merah:'jpKain',kain_hitam:'jpKain',pinggir:'jpKain',pinggir_kuning:'jpKain',seng_kuning:'jpPernis',seng_hitam:'jpPernis',lapis_gelap:'jpPernis',seng:'besi',besi:'besi',baja:'besi',kuningan:'jpEmas',tembaga:'jpEmas',tempurung:'kayu',rotan:'kayu',kayu:'kayu',kayu_gelap:'kayu',taring:'jpKulit',kerang:'jpKulit',rambut:null,tali:'jpTali'},QIN_={kain_jubah:'jpKain',kain_ungu:'jpKain',kain_merah:'jpKain',kain_celana:'jpKain',kain_pembebat:'jpKain',tali_kain:'jpTali',kaus:'jpKain',kain_sepatu:'jpKain',tepi_sepatu:'jpKain',sol:'jpKulit',pelat:'jpPernis',kulit_dalam:'jpKulit',tepi_kulit:'jpKulit',tali_merah:'jpTali',simpul:'jpTali',rambut_kepala:null,klip:null,pita_merah:'jpKain',perunggu:'jpEmas',lak:'jpPernis',tali_batang:'jpTali'},USMANI_={wol_celana:'jpKain',wol_jubah:'jpKain',lapis_katun:'jpKain',pinggir:'jpKain',kancing:'jpEmas',kulit_bot:'jpKulit',sol:'jpKulit',rantai:'besi',pelat:'besi',pelat_polos:'besi',besi:'besi',pelat_kaki:'besi',lutut:'besi',kubah:'besi',perak:'jpEmas',emas:'jpEmas',tembaga:'jpEmas',tali_kulit:'jpKulit',kulit_hitam:'jpKulit',baja:'besi',lubang:null},JOSEON_={kain_biru:'jpKain',kain_putih:'jpKain',kain_pita:'jpKain',tali_kain:'jpTali',kulit_bot:'jpKulit',lis_bot:'jpKulit',sol:'jpKulit',pelat:'besi',kulit_dalam:'jpKulit',tepi_kulit:'jpKulit',tali_rusa:'jpTali',besi_lak:'besi',paku:'besi',kuningan:'jpEmas',kapas:'jpKain',tali_dagu:'jpTali',rumbai:'jpTali',sabuk_anyam:'jpKain',lak_hitam:'jpPernis',tali_hijau:'jpTali',tanduk:null,kulit_kayu:'kayu',senar:'jpTali',kulit_hitam:'jpKulit',bambu:'kayu',bulu:null,cincin:null},AZTEK_={katun:'jpKain',katun_tebal:'jpKain',jahit:'jpTali',kulit:'jpKulit',kain_dasar:'jpKain',bulu:null,tulang_bulu:null,kulit_kaki:'jpKulit',cakar:null,paruh:null,mulut:null,mata:null,pupil:null,sol:'jpKulit',tumit:'jpKain',tali_merah:'jpTali',jet:null,batu_api:null,perisai:null,bambu:'kayu',kayu:'kayu',obsidian:null,damar:null},TANG_={kain_jubah:'jpKain',kain_kerah:'jpKain',kain_celana:'jpKain',kain_hijau:'jpKain',kain_emas:'jpKain',kain_merah:'jpKain',kain_lajur:'jpKain',pita:'jpKain',kulit_bot:'jpKulit',lis_bot:'jpKulit',sol:'jpKulit',kulit_merah:'jpKulit',pinggir:'jpKulit',panel:'jpPernis',kulit_emas:'jpKulit',kulit_perut:'jpKulit',kulit_binatang:'jpKulit',kulit_rok:'jpKulit',kulit_lengan:'jpKulit',kulit_tirai:'jpKulit',kulit_helm:'jpKulit',emas:'jpEmas',pinggir_emas:'jpEmas',emas_helm:'jpEmas',tepi_gelap:'jpKulit',tali_zirah:'jpTali',tali_kulit:'jpTali',tali_merah:'jpTali',bunga:'jpPernis',gigi:null,rumbai:'jpKain',kulit_hitam:'jpKulit',kapas:'jpKain',baja:null,kayu_merah:'jpPernis',rambut_merah:'jpTali',lak_hitam:'jpPernis',perak:'jpEmas',besi:null},SONG_={kain_jubah:'jpKain',kain_kerah:'jpKain',kain_celana:'jpKain',kain_syal:'jpKain',pita:'jpKain',kulit_bot:'jpKulit',lis_bot:'jpKulit',sol:'jpKulit',pelat:null,pelat_kecil:null,kulit_dalam:'jpKulit',tepi_kulit:'jpKulit',tali_kulit:'jpTali',kain_sabuk:'jpKain',baja_helm:null,baja:null,besi:null,kapas:'jpKain',rambut_merah:'jpTali',kayu:null,tali_batang:'jpTali'},ZENG_={kain_jubah:'jpKain',kain_kerah:'jpKain',kain_celana:'jpKain',pita:'jpKain',kulit_sepatu:'jpKain',tepi_sepatu:'jpKain',sol:'jpKain',kulit_lak:'jpPernis',kulit_keping:'jpPernis',kulit_dalam:'jpKulit',kulit_lis:'jpPernis',pita_merah:'jpTali',tali_sutra:'jpTali',kain_dalam:'jpKain',lak_hitam:'jpPernis',perunggu:'jpEmas',giok:null,papan_lak:'jpPernis',lak_tepi:'jpPernis',kayu:null},QIUTARA_={kain_jubah:'jpKain',kain_kerah:'jpKain',kain_celana:'jpKain',tali_celana:'jpTali',kulit_bot:'jpKulit',sol:'jpKulit',pelat:null,kulit_dalam:'jpKulit',tepi_merah:'jpKain',tali_kulit:'jpTali',kulit_hitam:'jpKulit',kain_sabuk:'jpKain',besi_helm:null,besi:null,baja:null,perunggu:'jpEmas',perak:null,kapas:'jpKain',rambut_merah:'jpTali',lak_cokelat:'jpPernis',lak_merah:'jpPernis',kayu:null,bulu:'jpTali'},QING_={kain_jubah:'jpKain',kain_kerah:'jpKain',kain_celana:'jpKain',kain_biru:'jpKain',kulit_bot:'jpKain',lis_bot:'jpKain',sol:'jpKain',kain_kuning:'jpKain',kain_lis:'jpKain',paku_putih:null,tali_hitam:'jpTali',kulit_hitam:'jpKulit',kulit_hijau:'jpKulit',lak_hitam:'jpPernis',kuningan:'jpEmas',besi:null,rambut_hitam:'jpTali',tali_biru:'jpTali',tali_merah:'jpTali',kayu:null,bulu:'jpTali',tanduk:null,kulit_kayu:'jpKulit',senar:'jpTali'},EMPAT={panah:PN_,norman:NR_,richard:RI_,masamune:MS_,tadakatsu:TD_,guanyu:GY_,gjermundbu:VK_,vendel:VD_,mughal:MU_,qing:QING_,qiutara:QIUTARA_,zeng:ZENG_,song:SONG_,tang:TANG_,aztek:AZTEK_,joseon:JOSEON_,usmani:USMANI_,qin:QIN_,nias:NIAS_,husar:HUSAR_,gotik:GOTIK_,visby:VISBY_,dendra:DENDRA_,legiuner:LEGIUNER_},msK=x=>/^kain/.test(x)?'jpKain':/^(tali|rami)/.test(x)?'jpTali':null,jenisP=(j,n,k)=>EMPAT[k]?(x=>x in EMPAT[k]?EMPAT[k][x]:['masamune','tadakatsu','guanyu'].includes(k)?msK(x??''):null)(n.split('__')[1]):k==='mongol'?MG_[n.split('__')[1]]??null:k==='mamluk'?(n.split('__')[1]in MM_?MM_[n.split('__')[1]]:j):k==='majapahit'?(n.split('__')[1]in MJ_?MJ_[n.split('__')[1]]:j):k==='samurai'&&j?JP_[n.split('__')[1]]??j:j==='cat'&&KAINU[k]!=null&&/perisai/.test(n)?'catL':j;
US_.rantaiM=US_.rantai.replace('c*=mix(','kt*=.3;c*=mix(');
// jenis bahan ditebak dari tekstur dan kilapnya, jadi tiap paket tidak perlu mendaftar sendiri
function jenisUsang(m,n){if(m.userData.jenisU)return m.userData.jenisU;if(n==='sarung_tangan')return 'rantaiT';if(/manekin|tubuh|tangan$|janggut|braies|mata/.test(n))return null;const tk=m.userData.tk;if(tk==='mail')return 'rantai';if(m.metalness>.5)return 'besi';if(/kayu|papan|gagangp|tanduk|punggung|perisai_belakang|busur/.test(n))return 'kayu';if(m.map)return 'cat';if(tk==='weave'||tk==='gambeson'||tk==='cloth'&&!/kulit/.test(n))return 'kain';return 'kulit'}
function usang(m,jenis,{v=usTetap,hem=-99,lantai=-99,atr='position'}={}){if(!jenis||sudahU.has(m))return m;const asal=m.onBeforeCompile,kunci=m.customProgramCacheKey.call(m),u={uUa:{value:tex('wear.jpg')},uUn:{value:tex('wear_n.jpg')},uUs:jenis==='rantaiT'?v.tangan??{value:0}:/besi|rantai|pelat|catL|jp/.test(jenis)?v:v.kain??v,uUk:v.karat??{value:1},uUh:{value:hem},uUl:{value:lantai}};sudahU.set(m,u);
  m.onBeforeCompile=(s,r)=>{asal.call(m,s,r);Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vU;varying vec3 vUn;').replace('#include <begin_vertex>',`#include <begin_vertex>\nvU=${atr};vUn=normal;`);
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+US_ALAT).replace('#include <roughnessmap_fragment>',US_AWAL+US_[jenis]+US_AKHIR+'\n#include <roughnessmap_fragment>')
     .replace('#include <emissivemap_fragment>',`roughnessFactor=clamp(roughnessFactor+usR*uUs,.05,1.);metalnessFactor=clamp(metalnessFactor+usM*uUs,0.,1.);{vec3 q=usN-vUn*dot(usN,vUn);normal=normalize(normal+normalMatrix*q*uUs*(gl_FrontFacing?1.:-1.));}\n#include <emissivemap_fragment>`);
    if(!/uniform mat3 normalMatrix/.test(s.fragmentShader))s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform mat3 normalMatrix;')};
  m.customProgramCacheKey=()=>'us'+jenis+atr+'|'+kunci;m.needsUpdate=true;return m}
// satu zirah: tinggi lantai dan ujung kain diukur dari jala yang memakai bahan itu
function usangkan(o,k){const v=o.usang=setelUs({},k),M=new Map(),kaku=new Set(['pedang','sarung','perisai',...Object.keys(o.j.benda??{})]),helm=new Set(o.bag),lepas=n=>helm.has(n)||kaku.has(n.name.split('__')[0])||/^(pedang|sarung|perisai)_(?!tangan)/.test(n.name);
  o.g.traverse(n=>{if(!n.isMesh||n===o.d)return;const m=n.material,g=n.geometry;g.boundingBox??g.computeBoundingBox();const y=g.boundingBox.min.y,q=M.get(m)??{y:99,n:n.name,kaku:lepas(n)};q.y=Math.min(q.y,y);M.set(m,q)});
  for(const [m,q] of M){const j=jenisP(jenisUsang(m,q.n),q.n,k);usang(m,j,{v,hem:j==='kain'&&q.y<-1&&!/pinggir|lis/.test(q.n)?q.y:-99,lantai:q.kaku?-99:o.j.alas??-1.65})}}
// benda yang ditampilkan sendiri memakai bahan baru, jadi bekas pakainya dipasang ulang dengan ukuran yang sama
const usangBenda=(m,n,k,atr)=>{if(!LUSUH[k])return m;const q=sudahU.get(n.material);return usang(m,jenisP(jenisUsang(m,n.name),n.name,k),{v:usU(k),hem:q?.uUh.value??-99,lantai:q?.uUl.value??-99,atr})};
// kuda dan perlengkapannya: lumpur di kaki, debu di bulu, kulit pelana yang aus
function usangKuda(G){let y=99;for(const n of G.children)if(n.name==='tapal'||n.name==='kuku'){n.geometry.computeBoundingBox();y=Math.min(y,n.geometry.boundingBox.min.y)}
  for(const n of G.children){const j=n.name==='mata'?null:/^(kuda|kuku|rambut)$/.test(n.name)?'bulu':n.name==='alas'?'kain':n.material.metalness>.5?'besi':'kulit';usang(n.material,j,{lantai:y})}return Promise.all(tunggu)}
// ---- varian Templar: kain, perisai, dan logam diganti, bentuknya sama ----
function kainSalib(warna,tanda){const m=bahan('weave',.06,.55,{color:warna,roughness:.95,side:THREE.DoubleSide}),asal=m.onBeforeCompile;m.onBeforeCompile=s=>{asal(s);s.fragmentShader=s.fragmentShader.replace('diffuseColor.rgb*=al;',`diffuseColor.rgb*=al;{vec2 d=abs(vP.xy-vec2(0.,-.375));float a=max(d.x,d.y),k=min(d.x,d.y);if(a<.075&&k<.0125*(1.+1.1*a/.075)${tanda?'':'&&vP.z>0.'})diffuseColor.rgb=vec3(.46,.012,.014)*al;}`)};m.customProgramCacheKey=()=>'salib'+(tanda?2:'');return m}
// celana rantai sersan berhenti di mata kaki
function rantaiMataKaki(){const m=bahan('mail',.036,1.25,{color:0x9ca0a7,metalness:.9,roughness:.44,side:THREE.DoubleSide}),asal=m.onBeforeCompile;m.onBeforeCompile=s=>{asal(s);s.fragmentShader=s.fragmentShader.replace('diffuseColor.rgb*=al;','diffuseColor.rgb*=al;{float a=atan(abs(vP.x)-.198,vP.z+.035);if(vP.y<-1.5285+.0022*sin(a*22.)+.004*sin(a*3.+1.))discard;}')};m.customProgramCacheKey=()=>'mk';return m}
const bajaPolos=()=>new THREE.MeshStandardMaterial({color:0x8d9298,metalness:.95,roughness:.35});
const perisaiT=()=>{const t=tex('shield_templar.jpg',true);t.flipY=false;return new THREE.MeshStandardMaterial({map:t,roughness:.6})};
const BV={templar:{jubah:()=>kainSalib(0xf1ebdd),perisai_muka:perisaiT,perisai_paku:bajaPolos,sarung_logam:bajaPolos,salib:bajaPolos,paku_tutup:bajaPolos},sersan:{celana_rantai:()=>rantaiMataKaki(),jubah:()=>kainSalib(0x262120,1),sarung_logam:bajaPolos}};
B.topi_besi=()=>new THREE.MeshStandardMaterial({color:0x8a8e93,metalness:.95,roughness:.38,side:THREE.DoubleSide});
function topiBesi(){const p=[[.0005,.196],[.03,.193],[.062,.180],[.090,.155],[.106,.120],[.112,.082],[.113,.066],[.150,.050],[.186,.030],[.190,.027],[.186,.026],[.150,.045],[.112,.060],[.105,.080],[.098,.118],[.06,.170],[.0005,.186]].map(a=>new THREE.Vector2(...a)),g=new THREE.LatheGeometry(p,96);g.scale(1,1,1.14);g.rotateX(.05);g.translate(0,.004,-.024);g.computeVertexNormals();const m=new THREE.Mesh(g,B.topi_besi());m.name='topi_besi';m.frustumCulled=false;return m}
function dandan(o,k){if(!o.lap.topi_besi||o.varian===k)return;o.varian=k;if(o.usang)setelUs(o.usang,k);o.ubah??=(()=>{const L=[],nama=new Set([...Object.keys(BV.templar),...Object.keys(BV.sersan)]);o.g.traverse(n=>{if(n.isMesh&&nama.has(n.name))L.push({n,asli:n.material,ganti:{}})});return L})();
  for(const u of o.ubah){const f=BV[k]?.[u.n.name];if(f&&!u.ganti[k]){const m=u.ganti[k]=f();const q=sudahU.get(u.asli);if(o.usang)usang(m,jenisUsang(m,u.n.name),{v:o.usang,hem:q?.uUh.value??-99,lantai:q?.uUl.value??-99});o.tambal?.(u.n,m);for(const x of Object.values(o.lap))if(x.userData.bahan?.includes(u.asli))x.userData.bahan.push(m)}u.n.material=f?u.ganti[k]:u.asli}}
// ---- memuat data ----
const loader=new GLTFLoader();
async function ambil(f,label){const r=await fetch('data/'+f);if(!r.ok)throw new Error(f+': '+r.status);
  const baca=r.body.getReader(),bg=[];let n=0;for(;;){const {done,value}=await baca.read();if(done)break;bg.push(value);n+=value.length;if(label)aksi.muatan(`${label} ${(n/1048576).toFixed(1).replace('.',Dw(',','.'))} MB`)}
  const o=JSON.parse(await new Blob(bg).text());if(!/^(site|inventory|exploded|\w+-1\d{3})\.json$|armour\.json$/.test(f))return o;if(BHS==='en')await muatKamus();return daftarkan(f,o)}aksi.ambil=ambil;
// ---- pustaka bagian: satu bagian dipakai banyak zirah, diunduh sekali, lalu dirakit menurut resep ----
const kasBg=new Map(),GBG=bagianGabung,kasGb=new Map();
function berkasBg(n,hit){if(!kasGb.has(n)){const p=(async()=>{const r=await fetch(`parts/${n}.json`);if(!r.ok)throw new Error(n+': '+r.status);const baca=r.body.getReader(),bg=[];for(;;){const {done,value}=await baca.read();if(done)break;bg.push(value);hit(value.length)}return JSON.parse(await new Blob(bg).text())})();kasGb.set(n,p);p.catch(()=>kasGb.delete(n));if(!GBGB.has(n))p.then(()=>kasGb.delete(n),()=>{})}return kasGb.get(n)}
const GBGB=new Set(Object.values(GBG));
function ambilBagian(n,hit){if(!kasBg.has(n)){const p=(async()=>{const g=GBG[n],j=g?(await berkasBg(g,hit))[n]:await berkasBg(n,hit),b=buka64(j.b);j.b=b;return j})();kasBg.set(n,p);p.catch(()=>kasBg.delete(n))}return kasBg.get(n)}
async function rakit(j){let sd=0;const hit=n=>{sd+=n;aksi.muatan(`${Dw('Memuat zirah…','Loading armour…')} ${(sd/1048576).toFixed(1).replace('.',Dw(',','.'))} MB`)},nm=['skeleton',...new Set(j.isi.map(x=>x[1]))],P=Object.fromEntries((await Promise.all(nm.map(n=>ambilBagian(n,hit)))).map((x,i)=>[nm[i],x]));
  const acc=[],bv=[],meshes=[],nodes=[],isi=[];let L=0;const tb=(a,w,b,o=0)=>{const n=w.byteLength;isi.push([b.subarray(o,o+n),L]);bv.push({...w,buffer:0,byteOffset:L});L+=n+3&~3;acc.push({...a,bufferView:bv.length-1});return acc.length-1};
  for(const [n,bg,jl] of j.isi){const B=P[bg],m=B.jala[jl],at={};for(const k in m.a){const [a,w]=m.a[k];at[k]=tb(a,w,B.b,w.byteOffset)}const {I:indices,...attributes}=at;meshes.push({name:n,primitives:[{attributes,indices}]});nodes.push({mesh:meshes.length-1,name:n,...(m.kulit?{skin:0}:{}),...m.node})}
  const R=P.skeleton,s=nodes.length;for(const x of R.tulang)nodes.push(x.children?{...x,children:x.children.map(c=>c+s)}:{...x});const ib=tb(...R.balik,R.b);
  const js=new TextEncoder().encode(JSON.stringify({asset:{version:'2.0'},extensionsUsed:['KHR_mesh_quantization'],extensionsRequired:['KHR_mesh_quantization'],scene:0,scenes:[{nodes:[...Array(s).keys(),...R.akar.map(x=>x+s)]}],nodes,skins:[{joints:R.sendi.map(x=>x+s),inverseBindMatrices:ib,skeleton:s+R.akar[0]}],meshes,accessors:acc,bufferViews:bv,buffers:[{byteLength:L}]})),jp=js.length+3&~3,u=new Uint8Array(28+jp+L),d=new DataView(u.buffer);
  [0x46546C67,2,u.length,jp,0x4E4F534A].forEach((x,i)=>d.setUint32(i*4,x,true));u.fill(32,20,20+jp);u.set(js,20);d.setUint32(20+jp,L,true);d.setUint32(24+jp,0x004E4942,true);for(const [b,o] of isi)u.set(b,28+jp+o);return u.buffer}
async function urai(j){if(j.isi)return (await loader.parseAsync(await rakit(j),'')).scene;const b=buka64(j.glb);return (await loader.parseAsync(b.buffer,'')).scene}
// tiap zirah: urutan lapisan, yang ikut dipasang, arah datang [x, y, z, pembesaran awal], kapan kamera mendekat, dan ruang yang harus terlihat
const ZIRAH={
  ksatria:{ks:true,data:'ksatria-1310.json',model:'mannequin_male.json',dalam:true,URUT:['celana_rantai','gambeson','baju_rantai','sarung_tangan','topi_kain','topi_baja','tudung_rantai','jubah','pedang','helm','rantai','cabut','perisai'],IKUT:{ikat_lutut:'celana_rantai',telapak:'sarung_tangan',sabuk:'jubah',sarung:'pedang',sabuk_pedang:'pedang'},TUNDA:{ikat_lutut:1,sabuk:1},
    DATANG:{sarung_tangan:[0,-.24,.05,1],telapak:[0,-.24,.05,1],pedang:[.3,.06,.14,1],sarung:[.3,.06,.14,1],sabuk_pedang:[0,0,.06,1.35],celana_rantai:[0,0,0,1],ikat_lutut:[0,0,0,1.5],gambeson:[0,.05,.10,1.16],baju_rantai:[0,.55,0,1.12],jubah:[0,.55,0,1.12],sabuk:[0,0,.05,1.5],topi_kain:[0,.20,0,1.05],topi_baja:[0,.22,0,1],tudung_rantai:[0,.26,0,1.22],helm:[0,.34,0,1],rantai:[-.05,-.03,.10,1]},
    dekat:t=>t>4.02&&t<7.02||t>9.02&&t<10.02,ruang:t=>[.36+.07*halus((t-11.2)*1.6),.13+.06*halus(t-8.5)+.10*halus((t-11.3)*1.6)],gerak:gerakKsatria},
  samurai:{judul:'Samurai, sekitar 1300',data:'samurai-1300.json',model:'mannequin_samurai.json',dalam:false,
    URUT:['hitatare','eboshi','kaki','kote','waidate','do','sode','tachi','ebira','helm','yumi'],IKUT:{suneate:'kaki',sepatu:'kaki',sode_ki:'sode',sode_ka:'sode',dada:'sode',panah:'yumi'},TUNDA:{dada:1,suneate:1},
    DATANG:{hitatare:[0,.05,.12,1.14],eboshi:[0,.20,0,1],sepatu:[0,-.02,.22,1],suneate:[0,0,.16,1.05],kote:[0,-.16,.05,1],waidate:[-.38,0,0,1],do:[.40,0,.10,1.05],sode_ki:[.30,.10,0,1],sode_ka:[-.30,.10,0,1],dada:[0,0,.22,1],tachi:[.34,0,.05,1],ebira:[-.10,.06,-.34,1],helm:[0,.36,0,1],yumi:[.24,0,.24,1],panah:[-.24,0,.20,1]},
    dekat:t=>t>1.02&&t<2.02||t>9.02&&t<10.02,ruang:t=>[.37+.07*halus(t-5.5)+.03*halus(t-10),.14+.19*halus((t-8.6)*1.3)+.52*halus(t-10)],gerak:gerakSamurai},
  mamluk:{judul:'Mamluk, sekitar 1300',data:'mamluk-1300.json',model:'mannequin_mamluk.json',dalam:false,
    URUT:['linen','khuff','zirh','qaba','jawshan','pedang','tabung','topi','helm','cabut','perisai'],IKUT:{sirwal:'linen',qamis:'linen',qamisketiak:'linen',tirazlengan:'qaba',bahu_ki:'jawshan',bahu_ka:'jawshan',hiyasa:'pedang',sarung:'pedang',gantungan:'pedang',busur:'tabung',wadah:'tabung'},TUNDA:{bahu_ki:1,bahu_ka:1},
    DATANG:{sirwal:[0,-.05,.10,1.12],qamis:[0,.05,.12,1.14],qamisketiak:[0,.05,.12,1.14],tirazlengan:[0,.05,.12,1.16],khuff:[0,-.02,.22,1],zirh:[0,.55,0,1.12],qaba:[0,.05,.12,1.16],jawshan:[0,.02,.12,1.22],bahu_ki:[.26,.06,0,1],bahu_ka:[-.26,.06,0,1],hiyasa:[0,0,.05,1.4],pedang:[.30,.04,.12,1],sarung:[.30,.04,.12,1],gantungan:[.30,.04,.12,1],tabung:[-.26,.03,-.16,1],busur:[.26,.03,-.16,1],wadah:[.26,.03,-.16,1],topi:[0,.20,0,1.05],helm:[0,.36,0,1]},
    dekat:t=>t>7.02&&t<9.02,ruang:t=>[.38+.06*halus(t-4.5)+.07*halus((t-9.2)*1.6),.14+.14*halus((t-7.6)*1.3)+.12*halus((t-9.3)*1.6)],gerak:(o,t)=>{gerakKsatria(o,t+2,3);o.kel.qamisketiak?.traverse(n=>{if(n.isMesh){n.userData.asli??=n.material;n.material=t>4.01?(S_.lapisK??=(m=>{m.color.set(0x7c1a24);return m})(n.userData.asli.clone())):n.userData.asli}})}}};aksi.ZIRAH=ZIRAH;
const halus=v=>{v=Math.min(1,Math.max(0,v));return v*v*(3-2*v)};aksi.halus=halus;
ZIRAH.ksatria.DATANG.topi_besi=[0,.34,0,1];
ZIRAH.ksatria.DATANG.lutut=[0,.02,.22,1.03];ZIRAH.ksatria.TUNDA.lutut=1;
ZIRAH.templar={...ZIRAH.ksatria,dasar:'ksatria',bahan:{baja:{jenis:'anyam',tekstur:'steel',ubin:.11,kuat:.3,warna:'#b2b5ba',logam:1,kasar:.33},paku:{jenis:'polos',warna:'#8d9298',logam:1,kasar:.4},logam:{jenis:'polos',warna:'#9da0a4',logam:1,kasar:.4},sabuk:{jenis:'polos',warna:'#5f3a22',kasar:.62}},URUT:ZIRAH.ksatria.URUT.filter(n=>n!=='rantai'),IKUT:{...ZIRAH.ksatria.IKUT,lutut:'celana_rantai'},habis:10.01,ruang:t=>ZIRAH.ksatria.ruang(t>10?t+1:t),gerak:(o,t)=>gerakKsatria(o,t>10?t+1:t)};
ZIRAH.sersan={...ZIRAH.ksatria,dasar:'ksatria',helm:false,dalam:false,URUT:['celana_rantai','gambeson','baju_rantai','topi_kain','topi_baja','tudung_rantai','jubah','pedang','topi_besi'],tanpaTangan:1,dekat:t=>t>3.02&&t<6.02||t>8.02&&t<8.98,ruang:t=>[.36,.13+.10*halus(t-7.8)],gerak:(o,t)=>gerakKsatria(o,t+1)};
// ---- paket zirah: semua isinya data, tidak ada kode khusus per zirah ----
const garis=(K,t)=>{let i=0;while(i<K.length-1&&K[i+1][0]<=t)i++;const A=K[i],B=K[i+1]??A,w=B===A?0:halus((t-A[0])/(B[0]-A[0]));return A.slice(1).map((x,j)=>x+(B[j+1]-x)*w)};
const PAKET=[...RINGKAS,...(self.__paketUji??[])];
ZIRAH.ksatria.IKUT={...ZIRAH.ksatria.IKUT,taji_emas:'celana_rantai',taji_kulit:'celana_rantai'};ZIRAH.ksatria.TUNDA={...ZIRAH.ksatria.TUNDA,taji_emas:1,taji_kulit:1};ZIRAH.ksatria.DATANG={...ZIRAH.ksatria.DATANG,taji_emas:[0,0,-.16,1],taji_kulit:[0,0,-.16,1]};
for(const p of PAKET)ZIRAH[p.id]={paket:p.id,bahan:p.bahan??{},data:`../armours/${p.id}/armour.json`,model:`../armours/${p.id}/model.json`,URUT:p.urut,IKUT:p.ikut??{},TUNDA:Object.fromEntries((p.tunda??[]).map(x=>[x,1])),DATANG:p.datang,sembunyi:p.sembunyi??{},dekat:t=>(p.dekat??[]).some(([a,b])=>t>a&&t<b),ruang:t=>garis(p.ruang,t),atasDekat:p.atas_dekat,lambat:p.lambat,gerak:gerakPaket,helm:p.bongkar?undefined:false,dalam:false};
// bahan paket: {jenis:'anyam'|'polos'|'ubin', warna, kasar, logam, dua, ...}; nama yang tidak ada di paket memakai bahan bawaan
function bahanP(z,b,m){/*perisai_dua*/if(z?.paket==='richard'&&b==='perisai'&&m==='kulit')m='kulit',z={...z,bahan:{...z.bahan,kulit:{...z.bahan.kulit,dua:true}}};const x=bahanP_(z,b,m),s=z?.bahan?.[b+'__'+m]??z?.bahan?.[m];if(s?.usang)x.userData.jenisU=s.usang;return x}
function bahanP_(z,b,m){const s=z?.bahan?.[b+'__'+m]??z?.bahan?.[m];if(!s)return S_[m](b);const u=f=>f.includes('/')?f:`../armours/${z.paket}/`+f,o={color:s.warna??'#ffffff',roughness:s.kasar??.8,metalness:s.logam??0,side:s.dua?THREE.DoubleSide:THREE.FrontSide,vertexColors:!!s.warnaTitik};
  if(s.jenis==='anyam'){const x=bahan(s.tekstur??'weave',s.ubin??.06,s.kuat??.5,o);if(s.tanda)capKain(x,s.tanda.map(q=>({...q,peta:ubinDatar(u(q.gambar))})));return x}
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
u_Z(ZIRAH.ksatria);let orang={};u_org(null);u_mode('layar');u_t(0);u_tuju(null);u_jarak(1);u_zum(0);u_dekat(null);

async function muat(k){return orang[k]??=(async()=>{const z=ZIRAH[k];
  const [data,j]=await Promise.all([ambil(z.data),ambil(z.model,Dw('Memuat zirah…','Loading armour…'))]),akar=await urai(j),g=new THREE.Group(),lap={},tulang={},kel={},H=new THREE.Group(),bahanH=[];let h;
  akar.traverse(n=>{if(n.isBone)tulang[n.name]=n;if(n.isSkinnedMesh)n.bindMode=THREE.DetachedBindMode});
  const grup=n=>{if(!lap[n]){const luar=new THREE.Group(),dalam=new THREE.Group();luar.add(dalam);luar.userData.bahan=[];lap[n]=luar;kel[n]=dalam;g.add(luar)}return lap[n]};
  if(k==='ksatria'){
    for(const n of ['pedang','sarung','perisai'])grup(n);
    for(const n of [...akar.children]){if(!n.isMesh){g.add(n);continue}n.material=B[n.name]();n.frustumCulled=false;
      const q=n.name.startsWith('sarung_tangan')?null:kel[n.name.split('_')[0]];if(q){q.add(n);q.parent.userData.bahan.push(n.material)}else{lap[n.name]=n;g.add(n)}}
    for(const n of ['sarung','perisai']){kel[n].quaternion.fromArray(j[n].q);kel[n].position.fromArray(j[n].p)}
    helmAsal??u_helmAsal((async()=>urai(await ambil('helmet_brass_cross.json',Dw('Memuat helm…','Loading helmet…'))))());
    h=(await helmAsal).clone(true);h.traverse(n=>{if(!n.isMesh)return;if(!bahanH.length)bahanH.push(n.material.clone());n.material=bahanH[0]});
  }else{h=new THREE.Group();const punya={};
    for(const n of [...akar.children]){if(!n.isMesh){g.add(n);continue}n.frustumCulled=false;const [b,m]=n.name.split('__');
      if(!m){n.material=B[n.name]();lap[n.name]=n;g.add(n);continue}
      const x=punya[(b.startsWith('kabuto')?'kabuto':b)+(b==='kabuto_dalam'?1:'')+m]??=bahanP(z,b,m);n.material=x;
      if(b.startsWith('kabuto')){h.add(n);if(!bahanH.includes(x))bahanH.push(x)}else{const G=grup(b);kel[b].add(n);if(!G.userData.bahan.includes(x))G.userData.bahan.push(x)}}}
  if(k==='mamluk')for(const n of ['sarung','perisai']){kel[n].quaternion.fromArray(j[n].q);kel[n].position.fromArray(j[n].p)}
  h.traverse(n=>{if(n.isMesh){n.frustumCulled=false;n.geometry.boundingBox??n.geometry.computeBoundingBox()}});
  h.scale.setScalar(j.helm.skala);h.position.fromArray(j.helm.geser);H.add(h);g.add(H);lap.helm=H;H.userData.bahan=bahanH;
  const bag=[];h.traverse(n=>n.isMesh&&bag.push(n));const ada=[...new Set(bag.map(p=>p.userData.tahap))].sort((a,b)=>a-b);
  if(k==='ksatria'){const G=grup('topi_besi'),m=topiBesi();kel.topi_besi.add(m);G.userData.bahan.push(m.material);const L=grup('lutut'),BL=Object.fromEntries(['baja','paku','logam','sabuk'].map(m=>[m,bahanP(ZIRAH.templar,'lutut',m)]));for(const n of [...(await urai(await ambil('knee.json'))).children])if(n.isMesh){n.material=BL[n.name.split('__')[1]];n.frustumCulled=false;kel.lutut.add(n);if(!L.userData.bahan.includes(n.material))L.userData.bahan.push(n.material)}}
  await Promise.all(tunggu);
  // alas kayu bundar
  const d=new THREE.Mesh(new THREE.LatheGeometry([[0,-.009],[.40,-.009],[.412,-.014],[.415,-.022],[.415,-.040],[.43,-.044],[.43,-.060],[0,-.060]].reverse().map(p=>new THREE.Vector2(...p)),72),new THREE.MeshStandardMaterial({color:0x4d2a14,roughness:.5}));
  d.position.set(0,j.alas,0);g.add(d);berbayang(g);g.visible=false;scene.add(g);
  const o={g,lap,tulang,kel,j,h,bag,ada,d,data};await tambahan(o,k);berbayang(g);await aksi.medanBadan;if(k==='ksatria'||LUSUH[k]){usangkan(o,k);await Promise.all(tunggu)}aksi.siapGerak(o,k);return o})()}

// ---- posisi lapisan menurut slider ----
function pudar(m,a){const w=a<.999;if(m.alphaHash!==w){m.alphaHash=w;m.needsUpdate=true}m.opacity=a}
u_kotor(true);
// ---- gerak lengan dan jari: tiap pose berisi putaran tulang ----
const q0=new THREE.Quaternion(),qa=new THREE.Quaternion(),qb=new THREE.Quaternion(),qy=new THREE.Quaternion(),va=new V3(),sumbuY=new V3(0,1,0),SAAT=[0,.28,.4,.52,.76,1],vs_=new V3();
function gerakKsatria(o,t,maju=0){const K=o.j.pose,ke=(n,a,b,w)=>{qa.fromArray(a?.[n]??[0,0,0,1]);qb.fromArray(b?.[n]??[0,0,0,1]);o.tulang[n].quaternion.slerpQuaternions(qa,qb,w)};
  const ki=halus((t-8+maju)*1.6),pr=halus((t-12)/.62),u=Math.min(1,Math.max(0,t-11));let s=1;while(s<5&&u>SAAT[s])s++;
  const w=(u-SAAT[s-1])/(SAAT[s]-SAAT[s-1]),A=s>1?K.kanan[s-2]:null,Z=K.kanan[s-1];
  for(const n in o.tulang){if(n.endsWith('_ki'))pr>0?ke(n,K.samping,K.perisai,pr):ke(n,null,K.samping,ki);else if(n.endsWith('_ka'))ke(n,A,Z,s===1||s===5?halus(w):w)}
  const d=o.kel.pedang;
  if(u<=SAAT[3]){d.quaternion.fromArray(o.j.sarung.q);d.position.set(0,-.22*Math.max(0,(u-SAAT[1])/(SAAT[3]-SAAT[1])),0).applyQuaternion(d.quaternion).add(va.fromArray(o.j.sarung.p))}
  else{o.tulang.badan.updateMatrixWorld(true);const b=o.tulang.tangan_ka,G=o.j.genggam,ps=THREE.MathUtils.lerp(K.putar[s-2],K.putar[s-1],w);b.matrixWorld.decompose(va,q0,vs_);
    d.position.fromArray(G.p).applyQuaternion(q0).add(va);d.quaternion.copy(q0).multiply(qa.fromArray(G.q)).multiply(qy.setFromAxisAngle(sumbuY,THREE.MathUtils.degToRad(ps)))}}
function gerakSamurai(o,t){const K=o.j.pose,a=halus((t-4)*1.4),b=halus((t-10)/.75);
  for(const n in o.tulang){qa.fromArray([0,0,0,1]);qb.fromArray(K.siaga[n]??[0,0,0,1]);qa.slerp(qb,a);qb.fromArray(K.akhir[n]??[0,0,0,1]);o.tulang[n].quaternion.copy(qa).slerp(qb,b)}
  if(t>10){o.tulang.badan.updateMatrixWorld(true);for(const [n,P] of Object.entries(o.j.pegang)){const d=o.kel[n];o.tulang[P.tulang].matrixWorld.decompose(va,q0,vs_);d.position.fromArray(P.p).applyQuaternion(q0).add(va);d.quaternion.copy(q0).multiply(qa.fromArray(P.q))}}}

export {usU,US_,jenisP,jenisUsang,usang,usangBenda,usangKuda,BV,topiBesi,dandan,ambil,urai,ZIRAH,halus,PAKET,bahanP,orang,muat,pudar,q0,va,sumbuY,vs_};
