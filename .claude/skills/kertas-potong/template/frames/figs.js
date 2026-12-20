// Shared helpers for the three style frames (figures, waves, tags).
// fig(): a simple standing person, feet at (0,0), ~135 units tall.
function fig(o){
  const {x=0,y=0,s=1,body='#999',trou=null,sash=null,hat='none',hatCol='#7a1f2b',mood='smile',
    cross=false,point=null,reach=null,up=false,ink=null,flip=1,skin='#D49A6A',shadow=false,
    stache=false,armCol=null,hatrim='#D9C79E',hatdome='#EEE2C3',hatch=false,filter='',dress=false} = o;
  const sw = ink ? (2.6/s).toFixed(2) : 0;
  const st = ink ? `stroke="${ink}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"` : '';
  const ac = armCol || body;
  const W = 11;
  const arm = (x1,y1,x2,y2)=>{
    let t='';
    if(ink) t+=`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${ink}" stroke-width="${W+2*sw}" stroke-linecap="round"/>`;
    t+=`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${ac}" stroke-width="${W}" stroke-linecap="round"/>`;
    t+=`<circle cx="${x2}" cy="${y2}" r="6.5" fill="${skin}" ${st}/>`;
    return t;
  };
  let arms='';
  if(cross){ arms+=arm(-24,-66,10,-46)+arm(24,-66,-10,-46); }
  else if(up){ arms+=arm(-24,-66,-46,-100)+arm(24,-66,46,-100); }
  else{
    arms+= reach ? arm(-24,-66,reach[0],reach[1]) : arm(-26,-66,-36,-24);
    arms+= point ? arm(24,-66,point[0],point[1]) : arm(26,-66,36,-24);
  }
  const bodyPath=dress?'M-52,0 L-24,-72 Q0,-86 24,-72 L52,0Z':'M-34,0 L-26,-72 Q0,-86 26,-72 L34,0Z';
  let g=`<g class="figw" data-fx="${x}" data-fy="${y}"><g transform="translate(${x},${y}) scale(${s*flip},${s})" ${filter?`filter="${filter}"`:''}>`;
  if(shadow) g+=`<ellipse cx="0" cy="2" rx="42" ry="7" fill="#000" opacity=".16"/>`;
  g+=`<path d="${bodyPath}" fill="${body}" ${st}/>`;
  if(hatch) g+=`<path d="${bodyPath}" fill="url(#hatch)" opacity=".55"/>`;
  if(trou) g+=`<path d="M-31,0 L-28,-34 H28 L31,0 H4 L2,-26 H-2 L-4,0Z" fill="${trou}" ${st}/>`;
  if(sash) g+=`<path d="M-28,-62 L27,-42 L25,-30 L-30,-50Z" fill="${sash}" ${st}/>`;
  g+=arms;
  g+=`<circle cx="0" cy="-96" r="21" fill="${skin}" ${st}/>`;
  g+=`<circle cx="-7.5" cy="-98" r="2.6" fill="#1d1a22"/><circle cx="7.5" cy="-98" r="2.6" fill="#1d1a22"/>`;
  if(mood==='smile') g+=`<path d="M-8,-87 Q0,-80 8,-87" fill="none" stroke="#1d1a22" stroke-width="2.2" stroke-linecap="round"/>`;
  if(mood==='happy') g+=`<path d="M-9,-88 Q0,-76 9,-88Z" fill="#7a2b2b"/>`;
  if(mood==='frown') g+=`<path d="M-8,-83 Q0,-90 8,-83" fill="none" stroke="#1d1a22" stroke-width="2.2" stroke-linecap="round"/><path d="M-13,-108 L-3,-104 M13,-108 L3,-104" stroke="#1d1a22" stroke-width="2.4" stroke-linecap="round"/>`;
  if(mood==='worried') g+=`<path d="M-7,-84 Q-3,-89 0,-85 T7,-84" fill="none" stroke="#1d1a22" stroke-width="2.2" stroke-linecap="round"/><path d="M-13,-106 L-3,-110 M13,-106 L3,-110" stroke="#1d1a22" stroke-width="2.4" stroke-linecap="round"/>`;
  if(mood==='shout') g+=`<ellipse cx="0" cy="-86" rx="6" ry="5" fill="#7a2b2b"/>`;
  if(stache) g+=`<path d="M-11,-90 Q-5,-95 0,-91 Q5,-95 11,-90" fill="none" stroke="#4a3426" stroke-width="3" stroke-linecap="round"/>`;
  if(hat==='pith') g+=`<ellipse cx="0" cy="-111" rx="31" ry="8" fill="${hatrim}" ${st}/><path d="M-21,-111 Q0,-146 21,-111Z" fill="${hatdome}" ${st}/>`;
  if(hat==='tengkolok') g+=`<path d="M-23,-112 Q-27,-136 0,-136 Q27,-136 23,-112 Q0,-104 -23,-112Z" fill="${hatCol}" ${st}/><path d="M-18,-121 Q0,-113 18,-123" fill="none" stroke="#E1BE6A" stroke-width="3" stroke-linecap="round"/>`;
  if(hat==='songkok') g+=`<rect x="-18" y="-129" width="36" height="19" rx="5" fill="#26242c" ${st}/>`;
  if(hat==='feather') g+=`<path d="M-22,-108 Q0,-124 22,-108 L22,-114 Q0,-130 -22,-114Z" fill="${hatCol}" ${st}/><path d="M16,-120 Q32,-148 22,-168 Q8,-148 12,-120Z" fill="#F4EBD6" ${st}/>`;
  if(hat==='bicorn') g+=`<path d="M-36,-106 Q-20,-140 0,-134 Q20,-140 36,-106 Q0,-117 -36,-106Z" fill="#1f2a44" ${st}/><path d="M-30,-110 Q0,-120 30,-110" fill="none" stroke="#E2BE6A" stroke-width="3"/>`;
  if(hat==='bonnet') g+=`<path d="M-25,-92 Q-32,-134 0,-136 Q32,-134 25,-92 Q0,-110 -25,-92Z" fill="${hatCol}" ${st}/><path d="M-22,-90 Q0,-70 22,-90" fill="none" stroke="${hatCol}" stroke-width="5" stroke-linecap="round"/>`;
  if(hat==='band') g+=`<path d="M-22,-108 Q0,-124 22,-108 L22,-114 Q0,-130 -22,-114Z" fill="${hatCol}" ${st}/>`;
  g+='</g></g>';
  return g;
}
function wave(y,amp,wl,col,ph=0,x0=0,x1=1920,extra=''){
  let d=`M${x0},1080 L${x0},${(y+amp*Math.sin((x0+ph)/wl*6.283)).toFixed(1)}`;
  for(let x=x0;x<=x1;x+=16) d+=` L${x},${(y+amp*Math.sin((x+ph)/wl*6.283)).toFixed(1)}`;
  d+=` L${x1},1080Z`;
  return `<path d="${d}" fill="${col}" ${extra}/>`;
}
function rnd(seed){ let s=seed; return ()=>{ s=(s*16807)%2147483647; return (s-1)/2147483646; }; }
// auto-size paper tags: <g class="tag" data-bg data-pad data-rot><text .../></g>
function sizeTags(){
  document.querySelectorAll('g.tag').forEach(g=>{
    const t=g.querySelector('text'); const b=t.getBBox();
    const px=+(g.dataset.padx||26), py=+(g.dataset.pady||12);
    const r=document.createElementNS('http://www.w3.org/2000/svg','rect');
    r.setAttribute('x',b.x-px); r.setAttribute('y',b.y-py);
    r.setAttribute('width',b.width+2*px); r.setAttribute('height',b.height+2*py);
    r.setAttribute('rx',g.dataset.rx||8); r.setAttribute('fill',g.dataset.bg||'#F4EBD6');
    if(g.dataset.stroke){ r.setAttribute('stroke',g.dataset.stroke); r.setAttribute('stroke-width',g.dataset.sw||2); }
    if(g.dataset.filter) r.setAttribute('filter',g.dataset.filter);
    g.insertBefore(r,t);
  });
}
window.addEventListener('load',()=>{ sizeTags(); document.title='ready'; });
