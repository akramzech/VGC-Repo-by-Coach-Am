// Watak manusia: diukir dengan SDF (asal: Merong). Kepala dalam unit kepala (x0.2 = meter), badan dalam meter.
import * as THREE from "three";
import { len, mix, clamp, ss, smin, smax, ell, cap, rng, noise, mesh, surf, strands } from "./sdf.js";
const C = (h) => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
const EY = [0.31, 0.05, 0.545], ER = 0.2;                 // bola mata
let SM = 0.95; const MY = -0.475, mc = (x) => MY + SM * x * x;          // garis senyum
const mz = (x) => 0.785 - 1.05 * x * x;
function aperture(ax, y) {
  let ex = ax - EY[0], ey = y - EY[1]; const c = Math.cos(0.1), s = Math.sin(0.1); [ex, ey] = [ex * c + ey * s, -ex * s + ey * c];
  const w = 0.17, hu = 0.082, hl = 0.066, Ru = (w * w + hu * hu) / (2 * hu), Rl = (w * w + hl * hl) / (2 * hl);
  return Math.max(len(ex + 0.0, ey - (hu - Ru)) - Ru, len(ex, ey + (hl - Rl)) - Rl);
}
export function skull(x, y, z) { // tanpa ciri halus, untuk rambut
  const ax = Math.abs(x);
  let d = smin(ell(x, y - 0.36, z + 0.12, 0.79, 0.79, 0.88), ell(x, y + 0.13, z - 0.16, 0.6, 0.74, 0.6), 0.28);
  d = smin(d, cap(ax, y, z, [0.45, -0.4, 0.02], [0.12, -0.8, 0.44], 0.17, 0.17), 0.22);
  d = smin(d, len(x, y + 0.83, z - 0.5) - 0.15, 0.14);
  return d;
}
export function head(x, y, z) {
  const ax = Math.abs(x);
  let d = skull(x, y, z);
  d = smin(d, len(ax - 0.4, y + 0.17, z - 0.47) - 0.185, 0.2);                                     // tulang pipi
  d = smin(d, cap(ax, y, z, [0.1, 0.27, 0.7], [0.46, 0.27, 0.52], 0.065, 0.06), 0.14);              // tulang kening
  d = smax(d, -ell(ax - 0.31, y - 0.04, z - 0.88, 0.2, 0.14, 0.2), 0.13);                           // soket
  d = smin(d, ell(x, y + 0.45, z - 0.53, 0.32, 0.25, 0.23), 0.16);                                  // muzzle
  // hidung
  let n = cap(x, y, z, [0, 0.16, 0.7], [0, -0.17, 0.95], 0.062, 0.088);
  n = smin(n, len(x, y + 0.2, z - 0.955) - 0.108, 0.06);
  n = smin(n, ell(ax - 0.115, y + 0.235, z - 0.83, 0.078, 0.068, 0.095), 0.05);
  d = smin(d, n, 0.09);
  d = smax(d, -ell(ax - 0.068, y + 0.29, z - 0.88, 0.036, 0.045, 0.055), 0.025);
  // kelopak mata
  const e = len(ax - EY[0], y - EY[1], z - EY[2]);
  d = smin(d, e - ER - 0.026, 0.045);
  const crease = Math.abs(aperture(ax, y - 0.04) - 0.018); d += 0.012 * Math.exp(-crease * crease / 0.00012) * ss(0.09, 0.13, y) * ss(0.45, 0.55, z);
  d = smax(d, -Math.max(aperture(ax, y), EY[2] - z), 0.014);
  d = Math.max(d, -(e - ER - 0.002));
  // bibir
  const my = y - mc(x), dz = z - mz(x), t = clamp(1 - (ax / 0.235) ** 2), q = Math.sqrt(t);
  const up = len(Math.max(0, ax - 0.222), my - 0.03 - 0.012 * Math.exp(-((ax - 0.05) ** 2) / 0.002), dz + 0.018) - 0.034 * q - 0.004;
  const lo = len(Math.max(0, ax - 0.2), my + (0.026 + 0.042 * MO) * t + 0.006, dz + 0.016) - 0.04 * q - 0.003;
  d = smin(d, smin(up, lo, 0.012), 0.04);
  if (MO > 0.05) d = smax(d, -Math.max(my - 0.012, -my - 0.05 * MO * clamp(1 - (ax / 0.18) ** 2), ax - 0.18, 0.42 - z), 0.02);
  d += 0.012 * Math.exp(-((ax - 0.265) ** 2 + (my - 0.01) ** 2) / 0.0014) * (z > 0.4 ? 1 : 0);
  d += 0.012 * Math.exp(-(x * x) / 0.0009) * (my > 0.09 && y < -0.28 && z > 0.5 ? 1 : 0);          // filtrum
  // telinga
  const ey = y + 0.0, ez = z + 0.1, tilt = ez + ey * 0.25;
  let ear = ell(ax - 0.79 - ez * -0.12, ey, tilt, 0.062, 0.2, 0.125);
  ear = smax(ear, -ell(ax - 0.865, ey - 0.02, tilt - 0.012, 0.055, 0.135, 0.075), 0.03);
  ear = smin(ear, ell(ax - 0.8, ey + 0.02, tilt - 0.075, 0.035, 0.05, 0.03), 0.03);
  d = smin(d, ear, 0.05);
  // leher
  d = smin(d, cap(x, y, z, [0, -0.45, -0.14], [0, -1.75, -0.2], 0.33, 0.37), 0.16);
  d = smin(d, cap(ax, y, z, [0.34, -0.5, -0.12], [0.08, -1.5, 0.12], 0.07, 0.07), 0.12);
  return d;
}
let SK = C("#b27c58"); const BL = C("#b5523a"), LP = C("#9c4a40"), DK = C("#74452e"), IN = C("#3a0c0c");
const lerp3 = (a, b, t) => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
function skinColor(x, y, z) {
  const ax = Math.abs(x); let c = SK;
  c = lerp3(c, BL, 0.42 * Math.exp(-((ax - 0.42) ** 2 / 0.03 + (y + 0.17) ** 2 / 0.022)) * (z > 0.2 ? 1 : 0));
  c = lerp3(c, BL, 0.38 * Math.exp(-(x * x / 0.02 + (y + 0.2) ** 2 / 0.014)) * ss(0.8, 0.92, z));
  c = lerp3(c, BL, 0.35 * ss(0.7, 0.82, ax));
  const a = aperture(ax, y); if (z > 0.5) { c = lerp3(c, DK, 0.4 * Math.exp(-(a * a) / 0.0016)); c = lerp3(c, C("#2a130c"), 0.85 * Math.exp(-(a * a) / 0.00008) * (y > 0.06 ? 1 : 0)); }
  const my = y - mc(x), dz = z - mz(x), t = clamp(1 - (ax / 0.27) ** 2);
  const lipU = ss(0.07, 0.052, my) * ss(0.24, 0.21, ax), lipL = ss(-0.122, -0.1, my / Math.max(0.25, Math.sqrt(t)));
  if (z > 0.45) c = lerp3(c, LP, 0.6 * lipU * lipL);
  if (z > 0.35 && dz < -0.06 && ax < 0.21 && my < 0.03 && my > -0.12) c = lerp3(c, IN, ss(-0.06, -0.11, dz));
  const n = noise(x * 5, y * 5, z * 5) * 0.035; return [c[0] * (1 + n), c[1] * (1 + n), c[2] * (1 + n)];
}
/* ---------- badan ---------- */
export const POSE = {
  relax: { S: [0.2, 1.335, -0.005], E: [0.292, 1.08, -0.035], W: [0.31, 0.862, 0.055], D: [0.02, -1, 0.12], N: [-1, 0, 0.12], T: [0, 0, 1], curl: [0.22, 0.3, 0.25] },
  hip: { S: [0.2, 1.335, -0.005], E: [0.345, 1.105, -0.03], W: [0.225, 0.975, 0.165], D: [-0.93, 0.12, 0.05], N: [0, -0.35, -1], T: [0, 1, 0], curl: [0.35, 0.75, 0.5] },
  show: { S: [0.2, 1.335, -0.005], E: [0.37, 1.13, 0.06], W: [0.55, 1.27, 0.17], D: [0.75, 0.42, 0.3], N: [-0.35, 0.9, 0.2], T: [0, 0.2, 1], curl: [0.12, 0.18, 0.15] },
  work: { S: [0.2, 1.335, 0.01], E: [0.29, 1.1, 0.12], W: [0.17, 1.0, 0.33], D: [-0.25, -0.35, 0.9], N: [-0.25, -0.9, -0.35], T: [-1, 0, 0], curl: [0.5, 0.8, 0.6] },
  carry: { S: [0.2, 1.335, 0.0], E: [0.27, 1.08, 0.06], W: [0.17, 1.06, 0.29], D: [-0.55, 0.05, 0.75], N: [0, 1, 0.1], T: [0.6, 0, 0.8], curl: [0.2, 0.35, 0.3] },
};
const flip = (v) => [-v[0], v[1], v[2]];
const arm = (name, s) => { const a = POSE[name]; return s > 0 ? { ...a, s } : { s, S: flip(a.S), E: flip(a.E), W: flip(a.W), D: flip(a.D), N: flip(a.N), T: flip(a.T), curl: a.curl }; };
let THICK = 0.0036, arms = [arm("relax", -1), arm("hip", 1)], MO = 1, SHORT = false;
export const setMouth = (v) => (MO = v);
function fold(x, y, z, A, k) { return noise(x * A[0] + 3.1, y * A[1], z * A[2]) * k; }
function sleeve(x, y, z, a, grow = 0) {
  const d1 = cap(x, y, z, a.S, a.E, 0.071, 0.054), d2 = cap(x, y, z, a.E, a.W, 0.056, 0.036);
  let d = smin(d1, d2, 0.03);
  const de = len(x - a.E[0], y - a.E[1], z - a.E[2]), dw = len(x - a.W[0], y - a.W[1], z - a.W[2]), dsh = len(x - a.S[0] * 0.85, y - a.S[1] + 0.05, z);
  const w = x * 0.35 * a.s + y + z * 0.5 + noise(x * 9, y * 9, z * 9) * 0.03;
  d += 0.0085 * Math.sin(w * 125) * Math.exp(-(de * de) / 0.008) + 0.0035 * Math.sin(w * 190 + 1) * Math.exp(-((dw - 0.07) ** 2) / 0.0016) + 0.004 * Math.sin((x * a.s - y * 0.9) * 110 + noise(x * 12, y * 12, z * 12) * 2) * Math.exp(-(dsh * dsh) / 0.006);
  d += fold(x, y, z, [16, 9, 16], 0.006) + fold(x, y, z, [34, 15, 34], 0.002);
  { const L = len(a.W[0] - a.E[0], a.W[1] - a.E[1], a.W[2] - a.E[2]), h = ((x - a.W[0]) * (a.W[0] - a.E[0]) + (y - a.W[1]) * (a.W[1] - a.E[1]) + (z - a.W[2]) * (a.W[2] - a.E[2])) / L; if (dw < 0.09) d = smax(d, h + 0.012, 0.004); }
  return d - grow;
}
export function torso(x, y, z) {
  const ax = Math.abs(x);
  let d = smin(ell(x, y - 1.235, z - 0.005, 0.18, 0.19, 0.122), ell(x, y - 1.0, z, 0.138, 0.2, 0.104), 0.12);
  d = smin(d, cap(ax, y, z, [0.03, 1.365, -0.005], [0.185, 1.345, -0.005], 0.06, 0.066), 0.07);
  d = smin(d, cap(ax, y, z, [0.02, 1.43, -0.02], [0.13, 1.375, -0.015], 0.055, 0.04), 0.05);
  const an = Math.atan2(x, z), b = Math.exp(-((y - 1.0) ** 2) / 0.009);
  d += b * 0.0095 * Math.sin(an * 17 + noise(x * 10, y * 5, z * 10) * 2.4) + fold(x, y, z, [11, 6, 11], 0.008) + fold(x, y, z, [30, 10, 30], 0.0022);
  d += 0.0065 * Math.sin((ax * 1.1 + y) * 70 + noise(x * 8, y * 8, z * 8) * 2) * Math.exp(-((ax - 0.13) ** 2 + (y - 1.2) ** 2) / 0.006);
  return d;
}
function shirt(x, y, z) {
  let d = Math.max(torso(x, y, z), 0.93 - y);
  for (const a of arms) if (x * a.s > 0.02) d = smin(d, sleeve(x, y, z, a), 0.028);
  return Math.max(d, y - 1.452);
}
function handPts(a) {
  const nrm = (v) => { const l = len(...v); return v.map((c) => c / l); }, D = nrm(a.D); let N = a.N; const dt = N[0] * D[0] + N[1] * D[1] + N[2] * D[2]; N = nrm(N.map((c, i) => c - dt * D[i]));
  const T0 = [D[1] * N[2] - D[2] * N[1], D[2] * N[0] - D[0] * N[2], D[0] * N[1] - D[1] * N[0]], sg = T0[0] * a.T[0] + T0[1] * a.T[1] + T0[2] * a.T[2] > 0 ? 1 : -1, T = T0.map((c) => c * sg);
  const P = (d, n, t) => a.W.map((c, i) => c + 1.12 * (D[i] * d + N[i] * n + T[i] * t)); const F = [];
  [[0.026, 0.95], [0.009, 1.08], [-0.008, 1.0], [-0.024, 0.8]].forEach(([t, l], i) => { let d = 0.083 - Math.abs(t) * 0.18, n = 0.002, an = 0; const pts = [P(d, n, t)]; [0.036, 0.026, 0.02].forEach((L, j) => { an += a.curl[j] * (1 + i * 0.12); d += Math.cos(an) * L * l; n += Math.sin(an) * L * l; pts.push(P(d, n, t * (1 + 0.12 * (j + 1)))); }); F.push(pts); });
  return { F, thumb: [P(0.018, 0.004, 0.022), P(0.048, 0.014, 0.044), P(0.076, 0.022, 0.052), P(0.096, 0.026, 0.052)], w: P(-0.03, 0, 0), p0: P(0.02, 0, 0), P };
}
function handSDF(h) {
  return (x, y, z) => {
    let palm = cap(x, y, z, h.w, h.p0, 0.028, 0.026);
    h.F.forEach((f, i) => { palm = smin(palm, cap(x, y, z, h.P(0.012, 0, [0.014, 0.005, -0.005, -0.013][i]), f[0], 0.017, 0.0135), 0.018); });
    let d = palm;
    for (const f of h.F) { let g = cap(x, y, z, f[0], f[1], 0.0122, 0.0108); g = smin(g, cap(x, y, z, f[1], f[2], 0.0112, 0.0098), 0.004); g = smin(g, cap(x, y, z, f[2], f[3], 0.0098, 0.0082), 0.004); d = smin(d, g, 0.006); }
    const t = h.thumb; let g = cap(x, y, z, t[0], t[1], 0.019, 0.0145); g = smin(g, cap(x, y, z, t[1], t[2], 0.0145, 0.0118), 0.006); g = smin(g, cap(x, y, z, t[2], t[3], 0.012, 0.0095), 0.004);
    return smin(d, g, 0.014);
  };
}
/* ---------- rambut ---------- */
const bandY = (z) => 0.52 + 0.2 * z;
function hairGuides(R) {
  const G = [], M = 420;
  for (let i = 0; i < M; i++) {
    const v = 1 - (i + 0.5) / M * 1.52, a = i * 2.399963 + R() * 0.3, s = Math.sqrt(1 - v * v); let dx = s * Math.sin(a), dy = v, dz = s * Math.cos(a);
    const front = dz > 0 ? mix(0.05, 0.44, ss(0.0, 0.45, dz)) : mix(0.12, -0.6, ss(0, -0.45, dz)); if (dy < front) continue;
    let r = 1.0; for (let k = 0; k < 24; k++) r -= skull(dx * r, 0.2 + dy * r, -0.06 + dz * r) * 0.8;
    let p = [dx * r, 0.2 + dy * r, -0.06 + dz * r]; const side = p[0] >= 0 ? 1 : -1, n = 26, L = SHORT ? mix(0.3, 0.5, R()) * (dy > 0.6 ? 1.35 : 0.8) : mix(1.5, 1.95, R()) * (dy > 0.5 ? 1.18 : 0.95), st = L / n, P = [], ph = R() * 6.28, fr = 5.5 + R() * 2.5, amp = 0.035 + R() * 0.03, lift = dy > 0.45 ? 0.2 : 0.13;
    let d = [dx * 0.8, dy * 0.8, dz * 0.8]; const vol = 0.55 + 0.45 * R(); P.push(...p);
    for (let k = 1; k <= n; k++) {
      const t = k / n, back = p[1] > 0.4 ? (SHORT ? [0.7 + p[0], -0.1, -0.5] : [p[0] * 1.1, -0.1, -1.0]) : [side * 0.1, -1, -0.1]; const w = 0.3;
      for (let c = 0; c < 3; c++) d[c] = mix(d[c], back[c], w); let l = len(...d); d = d.map((c) => c / l);
      p = p.map((c, q) => c + d[q] * st);
      const sd = skull(...p), want = lift * Math.min(1, t * 5) * vol; const e = 0.02;
      const g = [skull(p[0] + e, p[1], p[2]) - sd, skull(p[0], p[1] + e, p[2]) - sd, skull(p[0], p[1], p[2] + e) - sd], gl = len(...g) || 1;
      const nb = SHORT ? 1 : Math.abs(p[1] - bandY(p[2])), tgt = nb < 0.2 ? Math.min(want, 0.05 + nb * 0.45) : want;
      if (sd < tgt || p[1] > -0.15) p = p.map((c, q) => c + (g[q] / gl) * (tgt - sd));
      if (p[2] > 0.28 && p[1] < 0.35 && Math.abs(p[0]) < 0.8) p[2] = mix(p[2], 0.2, 0.5);
      if (p[1] < -1.25) { p[1] = mix(p[1], -1.25, 0.35); p[2] -= 0.02; }
      const wv = Math.sin(t * fr * 3 + ph) * amp * ss(0.25, 0.6, t);
      P.push(p[0] + wv * side * 0.8, p[1], p[2] + wv);
    }
    G.push({ P, n: n + 1, ph });
  }
  return G;
}
const spline = (P, n, m) => { const o = new Float32Array(m * 3); for (let i = 0; i < m; i++) { const t = (i / (m - 1)) * (n - 1), k = Math.min(n - 2, Math.floor(t)), f = t - k; for (let c = 0; c < 3; c++) { const g = (j) => P[clamp(j, 0, n - 1) * 3 + c], a = g(k - 1), b = g(k), d = g(k + 1), e = g(k + 2); o[i * 3 + c] = 0.5 * (2 * b + (d - a) * f + (2 * a - 5 * b + 4 * d - e) * f * f + (3 * b - a - 3 * d + e) * f * f * f); } } return o; };
const HC0 = [C("#24130b"), C("#43240f"), C("#6a3d1c")]; let HC = HC0;
function groom(R, per, fat) {
  const G = hairGuides(R), out = [];
  for (const g of G) {
    const base = spline(g.P, g.n, fat ? 40 : 22);
    if (fat) { out.push({ p: base, r: 0.115 + R() * 0.03, fat: true, c: lerp3(HC[0], HC[1], R()) }); continue; }
    for (let i = 0; i < per; i++) {
      const a = R() * 6.28, r0 = Math.sqrt(R()), P = new Float32Array(base.length), m = base.length / 3, stray = R() < 0.04 ? 2.0 : 1, tw = 2.2 * Math.sin(g.ph), cut = 1 - R() * R() * 0.25;
      for (let k = 0; k < m; k++) { const t = (k / (m - 1)) * cut, kk = t * (m - 1), k0 = Math.min(m - 2, Math.floor(kk)), f = kk - k0; const w = r0 * stray * 0.105 * (0.75 + 0.6 * Math.sin(Math.min(1, t * 1.3) * 3.1416)) * mix(1, 0.3, t * t), an = a + tw * t * 2.5;
                P[k * 3] = mix(base[k0 * 3], base[k0 * 3 + 3], f) + Math.cos(an) * w; P[k * 3 + 1] = mix(base[k0 * 3 + 1], base[k0 * 3 + 4], f) + Math.sin(an) * w * 0.6; P[k * 3 + 2] = mix(base[k0 * 3 + 2], base[k0 * 3 + 5], f) + Math.sin(an + 0.8) * w; }
      const c = lerp3(HC[0], HC[R() < 0.12 ? 2 : 1], R()); out.push({ p: P, r: THICK, tip: 0.25, c });
    }
  }
  return out;
}
function beardMask(x, y, z) {
  const ax = Math.abs(x), my = y - mc(x); if (z < -0.12) return 0;
  const top = ax < 0.3 ? -0.5 : ax < 0.5 ? mix(-0.5, -0.34, (ax - 0.3) / 0.2) : mix(-0.34, 0.12, clamp((ax - 0.5) / 0.17));
  let m = ss(top + 0.09, top - 0.07, y) * ss(-1.02, -0.88, y); if (ax < 0.265 && my > -0.165 && z > 0.4) m = 0;
  if (z > 0.45) m = Math.max(m, ss(0.075, 0.095, my) * ss(0.215, 0.18, my + ax * 0.12) * ss(0.36, 0.33, ax), ss(0.255, 0.28, ax) * ss(0.42, 0.38, ax) * (y < -0.33 ? 1 : 0));
  if (ax < 0.05 && my < -0.13 && z > 0.5 && y > -0.8) m = Math.max(m, 0.8);
  return m;
}
function fur(R, geo, count, mask, dirf, L, r, seg, clump, cols, fat) {
  const p = geo.attributes.position, n = geo.attributes.normal, out = []; let guard = 0;
  while (out.length < count && guard++ < count * 60) {
    const i = Math.floor(R() * p.count), x = p.getX(i), y = p.getY(i), z = p.getZ(i); if (R() > mask(x, y, z)) continue;
    const N = [n.getX(i), n.getY(i), n.getZ(i)], cn = noise(x * clump, y * clump, z * clump), cm = noise(x * clump + 9, y * clump + 4, z * clump), T = dirf(x, y, z), l = L(x, y, z) * mix(0.6, 1.15, R()) * (0.45 + 0.55 * mask(x, y, z)), P = new Float32Array(seg * 3); let q = [x - N[0] * 0.008, y - N[1] * 0.008, z - N[2] * 0.008];
    for (let k = 0; k < seg; k++) { P.set(q, k * 3); const t = k / (seg - 1), w = mix(0.95, 0.22, Math.sqrt(t)); const d = [0, 1, 2].map((c) => N[c] * w + T[c] * (1 - w * 0.6) + [cn, 0, cm][c] * 0.42 + (R() - 0.5) * 0.12), dl = len(...d); q = q.map((c, j) => c + (d[j] / dl) * l / (seg - 1)); }
    out.push({ p: P, r, tip: 0.3, fat, c: lerp3(cols[0], cols[1], R()) });
  }
  return out;
}
/* ---------- bina semua bahagian ---------- */
export function build({ q = 1, mode = "film", hair = "long", beard = true, pose = ["relax", "hip"], dens = 1, mouth = 1, wear = {}, skin = "#b27c58", hairC } = {}) {
  SK = C(skin); HC = hairC ? [0.55, 1, 1.6].map((k) => C(hairC).map((v) => Math.min(1, v * k))) : HC0;
  arms = [arm(pose[0], -1), arm(pose[1], 1)]; MO = mouth; THICK = dens < 0.7 ? 0.0052 : 0.0036; SHORT = hair === "short";
  const W = { cape: true, keris: true, band: true, sampin: true, ...wear }, ext = (c, pad) => [Math.min(...arms.flatMap((a) => [a.S[c], a.E[c], a.W[c]])) - pad, Math.max(...arms.flatMap((a) => [a.S[c], a.E[c], a.W[c]])) + pad], X = ext(0, 0.09), Y = ext(1, 0.09), Zz = ext(2, 0.09);
  const R = rng(7), out = { arms, skin }, solid = mode !== "film", U = (k) => (x, y) => [x * k, y * k];
  const headGeo = mesh(head, [-0.95, -1.72, -1.1], [0.95, 1.25, 1.15], 0.013 / q, { color: skinColor });
  out.head = headGeo;
  // gigi, lidah
  out.teeth = mesh((x, y, z) => { const e = len(x / 0.235, (z - 0.36) / 0.36) - 1, g = Math.abs(((x / 0.058 + 100.5) % 1) - 0.5); return Math.max(Math.abs(e * 0.25) - 0.018, Math.abs(y - (MY - 0.002)) - 0.036 + 0.01 * ss(0.4, 0.5, g), 0.42 - z) + 0.005 * ss(0.42, 0.5, g) - 0.004; }, [-0.28, -0.58, 0.38], [0.28, -0.36, 0.78], 0.006);
  out.tongue = mesh((x, y, z) => ell(x, y + 0.585, z - 0.5, 0.15, 0.05, 0.17), [-0.2, -0.68, 0.3], [0.2, -0.5, 0.72], 0.012);
  // mata
  const eye = new THREE.SphereGeometry(ER, 160, 120), ep = eye.attributes.position, ec = []; const gz = new THREE.Vector3(0.06, 0.03, 1).normalize(), v = new THREE.Vector3();
  for (let i = 0; i < ep.count; i++) { v.fromBufferAttribute(ep, i).normalize(); const a = Math.acos(clamp(v.dot(gz), -1, 1)), th = Math.atan2(v.y - gz.y, v.x - gz.x); let c = lerp3(C("#f4eee6"), C("#d9a596"), ss(0.6, 1.2, a) * 0.5); const st = 0.5 + 0.5 * noise(Math.cos(th) * 9, Math.sin(th) * 9, a * 4); const iris = lerp3(lerp3(C("#5a2a10"), C("#8f5220"), st), C("#2a1206"), ss(0.38, 0.54, a)); c = lerp3(iris, c, ss(0.53, 0.565, a)); c = lerp3(C("#040202"), c, ss(0.235, 0.26, a)); ec.push(...c); }
  eye.setAttribute("color", new THREE.Float32BufferAttribute(ec, 3)); out.eye = eye;
  // rambut
  out.hair = strands(groom(R, solid ? 0 : Math.round(130 * dens), solid), solid ? 14 : 3);
  out.scalp = mesh((x, y, z) => Math.max(skull(x, y, z) - 0.012, -(y - (z > 0 ? mix(0.12, 0.7, ss(0.05, 0.5, z)) : mix(0.2, -0.75, ss(0, -0.4, z))))), [-1, -0.9, -1.2], [1, 1.35, 1], 0.025);
  const bdir = (x, y, z) => { const my = y - mc(x), s = Math.sign(x) || 1; return my > 0.05 && Math.abs(x) < 0.34 && z > 0.5 ? [s * 0.9, -0.55, 0.05] : [x * 0.15, -1, 0.12]; };
  const bl = (x, y, z) => { const my = y - mc(x); return my > 0.05 && Math.abs(x) < 0.36 && z > 0.45 ? 0.13 : mix(0.05, 0.22, ss(-0.25, -0.8, y)); };
  const brow = (x, y, z) => { const ax = Math.abs(x); if (z < 0.35 || ax < 0.1 || ax > 0.54) return 0; const t = (ax - 0.1) / 0.44, cy = 0.235 + 0.085 * Math.sin(t * 2.5) - 0.045 * t; return ss(mix(0.058, 0.02, t * t), 0.004, Math.abs(y - cy)); };
  if (solid) { // janggut dan kening diukir sebagai satu bentuk
    const gm = (f) => (x, y, z) => { let a = 0; for (const [p, q] of [[0, 0], [0.03, 0], [-0.03, 0], [0, 0.03], [0, -0.03]]) a += f(x + p, y + q, z); return a / 5; }, bm = gm(beardMask), wm = gm(brow);
    out.beard = mesh((x, y, z) => { const m = bm(x, y, z), low = ss(-0.35, -0.85, y); return (head(x, y, z) - mix(-0.03, 0.075 + 0.07 * low, m) + 0.016 * m * Math.sin(x * 46 + Math.sin(y * 9 + x * 4) * 1.6)) * 0.8; }, [-0.9, -1.25, -0.25], [0.9, 0.3, 1.15], 0.011 / q);
    out.brows = mesh((x, y, z) => (head(x, y, z) - mix(-0.03, 0.05, wm(x, y, z)) + 0.006 * Math.sin(Math.abs(x) * 70 - y * 50)) * 0.8, [-0.62, 0.1, 0.3], [0.62, 0.45, 0.95], 0.008 / q);
  } else {
    out.beard = strands(fur(R, headGeo, beard ? Math.round(30000 * dens) : 0, beardMask, bdir, bl, dens < 0.7 ? 0.0042 : 0.0031, 6, 7, HC), 3);
    out.brows = strands(fur(R, headGeo, 5200, brow, (x, y) => [Math.sign(x), y < 0.26 ? 0.5 : -0.05, -0.4], () => 0.1, 0.0033, 6, 8, HC), 3);
  }
  const lash = []; for (const s of [-1, 1]) for (let i = 0; i < 70; i++) { const t = i / 69, ex = mix(-0.155, 0.17, t), w = 0.17, hu = 0.082, Ru = (w * w + hu * hu) / (2 * hu); let ly = Math.sqrt(Math.max(0, Ru * Ru - ex * ex)) + hu - Ru; const c = Math.cos(0.1), sn = Math.sin(0.1), X = ex * c - ly * sn, Y = ex * sn + ly * c, zz = Math.sqrt(Math.max(0, (ER + 0.02) ** 2 - X * X - Y * Y)), P = new Float32Array(15), L = mix(0.022, 0.05, t); for (let k = 0; k < 5; k++) { const u = k / 4; P.set([s * (EY[0] + X + u * L * mix(-0.2, 0.9, t)), EY[1] + Y + L * u * u * 0.9 - 0.003, EY[2] + zz + L * 0.75 * u], k * 3); } lash.push({ p: P, r: 0.0055, tip: 0.2, c: C("#0a0504") }); }
  out.lash = strands(lash);
  // ikat kepala emas: jejak permukaan kepala
  const ring = (a, off) => { const dx = Math.sin(a), dz = Math.cos(a); let r = 1.2; for (let k = 0; k < 30; k++) { const z = -0.06 + dz * r; r -= (skull(dx * r, bandY(z), z) - off) * 0.8; } return [dx * r, bandY(-0.06 + dz * r), -0.06 + dz * r]; };
  out.band = surf((u, w) => { const a = u * 6.28318, b = w * 6.28318, prof = [Math.cos(b), Math.sin(b)], h = 0.062 + 0.045 * Math.exp(-((Math.min(u, 1 - u) * 6.28) ** 2) / 0.05), rad = 0.02; const p = ring(a, 0.115 + rad * Math.sign(prof[0]) * Math.pow(Math.abs(prof[0]), 0.4) + 0.008 * Math.max(0, prof[0]) * Math.cos(prof[1] * 9)); return [p[0], p[1] + h * Math.sign(prof[1]) * Math.pow(Math.abs(prof[1]), 0.6), p[2]]; }, 260, 40);
  out.beads = []; for (let i = 0; i < 64; i++) for (const s of [-1, 1]) { const a = (i / 64) * 6.28318, m = Math.min(i, 64 - i) / 64 * 6.28, p = ring(a, 0.145); out.beads.push([p[0], p[1] + s * (0.05 + 0.045 * Math.exp(-(m * m) / 0.05)), p[2]]); }
  out.gem = ring(0, 0.16); out.gems = [-0.62, -0.31, 0.31, 0.62].map((a) => ring(a, 0.145));
  // badan
  out.shirt = mesh(shirt, [X[0], Math.min(0.9, Y[0]), Math.min(-0.2, Zz[0])], [X[1], Math.max(1.47, Y[1]), Math.max(0.2, Zz[1])], 0.0032 / q, { uv: U(1) });
  out.cuffs = mesh((x, y, z) => { let d = 9; for (const a of arms) { const dw = len(x - a.W[0], y - a.W[1], z - a.W[2]); const D = [0, 1, 2].map((c) => (a.W[c] - a.E[c]) / len(a.W[0] - a.E[0], a.W[1] - a.E[1], a.W[2] - a.E[2])), h = (x - a.W[0]) * D[0] + (y - a.W[1]) * D[1] + (z - a.W[2]) * D[2], A = a.W.map((c, i) => c - D[i] * 0.1), B = a.W.map((c, i) => c + D[i] * 0.03); d = Math.min(d, smax(smax(cap(x, y, z, A, B, 0.052, 0.047), Math.abs(h + 0.022) - 0.026, 0.004), -(cap(x, y, z, A, B, 0.046, 0.041)), 0.003) - 0.0008 * Math.cos((h + 0.022) * 480)); } return d; }, [X[0], Y[0], Zz[0]], [X[1], Y[1], Zz[1]], 0.003 / q, { uv: U(1) });
  const front = (x, y, z, g) => Math.max(torso(x, y, z) - g, -z);
  out.placket = mesh((x, y, z) => Math.max(front(x, y, z, 0.0045), Math.abs(x) - 0.021, 1.0 - y, y - 1.44), [-0.03, 0.98, 0], [0.03, 1.46, 0.2], 0.0022, { uv: U(1) });
  const col = (x, y, z, g) => { const yy = y - z * 0.12, e = len(x, z + 0.008) - (0.083 + (yy - 1.43) * 0.05); return Math.max(Math.abs(e) - 0.0042 - g, Math.abs(yy - 1.449) - 0.027); };
  out.collar = mesh((x, y, z) => smax(col(x, y, z, 0), -(Math.max(Math.abs(x) - 0.006 - Math.max(0, y - 1.44) * 0.25, -z)), 0.004) - 0.0015, [-0.12, 1.4, -0.12], [0.12, 1.5, 0.12], 0.002, { uv: U(1) });
  out.collarTrim = surf((u, w) => { const a = 0.09 + u * (6.28318 - 0.18), b = w * 6.28318, r = 0.0846, x = Math.sin(a) * (r + Math.cos(b) * 0.0062), z = -0.008 + Math.cos(a) * (r + Math.cos(b) * 0.0062); return [x, 1.4775 + z * 0.12 + Math.sin(b) * 0.0045, z]; }, 120, 10);
  out.buttons = [1.41, 1.345, 1.28, 1.215, 1.15].map((y) => { let z = 0.3; for (let k = 0; k < 30; k++) z -= torso(0, y, z) * 0.8; return [0, y, z + 0.006]; });
  for (const [i, a] of arms.entries()) { const h = handPts(a), all = [...h.F.flat(), ...h.thumb, h.w], lo = [0, 1, 2].map((c) => Math.min(...all.map((p) => p[c])) - 0.035), hi = [0, 1, 2].map((c) => Math.max(...all.map((p) => p[c])) + 0.035); const tips = h.F.map((f) => f[3]).concat([h.thumb[3]]), kn = h.F.flatMap((f) => [f[0], f[1], f[2]]);
    out["hand" + i] = mesh(handSDF(h), lo, hi, 0.0019 / q, { color: (x, y, z) => { let t = 0; for (const p of tips) t = Math.max(t, Math.exp(-((x - p[0]) ** 2 + (y - p[1]) ** 2 + (z - p[2]) ** 2) / 0.00025)); let k = 0; for (const p of kn) k = Math.max(k, Math.exp(-((x - p[0]) ** 2 + (y - p[1]) ** 2 + (z - p[2]) ** 2) / 0.00018)); return lerp3(SK, BL, 0.35 * t + 0.16 * k); } }); }
  // sampin songket, tali pinggang, seluar, kasut
  const pl = (a) => 0.55 * Math.sin(a * 13 + 0.8 * Math.sin(a * 3)) + 0.35 * Math.sin(a * 7 + 1.3);
  out.sampin = surf((u, w) => { const a = u * 6.28318 + 0.5, k = Math.pow(w, 0.75), rx = mix(0.146, 0.212, k), rz = mix(0.112, 0.178, k), f = 1 + pl(a) * 0.055 * (0.25 + w), ov = u < 0.04 ? 0.012 * (1 - u / 0.04) : 0, hem = 0.655 + 0.05 * Math.sin(a - 0.4) + 0.006 * pl(a); return [Math.sin(a) * (rx * f + ov), mix(1.0, hem, w), Math.cos(a) * (rz * f + ov)]; }, 420, 90, [4, 1.6]);
  out.belt = surf((u, w) => { const a = u * 6.28318, b = w * 6.28318, c = Math.cos(b), s = Math.sin(b), e = Math.sign(c) * Math.pow(Math.abs(c), 0.5) * 0.007, k = 1 + pl(a) * 0.008; return [Math.sin(a) * (0.153 * k + e), 0.992 + 0.027 * Math.sign(s) * Math.pow(Math.abs(s), 0.6), Math.cos(a) * (0.12 * k + e)]; }, 200, 24, [6, 1]);
  out.buckle = mesh((x, y, z) => { const r = len(x / 1.45, y - 0.992), th = Math.atan2(y - 0.992, x / 1.45); return Math.max(r - 0.042 - 0.0018 * Math.cos(th * 16), Math.abs(z - 0.133) - 0.008 - 0.004 * ss(0.042, 0.02, r) - 0.0022 * Math.cos(r * 520) - 0.0014 * Math.cos(th * 16) * ss(0.01, 0.02, r)) * 0.8; }, [-0.075, 0.94, 0.1], [0.075, 1.045, 0.16], 0.0016);
  const leg = (x, y, z) => { const ax = Math.abs(x); let d = smin(cap(ax, y, z, [0.075, 0.9, 0], [0.095, 0.5, 0.01], 0.088, 0.066), cap(ax, y, z, [0.095, 0.5, 0.01], [0.1, 0.1, -0.01], 0.066, 0.05), 0.04); return Math.max(d + 0.004 * Math.sin(y * 95 + noise(x * 9, y * 9, z * 9) * 3) * Math.exp(-((y - 0.17) ** 2) / 0.01) + fold(x, y, z, [13, 7, 13], 0.004), 0.07 - y); };
  out.legs = mesh(leg, [-0.2, 0.05, -0.12], [0.2, 1.0, 0.12], 0.005, { uv: U(1) });
  out.shoes = mesh((x, y, z) => { const ax = Math.abs(x) - 0.105; let d = smin(cap(ax, y, z, [0, 0.05, -0.03], [0.012, 0.035, 0.12], 0.05, 0.034), cap(ax, y, z, [0, 0.06, -0.02], [0, 0.12, -0.015], 0.05, 0.054), 0.04); return Math.max(d, -y + 0.002); }, [-0.2, -0.01, -0.12], [0.2, 0.17, 0.2], 0.0045);
  if (W.shawl) out.shawl = mesh((x, y, z) => { let d = smin(skull(x, y, z) - 0.12, ell(x, y + 1.35, z + 0.1, 1.05, 0.62, 0.72), 0.5); d += 0.03 * Math.sin((x * 1.2 + y * 0.8) * 13 + noise(x * 2, y * 2, z * 2) * 2) * ss(-0.3, -1.0, y); return smax(d, -ell(x, y + 0.1, z - 0.85, 0.56, 0.72, 0.62), 0.08); }, [-1.2, -2.05, -1.15], [1.2, 1.4, 1.15], 0.022 / q);
  if (W.wrap) out.wrap = mesh((x, y, z) => { const yy = y - 0.52 - z * 0.12, an = Math.atan2(x, z); let d = smax(skull(x, y, z) - 0.17 - 0.03 * Math.sin(yy * 26 + an * 2.0) - 0.02 * noise(x * 5, y * 5, z * 5), Math.abs(yy) - 0.24, 0.12); d = smin(d, cap(x, y, z, [0.35, 0.75, 0.55], [0.62, 1.28, 0.3], 0.16, 0.04), 0.14); return d; }, [-1.15, 0.0, -1.3], [1.15, 1.5, 1.2], 0.02 / q);
  // selendang bahu
  out.cape = surf((u, w) => { const s = u * 2 - 1, a = s * 1.72, k = Math.pow(w, 0.8), f = Math.sin(a * 9 + 0.6 * Math.sin(a * 4)) * 0.5 + 0.3 * Math.sin(a * 17 + 1), rx = mix(0.175, 0.36, k) + f * 0.028 * ss(0, 0.5, w), rz = mix(0.085, 0.26, k) + f * 0.028 * ss(0, 0.5, w); return [-Math.sin(a) * rx + 0.1 * k * k, mix(1.425 - 0.032 * s * s, 0.24, w) , -Math.cos(a) * rz - 0.015 - 0.05 * k]; }, 300, 120, [1.2, 1.3]);
  out.clasp = [-1, 1].map((s) => [s * 0.155, 1.4, 0.052]);
  // keris
  const K0 = [0.035, 1.02, 0.15], K1 = [0.135, 0.8, 0.2];
  out.kerisWood = mesh((x, y, z) => smin(cap(x, y, z, K0, K1, 0.014, 0.0095), cap(x, y, z, [-0.012, 1.028, 0.146], [0.08, 1.052, 0.155], 0.0125, 0.007), 0.012), [-0.05, 0.76, 0.1], [0.17, 1.1, 0.24], 0.0024);
  out.kerisHilt = mesh((x, y, z) => { let d = cap(x, y, z, [0.026, 1.045, 0.149], [0.008, 1.085, 0.152], 0.009, 0.011); d = smin(d, cap(x, y, z, [0.008, 1.085, 0.152], [-0.026, 1.118, 0.166], 0.012, 0.014), 0.01); return smin(d, cap(x, y, z, [-0.026, 1.118, 0.166], [-0.05, 1.108, 0.178], 0.013, 0.006), 0.008) + 0.0006 * Math.sin(y * 900); }, [-0.08, 1.02, 0.12], [0.06, 1.15, 0.2], 0.0018);
  out.kerisRing = [0.026, 1.043, 0.149];
  if (!W.cape) { delete out.cape; out.clasp = []; } if (!W.keris) { delete out.kerisWood; delete out.kerisHilt; delete out.kerisRing; } if (!W.band) { delete out.band; delete out.gem; out.gems = []; out.beads = []; } if (!W.sampin) delete out.sampin; if (W.plain) { delete out.placket; delete out.collarTrim; delete out.cuffs; delete out.buckle; } if (hair === "none") delete out.hair; if (!beard) delete out.beard;
  return out;
}

export function bustGeo(q = 1) { // patung dada: kepala sama, mulut tertutup, rambut ikal, kain berlipat
  MO = 0; SM = 0.12; EY[2] = 0.54; const S = 0.2, H = [0, 1.7, 0.025], R = rng(21);
  const body = mesh((x, y, z) => { const X = x / S, Y = (y - H[1]) / S, Zz = (z - H[2]) / S; let hd = smin(head(X, Y, Zz), cap(X, Y, Zz, [0, 0.3, 0.71], [0, -0.19, 0.95], 0.08, 0.1), 0.1); { const ax = Math.abs(X), t = (ax - 0.08) / 0.46, cy = 0.225 + 0.06 * Math.sin(t * 2.6), w = Math.exp(-((Y - cy) ** 2) / 0.0016) * ss(-0.05, 0.12, t) * ss(1.05, 0.75, t) * ss(0.2, 0.4, Zz); hd -= 0.032 * w; } { const ex = Math.abs(X) - EY[0], ey = Y - EY[1], ez = Zz - EY[2]; hd = smin(hd, len(ex, ey, ez) - ER + 0.004, 0.012); hd = smax(hd, -(len(ex + 0.01, ey - 0.005, ez - ER - 0.022) - 0.045), 0.015); } hd = smin(hd, ell(X, Y + 0.72, Zz - 0.36, 0.33, 0.17, 0.27), 0.16); hd = smin(hd, cap(X, Y, Zz, [0, -0.6, -0.12], [0, -1.7, -0.12], 0.42, 0.46), 0.16); let d = smin(hd * S, ell(x, y - 1.235, z - 0.005, 0.185, 0.2, 0.125), 0.05); d = smin(d, cap(Math.abs(x), y, z, [0.03, 1.365, -0.005], [0.2, 1.335, -0.005], 0.062, 0.075), 0.06);
    const k = ss(0.0, 0.05, 1.36 - y - x * 0.9) * ss(1.5, 1.42, y); d -= k * (0.016 + 0.011 * Math.sin((y * 0.75 + x * 0.95) * 105 + noise(x * 7, y * 7, z * 7) * 1.8)); return smax(d, len(x / 1.18, Math.min(0, y - 1.42) / 1.35, z) - 0.268, 0.02); }, [-0.34, 1.03, -0.3], [0.34, 1.98, 0.3], 0.0025 / Math.max(q, 0.9));
  const curls = [], M = 330; for (let i = 0; i < M; i++) { const v = 1 - (i + 0.5) / M * 1.5, a = i * 2.399963, s = Math.sqrt(1 - v * v), dx = s * Math.sin(a), dy = v, dz = s * Math.cos(a), fr = dz > 0 ? mix(-0.1, 0.42, ss(0, 0.5, dz)) : mix(-0.1, -0.62, ss(0, -0.45, dz)); if (dy < fr) continue;
    let r = 1; for (let k = 0; k < 24; k++) r -= skull(dx * r, 0.2 + dy * r, -0.06 + dz * r) * 0.8; const N = [dx, dy, dz], T = [dz, 0, -dx], l = len(...T) || 1, U = T.map((c) => c / l), B = [N[1] * U[2] - N[2] * U[1], N[2] * U[0] - N[0] * U[2], N[0] * U[1] - N[1] * U[0]], c0 = [dx * r, 0.2 + dy * r, -0.06 + dz * r], m = 34, P = new Float32Array(m * 3), ph = R() * 6.28, dir = R() < 0.5 ? 1 : -1; for (let k = 0; k < m; k++) { const t = k / (m - 1), an = ph + dir * t * 9.5, rr = mix(0.105, 0.018, t), up = mix(0.0, 0.1, t); for (let c = 0; c < 3; c++) P[k * 3 + c] = c0[c] + (U[c] * Math.cos(an) + B[c] * Math.sin(an)) * rr + N[c] * up; } curls.push({ p: P, r: 0.034, fat: true, pow: 6, c: [1, 1, 1] }); }
  const brow = mesh((x, y, z) => { const ax = Math.abs(x), t = (ax - 0.08) / 0.46, cy = 0.225 + 0.06 * Math.sin(t * 2.6); return Math.max(head(x, y, z) - 0.03 * ss(0.05, 0.0, Math.abs(y - cy)) * ss(-0.05, 0.1, t) * ss(1.05, 0.8, t) + 0.012, -z); }, [-0.6, 0.1, 0.3], [0.6, 0.4, 0.95], 0.01);
  const leaves = []; for (let i = 0; i < 46; i++) { const a = mix(-2.7, 2.7, i / 45), dx = Math.sin(a), dz = Math.cos(a), y = 0.62 - 0.2 * dz + (i % 2 ? 0.05 : -0.03); let r = 1.2; for (let k = 0; k < 30; k++) r -= (skull(dx * r, y, -0.06 + dz * r) - 0.13) * 0.8; leaves.push({ p: [dx * r, y, -0.06 + dz * r], a, up: i % 2 ? 0.5 : -0.35, s: Math.sign(a) || 1 }); }
  MO = 1; SM = 0.95; EY[2] = 0.545; return { body, curls: strands(curls, 12), brow, leaves, S, H };
}
