// Satu fungsi untuk setiap id babak dalam projek.json. Pulangkan {scene,cam,tick(t)}; t = saat dari mula babak, D = tempoh babak.
// Tiga babak ini contoh permulaan sahaja (darat, studio, bawah air). Ganti dengan babak cerita sebenar.
export const beats={
1:({K,W,cam,A,D})=>{const s=W.land('gold');const a=K.orang({gaya:'cacak',baju:'#c8352f'}),b=K.orang({gaya:'tudung',kain:'#2f7f8f',baju:'#e0a02c'});a.position.set(-.62,0,0);a.rotation.y=.25;b.position.set(.62,0,-.35);b.rotation.y=-.25;s.add(a,b);const c=cam(34,[0,1.9,8],[0,1.7,0]);
 return{scene:s,cam:c,tick:t=>{const e=A.spring(t,.7,.3),bl=Math.max(0,1-Math.abs(t-1.7)*12);a.userData.pose({kanan:[1.5*e+.08*Math.sin(t*7)*e,.5*e+.12,.5*e+.15],kiri:[0,.14+.03*Math.sin(t*2),.2],pandang:[.7*e,.5*e],kepala:[-.12*e,.2*e,0],mulut:[.6,.2+.7*e*Math.abs(Math.sin(t*8))],kening:e,kelip:bl});
  b.userData.pose({kiri:[.1,.12,.3],kanan:[.1,.12,.3],pandang:[-.7+.9*A.S(t,1,1.3),.45*A.S(t,1,1.3)],kepala:[0,-.3+.35*A.S(t,1,1.4),0],mulut:[.5+.3*A.S(t,1.2,1.4),.2+.55*A.S(t,1.2,1.4)],kening:A.S(t,1.2,1.4),kelip:Math.max(0,1-Math.abs(t-.6)*12)});
  A.look(c,[.35-.25*A.S(t,0,D)+.03*A.wob(t),1.85,7.9-.9*A.S(t,0,D)],[0,1.72,0],.006*A.wob(t,3))}}},
2:({K,W,cam,A,D,THREE})=>{const s=W.studio();const g=new THREE.Group();s.add(g);const L=[];for(let i=0;i<12;i++){const b=K.boat(['#b3322d','#1f6d64','#c98a1f'][i%3]);b.scale.setScalar(.2);b.position.set((i%3-1)*1.5,.24,-2.6+Math.floor(i/3)*1.45);b.rotation.y=.5;g.add(b);L.push(b)}const c=cam(42,[0,5.4,9],[0,.2,0]);
 return{scene:s,cam:c,tick:t=>{L.forEach((b,i)=>{const e=A.spring(t,.2+i*.09,.28);b.visible=e>0;b.scale.setScalar(.2*Math.max(.01,e));b.position.y=.24+.8*(1-A.cl((t-.2-i*.09)/.18))});g.rotation.y=-.12+.1*t;A.look(c,[.05*A.wob(t),5.8+.4*A.S(t,0,D),10-.6*A.S(t,0,D)],[0,.3,-.2])}}},
3:({K,W,cam,A,D})=>{const s=W.under({floor:-2.6});const l=K.seal();s.add(l);W.bubbles(s,.5,-.5,.6,26,.5,2);const c=cam(40,[0,.2,8],[0,.1,0]);
 return{scene:s,cam:c,tick:t=>{l.position.set(A.lerp(-2.4,.5,A.S(t,-.3,D)),.2+.12*Math.sin(t*1.6),0);l.rotation.set(.12*Math.sin(t*1.7),-.55,.08*Math.sin(t*1.6+1));for(const[m,q,b]of l.userData.flip)m.rotation.x=q*(b+.38*Math.sin(t*(b>1.5?4.4:7)));A.look(c,[.1*A.wob(t),.2,8-.7*A.S(t,0,D)],[0,.15,0])}}},
};
