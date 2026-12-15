# Porcelain Ink: pipeline and numbers

Worked example: a 97.4 s Malay 9:16 talking-head ad about AI-assisted editing (1080x1920, 30 fps). Everything below comes from its final cut.

## Project layout

```
<Project>/
  PLAN.md  AD_COPY.md(optional)
  scripts/  build.py mix.py sheets.py headtrack.py person_exact.sh transcribe.py
  build/    raw.mov  voice16k.wav  words_raw.json  matte.webm  headtrack.json  b06_pts.json(optional)
  hf/       index.html (generated)  meta.json  hyperframes.json
            assets/{src/base.mp4, person.webm, gen/B01..B08.png, logos/, img/logo.png, thumbs/, pv/pv1-3.mp4}
  audio/    mix_lim.wav  cues_used.txt  stem_{voice,sfx,bed}.wav
  storyboard/  storyboard_<tag>_N_of_M.jpg
  renders/  <Name>_9x16_vN.mp4
```
Run every script from the project root: `/usr/bin/python3 scripts/build.py`.

## Layer order (z-index)

`#foot` 1 (holds `#cam` > `#base` video) · `#plates` 5 · `#pmatw` 20 (`#camP` > `#pmat` person.webm, the cut-out) · `#mir` 30 (full-screen B-roll / UI with iris) ·
`#fg` 40 (lockups, chips, preview cards, raw card) · `#wave` 70 (unused). `#cam` and `#camP` get the **same** transform so the cut-out and the base never drift.

## Presenter poses (SEGS)

Tuple = `(t0, t1, scale, head_centre_x_on_screen, head_top_y_on_screen, raw_flag)`. Example values from the worked example:
raw 0-13.4 (1.10, 560, 445) · plates (1.2, 730, 830) right · (1.2, 370, 830) left · (1.08, 540, 930) centre · raw B 46.8-53.4 · ladder poses (1.2, 720/700/680, 1010/950/890) · product page (1.10, 540, 905) · end (1.30, 760, 720).
Gaps between segments are slides: the pose glides (smoothstep) underneath. `cam_nodes()` samples every .125 s, applies `ZOOM_CALM` 0.7, low-passes with a
2.2 s triangular kernel, clamps Tx so no edge shows, and blends Ty toward the clamped value near raw segments. Head top/centre come from `headtrack.json`.

## Plate recipe

```
.plate .bgw  { mask-image: eased smoothstep, opaque to ~24 %, ->0 at 100 % }   /* the REAL room shows lower down */
.plate .bgc  { background: linear-gradient(180deg, tintA, tintB) }              /* per-plate tint */
.plate .dots { 1200x2040 at -60/-60, radial-gradient dot 2.4 px, 50 px grid, drifts x -26->26, y -20->32 over the plate's life }
blue plates (#pE, #pF): radial-gradient(130% 80% at 50% 18%, #5A74FF 0%, #2D4BFF 46%, #1B2FC4 100%), white dots rgba(255,255,255,.16)
```
Tints used: `#F9F8F4->#EDEAE1` (hook/raw A), `#FBF4E8->#F0E8D8` (grading), `#FFF6DF->#F6E8C4` (skills.md), `#F1F4FA->#E1E7F3` (time), `#F3F6F1->#E4EAE0` (teach),
`#EEF0F7->#DFE3F0` (ladder), `#F8F7F3->#ECE9E0` (brand/product), `#F6F5F1->#E9E6DD` (list).

## Transition recipes (JS helpers in build.py)

- `SLIDE_IN(id, t, .8)`: plate `x 1080 -> 0`, `power3.inOut`; `SLIDE_OUT` `x 0 -> -1080`. `PLATE_ON/OFF` toggles the previous plate once the new one fully covers. Slide times in the worked example: 13.4, 25.5, 41.1, 53.5, 72.05, 91.9.
- `IRIS_IN(id, t, cx, cy, .75)` / `IRIS_OUT`: `clip-path: circle(0%->100% at cx cy)`, `power3.inOut`. Used for full-bleed generated images (`mi3..mi8`) and the product-page remake.
- Text: `IN` (blur-in up), `OUT`, `POP` (`back.out(1.8)`), `SIN/SOUT` (slide with blur), `draw()` (stroke-dash), `KB()` (slow Ken Burns on B-roll, 1.0->1.08).
- Words per lockup: `LOCKS` list of `dict(id, cls k|s|h|p, y, size, color, words=[(text, t)], t1)`. Word times come from the voice energy, not raw Whisper.

## Analogy devices used in the worked example (reference only)

Hook: three past-video preview cards. Enhance: strike line over "ganti kita". Role chips (VIDEO EDITOR / KREATIF / MARKETER). Grading: dark panel with three colour wheels
(SHADOWS/MIDTONES/HIGHLIGHTS) whose pucks move, `.cube` LUT card, a generated photo with SATURATION/GAMMA sliders that change its CSS filter live, SOP list 1-2-3 + amber
stamp, three look variants of one image. skills.md: amber-header document gets the SOP lines, Claude logo copies them over, green tick. Time: mirrored B-roll with a clock
hand, "AUTO" pill, amber "30 minit" badge with a red pin, 12 tiles filling. Teach: curve with `textPath` "makin lama makin faham" and v1/v2/v3 pills. Ladder: tab pills
with real Premiere/CapCut/Claude logos; era 1 = keyframe diamonds + masking points traced on a real image, era 2 = cursor click then cut-out with a scan line, era 3 = voice waveform -> video
card. Product: the student's own logo card (placeholder `logo.png`, "Nama Brand"), a remake of the student's own product page (17 real thumbnails + progress bar), a vault door that rotates open onto the student's own tool UI, four device pills. List:
four struck rows with "AI boleh" stamps. End: ultramarine plate, three white lockups, small raw card.

## Audio recipe (`scripts/mix.py`)

1. Decode raw voice (untouched), 48 kHz stereo. 2. `CUES = [(time, filename key, trim start, length, peak dBFS, fade-out)]`; each cue a **different** file from the student's own SFX folder
(`SFX_DIR`; `find()` matches the role key as a substring and takes the next unused file, so no file repeats). Peak -25...-33 dBFS, 3 ms fade-in. Whoosh/swipe only at slides. 3. `SFX_GAIN` +11 dB so the cues survive the song.
4. Song (`MUSIC`, the student supplies it): flip R if L/R polarity is negative, loop with 4 s equal-power crossfade if shorter, gain so integrated loudness = voice + `BED_LU` (-14 LU), duck `-3 dB` following a 0.05 s voice-activity envelope (attack .35, release .04), fade in 1 s / out 3 s.
5. Sum; if peak > 0.944 scale linearly (no limiter, voice stays untouched). Writes `mix_lim.wav` + stems. Check with ebur128 and voice lag.

Run: `RAW=build/raw.mov MUSIC=<song file> SFX_DIR=<sfx folder> /usr/bin/python3 scripts/mix.py` (optional `DUR=<seconds>`). The script stops with a clear message if `RAW`, `MUSIC` or `SFX_DIR` is missing.

## Build, check, snapshot, render

```
/usr/bin/python3 scripts/build.py                      # writes hf/index.html
cd hf && npx hyperframes check                         # 0 errors (safe-zone / dense-track warnings accepted)
/usr/bin/python3 scripts/sheets.py v1                  # storyboard sheets, 8 frames each at 360x640 (edit the T list first)
cd hf && npx hyperframes render . -o ../renders/x_silent.mp4 --quality delivery --keyframe-interval 1 --quiet   # run_in_background, directly
ffmpeg -i x_silent.mp4 -i audio/mix_lim.wav -c:v copy -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart out.mp4   # slow on a cloud-synced folder: run in background
```
`base.mp4`: `ffmpeg -i raw.mov -an -c:v libx264 -crf 14 -g 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 base.mp4`.
Matte: `npx hyperframes remove-background build/raw.mov -o build/matte.webm --quality best` then `scripts/person_exact.sh build/raw.mov hf/assets/person.webm build/matte.webm`.

## Decisions history (why the rules are what they are)

- No RAW/FINAL chips or labels (student's call on the first build). Plates dissolve downward so the real room shows. Solid readable sans, no serif.
- The first cut had a hot cut-out hook; revision: first ~10-13 s untouched raw, three different past videos as previews, nothing sudden. Camera calmed in a later revision (SMOOTH_S 2.2, ZOOM_CALM .7).
- Later revisions: blue wave removed (slide + swipe SFX only), smooth cut-out edge, real Premiere/CapCut/Claude logos; "gradient" means the coloured plate fades, not blur of the room.
- The student's own product page is a remake with real thumbnails; the student's own tool is shown as a vault-door analogy then its real UI.
- A render made before the student said "ok storyboard" had to be redone: wait for approval.
