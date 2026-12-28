import * as THREE from 'three';
import poseKosong from '../generated/empty-poses.json';
import {aksi} from '../actions.js';
import {kz} from '../state.js';
import {usU,usang} from '../engine/wear.js';
import {ZK,bahanZk,polosZk} from './barding.js';

// ==== kuda ksatria berkuda (bukan ordo): penutup berlambang keluarganya, papan pelana kuning, dan taji ====
const POLOSP=new Set(poseKosong);aksi.POLOSP=POLOSP;
const KSZ={tanpa:{t:['Tidak semua kuda berzirah atau berselimut. Pada 1187, 81 dari 190 ksatria Hainaut datang dengan kuda polos.','Not every horse was armoured or covered. In 1187, 81 of the 190 knights of Hainaut came on bare horses.'],s:['zk_awal','ks_met']},
kain:{n:['Penutup kain berlambang','Cloth covering with his arms'],t:['Kain besar yang menutup kuda dari kepala sampai lutut. Lambangnya sama dengan perisai, jadi pemiliknya dikenali dari jauh. Lambang di sini rekaan.','A large cloth that covers the horse from head to knee. It repeats the arms on the shield, so its owner could be recognised from afar. The arms here are invented.'],k:'terbukti',s:['ks_met','ks_anhalt']},
rantai:{t:['Sekitar 24 kg besi, dari kepala sampai bawah perut. Tercatat di Eropa sejak 1187. Mahal dan berat, jadi hanya sebagian ksatria memakainya.','About 24 kg of iron, from the head to below the belly. Recorded in Europe from 1187. It was costly and heavy, so only some knights used it.'],k:'terbukti',s:['zk_awal','zk_berat','ks_met']},
kepala:{t:['Kulit rebus yang dibentuk keras. Daftar turnamen Windsor 1278 memuat 38 buah. Bentuknya di sini perkiraan.','Boiled leather, shaped until hard. The list for the Windsor tournament of 1278 has 38 of them. The shape here is an estimate.'],k:'ditafsirkan',s:['zk_kulit','ks_met']}};
const zkI=z=>kz==='ksatria'?{...ZK[z],...KSZ[z]}:z==='tanpa'?polosZk():ZK[z];aksi.zkI=zkI;
// papan pelana kuning, hanya untuk ksatria ini
function pelanaKs(G){for(const x of G.children)if(x.name==='busur'){const u=x.userData;u.mt??={a:x.material};if(kz==='ksatria'&&!u.mt.ks){const m=new THREE.MeshStandardMaterial({color:0xb98c35,roughness:.6});usang(m,'cat',{lantai:-9,v:usU('ksatria')});u.mt.ks=m}x.material=kz==='ksatria'?u.mt.ks:u.mt.a}}aksi.pelanaKs=pelanaKs;
function kainKs(K){const x=K.kain;if(!x)return;const u=x.userData,v=kz==='ksatria'?'ks':'a';u.mt??=u.varian==='ks'?{}:{a:x.material};if(!u.mt[v]){const m=bahanZk('kain');usang(m,'kain',{atr:'aR',lantai:0,hem:u.hem,...(v==='ks'?{v:usU('ksatria')}:{})});u.mt[v]=m}x.material=u.mt[v]}aksi.kainKs=kainKs;

export {zkI};
