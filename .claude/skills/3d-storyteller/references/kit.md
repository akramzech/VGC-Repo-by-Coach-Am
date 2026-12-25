# Kit: watak, benda, langit, cahaya

Lihat `katalog.jpg` dulu, kemudian `katalog.js` untuk kod tepat setiap gambar.

Isi: [Babak](#babak) · [Kamera](#kamera) · [Watak](#watak) · [Langit dan cahaya](#langit-dan-cahaya) · [Alam dan benda](#alam-dan-benda) · [Benda moden](#benda-moden) · [Bina benda baru](#bina-benda-baru)

## Babak

```js
import * as K from "./kit/props.js";
import { cam, deckless, tokoh, folk, merong, hero, hall, statue, marble, column } from "./kit/asas.js";
export const BABAK = { 1: { bina(s) { /* letak benda */ return cam([x,y,z], [x,y,z], fov, fokus, f); }, gerak(s, c, D) { … } } };
```

Unit meter, +y atas, +z ke arah kamera, watak dewasa setinggi 1.8. Benda utama di sekitar `[0,0,0]`. Setiap benda didaftar di `s.userData.reg.<nama>[i]` ikut turutan dibuat (`ship`, `sea`, `house`, `palm`, `garuda`, `motes`, `rect`, `ground`, `folk`, `hero`…), dan juga dipulangkan oleh fungsinya. Benda sendiri yang perlu digerakkan: simpan di `s.userData.nama`.

## Kamera

`cam(kedudukan, sasaran, fov, jarakFokus, fStop)`. `fov` ialah sudut MENEGAK. Bingkai 9:16 sempit, jadi kira dulu:

> tinggi nampak = 2 × jarak × tan(fov/2); lebar nampak = tinggi × 0.56

Contoh: fov 28, jarak 7 → 3.5 m tinggi, 1.96 m lebar: muat seorang. Tiga orang sebaris perlu jarak ~11.

| Syot | Tetapan |
| --- | --- |
| Luas | fov 30–34, jarak 12–20, f 1–3 |
| Seorang penuh | fov 25–28, jarak 6–7, f 4–5 |
| Separuh badan | fov 24, jarak 3.5–4, sasaran y 1.35 |
| Dekat muka | fov 20–24, jarak 1.9–2.4, sasaran y 1.55, f 2.8 |

Letak muka pada sepertiga atas: sasaran lebih rendah daripada muka. Ruang y 1250–1550 px milik sari kata. f kecil mengaburkan latar; `jarakFokus` mesti jarak sebenar ke muka.

## Watak

`tokoh(s, bentuk, warna, [x,y,z], ry, [kepala x,y,z], { k, kepala })`

| bentuk | Pilihan |
| --- | --- |
| `hair` | `long`, `short`, `none` (botak atau bawah penutup kepala) |
| `beard` | true/false |
| `pose` | `[lengan x negatif, lengan x positif]`: `relax hip show work carry` |
| `wear` | `sampin` (asal true), `cape keris band` (asal false untuk tokoh), `wrap` tengkolok, `shawl` tudung, `plain` tanpa butang dan jalur emas |
| `skin`, `hairC` | warna heks |
| `mouth` | 0 tutup, 0.5 senyum kecil, 1 senyum buka |
| `dens` | ketebalan rambut, asal 0.6; 1 untuk watak utama dekat kamera |

`warna`: `{ shirt, pants, cape }`; warna `shawl` ialah `cape`.
Pakaian moden: `wear: { plain: true, sampin: false }`. Perempuan bertudung: `hair: "none", beard: false, wear: { shawl: true }`. Budak: `{ k: 0.66, kepala: 1.25 }`. Orang tua: `hairC: "#6a6a6a"`.

Satu watak ambil 5–10 s untuk dibina. Orang ramai: `folk(s, 0..3, [x,y,z], ry, k, warnaBaju)` guna semula empat rupa. `merong(s, bentuk, p, ry, kepala)` ialah wira berjubah asal; jangan jadikan dia tokoh cerita lain, buat `tokoh` baru.

Kaki rata: `s.userData.tanam = [a, b]` selepas `K.ground`.

Had jujur: tiada duduk, berlari, atau bibir bercakap. Berjalan jauh paling baik ditunjuk separuh badan. Untuk aksi itu, cerita dengan benda, bayang, atau syot dekat tangan.

## Langit dan cahaya

`deckless(s, "golden"|"day"|"warm"|"storm"|"dusk"|"hall", { ubahsuai })`. Matahari `golden` dan `dusk` di BELAKANG gunung, jadi subjek gelap tanpa `rect` di depan. `day` dan `warm` dari depan kiri.
`hero(s, langit, ombak, buih)` = langit + laut + gunung sekali gus.
`hall(s)` dewan gelap bertiang. `studio(s)` meja kayu malam (permukaan y = `DESK`).

`K.rect(s, warna, kuat, lebar, tinggi, [dari], [ke])` cahaya lembut. Resipi: hangat dari depan sebelah (`#fff0dc`, 5–10 pada jarak 4 m), sejuk rim dari belakang sebelah lagi (`#8fb0ff`, 10–25). Kuat naik ikut kuasa dua jarak: 15 m perlukan 40–60. Dalam `hall`, patung atau orang tanpa `rect` jadi bayang hitam.

## Alam dan benda

| Fungsi | Nota |
| --- | --- |
| `K.sea(s, { y, amp, near, foam, col, crest })` | amp 0.25 tenang, 1.6 ribut |
| `K.ground(s, { w, d, z, c1, c2, f })` | `f(x,z)` tinggi tanah |
| `K.grass(s, { n, box: [x0,x1,z0,z1], h, skip, f })` | 30–40 ribu helai cukup; hanya depan kamera |
| `K.jerai(s, [x,y,z], { W, H, Dp, haze, hazeC })` | gunung; letak z -95 |
| `K.palm(s, x, z, tinggi)`, `K.bush(s, x, y, z, saiz, benih)` | |
| `K.house(s, x, z, k, ry)` | rumah kayu bertiang, bumbung Melayu |
| `K.ship(s, [x,y,z], k, { sail, torn, mast, lamps })` | panjang ~5.3 × k |
| `K.jetty(s, [x,y,z], { L, w, ry })`, `K.barrel`, `K.crate(s, [x,y,z], k, ry)` | |
| `K.furnace(s, [x,y,z], k)` | relau berapi |
| `K.garuda(s, [x,y,z], k)` | burung gergasi, bentang sayap ~8 × k |
| `K.book(s)` | buku terbuka atas meja studio |
| `statue(s, [x,y,z], k)`, `column(r, h)` + `marble(warna)` | patung bermula ~1 × k dari titik letaknya |
| `K.motes(s, n, [x0,x1,y0,y1,z0,z1], r, warna)` | habuk emas, kunang-kunang |
| `K.woodM(terang, gelap)`, `K.gold()`, `K.P({...})` | bahan |

Nama BM turut ada: `gunung burung langit laut tanah rumput pokokKelapa semak kapal rumah jeti tong peti relau habuk bukuTerbuka`.

## Benda moden

`import { gambar, text, licin, laptop, phone, studio, closedBook, papanTanda, candle, cvT, imgT } from "./kit/gajet.js"`

- `const FOTO = await gambar("foto.png")` di atas `babak.js`; fail dari `gambar/`.
- `laptop(s, p, k, ry, { skrin: "code"|"install"|"video"|tekstur, kod: [["> ","teks"]], tajuk, video: gambar })`
- `phone(s, p, k, [rx,ry,rz], gambar)`, `closedBook(s, p, k, r, { tajuk, logo, warna })`
- `text(s, "TEKS", saiz, licin(warna), p)`, `papanTanda(s, p, { logo | teks })`, `candle(s, x, z, h)`

Tulisan pada benda 3D pendek sahaja (1–3 perkataan). Jangan ulang sari kata.

## Bina benda baru

Buat dalam `babak.js` projek. Bentuk licin dan bercantum, bukan kotak dan bola tersusun.

```js
import { mesh, smin, smax, cap, ell, len, surf, strands, noise, rng, mix, ss } from "./kit/sdf.js";
// ukir: fungsi jarak (negatif = dalam), kotak had, saiz langkah
const ikan = mesh((x, y, z) => { let d = ell(x, y, z, 0.32, 0.12, 0.07); return smin(d, cap(x, y, z, [-0.28, 0, 0], [-0.44, 0.1, 0], 0.03, 0.015), 0.06); }, [-0.55, -0.2, -0.15], [0.4, 0.25, 0.15], 0.008);
K.put(s, ikan, K.P({ color: "#8fa6ad", roughness: 0.3, clearcoat: 0.6 }), [0, 1, 0]);
```

- `smin(a, b, k)` cantum lembut, `smax(a, -b, k)` tolak, `ell` elipsoid, `cap(x,y,z, A, B, r1, r2)` batang.
- `mesh(..., { color: (x,y,z) => [r,g,b] })` warna ikut kedudukan (guna `vertexColors: true`; `K.C("#hex")` beri [r,g,b]).
- `surf((u, v) => [x,y,z], nu, nv)` permukaan: pasu, kain, bot. `K.tubeG(titik, r)` tali, dahan. `K.rbG(w,h,d,bulat)` kotak bucu lembut.
- Langkah kecil = halus tapi lambat: kotak had / langkah bawah ~200 setiap paksi.
- `strands` rambut, jerami. Benda banyak: `K.merge([{ g, m }])` supaya jadi satu mesh.
