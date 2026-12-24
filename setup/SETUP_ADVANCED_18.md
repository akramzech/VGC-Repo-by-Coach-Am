# Prompt Setup VGC 2027 — ADVANCED (18 komponen) + test render

> **Untuk:** Claude Code / Codex di **Mac**, **Windows** atau **environment cloud (GitHub)**.
> **Advanced = CORE 14 + Three.js, Lottie, D3.js, MediaPipe.** Naik taraf daripada Core, bukan setup berasingan.
> Tiada Blender. Jika Core sudah siap, AI hanya akan semak Core semula dan tambah 4 komponen.
> **Cara guna:** buka chat **di dalam folder projek VGC**, salin semua dalam kotak di bawah dan tampal sebagai mesej
> pertama.
> **Advanced tambah:** 3D sebenar, ikon/ilustrasi Lottie, carta data bergerak, dan mask orang (teks di belakang
> kepala, tukar latar).

```
Tolong setup environment VGC ADVANCED (18 komponen = CORE 14 + Three.js, Lottie, D3.js, MediaPipe) untuk saya,
kemudian buat test render pendek supaya kita tahu semuanya betul-betul jalan. Ikut langkah ni satu per satu dan
laporkan setiap langkah.

PERATURAN
- Semak dulu, pasang HANYA yang belum ada atau versinya tidak cukup. Jangan pasang semula apa yang sudah ada.
- Jangan dakwa "setup siap" jika mana-mana semakan WAJIB gagal. Tunjuk ralat sebenar dan cadangkan langkah seterusnya.
- Fail baharu hanya dalam folder `_setup_test/` dan satu fail `VGC_ENV.md` di root projek. Jangan ubah fail lain.
- Minta izin saya sebelum apa-apa yang perlukan kata laluan admin (sudo / UAC). Jangan taip kata laluan untuk saya.
- Jika muat turun gagal dalam environment cloud (network disekat), berhenti dan beritahu saya untuk tukar network
  access environment kepada "Full", kemudian sambung.
- Jangan pasang Blender.

LANGKAH 1 — Kenal pasti environment
- Laporkan: sistem operasi (Mac / Windows / Linux cloud), cip, shell, ruang disk kosong, dan SEMUA Python yang wujud
  (laluan + versi). Jika `VGC_ENV.md` sudah ada (Core pernah disetup), baca dan guna Python yang tercatat di situ.
- Cara pasang:
  • Mac: Homebrew (`brew`). Jika Homebrew tiada, beritahu saya untuk pasang dari https://brew.sh dahulu.
  • Windows: PowerShell dan `winget`. JANGAN jalankan `setup.sh` (skrip bash). Selepas winget memasang sesuatu,
    terminal mungkin perlu dibuka semula supaya PATH dikemas kini.
  • Linux cloud: `apt-get`. `setup.sh` boleh digunakan, TETAPI pastikan Node akhirnya >= 22.19 (bukan Node 20).

LANGKAH 2 — CORE 1–4 (WAJIB): Node.js, FFmpeg, HyperFrames, Chromium
 1. Node.js + npm/npx >= 22.19 (Mac `brew install node`; Windows `winget install OpenJS.NodeJS.LTS`; Linux NodeSource 22+)
 2. FFmpeg + ffprobe (Mac `brew install ffmpeg`; Windows `winget install Gyan.FFmpeg`; Linux `apt-get install -y ffmpeg`)
 3. HyperFrames: `npx --yes hyperframes --version`
 4. Chromium: `npx hyperframes browser ensure`
- Jalankan `npx hyperframes doctor`, laporkan ok / warn / fail. Docker tidak diperlukan.

LANGKAH 3 — CORE 5–13: Python dan modul
 5. Pilih SATU Python untuk semua modul. Untuk Advanced, guna **Python 3.11 atau 3.12** kerana MediaPipe dan
    faster-whisper selalunya belum ada pakej untuk Python yang terlalu baharu.
    - Jika Python sedia ada bukan 3.11/3.12, buat `.venv` projek:
      Mac: `brew install python@3.12` → `python3.12 -m venv .venv`.
      Windows: `winget install Python.Python.3.12` → `py -3.12 -m venv .venv`.
    - Jangan guna `--break-system-packages` dan jangan tukar Python sistem tanpa izin saya.
 6–13. Pasang: numpy, scipy, pillow, opencv-python-headless, faster-whisper, soundfile, pypdf, matplotlib.
- Sahkan dengan import dan tunjuk versi. (Mac: amaran "Class AVF... is implemented in both" semasa import cv2 ialah
  amaran biasa.)

LANGKAH 4 — CORE 14 + ADVANCED 15–17: library JavaScript dalam komposisi
14. GSAP, 15. Three.js, 16. Lottie (lottie-web), 17. D3.js
- Keempat-empat ini ialah library JavaScript yang dimuatkan DALAM komposisi HyperFrames melalui <script> (CDN), bukan
  dipasang dengan pip atau sebagai aplikasi. Tidak perlu `npm install`.
- Ikut adapter rasmi HyperFrames (baca skill `hyperframes` / `hyperframes-animation` jika ada):
  • Three.js: render ikut masa HyperFrames melalui event `hf-seek` (atau `window.__hfThreeTime`), BUKAN
    requestAnimationFrame. Root komposisi WAJIB ada `data-duration`.
  • Lottie: `autoplay: false`, tetapkan `loop`, daftar animasi dalam `window.__hfLottie`; fail JSON dari `assets/`.
  • D3: bina elemen dengan D3, gerakkan dengan timeline GSAP yang didaftar dalam `window.__timelines`.
- Jika render perlu berjalan tanpa internet, simpan salinan fail library dalam `assets/` dan rujuk fail itu.

LANGKAH 5 — ADVANCED 18: MediaPipe
18. Pasang `mediapipe` dalam Python yang dipilih.
- Guna API **MediaPipe Tasks** (`mediapipe.tasks.python.vision.ImageSegmenter`). API lama `mp.solutions` sudah
  dibuang dalam MediaPipe versi baharu; jangan guna contoh lama yang memanggil `mp.solutions.selfie_segmentation`.
- Muat turun model rasmi selfie segmenter ke `_setup_test/advanced/selfie_segmenter.tflite`:
  https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter/float16/latest/selfie_segmenter.tflite
- Jika pip gagal kerana versi Python, beritahu saya dan cadangkan `.venv` Python 3.12.

LANGKAH 6 — Test render CORE (wajib)
- `npx hyperframes init _setup_test/core`, tukar kepada komposisi 3 saat 1080x1920: "VGC CORE OK" masuk dengan GSAP
  dan satu bulatan bergerak. `npx hyperframes lint` (0 error), kemudian
  `npx hyperframes render --quality draft --output test_core.mp4`. Sahkan dengan ffprobe.

LANGKAH 7 — Test render ADVANCED (wajib)
- `npx hyperframes init _setup_test/advanced`, tukar kepada SATU komposisi 4 saat, 1920x1080, 30 fps, tiga panel
  bertajuk:
  a. "Three.js": kiub 3D berputar dengan cahaya dan bayang di lantai. Perspektif kiub mesti berubah (3D sebenar,
     bukan scale rata).
  b. "Lottie": satu tanda ✓ yang dilukis (buat fail JSON Lottie kecil sendiri dalam `assets/`, guna trim path).
  c. "D3.js": carta bar 4 batang yang naik satu per satu.
- `npx hyperframes lint` mesti 0 error (amaran tentang sub-komposisi boleh diabaikan untuk test ini).
- Render `npx hyperframes render --quality draft --output test_advanced.mp4`, sahkan dengan ffprobe, dan ambil dua
  frame (0.5 s dan 2.5 s) untuk tunjuk kepada saya. Kiub mesti berada pada sudut berbeza dan ✓ serta carta mesti
  lebih lengkap pada frame kedua.
- MediaPipe: jalankan ImageSegmenter atas satu gambar orang. Jika ada gambar dalam `input/`, guna itu; jika tiada,
  buat gambar ujian ringkas. Simpan mask sebagai `_setup_test/advanced/mask_test.png` dan laporkan model berjaya
  dimuatkan dan mask terhasil.
- Jika Chrome mati serta-merta semasa render dalam Codex di Mac, itu sekatan sandbox Codex. Beritahu saya untuk
  jalankan semula dengan akses penuh, atau render di luar sandbox.

LANGKAH 8 — Test sari kata (Faster Whisper)
- Muatkan model "tiny" untuk membuktikan faster-whisper berfungsi. Beritahu saya model sebenar untuk Bahasa Melayu
  ialah "large-v3" (~3 GB), dimuat turun kali pertama digunakan.

LANGKAH 9 — Simpan keputusan dan lapor
- Tulis/kemas kini `VGC_ENV.md` di root projek: OS, Python yang dipilih (laluan, versi, cara aktifkan `.venv`),
  versi Node, FFmpeg, HyperFrames dan MediaPipe, serta lokasi model segmentasi.
- Tunjuk jadual:
  | # | Komponen | Status (ada / baru dipasang / gagal) | Versi | Core / Advanced |
- Tunjuk frame Core, dua frame Advanced dan mask MediaPipe.
- Satu baris kesimpulan:
  "ADVANCED SIAP: 3D sebenar, ikon Lottie, carta D3 dan segmentasi boleh digunakan", ATAU
  "ADVANCED BELUM SIAP: [komponen gagal] — [langkah seterusnya]. CORE: siap / belum siap."
```

---

**Status semakan (24 Dis 2026):** semua langkah diuji di Mac (Apple Silicon, Node 26, FFmpeg 9, HyperFrames 0.10.67,
MediaPipe 1.0.1 di Python 3.9): test Core dan test Advanced (Three.js + Lottie + D3 melalui CDN) render dan lulus
ffprobe; MediaPipe Tasks ImageSegmenter dengan model selfie segmenter menghasilkan mask. Windows dan cloud belum
diuji pada mesin sebenar; arahan untuk keduanya ikut dokumentasi rasmi HyperFrames dan pakej.
