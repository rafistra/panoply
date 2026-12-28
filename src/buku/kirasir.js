// ---- Kirasir: pistol di tiap tangan, atau pedang; kaki tetap berdiri tegak ----
{const PB=(o,n)=>o.pegang[n].clone().invert(),Kf=k=>kerangka(k.d,k.e).setPosition(...k.p);
DG.kirasir={baku:false,pegang:{pistol:'tangan_ka',pistolkiri:'tangan_ki'},kaku:{pistol:1,pistolkiri:1,pedang:0,sarung:0,gantungan:0,dada:1,punggung:1,gorget:1,paha:0,bahu:1,lengan:1},rok:['celana','jaket'],susut:{manekin:.02,tangan:0},sumbu:'x',
  jalan(o,a){const {q,taruh,lap,arah,Di,jari}=a,Pi=uA.uP.value.clone().invert(),R=Di.clone().multiply(Kf(q)),L=o.lap;
    lap.ka=ikLengan(o,'ka',R.clone().multiply(PB(o,'pistol')),arah(q.ka));
    if(q.pedang){L.pistol.visible=false;L.pedang.visible=true;taruh('pedang',Pi.clone().multiply(Kf(q)))}else taruh('pistol',R);
    const K=Di.clone().multiply(Kf(q.kiri));lap.ki=ikLengan(o,'ki',K.clone().multiply(PB(o,'pistolkiri')),arah(q.ki));
    if(q.kiri.kosong)L.pistolkiri.visible=false;else taruh('pistolkiri',K)},
  bersih(o){for(const n of ['pistol','pistolkiri','pedang'])o.lap[n].visible=true}}}
Object.assign(SG,/*SGK*/{});Object.assign(DG.kirasir,/*POSEK*/{});
DG.kirasir_kuda={...DG.kirasir,baku:true};Object.assign(DG.kirasir_kuda,/*POSEKK*/{});
