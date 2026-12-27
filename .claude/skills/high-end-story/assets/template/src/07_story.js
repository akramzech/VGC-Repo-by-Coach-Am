// shared story helpers: shot list from beats.json times, captions that follow the voice, end card
const T_ = B.times.concat([DUR]);
const prog = (t, i) => seg(t, T_[i], T_[i+1]);
function S_(i, prep, draw, o) { shot('s'+(i+1), T_[i], T_[i+1], prep, draw, o); }
const curtain = (g, a) => { g.fillStyle = css('#12070f', a); g.fillRect(-300,-300,1700,2600); };
function clouds(g, r, list, body = '#6e3158', lit = '#ffb46a') { for (const [x,y,l,th] of list) stratus(g, x, y, l, th, body, lit, r, { litA:0.7 }); }
function impact(g, x, y, k, seed) { if (k < 0 || k > 1) return; const r = RNG(seed);
  for (let i = 0; i < 16; i++) { const a = i/16*TAU + r()*.3, r0 = 50 + E.out3(k)*(110+r()*90), r1 = r0 + (1-k)*(90+r()*160); ink(g, [pol([x,y],a,r0), pol([x,y],a,(r0+r1)/2), pol([x,y],a,r1)], 14*(1-k)+2, { col:'#fff1c9', t0:.4, t1:.6, a:1-k*k }); }
  if (k < .2) { g.fillStyle = css('#fff4d6', (1-k/.2)*.7); g.beginPath(); g.arc(x, y, 70+k*420, 0, TAU); g.fill(); } }
function words(g, txt, y, size, a, k, col = '#fff4dc') { g.save(); g.globalAlpha = a; g.textAlign = 'center'; g.textBaseline = 'middle'; g.translate(540, y); g.scale(k, k);
  g.font = `700 ${size}px Georgia, "Times New Roman", serif`; g.lineJoin = 'round'; g.lineWidth = size*.16; g.strokeStyle = 'rgba(30,10,18,.88)';
  const L = txt.split('\n'); L.forEach((s,i) => { const yy = (i-(L.length-1)/2)*size*1.22; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 22; g.strokeText(s,0,yy); g.shadowBlur = 0; g.fillStyle = col; g.fillText(s,0,yy); }); g.restore(); }
const Y = '#ffd25e';
// B.caps: [voStart, voEnd, text, style]; times are seconds inside the VO file; style: '' | 'y' | 'big' | 'mid'
window.overlay = (g, t) => {
  for (const [a0,b0,txt,st] of B.caps) { const a = a0+B.vo, b = b0+B.vo; if (t < a || t >= b) continue; const k = 1.12 - .12*E.out3(seg(t,a,a+.16)), al = E.out3(seg(t,a,a+.12));
    if (st === 'big') words(g,txt,440,150,al,k,Y); else if (st === 'mid') words(g,txt,560,128,al,k,Y); else words(g,txt,1500,st === 'y' ? 78 : 68,al,k,st === 'y' ? Y : undefined); }
  const c = B.endcard; if (c && t >= c.at) { words(g,c.title,470,108,E.out3(seg(t,c.at,c.at+.3)),1,Y); if (c.sub) words(g,c.sub,660,46,seg(t,c.at+.2,c.at+.5),1); }
};
