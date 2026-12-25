# Gerakan

`gerak(s, c, D)` jalan sekali selepas `bina`; ia pulangkan fungsi `(t) => ({...})` yang dipanggil setiap frame. `t` = saat dalam babak, `c` = kamera dari `bina`, `D` = panjang babak. Sediakan rig, layar dan laut di luar fungsi `t`; ubah kedudukan di dalamnya.

Semuanya mesti fungsi `t` semata-mata. Jangan kumpul nilai (`x += 0.1`) dan jangan guna `Math.random`, sebab frame dirender berasingan, oleh dua proses, dan boleh disambung semula.

Nilai yang boleh dipulangkan: `p` (kedudukan kamera), `t` (sasaran), `fov`, `foc` (jarak fokus), `f` (f-stop; kecil = latar kabur), `roll`, `lights: true` (kalau cahaya berubah), `em: true` (kalau benda bercahaya bergerak). Yang tak dipulangkan ikut `bina`.

```js
import { eo, eio, back, seg, S, L, add, near, orbit, dist, palms, sails, wings, flap, pops, flash, lit, land, drift, base, calm, soft, liveSea, float, rig, blink } from "./kit/gerak.js";
import { mix, ss, clamp } from "./kit/sdf.js";
```

## Alat

| Fungsi | Guna |
| --- | --- |
| `seg(t, a, b)` | 0→1 antara saat a dan b |
| `eo`, `eio`, `back` | keluar laju, licin dua hujung, terlajak sedikit lalu balik |
| `near(c, k)` | kamera pada k × jarak asal ke sasaran (0.95 = hampir sikit) |
| `orbit(c, sudut, k, y)` | kamera mengelilingi sasaran |
| `dist(p, benda)` | jarak, untuk `foc` |
| `rig(s, watak)` | beri tulang; lepas itu `watak.userData.pose({...})`. `rig(s, w, true)` ringan, untuk watak latar |
| `calm(t, {...})` | nafas + ayunan halus, campur dengan pose sendiri |
| `blink(t, 0.6, 2.3)` | kelip pada saat itu |
| `palms(s)`, `sails(s, angin)` | daun dan layar |
| `liveSea(s, laut, laju)`, `float(benda, laut.userData.sea, t, {k, a, h})` | ombak, dan benda yang terapung mengikutnya. `k` mesti sama dengan laju laut |
| `wings(s, burung)` + `flap(burung, fasa, kuat, asas)` | kepak |
| `pops(benda, t, a, d)` | muncul dari tanah pada saat a |
| `land(t, a)` | getaran kecil selepas mendarat |
| `flash(t, [..])` + `lit(cahaya, k)` | kilat; cahaya dari `s.userData.reg.rect[i]`; pulangkan `lights: true` |
| `drift(s)` | habuk terapung; panggil `(t)` |
| `soft(s, mesh, (asal, p, t) => …)` | ubah bentuk mesh sendiri: api, kain, rumput |
| `base(benda)` | simpan kedudukan asal `{p, r, k}` |

`pose`: `lean` (tunduk), `twist` (pusing badan), `sway`, `breath`, `cape`, `arm: [kanan skrin… ]`, `fore`, `head`, `look`, `blink`.
`arm` dan `fore` ialah `[lengan x negatif, lengan x positif]`, setiap satu putaran `[x, y, z]` radian dari bahu dan siku. Mula kecil (0.05–0.3) dari pose asal; untuk gaya yang jauh berbeza, tukar `pose` watak dalam `bina`.

## Resipi

**Orang bercakap** (nafas, tangan ikut rentak, kepala beralih pada kata kunci)
```js
const h = rig(s, s.userData.a);
return (t) => { const g = 0.5 + 0.5 * S(t * 2.2);
  h.userData.pose(calm(t, { twist: 0.05 * S(t), arm: [[0, 0, 0.02], [0, 0, 0.12 * g]], fore: [[0, 0, 0], [0, 0.16 * g, 0.1 * g]], head: [0.03 * S(t * 2.3), mix(-0.12, 0.14, eio(seg(t, 0.4, 1.1))), 0.02], blink: blink(t, 0.7, 2.4) }));
  const e = eio(seg(t, -0.5, D + 0.5)); return { p: add(near(c, mix(1.05, 0.95, e)), [mix(0.25, -0.15, e), 0, 0]) }; };
```

**Kapal di laut**: `liveSea(s, m, 1.2); sails(s); … float(kapal, m.userData.sea, t, { k: 1.2 })`. Kapal yang bergerak: tambah pada `position.x` SELEPAS `float`, dengan nilai `asal + laju * t`.

**Burung besar**: `const ph = t * 5; flap(g, ph, 0.35, 0.12); g.position.y = y0 - 0.2 * S(ph + 0.4);` Badan naik bila sayap turun; tanpa itu ia nampak digantung.

**Benda muncul ikut sebutan**: `pops(rumah, t, 0.4, 0.6)` pada masa perkataan itu disebut, ditolak masa mula babak.

**Kamera**: untuk babak 2–5 s, satu gerakan sahaja, `eio(seg(t, -0.5, D + 0.5))`. Mula sebelum 0 dan tamat selepas D supaya kamera sudah bergerak ketika potongan, tidak berhenti-mula. Laju selamat: 3–12% jarak, atau 0.05–0.25 radian.

**Aksi kuat** (ribut, langgar): `shake(t, 0.05)` pada `p`, `roll` ±0.02, dan kilat.

## Semak gerakan

`uji` → lihat enam gambar sebaris: subjek kekal dalam bingkai? tangan tembus badan? gambar 1 dan 6 berbeza dengan jelas? Babak yang hampir tak berubah akan ditanda "beku" oleh `siap`.
