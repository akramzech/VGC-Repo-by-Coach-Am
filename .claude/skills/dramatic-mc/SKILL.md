---
name: dramatic-mc
description: >-
  "Dramatic MC": a locked 9:16 edit for ONE single-camera talking-head take (no cuts in the raw) that has to feel like a
  multi-camera interview ad. The one camera is cut into a new zoom size every ~2.2 s (1.2x-1.52x, never two similar in a
  row) while the EYE LINE stays on the same screen point at every size (static framing per cut, NO head tracking). Hook:
  3 one-word lime Anton shots over 4:3 B-roll with other footage swapping in the bands above/below, riser + low
  boom, no voice for ~5 s. Body: cream/ink grid cards with 2-3 word imperatives (one lime highlight word), 4:3 cut-away
  B-roll on a blurred 50% copy, two black dips, sphere end wall + logo card + TEKAN LINK. Palette:
  lime #C3DE55, ink #1F2519, cream #F2F1E9. Use whenever the student says "Dramatic MC", "satu kamera tapi nampak
  multi-cam", "eye level sama bila zoom", or asks to turn a single-angle talking-head take into a fast-cut ad with kinetic
  cards and 4:3 B-roll. Built with HyperFrames; renders the real MP4.
---

# Dramatic MC

First built for a 74 s single-camera 9:16 talking-head ad (Dec 2026): RAW 1080x1920 74.2 s, one take, no cuts, turned into
an 84.7 s 9:16 ad (22 face cuts, ASL 3.4 s on the face because cards and B-roll take the rest). Benchmark: a premium
multi-camera interview-style holiday ad (see `references/benchmark_dna.md`). The storyboard (v4) and the v3 render were
approved and the edit was saved as this skill.

**Per video:** the script and beat times, card words, B-roll picks, hook words, end-card words, logo, music and SFX.
**Locked:** everything in the table below.

Where things live:
- `references/pipeline.md`: numbers, formulas, gotchas, workflow. Read it before building.
- `references/benchmark_dna.md`: the 3-pass DNA report of the benchmark ad (structure, pace, audio, checklist).
- `references/plan_example.md`: the PLAN.md format written for the first video (beat table, card text, audio plan), with neutral example lines.
- `template/scripts/build.py`: the whole generator (index.html + music bed + beats.json). `make_broll.sh` (clips + blurred backdrops), `eyes.swift` + `eyes_to_json.py` (eye line data), `eyes_example.json`.
- `template/`: `package.json`, `hyperframes.json`, Anton font, placeholder `assets/logos/logo.png` (replace with the student's own logo), `storyboard_example.json`.
  build.py is a worked example with the first video's times and placeholder words. Copy it into the new project and edit the config blocks (HK, CUT1/CUT2, DIP, CARDS, HOOKS, BROLL, SFX, FIX, name key, end-card words); do not rewrite it.
- Student-supplied media, passed by environment variable: `BROLL_DIR` (folder of the student's own finished videos, read by `make_broll.sh`), `MUSIC` (the song for the bed) and `SFX_DIR` (the student's SFX files, one per role: `lowboom`, `riserlong`, `cloth`, `bassvs`, `lowhit`, `bigdark`, `bass60`, `impdark`, `stinger`, `slam`), read by `build.py`. Both scripts stop with a clear message when something is missing.

## Locked identity

| Layer | Rule |
|---|---|
| Palette | Lime `#C3DE55`, ink/charcoal `#1F2519`, cream `#F2F1E9`, white. No red. Palette applies to graphics only: the footage grade and the presenter's face are never tinted. Fonts stay: Anton (keywords), Montserrat 700 (labels), Inter (captions) |
| Face cuts | One camera, a new framing every ~2.2 s. Scales cycle `[1.20, 1.50, 1.32, 1.44, 1.25, 1.52, 1.36, 1.46]`, adaptive up to 1.75, two neighbours always differ by >= 0.12. Max 1.5x is soft on 1080p: say so |
| **Eye line** | Every cut puts the eyes on the SAME screen point (540, 650 in 1080x1920), whatever the scale. Framing is STATIC per cut, one `tl.set` each: **no head tracking, no per-0.2 s tweens** (tried and rejected in review: it looked jittery). Eye reference = mean of the first 3 eye samples of the cut |
| Hook (0 - 4.85 s) | No voice. 3 shots 1.50 / 1.55 / 1.80 s, one lime Anton word each (one problem word per shot, e.g. KERJA / LAMBAT / MAKAN MASA, <= 640 px wide, dark shadow), 4:3 centre picture. Black bands above/below hold DIFFERENT footage that swaps on staggered cuts (top 4 clips, bottom 5). Low boom at 0, long riser peaking at the face reveal, cloth + bass hits on the cuts. No text smaller than the keyword (a small kicker word above it failed contrast) |
| Cut-away B-roll | 4:3 centre crop (1080x810 at y 555), enhanced (`hqdn3d` + `unsharp`), with the same footage enlarged, blurred (sigma 34) at 50% over black as backdrop. Scale drift 1 -> 1.05. Only clean shots: no burned-in text (short text is OK if the 4:3 crop cuts it), no logo cards, no light-leak washes, no hidden shot changes |
| Cards | Cream with a 54 px ink grid at 5.5% alpha, small Montserrat label + huge Anton keyword (2-3 words, imperative, previews the next voice line), one lime highlight box (`.hl`) per card, 0.8-1.0 s hold after settle, rise + blur out. Cards never cover a voice line start: the next line begins 0-3 s before the card ends |
| Subtitles | 2 lines max, centred, Inter 700 54 px, white with hard shadow, **under the chin (y 1190-1340)**, no boxes. None over the hook, cards or end wall |
| Name key | Only the first face shot, 2.08 s: lime box with the presenter's name over the brand name in white (`NAMA ANDA` / `NAMA BRAND` in the template). Kept after review |
| Dips | Black 0.83 s with full silence (music and SFX muted) at the problem/solution pivot, black 0.5 s + 0.5 s fade-in before the offer. Hit on return |
| End | Sphere wall (`sphere.mp4`, the student's own 3D video wall, 4:3 on blurred backdrop, a 2-word offer line white 150 px then a follow-up line lime 100 px in the top band) 2.7 s, then charcoal logo card with `logo.png` + "TEKAN LINK" (LINK lime), hold >= 2.2 s |
| Audio | Voice untouched (raw L channel copied to both sides only). Song starts at t = 0 (no silent lead-in) with a beat-aligned splice; low under the voice (-6 dB bed, -26 dB in the offer dip). SFX roles: low boom, long riser, cloth hit, short bass drop, low hit, 60 Hz bass, dark impact, big dark impact, stinger, slam; each different, no swoosh/ting/chime. Final: linear gain only to -14 LUFS, `-c:v copy`, aac 256k |
| Delivery | 1080x1920, 25 fps, SDR BT.709, `-q delivery`. 25 fps because the raw had a 5 Hz duplicate-frame judder: use the `mpdecimate` 25 fps copy (`raw25.mp4`) as the picture |
| Calm | One focal point at a time, muted palette, little peripheral motion (calm, low-stimulus viewing) |

## Storyboard first (must)

Use `storyboard-frames`: 22 frames (hook x3, name key, each card, each dip, B-roll moments, sphere, logo) on 2 sheets, refine frame by frame, render only after the student says "ok storyboard". A render was once stopped because a composition looked untidy: never send a video before every storyboard frame is clean.

## Workflow

1. **Benchmark + plan.** DNA first (done once, in references), then PLAN.md with beat table and card words (format: `references/plan_example.md`); the student approves.
2. **Prep media.** Whisper words (`work/raw_words.json`), 25 fps de-juddered copy, voice L to both channels, eye line (`eyes.swift` -> `eyes_to_json.py`), B-roll clips (`BROLL_DIR=/path/to/finished/videos ./make_broll.sh`, after replacing the example timestamps with clean shots from the student's footage) with contact-strip checks at 6 fps for every clip.
3. **Build.** Edit the config blocks in `build.py`, run `MUSIC=/path/song.mp3 SFX_DIR=/path/sfx /usr/bin/python3 build.py`, `npx --yes hyperframes@0.10.36 check --json` (0 errors; right-edge safe-zone warnings on long hook words are known).
4. **Storyboard** (version it, `--only` for changed frames), loop to approval.
5. **Render** with `run_in_background`: `npx --yes hyperframes@0.10.36 render "$PWD" -o ../output/X.mp4 -f 25 -q delivery --sdr --quiet` (~1 min). Then loudnorm by gain, scan every frame for flashes, ffprobe.
6. 16:9 or 1:1 only if asked (not built).

## Known gotchas

- `/usr/bin/python3` on macOS has PIL + numpy, Homebrew python3 may have neither. ffmpeg in loops needs `-nostdin`; there is no `drawtext`.
- libx264 needs even heights (bands are 1080x556).
- No CSS filters on footage in HyperFrames: bake blur/dim with ffmpeg (backdrops `bg_*.mp4`).
- The render server cannot follow symlinks: copy music and SFX into `assets/` (build.py does this from `MUSIC` / `SFX_DIR`).
- Event aftermovies used as B-roll contain hidden soft shot changes, light leaks, burned text and logo cards. Verify every pick at 6 fps; in the first build several candidate picks failed (logo card, burned text, two light-leak washes, hidden cuts).
- Never use a line or on-screen panel the student marks as off-limits; never cover a client logo.
- Music late-start bug: never `adelay` the song; shift it by splicing on the beat grid (build.py `bake_bed`). The beat grid and hit times in `bake_bed` belong to the first song: measure them again for the student's song.
- Never `pkill` hyperframes globally; kill by PID only.
- Chat upload limits are usually far below the final size (~120 MB): give the file path instead.
- Eye line drifts a little inside long static cuts (avg 80 px, worst 146 px). Fix by shorter cuts, not by tracking.
