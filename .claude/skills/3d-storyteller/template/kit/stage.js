import { THREE } from "./engine.js";
import * as T from "./textures.js";
const P = (o) => { const { sheenColor, ...r } = o; const m = new THREE.MeshPhysicalMaterial(r); if (sheenColor) m.sheenColor = new THREE.Color(sheenColor); return m; };
const N = (t, k) => ({ normalMap: t, normalScale: new THREE.Vector2(k, k) });
export const swap = (M, c) => { const o = { ...M }; for (const [k, v] of Object.entries(c)) { o[k] = M[k].clone(); if (typeof v === "string") { o[k].color = new THREE.Color(v); if (o[k].sheen) o[k].sheenColor = new THREE.Color(v).lerp(new THREE.Color("#ffffff"), 0.35); } else Object.assign(o[k], v); } return o; };
export function materials(mode) {
  const song = T.songket(), w = T.weave(95), D = THREE.DoubleSide;
  if (mode === "film") return {
    skin: P({ vertexColors: true, ...N(T.pores(2.2), 0.3), roughness: 0.46, specularIntensity: 0.6, sheen: 0.35, sheenRoughness: 0.5, sheenColor: "#ff8a60" }),
    eye: P({ vertexColors: true, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.02 }), teeth: P({ color: "#f3ebdc", roughness: 0.25, clearcoat: 0.6 }), tongue: P({ color: "#a8443f", roughness: 0.35 }),
    hair: P({ vertexColors: true, roughness: 0.38, specularIntensity: 0.9 }), scalp: P({ color: "#1d100a", roughness: 0.8 }),
    shirt: P({ color: "#7c0f1c", roughness: 0.85, sheen: 0.35, sheenRoughness: 0.4, sheenColor: "#c8404a", ...N(w, 0.55) }), pants: P({ color: "#2a1c30", roughness: 0.85, sheen: 0.4, sheenColor: "#8a78a0", ...N(w, 0.5) }),
    cape: P({ color: "#b5532a", roughness: 0.75, sheen: 0.7, sheenRoughness: 0.4, sheenColor: "#ffa060", side: D, ...N(T.weave(60), 0.4) }),
    songket: P({ map: song.map, roughnessMap: song.mr, metalnessMap: song.mr, roughness: 1, metalness: 1, side: D }),
    trim: P({ side: D, color: "#d9a441", roughness: 0.38, metalness: 0.85, ...N(T.weave(70), 0.8) }), gold: P({ color: "#f0b24a", roughness: 0.22, metalness: 1, side: D }),
    gem: P({ color: "#c1121f", roughness: 0.05, clearcoat: 1, specularIntensity: 1, emissive: "#5a0008", emissiveIntensity: 0.5 }), wood: P({ color: "#5a2f18", roughness: 0.3, clearcoat: 0.6, clearcoatRoughness: 0.2 }), leather: P({ color: "#3b2015", roughness: 0.42, clearcoat: 0.3 }),
  };
  const vinyl = mode === "vinyl", b = vinyl ? { roughness: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.22 } : { roughness: 0.78, ...N(T.clayBump(3), 0.26) }, S = (color, o = {}) => P({ color, side: D, ...b, ...o });
  const gold = vinyl ? P({ color: "#f3b94d", roughness: 0.16, metalness: 1, side: D }) : S("#e0a02c");
  return { skin: P({ vertexColors: true, ...b }), eye: P({ vertexColors: true, roughness: 0.1, clearcoat: 1, clearcoatRoughness: 0.02 }), teeth: S("#fbf5ea"), tongue: S("#c65550"), hair: P({ vertexColors: false, color: vinyl ? "#2a1610" : "#3a1f15", ...b }), scalp: S(vinyl ? "#2a1610" : "#3a1f15"),
    shirt: S(vinyl ? "#c8202f" : "#c23a35"), pants: S(vinyl ? "#2b2350" : "#4a3f73"), cape: S(vinyl ? "#ff7a1a" : "#e0752f"), songket: vinyl ? P({ map: T.songket("#8d1230").map, side: D, ...b }) : S("#8a2a4a"), trim: gold, gold, gem: S("#e01b2c", { roughness: 0.05 }), wood: S("#7a4322"), leather: S("#4a2718") };
}
const LG = {}; const lidG = (skin) => (LG[skin] ??= (() => { const g = new THREE.SphereGeometry(0.2012, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), n = g.attributes.position.count, c = skin === "#b27c58" ? new THREE.Color("#a06c4a") : new THREE.Color(skin).multiplyScalar(0.8), a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set([c.r, c.g, c.b], i * 3); g.setAttribute("color", new THREE.BufferAttribute(a, 3)); return g; })());
export function character(o, M) {
  const g = new THREE.Group(), add = (geo, m, par = g, p) => { const x = new THREE.Mesh(geo, m); x.name = Object.keys(o).find((k) => o[k] === geo) || ""; if (p) x.position.set(...p); par.add(x); return x; };
  const H = new THREE.Group(); H.scale.setScalar(0.188); H.position.set(0, 1.685, 0.022); g.add(H);
  add(o.head, M.skin, H); add(o.teeth, M.teeth, H); add(o.tongue, M.tongue, H); for (const s of [-1, 1]) (g.userData.eyes ??= []).push(add(o.eye, M.eye, H, [s * 0.31, 0.05, 0.545])); for (const s of [-1, 1]) { const l = add(lidG(o.skin || "#b27c58"), M.skin, H, [s * 0.31, 0.05, 0.545]); l.rotation.x = -0.65; (g.userData.lids ??= []).push(l); }
  for (const k of ["hair", "beard", "brows", "lash"]) if (o[k]) add(o[k], M.hair, H); add(o.scalp, M.scalp, H); if (o.band) add(o.band, M.gold, H); if (o.shawl) add(o.shawl, M.cape, H); if (o.wrap) add(o.wrap, M.songket, H);
  const bead = new THREE.SphereGeometry(0.0155, 14, 10); for (const p of o.beads) add(bead, M.gold, H, p);
  if (o.gem) { const gem = add(new THREE.SphereGeometry(0.075, 48, 32), M.gem, H, o.gem); gem.scale.set(0.82, 1.1, 0.5); const rim = add(new THREE.TorusGeometry(0.078, 0.014, 16, 64), M.gold, H, o.gem); rim.scale.set(0.85, 1.12, 1); }
  for (const p of o.gems) add(new THREE.SphereGeometry(0.034, 24, 16), M.gem, H, p);
  for (const k of ["shirt", "pants", "cape"]) if (o[k]) add(o[k], M[k]); add(o.legs, M.pants); add(o.shoes, M.leather);
  for (const k of ["cuffs", "placket", "collar", "collarTrim", "buckle"]) if (o[k]) add(o[k], k === "collar" ? M.shirt : k === "buckle" || k === "collarTrim" ? M.gold : M.trim);
  if (o.sampin) add(o.sampin, M.songket); add(o.belt, M.trim); add(o.hand0, M.skin); add(o.hand1, M.skin); if (o.kerisWood) { add(o.kerisWood, M.wood); add(o.kerisHilt, M.wood);
  const r = add(new THREE.TorusGeometry(0.0125, 0.0045, 14, 40), M.gold, g, o.kerisRing); r.rotation.x = 1.4; }
  for (const p of o.buttons) { add(new THREE.SphereGeometry(0.0085, 24, 16), M.gold, g, p); } for (const p of o.clasp) { const c = add(new THREE.SphereGeometry(0.021, 32, 20), M.gold, g, p); c.scale.z = 0.5; add(new THREE.SphereGeometry(0.009, 20, 14), M.gem, g, [p[0], p[1], p[2] + 0.009]); }
  g.userData.head = H; g.userData.o = o; return g;
}
export function rect(s, col, I, w, h, p, t) { const l = new THREE.RectAreaLight(col, I, w, h); l.position.set(...p); l.lookAt(...t); l.visibleToCameraRays = false; s.add(l); return l; }
