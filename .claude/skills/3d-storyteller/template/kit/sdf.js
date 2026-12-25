import * as THREE from "three";
export const len = (x, y, z = 0) => Math.sqrt(x * x + y * y + z * z);
export const mix = (a, b, t) => a + (b - a) * t;
export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * 0.25; };
export const smax = (a, b, k) => -smin(-a, -b, k);
export const ell = (x, y, z, a, b, c) => { const k0 = len(x / a, y / b, z / c), k1 = len(x / (a * a), y / (b * b), z / (c * c)); return k1 < 1e-9 ? -Math.min(a, b, c) : (k0 * (k0 - 1)) / k1; };
export const cap = (x, y, z, A, B, r1, r2 = r1) => {
  const bx = B[0] - A[0], by = B[1] - A[1], bz = B[2] - A[2], px = x - A[0], py = y - A[1], pz = z - A[2];
  const h = clamp((px * bx + py * by + pz * bz) / (bx * bx + by * by + bz * bz));
  return len(px - bx * h, py - by * h, pz - bz * h) - (r1 + (r2 - r1) * h);
};
export const rng = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
// noise nilai 3D licin
const h3 = (x, y, z) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 1274126177); n = Math.imul(n ^ (n >>> 13), 1274126177); return ((n ^ (n >>> 16)) >>> 0) / 4294967296; };
export const noise = (x, y, z) => {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z); let a = x - X, b = y - Y, c = z - Z; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); c = c * c * (3 - 2 * c);
  const l = mix, f = (i, j, k) => h3(X + i, Y + j, Z + k);
  return l(l(l(f(0, 0, 0), f(1, 0, 0), a), l(f(0, 1, 0), f(1, 1, 0), a), b), l(l(f(0, 0, 1), f(1, 0, 1), a), l(f(0, 1, 1), f(1, 1, 1), a), b), c) * 2 - 1;
};
const E = [[0,0,0,1,0,0],[0,1,0,1,1,0],[0,0,1,1,0,1],[0,1,1,1,1,1],[0,0,0,0,1,0],[1,0,0,1,1,0],[0,0,1,0,1,1],[1,0,1,1,1,1],[0,0,0,0,0,1],[1,0,0,1,0,1],[0,1,0,0,1,1],[1,1,0,1,1,1]];
// surface nets; blok jauh dari permukaan dilangkau
export function mesh(f, min, max, step, { color, uv } = {}) {
  const N = [0, 1, 2].map((i) => Math.ceil((max[i] - min[i]) / step) + 1), [nx, ny, nz] = N, B = 8;
  const V = new Float32Array(nx * ny * nz), id = (i, j, k) => i + nx * (j + ny * k), hd = B * step * 0.5 * 1.7320508;
  const live = [];
  for (let K = 0; K < nz; K += B) for (let J = 0; J < ny; J += B) for (let I = 0; I < nx; I += B) {
    const c = f(min[0] + (I + B / 2) * step, min[1] + (J + B / 2) * step, min[2] + (K + B / 2) * step), skip = Math.abs(c) > hd * 2.2;
    if (!skip) live.push([I, J, K]);
    for (let k = K; k < Math.min(K + B, nz); k++) for (let j = J; j < Math.min(J + B, ny); j++) for (let i = I; i < Math.min(I + B, nx); i++) V[id(i, j, k)] = skip ? c : f(min[0] + i * step, min[1] + j * step, min[2] + k * step);
  }
  const cell = new Int32Array(nx * ny * nz).fill(-1), pos = [], nor = [], col = [], uvs = [], ind = [], e = step * 0.6;
  const each = (fn, lo) => { for (const [I, J, K] of live) for (let k = Math.max(K, lo); k < Math.min(K + B, nz - 1); k++) for (let j = Math.max(J, lo); j < Math.min(J + B, ny - 1); j++) for (let i = Math.max(I, lo); i < Math.min(I + B, nx - 1); i++) fn(i, j, k); };
  each((i, j, k) => {
    let sx = 0, sy = 0, sz = 0, n = 0;
    for (const q of E) { const u = V[id(i + q[0], j + q[1], k + q[2])], v = V[id(i + q[3], j + q[4], k + q[5])]; if (u < 0 !== v < 0) { const t = u / (u - v); sx += q[0] + (q[3] - q[0]) * t; sy += q[1] + (q[4] - q[1]) * t; sz += q[2] + (q[5] - q[2]) * t; n++; } }
    if (!n) return;
    const x = min[0] + (i + sx / n) * step, y = min[1] + (j + sy / n) * step, z = min[2] + (k + sz / n) * step;
    cell[id(i, j, k)] = pos.length / 3; pos.push(x, y, z);
    const gx = f(x + e, y, z) - f(x - e, y, z), gy = f(x, y + e, z) - f(x, y - e, z), gz = f(x, y, z + e) - f(x, y, z - e), l = len(gx, gy, gz) || 1;
    nor.push(gx / l, gy / l, gz / l);
    if (color) col.push(...color(x, y, z, gx / l, gy / l, gz / l));
    if (uv) uvs.push(...uv(x, y, z)); else uvs.push(x, y);
  }, 0);
  const quad = (a, b, c, d, u) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; if (u) ind.push(a, b, c, a, c, d); else ind.push(a, c, b, a, d, c); };
  each((i, j, k) => {
    const u = V[id(i, j, k)] < 0;
    if (u !== V[id(i + 1, j, k)] < 0) quad(cell[id(i, j - 1, k - 1)], cell[id(i, j, k - 1)], cell[id(i, j, k)], cell[id(i, j - 1, k)], u);
    if (u !== V[id(i, j + 1, k)] < 0) quad(cell[id(i - 1, j, k - 1)], cell[id(i - 1, j, k)], cell[id(i, j, k)], cell[id(i, j, k - 1)], u);
    if (u !== V[id(i, j, k + 1)] < 0) quad(cell[id(i - 1, j - 1, k)], cell[id(i, j - 1, k)], cell[id(i, j, k)], cell[id(i - 1, j, k)], u);
  }, 1);
  return geom(pos, ind, nor, uvs, color && col);
}
export function geom(pos, ind, nor, uvs, col) {
  const g = new THREE.BufferGeometry(); const F = (a, n) => new THREE.BufferAttribute(a instanceof Float32Array ? a : new Float32Array(a), n);
  g.setAttribute("position", F(pos, 3)); g.setIndex(new THREE.BufferAttribute(ind instanceof Uint32Array ? ind : new Uint32Array(ind), 1));
  if (nor) g.setAttribute("normal", F(nor, 3)); if (uvs) g.setAttribute("uv", F(uvs, 2)); if (col) g.setAttribute("color", F(col, 3));
  if (!nor) g.computeVertexNormals(); return g;
}
export function surf(fn, nu, nv, uvk = [1, 1]) {
  const pos = [], ind = [], uv = [];
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { pos.push(...fn(i / nu, j / nv)); uv.push((i / nu) * uvk[0], (j / nv) * uvk[1]); }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, b = a + 1, c = a + nu + 1, d = c + 1; ind.push(a, c, b, b, c, d); }
  return geom(pos, ind, null, uv);
}
// berkas helai: curves = [{p:Float32Array(3n), r, tip, c:[r,g,b]}]
export function strands(curves, sides = 3) {
  let nv = 0, ni = 0; for (const c of curves) { const n = c.p.length / 3; nv += n * sides; ni += (n - 1) * sides * 6; }
  const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), col = new Float32Array(nv * 3), uv = new Float32Array(nv * 2), ind = new Uint32Array(ni); let v = 0, q = 0;
  for (const c of curves) {
    const n = c.p.length / 3, P = c.p, s0 = v; let ux = 0.31, uy = 0.2, uz = 0.93;
    for (let i = 0; i < n; i++) {
      const a = Math.max(0, i - 1) * 3, b = Math.min(n - 1, i + 1) * 3; let tx = P[b] - P[a], ty = P[b + 1] - P[a + 1], tz = P[b + 2] - P[a + 2], l = len(tx, ty, tz) || 1; tx /= l; ty /= l; tz /= l;
      let d = ux * tx + uy * ty + uz * tz; ux -= d * tx; uy -= d * ty; uz -= d * tz; l = len(ux, uy, uz) || 1; ux /= l; uy /= l; uz /= l;
      const wx = ty * uz - tz * uy, wy = tz * ux - tx * uz, wz = tx * uy - ty * ux, t = i / (n - 1);
      const r = c.fat ? c.r * Math.sqrt(Math.max(0.0004, Math.min(1, t * 9 + 0.35) * (1 - Math.pow(t, c.pow || 3)))) : c.r * mix(1, c.tip ?? 0.15, t * t);
      for (let s = 0; s < sides; s++) { const an = (s / sides) * 6.28318, ca = Math.cos(an), sa = Math.sin(an), X = ux * ca + wx * sa, Y = uy * ca + wy * sa, Z = uz * ca + wz * sa; pos.set([P[i * 3] + X * r, P[i * 3 + 1] + Y * r, P[i * 3 + 2] + Z * r], v * 3); nor.set([X, Y, Z], v * 3); col.set(c.c, v * 3); uv.set([s / sides, t], v * 2); v++; }
      if (i < n - 1) for (let s = 0; s < sides; s++) { const a0 = s0 + i * sides + s, a1 = s0 + i * sides + ((s + 1) % sides), b0 = a0 + sides, b1 = a1 + sides; ind.set([a0, a1, b0, a1, b1, b0], q); q += 6; }
    }
  }
  return geom(pos, ind, nor, uv, col);
}
