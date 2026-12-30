# Kit: what you can call when writing `src/beats.js`

Contents: shot function · A (motion) · W (worlds) · K (shapes and props) · K.orang · K.shark (example) · recipes · traps

## Shot function

```js
3:({K,W,A,D,THREE,cam,mergeGeometries})=>{ const s=W.land('day'); /* build once */
  const c=cam(38,[0,1.8,8],[0,1.6,0]);               // fov, position, target, roll
  return {scene:s,cam:c,tick:t=>{ /* t seconds from shot start, D = shot length */ }} }
```

The key is the shot id in `projek.json`. Every frame is computed from `t` alone, so never use `Date`, `Math.random` or state that builds up between frames: a still at `t=2` has to match frame 60 of the clip. Use `K.rnd()` (seeded) for scatter, only while building.

Extra fields the returned object may carry (update them inside `tick`): `css` (canvas filter such as `'blur(4px)'`), `dark` 0–1 (fade to black), `dim:[top,bottom]` for `"hud":"belah"`, and `render(t)` in place of `tick` when a shot draws several cameras (split screen: shot 12 in the example).

## A: motion

| Call | Gives |
| --- | --- |
| `A.S(t,a,b)` | smooth 0→1 between seconds a and b. The workhorse |
| `A.out` / `A.inn` / `A.io` `(t,a,b)` | ease out / in / in-out |
| `A.spring(t,t0,d)` | 0→1 with overshoot: arrivals, takes, props popping in |
| `A.lerp(a,b,x)`, `A.v3([..],[..],x)`, `A.cl(x)` | mix numbers, mix vectors, clamp 0–1 |
| `A.wob(t,seed)` | slow drift −1..1: handheld camera, breathing |
| `A.look(cam,[pos],[target],roll)` | camera each frame |
| `A.face(object,[dir])` | turn a head toward a direction |
| `A.swim(material,u,instanced)`, `A.swimU()` | swimming body in the shader (fish shoals) |

Blink: `Math.max(0,1-Math.abs(t-1.7)*12)` peaks at 1.7 s. Impact shake: `Math.exp(-(t-t0)*11)*Math.sin(t*90)`.

## W: worlds

| Call | Notes |
| --- | --- |
| `W.land(kind,{sun,tanah,rumput,bukit})` | hills and moving grass; flat ground at y=0 near the centre |
| `W.studio({atas,bawah,lantai,key,rim,kuat})` | clean backdrop with three lights: objects, counting, maps, night interiors |
| `W.skyScene(kind,sunVector)` | sky, sun and shadows only. kind: `day` `gold` `dusk` `night` |
| `W.sea(scene,amp)` | open sea on a skyScene. `W.flow(vx,vz)` before it makes the water stream past |
| `W.wave(x,z,amp)` | sea height at a point, so things float on it |
| `W.waterline(scene,obj,amp,count,size,{trail})` | foam where an object cuts the surface. Position the object first |
| `W.burst(scene,{x,y,z,n,r,up,out,t0,loop,at,dir})` | splash, dust, sparks |
| `W.under({floor,surf,grass,fog,top,deep,dens,amb})`, `W.surfaceBelow(scene,y,{sun,rad})`, `W.bubbles(...)` | under water, its bright surface seen from below, bubbles |
| `W.points(scene,[[x,y,z]..],size,color,opacity)` | dust, glow, stars |
| `W.tick(scene,t=>{})` | attach motion to the scene itself |
| `W.fokus(scene,q,[x,y,z])` | tightens the sun's shadow box to radius q around a subject. The default is 12, too coarse for close-ups and small things: use 3–5. The light itself is `scene.userData.sun` |
| `W.R` | the renderer, for drawing a model into a texture (the WANTED poster, shot 9) |

## K: shapes and props

- `K.loft(sections,nx,nr,color,mod)`: one smooth body through cross-sections `{x,t,b,w,cy}` (position, height above, depth below, half width, centre). This is how every character body is made. Sections must taper to nearly 0 at the ends.
- `K.finGeo(root,height,sweep,thickness,color)`: fins, blades, leaves, wings, ears.
- `K.limb([a],[b],r,material,r2)`, `K.hand([p],[dir],material)`: rounded limb between two points, five-finger hand.
- `K.canvasTex(w,h,g=>{})`, `K.pixTex(w,h,(u,v)=>[r,g,b,a])`: textures drawn in code (signs, brick, wood, maps, paper).
- `K.noise`, `K.fbm`, `K.rnd`, `K.C('#hex')`, `K.merged(group,mergeGeometries)` (one geometry for hundreds of copies).
- `K.gambar.name`: an image listed in `projek.json` under `"gambar"`.
- Props: `K.boat(hull)`, `K.board(color,bitten)`, `K.surfer({look,arms:'paddle'|'up'|'bawah',shock,bite})`, `K.seal()`.

## K.orang: a standing person

`K.orang({kulit,baju,seluar,rambut,kasut,gaya:'cacak'|'topi'|'tudung',kain,lengan:'pendek'|'panjang'})`. About 2.55 units tall, feet at y=0, facing +z. `kain` colours the cap or tudung. Each frame:

```js
o.userData.pose({kiri:[forward,out,elbow], kanan:[...], pandang:[x,y], kepala:[rx,ry,rz], mulut:[width,open], kelip:0..1, kening:-1..1, jalan:phase|null, condong:lean})
```

`kiri`/`kanan` are as the viewer sees them. `kening` near 0.5 is a normal surprise. Talking is a changing `mulut`; walking is `jalan:t*7` while you move the group. `userData.siku[±1]`, `tangan`, `kaki`, `lutut`, `kepala`, `badan` are groups for attaching props or posing further. It is a base: change clothes, add a songkok, a uniform or a beard so that people in a new story are its own people.

## K.shark (contoh/jerung/src/shark.js): how the hero was built

Read it when the story needs an animal. The body is sampled from a smooth field with a mouth carved into it, teeth are placed on the lip curve, and `userData.pose({phase,bend,jaw,look,pupil,lid,lidTilt})` drives it. The proportions come from photos of the real animal; only the eyes are cartoon. An earlier rounded toy version looked strange and was dropped.

## Small animals and big hands (contoh/lebah)

`contoh/lebah/src/watak.js` has a honeybee with real proportions (instanced fur, folding legs, blurred wings, eyes with lids) and `beats.js` has a giant flower, a hive entrance and a large sculpted hand. `K.hand` is made for people seen at full height and looks like sticks up close, so build a `loft` hand like that one when fingers fill the frame. It was a test, not a finished film: known faults are the empty grass in shot 1 and the bee meeting the hand head first in shot 4.

## Recipes from the approved film (contoh/jerung/src/beats.js)

| Need | Shot |
| --- | --- |
| Framed picture on a brick wall with bulbs, audience from behind (poster drawn in code, or `K.gambar.poster`) | 1a |
| Chase with splashes | 1 |
| Counting from above: things pop in one by one, a shadow passes under | 2, 13 (`boards`) |
| Hunger or wanting, held on a face | 3 |
| Animal's blurred point of view | 4 (`"hud":"teropong"` + `css`) |
| Spotting something, slow turn | 5 |
| Camera inside a mouth, cut to black on the bite | 6 |
| Double take, face to face | 7 |
| Ashamed exit | 8 |
| Torch searching a dark wall, posters slapping on | 9 |
| Layers of vehicles behind a hero | 10 |
| Empty chair, one spotlight | 11 |
| Split screen with one half dimmed | 12 (`"hud":"belah"`) |
| Pull back from one to hundreds | 14 (instancing) |
| Quiet ending that darkens | 15 (`"hud":"gelap"`) |

## Traps already met

- `K` exists in `beats.js` only. In `watak.js`, import what you need from `./kit.js`.
- `limb` caps and spheres pushed together read as balls and sticks. Use `loft` for anything large in frame.
- Position objects before `waterline`, or the foam is computed at the origin.
- A light gap showing between two surfaces (the gum and the lip) needs a dark filler behind the inner edge, not the outer one.
- Raise `w`, not brightness, when a character is lost against the background; then add a rim light.
- Clipped materials (`clippingPlanes`) must be rebuilt every frame if the object moves.
- Text drawn into canvas textures uses `900 …px Inter`, which is already loaded.
