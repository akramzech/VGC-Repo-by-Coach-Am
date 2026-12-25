# Projek: fail, medan dan arahan

## Isi folder

```
work/nama/
  projek.json   babak.js   vo.mp3   lagu.mp3
  kit/          salinan enjin (boleh diubah untuk projek ini sahaja)
  gambar/       logo, tangkap layar     sfx/   bunyi sendiri
  storyboard/   helaian untuk user      output/  video siap
```

Frame disimpan di `~/.cache/3d-storyteller/<projek>/`, bukan dalam Dropbox, sebab beribu fail JPG akan melambatkan penyegerakan.

## projek.json

```json
{
  "tajuk": "Badang dan Jin Sungai",
  "vo": "vo.mp3",
  "ekor": 0.6,
  "babak": [
    {"id": 1, "mula": 0,   "visual": "Badang tarik jala di sungai", "tunjuk": 1.2},
    {"id": 2, "mula": 3.4, "visual": "Jala kosong, tulang ikan sahaja", "lembut": true}
  ],
  "sarikata": ["Badang ni *hamba* je.", "Tiap hari dia tahan jala,", [6.1, 7.4, "tapi *kosong.*"]],
  "lagu": {"fail": "lagu.mp3", "bahagian": [[0, 20, 12.5], [20, 41, 60.2, 2]], "bawah_db": 14},
  "sfx": [["ombak", 0, -20, {"tempoh": 3.4}], ["boom", 8.2, -8]]
}
```

| Medan | Maksud |
| --- | --- |
| `vo` | satu fail, atau `[["bahagian1.mp3", 0], ["bahagian2.mp3", 32.4, 0.5]]` = fail, mula, dB |
| `tempoh` | panjang video dalam saat; tak perlu kalau ada VO |
| `ekor` | saat tambahan selepas VO habis (asal 0.6) |
| `bahasa`, `model` | untuk transkrip; asal `ms` dan model terbesar yang sudah ada dalam komputer |
| `babak[].id` | nombor yang sama dalam `babak.js`. `mula` bermula 0 dan menaik; babak tamat bila babak seterusnya bermula |
| `babak[].tunjuk` | saat (dalam babak) untuk gambar storyboard. Asal 55% |
| `babak[].lembut` | cantum lembut 7 frame dengan babak sebelumnya. Guna bila tempat sama atau saiz subjek hampir sama; selain itu potongan terus lebih kuat |
| `sarikata` | baris ikut turutan VO. `*kata*` jadi kuning. Teks sahaja: masa dipadankan sendiri dengan suara. `[mula, tamat, teks]`: masa sendiri. `{"teks":…, "y": 1180}`: alih satu baris kalau ia menutup sesuatu |
| `sarikata_y`, `sarikata_warna` | asal 1330 dan `#ffd23f` |
| `lagu.bahagian` | `[dari, hingga, mula dalam lagu, dB]`. Potong pada pukulan lagu supaya cantuman tak terasa |
| `lagu.bawah_db` | berapa dB lagu di bawah suara (asal 14; julat selamat 11–20) |
| `sfx[]` | `[nama, masa, dB, pilihan]`; pilihan: `tempoh`, `mula`, `laju`, `pan` (-1..1), `gema` (0..0.4) |

SFX sintesis: `whoosh boom pop klik kilau kayu pecah guruh ombak angin hujan api burung sayap`. Lima yang jadi latar (`ombak angin hujan api burung`) diulang ikut `tempoh`; paras biasa -18 hingga -24. Kesan sekali bunyi biasanya -8 hingga -16.

Sari kata: 2–5 perkataan sebaris, bawah 34 aksara, ejaan ikut skrip, satu kata kunci kuning sebaris. Ayat mesti sama dengan yang disebut.

## Arahan

| Arahan | Hasil |
| --- | --- |
| `bina.py semak` | semak komputer dan render satu gambar ujian |
| `bina.py P baru` | projek baru |
| `bina.py P transkrip` | `words.json`; cetak masa setiap perkataan |
| `bina.py P lihat 3 5:1.2 --w 720` | gambar pantas → `semak_lihat.jpg`. `5:1.2` = babak 5 pada saat 1.2 |
| `bina.py P papan` / `--only 3,7` | storyboard bersama sari kata → `storyboard/` |
| `bina.py P uji 3 5` | enam saat setiap babak → `semak_uji.jpg` |
| `bina.py P render` | semua frame. Berhenti separuh jalan? Jalankan semula, ia sambung |
| `bina.py P render --semula 3,5 --kekal` | render semula babak 3 dan 5 sahaja, guna frame lama untuk yang lain |
| `bina.py P bunyi` | campuran bunyi sahaja, untuk didengar dulu |
| `bina.py P siap` | video penuh + salinan telefon + semakan |

`render` enggan mencampur frame daripada kod yang berlainan tanpa kebenaran. Bila kod berubah, sebut babak mana yang memang berubah dengan `--semula`, dan tambah `--kekal` untuk mengaku babak lain masih sah.

Kalau perubahan menyentuh `kit/`, semua babak yang guna bahagian itu patut dirender semula.
