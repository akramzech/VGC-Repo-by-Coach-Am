# DNA Report: benchmark ad (premium multi-camera interview-style holiday ad)

Benchmark: sebuah iklan cuti perayaan premium gaya temuduga multi-kamera (seorang pakar bercakap ke kamera, potongan antara dua kamera, kad kinetik lime, tawaran diskaun keahlian). Fail video tidak disertakan dalam repo ini. Dianalisis Dis 2026, 3 pass.
Semua nombor di bawah diukur dari fail (frame, piksel, isyarat audio). Yang tak boleh disahkan ditanda **[tak pasti]**. Teks asal iklan tidak disalin: kad dan ayat diterangkan mengikut fungsi.

---

## 0. Spec teknikal

| Item | Nilai |
|---|---|
| Saiz / nisbah | **720 x 720, 1:1** (feed square) |
| FPS / durasi | 23.976 fps, **63.52 s** (1523 frame) |
| Codec | H.264 High, BT.709 tv, 297 kbps video, HE-AAC 72 kbps stereo 44.1 kHz |
| Loudness | **-14.2 LUFS integrated**, LRA 2.5 LU, true peak 0.0 dBFS (dilimit keras) |
| Stereo | Hampir mono: side ~10 dB bawah mid, tiada masalah polariti |

Nota: footage pelajar biasanya 1080x1920 (9:16), benchmark ni 1:1. Semua ukuran layout ditulis dalam **% lebar frame** supaya boleh dipindah ke 9:16.

---

## 1. Struktur (formula)

```
HOOK 0-3.3s  ->  JANJI 3.3-7.6s  ->  OFFER CARD 7.6-13.4s  ->  BADAN 13.4-55.97s  ->  ID + BRAND 53-58s  ->  END CARD 58.2-63.5s
```

| Blok | Masa | % runtime | Isi |
|---|---|---|---|
| Hook (visual sahaja, tiada VO) | 0.00-3.34 | 5.3% | 3 kad kinetik di atas B-roll: satu kenyataan menentang dipecah jadi 3 bahagian |
| Janji | 3.34-7.55 | 6.6% | Pakar menyatakan apa yang akan diajar dan kenapa ia penting + name key |
| Offer card | 7.55-13.39 | 9.2% | Kad lime 3 mesej: topik kursus -> kredibiliti pakar -> diskaun keahlian |
| Badan | 13.39-55.97 | 67% | Selang-seli temuduga + 3 kad kinetik + B-roll jalan + 2 dip hitam |
| End card | 58.18-63.52 | 8.4% | Dinding video 3D pink -> logo atas charcoal -> CTA daftar |

Pecahan masa keseluruhan: **temuduga 63.6% / kad kinetik 20.7% / hook 5.3% / end card 8.4% / hitam 2.1%**.

Arka mesej: *kenyataan menentang (hook)* -> *janji* -> *offer awal* -> *masalah* (usaha biasa tak cukup) -> *penyelesaian* (bergerak dulu, bertindak yakin) -> *tukar identiti* (tingkah laku dulu, sikap kemudian) -> *arahan akhir* (satu ayat pendek) -> *nama + jenama* -> *CTA*.

**Offer terdedah 3 kali**: badge diskaun sepanjang video (0 hingga 58.18 s), offer card di 7.55 s (12% masuk), dan end card CTA.

---

## 2. Timeline frame-accurate (30 segmen, 29 transisi)

| # | Masa | Dur | Jenis | Kandungan | Grafik / nota |
|---|---|---|---|---|---|
| 1 | 0.00-0.96 | 0.96 | B-roll close (tangan pegang telefon di telinga) | | Kad hook 1, teks sudah bergerak masuk dari kiri **pada frame 0** |
| 2 | 0.96-2.04 | 1.08 | B-roll (kasut + roda kereta) | | Kad hook 2, masuk dari kanan, terpotong tepi masa mula |
| 3 | 2.04-3.34 | 1.30 | B-roll (belakang lelaki berjalan) | | Kad hook 3: label kecil lebar, kata kunci besar pop lalu mengecil ~0.4 s |
| 4 | 3.34-5.42 | 2.08 | Temuduga WIDE (duduk, torso) | Janji, separuh pertama | Name key (hanya segmen ni) |
| 5 | 5.42-7.55 | 2.13 | Temuduga CLOSE (jump-cut scale, take sama) | Janji, separuh kedua | |
| 6 | 7.55-13.39 | 5.84 | **Kad kinetik lime #1** | | 3 mesej: topik (7.55) -> kredibiliti, satu perkataan merah (9.34) -> diskaun (11.01) -> + baris keahlian (~11.9). Fine print bawah. |
| 7 | 13.39-14.72 | 1.33 | Temuduga CLOSE | Ayat pendek | |
| 8 | 14.72-16.89 | 2.17 | **Kad kinetik #2** hitam+lime | | Imperatif 3 perkataan, tangga lime |
| 9 | 16.89-21.60 | 4.71 | Temuduga MEDIUM (punch halus ~17.9) | Ayat masalah (bahagian 1) | |
| 10 | 21.60-22.73 | 1.13 | Temuduga ANGLE 3/4 | Ayat masalah, penutup tegas | |
| 11 | 22.73-23.57 | 0.84 | B-roll (kaki di pejabat, blur) | | **Senyap hampir total 22.5-23.4** |
| 12 | 23.57-25.11 | 1.54 | B-roll (lelaki berjalan pergi, gelap) | Ayat sebab (VO atas B-roll) | Subtitle mula 23.88 |
| 13 | 25.11-26.36 | 1.25 | B-roll WIDE (lobi) | (ayat sama sambung) | |
| 14 | 26.36-28.82 | 2.46 | Temuduga MEDIUM-CLOSE | Akibat | |
| 15 | 28.82-31.74 | 2.92 | **Kad kinetik #3 lime** | | Imperatif 3 perkataan, kata ketiga ganti kata kedua dengan hirisan |
| 16 | 31.74-32.41 | 0.67 | Temuduga WIDE | Senarai 3 bahagian (1) | VO mula 30.44 (di bawah kad) |
| 17 | 32.41-33.87 | 1.46 | CLOSE | Senarai (2) | |
| 18 | 33.87-35.62 | 1.75 | ANGLE 3/4 | Senarai (3) | |
| 19 | 35.62-38.58 | 2.96 | MEDIUM | Prinsip utama | |
| 20 | 38.58-40.79 | 2.21 | **Kad kinetik #4 lime** | | Imperatif 3 perkataan + blok hitam naik |
| 21 | 40.79-42.46 | 1.67 | WIDE | Prinsip tingkah laku | |
| 22 | 42.46-44.84 | 2.38 | ANGLE 3/4 close | Syarat | |
| 23 | 44.84-47.09 | 2.25 | MEDIUM | Arahan | |
| 24 | 47.09-47.92 | 0.83 | **HITAM** | | Dip hitam, hit bass sebelum (46.5-47.0) |
| 25 | 47.92-51.55 | 3.63 | MEDIUM | Dua ayat selari | |
| 26 | 51.55-53.05 | 1.50 | CLOSE | Arahan akhir 2 perkataan | |
| 27 | 53.05-55.97 | 2.92 | **HITAM 0.5 s** lalu fade-in ~0.5 s | Pakar sebut nama sendiri | Hit bass tepat di 53.05 |
| 28 | 55.97-58.18 | 2.21 | CLOSE | Pakar sebut nama jenama | |
| 29 | 58.18-~60.9 | ~2.7 | Dinding video 3D pink | | Dua baris tawaran (bilangan pelajaran -> akses penuh) |
| 30 | ~60.9-63.52 | ~2.6 | Charcoal #1E1E1E | | Logo build, CTA 2 perkataan (kata kedua pink), tahan ~2 s |

### Statistik pace
- **Purata panjang shot (badan 3.34-58.18): 2.19 s, median 2.13 s.** Seluruh video: 4.7 potongan setiap 10 s.
- Hook: 3 shot **0.96 / 1.08 / 1.30 s** (paling laju dalam video).
- Shot temuduga paling pendek 0.67 s, paling panjang 4.71 s (dengan punch dalaman).
- Tiada shot temuduga lebih 3.7 s tanpa perubahan skala/sudut.

### Peraturan temuduga (ASL 2 s)
Skala bertukar setiap potongan, dalam urutan **WIDE -> CLOSE -> ANGLE 3/4 -> MEDIUM**, tak pernah dua potongan berturut dengan skala sama. Dua kamera: depan dan 3/4. Background bokeh hangat (kayu/krim), jaket gelap, grade hangat, tiada overlay warna atas muka.

---

## 3. Peraturan paling penting: ISI SETIAP JURANG VO

Jurang antara perkataan VO yang melebihi 0.45 s dikira. Ada **7 jurang >= 1 s dan SEMUANYA diisi** oleh grafik, B-roll atau hitam:

| Jurang VO | Panjang | Diisi dengan |
|---|---|---|
| 0 -> 2.92 (sebelum VO) | 2.9 s | 3 kad hook |
| 7.76 -> 10.34 | 2.58 s | Offer card (7.55) |
| 14.88 -> 16.60 | 1.72 s | Kad #2 |
| 22.84 -> 23.88 | 1.04 s | B-roll kaki + **senyap** |
| 28.72 -> 30.44 | 1.72 s | Kad #3 |
| 38.64 -> 40.56 | 1.92 s | Kad #4 |
| 46.80 -> 48.24 | 1.44 s | Dip hitam 0.83 s |
| 53.16 -> 54.16 | 1.00 s | Dip hitam 0.5 s + fade-in |

Dan **VO ayat seterusnya mula 0-3 s sebelum kad habis** (J-cut): offer card habis 13.39 tapi VO mula 10.34; kad #3 habis 31.74 tapi VO mula 30.44; kad #4 habis 40.79, VO mula 40.56. Kad tak pernah menyekat VO, dan temuduga tak pernah diam lebih 1 s tanpa grafik.

**Setiap kad kinetik = tajuk imperatif 2-3 perkataan yang pratonton ayat VO seterusnya**: kad #2 pratonton ayat masalah, kad #3 pratonton senarai 3 bahagian, kad #4 pratonton prinsip tingkah laku.

VO adalah **kompilasi** petikan dari kuliah panjang (ayat dipotong, 124 patah perkataan dalam 55.5 s, ~134 wpm, tiada kata pengisi).

---

## 4. Sistem visual

### Warna (diukur dari piksel)
| Peranan | Nilai |
|---|---|
| Lime utama (latar kad + teks atas footage gelap) | **#E5EA77** (bg #E4EA77, teks #E6EA76) |
| Teks atas lime | Hitam #000 |
| Aksen merah (1 perkataan dalam offer card) | **#CC3E26** (vermilion) |
| Pink jenama (logo, baris tawaran, kata kedua CTA) | **#EC4464** |
| Latar end card | **#1E1E1E** |
| Latar kad #2 | #000000 |
| Dinding video | grade pink/magenta gelap ke arah #EC4464 |

Hanya **satu aksen berwarna setiap kad**. Lime tak berkongsi skrin dengan pink. Pink hanya pada end card dan badge.

Nota: gaya Dramatic MC **tidak** guna palet benchmark; ia guna lime #C3DE55, ink #1F2519, cream #F2F1E9 (lihat SKILL.md). Yang diambil ialah peraturan: satu aksen setiap kad.

### Badge diskaun
- Kotak segi empat dengan bucu sangat kecil, **kanan atas**: x 489-687 / y 42-108 pada 720 px.
- **Lebar 27.5% frame, tinggi 9.2%, jarak kanan 4.6%, jarak atas 5.8%.**
- Isi: pink jenama **~50% legap** (atas hitam jadi maroon #76232F, atas lime jadi salmon #EA966E, atas muka jadi #C8636C). Teks putih tebal (diskaun) + "terms" sangat kecil di bawah.
- Kekal **statik, tak bergerak** dari frame 0 hingga 58.18. **Hilang sepenuhnya** semasa dip hitam (47.1-47.9, 53.05-53.55) dan end card.
- Dalam build pertama Dramatic MC, badge dibuang selepas review (lihat pipeline.md, log keputusan).

### Tipografi
| Peranan | Rupa | Ukuran |
|---|---|---|
| Kata kunci besar | Sans **ultra-condensed hitam, huruf besar**, kerning rapat | Lebar blok ~**80% frame** (69-648 px), tinggi huruf ~120 px |
| Label kecil | Sans **lebar/extended**, berat sederhana, huruf besar | Ukuran ~1/5 kata kunci, di atas kata kunci |
| Subtitle | Sans neo-grotesk putih semi-bold, tengah, **2 baris**, bayang halus, tiada kotak | Lebar blok ~37% frame (maks ~28 aksara/baris) |
| Name key | Kotak lime + nama condensed hitam; di bawah nama institusi putih kecil | Lebar ~51% frame |
| Fine print | Hitam kecil lebar (syarat bil) | ~43% lebar, di bawah (y 94%) |
| End card | Condensed putih (baris 1), pink (baris 2), serif jenama, CTA putih + kata kedua pink | |

Font tepat **[tak pasti]**. Padanan terdekat (font bebas): kata kunci **Anton / Archivo (paksi lebar 62, berat 900)**, label **Archivo (lebar 125, berat 500)**, subtitle **Inter / Neue Montreal berat 600**.

### Kedudukan
- Kata kunci di hook: **tengah tepat** (y 43-56% frame).
- Kad lime: blok teks **tengah menegak**, label kecil atas, kata kunci bawah; fine print di bawah sekali.
- Subtitle: **y 72-82%** frame. Bila name key muncul (y 86-92%), subtitle naik sedikit, tak bertindih.
- Margin selamat: tiada elemen penting lebih rapat 4.6% dari tepi.

---

## 5. Bahasa gerakan

| Kad | Gerakan masuk | Gerakan keluar | Tempoh |
|---|---|---|---|
| Hook 1 | Slide dari kiri, sudah bergerak di frame 0 | Potong hard bersama shot | 0.25 s |
| Hook 2 | Slide dari kanan, terpotong tepi | Potong hard | 0.25 s |
| Hook 3 (label + kata kunci) | Label kecil fade-slide, kata kunci pop **besar lalu mengecil** | Potong hard | 0.4 s |
| Offer card mesej 1 (topik) | Setiap perkataan **slide naik dalam topeng** (dipotong separuh), **0.15-0.2 s antara perkataan**, kata kunci beralih sambil label mengecil | **Blur menegak + slide naik** ~0.12 s (9.30-9.38) | Mesej tahan 0.8-1.0 s selepas settle |
| Offer card mesej 2 (kredibiliti) | Baris demi baris slide naik, satu perkataan bertukar **merah** | Swap pantas ke offer | ~1.6 s |
| Offer card mesej 3 (diskaun) | Slide naik berbaris, fine print fade-in | Potong ke temuduga | ~2.4 s tahan |
| Kad #2 | Tangga lime **bersiri 5 langkah, menyapu kiri ke kanan** atas hitam (~0.5 s); dua perkataan pertama hitam di atas lime, perkataan ketiga lime di atas hitam (**teks songsang warna ikut latar**) | Potong hard | 2.17 s |
| Kad #3 | Kata kedua **zoom dari kecil** (~0.4 s) dengan motion blur; kata ketiga ganti kata kedua dengan **hirisan menegak** (~0.3 s) | Potong hard | 2.92 s |
| Kad #4 | Label + kata kunci slide naik; **blok hitam naik dari bawah** ke bawah teks (~0.6 s, ease-out), seperti podium | Potong hard | 2.21 s |
| End wall | Dinding 3D melengkung, kamera tolak ke depan; teks fade-in **kabur satu perkataan satu** (~0.15 s) | **Blur + zoom keluar** ke charcoal | ~2.7 s |
| Logo | Logo dibina bahagian demi bahagian, wordmark serif fade, CTA kata pertama kemudian kata kedua (gradien putih ke pink) | Tahan statik ~2 s | ~2.6 s |

Prinsip: **semua gerakan 0.1-0.6 s, ease-out, tiada tahan senyap**. Kata kunci yang hampir sama bertukar dengan hirisan dalam bingkai sama, bukan potong baru.

Footage hook digelapkan (hitam ditekan) supaya lime kekal sebagai satu-satunya warna terang.

---

## 6. DNA audio (dikira dari isyarat; tak didengar secara terus)

- **Satu bed muzik berterusan** dengan sub-bass (20-100 Hz) yang kuat sepanjang masa; muzik upbeat, tempo tak dikunci **[tak pasti]**.
- **Hit bass di setiap peralihan besar** (paras bass naik ke -15/-17 dB dari ~-27):
  - 0.0 (permulaan), **7.5** (offer card), **14.5-15.5** (kad #2), 21.5, **23.5** (selepas senyap), 38.5-40 (kad #4), **46.5-47.0** (sebelum dip hitam), **53.0** (muncul dari hitam), **58.0-62.0** (end card, bass berterusan).
  - Hit jatuh dalam ±0.1 s daripada masuk kad (7.55, 14.72, 53.05, 58.18).
- **Satu detik senyap hampir total 22.5-23.4** (-38 hingga -49 dB) tepat selepas ayat masalah yang tegas, sepadan B-roll kaki pada 22.73. Bass naik semula di 23.5 bersama potongan B-roll.
- **Muzik di bawah suara**: dalam jalur suara (500-3k Hz) suara ~-20 dB vs muzik sahaja ~-27 hingga -30 dB, jadi muzik ~7-10 dB di bawah suara. Tapi bass sentiasa kuat, jadi LUFS keseluruhan segmen muzik-sahaja (-16) hanya ~2 LU bawah segmen dengan suara (-14).
- Hujung: muzik tahan kuat (-12.5 LUFS) di end card, fade keluar 62.5-63.5.
- **SFX berasingan (whoosh/pop)**: spektrogram **tak menunjukkan whoosh yang jelas**. Hit bass itu mungkin muzik atau SFX kick/impact; tak dapat dipastikan. Jangan anggap ada whoosh.
- Suara pakar: bersih, tiada pemprosesan kelihatan; limiter keseluruhan menekan LRA ke 2.5 LU.

---

## 7. Benchmark checklist untuk edit pelajar

**Struktur & pace**
- [ ] Hook visual sahaja <= 3.4 s, **3 kad kinetik masing-masing ~1.0-1.3 s**, teks bergerak di **frame 0** (Dramatic MC melambatkan hook ke 4.85 s supaya setiap perkataan boleh dibaca)
- [ ] Ayat pertama VO bermula **0.4-0.8 s sebelum** potongan ke muka pakar (J-cut)
- [ ] ASL badan ~**2.2 s**; 4.5-5 potongan setiap 10 s; tiada shot pakar > 3.7 s tanpa tukar skala/sudut
- [ ] Skala temuduga bertukar setiap potongan (wide, close, 3/4, medium), tak pernah dua sama berturut
- [ ] Nisbah masa: ~64% pakar, ~21% kad kinetik, ~5% hook, ~8% end card, ~2% hitam
- [ ] **Setiap jurang VO >= 1 s diisi** (kad, B-roll atau hitam); tiada pakar diam
- [ ] Kad kinetik = 2-3 perkataan imperatif yang **pratonton ayat seterusnya**; VO seterusnya mula 0-3 s sebelum kad habis
- [ ] Offer terdedah 3 kali: badge berterusan, offer card awal (~12% masuk), end card CTA

**Visual**
- [ ] Satu warna terang sahaja + gelap; **satu aksen** setiap kad
- [ ] Teks kata kunci ~80% lebar frame, condensed hitam; label kecil lebar di atas
- [ ] Badge kanan atas 27.5% x 9.2%, jarak 4.6%/5.8%, ~50% legap, **statik**, hilang di dip hitam dan end card (pilihan; dibuang dalam build pertama)
- [ ] Subtitle 2 baris, tengah, tiada kotak; name key hanya shot pakar pertama
- [ ] Teks masuk 0.1-0.6 s: slide naik bertopeng, blur/hirisan, 0.15-0.2 s antara perkataan; **setiap mesej tahan 0.8-1.0 s selepas settle**
- [ ] Teks songsang warna ikut latar
- [ ] Footage hook digelapkan; tiada overlay warna atas muka pakar; grade temuduga konsisten
- [ ] End card: dinding 3D -> charcoal -> logo -> CTA tahan >= 2 s

**Audio**
- [ ] Satu bed muzik berterusan dengan hit bass pada **setiap** masuk kad dan dip hitam (±0.1 s)
- [ ] **Satu detik senyap ~0.9 s** pada satu momen dramatik, bass kembali bersama potongan
- [ ] Suara ~7-10 dB atas muzik dalam jalur suara; hasil akhir **-14 LUFS**, LRA ~2.5 LU, TP 0 dBFS
- [ ] Dua dip hitam ~0.8 s dan ~0.5 s dengan hit sebelum/semasa

---

## 8. Log recheck 3x

**Pass 1 (struktur):** 8 contact sheet 0.5 s, 32 cut dari ffmpeg scene (ambang 0.15), transkrip Whisper word-level, jurang VO.
**Pass 2 (ukuran):** 6 sheet 12 fps tiap kad kinetik, ukuran piksel penuh (warna, bounding box badge/teks/subtitle), pembinaan masa animasi.
**Pass 3 (silang-semak kaedah lain):** pengesan beza-frame (`tblend`) bebas, band audio (bass/mid/hi) bebas, sampel piksel badge pada 12 masa.

Pembetulan antara pass:
1. Pass 1 anggar potongan hook ke pakar ~3.5 s; **tepat 3.34 s** (dua pengesan sama).
2. 14.72-15.02 disangka dip hitam. **Bukan**, itu dasar hitam kad #2 dengan teks. Dip hitam sebenar cuma **47.09-47.92 dan 53.05-53.55**.
3. Badge disangka ada di end card. Sampel piksel: **hilang dari 58.4 dan di kedua-dua dip hitam**.
4. Whisper salah dengar satu perkataan yang betul dalam subtitle atas skrin: **percaya subtitle, bukan Whisper**.
5. Whisper letak VO mula 2.92 s; jalur suara naik di ~2.5 s. Beza ±0.3 s ialah drift Whisper; kesimpulan J-cut 0.4-0.8 s masih betul.
6. Perubahan 17.93 s muncul pada ambang 0.15 tapi **bukan** pada pengesan beza-frame, jadi ia punch-in halus bukan potongan. Swap dalam kad 1 (9.30-9.38, 11.01) disahkan kedua-dua pengesan.

Dua pengesan memberi **senarai potongan keras yang sama (28 transisi)**. Transisi ke-29 ialah swap lembut dinding -> logo (~60.9 s) yang tak dikesan sebagai potongan, dibaca dari sheet 12 fps. Fade-in 53.55 bukan potongan.

**Tak pasti / had:** nama font tepat; tajuk lagu; opacity badge tepat (anggaran dari 3 latar); tempo muzik; SFX berasingan (tak didengar, hanya dibaca dari isyarat).

---

## 9. Cara ulang analisis untuk benchmark lain

- Contact sheet 0.5 s dan 12 fps tiap kad, `ffmpeg` scene detect + `tblend` diff (dua pengesan), Whisper word-level, spektrogram + band audio bass/mid/hi.
- Simpan fail kerja dalam folder benchmark sendiri (bukan dalam repo).
