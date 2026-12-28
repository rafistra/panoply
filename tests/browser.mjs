// membuka situs/ di Chrome tanpa jendela. PAKAI: SITUS=/folder/lain untuk folder selain situs/
import path from 'node:path';import {server,AKAR} from '../tools/serve.mjs';import {luncurkan} from './launch.mjs';
export const hilang=new Set(),s=server(process.env.SITUS??path.join(AKAR,'situs'),hilang);await new Promise(r=>s.listen(0,'127.0.0.1',r));export const url=`http://localhost:${s.address().port}/`;
export const b=await luncurkan();
export async function buka(W,H,{hash='',bahasa='id',tenang=true,awal}={}){const c=await b.newContext({viewport:{width:W,height:H},hasTouch:W<900,isMobile:W<900,reducedMotion:tenang?'reduce':'no-preference'});await c.addInitScript(b=>{try{localStorage.getItem('bahasa')??localStorage.setItem('bahasa',b)}catch{}},bahasa);if(awal)await c.addInitScript(awal);const p=await c.newPage();p.salah=[];p.on('pageerror',e=>p.salah.push(e.message));p.on('console',m=>/error/.test(m.type())&&!/404/.test(m.text())&&p.salah.push(m.text().slice(0,200)));
 await p.goto(url+hash);await p.waitForFunction(()=>self.__p,null,{timeout:60000});p.siap=async()=>{await p.waitForTimeout(400);await p.waitForFunction(()=>document.getElementById('tunggu').hidden,null,{timeout:90000});await p.waitForTimeout(700)};p.ke=async r=>{await p.evaluate(r=>self.__p.pergi(r),r);await p.siap()};return p}
export const tutup=async()=>{await b.close();s.close()};
