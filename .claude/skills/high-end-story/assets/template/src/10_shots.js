// One S_() per time in beats.json "times". Replace these two starter scenes with the story's own.
// Full worked example (23 scenes): references/example-mahsuri/10_shots.js in the high-end-story skill.
const sky = scenePlate(11, DUSK, (g, r) => { clouds(g,r,[[250,330,720,66],[860,560,620,60]]); land(g,r,1100,'#5b2b52',['#5b2b52','#6e3358','#46224a']); });
S_(0, sky, (g,l,t,s) => { cam(g,540,1100,lerp(1,1.1,prog(t,0))); plateDraw(g,s.p); rumah(g,540,1400,1.1,true); });
S_(1, sky, (g,l,t,s) => { cam(g,540,1150,lerp(1.1,1.2,prog(t,1))); plateDraw(g,s.p); person(g,540,1700,1.6,1,{ head:'scarf' }); motes(g,t,40,7,[0,500,1080,1200],'#ffd9a0',.7,3.5); });
