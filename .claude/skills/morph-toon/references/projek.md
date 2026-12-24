# projek.json

Paths are relative to the project folder. There are no timestamps: each scene lists the caption lines spoken during it, and timing comes from the voiceover.

## Top level

| Field | Default | Meaning |
| --- | --- | --- |
| `tajuk` | folder name | Used for the output file name. |
| `vo` | `vo.mp3` | Voiceover. |
| `transkrip` | `transcript.json` | Word timings `[{"text","start","end"}]`. Made automatically when missing. |
| `bahasa`, `model` | `ms`, `small` | For transcription. |
| `jenama` | `{}` | `{"teks": "VGC", "warna": "#E3AA3B"}`. Optional `warna2` (shadow), `tulis` (letter colour). Empty `teks` gives a plain hoodie. |
| `logo` | `{}` | `name: {"fail": "logos/x.svg"}`. Optional `latar: "#hex"` puts the mark on an app-icon square, `warna: "#hex"` recolours a one-colour SVG, `bingkai: false` removes the outline. |
| `tonjol` | `{}` | `{"hijau": [...], "merah": [...]}` words or phrases to pill in the captions. |
| `muzik` | none | Music file. Optional `muzik_mula` (start second), `muzik_bawah_db` (default 16 below the voice). Raised 8 dB during silences. |
| `ekor` | `1.0` | Seconds held after the voiceover ends. |
| `babak` | required | Scenes, in order. |

## Every scene

| Field | Meaning |
| --- | --- |
| `jenis` | Scene type, below. |
| `sarikata` | One-line captions spoken in this scene, following the voiceover exactly. |
| `senyap` | Seconds of silence at the start of the scene: the voiceover pauses (for a demo), then continues. A scene with no `sarikata` must have it. |
| `muka` | Override the acting: `[[seconds_from_scene_start, "pose"], ...]`. For `meja`, `komen`, `cakap`, `tanya`, `penat`, `bahu`. |

Poses: `senyum yakin lega suka gelak wow tanya pandang risau risauKiri risauKanan malu penat mengantuk kuap cakapA cakapB terkejut sampah tengok`.

Colours (`warna`): `merah hijau kuning biru kelabu`. Card icons (`ikon`): `main betul pangkah hati loceng naik turun rm tanya`, or 1–2 characters. `main` and `rm` draw video or money cards; every other icon draws a notification card.

## Scene types

| `jenis` | What it shows | Use when the words are | Fields |
| --- | --- | --- | --- |
| `meja` | Character at the desk with a phone; cards burst out and the face reacts | The hook | `mood`: `gembira` (default, ends laughing), `risau` (bad news, ends ashamed), `jijik` (ends tongue out, "rubbish"); `ikon_kad`, `warna_kad`, `reaksi_akhir`, `logo` |
| `belakang` | Over the shoulder at the laptop | Doing something on a computer | `skrin` (below) |
| `skrin` | Close on the screen, a finger points | "Look at this", a problem, one big message | `skrin` (default `rosak`), `label` + `warna` (small bubble), `tunjuk: false` |
| `komen` | Close-up face, comment bubbles drop around | What people say, many things piling up | `komen` (up to 4), `mood`: `risau` (worried, sweat drop), `terkejut` (wide eyes, small open mouth), `suka` (pleased, then laughing); `warna` |
| `cakap` | Character talking with a big speech bubble | "Just tell it / just do this" | `gelembung`: `{"jenis": "teks", "teks": ["..","..."]}`, `{"jenis": "logo", "logo": "name"}`, or `{"jenis": "kad", "warna", "ikon"}` |
| `bahu` | At the desk, shrugging; word chips float | Not knowing, or "you don't need to know these" | `cip` (up to 5), `potong`: true (default) strikes them out with a relaxed, "no need to know" face; false keeps them, adds question marks and a worried face, `logo` |
| `penat` | Side view, grey, clock and yawning | The old, slow, tiring way | `tajuk_tetingkap`, `logo` |
| `atas` | Top-down, items fly into the laptop | Putting files or material in | `label` (on the items), `logo` |
| `telefon` | Phone held up, real footage inside | Demo, before and after | `klip` (below); usually with `senyap` |
| `tanya` | Character points up and asks the viewer | The closing question or CTA | `tanda` (in the bubble), `logo`, or `ikon_kad` and `warna_kad` (two each) |

### `skrin`

| `jenis` | Fields |
| --- | --- |
| `lancar` | A smooth moving preview. `warna`, `ikon` |
| `proses` | Progress bar then done. `app`, `logo`, `tajuk`, `ikon` |
| `chat` | A message typed and sent. `app`, `logo`, `teks` (up to 2 lines) |
| `senarai` | Checklist. `app`, `logo`, `item` (up to 4), `tanda`: `betul` or `pangkah` |
| `graf` | Bars. `tajuk`, `arah`: `naik` or `turun` |
| `rosak` | Broken, jumping picture |
| `teks` | Big words. `teks` (up to 3 lines), `warna` colours the last one, `latar` |

### `klip` (scene `telefon`)

```json
{"jenis": "telefon", "senyap": 4, "sarikata": ["Tengok beza dia."], "klip": [
  {"fail": "footage/before.mp4", "mula": 2, "tempoh": 2.5, "lencana": "SEBELUM"},
  {"fail": "footage/before.mp4", "mula": 2.4, "tempoh": 2, "perlahan": 4, "lencana": "SEBELUM"},
  {"fail": "footage/after.mp4", "lencana": "SELEPAS", "warna": "hijau", "kilau": true}
]}
```

`fail` is a video or a picture. `mula` is where to start in the source, `tempoh` how long it shows (omit to share what is left), `perlahan` slows it down and adds a badge, `lencana` is the top badge, `kilau` adds sparkles. The box is 594×1056, so vertical footage fits best; other shapes are centre-cropped. Clip sound is dropped.
