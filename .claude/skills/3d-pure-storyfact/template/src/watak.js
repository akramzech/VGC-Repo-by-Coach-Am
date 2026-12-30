// Watak cerita ini. Semua yang dieksport di sini masuk ke dalam K, contoh K.orang({...}).
// Tulis watak atau haiwan baru cerita di sini (atau dalam fail sendiri, kemudian export dari sini).
// Dalam fail ini tiada K: ambil alat dari baris import di bawah.
import * as THREE from 'three';import {C,loft,limb,hand,finGeo,rnd,noise,fbm,canvasTex,pixTex,planar,interp} from './kit.js';
// orang berdiri, tinggi ~2.55, tapak kaki pada y=0, muka ke arah +z
export function orang({kulit='#d08a5b',baju='#2f7f8f',seluar='#2b3448',rambut='#241812',kasut='#f1ede1',gaya='cacak',kain='#c8352f',lengan=gaya=='tudung'?'panjang':'pendek'}={}){
 const G=new THREE.Group(),P=(c,r=.55,o={})=>new THREE.MeshPhysicalMaterial({color:c,roughness:r,sheen:.35,...o}),sk=P(kulit,.5),bj=P(baju,.75),sl=P(seluar,.8),hr=P(rambut,.75),ks=P(kasut,.5),kn=P(kain,.8);
 const ball=(p,m,x,y,z,a,b=a,c=a)=>{const o=new THREE.Mesh(new THREE.SphereGeometry(1,40,30),m);o.position.set(x,y,z);o.scale.set(a,b,c);p.add(o);return o};
 // badan: loft menegak (x loft -> atas, t/b -> depan/belakang, w -> lebar)
 const T=new THREE.Mesh(loft([{x:.86,t:.03,b:.03,w:.05,cy:0},{x:.9,t:.17,b:.17,w:.27,cy:0},{x:1.05,t:.2,b:.19,w:.3,cy:0},{x:1.3,t:.2,b:.18,w:.3,cy:0},{x:1.52,t:.2,b:.18,w:.335,cy:0},{x:1.66,t:.155,b:.155,w:.3,cy:0},{x:1.74,t:.1,b:.1,w:.16,cy:0},{x:1.78,t:.03,b:.03,w:.05,cy:0}],140,64,()=>C('#fff')),bj);
 T.matrixAutoUpdate=false;T.matrix.makeBasis(new THREE.Vector3(0,1,0),new THREE.Vector3(0,0,1),new THREE.Vector3(1,0,0));const B=new THREE.Group();G.add(B);B.add(T);B.add(limb([0,1.68,0],[0,1.92,.01],.105,sk,.1));
 const U=G.userData={badan:B,tangan:{},siku:{},kaki:{},lutut:{}};
 for(const s of[1,-1]){const L=new THREE.Group();L.position.set(s*.15,.94,0);L.add(limb([0,0,0],[s*.01,-.42,.01],.15,sl,.118));const N=new THREE.Group();N.position.set(s*.01,-.42,.01);N.add(limb([0,0,0],[0,-.4,-.01],.116,sl,.1));ball(N,ks,0,-.45,.07,.105,.075,.19);L.add(N);G.add(L);U.kaki[s]=L;U.lutut[s]=N;
  const A=new THREE.Group();A.position.set(s*.315,1.58,0);A.add(limb([0,0,0],[s*.03,-.3,0],.112,bj,.1));const E=new THREE.Group();E.position.set(s*.03,-.3,0);E.add(lengan=='panjang'?limb([0,0,0],[0,-.29,.018],.1,bj,.088):limb([0,0,0],[0,-.32,.02],.078,sk,.06));E.add(hand([0,-.33,.02],[0,-1,.08],sk));A.add(E);B.add(A);U.tangan[s]=A;U.siku[s]=E}
 // kepala
 const H=new THREE.Group();H.position.set(0,2.2,.02);B.add(H);U.kepala=H;ball(H,sk,0,0,0,.34,.37,.345);for(const s of[1,-1])if(gaya!='tudung')ball(H,sk,s*.335,-.01,-.01,.045,.075,.06);ball(H,sk,0,-.045,.35,.046);
 const eyes=[],pup=[],lids=[];for(const s of[1,-1]){const e=new THREE.Group();e.position.set(s*.128,.065,.268);H.add(e);ball(e,P('#fff',.1,{clearcoat:1,sheen:0}),0,0,0,.122);const p=ball(e,P('#050505',.05,{clearcoat:1,sheen:0}),0,0,.098,.05);eyes.push(e);pup.push(p);const ld=new THREE.Group();ld.position.copy(e.position);ball(ld,sk,0,0,0,.126);{const L=new THREE.Mesh(new THREE.TorusGeometry(.123,.009,10,40,Math.PI),hr);L.rotation.x=Math.PI/2;L.position.y=-.03;ld.add(L)}ld.visible=false;H.add(ld);lids.push(ld);const k=limb([s*.05,.2,.335],[s*.2,.205,.3],.021,hr,.016);H.add(k);(U.kening??=[]).push(k)}
 const mo=ball(H,P('#4a0d14',.6),0,-.175,.296,.095,.03,.03);mo.rotation.x=.5;
 if(gaya=='tudung'){const g=new THREE.SphereGeometry(1,56,44),a=g.attributes.position;ball(H,kn,0,.045,-.075,.385,.415,.385);const cp=loft([{x:-.62,t:.03,b:.03,w:.05,cy:.02},{x:-.6,t:.27,b:.25,w:.42,cy:.02},{x:-.45,t:.27,b:.25,w:.4,cy:.02},{x:-.36,t:.2,b:.27,w:.32,cy:0},{x:-.26,t:.13,b:.32,w:.32,cy:-.03},{x:-.12,t:.03,b:.32,w:.31,cy:-.08}],80,64,()=>C('#fff'));const c=new THREE.Mesh(cp,kn);c.matrixAutoUpdate=false;c.matrix.makeBasis(new THREE.Vector3(0,1,0),new THREE.Vector3(0,0,1),new THREE.Vector3(1,0,0));H.add(c);
  const fc=ball(H,sk,0,-.015,.05,.318,.335,.325)}
 else{const hc=new THREE.Mesh(new THREE.SphereGeometry(.365,48,28,0,Math.PI*2,0,Math.PI*.5),gaya=='topi'?kn:hr);hc.scale.set(1,1.1,1.02);hc.position.y=.03;hc.rotation.x=-.42;H.add(hc);
  if(gaya=='topi'){const v=ball(H,kn,0,.2,.36,.27,.028,.2);v.rotation.x=.16;ball(H,hr,0,-.03,-.09,.352,.3,.3)}
  else for(let i=0;i<13;i++){const o=i>8,q=o?i/4*Math.PI*2:i/9*Math.PI*2,r=o?.06:.18,t=new THREE.Mesh(new THREE.ConeGeometry(.088,.25,10),hr);t.position.set(Math.cos(q)*r,o?.46:.4,Math.sin(q)*r-.07);t.rotation.set(Math.sin(q)*(o?.25:.6)-.25,0,-Math.cos(q)*(o?.25:.6));H.add(t)}}
 // pose: kiri/kanan (ikut penonton) = [ke depan, ke sisi, bengkok siku]; pandang = [x,y] -1..1; jalan = fasa langkah atau null
 U.pose=({kiri=[0,.12,.15],kanan=[0,.12,.15],pandang=[0,0],kepala=[0,0,0],mulut=[.6,.25],kelip=0,kening=0,jalan=null,condong=0}={})=>{for(const[s,a]of[[-1,kiri],[1,kanan]]){let f=a[0];if(jalan!==null)f+=-s*.55*Math.sin(jalan);U.tangan[s].rotation.set(-f,0,s*a[1]);U.siku[s].rotation.x=-a[2]}
  for(const s of[1,-1]){const q=jalan===null?0:Math.sin(jalan)*s;U.kaki[s].rotation.x=-.5*q;U.lutut[s].rotation.x=jalan===null?0:.7*Math.max(0,Math.cos(jalan)*s)}B.position.y=jalan===null?0:.035*Math.abs(Math.cos(jalan));B.rotation.x=condong;H.rotation.set(...kepala);
  for(const p of pup)p.position.set(pandang[0]*.06,pandang[1]*.05,.098-.018*Math.hypot(...pandang));eyes.forEach((e,i)=>{const q=kelip>.7;lids[i].visible=q;e.visible=!q;e.scale.y=1-.5*Math.min(1,Math.max(0,kelip))});for(const k of U.kening)k.position.y=Math.max(-1,Math.min(1,kening))*.03;mo.scale.set(.095*mulut[0]*1.4,.1*mulut[1],.03)};U.pose();
 G.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});return G}
