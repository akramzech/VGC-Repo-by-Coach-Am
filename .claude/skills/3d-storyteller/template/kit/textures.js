import * as THREE from "three";
import { rng, noise } from "./sdf.js";
const tex = (cv, rep, srgb) => { const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const canvas = (w, h, f) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); return c; };
// height -> normal map (boleh diulang)
export function normalFrom(n, hf, k) { return canvas(n, n, (g) => { const H = new Float32Array(n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) H[y * n + x] = hf(x / n, y / n); const im = g.createImageData(n, n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const dx = (H[y * n + ((x + 1) % n)] - H[y * n + ((x + n - 1) % n)]) * k, dy = (H[((y + 1) % n) * n + x] - H[((y + n - 1) % n) * n + x]) * k, l = Math.hypot(dx, dy, 1), i = (y * n + x) * 4; im.data[i] = (-dx / l * 0.5 + 0.5) * 255; im.data[i + 1] = (dy / l * 0.5 + 0.5) * 255; im.data[i + 2] = (1 / l * 0.5 + 0.5) * 255; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); }); }
export const weave = (rep) => tex(normalFrom(256, (u, v) => { const T = 16, a = Math.sin(u * T * 6.283), b = Math.sin(v * T * 6.283), o = (Math.floor(u * T * 2) + Math.floor(v * T * 2)) % 2; return (o ? Math.abs(a) : Math.abs(b)) * 0.8; }, 1.1), rep);
export const clayBump = (rep) => tex(normalFrom(512, (u, v) => { const X = Math.cos(u * 6.283), Y = Math.sin(u * 6.283), Z = Math.cos(v * 6.283), W = Math.sin(v * 6.283); return noise(X * 3 + W * 2, Y * 3 + Z * 2, Z * 3) * 1.4 + noise(X * 9 + W * 7, Y * 9, Z * 9) * 0.5 + 0.22 * Math.sin((u * 8 + noise(X * 2, Y * 2, W * 2) * 0.8) * 40); }, 5), rep);
// songket: motif bunga tabur, pucuk rebung dan jalur emas atas merah tua
export function songket(base = "#4a0f1c") {
  const S = 1024, draw = (g, bg, fg, fg2) => { g.fillStyle = bg; g.fillRect(0, 0, S, S); g.fillStyle = fg; const d = (x, y, r) => { g.beginPath(); g.moveTo(x, y - r); g.lineTo(x + r, y); g.lineTo(x, y + r); g.lineTo(x - r, y); g.fill(); };
    for (let j = 0; j < 5; j++) for (let i = 0; i < 8; i++) { const x = (i + (j % 2) * 0.5 + 0.25) * 128, y = 60 + j * 118; d(x, y, 15); for (const [a, b] of [[-26, 0], [26, 0], [0, -26], [0, 26]]) d(x + a, y + b, 9); for (const [a, b] of [[-20, -20], [20, 20], [20, -20], [-20, 20]]) d(x + a, y + b, 5); }
    for (const [y, h] of [[640, 10], [660, 5], [968, 5], [982, 14]]) g.fillRect(0, y, S, h);
    for (let i = 0; i < 16; i++) { const x = i * 64; g.fillStyle = fg; g.beginPath(); g.moveTo(x, 960); g.lineTo(x + 32, 700); g.lineTo(x + 64, 960); g.fill(); g.fillStyle = bg; g.beginPath(); g.moveTo(x + 13, 950); g.lineTo(x + 32, 768); g.lineTo(x + 51, 950); g.fill(); g.fillStyle = fg; d(x + 32, 915, 11); d(x + 32, 880, 8); d(x + 32, 850, 6); d(x, 690, 9); }
    g.globalAlpha = 0.16; g.fillStyle = "#000"; for (let y = 0; y < S; y += 4) g.fillRect(0, y, S, 1.5); g.globalAlpha = 1; };
  const col = canvas(S, S, (g) => draw(g, base, "#d9a441")), m = canvas(S, S, (g) => draw(g, "rgb(255,205,0)", "rgb(255,95,225)"));
  const a = tex(col, 1, true), b = tex(m, 1); return { map: a, mr: b };
}
export function wood(c1, c2, rep = 1) { const R = rng(3); return tex(canvas(1024, 1024, (g, w, h) => { g.fillStyle = c1; g.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { g.strokeStyle = R() < 0.5 ? c2 : "rgba(20,8,2,.5)"; g.globalAlpha = 0.05 + R() * 0.16; g.lineWidth = 0.6 + R() * 2.6; const y = R() * h, a = R() * 6, f = 1 + R() * 2; g.beginPath(); for (let x = 0; x <= w; x += 16) g.lineTo(x, y + Math.sin((x / w) * 6.283 * Math.round(f) + a) * 5); g.stroke(); } g.globalAlpha = 1; }), rep, true); }

export const pores = (rep) => tex(normalFrom(512, (u, v) => { const w = (f, a) => { const U = u * f, V = v * f; return noise(U, V, a) * (1 - u) * (1 - v) + noise(U - f, V, a) * u * (1 - v) + noise(U, V - f, a) * (1 - u) * v + noise(U - f, V - f, a) * u * v; }; return w(64, 1) * 0.6 + w(110, 5) * 0.5; }, 1.6), rep);
