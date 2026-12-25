# Masalah biasa

| Tanda | Sebab dan cara |
| --- | --- |
| `puppeteer-core tiada` | jalankan `npx --yes hyperframes@0.10.68 --version` sekali |
| `Chrome tiada` | `npx --yes hyperframes@0.10.68 browser ensure`, atau set `CHROME_PATH` |
| `MUAT TURUN GAGAL` | kali pertama perlukan internet (lebih kurang 7 MB); selepas itu semuanya dari cache |
| `semak` gagal dalam cloud / phone | tiada GPU di situ. Tulis skrip, jadual babak dan `babak.js` sahaja; render dalam laptop |
| `kamera NaN` | `gerak` pulangkan nilai kosong; biasanya salah nama atau `D` tiada |
| `HAD MASA` / `frame tak siap` | babak terlalu berat: kurangkan `grass n`, `sea n`, bilangan watak; atau program lain sedang guna GPU |
| `_packedObjects.find(...)` undefined | `soft`/`rig` pada benda yang tak ada dalam scene, atau geometri kosong |
| Benda bergerak tapi bentuk tak berubah | guna `soft` untuk ubah bentuk; menukar `geometry` terus tidak dibaca |
| Dua orang bergerak serupa / satu saja bergerak | `folk` dengan nombor rupa yang sama berkongsi geometri: rig satu sahaja, atau guna `tokoh` |
| Gambar bintik-bintik | terlalu gelap atau cahaya terlalu kecil: besarkan `rect`, tambah `env` langit |
| Mata tertutup atau putih dalam gambar | kena waktu kelip; tengok saat lain, contoh `lihat 4:1.2`, atau tukar `tunjuk` untuk storyboard |
| Muka gelap | tambah `rect` lembut berhampiran kamera, sebelah berlawanan matahari |
| Nampak plastik | naikkan `roughness`, guna `K.woodM`, `marble`, atau sheen kain |
| Kaki terapung / tenggelam | `s.userData.tanam = [watak]` selepas `K.ground` |
| Rumput menutup kaki atau buku | `grass(..., { skip: (x, z) => … })` |
| Skrin laptop memantul sampai tak terbaca | alih `rect`, atau condongkan laptop; tulisan skrin mesti besar |
| Sari kata menutup muka atau tangan | alih kamera dulu; kalau tak boleh, `y` pada baris itu |
| `faster_whisper` ralat buka fail | sudah dielakkan (audio dihantar terus); jangan beri laluan fail |
| Suara dan mulut | watak tidak disegerakkan bibir. Rancang sebagai cerita dengan pencerita, bukan dialog |

## Kelajuan

Frame penuh 1080×1920 dengan 14 sampel, dua proses serentak pada M3 Pro: purata 2.3–2.9 s setiap frame. Video 30 saat ~40 minit, 60 saat ~80 minit. Tiga proses atau lebih tidak lebih laju sebab GPU sama. Ujian kecil: 1 s setiap gambar + 5–12 s bina babak. Rumput, helaian rambut dan laut paling mahal untuk dibina.

Render lebih 10 minit: jalankan di latar belakang dan pastikan komputer tak tidur (`caffeinate -i`). Jangan tutup skrip separuh jalan tanpa sebab, tapi kalau terpaksa, frame yang siap kekal.
