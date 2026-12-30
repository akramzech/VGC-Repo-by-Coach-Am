# VGC Repo by Coach Am 🎬

Starter kit **Video Guna Code**. Masukkan footage atau voice-over, sebut nama style, dan Claude akan edit sampai jadi MP4 siap. Semua style dibina dengan **HyperFrames**, supaya motion lebih smooth dan padu.

---

## 1. Ambil repo ni
1. Di GitHub, tekan **Use this template → Create a new repository**.
   - Di phone, butang tu tak keluar. Buka link ni terus: **https://github.com/akramzech/VGC-Repo-by-Coach-Am/generate**
2. Bagi nama projek kau, dan pilih **Private**.
3. Buka repo baru tu dalam **Claude Code**. Ada dua cara:
   - **Laptop / Mac:** `git clone` repo tu, kemudian `cd` ke dalamnya dan taip `claude`.
   - **Phone / browser:** buka **claude.ai/code** dan pilih repo kau.

> **Guna Codex?** Boleh. Buka folder repo dalam Codex. Codex baca `AGENTS.md` dan nampak semua style melalui `.agents/skills`, iaitu set skill yang sama dengan Claude. Sebut nama style macam biasa, atau taip `$` untuk pilih skill. Arahan dalam README ni sama untuk Claude dan Codex.

## 2. Setup (sekali sahaja)
Dalam Claude Code, taip:
```
Tolong jalankan setup.sh
```
Atau jalankan sendiri dalam Terminal:
```bash
bash setup.sh
```
Setup ni pasang Node.js (22.19 ke atas), ffmpeg, package Python dan browser untuk render. Kalau ada yang gagal, dia akan cakap **BELUM SIAP** dan sebabnya.

**Guna Windows, atau nak AI semak satu-satu dan buat test render?** Jangan guna `setup.sh`. Buka salah satu fail ni, copy prompt dalam kotak dan paste dalam Claude Code / Codex:
- [`setup/SETUP_CORE_14.md`](setup/SETUP_CORE_14.md): 14 komponen. Cukup untuk edit footage, sari kata dan motion 2D.
- [`setup/SETUP_ADVANCED_18.md`](setup/SETUP_ADVANCED_18.md): Core + Three.js, Lottie, D3.js dan MediaPipe, untuk 3D dan teks di belakang kepala.

> Nak guna voice-over AI (ElevenLabs)? Kau perlu API key sendiri. Jalankan `python3 .claude/skills/elevenlabs-voiceover/scripts/voiceover.py setup` dalam Terminal. **Jangan paste key dalam chat.**

## 3. Buat video
1. Letak fail dalam folder `input/`: footage, VO, lagu, logo, gambar cut-out.
2. Beritahu Claude style yang kau nak. Contoh:
   - *"Edit footage dalam input/ guna **Native Viral**, 9:16."*
   - *"Buat motion ad guna **Konstruktivis** dari VO dalam input/vo.m4a."*
   - *"Aku ada footage bercakap, nak style yang tenang. Cadangkan 2 style."*
3. Claude akan bagi **plan dulu**. Semak, kemudian balas *"ok"*.
4. Claude bina video dan bagi **storyboard**: gambar setiap frame utama, bernombor, dengan ayat VO di bawahnya.
   - Nak ubah? Sebut nombor frame. Contoh: *"frame 3 tukar warna kuning"*, *"frame 5 tulisan besar sikit"*.
   - Claude cuma ubah frame tu dan tunjuk storyboard baru. Frame yang diubah ada bingkai kuning.
   - Bila semua dah okay, balas *"ok storyboard"*.
5. Baru Claude render video penuh. Video siap akan keluar dalam folder `output/`, bersama gambar storyboard yang kau approve.

> Kenapa storyboard dulu? Render video penuh ambil masa beberapa minit setiap kali. Storyboard siap dalam beberapa saat, jadi kau boleh betulkan semua dulu dan render sekali sahaja.

## Nak skrip dulu?
Repo ni ada **VGC Master Knowledge** dengan formula skrip Coach Am. Contoh:
- *"Tulis skrip HIKA 20 saat untuk produk aku: [fakta produk, audience, CTA]."*
- *"Pilih formula yang sesuai (HKA / HIKA / SEEIUWTOA) dan tulis satu draf."*
- *"Tulis skrip REN Story ~2 minit untuk [audience]: 5 hook R.E.N. dulu, semak fakta, lepas tu Draft TS."* (untuk video bercerita, bukan jualan)
- *"Review video dalam output/ ikut Quality Checklist."*

Claude akan tanya maklumat yang kurang, dan takkan reka testimoni atau harga.

Knowledge ni juga ada **VGC Editing Rules 2027** (Bahagian 0): cut list senyap dan retake, caption bawah dagu, safe zone, grade dan suara tak diusik, dan langkah Copy DNA (kaji reference, senarai komponen, semak dah install ke belum). Contoh:
- *"Edit footage dalam input/ ikut VGC Editing Rules 2027. Tunjuk cut list dulu."*
- *"Copy DNA reference ni: kaji editing dan motion, senaraikan komponen yang perlu dan semak mana yang dah install."*

## Senarai style

### 🎥 Footage Sendiri
| Style | Sebut | Sesuai untuk |
|---|---|---|
| Native Viral | "Native Viral" | Reel viral, efek Claude ikut arahan |
| Astra | "Astra Style" | Explainer magenta, gaya premium gelap |
| Glow Keyword | "Glow Keyword" | Iklan TikTok/Reels, keyword bercahaya |
| PiP Explainer | "PiP Explainer" | Explainer dengan diagram, presenter dalam kotak kecil |
| Storyteller Edu | "Storyteller Edu" | Cerita tenang, kad bab, untuk pendidik |
| Journey Map Hook | "Journey Map Hook" | Iklan travel yang dibuka dengan peta 3D |
| Epic Style | "Epic Style" | Iklan travel 9:16, warna bendera ke warna brand |
| Travel Style | "Travel Style" | Travel lifestyle / pakej percutian, navy + emas |
| Neon Caption Explainer | "Neon Caption Explainer" | Explainer bisnes, caption kuning neon besar, B-roll yang lukis apa kau cakap |
| Long-Form Video | "Long-Form Video" | Vlog YouTube 3–10 minit, hook dari ayat paling klimaks, boleh potong jadi Shorts |
| Orangy Blues | "Orangy Blues" | Klip bercakap 9:16 yang panjang (1–3 minit): perkataan besar oren di belakang kepala, animasi analogi, B-roll skrin penuh, muzik trailer dan penutup "Result & Feedback" dengan latar blur |
| Premium Black | "Premium Black" | Iklan / explainer bercakap gaya premium hitam-putih: selang-seli presenter dengan pentas hitam, perkataan putih besar di belakang kepala, hologram kaca, hook gelembung chat. 16:9 dulu, kemudian 9:16 |
| Red Blue Grade | "Red Blue Grade" | Iklan / explainer bercakap gaya gelap merah-biru: cahaya merah dari bawah dan biru halus di atas, chip kaca cyan, kotak highlight biru, kad bukti sebenar. Ada video Before/After: slider skrin penuh yang pecah jadi kad raw kecil dan kad edit besar. 9:16 dan 16:9 |
| Porcelain Ink | "Porcelain Ink" | Explainer bercakap 9:16 yang tenang dan cerah: mula dengan footage raw, lepas tu presenter atas plat porselin bertitik, satu keyword setiap ayat, B-roll analogi, transition slide ke kiri |
| Dramatic MC | "Dramatic MC" | Satu kamera tapi nampak macam multi-cam: saiz zoom bertukar setiap ~2 saat, mata kekal di tempat sama. Hook kinetik hijau lime, kad grid krim, B-roll 4:3, penutup TEKAN LINK. 9:16 |
| Solid Page | "Solid Page" | Iklan bercakap 60–90 s dengan 3 mod: dinding video sendiri dengan perkataan besar di belakang kepala, jalur putih dengan satu perkataan biru atas grafik animasi skrin penuh, dan page biru penuh dengan satu perkataan besar. Zoom ikut mata. 9:16 atau 16:9 |
| Review Produk | "Review Produk" | Satu video review produk yang panjang (Cam A muka + suara, Cam B close-up produk) dipecah jadi 2–3 video pendek 9:16 (25–40 s), setiap satu hook lain: harga, senang guna, unboxing. Label HUD putih terangkan kelebihan produk, kedudukan bertukar setiap beat, caption 1–3 perkataan di tengah, tajuk kuning, penutup TEKAN LINK. Sesuai untuk affiliate |

### ✨ Motion Ad (tak perlu footage)
| Style | Sebut | Sesuai untuk |
|---|---|---|
| Clean Launch | "Clean Launch" | Launch produk, putih-biru premium |
| Konstruktivis | "Konstruktivis" | Motion paper-cut merah/hitam, tiada cut |
| Sketch Whiteboard | "Sketch Whiteboard" | Explainer lukisan tangan |
| Break Pattern | "Break Pattern" | Gambar cut-out kau + kad kertas, mustard/navy |
| High Motion UI | "High Motion UI" | Iklan produk digital / kursus / app, 16:9. UI kaca gaya Apple, cursor bina logo live, demo feature boleh klik, page gelap-cerah dengan slide board, muzik funk |
| Kertas Potong | "Kertas Potong" | Video explainer untuk cikgu / subjek sekolah, 16:9. Diorama kertas potong yang tenang, setiap ayat ada gambar, tangga langkah untuk ringkasan. Cukup bagi VO + nota/slide |
| Morph Toon | "Morph Toon" | Video kartun 9:16 (25–40 s) dari skrip + suara kau sendiri, untuk apa-apa topik. Watak hoodie dengan perkataan / nama brand kau, muka berubah ikut ayat, angle bertukar setiap 2–4 saat, skrin laptop, gelembung komen, senarai, graf, dan boleh masukkan video sebelum/selepas dalam telefon |
| 3D Storyteller | "3D Storyteller" | Video cerita 9:16 dengan kartun **3D sebenar** dari skrip + suara kau sendiri: hikayat, sejarah, kisah brand, cerita kanak-kanak. Watak bernafas dan bergerak, laut berombak, kapal, burung gergasi, rumah kampung, gunung. Semua dibuat dengan code. **Perlukan laptop** (diuji pada Mac Apple Silicon; Windows belum diuji). Tak boleh render dari phone. Render ambil masa: lebih kurang 40 minit untuk video 30 saat |
| High End Story | "High End Story" | Video cerita 9:16 gaya **lukisan tangan** dari cerita / skrip + suara kau sendiri: lagenda, sejarah, kisah brand, kisah benar. Langit bercat lembut, watak berdakwat, sari kata ikut suara, bunyi berlapis macam filem. Semua dilukis dengan code, render laju (video 1 minit siap dalam bawah seminit pada Mac M3 Pro). **Perlu muat turun satu enjin percuma dulu** (Paul J Lipsky), Claude akan tunjuk caranya |
| 3D Pure Storyfact | "3D Pure Storyfact" | Video fakta 9:16 (60–90 s) dalam animasi **3D sebenar**, dari fakta yang mengejutkan + suara kau sendiri: haiwan, sejarah, mitos, sains. Cerita semata-mata, tiada jualan atau CTA. Satu watak nak satu benda, "Tapi" dan "Jadi" gerakkan cerita, dan ayat akhir pusingkan fakta tu pada penonton. Label merah/hijau, tiada sari kata, bunyi ikut setiap situasi. Semua dibuat dengan code, render laju (80 saat siap dalam lebih kurang seminit pada Mac M3 Pro). **Perlukan laptop** (diuji pada Mac Apple Silicon; Windows belum diuji) |

## Tips
- **Laptop paling stabil untuk render.** Phone sesuai untuk minta plan, skrip atau storyboard.
- Video dan audio **tidak** di-upload ke GitHub, sebab `.gitignore` dah halang. Simpan footage dalam laptop atau Dropbox kau.
- Tukar logo, warna dan CTA kepada **brand kau sendiri**. Bagi Claude logo dan brand kit kau dalam `input/`.
- Kalau render rosak, taip *"jalankan npx hyperframes doctor"*.

---
Dibina oleh **Coach Am · Video Guna Code**. Enjin video: [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache-2.0). Lihat `THIRD_PARTY_NOTICES.md`.
