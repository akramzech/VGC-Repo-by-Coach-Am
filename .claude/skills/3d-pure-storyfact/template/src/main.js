import * as THREE from 'three';import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';import * as K0 from './kit.js';import * as Watak from './watak.js';const K={...K0,...Watak,gambar:{}};import * as W from './world.js';import * as A from './anim.js';import {beats} from './beats.js';import {hud} from './hud.js';
const q=new URLSearchParams(location.search),b=q.get('b'),w=1080,h=1920;const log=m=>fetch('/log?b='+b,{method:'POST',body:String(m)});
(async()=>{try{await document.fonts.load('900 80px Inter','ABC');const masa=await(await fetch('/projek.json')).json(),B=masa.beats.find(x=>x.id==b),fps=masa.fps;if(!B)throw new Error('babak '+b+' tiada dalam projek.json');if(!beats[b])throw new Error('babak '+b+' tiada dalam beats.js');
 for(const[k,u]of Object.entries(masa.gambar||{})){const i=new Image();i.src='/'+u;await i.decode();K.gambar[k]=i}
 const f0=Math.round(B.t0*fps),f1=Math.round(B.t1*fps),D=(f1-f0)/fps;
 let list=[...Array(f1-f0).keys()];if(q.get('t'))list=q.get('t').split(',').map(x=>Math.min(f1-f0-1,Math.round((+x)*fps)));if(q.get('n')){const n=+q.get('n');list=[...Array(n).keys()].map(i=>Math.min(f1-f0-1,Math.round((i+.5)/n*(f1-f0))))}
 K.reseed(11+(parseInt(b)||0));W.init(w,h);const r=beats[b]({THREE,K,W,A,D,mergeGeometries,w,h,cam:(fov,p,t,roll=0)=>{const c=new THREE.PerspectiveCamera(fov,w/h,.05,600);A.look(c,p,t,roll);return c}});
 const cv=document.createElement('canvas');cv.width=w;cv.height=h;const g=cv.getContext('2d',{willReadFrequently:false});
 for(const i of list){const t=i/fps;W.sea_.t=t;if(r.render)r.render(t);else{r.tick&&r.tick(t);for(const f of r.scene.userData.ticks??[])f(t);W.R.render(r.scene,r.cam)}
  g.filter=r.css||'none';g.drawImage(W.R.domElement,0,0);g.filter='none';hud(g,B,t,r);
  const bl=await new Promise(y=>cv.toBlob(y,'image/jpeg',.96));const x=await fetch(`/f?b=${b}&i=${i}`,{method:'POST',body:bl});if(!x.ok)throw new Error('hantar '+x.status)}
 const e=W.R.getContext().getError();if(e)await log('GL '+e)}catch(e){await log('RALAT '+e.stack)}await fetch('/done?b='+b,{method:'POST'})})();
