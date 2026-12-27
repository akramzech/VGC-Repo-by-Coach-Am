// more cast and props in the same hand-drawn (v1) style
const DUSK = [[0,'#241a42'],[560,'#6b2f5c'],[900,'#d4574a'],[1120,'#f59a4e'],[1280,'#ffd48a'],[1920,'#8a3f45']];
const MORN = [[0,'#3f7fa8'],[600,'#8fc3c6'],[1000,'#ffe2ad'],[1300,'#ffc77a'],[1920,'#8a6a3a']];
const STORM = [[0,'#0e0f1f'],[500,'#262845'],[950,'#4a3f5c'],[1200,'#8a5560'],[1920,'#1a1020']];
const NIGHT = [[0,'#0f1230'],[700,'#24305a'],[1150,'#3f4a72'],[1920,'#14101e']];
function clouds(g, r, list, body = '#6e3158', lit = '#ffb46a') { for (const [x,y,l,th] of list) stratus(g, x, y, l, th, body, lit, r, { litA:0.7 }); }
function impact(g, x, y, k, seed) { if (k < 0 || k > 1) return; const r = RNG(seed);
  for (let i = 0; i < 16; i++) { const a = i/16*TAU + r()*.3, r0 = 50 + E.out3(k)*(110+r()*90), r1 = r0 + (1-k)*(90+r()*160); ink(g, [pol([x,y],a,r0), pol([x,y],a,(r0+r1)/2), pol([x,y],a,r1)], 14*(1-k)+2, { col:'#fff1c9', t0:.4, t1:.6, a:1-k*k }); }
  if (k < .2) { g.fillStyle = css('#fff4d6', (1-k/.2)*.7); g.beginPath(); g.arc(x, y, 70+k*420, 0, TAU); g.fill(); } }
function scenePlate(seed, sky, fn) { return () => ({ p: makePlate(-100,-100,1280,2340,1.2, g => { const r = RNG(seed);
  g.translate(-100,-100); paintSky(g,1280,2340,sky,r); g.translate(100,100); fn(g, r); paperOver(g,1280,2340,.3); }) }); }
function land(g, r, y, col, cols, rough_ = 7) { paintRegion(g, rough(S([[-120,y],[140,y-60],[330,y+10],[520,y-50],[780,y+20],[980,y-40],[1200,y+10],[1200,2260],[-120,2260]]),rough_,8), col, r, { size:40, cols, dry:.35 }); }
function palm(g, r, x, y, h, lean, col) { const top = [x+lean, y-h];
  ink(g, catmull([[x,y],[x+lean*.3,y-h*.55],top],false,14), h*.06, { col, t0:0, t1:0, min:.6 });
  for (let i = 0; i < 7; i++) { const a = -Math.PI/2 + (i-3)*.52, L = h*(.34+.08*r()); const c = catmull([top, pol(top,a,L*.6), [top[0]+Math.cos(a)*L, top[1]+Math.sin(a)*L*.5 + L*.35]],false,10); fillPts(g, rib(c, h*.14, .2, .9), col); } }
// Malay stilt house; (x,y) = ground centre
function rumah(g, x, y, k, lit = false) { const T = p => xf(p, mat(x,y,0,k));
  for (const sx of [-230,-80,80,230]) cels(g, T([[sx-13,-130],[sx+13,-130],[sx+15,0],[sx-15,0]]), { base:'#3a2230', lw:3 });
  cels(g, T([[-270,-360],[270,-360],[270,-125],[-270,-125]]), { base:'#7a4a3a', sh:'#52302e', sw:40, rim:'#e8a466', rw:6, lw:4 });
  for (let i = -250; i <= 250; i += 34) seam(g, T([[i,-355],[i+2,-130]]), 3*k, '#452a28', i, .7);
  cels(g, T([[-340,-348],[-150,-505],[0,-535],[150,-505],[340,-348],[240,-362],[0,-430],[-240,-362]]), { base:'#4b2a38', sh:'#301a2a', sw:30, rim:'#c4704c', rw:6, lw:4 });
  cels(g, T([[-240,-362],[0,-430],[240,-362]]), { base:'#8a5a44', lw:3 });
  for (const wx of [-170,170]) cels(g, T([[wx-48,-300],[wx+48,-300],[wx+48,-190],[wx-48,-190]]), { base: lit ? '#ffcf72' : '#2c1a28', lw:5 });
  cels(g, T([[-55,-315],[55,-315],[55,-128],[-55,-128]]), { base: lit ? '#ffb85a' : '#24131f', lw:5 });
  for (let i = 0; i < 4; i++) cels(g, T([[-70-i*9,-128+i*32],[70+i*9,-128+i*32],[70+i*9,-112+i*32],[-70-i*9,-112+i*32]]), { base:'#5c382f', lw:3 });
}
// standing person, y = feet; height about 430*k. o: {top, bottom, head: scarf|tanjak, hc, face}
function person(g, x, y, k, face, o = {}) { const T = p => xf(p, mat(x, y, 0, k*face, k)), C_ = (p, b, sh) => cels(g, T(p), { base:b, sh, sw:18, rim:o.rim || '#ffc77a', rw:4, lw:3.5*k });
  C_(S([[-48,-200],[46,-200],[64,-6],[20,0],[4,-120],[-22,0],[-66,-6]]), o.bottom || '#5a2f45', '#361c31');
  C_(S([[-52,-338],[-6,-356],[44,-340],[60,-230],[56,-178],[0,-170],[-58,-178],[-62,-238]]), o.top || '#3f5d6b', '#263a49');
  C_(S([[-48,-326],[-74,-250],[-62,-182],[-44,-192],[-48,-250],[-28,-300]]), o.top || '#3f5d6b', '#263a49');
  C_(S([[-20,-418],[12,-428],[34,-404],[38,-390],[46,-382],[34,-374],[30,-356],[4,-348],[-20,-366]]), '#c98d6a', '#94584c');
  if (o.head === 'scarf') C_(S([[-34,-404],[-20,-444],[18,-448],[42,-418],[28,-408],[8,-424],[-6,-390],[2,-348],[20,-318],[-30,-300],[-52,-340]]), o.hc || '#7c2f37', '#4f1c2a');
  else { C_(S([[-28,-404],[-18,-436],[20,-440],[38,-414],[4,-416]]), o.hc || '#c99a3e', '#7f5a26'); C_([[-26,-420],[-6,-470],[8,-432]], o.hc || '#c99a3e', '#7f5a26'); }
  seam(g, T([[18,-398],[28,-397]]), 4*k, '#1d1216');
}
function baby(g, x, y, k) { cels(g, xf(S([[-55,-8],[-20,-36],[40,-24],[62,4],[20,30],[-40,24]]), mat(x,y,-.25,k)), { base:'#f2d89a', sh:'#c89a5e', sw:14, lw:4 });
  cels(g, xf(scallop(0,0,21,3,3,1), mat(x-30*k,y-14*k,0,k)), { base:'#d59a74', lw:3 }); }
function coins(g, x, y, n, spread, seed, k = 1) { const r = RNG(seed);
  for (let i = 0; i < n; i++) { const u = r()*2-1, cx = x + u*spread, cy = y - (1-u*u)*r()*spread*.38 + r()*16; const p = xf(scallop(0,0,20*k,seed+i,2,.5), mat(cx,cy,(r()-.5)*.5));
    cels(g, p, { base:'#e2b04a', sh:'#a87629', sw:5, rim:'#fff0b0', rw:3, lw:2 }); } }
function sack(g, x, y, k) { const T = p => xf(p, mat(x,y,0,k));
  cels(g, T(S([[-70,-10],[-84,-90],[-44,-148],[-58,-180],[0,-160],[56,-182],[44,-146],[86,-86],[72,-8],[0,4]])), { base:'#c8a86a', sh:'#917040', sw:24, rim:'#ffe0a0', rw:5, lw:4 });
  ink(g, T([[-44,-146],[0,-136],[44,-146]]), 9*k, { col:'#6d2430' });
  for (let i = 0; i < 26; i++) { const h = hash(i, 5), j = hash(i, 9); dab(g, x+(h-.5)*170*k, y-6+j*14*k, 14*k, 6*k, h*3, '#ffd873', .95, RNG(i+1)); } }
function padi(g, r, y0, y1, n, cols) { for (let i = 0; i < n; i++) { const x = -100 + r()*1280, y = lerp(y0, y1, Math.pow(r(), .8)), h = 30 + (y-y0)/(y1-y0)*90;
  ink(g, catmull([[x,y],[x+6,y-h*.6],[x+18+r()*14,y-h]],false,4), 4, { col:css(jit(cols[Math.floor(r()*cols.length)],r,14)), t0:0, t1:.9, seed:i });
  if (r() < .35) dab(g, x+22, y-h+6, 18, 8, .8, '#ffd873', .9, r); } }
// profile close-up used for Mahsuri (and Wan Mahora with other colours); faces left unless flip
function faceClose(g, x, y, sc, flip, o) { const M = mat(x, y, o.tilt || 0, sc*(flip ? -1 : 1), sc), Q = p => xf(offsetPts(p, -590, -1300), M), w = o.w || 0;
  cels(g, Q(S([[360,1330],[520,1270],[700,1290],[900,1430],[980,2050],[230,2050],[280,1620]])), { base:o.baju || COL.baju, sh:o.bajuSh || COL.bajuSh, sw:80, rim:o.rim || COL.rim, rw:14, lw:8 });
  cels(g, Q(S([[560,640],[720,700],[790,880],[800+w*24,1150],[860+w*50,1420],[730+w*30,1400],[660,1200],[560,900]])), { base:o.scarfSh || COL.selSh, lw:6 });
  cels(g, Q(S([[520,1200],[660,1150],[680,1340],[560,1380],[500,1300]])), { base:COL.skinSh, lw:5 });
  const face = [[470,760],[560,700],[680,760],[710,930],[665,1100],[575,1200],[470,1222],[420,1205],[406,1168],[420,1148],[398,1128],[414,1108],[392,1092],[404,1072],[350,1050],[352,1028],[400,968],[414,930],[402,895],[420,820]];
  cels(g, Q(catmull(face,true,4)), { base:COL.skin, sh:COL.skinSh, sw:46, rim:o.rim || COL.rim, rw:14, lw:7 });
  const br = o.brow || 0;
  seam(g, Q(catmull([[420,892+br*26],[470,872],[532,886-br*30]],false,8)), 12, COL.hair);
  if (!o.open) { seam(g, Q(catmull([[432,942],[466,956],[510,944]],false,8)), 9, COL.hair); for (const xx of [444,464,488]) seam(g, Q([[xx,954],[xx-9,970]]), 4, COL.hair); }
  else { cels(g, Q(S([[432,940],[470,922],[506,938],[468,956]])), { base:'#f4e6d4', lw:0 }); cels(g, Q(S([[440,932],[462,928],[466,952],[444,952]])), { base:'#2a140f', lw:0 }); seam(g, Q(catmull([[428,940],[470,916+(o.narrow?18:0)],[516,936]],false,8)), 11, COL.hair); }
  if (o.tear > 0) cels(g, Q(S([[462,968+o.tear*120],[474,990+o.tear*120],[462,1004+o.tear*120],[450,990+o.tear*120]])), { base:'#cfe8ff', lw:3 });
  seam(g, Q(o.smile ? catmull([[398,1108],[432,1118],[462,1092]],false,8) : [[398,1106],[432,1112],[456,1104]]), 8, o.lips || '#6b2b2c');
  cels(g, Q(S([[450,720],[560,672],[520,760],[450,830],[418,860],[414,790]])), { base:COL.hair, lw:4 });
  cels(g, Q(S([[408,800],[430,690],[540,612],[680,640],[780,760],[812,940],[850+w*14,1180],[760,1250],[690,1130],[668,940],[610,790],[510,732],[452,752]])), { base:o.scarf || COL.selendang, sh:o.scarfSh || COL.selSh, sw:44, rim:o.rim || COL.rim, rw:14, lw:8 });
  if (o.pin) for (const [px,py] of [[560,628],[610,626],[660,640]]) cels(g, Q(S([[px,py-34],[px+18,py],[px,py+18],[px-18,py]])), { base:'#f0c45a', rim:'#fff2b8', rw:4, lw:4 });
}
