# Solid Page: pipeline numbers

## Project layout
```
<project>/
  src/gen.py, src/mix.py        copied from template/<variant>/ and re-scripted
  src/voice.wav, transcript.json  from scripts/transcribe.sh
  src/windows.json              written by the native gen.py (window name -> [start, end]); mix.py reads it
  src/snaps.json                landscape template only: {"nominal_time": snapped_time}
  hf/index.html                 written by gen.py (hf_sq/ and hf_pt/ for FMT=1x1 / FMT=9x16)
  hf/assets/                    presenter.mp4, cutout_clean.webm, logo.png, logos/, spr2/, spr3/, wallNN.jpg, pv_frame.jpg
```

## Geometry
- Native 9:16: root `data-width=1440 data-height=2560`, inner `#stage` 1080×1920 with `transform:scale(1.3333333);transform-origin:0 0`.
- Landscape: root 2560×1440, stage 1920×1080 (same scale). `FMT=1x1` (1440×1440) and `FMT=9x16` variants live in the landscape template.
- Band top `BT=560` (9:16), blue word `padding-top 290`, head words `padding-top 330` (cap top ≈ y 430, eyes ≈ y 650 for the 9:16 example raw; measure your own).
- Desk strip: presenter video clipped to a polygon on the table (`clip-path`), placed in `#camF` above the cut-out so hands/desk stay in front of the wall.

## Timing
- Whisper medium (`-l ms`) gives words ±0.3 s off. Snap starts to the 10 ms voice envelope (rise ≥10 dB within ±0.20 s), otherwise keep Whisper's time.
- Window boundaries = snapped onsets. B word list per stage; a word ends when the next starts; the last ends at the window end.
- Stage changes use a quick `scale .55→1` + blur-in on the band (0.32 s). Words: A blur-up 0.16 s, B slide-in 0.2 s, C slide-in 0.22 s.
- All times, DUR and window names in both templates are the worked examples. Replace them from the new transcript.

## Wall
- Orbit: 12 cards (3 rows × 4 cols) on a cylinder R=1100, columns at ±27°/±50°, slow `rotationY −3→3`. Sprite sheets 10×9 grid, 90 frames, 10 fps, per-card offset.
- Marquee: 2 columns of 16:9 tutorial tiles (sprite sheets) drifting ±165 px in opposite directions, background `#0b0b0f`, words `#FFE600`.
- Tutorial burst: 3×9 tiles around the brand logo box (`assets/logo.png`, lime border) with a 1.6-2.2 s hold, tiles pop in from the centre outwards.

## Wall assets (not shipped: build them from the student's own videos)
The original sprite sheets were the original creator's own videos, so they are not in this repo. Build them with
`scripts/make_sprites.sh` (ffmpeg: 90 frames at 10 fps, scaled to cover + centre-cropped, `tile=10x9`):
- `spr2/sNN.jpg` (orbit, 9:16, 360×640 per frame, sheet 3600×5760): `scripts/make_sprites.sh <project> orbit NN <video> [start]`.
  Numbers used by the templates: 03 04 07 08 10 12 14 17 18 19 22 23 (`_im` orbit grid; `s08` is also the "= 1 konten" card).
  The same command writes a still `wallNN.jpg` (540×960), used by the thumbnail strips and mini cards
  (03 04 07 08 12 17 18 22 23).
- `spr3/sNN.jpg` (16:9 tiles, 480×270 per frame, sheet 4800×2430): `scripts/make_sprites.sh <project> tile NN <video> [start]`.
  Numbers used: 01-11 (marquee columns and the tutorial burst).
- Fewer videos than numbers is fine: reuse a video with a different `start` so neighbouring cards differ.
- Other placeholders: `pv_frame.jpg` (one frame of the student's raw, for the DaVinci-look panels), `logo.png`
  (the student's own logo), `logos/*.png` (real tool logos), and for the landscape example `prev/*.jpg`
  (screenshots of the student's own website / app).

## Audio (`mix.py`)
- Voice from the raw (untouched), music = a calm instrumental the student supplies (`MUSIC` env var) at about −12 dB under the voice, fade-in 1.5 s, fade-out 4 s.
- SFX from the student's own library (`SFX_DIR` env var) under neutral role names: `click.mp3` (soft mouse click) on every B stage start,
  `low_hit.mp3` on solid-blue and the tutorial burst, `key.mp3` while typing, `thud.mp3` on the cut, `counter.mp3` under counters
  (the landscape example also uses optional `dark_hit.mp3`, `unplug.mp3`, `page_flip.mp3`, `soft_whoosh.mp3`). Missing files are skipped.
  No chimes/sparkles/whooshes except where the plan says so. Each SFX gain = listed dB − 4.
- **Edit per video:** DUR, the window names and every SFX timestamp in `mix.py` come from the worked example. The native
  `mix.py` reads DUR and window starts from `src/windows.json`; the fixed seconds (typing, thuds) must be moved to the new
  video's visible actions. The landscape `mix.py` is all fixed seconds (DUR=66.3 default, override with `DUR=`).
- Final: `amix normalize=0`, `volume` then `alimiter`. Check with `ebur128=peak=true`.

## Render
`npx --yes hyperframes@0.8.212 render --quality delivery --fps 30 --video-bitrate 14M -o output/_video_only.mp4` in the foreground (≈2-3.5 min for 80 s at 1440×2560), then mux with `-c:v copy`
(`MUSIC=... SFX_DIR=... python3 src/mix.py output/_video_only.mp4 output/final.mp4`).
