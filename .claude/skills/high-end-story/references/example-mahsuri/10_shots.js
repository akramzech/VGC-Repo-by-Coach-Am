// The 23 finished scenes of "Sumpahan Mahsuri" (times and captions are in beats.json). Read for staging ideas; draw new ones for a new story.
const treePlate = scenePlate(23, DUSK, (g, r) => {
  g.fillStyle = css('#ffe6a8'); g.beginPath(); g.arc(250,1030,92,0,TAU); g.fill();
  clouds(g,r,[[250,330,720,66],[860,560,620,60],[380,760,560,42]]);
  land(g,r,1070,'#5b2b52',['#5b2b52','#6e3358','#46224a']); land(g,r,1340,'#4c2634',['#4c2634','#633040','#381b2c']);
  const ends = trunk(g,620,1470,900,150,r,{ bark:'#43252a', barkDk:'#24131d', barkLt:'#c4704c', lean:.04 });
  const pal = ['#1f1a30','#322440','#57324a','#a5554a']; for (const p of ends) crown(g,p[0],p[1]-40,230,130,pal,r,{ lumps:8 }); crown(g,650,500,430,210,pal,r,{ lumps:16 });
  blades(g,-80,1180,x=>1500,420,r,['#2c1426','#5d2c38','#8a4a3c'],90,{ depth:520 }); });
function spears(g, t, at) { const th = at == null ? 0 : kf(on2(t), [[at-.5,0],[at-.22,-.3],[at,1,E.in2],[at+.18,.55,E.out3],[at+.7,.25]]);
  man(g,185,1680,1.05,1,th); man(g,990,1650,.96,-1,th*.85); }

// 1 hit
S_(0, scenePlate(11, DUSK, (g, r) => { clouds(g,r,[[200,520,700,70],[700,760,560,54],[80,1500,600,60]]);
  const cloth = rough(S([[620,-80],[1180,-80],[1180,2000],[700,2000],[640,1560],[560,1150],[548,960],[590,720],[560,330]]),6,3);
  paintRegion(g,cloth,COL.baju,r,{ size:46, cols:['#efe3cc','#dccbb2','#f6ecd8'], ang:1.45, a:.35 });
  for (let i = 0; i < 9; i++) { const y = 150+i*205+r()*60; ink(g,catmull([[610+r()*60,y],[820,y+90+r()*60],[1120,y+120+r()*140]],false,12),26+r()*26,{ col:COL.bajuSh, a:.8, t0:.5, t1:.5 }); }
  ink(g,densify(cloth.slice(Math.floor(cloth.length*.45)).concat([cloth[0]]),false,8),9,{ col:P.ink, t0:0, t1:0, min:.6 });
  ink(g,catmull([[900,-60],[860,620],[930,1180],[905,1980]],false,16),120,{ col:COL.selendang, t0:0, t1:0, min:.85 }); }),
  (g,l,t,s) => { const hit = .35, sh = t > hit ? Math.exp(-(t-hit)*7)*Math.sin((t-hit)*90) : 0;
    cam(g,540+sh*16,960,1+.07*E.out2(prog(t,0))); plateDraw(g,s.p);
    const x = t < hit ? lerp(120,556,E.in2(seg(t,0,hit))) : 556 - E.out3(seg(t,hit,hit+.3))*40 + sh*14;
    spearHead(g,x,960+sh*10); if (t > hit) for (let i = -2; i <= 2; i++) ink(g,[[562,960+i*24],[606+Math.abs(i)*12,962+i*56],[650,964+i*92]],8,{ col:P.ink, a:.6 });
    impact(g,556,960,(t-hit)/.55,5); });
// 2 wide, tied
S_(1, treePlate, (g,l,t,s) => { const sh = t > 3.6 ? Math.exp(-(t-3.6)*8)*Math.sin((t-3.6)*80) : 0;
  cam(g,560+sh*9,lerp(990,1110,prog(t,1)),lerp(1.02,1.22,prog(t,1))); plateDraw(g,s.p); mahsuriFull(g,620,1480,1.08,on2(t)); spears(g,t,3.6); impact(g,560,1245,(t-3.6)/.5,9); motes(g,t,40,7,[0,500,1080,1200],'#ffd9a0',.7,3.5); });
// 3 face, she lifts her head
const facePlate = scenePlate(31, DUSK, (g, r) => { clouds(g,r,[[160,480,700,80],[420,820,460,44],[100,1080,560,40]]);
  paintRegion(g,rough(S([[790,-90],[1170,-90],[1170,2000],[760,2000],[815,1300],[780,700]]),10,6),'#3a1f27',r,{ size:40, ang:1.55, cols:['#3a1f27','#52292c','#25131e'], dry:.6 }); });
const ropes = g => { for (const y of [1640,1730]) { ink(g,catmull([[210,y],[600,y+70],[1000,y-30]],false,14),46,{ col:COL.rope, t0:0, t1:0, min:.85 }); seam(g,[[210,y+10],[600,y+82],[1000,y-18]],8,COL.wood); } };
S_(2, facePlate, (g,l,t,s) => { const u = on2(t), lift = E.io2(seg(u,4.8,5.8)); cam(g,540,lerp(985,945,prog(t,2)),lerp(1,1.1,prog(t,2))); plateDraw(g,s.p);
  faceClose(g,590,1300,1,false,{ tilt:lerp(-.3,.02,lift), open:u > 6.1, w:n1(t*1.1,9) }); ropes(g); motes(g,t,36,17,[0,400,1080,1300],'#ffd9a0',.7,4); });
// 4 born: parents and baby, golden morning
const homePlate = (seed, sky) => scenePlate(seed, sky, (g, r) => { clouds(g,r,[[240,360,600,56],[900,600,480,40]], '#a9b9c4','#fff0c8'); land(g,r,1120,'#4f6b45',['#4f6b45','#6d8250','#3b553c']); palm(g,r,120,1200,620,70,'#2f4a38'); palm(g,r,960,1190,520,-60,'#2f4a38'); land(g,r,1360,'#8a6a3c',['#8a6a3c','#a98447','#6d5230']); });
S_(3, homePlate(43, MORN), (g,l,t,s) => { const k = prog(t,3); cam(g,540,lerp(1300,1260,k),lerp(1.12,1.26,k)); plateDraw(g,s.p); rumah(g,540,1340,1.15,true);
  person(g,400,1620,1.25,1,{ head:'scarf', hc:'#2f6b66', top:'#c25a4a', bottom:'#6d3b4a' }); person(g,690,1620,1.32,-1,{ top:'#3f5d6b' }); baby(g,500,1262+Math.sin(t*2)*5,1.5); motes(g,t,50,4,[0,500,1080,1200],'#fff0b0',.9,4); });
// 5 rezeki: granary filling, coins piling
S_(4, scenePlate(47, MORN, (g, r) => { clouds(g,r,[[800,330,620,52],[200,640,420,36]],'#a9b9c4','#fff0c8'); land(g,r,1000,'#b89a45',['#b89a45','#d8b555','#8f7a35']); padi(g,r,1010,1440,900,['#c9a640','#e8c65c','#8f8a3a']); land(g,r,1490,'#7a5533',['#7a5533','#94683c','#5a3f2a']); }),
  (g,l,t,s) => { const k = prog(t,4); cam(g,540,lerp(1000,1120,E.io2(k)),lerp(1.0,1.12,k)); plateDraw(g,s.p); rumah(g,760,1180,.62,true);
    const n = Math.floor(1 + k*5); [[250,1640,1.5],[470,1690,1.35],[150,1760,1.2],[660,1650,1.25],[830,1730,1.4]].slice(0,n).forEach(([x,y,z]) => sack(g,x,y,z));
    coins(g,560,1780,Math.floor(10+k*55),300,8,1.3); motes(g,t,60,12,[0,600,1080,1200],'#ffe07a',.95,4.5); });
// 6 husband leaves for war
S_(5, scenePlate(53, STORM, (g, r) => { clouds(g,r,[[300,400,800,100],[850,650,700,90],[200,850,560,60]],'#1d1a33','#c76a5a'); land(g,r,1120,'#2e2440',['#2e2440','#41305a','#1f1830']); land(g,r,1360,'#3c2a34',['#3c2a34','#4e3440','#2a1c28']);
    for (let i = 0; i < 22; i++) { const x = 500+i*30+r()*14, y = 1120+r()*26; ink(g,[[x,y],[x+6,y-90-r()*30]],5,{ col:'#0f0b18' }); dab(g,x,y-20,22,44,0,'#0f0b18',1,r); } }),
  (g,l,t,s) => { const k = prog(t,5); cam(g,540,1060,lerp(1.14,1.0,k)); plateDraw(g,s.p); rumah(g,180,1500,.95,true);
    person(g,215,1372,.55,1,{ head:'scarf', top:'#e9dcc4' }); man(g,lerp(560,800,k),lerp(1620,1520,k)+Math.abs(Math.sin(t*5))*8,lerp(1.15,.85,k),1,0); motes(g,t,30,21,[0,500,1080,1200],'#c9b8e0',.5,3); });
// 7 Wan Mahora at her window
const hallPlate = scenePlate(59, NIGHT, (g, r) => { paintRegion(g,[[-120,-120],[1200,-120],[1200,2040],[-120,2040]],'#3a1c26',r,{ size:60, ang:1.55, cols:['#3a1c26','#4a2430','#2c141e'], dry:.5 });
  const win = [[200,420],[880,420],[880,1460],[200,1460]]; g.save(); path(g,win); g.clip(); paintSky(g,1280,2000,DUSK,r); clouds(g,r,[[500,820,600,56]]); palm(g,r,300,1500,640,60,'#2a1730'); palm(g,r,800,1520,520,-40,'#2a1730'); g.restore();
  for (const x of [200,880]) ink(g,[[x,420],[x,1460]],56,{ col:'#7a4a2e', t0:0, t1:0, min:.95 });
  for (const y of [420,1460]) ink(g,[[150,y],[930,y]],56,{ col:'#7a4a2e', t0:0, t1:0, min:.95 });
  for (let x = 250; x < 860; x += 76) ink(g,[[x,1240],[x,1440]],18,{ col:'#5a3424', t0:0, t1:0, min:.9 }); ink(g,[[200,1240],[880,1240]],26,{ col:'#7a4a2e', t0:0, t1:0, min:.95 }); });
const MAHORA = { baju:'#3f6b58', bajuSh:'#274a40', scarf:'#5a2f7a', scarfSh:'#371c52', pin:true, rim:'#ffb060', lips:'#8a1f2c' };
S_(6, hallPlate, (g,l,t,s) => { const k = prog(t,6); cam(g,540,960,lerp(1.0,1.1,k)); plateDraw(g,s.p); faceClose(g,600,1340,.88,false,{ ...MAHORA, open:true, narrow:true, brow:.3 }); });
// 8 jealousy: eyes close-up, Mahsuri small in the light
S_(7, scenePlate(61, NIGHT, (g, r) => {}), (g,l,t,s) => { const k = prog(t,7); plateDraw(g,s.p);
  g.save(); path(g,[[-50,-50],[1130,-50],[1130,900],[-50,1010]]); g.clip(); faceClose(g,lerp(700,660,k),1560,1.75,false,{ ...MAHORA, open:true, narrow:true, brow:1 }); g.restore();
  g.save(); path(g,[[-50,1040],[1130,930],[1130,1970],[-50,1970]]); g.clip(); curtain(g,.3); g.fillStyle = css('#ffd48a',.4); g.beginPath(); g.arc(540,1500,330,0,TAU); g.fill(); mahsuriStand(g,540,1800,1.35,t); g.restore();
  ink(g,[[-50,1025],[1130,915]],24,{ col:'#12070f', t0:0, t1:0, min:.95 }); });
function mahsuriStand(g,x,y,k,t) { person(g,x,y,k,-1,{ head:'scarf', top:'#e9dcc4', bottom:'#6d3b4a' }); }
// 9 Deraman seen at the house, someone watching
S_(8, homePlate(67, DUSK), (g,l,t,s) => { const k = prog(t,8); cam(g,lerp(500,580,k),1280,1.08); plateDraw(g,s.p); rumah(g,560,1400,1.15,true);
  person(g,625,1268,.72,-1,{ head:'scarf', top:'#e9dcc4' }); person(g,lerp(230,430,E.out2(seg(k,0,.7))),1560,1.05,1,{ top:'#a0622f', hc:'#2f6b66' });
  g.save(); g.translate(lerp(60,0,k),0); fillPts(g,S([[860,2000],[840,1500],[900,1330],[880,1180],[940,1080],[1040,1070],[1100,1160],[1200,1300],[1200,2000]]),'#14081a'); ink(g,catmull([[842,1520],[900,1330],[884,1180],[940,1082],[1040,1072]],false,12),10,{ col:'#e0784a' }); g.restore(); });
// 10 her chance
S_(9, hallPlate, (g,l,t,s) => { const k = prog(t,9); cam(g,540,lerp(1000,940,k),lerp(1.15,1.4,k)); plateDraw(g,s.p); curtain(g,.35); faceClose(g,600,1340,.9,false,{ ...MAHORA, open:true, narrow:true, smile:true, brow:.6 }); });
// 11 the rumour
S_(10, scenePlate(71, STORM, (g, r) => { paintRegion(g,[[-120,-120],[1200,-120],[1200,2040],[-120,2040]],'#5a1423',r,{ size:70, cols:['#5a1423','#74202b','#3c0c1a'], dry:.6 }); }),
  (g,l,t,s) => { const k = prog(t,10); cam(g,540,960,1+.12*k); plateDraw(g,s.p);
    [[60,1500,3.1,1],[1020,1430,3.0,-1],[330,1900,2.7,1],[800,1980,2.9,-1]].forEach(([x,y,z,f],i) => { g.save(); g.globalAlpha = seg(t,T_[10]+i*.12,T_[10]+i*.12+.2); man(g,x+n1(t*3,i)*6,y+380,z,f,0); g.restore(); }); });
// 12 nobody defends her
S_(11, scenePlate(73, NIGHT, (g, r) => { paintRegion(g,[[-120,-120],[1200,-120],[1200,2040],[-120,2040]],'#1c1830',r,{ size:60, cols:['#1c1830','#262042','#130f22'], dry:.5 });
    fillPts(g,[[600,330],[960,330],[960,1330],[600,1330]],css('#6b7ab0')); land(g,r,1330,'#2a2038',['#2a2038','#372a48','#1c1528']); fillPts(g,[[600,1330],[960,1330],[760,2040],[60,2040]],css('#9fb0e0',.22)); for (const x of [600,960]) ink(g,[[x,310],[x,1340]],44,{ col:'#0c0814', t0:0, t1:0, min:.95 }); }),
  (g,l,t,s) => { const k = prog(t,11); cam(g,540,1190,lerp(1.18,1.0,E.out2(k))); plateDraw(g,s.p); person(g,310,1620,1.3,1,{ head:'scarf', top:'#e9dcc4', bottom:'#6d3b4a', rim:'#aab8ff' }); });
// 13 tied to the tree
S_(12, treePlate, (g,l,t,s) => { const k = prog(t,12); cam(g,590,lerp(1230,1180,k),lerp(1.55,1.7,k)); plateDraw(g,s.p); mahsuriFull(g,620,1480,1.08,on2(t));
  for (let i = 0; i < 2; i++) { const u = E.out3(seg(t,T_[12]+i*.25,T_[12]+i*.25+.45)); if (u > 0) ink(g,catmull([[480,1150+i*60],[480+u*140,1180+i*60],[480+u*290,1145+i*60]],false,10),16,{ col:COL.rope, t0:0, t1:0, min:.9 }); } });
// 14 her parents beg with everything they own
S_(13, treePlate, (g,l,t,s) => { const k = prog(t,13); cam(g,lerp(440,560,k),lerp(1400,1340,k),lerp(1.5,1.32,k)); plateDraw(g,s.p); mahsuriFull(g,790,1470,.9,on2(t));
  kneel(g,330,1640,1.15,'scarf','#2f6b66','#c25a4a',t); kneel(g,170,1700,1.22,'tanjak','#c99a3e','#3f5d6b',t+.6);
  sack(g,500,1700,.9); sack(g,610,1745,.8); coins(g,480,1770,34,150,8,1); });
function kneel(g,x,y,k,head,hc,top,t) { const b = Math.sin(t*2.4)*.05; const T = p => xf(p, mat(x,y,b,k));
  cels(g,T(S([[-90,0],[-70,-70],[10,-80],[80,-40],[96,0]])),{ base:'#4a2a40', sh:'#321c2e', sw:16, rim:'#ffc77a', rw:4, lw:4 });
  cels(g,T(S([[-52,-60],[-30,-190],[30,-206],[66,-150],[44,-60]])),{ base:top, sh:'#3a2436', sw:20, rim:'#ffc77a', rw:4, lw:4 });
  ink(g,T(catmull([[20,-170],[70,-120],[138,-138]],false,10)),30*k,{ col:top, t0:0, t1:0, min:.7 }); cels(g,T(scallop(146,-140,17,4,3,.9)),{ base:COL.skin, lw:3 });
  cels(g,T(S([[0,-262],[34,-272],[58,-246],[68,-230],[54,-222],[46,-204],[18,-202],[-2,-220]])),{ base:COL.skin, sh:COL.skinSh, sw:10, lw:3.5 });
  if (head === 'scarf') cels(g,T(S([[-10,-246],[4,-288],[40,-290],[58,-264],[30,-262],[10,-228],[14,-190],[-30,-170],[-32,-228]])),{ base:hc, sh:'#1f4a47', sw:10, lw:3.5 });
  else cels(g,T([[-4,-248],[2,-290],[20,-318],[30,-284],[60,-268],[56,-250]]),{ base:hc, sh:'#7f5a26', sw:10, lw:3.5 });
  seam(g,T([[34,-244],[48,-240]]),4,'#1d1216'); }
// 15 nobody listens: the village turns its back, her parents large in front
S_(14, treePlate, (g,l,t,s) => { const k = prog(t,14); cam(g,540,1150,lerp(1.05,1.15,k)); plateDraw(g,s.p); curtain(g,.25); mahsuriFull(g,620,1480,1.0,on2(t));
  [[150,1660,1.8,-1],[925,1640,1.8,1]].forEach(([x,y,z,f]) => man(g,x+f*E.io2(k)*50,y,z,f,0));
  kneel(g,215,1960,1.95,'scarf','#2f6b66','#c25a4a',t);
  g.save(); g.translate(1800,0); g.scale(-1,1); kneel(g,915,1975,2.0,'tanjak','#c99a3e','#3f5d6b',t+.6); g.restore(); });
// 16 spear after spear
S_(15, treePlate, (g,l,t,s) => { const hits = [41.55,42.35,43.3]; let h = 0; for (const x of hits) if (t >= x) h = x;
  const sh = h ? Math.exp(-(t-h)*9)*Math.sin((t-h)*80) : 0; cam(g,590+sh*14,1220,lerp(1.5,1.7,prog(t,15))); plateDraw(g,s.p); mahsuriFull(g,620,1480,1.08,on2(t));
  const i = hits.indexOf(h), next = hits.find(x => x > t) ?? h; const th = kf(t,[[next-.35,0],[next,1,E.in2],[next+.2,.5,E.out3]]); man(g,215,1600,.9,1,th); man(g,985,1590,.85,-1,th);
  if (h) impact(g,[545,640,585][i],[1215,1300,1160][i],(t-h)/.45,9+i); });
// 17 she cannot take it any more
S_(16, facePlate, (g,l,t,s) => { const k = prog(t,16); cam(g,540,lerp(960,930,k),lerp(1.12,1.28,k)); plateDraw(g,s.p); curtain(g,.18*k);
  faceClose(g,590,1300,1,false,{ tilt:lerp(-.34,-.12,E.io2(seg(t,45.7,46.6))), open:t > 45.9, brow:-.7, tear:seg(t,45.2,47.2), w:n1(t*1.1,9) }); ropes(g); });
// 18 the family keris
S_(17, scenePlate(41, [[0,'#120c1e'],[900,'#35172c'],[2040,'#150a14']], (g, r) => {
    fillPts(g,[[430,-100],[650,-100],[980,1500],[100,1500]],css('#ff9a4a',.14));
    const cl = rough([[90,830],[640,520],[1010,1080],[450,1420]],9,9); paintRegion(g,cl,'#b7862f',r,{ size:44, cols:['#c99a3e','#a87629','#d9a84c'], edge:8 });
    for (const [k,w] of [[.87,16],[.8,6]]) { const q = cl.map(p => [540+(p[0]-540)*k, 970+(p[1]-970)*k]); ink(g,q.concat([q[0]]),w,{ col:'#6d2430', t0:0, t1:0, min:.9, a:.9 }); } }),
  (g,l,t,s) => { const k = prog(t,17); cam(g,540,960,1+.12*E.io2(k)); plateDraw(g,s.p);
    g.save(); g.globalAlpha = .45; g.fillStyle = '#2a1408'; g.beginPath(); g.ellipse(575,1019,450,44,-.5,0,TAU); g.fill(); g.restore();
    const blade = keris(g,330,1130,-.5,1.08), q = seg(t,47.5,48.3);
    if (q > 0 && q < 1) { g.save(); path(g,blade); g.clip(); g.translate(330+q*640,1130-q*350); g.rotate(-.5); g.fillStyle = css('#fff7dd',.85); g.fillRect(-40,-90,46,180); g.restore(); }
    motes(g,t,30,29,[0,300,1080,1300],'#ffcf86',.55,3); }, { type:'dip', dur:.3, color:'#000' });
// 19 before she goes, she swears
S_(18, scenePlate(79, STORM, (g, r) => { clouds(g,r,[[300,420,900,120],[800,700,760,100],[200,950,600,70]],'#141228','#d8685a'); land(g,r,1620,'#20162c',['#20162c','#2c1e3a','#150f20']); }),
  (g,l,t,s) => { const k = prog(t,18); cam(g,540,960,1+.1*k); plateDraw(g,s.p); const w = Math.sin(t*6)*.6 + n1(t*3,4);
    faceClose(g,590,1300,1,false,{ tilt:.12, open:true, brow:-.3, w:w*2.4 }); motes(g,t*5,70,33,[0,200,1080,1600],'#e8b080',.8,4.5); });
// 20 Langkawi will know no peace
S_(19, scenePlate(83, STORM, (g, r) => { clouds(g,r,[[200,330,900,150],[860,520,900,130],[420,730,800,90]],'#0c0b1c','#8a4a62');
    paintRegion(g,[[-120,1180],[1200,1180],[1200,2040],[-120,2040]],'#1d2440',r,{ size:36, stretch:5, cols:['#1d2440','#2a3458','#141a30'], dry:.3 });
    paintRegion(g,rough(S([[40,1190],[180,1050],[300,1010],[380,900],[470,1000],[560,860],[660,990],[800,1040],[930,1120],[1040,1190]]),6,4),'#171020',r,{ size:30, cols:['#171020','#22182e'] });
    for (const [x,y,h] of [[210,1190,200],[760,1150,240],[880,1180,170]]) palm(g,r,x,y,h,h*.28,'#0e0a16'); }),
  (g,l,t,s) => { const k = prog(t,19); cam(g,540,lerp(1000,960,k),lerp(1.2,1.04,k)); plateDraw(g,s.p);
    for (const [at,x] of [[51.9,300],[53.4,780]]) { const q = seg(t,at,at+.35); if (q > 0 && q < 1) { curtain(g,0); g.fillStyle = css('#dfe0ff',.4*(1-q)); g.fillRect(-200,-200,1500,2400); ink(g,[[x,-50],[x-70,330],[x+20,360],[x-90,720],[x-30,740],[x-80,930]],22*(1-q)+4,{ col:'#f4f0ff', min:.5 }); } }
    for (let i = 0; i < 140; i++) { const x = (hash(i,1)*1400 - t*500) % 1400, y = (hash(i,2)*2000 + t*2300) % 2000; ink(g,[[(x+1400)%1400-150,y],[(x+1400)%1400-172,y+80]],3,{ col:'#aab4d8', a:.5 }); } });
// 21 seven generations
S_(20, scenePlate(89, NIGHT, (g, r) => { clouds(g,r,[[300,500,700,70],[800,880,500,40]],'#0d0c22','#6a5080'); land(g,r,1560,'#120d1e',['#120d1e','#1b1430','#0c0914']); }),
  (g,l,t,s) => { plateDraw(g,s.p); for (let i = 0; i < 7; i++) { const u = E.out3(seg(t,54.6+i*.13,54.6+i*.13+.3)); if (u <= 0) continue; const x = 100+i*147, y = 1600 - 40*Math.sin(i/6*Math.PI);
      g.fillStyle = css('#ffcf72',.2*u); g.beginPath(); g.arc(x,y-270,95,0,TAU); g.fill();
      person(g,x,y,.66+.03*((i%3)-1),i%2?1:-1,{ head:i%2?'scarf':'tanjak', top:'#2a1f3c', bottom:'#1a1228', hc:'#3a2a50', rim:'#ffcf72' });
      cels(g,S([[x,y-370-20*u],[x+15,y-338],[x,y-320],[x-15,y-338]]),{ base:'#ffd873', lw:0 }); } });
// 22 the blessing that came with her
S_(21, scenePlate(47, DUSK, (g, r) => { clouds(g,r,[[800,330,620,52],[200,640,420,36]]); land(g,r,1000,'#8a5a3c',['#8a5a3c','#a8743f','#6a4030']); padi(g,r,1010,1440,900,['#a8743f','#c89250','#6a5030']); land(g,r,1490,'#4a2c28',['#4a2c28','#5e3830','#341e20']); }),
  (g,l,t,s) => { const k = prog(t,21); cam(g,540,lerp(1100,1000,k),lerp(1.14,1.02,k)); plateDraw(g,s.p); rumah(g,760,1180,.62,false);
    [[250,1640,1.5],[470,1690,1.35],[150,1760,1.2],[660,1650,1.25],[830,1730,1.4]].forEach(([x,y,z]) => sack(g,x,y,z)); coins(g,560,1780,65,300,8,1.3); curtain(g,.45*E.io2(k)); });
// 23 not enough to buy her life
S_(22, treePlate, (g,l,t,s) => { const k = prog(t,22); cam(g,590,lerp(1330,1180,E.io2(k)),lerp(1.5,1.1,E.io2(k))); plateDraw(g,s.p); curtain(g,.2+.15*k);
  sack(g,430,1600,.9); sack(g,780,1580,.8); coins(g,600,1640,48,220,12,1);
  ink(g,catmull([[500,1520],[600,1470+Math.sin(t*2)*14],[700,1525],[800,1490+Math.sin(t*2+1)*22]],false,14),54,{ col:COL.selendang, t0:.1, t1:.5 });
  motes(g,t,40,39,[0,500,1080,1200],'#ffffff',.6,3.5); });

// ---- captions: follow the voice ----
