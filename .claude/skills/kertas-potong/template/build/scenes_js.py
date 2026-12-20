# GSAP per scene, synced to the recorded VO. V(t) = local scene time of absolute VO time t (seconds).
JS = {}

JS['s01'] = r'''
tl.fromTo('#s01-kick',{opacity:0,y:-24},{opacity:1,y:0,duration:.5,ease:'power3.out'},e);
tl.fromTo('#s01-t1',{opacity:0,filter:'blur(10px)'},{opacity:1,filter:'blur(0px)',duration:.5,ease:'power3.out'},e+.3);
tl.fromTo('#s01-t2',{opacity:0,filter:'blur(10px)'},{opacity:1,filter:'blur(0px)',duration:.5,ease:'power3.out'},V(2.3));
tl.fromTo('#s01-strip',{opacity:0,x:-80},{opacity:1,x:0,duration:.6,ease:'power3.out'},V(4.3));
tl.fromTo('#s01-ship',{x:320},{x:0,duration:D-e-0.4,ease:'sine.out'},e);
'''

JS['s02'] = r'''
tl.fromTo('#s02-t1',{opacity:0,filter:'blur(8px)'},{opacity:1,filter:'blur(0px)',duration:.4,ease:'power3.out'},e);
tl.fromTo('#s02-t2',{opacity:0},{opacity:1,duration:.4},e+.3);
popFig(figs[0],e+.2);
q('.stp').forEach((s,i)=>tl.fromTo(s,{y:170,opacity:0},{y:0,opacity:1,duration:.5,ease:'back.out(1.1)'},V(10.4)+i*0.3));
capIn(V(10.5));
'''

JS['s03'] = r'''
hdr(e);
tl.fromTo(figs[0],{x:-300,opacity:0},{x:0,opacity:1,duration:1.2,ease:'power2.out'},V(15.9));
tl.fromTo(figs[1],{x:300,opacity:0},{x:0,opacity:1,duration:1.2,ease:'power2.out'},V(16.0));
popTag(tg('James Brooke'),V(17.2));
tl.fromTo('#s03-sh1',{x:420,opacity:0},{x:0,opacity:1,duration:1.4,ease:'power2.out'},V(18.3));
tl.fromTo('#s03-sh2',{x:420,opacity:0},{x:0,opacity:1,duration:1.4,ease:'power2.out'},V(18.7));
popTag(tg('Tentera Laut'),V(19.4));
capIn(V(16.6));
'''

JS['s04'] = r'''
hdr(e);
tl.fromTo('#s04-ship',{x:-320,opacity:0},{x:0,opacity:1,duration:1.3,ease:'power2.out'},e+.1);
tl.fromTo('#s04-fort',{y:40,opacity:0},{y:0,opacity:1,duration:.8,ease:'power2.out'},e+.5);
popTag(tg('HMS Dido'),V(21.9));
capIn(V(21.7));
const tf=V(22.3), T=1.5, ti=tf+T;
tl.fromTo('#s04-smoke circle',{scale:0,opacity:0,transformOrigin:'50% 50%'},{scale:1,opacity:1,duration:.45,stagger:.08,ease:'back.out(1.6)'},tf);
tl.to('#s04-smoke',{opacity:0,duration:1.2,ease:'power1.in'},tf+2.0);
tl.to('#s04-ship',{x:-16,duration:.12,ease:'power2.out'},tf);
tl.to('#s04-ship',{x:0,duration:.5,ease:'power2.inOut'},tf+.12);
tl.set('#s04-ball',{x:0,y:0,opacity:0},0);
tl.to('#s04-ball',{opacity:1,duration:.05},tf);
tl.to('#s04-ball',{x:640,duration:T,ease:'none'},tf);
tl.to('#s04-ball',{y:-133,duration:T/2,ease:'power1.out'},tf);
tl.to('#s04-ball',{y:-35,duration:T/2,ease:'power1.in'},tf+T/2);
tl.set('#s04-ball',{opacity:0},ti);
tl.fromTo('#s04-tcr',{attr:{width:0}},{attr:{width:700},duration:T,ease:'none'},tf);
tl.fromTo('#s04-boom',{scale:0,opacity:0,svgOrigin:'1478 712'},{scale:1,opacity:1,duration:.5,ease:'back.out(2)'},ti);
tl.to('#s04-boom',{opacity:0,duration:1.4,ease:'power1.in'},ti+3.0);
const db=q('#s04-debris rect'); const off=[[62,50],[-68,40],[-8,92]];
db.forEach((r,i)=>tl.fromTo(r,{x:off[i][0],y:off[i][1],opacity:0},{x:0,y:0,opacity:1,duration:.9,ease:'power3.out'},ti+.05));
tl.to('#s04-fort',{x:8,duration:.06,yoyo:true,repeat:5,ease:'none'},ti);
popTag(tg('Kubu Iban'),V(24.3)); popTag(tg('Sungai Saribas'),V(25.6));
tl.to('#s04-ship',{y:-12,duration:2.2,ease:'sine.inOut',yoyo:true,repeat:1},V(28.2));
'''

JS['s05'] = r'''
hdr(e);
[0,1,2].forEach(i=>{popFig(figs[i],V(35.2)+i*.25,0,70,.6); tl.fromTo('#s05-sp'+i,{opacity:0,y:70},{opacity:1,y:0,duration:.6,ease:'back.out(1.3)'},V(35.2)+i*.25);});
popTag(tg('Kebangkitan orang'),V(36.9));
popFig(figs[3],V(38.2));
tl.fromTo('#s05-bubble',{opacity:0,scale:.2,svgOrigin:'1330 560'},{opacity:1,scale:1,duration:.7,ease:'back.out(1.4)'},V(40.2));
tl.fromTo('#s05-flag',{opacity:0,scale:.3,svgOrigin:'1180 425'},{opacity:1,scale:1,duration:.4,ease:'back.out(2)'},V(40.9));
capIn(V(40.5));
'''

JS['s06'] = r'''
hdr(e);
tl.fromTo('#s06-map',{y:-140,opacity:0},{y:0,opacity:1,duration:.8,ease:'power3.out'},V(42.5));
tl.fromTo(['#s06-l1','#s06-l2'],{opacity:0},{opacity:1,duration:.4},V(43.4));
tl.fromTo('#s06-exp',{x:-190,opacity:0},{x:0,opacity:1,duration:1.8,ease:'power2.inOut'},V(44.4));
capIn(V(44.2));
tl.fromTo('#s06-stamp',{scale:2.6,opacity:0,svgOrigin:'1390 690'},{scale:1,opacity:1,duration:.22,ease:'power4.in'},V(48.7));
tl.to('#s06-map',{x:6,duration:.05,yoyo:true,repeat:5,ease:'none'},V(48.7)+.22);
tl.fromTo('#s06-ship',{x:300,opacity:0},{x:0,opacity:1,duration:.9,ease:'power3.out'},V(49.7));
'''

JS['s07'] = r'''
hdr(e);
popFig(figs[6],V(53.2));
[0,1,2].forEach(i=>popFig(figs[i],V(56.8)+i*.2));
popTag(tg('Ada yang'),V(57.8));
[3,4,5].forEach(i=>popFig(figs[i],V(60.6)+(i-3)*.25));
['s07-k0','s07-k1','s07-k2'].forEach((id,i)=>tl.fromTo('#'+id,{scale:0,opacity:0,transformOrigin:'50% 50%'},{scale:1,opacity:1,duration:.4,ease:'back.out(2)'},V(62.6)+i*.55));
popTag(tg('Melayu'),V(65.0)); popTag(tg('Iban'),V(65.8));
capIn(V(60.2));
'''

JS['s08'] = r'''
hdr(e);
popFig(figs[0],V(69.4),0,10,.6); popTag(tg('JB memerhati'),V(70.4));
tl.fromTo(figs[1],{x:-320,opacity:0},{x:0,opacity:1,duration:1.1,ease:'power3.out'},V(73.1));
tl.fromTo(figs[2],{x:320,opacity:0},{x:0,opacity:1,duration:1.1,ease:'power3.out'},V(73.9));
popTag(tg('Pengiran Matusin'),V(74.6)); popTag(tg('Pengiran Ersat'),V(76.0));
tl.fromTo('#s08-bolt',{opacity:0,scale:.6,svgOrigin:'968 640'},{opacity:1,scale:1,duration:.35,ease:'power2.out'},V(75.0));
capIn(V(73.4));
'''

JS['s09'] = r'''
hdr(e);
tl.fromTo('#s09-L',{x:80,opacity:0},{x:80,opacity:1,duration:.5,ease:'power2.out'},e);
tl.fromTo('#s09-R',{x:-80,opacity:0},{x:-80,opacity:1,duration:.5,ease:'power2.out'},e);
popFig(figs[0],V(77.9));
popFig(figs[5],V(78.0)); popTag(tg('Pengiran Matusin'),V(78.9));
popTag(tg('Pengiran Ersat'),V(79.4));
[1,2,3].forEach(i=>popFig(figs[i],V(79.6)+(i-1)*.2,0,30,.5));
popTag(tg('Dihormati'),V(80.4));
popFig(figs[4],V(81.3)); popTag(tg('Disokong JB'),V(82.4));
capIn(V(84.9));
tl.to('#s09-L',{x:0,duration:.9,ease:'power3.inOut'},V(87.5));
tl.to('#s09-R',{x:0,duration:.9,ease:'power3.inOut'},V(87.5));
'''

JS['s10'] = r'''
hdr(e);
popFig(figs[0],V(91.0)); popTag(tg('Sharif Masahor'),V(91.8));
popFig(figs[1],V(94.8));
tl.fromTo('#s10-stamp',{scale:2.4,opacity:0,svgOrigin:'640 470'},{scale:1,opacity:1,duration:.22,ease:'power4.in'},V(99.0));
tl.to(figs[0],{x:7,duration:.07,yoyo:true,repeat:5,ease:'none'},V(99.0)+.22);
tl.fromTo('#s10-bubble',{opacity:0,scale:.3,svgOrigin:'1500 530'},{opacity:1,scale:1,duration:.55,ease:'back.out(1.5)'},V(100.4));
capIn(V(98.4));
'''

JS['s11'] = r'''
hdr(e);
const t1=tg('Sharif Masahor'), t2=tg('Datu Patinggi');
tl.fromTo('#s11-b1',{opacity:0},{opacity:1,duration:.4},e+.1);
popTag(t1,e+.3);
tl.fromTo('#s11-a1',{opacity:0},{opacity:1,duration:.5},V(103.0));
tl.to('#s11-b1',{x:-420,duration:3.0,ease:'sine.inOut'},V(103.0));
tl.to(t1,{x:-420,duration:3.0,ease:'sine.inOut'},V(103.0));
popTag(tg('Singapura'),V(104.6));
tl.fromTo('#s11-b2',{opacity:0},{opacity:1,duration:.4},V(105.0));
popTag(t2,V(105.2));
tl.fromTo('#s11-a2',{opacity:0},{opacity:1,duration:.5},V(105.3));
tl.to('#s11-b2',{x:-760,duration:4.2,ease:'sine.inOut'},V(105.4));
tl.to(t2,{x:-760,duration:4.2,ease:'sine.inOut'},V(105.4));
popTag(tg('Melaka'),V(108.6)); popTag(tg('Sarawak'),e+.5);
capIn(V(103.6));
'''

JS['s12'] = r'''
hdr(e);
popFig(figs[0],V(111.3));
tl.fromTo('#s12-wall',{y:140,opacity:0},{y:0,opacity:1,duration:.9,ease:'power3.out'},V(114.0));
tl.fromTo('#s12-p1',{y:110,opacity:0},{y:0,opacity:1,duration:.7,ease:'power3.out'},V(114.2));
tl.fromTo('#s12-p2',{y:110,opacity:0},{y:0,opacity:1,duration:.7,ease:'power3.out'},V(114.35));
popTag(tg('Benteng dan kubu'),V(114.9));
['s12-c0','s12-c1','s12-c2'].forEach((id,i)=>tl.fromTo('#'+id,{y:90,opacity:0},{y:0,opacity:1,duration:.5,ease:'back.out(1.3)'},V(115.7)+i*.28));
popTag(tg('Meriam'),V(116.1));
capIn(V(114.6));
'''

JS['s13'] = r'''
hdr(e);
tl.fromTo('#s13-cone',{opacity:0,rotation:-9,svgOrigin:'588 472'},{opacity:.45,rotation:7,duration:D-e-0.4,ease:'sine.inOut'},V(118.6));
tl.fromTo('#s13-b1',{x:140},{x:-120,duration:D-e,ease:'sine.inOut'},e);
tl.fromTo('#s13-b2',{x:-140},{x:120,duration:D-e,ease:'sine.inOut'},e);
popTag(tg('Kubu Sungai'),V(117.6));
tl.fromTo('#s13-shield',{scale:0,opacity:0,transformOrigin:'50% 50%'},{scale:1,opacity:1,duration:.5,ease:'back.out(1.8)'},V(120.1));
popTag(tg('Aman'),V(120.5));
capIn(V(119.0));
'''

JS['s14'] = r'''
hdr(e);
popFig(figs[1],V(124.9)); popTag(tg('James Brooke'),V(125.6));
popFig(figs[0],V(127.9)); popTag(tg('Pemodal Eropah'),V(128.5)); popTag(tg('Baroness'),V(130.1));
tl.fromTo('#s14-ship',{x:-90},{x:90,duration:D-e,ease:'sine.inOut'},e);
const arcPts=[]; for(let i=0;i<6;i++){const t=(i+1)/7; arcPts.push([620+t*680, 700-Math.sin(Math.PI*t)*260-t*40]);}
const bx=480, by=735, jx=1495, jy=775, T14=1.3;
arcPts.forEach((c,i)=>{
  const id='#s14-c'+i, t0=V(128.7)+i*0.34;
  tl.set(id,{x:bx-c[0],y:by-c[1],opacity:0},0);
  tl.to(id,{opacity:1,duration:.15},t0);
  tl.to(id,{x:jx-c[0],duration:T14,ease:'none'},t0);
  tl.to(id,{y:((by+jy)/2-250)-c[1],duration:T14/2,ease:'power1.out'},t0);
  tl.to(id,{y:jy-c[1],duration:T14/2,ease:'power1.in'},t0+T14/2);
  tl.to(id,{opacity:0,duration:.15},t0+T14-0.1);
});
capIn(V(128.2));
'''

JS['s15'] = r'''
tl.fromTo('#s15-t1',{opacity:0,filter:'blur(8px)'},{opacity:1,filter:'blur(0px)',duration:.4,ease:'power3.out'},e);
tl.fromTo('#s15-t2',{opacity:0},{opacity:1,duration:.4},e+.3);
const st15=q('.stp');
st15.forEach(s=>tl.set(s,{opacity:.22},0));
const cues=[138.0,139.1,140.7,141.95,145.3,146.7,148.4];
st15.forEach((s,i)=>tl.fromTo(s,{opacity:.22,y:24},{opacity:1,y:0,duration:.5,ease:'power3.out'},V(cues[i])));
popFig(figs[0],V(149.7),0,40,.7);
tl.fromTo('#s15-flag',{y:130,opacity:0},{y:0,opacity:1,duration:.8,ease:'power3.out'},V(149.8));
capIn(V(132.8));
'''

JS['s16'] = r'''
tl.fromTo('#s16-kick',{opacity:0,y:-24},{opacity:1,y:0,duration:.5,ease:'power3.out'},e);
tl.fromTo('#s16-t1',{opacity:0,filter:'blur(10px)'},{opacity:1,filter:'blur(0px)',duration:.5,ease:'power3.out'},e+.3);
tl.fromTo('#s16-t2',{opacity:0,filter:'blur(10px)'},{opacity:1,filter:'blur(0px)',duration:.5,ease:'power3.out'},V(153.0));
tl.fromTo('#s16-strip',{opacity:0,x:-80},{opacity:1,x:0,duration:.6,ease:'power3.out'},V(154.4));
tl.fromTo('#s16-ship',{x:260},{x:0,duration:D-e-1.0,ease:'sine.out'},e);
'''
