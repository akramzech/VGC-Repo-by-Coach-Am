// pembantu gerakan: easing, kamera, layar, sayap, daun, pose tenang
import { mix, ss, clamp, noise } from "./sdf.js";
import { soft, liveSea, float, rig, blink } from "./live.js";
export { soft, liveSea, float, rig, blink };
export const eo = (t) => 1 - Math.pow(1 - clamp(t), 3), eio = (t) => { t = clamp(t); return t * t * t * (t * (6 * t - 15) + 10); }, back = (t) => { t = clamp(t) - 1; return 1 + 2.4 * t * t * t + 1.4 * t * t; };
export const L = (a, b, t) => a.map((v, i) => mix(v, b[i], t)), seg = (t, a, b) => clamp((t - a) / (b - a)), S = Math.sin, add = (a, b) => a.map((v, i) => v + b[i]);
export const shake = (t, k) => [noise(t * 7, 1, 0) * k, noise(t * 7, 5, 0) * k, 0];
export const near = (c, d, y = 0) => { const v = c.p.map((q, i) => c.t[i] + (q - c.t[i]) * d); v[1] += y; return v; }; // gerak ke arah sasaran
export const orbit = (c, a, d = 1, y = 0) => { const x = c.p[0] - c.t[0], z = c.p[2] - c.t[2], C = Math.cos(a), N = S(a); return [c.t[0] + (x * C + z * N) * d, c.t[1] + (c.p[1] - c.t[1]) * d + y, c.t[2] + (-x * N + z * C) * d]; };
export const dist = (p, f) => Math.hypot(p[0] - f[0], p[1] - f[1], p[2] - f[2]);
export const palms = (s, k = 1) => { const f = s.userData.reg.palm?.[0]?.userData.frond; if (f) soft(s, f, (r, p, t) => { for (let i = 0; i < p.length; i += 3) { const x = r[i], y = r[i + 1], z = r[i + 2], d = x * x + z * z; p[i] = x + k * d * 0.035 * S(t * 1.9 + x * 1.3 + z); p[i + 1] = y + k * d * 0.045 * S(t * 2.5 + x * 2.1 - z * 1.7); p[i + 2] = z + k * d * 0.03 * S(t * 2.1 + z * 1.6); } }); };
export const sails = (s, w = 1) => { const seen = new Set(); for (const g of s.userData.reg.ship || []) for (const k of ["sail", "flag"]) { const m = g.userData[k]; if (!m || seen.has(m.geometry)) continue; seen.add(m.geometry); soft(s, m, k === "sail" ? (r, p, t) => { for (let i = 0; i < p.length; i += 3) { const x = r[i] / 1.25, y = (r[i + 1] - 1.5) / 2.1, b = Math.max(0, 1 - x * x) * S(clamp(y, 0, 1) * 3.1); p[i + 2] = r[i + 2] * (1 + 0.1 * w * S(t * 2.1)) + b * w * (0.035 * S(t * 5 + r[i] * 5 + y * 4) + 0.02 * S(t * 7.7 - r[i] * 8 + y * 9)); } } : (r, p, t) => { for (let i = 0; i < p.length; i += 3) p[i + 2] = S(r[i] * 8 - t * 9) * 0.09 * r[i] * w; }); } };
export const pops = (g, t, a, d = 0.55) => { const b = (g.userData.k0 ??= [g.scale.x, g.position.y]), k = back(seg(t, a, a + d)); g.scale.set(b[0] * mix(0.9, 1, k), Math.max(0.0005, b[0] * k), b[0] * mix(0.9, 1, k)); g.position.y = t < a ? b[1] - 30 : b[1]; };
export const flash = (t, at) => at.reduce((a, b) => a + Math.exp(-Math.max(0, t - b) * 13) * (t >= b ? 1 : 0) + 0.7 * Math.exp(-Math.max(0, t - b - 0.13) * 11) * (t >= b + 0.13 ? 1 : 0), 0);
export const lit = (l, k) => { l.intensity = l.userData.I * k; };
export const wings = (s, g) => { for (const w of g.userData.wings) { const e = w.userData.e; soft(s, w.userData.f, (r, p, t, o) => { const st = g.userData.fl; for (let i = 0; i < p.length; i += 3) { const x = r[i] * e / 3.1, a = st.bend * x * x; p[i + 1] = r[i + 1] + a * 1.2 + 0.03 * x * S(t * 11 + x * 9 + r[i + 1] * 5); p[i] = r[i] * (1 - 0.06 * Math.abs(a)); p[i + 2] = r[i + 2] + st.sweep * x * 0.5; } }); } g.userData.fl = { bend: 0, sweep: 0 }; };
export const flap = (g, ph, amp = 0.42, base = 0.12) => { for (const w of g.userData.wings) w.rotation.z = w.userData.e * (base + amp * S(ph)); g.userData.fl.bend = -0.55 * amp * Math.cos(ph) * 1.6; g.userData.fl.sweep = 0.25 * Math.cos(ph); };
export const calm = (t, o = {}) => ({ t, breath: 0.5 + 0.5 * S(t * 2.4), sway: 0.008 * S(t * 1.4), ...o });
export const base = (g) => (g.userData.b0 ??= { p: g.position.clone(), r: g.rotation.clone(), k: g.scale.x }); // simpan kedudukan asal
export const land = (t, a) => (t < a ? 0 : Math.exp(-(t - a) * 9) * S((t - a) * 26)); // anjal selepas mendarat
export const drift = (s) => { const m = s.userData.reg?.motes?.[0]; return (t) => m && m.position.set(0.03 * S(t * 0.8), 0.04 * t, 0); };
