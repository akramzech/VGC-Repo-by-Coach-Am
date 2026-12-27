// cast and props (original designs)
const COL = { baju:'#e9dcc4', bajuSh:'#b99c93', selendang:'#7c2f37', selSh:'#4f1c2a', skin:'#c98d6a', skinSh:'#94584c', hair:'#1d1216', rope:'#a98a55', wood:'#4a2e22', iron:'#8e93a0', rim:'#ffc77a' };
const S = (p, n = 6) => catmull(p, true, n);
function mahsuriFull(g, x, y, k, t) { // y = feet, k = scale (height about 430*k)
  const T = p => xf(p, mat(x, y, 0, k)), w = n1(t * 1.3, 4) * 14;
  cels(g, T(S([[-52,-250],[52,-250],[78,-90],[88,0],[-84,0],[-72,-90]])), { base:'#6d3b4a', sh:'#4a2538', sw:26, rim:COL.rim, rw:5, lw:4*k });
  cels(g, T(S([[-48,-345],[0,-362],[50,-345],[66,-200],[74,-125],[0,-108],[-70,-125],[-60,-205]])), { base:COL.baju, sh:COL.bajuSh, sw:30, rim:COL.rim, rw:6, lw:4*k });
  cels(g, T(S([[-20,-418],[14,-426],[36,-398],[30,-362],[2,-350],[-22,-368]])), { base:COL.skin, sh:COL.skinSh, sw:12, lw:3*k });
  for (const s of [-1, 1]) seam(g, T([[s*14,-384],[s*4+2,-381]]), 3*k, COL.hair);
  cels(g, T(S([[-38,-408],[-22,-446],[20,-450],[46,-418],[54,-372],[74+w,-300],[50+w*1.6,-250],[34,-318],[30,-398],[2,-428],[-24,-404],[-30,-360],[-46,-338],[-48,-378]])), { base:COL.selendang, sh:COL.selSh, sw:14, rim:COL.rim, rw:5, lw:3.5*k });
  for (const yy of [-292,-262,-176]) { ink(g, T(catmull([[-96,yy-8],[0,yy+10],[96,yy-10]],false,8)), 13*k, { col:COL.rope, t0:0, t1:0, min:0.8 }); seam(g, T([[-96,yy-1],[0,yy+17],[96,yy-3]]), 3*k, COL.wood); }
}
function man(g, x, y, k, face, thrust) { // silhouette with spear; face = +1 looks right
  const T = p => xf(p, mat(x, y, 0, k * face, k)), lean = thrust * 46, col = '#24121f';
  const fill = p => cels(g, T(p), { base:col, rim:'#e8884f', rw:6, lw:0 });
  fill(capsule([-10,-170],[-55,0],56,30)); fill(capsule([15,-170],[55+lean*.4,0],56,30));
  fill(S([[-52+lean*.5,-330],[20+lean,-350],[52+lean*.8,-300],[36,-160],[-42,-160]]));
  fill(S([[-14+lean,-412],[26+lean,-420],[46+lean,-388],[30+lean,-354],[-6+lean,-356]]));
  fill(S([[-22+lean,-400],[0+lean,-440],[40+lean,-430],[52+lean,-404],[-4+lean,-398],[-50+lean,-372]]));
  const a = [-110+thrust*120, -215], b = [220+thrust*170, -300];
  ink(g, T(densify([a,b],false,12)), 13*k, { col:'#2c1712', t0:0, t1:0, min:0.9 });
  cels(g, T([[b[0]-6,b[1]-10],[b[0]+26,b[1]-22],[b[0]+86,b[1]-19],[b[0]+28,b[1]+4]]), { base:COL.iron, rim:'#ffe2b0', rw:4, lw:2.5 });
  fill(capsule([14+lean,-310],[70+thrust*110,-252],34,22));
}
function keris(g, x, y, ang, k) {
  const T = p => xf(p, mat(x, y, ang, k));
  const L = [], R = [];
  for (let i = 0; i <= 60; i++) { const s = i/60, px = s*620, wv = Math.sin(s*Math.PI*7)*20*(1-s*.55), w = lerp(44, 2, Math.pow(s,.85)); L.push([px, wv-w/1.4]); R.push([px, wv+w/1.4]); }
  const blade = L.concat(R.reverse());
  cels(g, T(blade), { base:'#77798a', sh:'#44465a', sw:14, rim:'#fff0cf', rw:5, lw:4 });
  seam(g, T(L.map(p => [p[0], p[1] + lerp(30, 2, p[0]/620)])), 4, '#2b2b3a');
  for (let i = 0; i < 22; i++) { const s = .05 + i*.038; seam(g, T([[s*620, Math.sin(s*22)*18-8],[s*620+22, Math.sin((s+.03)*22)*16+8]]), 2.5, '#c9c6cf', i, .6); }
  cels(g, T(S([[-6,-72],[30,-34],[30,34],[2,56],[-22,20],[-24,-30]])), { base:'#c99a3e', sh:'#7f5a26', sw:12, rim:'#ffe9a8', rw:5, lw:4 });
  cels(g, T(S([[-22,-26],[-110,-30],[-170,-8],[-206,42],[-190,82],[-156,52],[-126,26],[-22,30]])), { base:'#6b3a23', sh:'#3d1f16', sw:16, rim:'#e0a066', rw:6, lw:4 });
  for (const d of [-44,-62,-80]) seam(g, T([[d,-26],[d-8,28]]), 6, '#c99a3e');
  return blade.map(p => p).length && T(blade);
}
function spearHead(g, x, y) { // x,y = tip; points right
  ink(g, densify([[x-1100,y+70],[x-250,y+12]],false,20), 62, { col:COL.wood, t0:0, t1:0, min:0.95, jit:0.06 });
  ink(g, densify([[x-1100,y+52],[x-250,y-4]],false,20), 8, { col:'#a9714a', t0:0.1, t1:0.1 });
  cels(g, S([[x,y],[x-90,y-52],[x-200,y-64],[x-262,y-18],[x-258,y+34],[x-190,y+66],[x-84,y+46]], 4), { base:'#8a8fa0', sh:'#555a6e', sw:30, rim:'#fff1cf', rw:8, lw:6, after:()=>seam(g,[[x-250,y+4],[x-120,y],[x-12,y]],7,'#3b3e50') });
  for (const d of [262,286,310]) ink(g, [[x-d,y-28],[x-d-8,y+10],[x-d-4,y+44]], 17, { col:'#c99a3e', t0:0, t1:0, min:0.8 });
}
