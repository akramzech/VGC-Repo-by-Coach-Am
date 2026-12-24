# Nota pelaksanaan — HyperFrames

Untuk edisi ini, gunakan HyperFrames sebagai framework komposisi, animasi 2D/3D dan render video. Rujukan Remotion atau rakaman browser dalam dokumen asal di bawah ialah konteks projek terdahulu, bukan pilihan framework untuk edisi ini. Kekalkan prinsip marketing, editing, audio dan integriti footage; adaptasikan pelaksanaan kepada HyperFrames. FFmpeg kekal sebagai alat bantu media. Jika HyperFrames tidak tersedia, laporkan blocker sebelum menukar framework.

Bina animasi mengikut style terpilih: typography, shape/mask dan komposisi 2D; atau geometri, material, pencahayaan dan kamera Three.js melalui adapter HyperFrames untuk 3D sebenar. Jangan anggap semua style mesti 3D. Perancangan tidak membenarkan render awal; B-roll statik kekal PNG/aset statik.

## Kelulusan storyboard sebelum render video

Kemas kini aliran kerja · 4 November 2026. Formula marketing HKA, HIKA, SEEIUWTOA, gaya bahasa santai dan prinsip editing asal dikekalkan.

**Aliran wajib: semak bahan → plan → student approve plan → bina komposisi dan gambar storyboard → student approve storyboard → render preview video → semak dan baiki → export akhir.**

- Terpakai untuk video daripada footage sendiri, talking head, banyak shot, voice-over dan motion. Tugasan analisis sahaja, skrip sahaja atau B-roll statik kekal mengikut skop asal; jangan paksa menghasilkan video.
- Selepas plan diluluskan, bina komposisi setakat yang diperlukan untuk menghasilkan **gambar sebenar storyboard**. Tunjukkan contact sheet dan gambar PNG/JPG yang boleh dibuka, bernombor mengikut scene/beat. Sertakan masa atau julat masa, teks skrin, ayat dialog/VO berkaitan dan nota ringkas gerakan yang dirancang. Masa anggaran mesti dilabel; jangan reka timecode footage.
- “Frame storyboard” ialah gambar wakil bagi setiap scene/beat, bukan semua frame pada kadar fps video. Liputi keseluruhan aliran video; tambah gambar untuk perubahan layout penting. Video panjang boleh dibahagi kepada beberapa helaian dengan nombor yang bersambung.
- Gunakan aset sebenar serta layout, warna, font dan saiz projek yang dirancang. Jadual teks, penerangan visual atau prompt imej sahaja **bukan** gambar storyboard. Jangan render MP4 dahulu untuk mengekstrak storyboard daripadanya; ambil still terus daripada komposisi pada masa yang dipilih. Jika tools tidak boleh menghasilkan gambar, jelaskan had dan sediakan handoff; jangan dakwa storyboard sudah ditunjukkan atau diluluskan.
- **BERHENTI selepas menunjukkan storyboard.** Minta student semak frame dan balas **“ok storyboard”** atau kelulusan jelas yang setara untuk versi yang dipaparkan. “Ok” pada peringkat plan hanya membenarkan bina komposisi dan storyboard, bukan render video. Jangan anggap diam, fail dimuat naik atau permintaan asal “buat video” sebagai kelulusan storyboard.
- Jika student minta perubahan, ubah frame/bahagian yang berkaitan, kekalkan bahagian lain, kemudian tunjuk storyboard versi baharu dan tunggu kelulusan semula. Rekod versi dan frame yang diluluskan. Jangan render video sementara masih ada pembetulan storyboard yang belum disahkan.
- Selepas storyboard diluluskan, render preview video daripada komposisi yang sama. Gambar statik tidak membuktikan motion, pacing, lip-sync atau audio sudah betul; semak perkara tersebut pada preview video. Jika pembetulan selepas itu mengubah visual yang diluluskan, tunjuk frame terjejas dan dapatkan pengesahan semula sebelum render versi video baharu. Pembaikan teknikal yang mengekalkan visual diluluskan boleh diteruskan dalam skop pembetulan yang diminta.
- Peraturan ini mengatasi urutan lama yang terus daripada build kepada render video dalam contoh teknikal di bawah. Render still PNG/JPG untuk storyboard dibenarkan sebelum kelulusan; render video, termasuk preview MP4, animatic video dan export akhir, menunggu kelulusan storyboard.
- Dalam ChatGPT / Claude Chat, hasilkan gambar jika tools tersedia. Jika pelaksanaan berpindah ke Codex / Claude Code, pindahkan brief, aset, storyboard terkini dan rekod kelulusan; jangan anggap sejarah chat lain tersedia. Jika komposisi pelaksanaan berbeza daripada storyboard yang diluluskan, tunjuk frame baharu dahulu. Skill `storyboard-frames` boleh digunakan apabila benar-benar tersedia; ketiadaan skill itu tidak menggugurkan langkah storyboard.

---

# VGC Master Knowledge

Versi 2027 · 24 Disember 2026 (asas: versi gabungan 1.0 · 2 Oktober 2026)

> **Apa yang baharu dalam versi 2027:** Bahagian 0 *VGC Editing Rules 2027* ditambah di hadapan (cut & trim, retake,
> composition, audio, Copy DNA dengan semakan komponen). Bahagian 1 §5A *Storytelling (REN Story)* ditambah untuk
> video bukan jualan. Bahagian lama yang bercanggah sudah dikemas kini dan ditanda
> **[2027]**. Setup teknikal diselaraskan dengan Core Setup (14 komponen) dan Advanced Setup (18 komponen).

Satu fail rujukan untuk ChatGPT, Claude Chat, Claude Code dan Codex. Empat bahan sumber digabungkan sepenuhnya, bukan diringkaskan. Formula, contoh, sistem editing, checklist dan template input dikekalkan. Penyesuaian hanya pada nota platform, rujukan fail dalaman dan kebergantungan kit lama.

## Cara guna

- Masukkan fail ini sekali dalam setiap project yang digunakan. Project baru atau platform lain memerlukan fail yang sama; fail tidak berpindah sendiri dan ini bukan latihan kekal model.
- Simpan Project Instruction daripada VGC Prompt Vault secara berasingan. Knowledge ialah rujukan; instruction menentukan cara bekerja; prompt menentukan tugasan.
- ChatGPT / Claude Chat boleh membantu plan, skrip dan brief mengikut tools yang tersedia. Claude Code / Codex boleh plan serta build, edit dan render apabila akses workspace dan tools disahkan.
- Skill optional, bukan syarat setup. Contoh kit, template, warna, font, saiz, angka dan style dalam sumber bukan fail/aset yang automatik tersedia. Ikut brief serta visual direction pilihan; baca bahagian berkaitan sebelum bertindak.
- Gunakan formula marketing tepat seperti sumber. Jangan cipta langkah rasmi TCS, testimoni, harga, offer atau dakwaan hasil. Semak hak aset dan lesen semasa sebelum digunakan.
- **Baca Bahagian 0 dahulu.** Jika arahan lama bercanggah dengan Bahagian 0, Bahagian 0 yang diikut melainkan student memberi arahan lain.
- Label [DIPERIKSA] merujuk projek sumber sahaja. Jangan claim project student, audio atau render sudah lulus tanpa bukti sebenar. Penggabungan fail tidak menjamin hasil sama untuk setiap model.

## Kandungan

0. [VGC Editing Rules 2027](#editing-rules-2027)
1. [Video & Marketing](#video-marketing)
2. [Editing System](#editing-system)
3. [Quality Checklist](#quality-checklist)
4. [Template Input Student](#student-input-template)

---

<a id="editing-rules-2027"></a>

# Bahagian 0: VGC Editing Rules 2027 (shortcut wajib)

Kemas kini · 24 Disember 2026. Bahagian ini ialah ringkasan peraturan editing yang sudah terbukti dalam projek VGC
sepanjang 2026. **Baca bahagian ini dahulu sebelum mengedit apa-apa video.** Jika ada arahan lama dalam Bahagian 1–4
yang bercanggah, **Bahagian 0 yang diikut**, melainkan student memberi arahan lain secara jelas.

Tujuan: hasil edit pertama terus nampak kemas dan profesional, tanpa student perlu membetulkan perkara asas.

## 0.1 Aliran kerja ringkas

```
Semak bahan → Cut list (senyap, ulangan, retake) → student approve cut → Plan → approve plan
→ Storyboard V1 → Refine (analogi, B-roll) → Storyboard V2 → "ok storyboard"
→ Render V1 → Refine → V2 / V3 → Export akhir
```

- Langkah **cut list** ialah langkah baharu. Ia berlaku sebelum plan visual, kerana masa setiap ayat berubah selepas
  dipotong.
- Peraturan kelulusan storyboard (di atas) masih terpakai sepenuhnya: **tiada render video sebelum "ok storyboard"**.
- Untuk projek dalam environment cloud/GitHub, nyatakan di awal di mana fail akan disimpan dan di mana render akan
  berjalan. GitHub menyimpan projek; ia tidak merender video.

## 0.2 Cut & trim: buang senyap, ambil take terakhir

Matlamat: video terasa laju dan padat, tetapi tiada perkataan yang terpotong dan maksud tidak berubah.

**A. Cari sempadan perkataan dengan betul**
- Guna transkrip peringkat perkataan (contoh Faster Whisper) untuk **teks** sahaja.
- Ambil titik potong daripada **envelope tenaga audio** (tetingkap 10–20 ms), bukan daripada timestamp Whisper.
  Timestamp Whisper kerap tersasar 0.2–0.3 s dan boleh meninggalkan hujung perkataan (contoh bunyi "-o" daripada
  "video") atau awal perkataan seterusnya.
- Potong di dalam lembah senyap (lebih kurang < −50 dB sebelum perkataan pertama), dengan fade 25–80 ms.
  **Jangan sekali-kali potong di tengah perkataan.**

**B. Senyap dan jeda**

| Jenis | Sasaran |
|---|---|
| Jeda antara ayat (iklan / reel) | ~0.2 s |
| Jeda kecil dalam ayat | ~0.14 s |
| Jeda antara ayat (tutorial / long-form) | ~0.3–0.4 s |
| Senyap sebenar yang dipotong | di bawah lebih kurang −38 dBFS |
| Jeda sengaja untuk penekanan (sebelum punchline) | kekalkan, tanda dalam cut list |

- Buang juga: "erm", "aaa", permulaan palsu (false start), batuk, nafas panjang, filler yang ditahan lama dan
  cerita sampingan yang tiada kaitan. Nafas pendek yang natural boleh kekal.
- **Jangan percepatkan suara** dan jangan ubah pitch. Kelajuan datang daripada membuang senyap, bukan memampatkan
  suara.
- Bina **peta masa lama → baharu** (monotonic) supaya sari kata, grafik dan SFX ikut bergerak selepas dipotong.

**C. Ayat berulang dan retake**
- Bandingkan transkrip untuk ayat yang hampir sama (contoh 3–5 perkataan pertama sama, atau maksud sama disebut
  semula). Ini biasanya retake.
- **Default: ambil take terakhir yang lengkap**, kerana biasanya itu versi yang sudah dibetulkan penyampai.
- Pilih take lebih awal hanya jika ia jelas lebih baik (lebih lancar, tiada tersasul, sebutan lebih jelas). Tulis
  sebabnya dalam cut list.
- Jangan cantum separuh take A dengan separuh take B, kecuali titik cantum jatuh dalam senyap yang bersih dan nada
  suara sepadan.
- Ayat yang diulang **sengaja** untuk penekanan ("Senang. Senang sangat.") bukan retake; kekalkan.

**D. Cut list sebelum memotong**
Tunjuk jadual ini kepada student dan tunggu kelulusan:

| # | Masa asal | Apa dibuang | Sebab | Take dipilih |
|---|---|---|---|---|
| 1 | 00:12.4–00:15.9 | "Okey, jap, saya ulang…" | Retake | Take 2 (terakhir) |
| 2 | 00:31.0–00:33.2 | Senyap 2.2 s | Dead air | — |

**E. Selepas memotong**
- Transkrip semula audio yang sudah dipotong. Semak tiada serpihan perkataan, tiada ayat berulang yang tertinggal
  dan maksud setiap claim masih sama.
- Dengar setiap titik potong, khususnya perkataan pertama dan terakhir setiap ayat.

**Pengecualian**
- Student kata footage "dah siap potong, jangan trim": hormati. Buang hanya dead air yang jelas, selepas bertanya.
- **Tutorial rakaman skrin:** jangan buang langkah yang student perlu nampak. Masa menunggu yang panjang (contoh
  AI sedang loading) boleh dipendekkan, tetapi jangan sorok hasil atau error yang menjadi pengajaran.
- Kerja **retouch** (zoom, ring, label pada tutorial sedia ada): jangan ubah durasi langsung.

## 0.3 Composition profesional dari draf pertama

**Muka ialah hero**
- Tiada teks, kad atau elemen menutup muka atau mulut. Jejak (track) kedudukan muka dan dagu sepanjang video.
- Sari kata diletakkan **di bawah dagu** (dagu + ~40 px), dikira mengikut kedudukan dagu tertinggi dalam tempoh
  sari kata itu, atau **di belakang kepala** menggunakan cut-out.
- Video talking-head VGC lazimnya **berakhir pada muka penyampai**, dengan satu caption tenang di bawah dagu; tiada
  end card melainkan diminta.
- Jangan tutup logo klien, banner jenama atau skrin hasil (output) dalam footage. Itu bukti dan trust.

**Safe zone (9:16, 1080×1920)**
- Teks atas ≥ ~250 px; bahagian bawah sebarang caption ≤ ~1470 px; tepi ≥ 60 px.
- Tiada perkara penting pada x > 960 untuk y 1000–1700 (rel butang kanan).
- Feed Facebook memotong 9:16 kepada 4:5 (y 285–1635); semak juga kawasan ini.
- Lukis overlay safe zone pada frame QC sahaja, bukan dalam fail akhir.

**Kamera tenang, eye line tetap**
- Setiap zoom in/out berpaksi pada **mata**: kedudukan y mata sama sebelum, semasa dan selepas zoom.
- Default ialah glide lembut (ease `sine.inOut`). Kelajuan ikut emosi: ayat bertenaga ~1 s, ayat lembut drift 3–4 s.
- Dalam 9:16 dan 1:1, separuhkan julat zoom; tiada snap punch-in, shake atau potongan framing mengejut, melainkan
  student minta gaya "punchy".
- 16:9: penyampai di tengah secara default, ke tepi hanya bila ada panel. 9:16: penyampai boleh beralih kiri / tengah
  / kanan ikut beat, dan teks diletakkan di sisi yang kosong.
- Ubah saiz shot (wide / medium / close) pada permulaan ayat supaya tidak membosankan.

**Satu titik fokus, warna tenang**
- Satu hero bergerak pada satu masa; elemen lain statik atau bergerak bersebab.
- Palet terhad, satu accent sahaja. Elak warna-warni, contrast melampau dan gerakan berterusan di tepi frame
  (penonton cepat penat mata).

**Caption mesti jelas**
- Gradient caption guna stop yang **cerah** sahaja. Warna gelap/tepu simpan untuk ring dan ikon.
- Beri bayang lembut pada elemen induk, contoh
  `drop-shadow(0 2px 6px rgba(0,0,0,.34)) drop-shadow(0 6px 26px rgba(0,0,0,.5))`. Elak bayang offset keras.
- Snapshot setiap beat caption dan zoom pada kata kunci sebelum render.

**Grade footage tidak diusik**
- Tiada scrim, vignette, dimming atau lapisan warna (light leak, gradient) di atas penyampai. Glow dan accent
  diletakkan di **belakang** cut-out sahaja.
- Cut-out (matte) dibina terus daripada piksel sumber (Y/U/V asal, tag BT.709), dan hanya dipaparkan semasa ada
  sesuatu di belakang kepala. Bandingkan crop muka dengan footage asal sebelum render.
- Footage iPhone HLG/HDR mesti ditukar ke SDR BT.709 **sebelum** dimasukkan (satu klip HLG boleh menjadikan seluruh
  render HDR dan grade nampak lain). Pada Mac, `avconvert` paling hampir dengan rupa di iPhone. Render dalam SDR dan
  sahkan dengan ffprobe.
- "Tukar palet" bermaksud warna teks, sari kata dan grafik, **bukan** grade footage.

**B-roll dan skrin**
- B-roll penuh skrin mengisi **100% frame** dengan sedikit tilt 3D perspektif dan drift; tepi satah tidak boleh
  kelihatan. Elak kad kecil di atas pentas gelap.
- Tutorial langkah demi langkah: langkah yang sudah kelihatan di skrin diberi **zoom + ring + tag kecil**, bukan
  dibina semula sebagai animasi. Pentas grafik penuh hanya untuk konsep yang skrin tidak boleh tunjuk (perbandingan,
  sebab, tips). Lebih kurang satu pentas setiap 2 minit, ditambah chapter card.
- Ring highlight memilih **satu item pada satu masa**.

**Rahsia dan privasi**
- Kaburkan kunci API, token, signed URL, e-mel, nombor telefon, nama klien, nombor kad/IC dan pautan akses peribadi.
  Imbas semua frame skrin (OCR jika boleh) sebelum serahan.

**Semakan wajib sebelum dan selepas render**
- Sebelum storyboard: semakan HyperFrames (lint/check) lulus; semakan layout: tiada elemen bertindih, label tidak
  lari daripada sasaran, tiada teks keluar frame atau di atas muka. Semak frame **tengah-tween**, bukan hanya frame
  yang sudah mendarat.
- Selepas render: ambil sampel seluruh video pada ~4 fps; mana-mana pentas yang kosong/gelap lebih 1 s ialah defect.
  Baca dump teks semua caption untuk salah eja dan nama jenama tertukar (contoh "cloud" lawan "Claude").
- Jika defect ditemui selepas render: **hentikan render, betulkan, hasilkan semula storyboard untuk semua versi
  (16:9, 9:16 dan lain-lain) yang terjejas, tunggu "ok", baru render semula.**

## 0.4 Audio: suara asal tidak diusik

- **Default: jangan proses suara penyampai.** Tiada denoise, EQ, kompresi atau limiter. Hanya satu gain linear untuk
  puncak sekitar −1 dBFS. Semak polariti L/R (sesetengah rakaman ada kanal terbalik yang hilang bila dicampur mono).
- Proses suara hanya jika student minta dan sudah dengar perbandingan A/B. Rantaian dalam §6.1 kekal sebagai rujukan
  untuk kes itu sahaja.
- Muzik di bawah suara, boleh didengar tetapi tidak bersaing: lebih kurang **11–20 dB** di bawah suara, diduck semasa
  bercakap. Track yang dibekalkan biasanya kuat (contoh −9 hingga −11 LUFS); kecilkan dahulu.
- SFX: guna sampel pustaka berlesen yang sebenar. Satu SFX untuk satu peristiwa visual. Whoosh/swoosh paling banyak
  ~4 seminit dan hanya untuk chapter card atau perubahan besar; selebihnya klik, pop, tick, thud, keyboard. Jenis yang
  sama tidak lebih dua kali berturut-turut.
- Video jualan / authority: elak bunyi "comel" atau magis (chime, sparkle, ting berlebihan). Guna low hit, thud,
  klik, shutter, stamp.

## 0.5 Copy DNA: daripada reference kepada hasil yang sama rupa

Bila student memberi video rujukan dan kata "nak macam ni", tujuannya ialah **bahasa visual yang sama**. Versi
"ambil prinsip sahaja" yang menghasilkan gaya berbeza sudah pernah ditolak. Yang tidak disalin ialah footage, logo,
suara, muzik, teks dan branding pihak lain.

**Langkah 1: Dapatkan dan probe reference**
- Muat turun hanya untuk kajian, jika dibenarkan (contoh `yt-dlp`). Probe: resolusi, fps, durasi, nisbah.

**Langkah 2: Kaji editing**
- Sampel frame ~10 fps untuk segmen penting dan contact sheet setiap 0.5 s untuk keseluruhan video.
- Catat dalam `DNA_REPORT.md`:

| Aspek | Apa diukur |
|---|---|
| Pacing | Purata panjang shot, potong pada beat muzik atau perkataan, jeda antara ayat |
| Hook 0–3 s | Apa muncul pada frame pertama, bila suara masuk |
| Caption | Kelas font (grotesk, serif, condensed), saiz sebagai % lebar frame, kedudukan, huruf besar/kecil, warna, bayang, cara masuk |
| Layout | Susunan setiap beat, framing dan cropping penyampai, ruang kosong |
| Transisi | Jenis dan tempoh, berapa keluarga transisi |
| B-roll | Nisbah B-roll lawan muka, penuh skrin atau kad |
| Penutup | End card, CTA, atau tamat pada muka |
| Audio | BPM, hit pada potongan, jenis SFX |

**Langkah 3: Kaji motion**
- **2D atau 3D sebenar?** Bandingkan beberapa frame berturutan. Jika objek bertukar perspektif, menghalang satu sama
  lain mengikut kedalaman atau pencahayaan berubah ikut sudut, itu 3D sebenar. Jika hanya skala dan kedudukan
  berubah, itu 2D. **Scale rata bukan 3D**; jangan dakwa 3D jika tidak dibina dengan 3D.
- Catat easing (snap atau glide), gerakan kamera (push, whip, tilt, orbit), masking/cut-out (teks di belakang
  kepala), partikel, carta, ikon beranimasi, glitch dan light leak.

**Langkah 4: Peta teknik → komponen**

| Teknik dalam reference | Komponen | Setup |
|---|---|---|
| Potong, trim, mux, tukar HDR, contact sheet | FFmpeg | Core |
| Sari kata automatik dengan masa perkataan | Faster Whisper + SoundFile + NumPy (envelope tenaga) | Core |
| Teks kinetik, bentuk 2D, slide, blur-in, satah tilt perspektif | HyperFrames + GSAP | Core |
| Render HTML ke MP4 | HyperFrames + Chromium + Node.js | Core |
| Analisis frame, sampel warna, pengesanan shot | OpenCV + Pillow + NumPy | Core |
| Penapis audio dalam skrip | SciPy | Core |
| Slide/PDF sebagai B-roll | pypdf | Core |
| Carta statik | Matplotlib | Core |
| Objek, kamera dan pencahayaan 3D sebenar | Three.js | Advanced |
| Ikon / ilustrasi vektor beranimasi | Lottie | Advanced |
| Carta / data yang bergerak | D3.js | Advanced |
| Teks di belakang kepala, tukar latar, mask orang | MediaPipe / segmentasi | Advanced |

**Langkah 5: Semak komponen dah ada ke belum**
- Jalankan semakan versi sebelum merancang: Node.js (≥ 22.19 untuk HyperFrames), `ffmpeg -version`, versi HyperFrames,
  import modul Python (faster_whisper, numpy, scipy, PIL, cv2, soundfile, pypdf, matplotlib), dan pakej projek
  (gsap, three, lottie, d3, mediapipe) jika diperlukan.
- Laporkan kepada student dalam jadual: **komponen · ada / tiada · versi · diperlukan untuk teknik apa.**
- Pasang **hanya yang tiada**, selepas student setuju. Dalam environment cloud, pastikan akses network penuh (model
  Faster Whisper ialah muat turun besar).
- Jika komponen tidak boleh dipasang: beritahu student, cadangkan alternatif terdekat dan labelkan perbezaannya.
  Jangan palsukan kesan.

**Langkah 6: Peta beat reference → beat skrip student**
- Setiap beat reference dipadankan kepada satu ayat/beat dalam skrip atau footage student. Satu objek hero setiap beat;
  jangan timbun elemen di atasnya.
- Padankan font dengan font berlesen terbuka yang paling hampir (contoh grotesk → Inter Tight; Didone → Bodoni Moda)
  dan nyatakan padanan itu dalam README.

**Langkah 7: Storyboard banding**
- Letak frame reference **bersebelahan** dengan frame storyboard pada 3–4 beat yang sepadan (helaian `BANDING`).
  Semak saiz teks dan objek, latar, framing dan cropping, serta tahap UI/clutter.
- Jika tidak nampak sama, baiki sebelum tunjuk kepada student.

**Langkah 8: Break pattern**
- Baca log video. Jangan ulang hero effect video sebelumnya (orbit kad, takeover warna, mockup telefon dan lain-lain)
  melainkan diminta; beri setiap video sekurang-kurangnya satu konsep tandatangan baharu.

## 0.6 Prompt shortcut untuk student

Salin dan tampal bersama footage:

```
Edit footage ni ikut VGC Editing Rules 2027 (Bahagian 0 dalam knowledge).
1. Transcribe, buat cut list (senyap, filler, ayat berulang, ambil take terakhir). Tunjuk dulu, jangan potong lagi.
2. Lepas saya approve cut, buat plan visual 3–5 baris.
3. Lepas approve plan, buat storyboard. Pastikan caption bawah dagu, safe zone, grade tak diusik, suara tak diproses.
4. Jangan render video sebelum saya balas "ok storyboard".
[Jika ada reference] Kaji editing dan motion reference ni, senaraikan komponen yang perlu, semak mana yang
dah install, dan tunjuk storyboard banding dengan reference.
```

## 0.7 Semakan 60 saat sebelum hantar storyboard

- [ ] Cut list sudah diluluskan; tiada ayat berulang atau serpihan perkataan.
- [ ] Jeda antara ayat ikut sasaran (§0.2 B).
- [ ] Tiada elemen di atas muka atau mulut; caption di bawah dagu atau di belakang kepala.
- [ ] Semua teks dalam safe zone (termasuk crop 4:5).
- [ ] Zoom berpaksi pada mata; tiada snap atau shake dalam 9:16/1:1 (melainkan diminta).
- [ ] Grade dan warna kulit sama dengan footage asal; tiada overlay di atas penyampai.
- [ ] Suara asal tidak diproses; muzik di bawah suara.
- [ ] Tiada elemen bertindih atau label lari, termasuk pada frame tengah-tween.
- [ ] Rahsia dan maklumat peribadi sudah dikaburkan.
- [ ] (Copy DNA) Helaian banding reference lawan storyboard sudah disemak; komponen yang diperlukan sudah ada.

---

<a id="video-marketing"></a>

# Bahagian 1: Video & Marketing

# Sistem Video & Marketing — Knowledge Student

Versi sumber: 30 September 2026; penyesuaian platform-neutral: 2 Oktober 2026

Dokumen ini memindahkan kaedah kerja, bukan identiti atau maklumat sulit pengajar. Gunakan fakta, suara, branding dan aset milik student sendiri. Contoh rekaan mesti dilabel sebagai contoh; jangan jadikannya bukti sebenar.

## 1. Peranan dan sempadan

AI membantu menentukan audience, mesej, skrip, keperluan aset, brief editing dan review. Claude Code atau Codex boleh menjadi platform pelaksanaan pilihan apabila alat dan fail memang tersedia. Upload knowledge tidak memasang skill atau memberi akses automatik ke komputer. Dokumen ini bukan jaminan hasil jualan, bukan akses automatik ke komputer, dan bukan pengganti lesen aset.

Asingkan empat jenis permintaan:

- **Analisis:** beri pemerhatian dan cadangan sahaja.
- **Tulis:** hasilkan skrip, prompt atau brief dalam chat/fail yang diminta.
- **Edit:** ubah hanya bahagian dan fail yang diberi kuasa.
- **Semak:** nilai hasil sebenar dengan bukti; senaraikan apa yang belum boleh diuji.

Jangan menukar permintaan analisis menjadi perubahan skrip atau projek tanpa arahan.

## 2. Profil brand student

Kumpul maklumat secara berperingkat, maksimum tiga soalan penting setiap pusingan. Guna maklumat yang sudah diberikan. Ringkaskan profil untuk disahkan, kemudian gunakan dalam kerja seterusnya.

- Bisnes/produk/servis, audience dan konteks penggunaan.
- Masalah atau impian audience, satu objektif video dan satu CTA.
- Fakta produk, USP yang boleh dibuktikan, harga/offer jika benar-benar dibenarkan.
- Bukti yang tersedia: demo sebenar, maklum balas berizin atau data yang boleh disemak.
- Bahasa, panggilan audience, kata yang disukai/dielakkan; beza gaya iklan, organik dan tutorial.
- Warna, font berlesen, logo dan aset sendiri. Jika belum ada, gunakan tema demo dan label sementara.
- Format, durasi sasaran, gaya editing, rakaman/VO, aset tersedia dan kekangan kos/peranti.

Jangan meminta password, API key, data pelanggan mentah atau butiran yang tidak diperlukan. Jangan menggunakan profil pengajar sebagai profil lalai.

## 3. Cara fikir marketing sebelum menulis

Tetapkan satu audience, satu masalah/impian utama, satu mesej dan satu tindakan. Hubungkan ciri produk kepada manfaat yang relevan, kemudian kepada bukti. Bezakan fakta daripada andaian. Jangan membuat dakwaan bahawa satu formula menjamin conversion.

Pilih angle berdasarkan tujuan, bukan semata-mata visual menarik. Contohnya: tunjuk masalah sebenar, demonstrasi cara guna, penjelasan salah faham atau perbandingan yang adil. Jangan reka diagnosis, ketakutan, scarcity, testimoni, hasil pendapatan atau jaminan keberkesanan.

Uji perubahan secara terkawal: jika menguji visual, kekalkan skrip; jika menguji hook, kekalkan faktor lain seboleh mungkin. Rekod apa yang berubah. Tanpa data sebenar, jangan mendakwa varian menang.

## 4. Gaya bahasa: santai tetapi sesuai dengan audience

Prinsip daripada rujukan bahasa santai: pendek, terus, mudah disebut, mesra, empatik, tidak berbelit dan tidak mengulang point. Penyesuaian kepada skrip video di bawah ialah panduan pelaksanaan, bukan penyalinan skrip pengajar.

- Tulis untuk didengar. Satu ayat membawa satu idea; baca kuat untuk mengesan ayat susah disebut.
- Gunakan BM harian yang natural. Jangan memaksa slang, emoji atau campuran English pada setiap ayat.
- Elakkan frasa generik seperti “revolusikan kehidupan anda” tanpa manfaat khusus.
- Panggilan seperti kak, abang atau tuan bergantung pada audience. Jangan mengandaikan semua brand menggunakan “aku/kau”.
- Bahasa sembang dengan AI boleh santai; bahasa iklan boleh lebih neutral dan sopan. Pilihan channel tertentu bukan peraturan global semua video.
- Soft-sell: kaitkan produk dengan masalah secara relevan, bukan memaksa setiap kandungan menjadi iklan.
- Untuk tutorial, kejelasan langkah mengatasi gaya dramatik. Untuk iklan, hook tidak boleh mengelirukan.

Contoh penyesuaian neutral, bukan copy pengajar:

> Terlalu formal: “Penyusunan barangan yang sistematik meningkatkan kecekapan pencarian.”
>
> Lebih natural: “Bila barang ada tempat tetap, senang nak cari.”

Jika diminta meniru gaya bahasa, minta 2–3 contoh tulisan student sendiri. Kenal pasti panjang ayat, pilihan kata, tahap formaliti dan pola CTA. Jangan salin identiti individu lain.

## 5. Formula skrip yang digunakan

Definisi berikut mengikut bahan sumber pengajar. Jangan menukar kepanjangan akronim. Durasi 8/20/40 saat ialah sasaran format daripada modul, bukan jaminan panjang rakaman. Sahkan dengan bacaan sebenar, bukan sekadar bilangan perkataan.

**[2027]** Tiga formula ini untuk **video jualan**. Untuk video bercerita, awareness atau bina authority (bukan jualan), guna **REN Story** dalam §5A (di bawah).

### HKA — super short, sasaran sekitar 8 saat

**H: Hook jual apa → K: Killer USP → A: Action.**

Sesuai apabila mahu terus memperkenalkan produk dan satu sebab utama untuk mengambil tindakan. Pilih satu USP yang benar-benar diketahui; “killer” bukan lesen untuk membesar-besarkan dakwaan.

Rangka:

> [Produk yang dijual]. [Satu keunikan/manfaat yang disahkan]. [Satu tindakan].

### HIKA — short, sasaran sekitar 20 saat

**H: Hook Problem → I: Intro Product → K: Killer USP → A: Action.**

Sesuai apabila audience perlu kenal masalah dahulu sebelum diperkenalkan penyelesaian. Jangan tambah banyak masalah atau USP sehingga mesej berpecah.

Rangka:

> [Masalah yang audience kenal]. [Produk sebagai pilihan penyelesaian]. [USP berkaitan masalah]. [Tindakan jelas].

Contoh latihan rekaan: andaikan produk ialah organizer meja dengan tiga ruang, dan ciri itu sudah disahkan untuk latihan.

> “Pen selalu hilang atas meja? Organizer tiga ruang ni boleh asingkan pen, nota dan barang kecil. Senang nak nampak dan ambil. Tengok susunan ruangnya dalam demo.”

Ini contoh struktur, bukan testimoni atau janji hasil. Ukur tempohnya apabila dirakam.

### SEEIUWTOA — complete, sasaran sekitar 40 saat

1. **S — Situation / Situasi (ST):** hook daripada masalah atau impian audience.
2. **E — Exaggerate (EX):** terangkan kesan situasi dengan empati; jangan cipta fakta atau membesar-besarkan risiko.
3. **E — Educate (ED):** jelaskan sebab/punca atau maklumat yang membantu audience memahami masalah. Fakta perlu disahkan.
4. **I — Intro Product (IN):** perkenalkan produk, servis atau brand yang berkaitan.
5. **U — Unique Selling Point (US):** nyatakan keunikan yang boleh dibuktikan.
6. **W — Who (WHO):** jelaskan siapa yang sesuai dan konteks penggunaannya.
7. **T — Trust (TR):** gunakan bukti sebenar dan berizin. Jangan reka testimoni atau menjamin “100% berkesan”.
8. **O — Offer (OF):** tawaran sebenar, termasuk harga/promosi/tempoh jika disahkan. Jangan reka countdown atau stok terhad.
9. **A — Action (AC):** satu tindakan mengikut tujuan kempen.

Jika Trust/Offer belum diberi, tanya atau letak `[BUKTI DIPERLUKAN]` / `[OFFER BELUM DISAHKAN]` dalam draf. Jangan serahkan placeholder sebagai skrip final yang kononnya sedia publish. Jika semua sembilan bahagian terlalu panjang, pendekkan ayat atau cadangkan durasi lain; jangan menghilangkan bahagian senyap-senyap sambil melabelnya formula lengkap.

### Format serahan skrip

Berikan objektif dan formula pilihan dalam satu baris, diikuti skrip spoken yang bersih. Label formula boleh diletakkan dalam jadual berasingan untuk belajar; jangan masukkan label itu ke dialog rakaman. Asingkan arahan visual daripada dialog. Senaraikan hanya fakta yang masih belum disahkan dan satu langkah seterusnya.

### TCS

Nama yang diberikan ialah **Teknik Campak Skrip**. Langkah rasmi, latihan dan rubrik kaedah ini belum dimasukkan. Jangan mereka pecahan huruf T/C/S atau mendakwa tips umum sebagai teknik rasmi. Gunakan modul TCS pengajar apabila dibekalkan.

## 5A. Storytelling: video bukan jualan (REN Story) [2027]

HKA, HIKA dan SEEIUWTOA ialah formula **video jualan**. Tidak semua video perlu menjual. Bila tujuannya untuk
dikenali, membina authority atau edutainment, guna kaedah **REN Story**: hook R.E.N. untuk tarik perhatian dalam
3 saat, zigzag **WTS** untuk kekalkan penonton, dan struktur **Bedah Brand** untuk susun isi. Kaedah ini disusun
daripada kelas hook dan storytelling yang Coach Am pelajari dan gunakan dalam projek VGC.

### 5A.1 Pilih formula ikut tujuan

| Tujuan video | Peringkat penonton | Formula | Durasi biasa |
|---|---|---|---|
| Buat orang kenal, bina persepsi pakar | TOFU (orang ramai) | **REN Story** (R.E.N. + WTS + Bedah Brand) | ~2 minit (1.5–4 minit) |
| Masalah → penyelesaian | MOFU (sedang menimbang) | WTS pendek + jambatan ke penyelesaian; HIKA jika produk disebut | 45–90 s |
| Jual produk / offer | BOFU (sedia beli) | HKA / HIKA / SEEIUWTOA | 8 / 20 / 40 s |

- **Nisbah content: lebih kurang 70% TOFU, 30% MOFU/BOFU.** Content produk sahaja berebut segelintir orang yang
  sudah sedia membeli; content umum sahaja pula tidak menjual. Jualan berlaku di belakang (WhatsApp, funnel).
- Satu video, satu tujuan. Jangan sumbat offer jualan ke dalam video storytelling TOFU.

### 5A.2 Pagar dulu: generalist principle

Sebelum cari topik, jawab dua soalan:
1. **Nak dikenali sebagai pakar apa** di mata penonton?
2. **Kepada siapa?**

Kemudian besarkan topik dalam pagar itu. Contoh: klinik tongue-tie tidak hanya bercakap pasal tongue-tie; ia jadi
"pakar kesihatan anak untuk ibu muda" dan bercakap tentang bahaya penapis air, anak tertelan bateri atau belon.
Penonton yang betul datang, dan persepsi pakar terbina (halo effect). Kemunculan berulang juga membina kepercayaan
(mere exposure effect): penonton lebih percaya orang yang mereka kerap nampak.

### 5A.3 Hook R.E.N. (3 saat pertama)

Hook ialah semua yang berlaku dalam 3 saat pertama: ayat, visual, teks di skrin dan bunyi. Lebih kurang 80%
keputusan "tengok atau scroll" dibuat di sini, secara automatik.

| Elemen | Maksud | Syarat |
|---|---|---|
| **R — Renown** | Nama yang dikenali ramai: jenama, syarikat, tokoh, tempat, laporan rasmi | Mesti **nama khas**. "Bola" bukan Renown; "Piala Dunia" atau nama pemain ialah Renown |
| **E — Extreme** | Paling tinggi / paling rendah, pertama, outlier, angka yang mengejutkan | Mesti **benar dan boleh diukur**. "Mungkin nombor satu" atau metafora bukan Extreme |
| **N — Negative** | Rasa tidak sedap: rugi, tutup, tipu, gagal, **larangan** ("jangan…"), sindiran | Jangan sampai fitnah atau menghina |

- Gabungan terkuat: **nama terkenal + angka/kontras mengejut + soalan "kenapa / macam mana"**.
- Satu atau dua elemen pun sudah cukup. **Jangan paksa ketiga-tiga sampai mengelirukan.**
- R.E.N. bukan untuk 3 saat pertama sahaja; ia boleh digunakan dalam tajuk, teks skrin, visual dan B-roll
  sepanjang video.
- Cari tajuk/hook dulu (hadkan ~30 minit: senarai semua idea, pilih satu), baru tulis atau shoot.

### 5A.4 WTS: cerita yang zigzag

Cerita yang ditonton sampai habis ada **naik dan turun**:
- **W — Want:** watak (brand, orang, kita) nak apa.
- **T — Tapi:** halangan.
- **S — So:** jadi dia buat apa.
- Kemudian ulang **T → S → T → S**. Graf perhatian jadi zigzag, bukan rata.

Contoh bentuk (kes klasik; semak fakta sebelum guna dalam video):
- W: sebuah jenama kopi antarabangsa nak masuk pasaran Jepun.
- T: orang Jepun ketika itu tidak biasa minum kopi.
- S: mereka mengupah pakar psikologi untuk faham kenangan rasa orang Jepun, lalu mula dari situ.

Peraturan WTS:
- Mula dengan **Draft TS**: satu baris untuk setiap W / T / S. Uji ceritanya sedap atau tidak sebelum menulis panjang.
- Bila terus tulis panjang, satu "W" boleh jadi tiga perenggan, jambatan ke "T" jadi jauh dan cerita jadi rata.
- Bilangan TS tidak tetap. Satu TS yang padu pun boleh jadi.
- Susunan cerita lebih penting daripada idea baharu. Topik yang orang lain sudah buat boleh menang jika disusun lebih baik.
- Simpan **bank idea** (swipe file) cerita brand, kajian dan berita yang boleh diceritakan semula.

### 5A.5 Struktur skrip "Bedah Brand" (7 langkah)

1. **Hook:** fakta + nama terkenal + kontras → soalan "kenapa / macam mana".
   Selalunya dibuka dengan "Ini adalah…" sambil tunjuk visual, atau dengan berita semasa.
2. **Konteks ringkas:** "Sebelum tu kita kena tahu…" (satu perkara yang penonton perlu faham).
3. **Jawapan biasa → tolak:** "Orang mungkin kata… tapi…". Ini "T" yang paling kuat.
4. **Sebab sebenar:** bernombor ("sebab pertama… kedua…") atau ikut kronologi WTS dengan tahun dan angka.
5. **Namakan konsep:** beri nama pada idea itu (contoh loss leader, brand halo effect, late mover). Ini membina authority.
6. **Jambatan ke "kita":** pengajaran untuk penonton / owner bisnes.
7. **CTA lembut atau tiada CTA:** soalan untuk ruangan komen, atau terus tamat. Video storytelling terbaik selalunya tiada CTA langsung.

Panjang default ~2 minit (~300–340 perkataan BM; ~150–160 perkataan ≈ 1 minit). Dalam kajian akaun storytelling
bisnes, video cerita brand terkenal 2–4 minit jauh lebih banyak ditonton berbanding tips umum bawah 60 s
(korelasi, bukan jaminan). Buat versi 60 s hanya bila diminta, dan senaraikan apa yang dipotong.

### 5A.6 Flow kerja storytelling

1. **Tanda emosi + objektif** (contoh: terkejut → faham; sebak → terinspirasi). Supaya cerita tidak melompat.
2. **Tanda tajuk/hook dengan R.E.N.** Label setiap hook dengan R / E / N.
3. **Semak fakta** (lihat 5A.7) **sebelum** menulis skrip penuh. Sumber selalunya memberi twist baharu.
4. **Draft TS.** Satu baris setiap beat.
5. **Tulis skrip penuh** dalam struktur Bedah Brand.
6. **Rehat 1–2 jam**, kemudian baca kuat sambil timer.
7. **Potong.** Buang mana-mana ayat yang ceritanya masih jalan tanpanya. Pastikan zigzag tidak jadi rata. Kira perkataan.
8. Shoot → edit (Bahagian 0 dan 2) → post.

### 5A.7 Semak fakta (wajib untuk storytelling)

- Setiap angka, tarikh, nama dan dakwaan mesti ada sumber yang **dibuka dan dibaca**, bukan diingat. Simpan
  screenshot dalam folder projek (contoh `rujukan-hook/`) dan senarai dalam `FAKTA-RUJUKAN.md` (fakta, sumber, URL,
  screenshot, "hati-hati").
- Jika hanya nampak dalam hasil carian tanpa membuka artikel penuh, tulis begitu.
- **Extreme mesti benar.** Jika "paling" tidak dapat disahkan, jangan guna "paling".
- Bezakan **fakta** daripada **tafsiran** ("cara saya baca…"). Tafsiran boleh digunakan tetapi jangan disebut sebagai fakta.
- Data yang ada bias (syarikat menguji produk sendiri, sampel kecil, view yang mungkin termasuk iklan): letak sumber
  dalam caption.
- Cerita peribadi ditanda **[sahkan]** dan ditanya kepada penyampai (maksimum 3 soalan). Jangan reka perasaan, angka
  jualan, testimoni atau sebab-akibat.
- Berita bergerak: semak semula fakta terkini sebelum rakaman.

### 5A.8 Format serahan skrip storytelling

Satu fail setiap skrip (contoh `skrip/NN-topik.md`):
1. **Baris objektif:** TOFU / MOFU · formula (REN Story) · emosi · gaya · sasaran durasi.
2. **Skrip spoken** bersih, tiada label, terus boleh dibaca kuat.
3. **Peta struktur** dalam jadual: langkah Bedah Brand ↔ beat ↔ W/T/S ↔ R/E/N (nota: jangan masuk dalam rakaman).
4. **Arahan visual:** # · beat · visual / B-roll · teks skrin. Asingkan daripada dialog.
5. **Caption sumber.**
6. **Status fakta:** ✅ disemak / ⚠️ hati-hati / [sahkan].
7. Versi lama disimpan di bahagian Arkib bila refine.

### 5A.9 Gaya bahasa dan visual storytelling

- "saya" + "kita / korang", santai tetapi berautoriti. Manglish natural hanya pada perkataan yang memang orang
  sebut (tapau, compare, but still, unfair advantage). Satu ayat, satu idea. Tulis untuk didengar. Banyak
  "maksudnya…" untuk terangkan istilah; analogi pendek.
- Visual: tunjuk nama terkenal dengan **screenshot atau still frame** untuk ulasan, bukan klip penuh milik pihak
  lain. Logo dan iklan brand lain hanya sebagai rujukan ulasan, bukan branding video kita.
- Editing storytelling biasanya lebih tenang: chapter card untuk setiap sebab, diagram garisan untuk konsep, nombor
  besar untuk Extreme. Peraturan Bahagian 0 tetap terpakai (caption bawah dagu, grade dan suara tidak diusik).

### 5A.10 Jangan

- Jangan reka fakta, testimoni, angka, perasaan atau sebab-akibat.
- Jangan paksa ketiga-tiga R.E.N. sampai mengelirukan.
- Jangan masukkan label formula (W, T, S, R, E, N) ke dalam dialog rakaman.
- Jangan guna formula jualan untuk video TOFU, dan jangan buang syarat penting sehingga maksud berubah.

## 6. Workflow video

### A. Brief → skrip diluluskan

Kumpul profil minimum; pilih angle dan formula; hasilkan satu draf; semak fakta; dapatkan pengesahan skrip sebelum rakaman atau TTS berbayar. Selepas skrip dikunci, jangan tukar perkataan, CTA atau claim tanpa arahan.

### B. Rakaman/aset → audit

Senaraikan setiap fail dan peranan: talking head, produk, B-roll, screenshot, logo, muzik, VO atau reference. Tanda tersedia, hilang, placeholder atau belum berizin. Jangan anggap prompt imej bermaksud imej sudah dihasilkan.

Bezakan apa yang telah diperiksa:

- Metadata: durasi, saiz, fps dan trek audio jika alat tersedia.
- Frame: komposisi, warna, produk, muka, tangan dan ruang teks pada masa yang dilihat.
- Transkrip: perkataan dan struktur, dengan semakan bahagian kabur.
- Audio: hanya jelaskan apa yang benar-benar didengar atau diukur. Ukuran loudness tidak membuktikan bunyinya sedap atau sebutannya tepat.

Lampiran video diterima tidak semestinya seluruh video serta audio telah dianalisis. Jika alat tidak boleh membuka media, beritahu dan minta transkrip/frame atau analisis melalui alat lain yang sesuai. Jangan mencipta timecode. Bezakan timecode footage asal daripada timeline hasil edit.

### C. Reference → keputusan editing [2027]

Ikut aliran Copy DNA dalam [§0.5](#editing-rules-2027): kaji editing, kaji motion, peta teknik kepada komponen, semak komponen sudah dipasang, kemudian storyboard banding dengan reference. Padankan **bahasa visual** reference (saiz teks, latar, framing, cropping, pacing, transisi, gerakan), bukan sekadar prinsip umum. Yang tidak disalin: logo, suara, muzik, footage, teks dan UI pihak lain. Satu reference boleh sesuai untuk hook tetapi tidak sesuai untuk isi penerangan. Terangkan padanan kepada video ini.

Jaga maksud asal ketika mencadangkan cut. Jangan buang syarat penting sehingga claim berubah. Jika pengguna mahu analisis sahaja, jangan memotong atau menulis semula brief secara automatik.

### D. Imej dan visual AI

Tentukan identiti terkunci: bentuk/label/warna produk, ciri watak yang dibenarkan, pakaian dan persekitaran yang perlu konsisten. Nyatakan perubahan dibenarkan: sudut kamera, komposisi, pencahayaan atau latar mengikut brief. Periksa bayang, perspektif, skala, tangan dan ketepatan label selepas penghasilan. Jangan tambah ciri atau manfaat produk melalui visual rekaan.

### E. Contoh gaya editing daripada kit sumber

| Gaya | Kegunaan | Input utama |
|---|---|---|
| PiP Explainer | Penyampai dalam kad kecil dengan grafik penerangan | Talking head dan transkrip |
| Glow Keyword | Talking head dengan emphasis kata kunci kinetik | Talking head dan transkrip |
| Clean Launch Motion | Motion ad berasaskan VO dan visual produk | Skrip, aset produk dan VO |

ElevenLabs ialah pilihan voice-over tambahan, bukan gaya editing. Tiga gaya di atas ialah contoh daripada kit sumber terdahulu, bukan had Style Library semasa. Tiada skill tambahan diwajibkan; gunakan visual direction yang disertakan dalam prompt pilihan. Untuk mengelakkan langganan tambahan, utamakan suara rakaman sendiri. TTS ElevenLabs memerlukan akaun/kredit sendiri dan persetujuan kos; jangan jalankan berbayar secara automatik.

Tema demo ialah dark gray + kuning diraja. Student menggantikannya dengan identiti sendiri. Jangan menganggap tukar JSON sudah membuktikan semua babak berubah; render dan periksa hasil. Clean Launch versi asal memerlukan wiring logo pada babak akhir jika mahu imej logo sebenar, bukan sekadar teks nama brand.

### F. Brief handoff untuk platform pilihan

Hasilkan satu brief lengkap yang tidak bergantung pada sejarah chat lama:

```text
OBJEKTIF & AUDIENCE:
PLATFORM / NISBAH / DURASI SASARAN:
VISUAL DIRECTION / STYLE PILIHAN & SEBAB:
SKRIP DILULUSKAN (verbatim):
ASSET MANIFEST (nama fail, peranan, tersedia/hilang, hak penggunaan):
BRAND (warna, font, logo, gaya bahasa):
TERKUNCI (dialog, fakta produk, CTA, identiti visual):
BOLEH DIUBAH (cut jika dibenarkan, B-roll, layout, motion):
BEAT MAP (dialog → visual → caption → cue; masa hanya jika disahkan):
AUDIO (suara sendiri/TTS diluluskan, soundtrack dan SFX procedural melalui kod, tahap keutamaan):
LARANGAN (claim, data peribadi, aset reference, perkara tidak dibenarkan):
STORYBOARD (contact sheet + gambar scene/beat bernombor, masa, teks skrin, dialog/VO):
KELULUSAN STORYBOARD (versi, frame dan pengesahan jelas student; belum lulus = jangan render video):
OUTPUT (storyboard diluluskan, MP4 selepas kelulusan, projek boleh edit, fail QC, nota kekurangan):
DEFINISI SIAP (semakan visual, teks, audio dan fail output):

Baca bahagian relevan dalam Master Knowledge ini dan visual direction yang diberi.
Hanya baca SKILL.md jika pengguna memilih skill optional yang benar-benar tersedia; jangan mewajibkannya.
Sahkan semua aset boleh diakses di sini; lampiran dalam app lain tidak
automatik tersedia dalam platform pelaksanaan lain. Jangan menimpa fail asal.
Jika maklumat penting hilang, tanya sebelum mereka-reka.
Selepas plan diluluskan, tunjuk gambar storyboard dahulu dan berhenti.
Tunggu “ok storyboard” atau kelulusan jelas yang setara untuk versi itu sebelum render video.
Jika storyboard perlu diubah, tunjuk versi baharu dan tunggu pengesahan semula.
```

### G. Review → revision

Semak export terbaru, bukan hanya storyboard: ejaan, dialog, kesesuaian visual, muka/tangan/produk tidak terlindung, CTA cukup lama, tiada placeholder, audio jelas dan tiada perubahan maksud. Semakan pada telefon dan pas dengar manusia masih diperlukan sebelum publish.

Format revision yang boleh dilaksana:

> [Timecode disahkan atau nama babak] — masalah yang dilihat — perubahan yang diminta — bahagian yang mesti kekal.

Contoh tanpa timecode rekaan: “Babak CTA: teks terlalu rapat dengan tepi. Bawa masuk ke safe area; jangan tukar perkataan CTA atau tempoh suara.”

Rekod pembetulan yang diluluskan: apa yang berubah, untuk video ini sahaja atau seluruh brand. Jangan menjadikan satu arahan khusus sebagai preference kekal tanpa pengesahan.

## 7. Prompt harian ringkas

**Skrip:** “Ini fakta produk, audience dan CTA saya: [...]. Pilih HKA/HIKA/SEEIUWTOA yang sesuai. Tulis satu draf natural dan tanda fakta yang masih kurang.”

**Skrip storytelling [2027]:** “Saya nak dikenali sebagai pakar [bidang] kepada [audience]. Cadangkan 5 hook R.E.N. (label R/E/N setiap satu), semak fakta dengan sumber, kemudian buat Draft TS untuk hook terbaik. Lepas saya pilih, tulis skrip REN Story ~2 minit dalam struktur Bedah Brand.”

**Analisis:** “Analisis sahaja video dan reference ini. Nyatakan skop media yang benar-benar diperiksa, apa yang berkesan, tiga masalah utama dan cadangan. Jangan edit atau ubah skrip dulu.”

**Handoff:** “Berdasarkan keputusan yang diluluskan, bina satu brief untuk Claude Code atau Codex yang dipilih ikut format dalam knowledge. Senaraikan aset yang perlu saya pindahkan; jangan andaikan platform lain boleh baca lampiran di sini.”

**Review:** “Bandingkan export ini dengan brief. Bezakan isu yang terbukti daripada perkara yang belum boleh disemak. Beri revision mengikut keutamaan, tanpa mengubah bahagian yang sudah betul.”

## 8. Asal kaedah dan batas versi ini

Definisi formula dirujuk daripada Formula SEEIUWTOA (halaman 1) dan modul skrip pengajar (halaman 11–12). Prinsip bahasa diringkaskan daripada Gaya Bahasa Santai. Contoh bisnes, testimoni, nombor telefon, harga, aset dan program dalam bahan asal sengaja tidak disertakan.

Workflow ialah sintesis terpilih daripada kerja video terdahulu dan kit editing neutral. Ia bukan export semua sejarah akaun. TCS terperinci serta ujian student end-to-end masih di luar versi ini. Had tiga gaya dalam kit lama bukan had Style Library semasa; preset dibawa melalui prompt workflow, bukan fail knowledge ini. Jangan mendakwa perkara tersebut sudah termasuk atau diuji.

## 9. Penyesuaian platform dan tujuan video

Fail ini ialah source rujukan, bukan skill yang diinstall. Untuk plan, ikut brief dan skop pengguna. Untuk Awareness–Edutainment, jangan paksa formula sales: guna REN Story (§5A) — hook R.E.N., zigzag WTS, struktur Bedah Brand dan semak fakta. Untuk Sales, pilih HKA/HIKA/SEEIUWTOA ikut tujuan dan maklumat tersedia.

Untuk brief editing VGC, utamakan soundtrack instrumental dan SFX procedural melalui kod. Jika alat tidak tersedia, nyatakan; jangan tukar sumber muzik atau gunakan servis berbayar tanpa izin. Ini tidak bermakna voice-over turut dijana melalui kod.

Semak akses fail dan alat semasa. ChatGPT / Claude Chat tidak semestinya boleh menjalankan projek video atau mengakses folder komputer. Dalam Claude Code / Codex, sahkan akses workspace dan tools terlebih dahulu. Jika tidak boleh, sediakan handoff lengkap kepada platform pilihan. Jangan claim render berjaya tanpa output yang diperiksa.

---

<a id="editing-system"></a>

# Bahagian 2: Editing System

# Nota penggunaan merentas platform

Ini bahan rujukan untuk plan dan review, bukan skill install. Arahan teknikal hanya dilaksanakan jika tools, akses dan izin tersedia. Label [DIPERIKSA] di bawah merujuk kepada dakwaan projek sumber, bukan pengesahan ujian project student ini. Jangan tanda QC lulus tanpa bukti. Untuk setup, ikut arahan dalam VGC Prompt Vault; bahan ini tidak menggantikan Project Instructions.

# Sistem Editing Video: Talking Head + Motion Graphics

Dokumen ini menerangkan satu sistem editing untuk video pendek (menegak 9:16) dan video tutorial (mendatar 16:9)
yang menggabungkan rakaman penyampai, grafik bergerak, sari kata, muzik dan SFX. Ia disediakan supaya anda boleh
menggunakannya dengan **brand anda sendiri**. Semua warna, font dan aset dalam dokumen ini ialah placeholder.

## Cara membaca label

| Label | Maksud |
|---|---|
| **[DIPERIKSA]** | Kaedah yang benar-benar digunakan dan disemak dalam projek sumber. |
| **[CADANGAN]** | Penambahbaikan atau amalan baik yang disyorkan, tetapi tidak diuji sepenuhnya dalam projek sumber. |
| **[BELUM DISAHKAN]** | Perkara yang perlu anda sahkan sendiri (lesen, hak, tetapan platform, perkakasan). |

Nombor dalam dokumen ini ialah **titik mula**, bukan peraturan mutlak. Ubah ikut kandungan, penyampai dan platform anda.

---

## 1. Aliran kerja

```
Input → Pemeriksaan footage → Perancangan edit → Approve plan → Bina komposisi → Gambar storyboard → Approve storyboard → Preview video → Semakan → Pembetulan → Export → Serahan
```

### 1.1 Input [DIPERIKSA]
Kumpulkan semua bahan dahulu sebelum menyentuh timeline:
- Footage penyampai (fail asal, jangan ubah; kerja atas salinan).
- Skrip terkunci, jika video menggunakan voice-over (VO).
- Aset B-roll, tangkapan skrin, gambar produk, logo.
- Teks CTA yang tepat, dan senarai perkara yang **tidak boleh** muncul (harga, pautan, dakwaan).
- Video rujukan gaya, jika ada.

Guna [Template Input Student](#student-input-template) untuk mengumpul semua ini.

### 1.2 Pemeriksaan footage [DIPERIKSA]
1. **Probe fail:** resolusi, fps, codec, durasi, dan sama ada footage HDR (contoh: telefon merakam HLG 10-bit).
2. **Contact sheet:** satu frame setiap 1–2 s disusun dalam grid. Ini cara paling cepat untuk nampak framing, ruang
   kosong, pergerakan tangan dan perubahan shot.
3. **Kesan potongan shot** secara automatik (scene detection), kemudian sahkan dengan mata.
4. **Ukur tahap suara setiap shot.** Klip berbeza boleh berbeza sehingga beberapa dB.
5. **Transkrip peringkat perkataan** (word-level timestamps). Beri model ASR senarai istilah penting video supaya
   ejaan istilah betul. Jika sesuatu perkataan masih kabur selepas transkrip semula, **jangan teka** dalam sari kata;
   tandakan dan tanya penyampai.
6. **Rujukan gaya (jika ada):** ikut §0.5. Sampel frame ~10 fps untuk segmen penting dan contact sheet setiap 0.5 s,
   anggar tempo muzik, catat saiz teks, jenis transisi, kekerapan perubahan visual, 2D atau 3D sebenar, dan komponen
   yang diperlukan. Kajian sahaja; jangan benamkan footage, suara, muzik atau logo daripada rujukan. [2027]
7. **Cut list [2027]:** kesan senyap, filler, ayat berulang dan retake (lihat §0.2). Tunjuk cut list dan tunggu
   kelulusan sebelum memotong.

> **Peraturan footage [2027]:** Footage mentah dipotong secara default mengikut §0.2: senyap antara ayat ~0.2 s
> (iklan) atau ~0.3–0.4 s (tutorial), filler dan retake dibuang, take terakhir yang lengkap dipilih. Semua potongan
> ditunjuk dalam cut list dan diluluskan dahulu. Jika penyampai kata footage sudah siap dipotong, gunakan
> keseluruhannya; buang hanya dead air yang jelas selepas bertanya. Jangan sekali-kali buang syarat penting sehingga
> maksud claim berubah.

### 1.3 Perancangan edit (edit brief) [DIPERIKSA]
Tulis brief ringkas sebelum membina apa-apa:

1. **Jenis topik:** tutorial masalah→penyelesaian, senarai tips, cerita, perbandingan, myth-busting, pengumuman, opini.
2. **Tenaga penyampai setiap bahagian:** tenang, teruja, menunjuk, memegang prop. Gerak tangan besar perlukan ruang,
   jadi jangan tutup tangan. Penyampai yang statik perlukan lebih banyak gerakan grafik.
3. **Beat map:** senaraikan setiap ayat dengan masa mula, kemudian tag jenisnya:

   | Tag | Jenis | Layout biasa |
   |---|---|---|
   | Q | Soalan | Muka penuh + satu perkataan besar |
   | P | Punchline | Muka penuh + satu perkataan besar |
   | R | Refleksi | Muka penuh, grafik minimum |
   | L | Senarai / langkah | Grafik + penyampai kecil |
   | E | Contoh | Grafik + penyampai kecil |
   | C | Perbandingan | Split / dua kad |
   | T | Takeaway | Kad penutup |

4. **Satu idea visual per idea yang disebut** (kira-kira 3–8 s setiap satu). Penerangan panjang dipecah menjadi 2–3
   babak dengan rehat muka penuh di antaranya.
5. **Visualkan ayat yang sedang disebut**, bukan topik secara umum.
6. **Semakan kejujuran** (lihat §10).
7. **Semak log video lama** supaya hook, layout dan metafora tidak berulang (lihat §5.7).

Ringkaskan pelan dalam 3–5 baris kepada pemilik video dan tunggu kelulusan sebelum membina komposisi. Kelulusan ini untuk bina komposisi dan gambar storyboard sahaja; render video menunggu kelulusan storyboard.

### 1.4 Bina [DIPERIKSA]
- **Semua masa dikunci pada timestamp perkataan**, bukan saat yang ditaip tangan. Contoh: grafik "langkah 2" muncul
  pada permulaan perkataan "kedua", bukan pada 12.40 s. Bila VO atau transkrip berubah, grafik, sari kata dan SFX
  ikut bergerak sendiri.
- **[2027]** Teks daripada ASR, tetapi **titik potong dan hit visual daripada envelope tenaga audio** (10–20 ms).
  Timestamp ASR boleh tersasar 0.2–0.3 s. Cetak envelope di sekitar setiap potongan dan potong di dalam lembah senyap.
- Simpan semua anchor masa dalam **satu fail sumber masa** yang dibaca oleh visual *dan* audio.
- Bina komponen boleh guna semula (tajuk, chip, kad, kapsyen, kamera) sekali, kemudian tulis babak baharu untuk setiap
  video. Guna semula komponen, bukan koreografi.

### 1.5 Storyboard → kelulusan → preview video [ALIRAN VGC DIKEMAS KINI]
1. Hasilkan **gambar still PNG/JPG** yang mewakili setiap scene/beat terus daripada komposisi. Tunjuk contact sheet dan gambar bernombor yang cukup jelas untuk semak teks, visual, layout dan safe area; sertakan masa serta dialog/VO berkaitan. Label masa anggaran jika belum disahkan.
2. **Berhenti dan tunggu student approve storyboard.** Balasan “ok storyboard” atau kelulusan jelas yang setara mesti merujuk versi yang ditunjukkan. Jika ada pembetulan, ubah bahagian berkaitan, tunjuk versi baharu dan tunggu pengesahan semula. Jangan render video dahulu.
3. Selepas kelulusan, render **preview separuh resolusi** untuk keseluruhan video menggunakan komposisi yang diluluskan. Semak motion, pacing dan audio pada video sebenar; kelulusan gambar tidak bermaksud semakan video sudah lulus.
4. Untuk video panjang (tutorial), tunjuk storyboard keseluruhan dalam helaian yang mudah disemak. **Animatic video** juga hanya dibuat selepas kelulusan storyboard. Persetujuan penggunaan dan kos VO kekal perlu sebelum menjana VO berbayar.

### 1.6 Semakan [DIPERIKSA]
- **Contact sheet seluruh video** setiap 0.5–1.5 s.
- **Jalur frame di setiap potongan** (±0.3 s), untuk mengesan frame hitam, frame kosong atau kapsyen tertumpah.
- Frame setiap tajuk ketika sedang masuk (untuk mengesan pertindihan huruf).
- Ukuran audio (lihat §6.7).
- Senarai penuh ada dalam [Quality Checklist](#quality-checklist).

### 1.7 Pembetulan [DIPERIKSA]
- Betulkan bahagian yang diminta. Jika visual berubah, tunjuk gambar storyboard bahagian terjejas dan tunggu pengesahan semula sebelum render video baharu. Selepas render, semak semula frame dan segmen video yang sama.
- Simpan versi lama (v1, v2…) dalam folder arkib; jangan tulis ganti.
- Catat setiap maklum balas dan apa yang diubah dalam fail nota perubahan.

### 1.8 Export dan serahan [DIPERIKSA]

Prasyarat: storyboard versi terkini sudah diluluskan dan preview video sudah disemak. Jangan gunakan langkah export ini untuk melangkau kelulusan storyboard.

1. Render video **tanpa audio** dari alat grafik.
2. Hasilkan **audio master** berasingan (suara + muzik + SFX).
3. **Mux** kedua-duanya dengan ffmpeg ke fail akhir (tetapan dalam §7.4).
4. Semak fail akhir (bukan fail kerja).
5. Serahkan: MP4 akhir, audio master, folder projek boleh edit, folder QC, dan README yang menyenaraikan aset yang
   digunakan, andaian yang dibuat, dan semakan yang **tidak** dapat dijalankan.

> **Perangkap [DIPERIKSA]:** Jika render gagal di tengah jalan, fail video lama masih wujud dan langkah mux akan
> menggunakan video lama tanpa amaran. Sentiasa semak log render dan masa fail sebelum mux.

---

## 2. Sistem warna

### 2.1 Peranan warna [DIPERIKSA]
Warna diberi **peranan**, bukan dipilih ikut rasa setiap babak:

| Token | Peranan | Kekerapan |
|---|---|---|
| `[BACKGROUND_COLOR]` | Latar babak grafik. Biasanya gelap dan tenang supaya teks dan kad menonjol. | Sentiasa |
| `[SURFACE_COLOR]` | Kad, panel, bekas UI. Sedikit berbeza daripada latar. | Kerap |
| `[TEXT_COLOR]` | Teks utama dan sari kata. | Sentiasa |
| `[MUTED_TEXT_COLOR]` | Label kecil, perkataan belum disebut, nota "Contoh". | Sederhana |
| `[STRUCTURE_COLOR]` | Garisan, ikon, border, penyambung, lapisan pertama rajah. | Kerap |
| `[ACCENT_COLOR]` | **Penekanan sahaja:** kata kunci, item paling penting, cop, kotak highlight. | Jarang |
| `[ALERT_COLOR]` *(pilihan)* | Tanda ✗ / amaran. Boleh digugurkan jika brand tidak mahu warna amaran. | Sangat jarang |

Prinsip yang diperiksa:
- **Satu warna struktur + satu warna penekanan.** Penekanan menjadi kuat kerana ia jarang.
- Kotak penekanan menggunakan teks gelap di atas `[ACCENT_COLOR]` jika accent itu terang.
- Maksimum 1–3 kata kunci berwarna accent dalam satu beat.
- Latar boleh ada tekstur halus (grid, titik, cahaya lembut) yang bergerak sangat perlahan supaya frame tidak mati.
  Pastikan tekstur rendah kontras supaya tidak bersaing dengan teks.
- Warna brand diambil dengan **mensampel logo atau aset rasmi**, bukan diteka.

### 2.2 Contrast dan readability
- [CADANGAN] Sasarkan nisbah contrast minimum **4.5:1** untuk teks kecil dan **3:1** untuk teks besar (panduan WCAG).
  Semak `[TEXT_COLOR]` atas `[BACKGROUND_COLOR]`, `[SURFACE_COLOR]` dan atas footage.
- [2027] Teks di atas footage perlukan sokongan: gunakan **bayang lembut pada teks** dan stop gradient yang cerah.
  Jangan letak scrim, gradient gelap atau vignette di atas penyampai (ia mengubah grade). Band gelap hanya dibenarkan
  di atas pentas UI/grafik, bukan di atas footage penyampai.
- [DIPERIKSA] Uji teks pada skrin telefon sebenar, bukan hanya di monitor.

### 2.3 Warna footage [DIPERIKSA]
- **Kekalkan warna asal penyampai.** Dalam projek sumber, beberapa grade kreatif (lebih vibrant, lebih moody,
  split-grade) dicuba dan **ditolak**: penyampai tenggelam dan warna kulit jadi tidak natural.
- Yang dibenarkan: penukaran teknikal (HDR→SDR), imbangan antara shot supaya sepadan, dan angkat muka secara lembut
  dengan tone curve.
- **[2027] Tiada lapisan warna di atas penyampai** (light leak, gradient, glow, dimming). Glow dan accent di belakang
  cut-out sahaja. Cut-out dibina daripada piksel sumber dengan tag BT.709 dan hanya dipaparkan bila ada sesuatu di
  belakang kepala.
- **[2027] HDR:** satu klip HLG dalam projek boleh menjadikan seluruh render HDR. Tukar semua klip HLG ke SDR BT.709
  dahulu, render dalam SDR, sahkan dengan ffprobe.
- Selepas render, bandingkan patch warna (dinding, kulit) antara footage asal dan fail akhir. Perbezaan kecil
  (beberapa nilai /255) boleh diterima.

---

## 3. Sistem typography

### 3.1 Peranan font [DIPERIKSA]

| Token | Guna untuk | Ciri |
|---|---|---|
| `[HEADING_FONT]` | Perkataan besar ("slam"), nombor besar, tajuk babak | Sans tebal / display, boleh dibaca pada saiz sangat besar |
| `[BODY_FONT]` | Sari kata, label, chip, teks kad | Sans jelas, banyak weight, baik pada saiz kecil |
| `[ACCENT_FONT]` *(pilihan)* | **Satu** perkataan aksen dalam tajuk, atau aside kecil | Kontras dengan heading (contoh serif italic atau skrip) |

- [DIPERIKSA] Hadkan kepada 2 keluarga font, maksimum 3 jika ada font aksen. Satu keluarga sahaja pun berkesan
  untuk gaya yang "bersih".
- [DIPERIKSA] Font aksen digunakan untuk **satu perkataan** dalam satu tajuk, bukan seluruh ayat.
- [CADANGAN] Contoh pasangan neutral yang lesennya mudah disahkan: **Montserrat** (heading) + **Noto Sans** (body),
  dengan **Playfair Display** italic atau **Dancing Script** sebagai aksen (semuanya SIL Open Font License 1.1; ini
  juga default dalam template skill). Anda tetap perlu membaca fail lesen font sebelum guna komersial.
- [DIPERIKSA] Jika font rujukan tidak dapat dikenal pasti daripada video, pilih padanan terdekat yang berlesen terbuka
  dan nyatakannya dalam README. Jangan dakwa ia font yang sama.

### 3.2 Hierarchy dan saiz (kanvas 1080 px lebar) [DIPERIKSA]

| Elemen | Saiz anggaran | Weight | Nota |
|---|---|---|---|
| Perkataan slam | 96–220 px | 800–900 | Auto-fit supaya lebar ≤ 880–960 px |
| Tajuk babak grafik | 55–70 px | 700–800 | Satu perkataan aksen dibenarkan |
| Sari kata / kapsyen | ~56–64 px | 700–800 | Lihat §3.4 |
| Label kad / chip | 28–40 px | 600–700 | |
| Teks minimum | ≥ 26 px | — | Apa-apa lebih kecil dianggap tidak boleh dibaca di telefon |

Untuk 16:9 (1920 px lebar), skala lebih kurang sama dari segi bacaan di skrin; semak pada saiz paparan sebenar.

### 3.3 Spacing dan had panjang [DIPERIKSA]
- Tracking sedikit ketat pada tajuk besar (sekitar −0.02 em) supaya perkataan tebal tidak longgar.
- Line height tajuk ~1.0–1.1; teks badan ~1.2–1.35. [CADANGAN]
- Setiap baris tajuk ≤ 880 px supaya zoom kamera tidak menolak teks keluar frame.
- **Ukur lebar perkataan menggunakan font sebenar yang sudah dimuatkan**, bukan anggaran. Anggaran menyebabkan jarak
  perkataan salah (perkataan melekat).
- Paksa pemisah baris secara manual untuk baris panjang; jangan biarkan wrap automatik menindih baris lain.
- Perkataan besar: 1–3 perkataan sahaja. Kapsyen: frasa pendek, bukan perenggan.

### 3.4 Sari kata [DIPERIKSA]
Dua mod, pilih ikut jenis video:

| Mod | Guna | Peraturan |
|---|---|---|
| **Kapsyen pendek** (video pendek bertenaga) | Reels / TikTok / Shorts | 1–3 perkataan (≤ ~16 aksara) setiap chunk; pecah pada tanda baca atau jeda > 0.35 s; muncul tepat pada permulaan perkataan |
| **Subtitle penuh** (tutorial, video panjang) | YouTube, pembelajaran | Maksimum 2 baris, ~19–42 aksara sebaris; satu baris VO setiap entri; eksport juga sebagai fail `.srt` |

- Kata kunci dalam `[ACCENT_COLOR]`. Pilihan: perkataan belum disebut dipaparkan pada ~35% opacity (gaya karaoke).
- Entrance pendek (pop kecil 0.86→1 atau blur-in). Jangan guna entrance yang sama pada setiap kapsyen berturutan.
- **Sembunyikan kapsyen** bila teks di skrin sudah menyebut perkataan yang sama (elak dua teks bersaing).
- Kapsyen sesuatu ayat **tamat tepat pada potongan**; jangan tumpah ke shot seterusnya.
- Ejaan standard di skrin walaupun sebutan atau ASR berbeza. Transkrip mentah boleh kekalkan sebutan asal.
- Perkataan kabur: jangan teka. Tamatkan chunk dengan "…" dan laporkan.

---

## 4. Sistem layout

### 4.1 Kanvas dan safe area

| Format | Kanvas | Kegunaan |
|---|---|---|
| Menegak | 1080×1920, 30 fps | Reels / TikTok / Shorts |
| Mendatar | 1920×1080, 30 fps | YouTube / tutorial |

[DIPERIKSA] Safe area untuk 9:16 (anggaran, kerana UI platform menutup tepi):
- Teks kritikal dalam **x ≈ 60–960** dan **y ≈ 250–1470** (bahagian bawah caption ≤ ~1470). [2027]
- Feed Facebook memotong 9:16 kepada **4:5 (y ≈ 285–1635)**; teks penting mesti muat di dalamnya juga. [2027]
- Elakkan teks penting di **rel butang kanan** (x > ~960, y ~1000–1700) dan **~400 px bawah**.
- [BELUM DISAHKAN] UI setiap platform berubah dari semasa ke semasa. Semak dengan tangkapan skrin platform semasa atau
  pratonton dalam app sebelum publish.
- [CADANGAN] Lukis overlay safe area (garisan berwarna terang) pada frame QC; jangan render dalam fail akhir.

### 4.2 Zon muka dan tangan [DIPERIKSA]
- Tandakan **zon larangan muka** untuk setiap video (koordinat muka dalam frame). Tiada teks atau kad di atas muka.
- [2027] Jejak muka dan dagu sepanjang video (bukan satu frame sahaja); kedudukan berubah bila penyampai bergerak
  atau kamera zoom. Beri jarak ≥ ~25 px antara kad/arc dan kotak muka.
- [2027] Jangan tutup logo klien, banner jenama atau skrin hasil dalam footage.
- Tandakan di mana tangan aktif bergerak. Kad boleh menutup tangan atau mikrofon, tetapi tidak semasa gerak isyarat
  penting.
- Satu titik fokus pada satu masa: penonton patut tahu sama ada perlu lihat muka, teks atau demo.

### 4.3 Keluarga layout [DIPERIKSA]
Pilih **maksimum 2 layout penerangan** dalam satu video dan beri setiap satu tugas yang jelas.

| Layout | Bila guna |
|---|---|
| **Muka penuh** (crop sedikit, contoh 1.1–1.2×, ambil dari ruang kosong atas kepala) | Soalan, punchline, emosi, refleksi |
| **Penyampai dalam kad kecil** di bawah, grafik di atas | Senarai, langkah, contoh |
| **Split mendatar** (grafik atas ~55%, penyampai bawah ~45%) | Langkah demi langkah dengan B-roll |
| **Penyampai cut-out** di satu sudut bawah, kad di atas | Tutorial dengan kad langkah |
| **Penyampai kabur + gelap**, grafik terapung di tengah | Momen ringkasan / peta jalan |
| **Grafik penuh** + VO sahaja | Babak tanpa penyampai, video motion sepenuhnya |
| **Chip kecil di sisi kepala** | Maklumat ringan, penyampai terus bercakap |

- Tukar layout **ikut makna** (soalan baharu, punchline, idea baharu), lebih kurang setiap 2–6 s.
- Kad penyampai kecil: sudut bulat, border nipis, isi latar mengikut warna dinding sebenar (sampel dari footage) supaya
  tepi footage bercantum lembut.
- Kad berpasangan sebelah-menyebelah: beri ruang supaya putaran atau overshoot tidak terpotong di tepi frame.

### 4.4 Grid dan alignment [CADANGAN]
- Guna margin tetap (contoh 60 px kiri/kanan) dan satu paksi tengah untuk tajuk.
- Jajar kad dalam grid 2 atau 3 lajur; beri jarak antara kad yang sama sepanjang video.
- Tajuk babak di bahagian atas panel grafik; kandungan di bawahnya; chip di bawah tajuk, bukan di atas gambar.

### 4.5 Kedudukan sari kata [DIPERIKSA]
- Muka penuh: **di bawah dagu** (dagu + ~40 px), tengah; tidak boleh menutup mulut. Kira daripada kedudukan dagu
  tertinggi dalam tempoh caption itu. [2027]
- Penyampai dalam kad kecil: betul-betul di atas kad.
- Babak grafik penuh: di bawah panel grafik, dalam safe area.
- Alternatif: perkataan sisi kiri/kanan pada paras mata, atau **di belakang kepala** dengan cut-out.
- Bila latar ialah UI/pentas di belakang penyampai cut-out, caption kekal di bawah dagu supaya tidak menutup UI. [2027]

### 4.6 B-roll dan on-screen text [DIPERIKSA]
- Preview semua B-roll dahulu; guna hanya yang berkait dengan ayat yang disebut.
- **Nisbah asal:** crop jenis "cover" sahaja, jangan regang.
- [2027] B-roll penuh skrin mengisi 100% frame dengan tilt perspektif kecil dan drift; satah cukup besar supaya tepi
  tidak kelihatan. Elak kad kecil di atas pentas gelap.
- [2027] Tutorial: langkah yang kelihatan di skrin diberi zoom + ring + tag, bukan dibina semula sebagai animasi.
- **Bisukan audio B-roll** melainkan audio itu sendiri ialah isi.
- Jangan guna bahagian klip yang ada kapsyen terbenam.
- Jangan letak teks di atas artwork produk (produk mesti kekal dikenali).
- Tukar fps B-roll ke fps projek. Jika memperlahankan klip, pastikan setiap frame output ada frame sumber (tiada
  frame berulang yang ketara).
- Label B-roll dengan jujur (lihat §10).

---

## 5. Sistem motion dan pacing

### 5.1 Prinsip asas [DIPERIKSA]
- **Sesuatu yang baharu berlaku setiap ~1–1.5 s** dalam iklan pendek (perkataan masuk, kad masuk, zoom, highlight).
  Tutorial boleh lebih perlahan, tetapi elakkan frame statik lama.
- **Tiada frame beku:** walaupun tiada grafik baharu, ada push perlahan (+3–4% sepanjang satu shot) atau drift kecil.
- **Setiap gerakan dicetuskan oleh perkataan.** Gerakan tanpa sebab terasa rawak.
- Dalam projek sumber, versi pertama dengan entrance perlahan (0.5–1.2 s), pegangan statik panjang dan transisi
  dissolve dianggap terlalu lambat. Versi yang diluluskan: entrance ~0.3–0.45 s, transisi ~0.3 s.

### 5.2 Timing asas [DIPERIKSA]

| Teknik | Timing permulaan | Bila guna |
|---|---|---|
| Entrance elemen | 0.3–0.45 s, easing keluar dengan sedikit overshoot | Kad, chip, tajuk |
| Pop | skala 0.4–0.6 → 1, 0.28–0.32 s, blur 10→0 px | Chip, ikon, tanda ✓ |
| Punch-in pada kata penekanan | +10–20% dalam 0.10–0.12 s, lepas dalam 0.25–0.35 s | 2–3 perkataan terkuat setiap babak |
| Slow push | +3–4% sepanjang satu shot | Sentiasa, supaya frame hidup |
| Zoom-through (transisi) | ~0.3 s; babak keluar menolak melepasi kamera, babak masuk mendarat dari 1.14× + blur | Tukar babak grafik |
| Shake | 8–14 px, ≤ 0.3–0.4 s | Nombor mendarat, slam, perkataan frustrasi |
| Flash (screen blend) | naik 0.04 s, turun ~0.22 s, amplitud 0.2–0.55 | Frame pertama, punchline, perubahan bahagian besar |
| Exit | 0.1–0.15 s | Keluar mesti lebih cepat daripada masuk |

> **[2027] Kamera tenang:** dalam 9:16 dan 1:1, gantikan punch-in snap dan shake dengan glide `sine.inOut`
> (~0.8 s), separuhkan julat zoom, dan kekalkan y mata pada kedudukan yang sama ketika zoom. Punch-in dan shake di
> atas hanya untuk video yang diminta "punchy". Kelajuan zoom ikut emosi ayat.

### 5.3 Easing [DIPERIKSA]
- **Snap** (cepat masuk, perlahan berhenti) untuk punch-in.
- **Back / overshoot** untuk pop dan kad mendarat.
- **Ease-in-out** untuk tukar layout dan pan kamera.
- **Motion blur berkadar dengan kelajuan** untuk objek yang terbang atau whip.

### 5.4 Emphasis [DIPERIKSA]
- **Kekurangan menjadikan penekanan kuat.** Titik mula yang diperiksa:
  - Slam perkataan besar: 3–5 setiap video (maksimum satu setiap beat muka penuh).
  - Flash: ≤ 6 setiap video.
  - Kesan glitch / RGB split: ≤ 6 momen.
- Satu bentuk penekanan untuk keseluruhan video (contoh: kotak `[ACCENT_COLOR]` *atau* garis bawah), bukan
  bercampur-campur.
- Penanda "✓" untuk "siap / betul" ialah penanda editorial; jangan jadikan ia seolah-olah jaminan automatik.

### 5.5 Transisi [DIPERIKSA]
Pilih **2–3 keluarga transisi** untuk satu video, bukan semua. [2027] Elak flash putih dan transisi bentuk kotak
yang nampak murah; slide bersih, blur-in dan hard cut paling selamat:
- Hard cut (paling kerap, terutamanya antara layout muka penuh dan grafik)
- Zoom-through / zoom-blur push
- Whip pan dengan motion blur
- Shape wipe (iris bulat atau segi empat bulat)
- Light-leak sweep (untuk bahagian lebih lembut)
- Flash (untuk perubahan besar)
- Transisi dibawa objek: kad berubah menjadi kad lain, kad terbalik (flip), bulatan menjadi skrin telefon
- Match cut pada gerak isyarat (tangan menyapu → grafik bergerak arah sama)

Pelajaran teknikal daripada audit potongan dalam projek sumber:
- **Kuantumkan setiap babak dan klip kepada integer frame yang sama.** Pembundaran berbeza menghasilkan satu frame hitam.
- **Jangan mulakan babak grafik dengan opacity 0.** Ramp dari 0 menghasilkan 3–5 frame "pentas kosong" gelap. Babak
  patut legap dari frame pertama, dengan elemen pertama sudah separuh masuk pada frame potongan.
- **Shot keluar jangan berhenti mati.** Tolak +6–12% dengan sedikit blur dalam 0.12 s terakhir supaya ia menyerahkan
  gerakan kepada babak seterusnya.
- **Elemen yang meluncur masuk** tidak perlu datang dari luar frame sepenuhnya; mulakan ia kelihatan dari frame pertama.

### 5.6 Hook (2–10 s pertama) [DIPERIKSA]
- Kandungan bermula dari **frame 0**: perkataan topik (1–2 perkataan) sudah ada, muzik sudah berjalan.
- Punch-in atau zoom snap pada 2 kata kunci awal.
- Grafik pertama mendarat pada kata nama utama yang pertama.
- Menu mekanik hook (pilih satu yang sesuai kandungan):
  - Frame mengecil berperingkat atas latar gelap, grafik mengisi ruang kosong.
  - Whip-zoom ke muka + satu perkataan besar, kemudian kembali.
  - Split screen: masalah di atas, penyampai di bawah; bercantum pada jawapan.
  - Freeze frame pertama + soalan, kemudian main pada perkataan tekanan pertama.
  - Montaj 3–4 kad grafik pantas (~0.3 s setiap satu) sebelum penyampai muncul.
  - Pembilang nombor laju (~0.3 s) dengan tick, shake bila mendarat.

### 5.7 Elak ulangan [DIPERIKSA]
- Simpan **log video**: setiap video satu entri (tarikh, topik, hook, layout, transisi, metafora, CTA, tempo muzik,
  perubahan diminta).
- Baca log sebelum merancang. Jangan ulang hook, layout penerangan atau layout CTA video sebelumnya melainkan kandungan
  benar-benar memerlukannya; jika diulang, ubah arah, timing atau grafiknya.
- Identiti brand (warna, font, satu bentuk penekanan) kekal; **koreografi berubah setiap video**.

### 5.8 Kandungan → idea visual [DIPERIKSA]

| Apa yang disebut | Idea visual |
|---|---|
| Dakwaan besar / nombor | Pembilang pantas + shake, cop di atas grid, meter mengisi |
| Beberapa contoh | Kad kipas yang mendarat satu per perkataan; yang terakhir zoom |
| N peringkat / mekanisme | Corong, tangga, garis masa; lapisan diisi ikut perkataan |
| Sumber / saluran | Chip → garisan putus-putus dengan titik bergerak → objek tengah |
| A lawan B | Dua kad tinggi sebelah-menyebelah; setiap satu highlight pada perkataannya |
| Langkah tindakan | Kad baris bernombor dengan tick |
| UI / alat | Tetingkap mock + penunjuk tetikus + maklum balas (toast) |
| "Tengok betul-betul" | Zoom ke satu panel dalam grid, atau pan ke detail yang disebut |
| "Sekarang jadikan ia…" | Bentuk berubah (bulatan → skrin) dengan video di dalam |
| "Siap / okay" | Cincin dilukis → tanda ✓ → sedikit confetti |
| Metafora ("macam X") | Metafora itu sendiri, diringkaskan secara grafik |
| Soalan kepada penonton | Muka penuh + slam soalan dalam kotak accent |

### 5.9 End card [DIPERIKSA]
> **[2027]** Untuk iklan talking-head VGC, default ialah **tamat pada muka penyampai** dengan satu caption tenang
> di bawah dagu, tanpa end card atau butang CTA, melainkan diminta. Peraturan di bawah untuk video yang memang
> memerlukan end card.

- Mula **~0.1 s selepas perkataan terakhir**; jangan tutup perkataan terakhir.
- Tahan **≥ 2–3.5 s**; teks CTA mesti boleh dibaca sekurang-kurangnya 3 s.
- Teks CTA ditulis **tepat seperti diberi** oleh pemilik; tiada tambahan tawaran, pautan atau janji.
- Pilihan latar: frame akhir dibekukan + kabur + digelapkan dengan push perlahan, atau latar grafik brand.

---

## 6. Sistem audio

### 6.1 Dialog penyampai [2027]
- **Suara asal penyampai tidak dijana semula, dan secara default tidak diproses langsung.** Tiada denoise, EQ,
  kompresi atau limiter; hanya satu gain linear ke puncak ~−1 dBFS. Pemprosesan pernah memecahkan suara yang
  sebenarnya bersih. Semak polariti L/R.
- Rantaian pembersihan di bawah hanya digunakan jika student minta dan sudah dengar perbandingan A/B.
- Imbangkan tahap setiap shot dahulu supaya julat antara klip kecil (dalam projek sumber: daripada ~5 dB kepada < 1 dB).
- Rantaian pembersihan (titik mula, ubah ikut rakaman):

  | Langkah | Titik mula |
  |---|---|
  | De-clip (jika ada clipping) | — |
  | High-pass | 70–85 Hz |
  | Denoise ringan | Jangan berlebihan; suara jadi robotik |
  | Potong "mud" | −2 hingga −2.5 dB sekitar 240–250 Hz |
  | Presence | +2.5 dB sekitar 3.2–3.4 kHz |
  | Air (pilihan) | +1 hingga +1.5 dB shelf ~9 kHz |
  | De-ess | Sederhana |
  | Kompresi | ~3:1, attack cepat, release sederhana |
  | Loudness suara | ~−16 LUFS |

- **Pampas kependaman rantaian.** Penapis audio boleh melambatkan suara (projek sumber mengukur ~25 ms). Ukur dengan
  korelasi envelope suara asal lawan suara diproses, dan anjakkan semula supaya bibir sepadan.

### 6.2 Voice-over (jika guna VO) [DIPERIKSA]
- Kunci skrip dahulu. Satu baris skrip = satu unit rakaman / penjanaan.
- **Jana atau rakam baris demi baris**, bukan satu take panjang. Satu take panjang dengan senyap disisipkan di dalamnya
  menghasilkan penyampaian yang tersekat.
- Jika guna TTS: beri baris sebelum dan selepas sebagai konteks supaya intonasi bersambung; jana 2 variasi setiap baris
  dan pilih yang paling lancar (tiada jeda di tengah baris, tiada perkataan meleret).
- **Jangan potong di dalam perkataan.** Cantum hanya pada senyap semula jadi di hujung setiap chunk.
- Jeda antara baris (titik mula): ~0.24–0.28 s dalam babak yang sama, ~0.45–0.5 s pada perubahan babak, lead-in ~0.2–0.3 s.
- Ejaan khas untuk sebutan TTS (contoh nombor atau istilah asing) disimpan dalam jadual berasingan; teks skrin dan
  sari kata kekal ejaan asal.
- Semak: teks alignment VO mesti sama dengan skrip terkunci, perkataan demi perkataan.

### 6.3 Muzik [DIPERIKSA]
- Sumber muzik mesti mempunyai hak yang jelas: muzik ciptaan sendiri, track berlesen, atau output alat penjana muzik
  yang terma komersialnya telah anda sahkan. Projek sumber menggunakan muzik yang disintesis dengan kod (tiada sampel
  luar) dan, dalam satu projek, track dari alat penjana muzik AI yang lesennya **belum disahkan**.
- Pilih tempo ikut tenaga: kira-kira 90–100 BPM untuk tutorial tenang, 116–132 untuk tutorial/iklan sederhana,
  140–150 (atau half-time) untuk iklan bertenaga.
- **Struktur muzik ikut makna, bukan sebaliknya:**
  - Downbeat atau "drop" pada kata kunci hook atau bahagian yang membawa nilai.
  - Potongan besar jatuh tepat pada beat.
  - **Beat-stop** (senyap sekejap) sebelum punchline, masuk semula pada frasa kunci seterusnya.
  - Breakdown di bawah soalan reflektif; build sebelum pendedahan.
  - Resolve / hit akhir pada end card.
- Tukar tempo, key dan groove untuk setiap video supaya siri tidak berbunyi sama.

### 6.4 SFX [DIPERIKSA]
- **Satu SFX untuk satu peristiwa visual.** Tiada SFX pada setiap perkataan.
- [2027] Guna sampel pustaka berlesen yang sebenar jika ada. Whoosh paling banyak ~4 seminit, hanya untuk chapter
  card atau perubahan besar; selebihnya klik, pop, tick, thud. Jenis sama tidak lebih dua kali berturut-turut.
- [2027] Video jualan / authority: tiada chime, sparkle atau bunyi "comel".
- Pemetaan asas: whoosh = gerakan pantas / potongan; pop = elemen masuk; tick = item senarai / highlight;
  tap/click = tekanan UI; impact = slam / punchline; ding/chime = ✓ atau logo; riser = masuk ke potongan besar;
  glitch kecil = gangguan corak.
- Letak SFX dalam **jeda antara frasa** bila boleh, bukan di atas perkataan penting.
- **Jangan letak riser atau impact di bawah perkataan terakhir** — ia menenggelamkan perkataan itu.

### 6.5 Ducking [DIPERIKSA]
- Ducking dipacu oleh **envelope suara** (bukan keyframe manual): bila suara aktif, muzik turun.
- Titik mula: muzik **−6 hingga −9 dB** di bawah suara semasa bercakap, menjadikan muzik kira-kira **13–16 dB** di
  bawah suara. [2027] Julat yang diterima dalam projek VGC: 11–20 dB; terlalu rendah (~19–20 dB pada track perlahan)
  pernah dikomen "tak dengar". SFX diduck ~−3 dB.
- Semasa end card tanpa suara, muzik boleh dinaikkan semula (contoh +6–7 dB).
- Semasa klip dengan audionya sendiri dimainkan (contoh video contoh), muzik hampir senyap.
- Jika muzik ada transient yang menenggelamkan perkataan: buat **"poket suara" multiband** (turunkan muzik lagi dalam
  julat ~0.9–9 kHz hanya semasa bercakap). Kes sebenar dalam projek sumber: satu perkataan didengar salah oleh ASR
  sehingga poket ini ditambah.

### 6.6 Master [DIPERIKSA]
- Loudness bersepadu **−14 LUFS**, true peak **≤ −1.5 dBTP**.
- Guna loudnorm **dua laluan** (ukur dahulu, kemudian gunakan nilai terukur) supaya linear, diikuti limiter.
- Fade ekor ~300 ms pada hujung.

### 6.7 Semakan kejelasan suara [DIPERIKSA]
- **Transkrip semula mix akhir** dengan ASR dan bandingkan dengan transkrip asal / skrip. Perbezaan yang bukan sekadar
  ejaan menandakan masalah mix.
- **Sync:** korelasi silang suara master lawan mix akhir; lag sasaran 0 ms (beberapa ms daripada encoder AAC boleh diterima).
- **Senyap terpanjang** dalam mix (< −50 dB) sepatutnya < ~0.35 s untuk iklan pendek.
- Ukur: LUFS, true peak, tiada clipping.
- **Pas dengar manusia wajib.** Ukuran tidak menggantikan telinga. Dengar khususnya baris terakhir, istilah asing dan
  baris yang sangat pendek.

---

## 7. Setup teknikal

### 7.1 Tools [2027]

Framework edisi ini ialah **HyperFrames** (HTML/CSS/JS + GSAP dirender ke MP4 oleh Chromium). Remotion dalam nota
lama ialah konteks projek terdahulu sahaja. Jumlah komponen di bawah ialah struktur modul VGC; sahkan setiap satu
dengan semakan versi sebenar, jangan anggap sudah dipasang.

**Core Setup (14 komponen):** cukup untuk edit footage, sari kata automatik, motion 2D dan render MP4.

| # | Komponen | Fungsi |
|---|---|---|
| 1 | **Node.js + npm/npx** (≥ 22.19) | Menjalankan HyperFrames. Installer lama yang jatuh ke Node 20 tidak cukup. |
| 2 | **FFmpeg** | Probe, potong, HDR→SDR, proxy, contact sheet, loudness, mux dan encode akhir |
| 3 | **HyperFrames** | Komposisi, animasi dan render video |
| 4 | **Chromium** | Browser headless yang merender frame |
| 5 | **Python 3 + pip** | Skrip automasi |
| 6 | **NumPy** | Envelope tenaga audio, pengukuran |
| 7 | **SciPy** | Penapis audio dalam skrip |
| 8 | **Pillow** | Contact sheet, imej, sampel warna |
| 9 | **OpenCV** | Analisis frame, pengesanan shot, jejak muka (asas) |
| 10 | **Faster Whisper** | Transkrip peringkat perkataan (model large-v3 untuk BM; muat turun besar, perlukan network) |
| 11 | **SoundFile** | Baca/tulis audio untuk analisis |
| 12 | **pypdf** | Slide/PDF sebagai B-roll |
| 13 | **Matplotlib** | Carta statik, plot sync |
| 14 | **GSAP** | Library animasi JavaScript dalam komposisi (dimuatkan oleh projek, bukan aplikasi berasingan) |

**Advanced Setup (18 = Core + 4):** naik taraf daripada Core, bukan pemasangan wajib berasingan. Tiada Blender.

| # | Komponen | Guna bila |
|---|---|---|
| 15 | **Three.js** | 3D sebenar: objek, kamera, pencahayaan, kedalaman |
| 16 | **Lottie** | Ikon dan ilustrasi vektor beranimasi |
| 17 | **D3.js** | Carta dan data yang bergerak |
| 18 | **MediaPipe / segmentasi** | Mask orang, teks di belakang kepala, tukar latar |

Optional (bukan sebahagian kiraan 18): perkhidmatan TTS (contoh ElevenLabs), sumber muzik/SFX berlesen, `yt-dlp`
untuk memuat turun reference bagi kajian, `rembg` sebagai alternatif cut-out (pada Mac, paksa provider CPU jika
CoreML tergantung).

**Peraturan pemasangan:** semak versi dahulu, pasang hanya yang tiada, laporkan kegagalan dengan jelas, dan jangan
dakwa setup siap jika semakan wajib gagal. Dalam environment cloud, aktifkan akses network penuh sebelum memuat turun
model Whisper. GitHub menyimpan projek; ia tidak merender video.

### 7.2 Belum disahkan (semak sendiri sebelum guna komersial)
- [BELUM DISAHKAN] **Lesen Remotion (hanya jika masih guna Remotion):** menurut nota projek sumber, percuma untuk individu dan syarikat kecil (≤ 3 orang),
  syarikat lebih besar perlukan lesen syarikat. Semak terma semasa di laman rasmi Remotion untuk situasi anda.
- [BELUM DISAHKAN] **Hak komersial TTS** bergantung pada pelan akaun. Suara klon hanya boleh dibuat daripada suara
  anda sendiri atau dengan kebenaran bertulis pemilik suara.
- [BELUM DISAHKAN] **Terma output alat penjana muzik AI**, terutamanya pelan percuma.
- [BELUM DISAHKAN] **Lesen setiap font** yang anda pilih.
- [BELUM DISAHKAN] Masa render dan keperluan RAM/GPU pada komputer anda. Projek sumber dirender pada satu Mac; prestasi
  pada Windows/Linux tidak diuji.
- [BELUM DISAHKAN] Kelakuan fail dalam app platform (TikTok/Instagram/YouTube) — projek sumber tidak menguji dalam app.

### 7.3 Format input [DIPERIKSA]
- Footage penyampai: 1080×1920 (menegak) atau 1920×1080, 30 fps disyorkan. 4K boleh, tetapi buat proxy untuk kerja.
- **Footage telefon HDR (HLG 10-bit)** mesti ditukar ke SDR BT.709 sebelum digunakan dalam alat berasaskan browser.
  [2027] Pada Mac, `avconvert -s in.mov -p Preset1920x1080 -o out.mov` kemudian re-encode ffmpeg `fps=30` bertag BT.709
  paling hampir dengan rupa di iPhone; tone-map manual boleh membuatkan kulit dan baju putih terlebih dedah.
  Penukaran terus tanpa tone-mapping menyebabkan highlight pecah; tone-map "hable" sahaja boleh kelihatan mendatar,
  jadi tambah sedikit contrast/saturation dan semak dengan mata. Contoh titik mula:
  ```bash
  ffmpeg -i input_hlg.mov -vf "zscale=t=linear:npl=160,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" -c:v libx264 -crf 14 -g 10 output_sdr.mp4
  ```
- **Proxy untuk scrub pantas:** H.264 dengan GOP pendek (contoh `-g 10`) supaya seek dalam preview laju.
- B-roll: tukar ke fps projek; bisukan audio.
- Gambar: PNG untuk grafik dengan ketelusan, JPG untuk foto.
- Cut-out beralfa: WebM VP9 dengan saluran alfa (`yuva420p`), dibina dengan `alphamerge` terus daripada Y/U/V sumber
  dan ditag BT.709, supaya warna sama dengan footage asal. [2027]

### 7.4 Tetapan export [DIPERIKSA]

| Parameter | Nilai |
|---|---|
| Resolusi | 1080×1920 (atau 1920×1080) |
| Frame rate | 30 fps **CFR** |
| Video codec | H.264 High profile, `yuv420p` |
| Kualiti | CRF 14–16, preset `slow` |
| Warna | BT.709, julat TV, **ditag** (primaries, transfer, matrix) |
| Keyframe | GOP ~60 (2 s) |
| Audio | AAC-LC, 48 kHz, stereo, 256–320 kb/s |
| Loudness | −14 LUFS, ≤ −1.5 dBTP |
| Kontena | MP4 dengan `+faststart` |

Contoh mux (video tanpa audio + audio master):
```bash
ffmpeg -i video_muted.mp4 -i mix_master.wav -map 0:v:0 -map 1:a:0 \
  -vf format=yuv420p -c:v libx264 -profile:v high -preset slow -crf 16 -r 30 -g 60 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
  -c:a aac -b:a 256k -ar 48000 -ac 2 -shortest -movflags +faststart final.mp4
```
Nota [DIPERIKSA]: sesetengah renderer mengeluarkan video julat penuh BT.601; tukar ke BT.709 julat TV semasa mux dan
bandingkan warna dengan footage asal.

### 7.5 Struktur folder projek [CADANGAN]
```
<nama_projek>/
  source/          projek boleh edit (babak, fail masa, tema)
    public/        aset yang disalin masuk (salinan, bukan fail asal)
    scripts/       audio, prep footage, finalize, QC
  vo/              skrip terkunci + take VO
  qc/              contact sheet, frame semakan
  archive/         versi lama
  <nama>_Final.mp4
  README.md        aset digunakan, andaian, semakan tidak dijalankan
```
- Fail tema tunggal menyimpan token warna, font, safe area dan geometri layout.
- Fail masa tunggal menyimpan anchor perkataan.
- Jangan simpan kunci API dalam folder projek; guna keychain atau pembolehubah persekitaran.
- Nama komposisi dalam Remotion tidak boleh mengandungi `_`; guna `-`. [DIPERIKSA]

---

## 8. Input daripada student
Lihat [Template Input Student](#student-input-template). Ringkasnya: token brand (warna, font berlesen, logo),
footage dan skrip, senarai istilah untuk transkrip, aset dengan bukti hak, sumber suara dan muzik, teks CTA tepat,
senarai larangan, platform dan durasi sasaran.

## 9. Quality control
Lihat [Quality Checklist](#quality-checklist).

---

## 10. Kejujuran visual [DIPERIKSA]
Peraturan ini sebahagian daripada sistem, bukan pilihan gaya:
- **Label apa sahaja yang bukan rakaman sebenar:** "Contoh", "Visual contoh", "Contoh input", "Ilustrasi konsep",
  "Contoh visual AI", "Paparan contoh".
- UI alat yang dibina semula mesti dilabel sebagai demonstrasi; nama alat dalam teks sahaja, tanpa logo rasmi.
- **Jangan reka nombor** (tontonan, jualan, harga, peratus). Guna anak panah atau perkataan umum.
- Jangan reka testimoni, perbualan, butiran ahli atau keadaan UI yang app sebenar tidak boleh hasilkan.
- Kekalkan dakwaan dalam konteks penyampai.
- Tangkapan skrin: ambil daripada **salinan tempatan** app, jangan ubah app langsung, jangan hantar borang, jangan
  ubah keadaan akaun. Semak tangkapan skrin untuk harga, komisen, pautan akses peribadi dan jenama pihak ketiga
  sebelum guna.
- Logo platform dipaparkan sebagai chip teks, bukan logo tanda dagangan.
- Jangan benamkan footage, suara, muzik atau branding daripada video rujukan.
- Jangan dakwa hasil "100% sama" dengan rujukan; nyatakan apa yang dipadankan dan apa yang berbeza.

---

## 11. Bahagian yang sengaja ditinggalkan
Kategori berikut wujud dalam projek sumber tetapi terlalu berkait dengan identiti brand asal untuk dipisahkan dengan
yakin. Hanya kategorinya dinyatakan:
- Palet warna sebenar dan kod warnanya.
- Gabungan font sebenar dan rawatan teks tandatangan (gabungan kesan teks tertentu yang membentuk "look" brand).
- Resipi grade tandatangan untuk satu gaya tertentu.
- Geometri layout tepat (koordinat, saiz dan jejari kad penyampai) bagi gaya yang dinamakan.
- Kombinasi lengkap hook + layout + transisi + CTA bagi setiap gaya yang dinamakan.
- Teks CTA, tagline, struktur end card dan elemen logo.
- Tetapan suara klon dan konfigurasi akaun perkhidmatan suara/muzik.
- Kandungan skrip, istilah bisnes, contoh produk dan aset B-roll asal.
- Maklum balas pelanggan/pemilik mengenai video tertentu (hanya pelajaran umum yang dipindahkan).
- Kod projek asal. Kit sumber terdahulu mempunyai skill optional dengan template yang **ditulis semula dan dibersihkan**: warna dan font
  dibaca dari `brand.json` (default neutral), babak ialah demo rekaan, dan tiada skrip, transkrip, aset atau suara asal.

---

<a id="quality-checklist"></a>

# Bahagian 3: Quality Checklist

# Nota penggunaan merentas platform

Ini bahan rujukan untuk plan dan review, bukan skill install. Arahan teknikal hanya dilaksanakan jika tools, akses dan izin tersedia. Label [DIPERIKSA] di bawah merujuk kepada dakwaan projek sumber, bukan pengesahan ujian project student ini. Jangan tanda QC lulus tanpa bukti. Untuk setup, ikut arahan dalam VGC Prompt Vault; bahan ini tidak menggantikan Project Instructions.

# Quality Control Checklist

Semak **fail export akhir**, bukan fail kerja. Tanda setiap item. Jika sesuatu semakan tidak dapat dijalankan,
tulis sebabnya dalam README serahan.

Nilai sasaran di bawah ialah titik mula daripada [Editing System](#editing-system); ubah jika platform anda
memerlukan nilai lain.

---

## 0. Storyboard dan kelulusan sebelum render

- [ ] Gambar storyboard bernombor meliputi semua scene/beat, dengan masa dan dialog/VO berkaitan.
- [ ] Gambar sebenar sudah ditunjukkan kepada student; bukan jadual atau penerangan teks sahaja.
- [ ] Student sudah meluluskan versi storyboard terkini dengan “ok storyboard” atau pengesahan jelas yang setara.
- [ ] Pembetulan frame sudah ditunjukkan semula dan diluluskan; tiada isu visual yang masih menunggu keputusan.
- [ ] Versi storyboard dan rekod kelulusan disimpan bersama projek sebelum render preview video.
- [ ] Semakan motion, pacing, lip-sync dan audio dijalankan pada video selepas render, bukan dianggap lulus melalui gambar statik.

## 0b. Cut & trim [2027]

- [ ] Cut list (senyap, filler, ayat berulang, retake) sudah ditunjuk dan diluluskan sebelum memotong.
- [ ] Take terakhir yang lengkap dipilih untuk setiap retake, atau sebab memilih take lain ditulis.
- [ ] Titik potong daripada envelope tenaga, bukan timestamp ASR; tiada serpihan perkataan pada mana-mana potongan.
- [ ] Jeda antara ayat ikut sasaran (~0.2 s iklan, ~0.3–0.4 s tutorial); jeda penekanan sengaja dikekalkan.
- [ ] Suara tidak dipercepatkan atau diubah pitch.
- [ ] Transkrip semula selepas potong: tiada ayat berulang tertinggal, maksud claim tidak berubah.

## 0c. Copy DNA [2027] (jika ada reference)

- [ ] `DNA_REPORT.md` meliputi editing, motion, audio dan 2D lawan 3D.
- [ ] Jadual komponen (ada / tiada / versi) sudah ditunjuk; komponen yang tiada dipasang dengan izin atau alternatif dilabel.
- [ ] Helaian banding reference lawan storyboard pada 3–4 beat sudah disemak.
- [ ] Tiada kesan 2D yang didakwa sebagai 3D.

## 1. Teks

- [ ] Setiap perkataan di skrin dieja betul dan sama dengan skrip / transkrip yang diluluskan.
- [ ] Istilah dan nama produk anda dieja secara standard (bukan ejaan ASR).
- [ ] Teks CTA sama **huruf demi huruf** dengan yang diberi.
- [ ] Tiada teks placeholder tertinggal (`[...]`, `TODO`, "Lorem", "NAMA BRAND", "Label Butang", "(gantikan)").
- [ ] Tiada perkataan melekat atau bertindih semasa entrance (semak frame tengah-entrance setiap tajuk).
- [ ] Tiada baris tajuk terkeluar frame, termasuk semasa zoom kamera.
- [ ] Tiada teks < 26 px (kanvas 1080 lebar).
- [ ] Sari kata: maksimum 1–3 perkataan (mod pendek) atau 2 baris (mod subtitle).
- [ ] Sari kata tidak tumpah ke shot seterusnya.
- [ ] Sari kata disembunyikan bila teks skrin sudah menyebut perkataan yang sama.
- [ ] Perkataan kabur tidak diteka; ia sudah disahkan atau ditanda.
- [ ] Contrast teks mencukupi atas latar, kad dan footage.
- [ ] Fail `.srt` (jika ada) sepadan dengan teks yang dipaparkan.

## 2. Visual

- [ ] Contact sheet keseluruhan video (setiap 0.5–1.5 s) sudah disemak.
- [ ] Jalur frame di setiap potongan (±0.3 s) sudah disemak.
- [ ] Tiada frame hitam.
- [ ] Tiada frame "pentas kosong" pada awal babak grafik.
- [ ] Tiada bahagian beku tanpa sebab (> ~0.6 s tanpa sebarang gerakan).
- [ ] Teks kritikal dalam safe area (9:16: x ≈ 60–960, y ≈ 250–1500).
- [ ] Rel butang kanan dan ~400 px bawah bebas daripada teks penting.
- [ ] Tiada teks atau kad menutup muka atau mulut; caption di bawah dagu atau di belakang kepala. [2027]
- [ ] Teks muat dalam crop 4:5 Facebook (y ≈ 285–1635). [2027]
- [ ] Zoom berpaksi pada mata; y mata tetap; tiada snap/shake dalam 9:16 atau 1:1 melainkan diminta. [2027]
- [ ] Tiada overlay warna, scrim atau vignette di atas penyampai; cut-out sama warna dengan footage. [2027]
- [ ] Tiada elemen bertindih atau label lari, termasuk pada frame tengah-tween. [2027]
- [ ] Sampel 4 fps: tiada pentas kosong/gelap lebih 1 s. [2027]
- [ ] Kunci API, token, signed URL, e-mel, nama klien dan maklumat peribadi dikaburkan. [2027]
- [ ] Logo klien dan skrin hasil dalam footage tidak ditutup. [2027]
- [ ] Satu titik fokus pada satu masa.
- [ ] B-roll pada nisbah asal (tiada regangan), audio B-roll dibisukan.
- [ ] Tiada kapsyen terbenam daripada klip sumber.
- [ ] Produk tidak ditutup teks dan kekal dikenali.
- [ ] Warna penyampai natural; bandingkan patch kulit/dinding dengan footage asal.
- [ ] Tiada aset salah (gambar/klip tertukar, label tidak sepadan dengan isi).
- [ ] Imej/klip tidak hilang (tiada frame "media missing").
- [ ] Placeholder demo (penyampai kelabu, logo placeholder, "Aset contoh") sudah diganti.
- [ ] Overshoot entrance tidak terpotong di tepi frame.

## 3. Motion dan pacing

- [ ] 10 s pertama padat: kandungan dari frame 0, muzik sudah berjalan.
- [ ] Sesuatu yang baharu berlaku kira-kira setiap 1–1.5 s (iklan) atau tiada frame statik panjang (tutorial).
- [ ] Setiap gerakan dicetuskan oleh perkataan yang berkaitan.
- [ ] Slam ≤ 3–5, flash ≤ 6, glitch/RGB ≤ 6 momen.
- [ ] Tidak lebih daripada 2–3 keluarga transisi.
- [ ] Entrance tidak sama berturut-turut pada kapsyen.
- [ ] End card bermula selepas perkataan terakhir dan ditahan ≥ 2–3.5 s.

## 4. Audio

- [ ] **Pas dengar manusia** dengan fon kepala **dan** speaker telefon.
- [ ] Transkrip semula mix akhir sepadan dengan skrip / transkrip asal (perbezaan hanya ejaan).
- [ ] Sync bibir: lag suara master lawan mix akhir ≈ 0 ms; kependaman rantaian sudah dipampas.
- [ ] Tahap suara sekata antara shot.
- [ ] Tiada klik, pop, clipping atau hum.
- [ ] Suara asal tidak diproses (hanya gain linear) melainkan student meluluskan pemprosesan. [2027]
- [ ] Whoosh ≤ ~4 seminit; SFX sama tidak lebih dua kali berturut-turut. [2027]
- [ ] Tiada potongan di tengah perkataan.
- [ ] Senyap terpanjang < ~0.35 s (iklan pendek).
- [ ] Muzik di bawah suara (~13–16 dB) dan diduck semasa bercakap.
- [ ] Tiada muzik atau SFX menenggelamkan kata kunci.
- [ ] Tiada riser atau impact di bawah perkataan terakhir.
- [ ] Satu SFX untuk satu peristiwa visual; tiada SFX berlebihan.
- [ ] Loudness bersepadu −14 LUFS (±0.5).
- [ ] True peak ≤ −1.5 dBTP.
- [ ] Ekor audio di-fade, tiada potongan mengejut.

## 5. Konsistensi

- [ ] Hanya token warna brand digunakan; `[ACCENT_COLOR]` untuk penekanan sahaja.
- [ ] Hanya font yang disenaraikan digunakan, dengan weight yang konsisten.
- [ ] Satu bentuk penekanan sepanjang video.
- [ ] Kedudukan sari kata konsisten dalam setiap jenis layout.
- [ ] Maksimum 2 layout penerangan, setiap satu dengan tugas jelas.
- [ ] Label "Contoh" konsisten dari segi gaya dan bahasa.
- [ ] Log video sudah dibaca; hook, layout dan CTA tidak mengulang video sebelumnya tanpa sebab.

## 6. Kejujuran dan hak

- [ ] Semua visual rekaan, contoh atau UI bina semula dilabel.
- [ ] Tiada nombor rekaan (tontonan, jualan, harga, peratus).
- [ ] Tiada testimoni, perbualan atau keadaan UI rekaan.
- [ ] Tiada harga, pautan, QR atau dakwaan yang dilarang dalam template input.
- [ ] Tangkapan skrin bebas daripada maklumat peribadi, komisen, pautan akses dan jenama pihak ketiga yang tidak dibenarkan.
- [ ] Tiada footage, suara, muzik atau branding daripada video rujukan.
- [ ] Lesen font, muzik, SFX, TTS dan alat render sudah disahkan (atau ditanda "belum disahkan" dalam README).
- [ ] Kebenaran penyampai / pemilik suara ada.

## 7. Hasil export

- [ ] Resolusi betul (1080×1920 atau 1920×1080).
- [ ] 30 fps CFR; bilangan frame dan durasi seperti dijangka.
- [ ] H.264 High, `yuv420p`.
- [ ] Warna BT.709, julat TV, ditag.
- [ ] AAC-LC 48 kHz stereo, 256–320 kb/s.
- [ ] `+faststart` (fail boleh dimainkan sebelum dimuat turun penuh).
- [ ] Fail video yang dimux ialah render **terbaru** (semak log render dan masa fail).
- [ ] Fail dimainkan dengan betul pada telefon dan komputer.
- [ ] [Belum disahkan dalam sistem ini] Pratonton dalam app platform sebelum publish.

## 8. Serahan

- [ ] MP4 akhir dengan nama fail yang jelas dan bernombor versi.
- [ ] Audio master berasingan.
- [ ] Fail `.srt` (jika berkaitan).
- [ ] Folder projek boleh edit.
- [ ] Folder QC (contact sheet, frame potongan).
- [ ] README: aset yang digunakan dan sumbernya, andaian, perbezaan daripada rujukan, semakan yang tidak dijalankan.
- [ ] Versi lama diarkibkan, tidak ditulis ganti.
- [ ] Entri baharu ditambah dalam log video.
- [ ] Tiada kunci API, token atau maklumat akaun dalam folder serahan.

---

<a id="student-input-template"></a>

# Bahagian 4: Template Input Student

# Nota penggunaan merentas platform

Ini bahan rujukan untuk plan dan review, bukan skill install. Arahan teknikal hanya dilaksanakan jika tools, akses dan izin tersedia. Label [DIPERIKSA] di bawah merujuk kepada dakwaan projek sumber, bukan pengesahan ujian project student ini. Jangan tanda QC lulus tanpa bukti. Untuk setup, ikut arahan dalam VGC Prompt Vault; bahan ini tidak menggantikan Project Instructions.

# Template Input Student

Isi template ini sebelum mula mengedit. Setiap ruang `[...]` perlu diganti dengan maklumat anda sendiri.
Jika sesuatu bahagian tidak berkaitan, tulis "Tiada" supaya editor tahu ia sengaja dikosongkan.

> Jangan masukkan kata laluan, kunci API, token atau butiran log masuk dalam dokumen ini.

---

## A. Maklumat projek

| Perkara | Isi |
|---|---|
| Nama projek (untuk folder, tanpa maklumat peribadi) | `[NAMA_PROJEK]` |
| Jenis video | Iklan jualan / Storytelling (TOFU) / Tutorial / Explainer / Opini / Lain-lain: `[...]` |
| Tujuan | Jualan (HKA / HIKA / SEEIUWTOA) / Kenal & authority (REN Story) / Masalah → penyelesaian |
| Platform utama | Reels / TikTok / Shorts / YouTube / Lain-lain: `[...]` |
| Format | 9:16 (1080×1920) / 16:9 (1920×1080) |
| Durasi sasaran | `[.. – .. s]` |
| Bahasa di skrin | `[...]` |
| Bahasa label "Contoh" | `[contoh: "Contoh", "Visual contoh", "Ilustrasi konsep"]` |
| Tarikh akhir draf / final | `[...]` |

## B. Identiti brand (token)

### B1. Warna
Isi dengan kod warna anda sendiri. Sampel daripada logo atau aset rasmi, jangan teka.

| Token | Peranan | Kod warna anda |
|---|---|---|
| `[BACKGROUND_COLOR]` | Latar babak grafik | `#......` |
| `[SURFACE_COLOR]` | Kad / panel | `#......` |
| `[TEXT_COLOR]` | Teks utama, sari kata | `#......` |
| `[MUTED_TEXT_COLOR]` | Label kecil, nota | `#......` |
| `[STRUCTURE_COLOR]` | Garisan, ikon, border | `#......` |
| `[ACCENT_COLOR]` | Penekanan sahaja | `#......` |
| `[ALERT_COLOR]` *(pilihan)* | Tanda ✗ / amaran | `#......` atau "Tiada" |

- [ ] Saya sudah semak contrast `[TEXT_COLOR]` atas `[BACKGROUND_COLOR]` dan `[SURFACE_COLOR]`.
- [ ] Saya sudah semak teks kotak penekanan boleh dibaca atas `[ACCENT_COLOR]`.

### B2. Font

| Token | Nama font | Weight yang digunakan | Lesen | Bukti lesen (fail/pautan simpanan anda) |
|---|---|---|---|---|
| `[HEADING_FONT]` | `[...]` | `[...]` | `[contoh: SIL OFL 1.1]` | `[...]` |
| `[BODY_FONT]` | `[...]` | `[...]` | `[...]` | `[...]` |
| `[ACCENT_FONT]` *(pilihan)* | `[...]` | `[...]` | `[...]` | `[...]` |

- [ ] Font menyokong semua aksara bahasa saya (termasuk tanda baca dan simbol yang saya perlukan).

### B3. Logo dan elemen brand
| Aset | Format | Catatan |
|---|---|---|
| Logo utama | PNG lutsinar, resolusi tinggi | `[...]` |
| Logo ikon / versi kecil | PNG lutsinar | `[...]` |
| Elemen lain (corak, maskot) | `[...]` | `[...]` |

- [ ] Ejaan dalam logo sudah saya semak.

### B4. Personaliti visual (pilih)
- Tenaga: tenang / sederhana / bertenaga
- Rasa (3 perkataan): `[... , ... , ...]`
- Satu bentuk penekanan yang akan digunakan: kotak accent / garis bawah / warna sahaja / lain: `[...]`
- Perkara yang **tidak** mahu dilihat (contoh warna tertentu, glitch, flash): `[...]`

## C. Footage penyampai

| Perkara | Isi |
|---|---|
| Fail footage | `[bilangan klip, nama fail neutral]` |
| Resolusi / fps | `[contoh 1080×1920 / 30 fps]` |
| HDR? | Ya (HLG/Dolby Vision) / Tidak / Tidak pasti |
| Sudah dipotong? | Ya — jangan trim / Tidak — potong ikut §0.2 (senyap, filler, retake) dengan cut list |
| Ada retake / ayat diulang? | Ya / Tidak / Tidak pasti — default ambil take terakhir |
| Jeda yang mesti dikekalkan (penekanan) | `[masa + sebab]` atau "Tiada" |
| Bahagian yang **mesti** kekal | `[...]` |
| Warna footage | Kekalkan asal / Boleh imbang antara shot / Lain: `[...]` |
| Kedudukan muka dan tangan (anggaran) | `[contoh: muka tengah-atas, tangan kiri pegang prop]` |

- [ ] Saya ialah penyampai, atau saya ada kebenaran bertulis penyampai untuk menggunakan rakaman ini.

## D. Skrip dan transkrip

| Perkara | Isi |
|---|---|
| Skrip terkunci (jika ada VO) | `[fail]` — satu baris = satu unit sebutan |
| Transkrip (jika footage bercakap) | `[fail]` atau "Editor jana" |
| Istilah penting (untuk ASR dan ejaan skrin) | `[senarai perkataan, nama produk anda, istilah teknikal]` |
| Ejaan skrin yang berbeza daripada sebutan | `[contoh: sebutan "..." → skrin "..."]` |
| Perkataan yang disebut tetapi tidak jelas | `[masa + perkataan sebenar]` |

## E. Suara

Pilih satu:
- [ ] **Suara asal penyampai** dalam footage (tidak dijana semula).
- [ ] **VO dirakam** oleh `[peranan, bukan nama]` — fail: `[...]`
- [ ] **VO TTS**
  - Perkhidmatan: `[...]`
  - Suara: suara stok / klon suara saya sendiri / klon dengan kebenaran bertulis
  - [ ] Pelan saya membenarkan penggunaan komersial (sudah disemak).
  - Tetapan pilihan (kelajuan, kestabilan): `[...]`

## F. Muzik dan SFX

| Perkara | Isi |
|---|---|
| Sumber muzik | Ciptaan sendiri / Track berlesen / Alat penjana muzik / Tiada muzik |
| Fail muzik | `[...]` |
| Bukti lesen / terma | `[...]` |
| Mood / tempo pilihan | `[contoh: tenang ~95 BPM, bertenaga ~140 BPM]` |
| SFX | Sintesis sendiri / Pustaka berlesen `[nama pustaka + lesen]` / Tiada |
| Momen muzik penting | `[contoh: drop pada kata kunci hook, senyap sebelum punchline]` |

## G. Aset visual tambahan

| Aset | Jenis (gambar/video/tangkapan skrin) | Pemilik hak | Boleh diguna komersial? | Label di skrin |
|---|---|---|---|---|
| `[...]` | `[...]` | Saya / Pihak lain `[...]` | Ya / Tidak / Tidak pasti | `[contoh: "Contoh visual AI"]` |
| `[...]` | | | | |

- [ ] Tangkapan skrin tidak mendedahkan harga, komisen, pautan peribadi, maklumat pelanggan atau jenama pihak ketiga
      yang tidak dibenarkan.
- [ ] Klip B-roll tidak mengandungi kapsyen terbenam di bahagian yang akan digunakan.

## H. CTA dan end card

| Perkara | Isi |
|---|---|
| Teks CTA (tepat, huruf demi huruf) | `"[...]"` |
| Teks sokongan (jika ada) | `"[...]"` |
| Logo di end card? | Ya / Tidak |
| URL di skrin? | Tidak (disyorkan) / Ya: `[...]` |
| Tempoh tahan end card | `[≥ 2–3.5 s]` |

## I. Perkara yang tidak boleh muncul

- [ ] Harga / diskaun
- [ ] Tarikh tamat / desakan masa
- [ ] Pautan / QR
- [ ] Jaminan hasil atau pendapatan
- [ ] Testimoni
- [ ] Nombor prestasi
- [ ] Jenama pihak ketiga
- Lain-lain: `[...]`

## J. Rujukan gaya (pilihan)

| Perkara | Isi |
|---|---|
| Video rujukan | `[fail/pautan — untuk kajian sahaja, tiada apa-apa dibenamkan]` |
| Apa yang disukai | `[contoh: pace, jenis transisi, saiz teks]` |
| Apa yang tidak mahu ditiru | `[...]` |
| Bahagian reference yang paling penting (masa) | `[contoh: hook 0–3 s, transisi pada 0:12]` |
| Komponen yang diperlukan | AI isi selepas kajian DNA: `[komponen · ada / tiada]` |
| Log video lama (hook/layout yang sudah digunakan) | `[fail log atau senarai]` |

## K. Semakan dan kelulusan

| Perkara | Isi |
|---|---|
| Siapa yang meluluskan (peranan) | `[...]` |
| Bilangan pusingan semakan | `[...]` |
| Cara maklum balas storyboard | `[contoh: Frame 03 — besarkan tajuk; kekalkan dialog]` |
| Versi storyboard untuk diluluskan | `[versi + senarai frame/helaian]` |
| Pengesahan sebelum render video | Balas “ok storyboard” atau kelulusan jelas yang setara selepas melihat gambar versi terkini |
| Cara maklum balas video | `[contoh: timecode + apa yang perlu diubah]` |
| Siapa buat pas dengar akhir | `[...]` |
