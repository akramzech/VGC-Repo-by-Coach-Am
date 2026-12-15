# PLAN: [Tajuk video] (9:16) ikut benchmark

Contoh format PLAN.md dari video pertama gaya ini. Struktur, nombor dan peraturan adalah sebenar; ayat skrip, kad dan nama ditukar kepada contoh neutral. Semua masa raw dari Whisper (±0.3 s); masa final dikira dari offset di bawah.

## 1. Input yang ada

| Input | Fakta terukur |
|---|---|
| RAW talking-head | 1080x1920, 30 fps, 74.2 s, **satu take tanpa potongan**, BM, 11 ayat |
| Suara | -13.6 LUFS; **hanya saluran KIRI ada bunyi (kanan -76 dB)**; hampir tiada senyap (cuma 6 dip 0.15-0.2 s, jumlah 0.95 s) |
| Lagu (`MUSIC`, pelajar bekalkan) | 85.6 s, -15.6 LUFS, LRA 6.3 LU; intro perlahan (-27 dB RMS) 0-15 s, naik 16-35 s, penuh 36-60 s (-17 hingga -20), hit ~61-63 s dan ~77-80 s, fade 83-85.6 s; polariti OK (mid > side) |
| SFX (`SFX_DIR`, pelajar bekalkan) | Satu fail setiap peranan: low boom, riser panjang, cloth hit, bass drop pendek, low hit, bass 60 Hz, dark impact, big dark impact, stinger, slam |
| B-roll sumber (`BROLL_DIR`) | 2-4 video siap milik pelajar sendiri (contoh: aftermovie event, rakaman sesi), semua 1920x1080, ada overlay/kapsyen sendiri |
| Elemen end wall | `sphere.mp4` 1920x1080, 4.67 s, tiada audio: dinding 3D melengkung skrin kerja pelajar, berakhir pada kulit produk |
| Benchmark | `references/benchmark_dna.md` |

## 2. Keputusan struktur (dari benchmark)

Jumlah ~**84 s** (suara 74.3 s + hook 2.8 s + dua dip 1.3 s + end card ~5.5 s, bertindih sedikit). Muat lagu 85.6 s tanpa retime.

Offset masa: suara dianjak **+2.84 s** (J-cut: suara mula 0.5 s sebelum muka muncul di 3.34 s). Selepas dip 1: **+3.67**. Selepas dip 2: **+4.17**.
(Build akhir melambatkan hook ke 4.85 s; offset dikira semula dalam `build.py`.)

| Blok | Final | Isi | Benchmark |
|---|---|---|---|
| Hook visual | 0-3.34 | 3 kad kinetik atas B-roll gelap: KERJA / LAMBAT / MAKAN MASA (~1.0/1.1/1.3 s) | hook 5.3% |
| Muka + name key | 3.34-5.4 | Wide + name key "NAMA ANDA / NAMA BRAND" + sari kata mula | janji |
| Badan 1 (masalah) | 5.4-22.8 | Kad 1 (~9.5-12.5) + temuduga + B-roll | |
| **Dip 1** | 22.80-23.63 | **Hitam 0.83 s + senyap penuh** di raw 19.96 (antara ayat masalah terakhir dan ayat penyelesaian pertama), hit bass bila kembali | pivot masalah ke penyelesaian |
| Badan 2 (penyelesaian) | 23.63-64.2 | Kad "SISTEM BARU", kad "SEBELUM LUNCH", montaj B-roll, kad "IDEA / STORYTELLING / DIRECTION" | |
| **Dip 2** | 64.17-64.67 | Hitam 0.5 s, muka fade-in 0.5 s di raw 60.5 (ayat pertama tawaran) | benchmark 53.05 |
| Offer | 64.7-78.5 | Tawaran + sokongan, B-roll sesi kerja | |
| End card | ~78.3-83.9 | `sphere.mp4` ~3 s + logo pelajar + "TEKAN LINK" (LINK dalam aksen), tahan >= 2 s | end card 8.4% |

Nisbah sasaran (dari 84 s): temuduga ~55%, kad kinetik ~18%, B-roll ~12%, hook ~4%, end card ~7%, hitam ~2%.

## 3. Kad kinetik (cadangan teks, tunggu kelulusan)

Setiap kad 2-3 perkataan imperatif, pratonton ayat suara seterusnya, tahan 0.8-1.0 s selepas settle. Satu aksen setiap kad.

| # | Final | Teks | Ayat suara (raw, contoh) |
|---|---|---|---|
| H1-H3 | 0-3.34 | KERJA / LAMBAT / MAKAN MASA | (tiada VO, muzik + hit) |
| C1 | ~9.5-12.5 | BAHAN DAH ADA / TAPI TUNGGU -> BERJAM-JAM / KADANG BERHARI | 6.7 "Kerja ni lambat siap..." |
| C2 | 23.63-25.8 | BILA TEAM ADAPT / SISTEM **BARU** | 19.96 "Sebab itu sekarang ada cara baru..." |
| C3 | ~37.7-40.7 | SEBELUM LUNCH -> **KERJA SIAP** | 34-41 "mula sebelum lunch... lepas rehat dah siap" |
| C4 | ~52.3-54.7 | SATU SEMAKAN / **HASIL TERBAIK** | 48.6 "sistem semak dan pilih yang terbaik" |
| C5 | ~61-64 (tiga perkataan, satu-satu) | IDEA / STORYTELLING / **DIRECTION** | 58-60.5; selaras hit lagu 61-63 |
| End | ~78.3 | TAWARAN KHAS -> TEKAN **LINK** | 68-74 ayat tawaran |

Teks Whisper ada ralat (nama produk dan istilah BM sering salah dengar). **Skrip sari kata disahkan baris demi baris sebelum storyboard** (betulkan dalam `FIX` dalam build.py).

## 4. Visual (9:16, ukuran dalam % lebar frame)

- Palet: lime **#C3DE55**, ink **#1F2519**, cream **#F2F1E9**, satu aksen (kotak lime) setiap kad, latar end card ink. Footage muka **tak diwarnai, tiada overlay/vignette**.
- Tipografi: kata kunci condensed ultra-hitam (Anton) lebar blok ~80% frame, label kecil (Montserrat 700) di atas.
- Skala temuduga bertukar setiap potongan. Footage satu take, jadi: crop statik pada saiz berbeza, **mata kekal pada satu titik skrin**. Tiada snap punch-in dalam shot atau goyang (kamera tenang).
- Sari kata: 2 baris, tengah, **bawah dagu (y >= 1190)**, putih semi-bold dengan bayang keras, tiada kotak. Name key hanya shot pertama.
- Badge (dari benchmark): statik, ~27.5% x 9.2% lebar. Dalam 9:16 diletak **di bawah zon UI atas (y >= ~200 px)** dan jauh dari rel kanan. (Dibuang selepas review dalam build pertama.)
- Kad krim penuh frame itu terang: gerakan hanya di tengah, tiada gerakan periferi, tiada kelip (calm, low-stimulus).

## 5. B-roll (rancangan, katalog menyusul)

Slot yang perlu diisi (suara teruskan di bawah B-roll):
1. Hook: 3 shot gelap ~1 s (tangan di laptop, skrin, orang menunggu).
2. Bahagian penyelesaian (raw ~41.8-54.6): montaj 5-6 shot ~2 s (proses kerja, skrin, muka letih).
3. Bahagian tawaran (raw ~60.5-68): 3 shot sesi kerja/latihan dari video siap pelajar.
4. Satu interlude ~3.6 s dekat dip 1 (dalam benchmark: shot bergerak, sunyi).
Peraturan: pilih shot **bersih tanpa kapsyen/logo terbakar**, atau crop keluar; **jangan guna** petikan atau panel yang pelajar tanda tak boleh; jangan tutup logo klien.

## 6. Audio

1. **Suara**: salin saluran kiri ke kanan (dual-mono) supaya tak keluar sebelah telinga sahaja. Tiada EQ/denoise/kompres (suara tak diproses); hanya gain ke sasaran.
2. **Lagu**: mula dari 0 (hook), main sepanjang video; di bawah suara dalam jalur suara **7-10 dB** (ducking ikut envelope suara), naik penuh di hook, dip, dan end card. Hit lagu ~61-63 dan ~77-80 jatuh tepat pada C5 dan end card; boleh slip lagu ±1 s untuk kunci.
3. **SFX** (tiada whoosh berlebihan):
   - Hook: low boom (0.0), cloth hit (0.96), bass drop pendek (2.04).
   - Dip 1: riser pendek -> senyap -> big dark impact di 23.63.
   - Kad masuk: low hit, dark impact, bass 60 Hz (variasi).
   - Dip 2: stinger.
   - End card: riser panjang -> slam di logo.
4. Satu **senyap ~0.8 s** (dip 1: muzik + SFX senyap), satu lagi 0.5 s (dip 2).
5. Sasaran akhir: **-14 LUFS integrated, LRA ~2.5-3 LU, true peak -1 dBTP**. Fade lagu 82-84 s.

## 7. Aliran kerja

1. Habiskan katalog B-roll (sheets, tanda masa shot bersih).
2. Sahkan skrip BM baris demi baris -> `captions.json`.
3. Peta rentak lagu + senarai potongan (JSON).
4. **Storyboard v1** (satu still setiap beat: hook x3, name key, tiap kad, kedua-dua dip, sphere, logo/CTA), nombor, ada masa dan baris suara. Pelajar komen frame demi frame.
5. Lepas storyboard diluluskan: bina HyperFrames 9:16, render, audit setiap frame kad.
6. QC terhadap checklist `benchmark_dna.md` (pace 2.2 s, setiap jurang VO diisi, hit bass setiap masuk kad, -14 LUFS).
7. 16:9 / 1:1 hanya kalau diminta kemudian.

## 8. Risiko dan keputusan terbuka

- Suara hampir tiada senyap: jurang untuk diisi dicipta oleh dip dan kad atas suara berterusan, bukan senyap semula jadi.
- Teks hook, badge, name key dan CTA ialah cadangan; perlu diluluskan.
- Logo diambil dari brand kit pelajar (letak di `assets/logos/logo.png`).
- Skala 1.45x ke atas pada 1080p akan sedikit lembut; kalau nak lebih rapat, perlu upscale.
