// Setiap babak: bina(s) letak benda dalam scene dan pulangkan kamera; gerak(s, c, D) pulangkan fungsi pose untuk masa t (saat, bermula 0 setiap babak).
// Unit = meter. +x kanan, +y atas, +z ke arah kamera. Rujukan penuh: references/kit.md dan references/gerakan.md dalam skill.
import * as K from "./kit/props.js";
import { cam, deckless, tokoh, hero } from "./kit/asas.js";
import { eo, eio, seg, S, add, near, orbit, palms, sails, liveSea, float, rig, blink, calm } from "./kit/gerak.js";
import { mix } from "./kit/sdf.js";

export const BABAK = {
  1: {
    bina(s) {
      deckless(s, "warm");
      K.ground(s, { w: 50, d: 50, z: -14, c1: "#5a7a32", c2: "#93904a" });
      K.grass(s, { n: 36000, box: [-4, 4, -8, 3], h: 0.1 });
      K.house(s, 1.9, -6, 1.1, -0.4);
      K.palm(s, -2.2, -6, 5);
      K.jerai(s, [4, -3, -105], { W: 100, H: 28, Dp: 60 });
      const a = tokoh(s, { hair: "short", beard: false, pose: ["relax", "show"], skin: "#a86f4c" }, { shirt: "#1f6f7a", pants: "#3a2f2a" }, [-0.25, 0, 0], 0.18);
      s.userData.tanam = [a]; s.userData.a = a;
      K.rect(s, "#fff0dc", 8, 2, 2, [-1.8, 2.5, 3.6], [-0.2, 1.4, 0]);
      return cam([0.1, 1.5, 6.4], [0.05, 1.25, 0], 25, 6.3, 5);
    },
    gerak(s, c, D) {
      const h = rig(s, s.userData.a); palms(s);
      return (t) => {
        const g = eo(seg(t, 0.1, 0.8)), e = eio(seg(t, -0.5, D + 0.5));
        h.userData.pose(calm(t, { arm: [[0, 0, 0.02], [mix(0.12, 0, g), 0, mix(-0.62, 0.03 * S(t * 3), g)]], fore: [[0, 0, 0], [mix(-0.35, 0, g), 0, mix(-0.55, 0.06 * S(t * 4), g)]], head: [0.03 * S(t * 2.2), 0.1 * S(t * 1.3), 0.02], blink: blink(t, 0.6, 2.3) }));
        return { p: add(near(c, mix(1.06, 0.95, e)), [mix(0.3, -0.2, e), 0, 0]) };
      };
    },
  },
  2: {
    bina(s) { hero(s, "dusk", 0.35, 0.25); K.ship(s, [0, 0.1, 3], 1.15).rotation.y = -0.9; K.rect(s, "#ffd2a0", 40, 4, 4, [-6, 6, 16], [0, 2, 3]); return cam([0.3, 3.2, 19], [0, 3.0, 0], 30, 16, 2); },
    gerak(s, c, D) { const a = s.userData.reg.ship[0], m = s.userData.reg.sea[0]; liveSea(s, m, 1.2); sails(s); return (t) => { float(a, m.userData.sea, t, { k: 1.2 }); a.position.x = -0.6 + 0.4 * t; const e = eio(seg(t, -0.4, D + 0.4)); return { p: orbit(c, mix(-0.06, 0.06, e), mix(1.04, 0.95, e)) }; }; },
  },
};
