// video "Merong Mahawangsa" dalam format 3D Storyteller: babak 1-10 dan 12-16
import { S } from "./shots.js";
import { ANIM } from "./anim.js";
export const BABAK = Object.fromEntries(Object.keys(S).map((n) => [n, { bina: S[n], gerak: ANIM[n] }]));
for (const n of [2, 8, 9, 12]) { const f = S[n]; BABAK[n].bina = (s) => { const c = f(s), R = s.userData.reg; s.userData.tanam = [...(R.hero || []), ...(R.folk || []), s.userData.digger].filter(Boolean); return c; }; }
