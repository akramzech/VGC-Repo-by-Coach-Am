import * as K from "./kit/props.js";
import { THREE } from "./kit/engine.js";
import { cam, deckless, tokoh, folk, merong, hero, hall, statue, marble, column, mats } from "./kit/asas.js";
import { text, licin, laptop, phone, studio, candle, closedBook, papanTanda, cvT } from "./kit/gajet.js";
const lantai = (s, sky = "warm") => { deckless(s, sky); K.ground(s, { w: 60, d: 60, z: -14, c1: "#5a7a32", c2: "#93904a" }); K.rect(s, "#fff0dc", 7, 3, 2, [-2.5, 3, 5], [0, 1, 0]); };
const B = {
  1: (s) => { lantai(s); merong(s, { wear: { keris: true } }, [-1.0, 0, 0], 0.1); tokoh(s, { hair: "short", beard: false, pose: ["relax", "show"], skin: "#8a5638" }, { shirt: "#1f6f7a", pants: "#3a2f2a" }, [0, 0, 0]); tokoh(s, { hair: "short", beard: true, pose: ["hip", "relax"], skin: "#d3a07c", hairC: "#6a6a6a" }, { shirt: "#7a2f4a", pants: "#2a2a33" }, [1.0, 0, 0], -0.1); return cam([0, 1.3, 11.5], [0, 1.05, 0], 28, 11.4, 5); },
  2: (s) => { lantai(s); for (let i = 0; i < 4; i++) folk(s, i, [-1.2 + i * 0.8, 0, -0.2 * (i % 2)], 0.1 * (1.5 - i)); tokoh(s, { hair: "short", beard: false, pose: ["relax", "relax"] }, { shirt: "#c9502e" }, [0, 0, 0.9], 0, [0, 0, 0], { k: 0.66, kepala: 1.25 }); return cam([0, 1.4, 12.5], [0, 1.0, 0], 28, 12.4, 5); },
  3: (s) => { lantai(s, "day"); K.house(s, 0, -3, 1, -0.4); K.palm(s, -2.3, -3, 5); K.bush(s, 2.4, 0, -1, 0.8, 2); K.grass(s, { n: 30000, box: [-4, 4, -7, 2] }); return cam([0, 2.4, 13], [0, 2.4, -3], 32, 15, 5); },
  4: (s) => { hero(s, "golden", 0.35, 0.2); K.ship(s, [0, 0.1, 3], 1.15).rotation.y = -0.9; K.rect(s, "#ffd2a0", 60, 5, 5, [-6, 6, 16], [0, 2, 3]); return cam([0.3, 3.2, 19], [0, 3, 0], 30, 16, 2); },
  5: (s) => { hero(s, "storm", 1.6, 0.7); K.ship(s, [0, 0.4, 3], 1.1, { torn: true }).rotation.set(0.1, -0.9, 0.2); K.rect(s, "#a8c4ff", 60, 5, 5, [-6, 9, 14], [0, 2, 3]); return cam([0.3, 3.2, 19], [0, 3, 0], 30, 16, 2); },
  6: (s) => { deckless(s, "day"); K.garuda(s, [0, 2.5, 0], 1, { flap: 0.2 }); K.rect(s, "#fff0dc", 20, 4, 4, [-3, 4, 8], [0, 2.5, 0]); return cam([0, 2, 26], [0, 2.4, 0], 32, 26, 5); },
  7: (s) => { lantai(s); K.barrel(s, [-1.1, 0, 0]); K.crate(s, [-0.2, 0, 0.1], 1, 0.4); K.furnace(s, [1.2, 0, -0.6], 0.8); return cam([0, 1.6, 9.5], [0, 0.9, 0], 30, 9.4, 5); },
  8: (s) => { deckless(s, "dusk"); K.sea(s, { y: -0.6, amp: 0.25, near: 8, foam: 0.1, col: "#1d5a78", crest: "#7aa8b0" }); K.jetty(s, [0, 0.1, 3], { L: 9 }); K.jerai(s, [3, -3, -95], { W: 90, H: 25, Dp: 55 }); K.motes(s, 60, [-2, 2, 0, 3, -4, 2], 0.012); return cam([0.6, 2.2, 8.5], [0, 0.9, 0], 32, 7, 4); },
  9: (s) => { hall(s); statue(s, [0, 0.9, 0], 0.75); K.rect(s, "#ffd9a0", 30, 2, 2, [-2.2, 3, 3.4], [0, 1.5, 0]); K.rect(s, "#8fb0ff", 24, 1, 3, [2.4, 2.4, -1.6], [0, 1.4, 0]); K.put(s, column(0.35, 0.9), marble("#5c6076"), [0, 0, 0]); return cam([0.6, 1.9, 6.4], [0, 1.2, 0], 30, 6.3, 4); },
  10: (s) => { studio(s); K.book(s); return cam([0.6, 4.2, 9.5], [0, 0.4, 0], 32, 10, 5); },
  11: (s) => { studio(s); laptop(s, [0, 0, 0], 1, -0.2); return cam([0.2, 2.2, 9], [0, 0.9, 0], 32, 9, 6); },
  12: (s) => { studio(s); phone(s, [-0.6, 0.95, 0], 1, [-0.08, 0.3, 0], cvT(1080, 1920, (g, w, h) => { g.fillStyle = "#35507a"; g.fillRect(0, 0, w, h); g.fillStyle = "#fff"; g.font = "900 150px Montserrat"; g.textAlign = "center"; g.fillText("VIDEO", w / 2, h / 2); }).image); closedBook(s, [0.75, 0.85, -0.2], 0.62, [-0.06, -0.28, 0], { tajuk: "KISAH KITA" }); candle(s, 1.6, -0.8, 0.5); return cam([0.1, 1.7, 8.6], [0.1, 0.85, 0], 32, 8.6, 6); },
  14: (s) => { lantai(s); papanTanda(s, [0, 0, 0], { teks: "KEDAI" }); text(s, "3D", 0.6, licin("#ff7a3d"), [0, 0.45, 1]); return cam([0.3, 2.2, 9], [0, 1.45, 0], 30, 9, 6); },
  16: (s) => { lantai(s); tokoh(s, { hair: "short", beard: false, wear: { sampin: false } }, { shirt: "#e8e2d4", pants: "#2c3a55" }, [-1, 0, 0]); tokoh(s, { hair: "none", beard: false, wear: { shawl: true, sampin: false } }, { shirt: "#3c6e71", cape: "#d9a5b3", pants: "#30303a" }, [0, 0, 0]); tokoh(s, { hair: "short", beard: false, wear: { plain: true } }, { shirt: "#d9822b", pants: "#2c3a55" }, [1, 0, 0]); return cam([0, 1.3, 11.5], [0, 1.05, 0], 28, 11.4, 5); },
};
export const BABAK = Object.fromEntries(Object.entries(B).map(([n, bina]) => [n, { bina }]));
