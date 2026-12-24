// Enjin gerakan Morph Toon. Semua ialah fungsi masa (boleh seek): satu tween GSAP memacu draw(t).
// Muka ialah SATU set bentuk yang berubah perlahan (shape morph), pose ke pose, ditahan.
// Tiada tukar lukisan mengejut, tiada mulut ikut bunyi, tiada kepala bergegar: itu yang buat nampak "glitch".
// CFG (ditulis oleh bina.py): { dur, babak: [{n, a, e, spec}], cap: [{a}] }
const K = "#161A2A", HX = 730, HY = 866;
const qa = (el, sel) => Array.from(el.querySelectorAll(sel));
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const lerp = (a, b, p) => a + (b - a) * p;
const n2 = (v) => v.toFixed(2);
const WAVE = (t, hz, amp, ph = 0) => amp * Math.sin(2 * Math.PI * hz * t + ph);
const E = {
  s: (p) => -(Math.cos(Math.PI * p) - 1) / 2,
  out: (p) => 1 - Math.pow(1 - p, 3),
  back: (p) => 1 + 2.2 * Math.pow(p - 1, 3) + 1.2 * Math.pow(p - 1, 2), // lajak sikit, lepas tu duduk
  lin: (p) => p,
};
// kunci: [[masa, nilai, easing menuju kunci ini]]
function kf(t, keys) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [t1, v1, ez = "s"] = keys[i], [t0, v0] = keys[i - 1];
    if (t <= t1) return t1 > t0 ? lerp(v0, v1, E[ez]((t - t0) / (t1 - t0))) : v1;
  }
  return keys[keys.length - 1][1];
}

// ---------- ekspresi ----------
const BASE = { turn: -0.6, pitch: 8, ew: 17, et: 29, eb: 29, lx: -7, ly: 5, by: 0, arch: 16, slant: 0, mw: 40, smile: 14, top: 0, bot: 0, wave: 0, tongue: 0, bags: 0 };
const senyum = { ...BASE, turn: 0.2, pitch: 0, lx: 0, ly: 0, smile: 15 };
const POSE = {
  tengok: BASE, // pandang telefon
  wow: { ...BASE, turn: -0.45, pitch: -4, ew: 19, et: 33, eb: 33, lx: -8, ly: -6, by: 20, arch: 21, mw: 26, smile: 3, top: -9, bot: 34 },
  suka: { ...BASE, turn: 0.55, pitch: 0, lx: 2, ly: 0, by: 10, arch: 18, mw: 46, smile: 18, top: 5, bot: 44 },
  gelak: { ...BASE, turn: 0.55, pitch: -8, ew: 21, et: 22, eb: -20, lx: 0, ly: 0, by: 17, arch: 19, mw: 50, smile: 20, top: 6, bot: 68 },
  sampah: { ...BASE, turn: 0.12, pitch: 8, ew: 19, et: 5, eb: 17, lx: -3, ly: 2, by: -8, arch: 9, slant: 14, mw: 58, smile: -7, wave: 12, tongue: 1 },
  senyum,
  risau: { ...senyum, turn: 0, pitch: 4, et: 27, eb: 27, by: 6, arch: 10, slant: -13, mw: 34, smile: -15 },
  risauKiri: { ...senyum, turn: -0.55, pitch: -4, lx: -8, ly: -5, et: 32, eb: 32, by: 16, arch: 12, slant: -12, mw: 20, smile: -4, top: -7, bot: 22 },
  risauKanan: { ...senyum, turn: 0.6, pitch: -4, lx: 8, ly: -5, et: 32, eb: 32, by: 16, arch: 12, slant: -12, mw: 20, smile: -4, top: -7, bot: 22 },
  malu: { ...senyum, turn: -0.1, pitch: 16, ly: 9, et: 14, eb: 22, by: -2, arch: 8, slant: -14, mw: 36, smile: -13, wave: 3 },
  yakin: { ...senyum, by: 14, arch: 20, mw: 40, smile: 19 },
  lega: { ...senyum, pitch: -6, ew: 21, et: 22, eb: -20, by: 16, arch: 20, mw: 42, smile: 18, top: 4, bot: 30 },
  penat: { ...senyum, turn: -0.5, pitch: 6, lx: -6, ly: 5, et: 4, eb: 16, by: -6, arch: 6, slant: -5, mw: 34, smile: -5, wave: 4, bags: 1 },
  mengantuk: { ...senyum, turn: -0.45, pitch: 10, lx: -4, ly: 6, et: -4, eb: 13, by: -8, arch: 6, slant: -5, mw: 30, smile: -4, wave: 3, bags: 1 },
  kuap: { ...senyum, turn: -0.2, pitch: -10, et: -7, eb: 10, by: 8, arch: 12, slant: -8, mw: 27, smile: 0, top: -20, bot: 52, bags: 1 },
  cakapA: { ...senyum, turn: -0.15, ly: -2, by: 13, arch: 19, mw: 34, smile: 10, top: 0, bot: 22 },
  cakapB: { ...senyum, turn: -0.15, ly: -2, by: 17, arch: 20, mw: 38, smile: 12, top: -3, bot: 46 },
  terkejut: { ...senyum, turn: 0, pitch: -4, ew: 19, et: 34, eb: 34, by: 24, arch: 23, mw: 19, smile: -3, top: -15, bot: 32 },
  tanya: { ...senyum, turn: 0.35, by: 20, arch: 22, mw: 44, smile: 18, top: 4, bot: 40 },
  pandang: { ...senyum, turn: 0.35, by: 24, arch: 22, mw: 30, smile: 14, top: 0, bot: 0 },
};

// {mula, act: [[mula_berubah, siap, pose]], blink: [masa]}
function faceAt(m, t) {
  let o = { ...POSE[m.mula] };
  for (const [a, b, name] of m.act) {
    if (t <= a) break;
    if (!POSE[name]) throw new Error(`pose tidak dikenali: ${name}`);
    const p = E.s(clamp((t - a) / (b - a), 0, 1));
    for (const k in o) o[k] = lerp(o[k], POSE[name][k], p);
  }
  for (const at of m.blink) {
    const open = E.s(clamp(Math.abs(t - at) / 0.13, 0, 1));
    o.et = lerp(-7, o.et, open);
    o.eb = lerp(10, o.eb, open);
  }
  return o;
}

function face(o, uid) {
  const dx = o.turn * 46, ex1 = HX - 102 + dx, ex2 = HX - 20 + dx, ey = HY - 8 + o.pitch;
  let s = "";
  const glint = clamp((Math.min(o.et, o.eb) - 14) / 12, 0, 1);
  const eye = (x) => {
    const cx = x + o.lx, cy = ey + o.ly, w = o.ew;
    let d = `<path d="M${n2(cx - w)} ${n2(cy)} C${n2(cx - w)} ${n2(cy - o.et)} ${n2(cx + w)} ${n2(cy - o.et)} ${n2(cx + w)} ${n2(cy)} C${n2(cx + w)} ${n2(cy + o.eb)} ${n2(cx - w)} ${n2(cy + o.eb)} ${n2(cx - w)} ${n2(cy)}Z" fill="${K}" stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>`;
    if (glint > 0) d += `<ellipse cx="${n2(cx + 5)}" cy="${n2(cy - o.et * 0.28)}" rx="${n2(5 * glint)}" ry="${n2(6.5 * glint)}" fill="#fff"/>`;
    return d;
  };
  s += eye(ex1) + eye(ex2);
  const by = HY - 66 + o.pitch - o.by;
  const brow = (x, side) => `<path d="M${n2(x - 30)} ${n2(by + 6 + o.slant * side)} Q${n2(x)} ${n2(by + 6 - o.arch * 1.4)} ${n2(x + 30)} ${n2(by + 6 - o.slant * side)}" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`;
  s += brow(ex1, -1) + brow(ex2, 1);

  // mulut: dua lengkung antara hujung yang sama; rapat = garisan, renggang = ternganga, wave = herot
  const mx = HX - 56 + dx, my = HY + 76 + o.pitch, N = 24;
  const line = (bulge, extra = 0) => [...Array(N + 1)].map((_, i) => {
    const u = i / N, hump = 4 * u * (1 - u);
    const y = my - o.smile * (1 - hump) + bulge * Math.pow(Math.max(Math.sin(Math.PI * u), 0), 0.85) + o.wave * Math.sin(u * Math.PI * 3) + extra;
    return `${n2(mx - o.mw + 2 * o.mw * u)} ${n2(y)}`;
  });
  const top = line(o.top), bot = line(o.bot);
  const shape = `M${top.join(" L")} L${[...bot].reverse().join(" L")}Z`;
  const gap = Math.max(o.bot - o.top, 0);
  s += `<path d="${shape}" fill="#4A1620"/>`;
  if (gap > 0.5) {
    s += `<clipPath id="${uid}"><path d="${shape}"/></clipPath><g clip-path="url(#${uid})">`;
    s += `<path d="M${line(o.top, -10).join(" L")} L${line(o.top, Math.min(17, gap * 0.3)).reverse().join(" L")}Z" fill="#fff"/>`;
    s += `<ellipse cx="${n2(mx + 4)}" cy="${n2(my + o.bot * 0.86)}" rx="${n2(o.mw * 0.6)}" ry="${n2(gap * 0.22)}" fill="#D4655F"/></g>`;
  }
  s += `<path d="${shape}" fill="none" stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>`;
  if (o.tongue > 0.03) {
    const len = 40 * o.tongue, w = 17 * clamp(o.tongue * 1.8, 0, 1), ty = my + 6 - 8 * o.tongue, tx = mx + 14 * o.tongue;
    s += `<path d="M${n2(tx - w)} ${n2(ty)} C${n2(tx - w - 2)} ${n2(ty + len * 1.3)} ${n2(tx + w + 10)} ${n2(ty + len * 1.3)} ${n2(tx + w + 3)} ${n2(ty - 4)}" fill="#E2706E" stroke="${K}" stroke-width="5" stroke-linejoin="round"/>`;
    s += `<path d="M${n2(tx + 4)} ${n2(ty + 8)}v${n2(len * 0.62)}" stroke="#B94B49" stroke-width="4" stroke-linecap="round" opacity="${n2(o.tongue)}"/>`;
  }
  if (o.bags > 0.05) s += [628, 710].map((x) => `<path d="M${n2(x - 16 + dx)} ${n2(HY - 8 + o.pitch + 34)}q16 8 32 0" fill="none" stroke="#A3A8B6" stroke-width="5" stroke-linecap="round" opacity="${n2(o.bags)}"/>`).join("");
  return s;
}

// ---------- babak "meja": watak penuh + kad yang meletup keluar dari telefon ----------
// [masa lahir, x sasaran, y sasaran, saiz, sudut]
const CARDS = [
  [0.30, 232, 690, 1.02, -18], [0.36, 424, 556, 0.90, 8], [0.44, 548, 622, 0.76, -20], [0.52, 186, 510, 0.66, 18],
  [0.66, 322, 424, 0.55, -10], [0.95, 108, 726, 0.78, -30], [1.12, 596, 500, 0.62, 12], [1.30, 300, 588, 0.86, 16],
  [1.55, 130, 380, 0.52, -22], [1.80, 420, 700, 0.74, -8], [2.10, 232, 470, 0.90, 26], [2.45, 96, 590, 0.60, 30],
];
function card(t, i, kad) {
  const [b, tx, ty, size, rot] = CARDS[i];
  const age = t - b;
  if (age < 0) return "";
  const p = clamp(age / 0.85, 0, 1), q = E.out(p), after = Math.max(age - 0.6, 0), jatuh = Math.min(after, 1.5);
  const x0 = 392, y0 = 970, cx = lerp(x0, tx, 0.35) + (i % 2 ? 50 : -50), cy = Math.min(y0, ty) - 130;
  const x = (1 - q) * (1 - q) * x0 + 2 * (1 - q) * q * cx + q * q * tx + 12 * Math.sin(after * 2 + i) * clamp(after, 0, 1);
  const y = (1 - q) * (1 - q) * y0 + 2 * (1 - q) * q * cy + q * q * ty + 34 * jatuh * jatuh + 16 * jatuh;
  const spin = Math.cos(age * (2.1 + 0.3 * (i % 3)) + i * 1.3);
  const flip = Math.sqrt(spin * spin * 0.84 + 0.16);
  const [main, dark, light] = kad.warna;
  const bend = 14 * Math.sin(age * 3.4 + i * 2);
  const s = size * lerp(0.15, 1, E.back(clamp(age / 0.5, 0, 1)));
  const r = rot + (1 - q) * (i % 2 ? 90 : -90) + 9 * Math.sin(after * 1.8 + i);
  let d;
  if (kad.wang) {
    d = `<path d="M-92 -54 Q-30 ${n2(-54 - bend)} 30 -54 T92 -54 L92 54 Q30 ${n2(54 - bend)} -30 54 T-92 54Z" fill="${main}" stroke="${dark}" stroke-width="6" stroke-linejoin="round"/>`;
    d += `<path d="M-76 -40 Q-30 ${n2(-40 - bend)} 30 -40 T76 -40 L76 40 Q30 ${n2(40 - bend)} -30 40 T-76 40Z" fill="none" stroke="${light}" stroke-width="4"/>`;
  } else {
    d = `<path d="M-68 -50 Q0 ${n2(-50 - bend)} 68 -50 Q92 -50 92 -26 L92 26 Q92 50 68 50 Q0 ${n2(50 - bend)} -68 50 Q-92 50 -92 26 L-92 -26 Q-92 -50 -68 -50Z" fill="${main}" stroke="${dark}" stroke-width="6" stroke-linejoin="round"/>`;
  }
  return `<g transform="translate(${n2(x)} ${n2(y)}) rotate(${n2(r)}) scale(${n2(s * flip)} ${n2(s)})"${i % 2 ? ' style="filter:brightness(.92)"' : ""}>${d}${kad.isi}</g>`;
}
const star = (x, y, r, c) => `<path d="M${x} ${y - r} Q${x} ${y} ${x + r} ${y} Q${x} ${y} ${x} ${y + r} Q${x} ${y} ${x - r} ${y} Q${x} ${y} ${x} ${y - r}Z" fill="${c}"/>`;

function meja(sc, el, t) {
  const sp = sc.spec, $ = (c) => el.querySelector(c), dur = sc.e - sc.a;
  const lt = (t - sc.a) / sp.skala;
  const tiltAt = (u) => kf(u, [[0, -6], [0.30, -8], [0.70, 2, "back"], [1.26, 3], [1.70, 7, "back"], [1.98, 6], [2.38, -7, "back"], [3, -5]]);
  const headYAt = (u) => kf(u, [[0, 4], [0.30, 12], [0.68, -12, "back"], [1.15, -2], [1.70, -10, "back"], [1.98, -6], [2.38, 8, "back"], [3, 4]]);
  const headXAt = (u) => kf(u, [[0, -12], [0.30, -14], [0.80, 4], [1.98, 4], [2.38, 16], [3, 14]]);
  const breath = Math.sin((t * Math.PI * 2) / 2.4);
  const lean = kf(lt, [[0, 0], [0.30, -1.8], [0.66, 1.8, "back"], [1.15, 0.6], [1.70, 2.2], [1.98, 1.6], [2.40, 3.4, "back"], [3, 3]]);
  const sq = 1 + 0.008 * breath + kf(lt, [[0, 0], [0.30, -0.022], [0.62, 0.025], [1.0, 0]]);
  const PIV = [780, 1400], rad = (lean * Math.PI) / 180;
  const T = (x, y) => {
    const dy = (y - PIV[1]) * sq, ox = x - PIV[0];
    return [PIV[0] + ox * Math.cos(rad) - dy * Math.sin(rad), PIV[1] + ox * Math.sin(rad) + dy * Math.cos(rad)];
  };
  $(".h-torso").setAttribute("transform", `translate(${PIV[0]} ${PIV[1]}) rotate(${lean}) scale(1 ${sq}) translate(${-PIV[0]} ${-PIV[1]})`);
  const [nx, ny] = T(730, 1030);
  $(".h-head").setAttribute("transform", `translate(${nx - 730 + headXAt(lt)} ${ny - 1030 + headYAt(lt)}) rotate(${tiltAt(lt)} 730 1020)`);
  const lag = clamp(-(tiltAt(lt) - tiltAt(lt - 0.14)) * 0.8 + (headYAt(lt) - headYAt(lt - 0.14)) * 0.35, -8, 8);
  $(".h-tuft").setAttribute("transform", `rotate(${lag} 735 700)`);
  const o = sp.muka ? faceAt(sp.muka, t) : faceAt({ mula: "tengok", blink: [0.18, 1.08], act: sp.lakon }, lt);
  $(".muka").innerHTML = face(o, `mclip${sc.n}`);

  // telefon + tangan yang memegangnya
  const ph = {
    x: kf(lt, [[0, 420], [0.30, 424], [0.68, 408, "back"], [1.20, 406], [1.70, 396], [1.98, 398], [2.42, 358, "back"], [3, 364]]),
    y: kf(lt, [[0, 1170], [0.30, 1184], [0.68, 1112, "back"], [1.20, 1118], [1.70, 1080, "back"], [1.98, 1086], [2.42, 1122], [3, 1114]]) + 4 * Math.sin(t * 2.4),
    r: kf(lt, [[0, 5], [0.30, 9], [0.68, -7, "back"], [1.20, -3], [1.70, -6], [1.98, -4], [2.42, -20, "back"], [3, -17]]),
  };
  $(".h-phone").setAttribute("transform", `translate(${ph.x - 420} ${ph.y - 1124}) rotate(${ph.r} 420 1124)`);
  const [sx, sy] = T(668, 1112);
  const ex = (sx + ph.x) / 2 - 4, ey = Math.max(sy, ph.y) + kf(lt, [[0, 80], [0.68, 108], [1.70, 120], [2.42, 66], [3, 74]]);
  $(".h-armL").setAttribute("d", `M${sx} ${sy} C${sx - 34} ${sy + 52} ${ex + 52} ${ey} ${ex} ${ey} C${ex - 40} ${ey} ${ph.x + 22} ${ph.y + 46} ${ph.x} ${ph.y}`);
  const [rsx, rsy] = T(880, 1112);
  $(".h-armR").setAttribute("d", `M${rsx} ${rsy} C${rsx + 46} ${rsy + 60} 954 1222 938 1262 C922 1298 880 1340 804 1340`);

  let back = "", front = "";
  CARDS.forEach((c, i) => { if (c[3] < 0.66) back += card(lt, i, sp.kad); else front += card(lt, i, sp.kad); });
  $(".kadBelakang").innerHTML = back;
  $(".kadDepan").innerHTML = front;
  let fx = "";
  const main = sp.kad.warna[0], burst = clamp((lt - 0.3) / 0.45, 0, 1);
  if (burst > 0 && burst < 1) {
    for (let i = 0; i < 7; i++) {
      const a = ((-165 + i * 25) * Math.PI) / 180, r0 = 100 + 150 * E.out(burst), r1 = r0 + 64 * (1 - burst);
      fx += `<path d="M${n2(ph.x - 74 + r0 * Math.cos(a))} ${n2(ph.y - 122 + r0 * Math.sin(a))} L${n2(ph.x - 74 + r1 * Math.cos(a))} ${n2(ph.y - 122 + r1 * Math.sin(a))}" stroke="${i % 2 ? main : K}" stroke-width="9" stroke-linecap="round"/>`;
    }
  }
  [[300, 590, 22, 0.6], [112, 620, 16, 1.2], [190, 830, 20, 1.8], [520, 380, 18, 2.2]].forEach(([x, y, r, s0]) => {
    const p = lt - s0;
    if (p > 0 && p < 0.9) fx += star(x, y - p * 30, r * Math.sin((p / 0.9) * Math.PI), main);
  });
  $(".h-fx").innerHTML = fx;
  let steam = "";
  [[588, 1312, 100, 0], [626, 1314, 60, 1.7]].forEach(([x, y, h, phase]) => {
    const w = 14 * Math.sin(t * 2.6 + phase);
    steam += `M${x} ${y} C${x - 18 + w} ${y - h * 0.3} ${x + 18 + w} ${y - h * 0.6} ${x + w * 0.6} ${y - h}`;
  });
  $(".h-wap").setAttribute("d", steam);
}

// ---------- tangan: ubah dua titik terakhir lengkung lengan, sarung ikut sama ----------
function hands(el) {
  const arms = qa(el, ".lengan path").map((p) => ({ p, d: p.getAttribute("d") }));
  const gloves = qa(el, ".gerak");
  return (i, dx, dy) => {
    if (!arms[i]) return;
    const nums = arms[i].d.match(/-?\d+(\.\d+)?/g), from = nums.length - 4;
    let k = -1;
    arms[i].p.setAttribute("d", arms[i].d.replace(/-?\d+(\.\d+)?/g, (v) => { k++; return k >= from ? +v + ((k - from) % 2 ? dy : dx) : v; }));
    if (gloves[i]) gloves[i].setAttribute("transform", `translate(${dx} ${dy})`);
  };
}
const MOVE = {
  seret: (t, h) => h(0, WAVE(t, 0.7, 14), WAVE(t, 1.4, 7)),
  taip2: (t, h) => { h(0, 0, WAVE(t, 1.6, 9)); h(1, 0, WAVE(t, 1.6, 9, Math.PI)); }, // sarung kanan dicerminkan: naik turun sahaja
  taip_penat: (t, h) => h(0, WAVE(t, 1.1, 9), WAVE(t, 2.2, 3)),
  cakap: (t, h, c) => h(1, WAVE(t - c.t, 0.9, 10), WAVE(t - c.t, 0.9, -26, 0.6)),
  bahu: (t, h, c) => {
    const a = c.t[0], s = Math.max(c.t[1], a + 1.5);
    const y = kf(t, [[a, 46], [a + 0.6, 0, "back"], [a + 1.35, 6], [s, -34, "back"], [s + 0.5, -30], [s + 0.9, -6]]);
    h(0, -y * 0.25, y);
    h(1, y * 0.25, y);
  },
  tunjuk: (t, h, c) => {
    const a = c.t[0], b = Math.max(c.t[1], a + 1.0);
    const j = kf(t, [[a, 0], [a + 0.35, -26, "back"], [a + 0.8, -10], [b, -10], [b + 0.3, -28, "back"], [b + 0.95, -12]]);
    h(1, j * 0.3, j);
  },
  hantar: (t, h, c) => {
    const diam = clamp((c.t - 0.2 - t) * 4, 0, 1);
    h(0, WAVE(t, 1.5, 9) * diam, WAVE(t, 3, 6) * diam + kf(t, [[c.t - 0.25, 0], [c.t, 14], [c.t + 0.25, 0]]));
  },
};

function watak(sc, el, t) {
  const sp = sc.spec, breath = Math.sin((2 * Math.PI * t) / 2.6);
  qa(el, ".badan").forEach((g) => g.setAttribute("transform", `translate(780 1400) scale(1 ${1 + 0.008 * breath}) translate(-780 -1400)`));
  if (sp.muka) {
    const tilt = kf(t, sp.tilt), dy = kf(t, sp.dy) - 3 * breath;
    const lag = clamp(-(tilt - kf(t - 0.14, sp.tilt)) * 0.8 + (dy - kf(t - 0.14, sp.dy)) * 0.3, -8, 8);
    qa(el, ".kepala").forEach((g) => g.setAttribute("transform", `translate(0 ${dy}) rotate(${tilt} 730 1020)`));
    qa(el, ".jambul").forEach((g) => g.setAttribute("transform", `rotate(${lag} 735 700)`));
    let extra = "";
    if (sp.peluh !== undefined) { // peluh muncul, meluncur perlahan
      const p = clamp((t - sp.peluh) / 0.3, 0, 1), y = 800 + 46 * E.s(clamp((t - sp.peluh - 0.25) / 1.6, 0, 1));
      if (p > 0) extra = `<path transform="translate(842 ${y}) scale(${E.back(p)})" d="M0 0 q26 36 0 52 q-28 -14 0 -52Z" fill="#BFE0F5" stroke="${K}" stroke-width="4"/>`;
    }
    const o = faceAt(sp.muka, t);
    qa(el, ".muka").forEach((g) => (g.innerHTML = face(o, `mclip${sc.n}`) + extra));
  } else { // dilihat dari belakang: angguk dan condong perlahan
    qa(el, ".kepala").forEach((g) => g.setAttribute("transform", `translate(${WAVE(t, 0.23, 7)} ${-3 * breath + WAVE(t, 0.55, 4)}) rotate(${WAVE(t, 0.31, 2.4)} 780 1050)`));
  }
}

// ---------- animasi prop: <g data-anim="..." data-t="..." data-o="x y"> ----------
const JITTER = [[0, 0], [34, -12], [-22, 8], [-22, 8], [46, 0], [0, 0], [-40, 16], [12, -18], [12, -18], [0, 0], [28, 10], [-16, -6]];
const ANIMS = qa(document, "[data-anim]").map((el) => {
  const d = el.dataset, [ox, oy] = d.o.split(" ").map(Number);
  return { el, d, jenis: d.anim, t0: +d.t, ox, oy };
});
const about = (a, sx, sy = sx, tx = 0, ty = 0) => `translate(${n2(a.ox + tx)} ${n2(a.oy + ty)}) scale(${n2(sx)} ${n2(sy)}) translate(${-a.ox} ${-a.oy})`;
function prop(a, t) {
  const { el, d } = a, u = t - a.t0;
  const set = (v) => el.setAttribute("transform", v);
  if (a.jenis === "pop") set(about(a, u <= 0 ? 0 : E.back(clamp(u / 0.34, 0, 1))));
  else if (a.jenis === "jatuh") {
    const p = clamp(u / 0.34, 0, 1);
    set(about(a, u <= 0 ? 0 : lerp(0.3, 1, E.back(p)), undefined, 0, -90 * (1 - E.out(p))));
  } else if (a.jenis === "lukis") {
    const p = E.out(clamp(u / +d.d, 0, 1));
    qa(el, "path").forEach((x) => { x.style.strokeDasharray = 1; x.style.strokeDashoffset = 1 - p; x.style.opacity = u > 0 ? 1 : 0; });
  } else if (a.jenis === "kelip") {
    const p = u / 0.34, tri = 1 - Math.abs(((p % 2) + 2) % 2 - 1);
    el.style.opacity = u <= 0 ? 0.1 : p < 6 ? 0.1 + 0.9 * tri : 1;
  } else if (a.jenis === "apung") set(`translate(0 ${n2(+d.amp * (0.5 - 0.5 * Math.cos(Math.PI * Math.max(u, 0) / 0.5)))})`);
  else if (a.jenis === "putar") set(`rotate(${n2(Math.max(u, 0) * +d.laju)} ${a.ox} ${a.oy})`);
  else if (a.jenis === "sapu") {
    let p = Math.max(u, 0) / +d.d % 2;
    if (p > 1) p = 2 - p;
    set(`translate(${n2(lerp(+d.dari, +d.ke, p))} 0)`);
  } else if (a.jenis === "masuk") {
    const p = clamp(u / +d.d, 0, 1), q = E.out(p), [dx, dy] = d.dari.split(" ").map(Number);
    set(`translate(${n2((1 - q) * dx)} ${n2((1 - q) * dy)})`);
    el.style.opacity = clamp(p * 4, 0, 1);
  } else if (a.jenis === "turun") {
    const p = clamp(u / 0.32, 0, 1);
    set(`translate(0 ${n2(-260 * (1 - E.out(p)))})`);
    el.style.opacity = p;
  } else if (a.jenis === "sedut") {
    const p = clamp(u / 0.55, 0, 1), q = p * p, [dx, dy] = d.ke.split(" ").map(Number);
    set(about(a, lerp(1, 0.12, q), undefined, dx * q, dy * q));
    el.style.opacity = 1 - q;
  } else if (a.jenis === "lebar") el.querySelector("rect").setAttribute("width", n2(lerp(+d.dari, +d.ke, E.s(clamp(u / +d.d, 0, 1)))));
  else if (a.jenis === "taip") el.style.clipPath = `inset(0% ${n2(100 - (Math.floor(clamp(u / +d.d, 0, 1) * 16) / 16) * 100)}% 0% 0%)`;
  else if (a.jenis === "tekan") set(about(a, 1 + (u > 0 && u < 0.24 ? 0.5 * Math.sin((Math.PI * u) / 0.24) : 0)));
  else if (a.jenis === "tumbuh") set(about(a, 1, u <= 0 ? 0 : E.back(clamp(u / 0.45, 0, 1))));
  else if (a.jenis === "goyang") {
    const k = clamp(Math.floor(u / 0.1), 0, 25), f = +d.fasa, [dx, dy] = JITTER[(k + f * 3) % JITTER.length];
    set(u < 0 ? "" : `translate(${f % 2 ? -dx : dx} ${n2(dy * (f % 3) * 0.6)})`);
  }
}

const HANDS = {};
CFG.babak.forEach((sc) => {
  const el = document.getElementById(`sc${sc.n}`);
  if (sc.spec.tangan) HANDS[sc.n] = hands(el);
});
const CAPS = qa(document, ".cap").map((el) => ({ span: el.querySelector("span"), a: +el.dataset.start }));

function draw(t) {
  CFG.babak.forEach((sc, i) => {
    if (t < sc.a - 0.05 || t > sc.e + 0.05) return;
    const el = document.getElementById(`sc${sc.n}`), sp = sc.spec;
    if (sp.jenis === "meja") meja(sc, el, t);
    else watak(sc, el, t);
    if (sp.tangan) MOVE[sp.tangan.jenis](t, HANDS[sc.n], sp.tangan);
    // kamera: satu gerakan dekat yang lembut, dan hentakan kecil pada potongan
    const cam = el.querySelector(".cam");
    if (cam && sp.cam) {
      const z = lerp(sp.cam.z[0], sp.cam.z[1], E.s(clamp((t - sc.a) / (sc.e - sc.a), 0, 1))), [ox, oy] = sp.cam.o;
      cam.setAttribute("transform", `translate(${ox} ${oy}) scale(${z}) translate(${-ox} ${-oy})`);
    }
    if (i > 0 && sp.jenis !== "telefon") {
      const svg = el.querySelector("svg");
      svg.style.transformOrigin = "50% 78%";
      svg.style.transform = `scale(${1 + 0.05 * (1 - E.out(clamp((t - sc.a) / 0.28, 0, 1)))})`;
    }
  });
  ANIMS.forEach((a) => prop(a, t));
  CAPS.forEach(({ span, a }) => {
    const p = clamp((t - a) / 0.14, 0, 1);
    span.style.opacity = p;
    span.style.transform = `scale(${0.9 + 0.1 * E.back(p)})`;
  });
}

const tl = gsap.timeline({ paused: true });
const jam = { v: 0, get t() { return this.v; }, set t(x) { this.v = x; draw(x); } };
draw(0);
tl.fromTo(jam, { t: 0 }, { t: CFG.dur, duration: CFG.dur, ease: "none", immediateRender: false }, 0);
window.__timelines["main"] = tl;
