# Prompt Setup VGC 2027 — CORE (14 komponen) + test render

> **Untuk:** Claude Code / Codex di **Mac**, **Windows** atau **environment cloud (GitHub)**.
> **Cara guna:** buka chat **di dalam folder projek VGC**, salin semua dalam kotak di bawah dan tampal sebagai mesej
> pertama. AI akan kenal pasti sendiri sama ada Mac, Windows atau cloud.
> **Core boleh:** edit footage, sari kata automatik, motion 2D dan render MP4.
> **Masa:** ~5–15 minit (bergantung pada apa yang belum ada dan kelajuan internet).

```
Tolong setup environment VGC CORE (14 komponen) untuk saya, kemudian buat test render pendek supaya kita tahu
semuanya betul-betul jalan. Ikut langkah ni satu per satu dan laporkan setiap langkah.

PERATURAN
- Semak dulu, pasang HANYA yang belum ada atau versinya tidak cukup. Jangan pasang semula apa yang sudah ada.
- Jangan dakwa "setup siap" jika mana-mana semakan WAJIB gagal. Tunjuk ralat sebenar dan cadangkan langkah seterusnya.
- Fail baharu hanya dalam folder `_setup_test/` dan satu fail `VGC_ENV.md` di root projek. Jangan ubah fail lain.
- Minta izin saya sebelum apa-apa yang perlukan kata laluan admin (sudo / UAC). Jangan taip kata laluan untuk saya.
- Jika muat turun gagal dalam environment cloud (network disekat), berhenti dan beritahu saya untuk tukar network
  access environment kepada "Full", kemudian sambung.

LANGKAH 1 — Kenal pasti environment
- Laporkan: sistem operasi (Mac / Windows / Linux cloud), cip (Apple Silicon / Intel / x64), shell yang digunakan,
  ruang disk kosong, dan SEMUA Python yang wujud (laluan + versi).
- Ikut cara pasang yang sepadan di bawah.
  • Mac: guna Homebrew (`brew`). Jika Homebrew tiada, beritahu saya untuk pasang dari https://brew.sh dahulu.
  • Windows: guna PowerShell dan `winget`. JANGAN jalankan `setup.sh` (ia skrip bash untuk Mac/Linux). Selepas
    winget memasang sesuatu, terminal mungkin perlu ditutup dan dibuka semula supaya PATH dikemas kini; beritahu saya
    jika perlu.
  • Linux cloud: guna `apt-get` (dengan sudo jika ada). `setup.sh` dalam repo boleh digunakan, TETAPI ia boleh
    memasang Node 20 yang tidak cukup; pastikan Node akhirnya >= 22.19.

LANGKAH 2 — Node.js, FFmpeg, HyperFrames, Chromium (komponen 1–4, semua WAJIB)
 1. Node.js + npm/npx >= 22.19
    Mac: `brew install node` / `brew upgrade node`. Windows: `winget install OpenJS.NodeJS.LTS`.
    Linux: pakej NodeSource versi 22 atau lebih baharu.
 2. FFmpeg + ffprobe
    Mac: `brew install ffmpeg`. Windows: `winget install Gyan.FFmpeg`. Linux: `apt-get install -y ffmpeg`.
 3. HyperFrames: `npx --yes hyperframes --version`
 4. Chromium untuk HyperFrames: `npx hyperframes browser ensure`
- Kemudian jalankan `npx hyperframes doctor` dan laporkan setiap baris ok / warn / fail. Docker tidak diperlukan.
- Linux cloud: jika Chrome gagal bermula kerana library sistem tiada, pasang library yang disebut dalam ralat dengan
  apt-get.

LANGKAH 3 — Python dan modul (komponen 5–13)
 5. Python 3 + pip. Pilih SATU Python dan guna yang sama untuk semua modul:
    - Jika ada Python yang sudah ada kebanyakan modul di bawah, guna yang itu.
    - Jika tiada, guna Python 3.11 atau 3.12 dalam virtual environment projek (`.venv`). Python yang terlalu baharu
      (contoh 3.14 ke atas) selalunya belum ada pakej siap untuk faster-whisper / OpenCV.
      Mac: `brew install python@3.12` kemudian `python3.12 -m venv .venv`.
      Windows: `winget install Python.Python.3.12` kemudian `py -3.12 -m venv .venv`. Jangan guna alias `python`
      yang membuka Microsoft Store.
    - Python Homebrew/Linux mungkin menolak `pip install` biasa ("externally-managed-environment"); itu sebabnya
      `.venv` lebih selamat. Jangan guna `--break-system-packages` tanpa izin saya.
 6–13. Pasang dalam Python yang dipilih:
    numpy, scipy, pillow, opencv-python-headless, faster-whisper, soundfile, pypdf, matplotlib
- Sahkan dengan import: numpy, scipy, PIL, cv2, faster_whisper, soundfile, pypdf, matplotlib (tunjuk versi).
- Nota Mac: amaran "Class AVF... is implemented in both" semasa import cv2 ialah amaran biasa, bukan kegagalan.

LANGKAH 4 — GSAP (komponen 14)
14. GSAP ialah library JavaScript yang dimuatkan DALAM komposisi HyperFrames (template `hyperframes init` sudah ada
    baris <script> GSAP dari CDN). Ia tidak dipasang dengan pip atau sebagai aplikasi. Sahkan ia dimuatkan dalam
    test render di bawah. Jika render nanti perlu berjalan tanpa internet, simpan salinan `gsap.min.js` dalam
    `assets/` dan rujuk fail itu.

LANGKAH 5 — Test render CORE (wajib)
- `npx hyperframes init _setup_test/core`, kemudian tukar `index.html` kepada komposisi 3 saat, 1080x1920, 30 fps:
  latar gelap, perkataan "VGC CORE OK" masuk dengan GSAP (blur-in + naik sedikit), satu bulatan kuning bergerak
  dari kiri ke kanan. Kemas kini saiz viewport, body dan data-width/data-height kepada 1080x1920.
- Dalam folder itu jalankan: `npx hyperframes lint` (mesti 0 error), `npx hyperframes snapshot --at 1.5`, dan
  `npx hyperframes render --quality draft --output test_core.mp4`.
- Sahkan dengan ffprobe: 1080x1920, 30 fps, durasi 3.0 s, h264, yuv420p. Tunjuk snapshot kepada saya.
- Ini test setup sahaja, jadi tidak perlu storyboard.
- Jika Chrome mati serta-merta semasa render dalam Codex di Mac, itu sekatan sandbox Codex, bukan masalah install.
  Beritahu saya untuk jalankan semula dengan akses penuh (full access), atau render di luar sandbox.

LANGKAH 6 — Test sari kata (Faster Whisper)
- Muatkan model "tiny" (muat turun kecil) untuk membuktikan faster-whisper berfungsi.
- Beritahu saya: model sebenar untuk Bahasa Melayu ialah "large-v3" (~3 GB), dimuat turun kali pertama digunakan
  untuk transkrip sebenar. Jangan muat turun sekarang melainkan saya minta.

LANGKAH 7 — Simpan keputusan dan lapor
- Tulis `VGC_ENV.md` di root projek: OS, laluan dan versi Python yang dipilih (dan cara aktifkan `.venv` jika ada),
  versi Node, FFmpeg dan HyperFrames. Session akan datang mesti guna Python yang sama.
- Tunjuk jadual:
  | # | Komponen | Status (ada / baru dipasang / gagal) | Versi | Wajib? |
- Satu baris kesimpulan:
  "CORE SIAP: boleh edit footage, sari kata automatik, motion 2D dan render MP4", ATAU
  "CORE BELUM SIAP: [komponen gagal] — [langkah seterusnya]".
```

---

**Status semakan (24 Dis 2026):** langkah 2–6 diuji di Mac (Apple Silicon, Node 26, FFmpeg 9, HyperFrames 0.10.67):
test render 3 s 1080x1920 siap dalam ~4 s dan lulus ffprobe. Windows dan cloud belum diuji pada mesin sebenar;
arahan untuk keduanya ikut dokumentasi rasmi HyperFrames dan pakej.
