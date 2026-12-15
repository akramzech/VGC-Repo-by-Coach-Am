# Dramatic MC: pipeline and numbers

All numbers come from the approved first build (v3, Dec 2026). `template/scripts/build.py` is the source of truth.

## 1. Timeline (final seconds)

| Item | Value |
|---|---|
| Hook shots `HK` | 1.50, 1.55, 1.80 -> `HOOK` = 4.85 (face reveal) |
| Voice offset `AOFF` | `HOOK - 0.5` (J-cut: voice starts 0.5 s before the face) |
| Raw split points | `CUT1` 19.92, `CUT2` 60.46 (breaths); dips `DIP1` 0.83, `DIP2` 0.50 |
| `F(raw)` | raw + AOFF (+ DIP1 after CUT1) (+ DIP2 after CUT2) |
| End | `E0 = VO_END - 0.10`, sphere 2.7 s, logo card >= 2.2 s, `DUR` 84.71 |
| Cards | c1 15.6-19.3, c2 29.38-31.88, c3a 41.38-43.18, c3b 44.58-46.18, c4 57.37-59.78, c5 62.73-66.14 (IDEA / STORYTELLING / DIRECTION, one by one) |
| Cut-away B-roll | m1 (1 clip), i2a/i2c/i2b (3), t1/t2/t3 (3); lengths 1.1-1.7 s, `BR_LEN` |

Face cuts are the free gaps (not hook, card, B-roll, dip, end) split into ~2.2 s pieces with weights `DURS = [2.1, 1.6, 2.4, 1.8, 2.9, 1.5, 2.2, 1.9]`. The first free gap starts with 2.08 s (name key) + 2.13 s, as in the benchmark.

## 2. Eye line camera

Source frame 1080x1920, `transform-origin: 0 0`, per cut one `tl.set("#camX",{scale,x,y},t0)`:

```
ex, ey = mean of first 3 eye samples of the cut        # eyes.json: [t, ex_px, ey_px, faceW_px], 0.2 s
need   = max(540/min(ex,1080-ex), (1920-EYE_Y)/(1920-ey))
sc     = max(SCALES[i % 8], min(need*1.02, 1.75))      # >= 0.12 apart from the previous cut
x = clamp(EYE_X - sc*ex, 1080*(1-sc), 0);  y = clamp(EYE_Y - sc*ey, 1920*(1-sc), 0)
EYE_X, EYE_Y = 540, 650
```

Three `.cam` segments (camA/camB/camC) cut the raw at CUT1 / CUT2; each holds `<video src="assets/raw25.mp4">`.
History: v2 tracked the eyes every 0.2 s (jittery, "tak okey head tracking"); EYE_Y 690 -> 650 after measuring eyes on storyboard frames (669-717 for target 690).

Eye measurement: Apple Vision `VNDetectFaceLandmarksRequest` (`eyes.swift`), 5 fps frames, midpoint of both eyes.

## 3. Hook

- Centre clips h1/h2/h3 (1080x810 at y 555), `bg=False, plate=False` (the bands replace the backdrop). Each clip is its source trimmed + `tpad` clone 0.2 s so the word can be read.
- Bands `.band` 1080x556 at y 0 and y 1364, z 8. Top: u1 0-1.05, u2 1.05-2.35, u3 2.35-3.55, u4 3.55-HOOK. Bottom: d1 0-0.6, d2 0.6-1.8, d3 1.8-3.0, d4 3.0-4.2, d5 4.2-HOOK. Bands slightly dimmed (`eq=contrast=1.05:brightness=-0.05`).
- Word: Anton, lime, `kwsize(txt, 640, 300)`, `text-shadow:0 5px 0 rgba(0,0,0,.75),0 0 30px rgba(0,0,0,.6)`, fade + rise 0.38 s.
- Hook picks that passed the clean-shot check (centre h1/h2/h3 and the band clips) are listed with their source timestamps in `make_broll.sh`; replace them with clean shots from the student's own footage.

## 4. Music bed (`bake_bed`)

Song (`MUSIC`, copied to `assets/song.mp3`) starts at 0. Beat grid of the first song: `0.87 + k*0.501` s (measure the grid of the student's song and update `bake_bed`). `SHIFT = HOOK - 3.34`, `J = 4*0.501`, `O = J - SHIFT`, `X = 0.87 + 6P - O`; play song[O .. O+X], jump back J, continue (acrossfade 0.06 tri). This kept the first song's 61-63 s and 77-80 s hits on card c5 and the end card. Volume envelope points (dB): 0:+2, HOOK-0.9:+2, HOOK-0.3:-6, A1-1:-6, A1-0.1:-4, A1+0.05:-40, B0-0.05:-40, B0:0, B0+0.5:-6, B1-0.2:-6, B1:-26, C0:-26, C0+0.5:-6, C1-1.4:-6, C1-0.4:+2, DUR-2.8:+2, DUR-0.5:-30.

SFX list is in `build.py` (`SFX`): lowboom 0, riserlong peaking at HOOK, cloth + bassvs on the hook cuts, lowhit/bass60/impdark on card entries, bigdark after dip 1, stinger after dip 2, riser + slam at the end. Files are `assets/sfx/<role>.mp3`, copied by build.py from the student's own library in `SFX_DIR` (roles: lowboom, riserlong, cloth, bassvs = very short bass drop, lowhit, bass60, impdark, bigdark, stinger, slam). The riser media-start offsets fit the first riser: re-time them so the peak lands on the face reveal.

## 5. Loudness and delivery

Render -> ebur128 -> one linear gain to -14.0 LUFS (v3: -3.0 dB; v2: -2.1 dB) -> `ffmpeg -c:v copy -c:a aac -b:a 256k`. True peak ended at -3.9 dBFS. Frame scan (2118 frames) for flashes and unexpected cuts before delivery.

## 6. Checks before sending

- `hyperframes check --json`: lint 0 errors, runtime 0, layout 0, contrast 0, audio 0. Known warnings: long hook/card words (e.g. MAKAN MASA) near the right edge.
- Contact strips (6 fps) of every B-roll clip.
- Storyboard frames: nothing overflowing, name key centred, hook words readable (>= 1.2 s each), nothing over the client logo.

## 7. Review decisions log (what was rejected / changed)

1. Label badge removed. 2. Black background behind 4:3 -> replaced by blurred 50% copy of the same footage; hook uses different footage in the black bands. 3. Hook slowed so words are readable; footage without burned text. 4. Head tracking removed, eye line only. 5. Riser in the intro. 6. Full-resolution render, old low-res and old versions deleted. 7. Music must be audible from the first frame.

## 8. Open items (never decided)

16:9 / 1:1 versions; whether to shorten long cuts to reduce eye drift.
