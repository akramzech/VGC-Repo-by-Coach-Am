---
name: porcelain-ink
description: >-
  "Porcelain Ink": a locked 9:16 style for a talking-head explainer/ad shot in a real room: light porcelain plates with a
  dot grid carry the explanation and the REAL room shows through lower down. The first ~13 s are untouched raw footage,
  then the presenter is cut out pixel-exact onto tinted plates that fade top-to-bottom, with one keyword lockup per sentence
  (Poppins 800 + Archivo Black hero), per-sentence analogy B-roll, slide-left transitions only, iris reveals for
  full-screen B-roll, a remake of the student's own product page and an ultramarine ending with a small raw card. Palette
  porcelain #F5F3EE, ink #0E1330, ultramarine #2D4BFF. Voice untouched, unique soft SFX, a supplied song
  about 14 LU under the voice. Use whenever the student says "Porcelain Ink", "style Porcelain Ink",
  "plat porcelain", or asks for a calm light 9:16 talking-head edit with plates, keyword lockups and analogy B-roll over the
  real room. NOT the dark Premium Black look. Built with HyperFrames; renders the real MP4.
---

# Porcelain Ink

First built for a 97.4 s Malay 9:16 talking-head ad about AI-assisted editing (the message: AI enhances an editor's own technique,
it does not replace it; a manual technique such as a colour grade or LUT becomes a `skills.md` that Claude follows).

**Scope.** Porcelain Ink = the look and the build system of that final cut. The hero devices of that video (colour wheels, LUT cube,
skills.md, the Premiere/CapCut/Claude ladder, the vault door) belong to THAT video. A new video keeps the identity table, the camera
rules, the audio rules and the render rules, and invents its own analogy graphics for its own script.

Where everything lives:
- `references/pipeline.md`: workflow, numbers, plate recipe, transition recipes, mix recipe, gotchas. Read it before building.
- `template/scripts/`: the exact working build. `build.py` (generator -> `hf/index.html`), `mix.py`, `sheets.py`, `headtrack.py`, `person_exact.sh`,
  `transcribe.py`. They are a worked example with that video's times, words and asset names: copy them into the new project, then edit the
  config blocks (SEGS poses, LOCKS lockups, plates_html, JS beats, mix CUES/DUR). Do not write from scratch. Asset paths such as
  `assets/img/logo.png` ("Nama Brand"), `assets/gen/B01.png` and `assets/thumbs/r01.jpg` are placeholders: put the student's own files there.
- `template/hf/`: `meta.json` + `hyperframes.json` for the HyperFrames project folder.
- `template/cues_used_example.txt`: the 59 SFX cues of the worked example (time, peak, role key, what each marks).

## Locked identity

| Layer | Rule |
|---|---|
| Rhythm | **Raw -> plate -> raw -> plate.** First ~13 s = untouched raw footage with text only (so it does not look "high-end edited"). Then plates, one per argument (soft tinted porcelain), with a short raw segment again around 47-53 s, and an ultramarine plate for the ending. The video never stays on one still graphic |
| Palette | Porcelain `#F5F3EE` and soft tints (`#F9F8F4`, `#FBF4E8`, `#FFF6DF`, `#F1F4FA`, `#F3F6F1`, `#EEF0F7`) + ink `#0E1330` + ultramarine `#2D4BFF` (hover `#6C86FF`, deep `#1B2FC4`). **Amber `#FFB020` only** for the skills.md document, SOP stamp and the "30 minit" badge. **Claude orange `#D97757` only** on the Claude logo. Tiny red `#E5271D` pin and green `#1FB66B` tick only. Never black stages (that is Premium Black), never magenta (Astra), never hacker green |
| Plate | `.plate` = full frame, tint gradient + 50 px dot grid (`rgba(14,19,61,.11)`, white dots on blue plates) that drifts slowly the whole time. The tint is masked top-to-bottom with an **eased smoothstep** (opaque to about 24 %, about .6 at 55 %, about .2 at 92 %), so the plate itself fades and the **REAL room gets clearer lower down**. Never blur the room, never darken it. The presenter cut-out stays solid on top |
| Type | **No serif, no decorative fonts.** Poppins 700 kicker (small caps feel, tracking .16em), Poppins 800 headline (ink, one ultramarine word, -.025em), Poppins 600 support line, **Archivo Black** for one hero word (130-190 px, ink or white). Keyword lockups only, never full subtitles. Words blur in one by one (`IN`: y 16, blur 12, .5 s) and leave with a blur (`OUT` .25 s). Stack of 2-3 lines in the wall zone above the cap (y 186-395) while the presenter is raw, and above the head on plates |
| Cards | White `.card` (radius 38, soft ink shadow), pills, dark `#14161D` panels for tools (colour wheels, sliders). Real product views and real logos only (Premiere, CapCut, Claude, the student's own logo). Generated B-roll images (ChatGPT, `B01`-`B08`) are full-bleed with white 6 px border or iris reveal, always stylised, never fake product UI |
| Transitions | **Slide-left only** between plates (`x 1080 -> 0`, .8 s `power3.inOut`) with a swipe SFX; plate dots drift under it. Full-screen B-roll and UI use an **iris** (`clip-path: circle()` open .65-.75 s, close .55-.6 s). **No wave wipes, no cracks, no glitch, nothing sudden or dizzying** (a blue wave and a chaos hook were rejected). The wave code is still in `build.py` but unused: do not call `WAVE` |
| Hook | 0-13.4 s raw footage. Kicker + big ultramarine line + ink support line in the wall zone, one beat per spoken phrase. A "many effects" beat shows previews of **three different past videos** (rounded, white border, slight tilt, real clips) one by one, then fades. The question is answered by a plain "Sebenarnya tak." (no freeze, no crack) |
| Camera | Calm. Pose table `SEGS` (scale, head centre x, head top y) per segment; head-follow **low-passed** (`SMOOTH_S` 2.2 s triangular), zoom amounts compressed (`ZOOM_CALM` 0.7), slides hide every pose change. Presenter alternates centre / right (730) / left (370) so a panel has an open side. Clamp Tx/Ty so no edge is exposed while a slide still covers the raw shot. No snap punch-ins, no shakes. If the student ever sees flicker, remove per-frame tracking: use fixed pivot + key-to-key `power2.inOut` zoom only |
| Footage | The grade, retouch and voice are **never touched**. Tag BT.709. The cut-out is the exact source pixels (`scripts/person_exact.sh`: source YUV + matte alpha, no RGB round trip). Matte only on plate segments, never on raw segments |
| Audio | Voice untouched (the raw was -10.7 LUFS and hot, leave it). 58-70 SFX from the student's own SFX folder, **every cue a different file**, peaks -25...-33 dBFS then `SFX_GAIN` +11 dB; soft clicks, pops, ticks, tings, paper, stamp. **Swoosh/whoosh only on slides.** A song the student supplies (`MUSIC`), looped with a 4 s equal-power crossfade, about **14 LU under the voice**, -3 dB duck on speech, fade in 1 s, fade out 3 s, whole video. Linear peak scale to 0.944 only (no limiter) |
| Ending | Ultramarine plate: white lockups "Direction clear, / ada clarity, / VIDEO HASIL POWER." and a small raw card (the same footage, bottom-left, white border). **No CTA card** unless the student asks. End "macam raw" |
| Calm | One focal point at a time, muted palette, little peripheral motion (calm, low-stimulus) |
| Delivery | 9:16 1080x1920, 30 fps, BT.709. Render `--quality delivery --keyframe-interval 1`, mux the mix with `-c:a aac -b:a 320k -ar 48000`. 16:9 / 3:4 only if asked (rebuild, do not stretch) |

## Beat grammar (what each video needs, per sentence)

Each spoken idea gets ONE plate + ONE analogy graphic that is drawn **on the word that says it**:
manual technique -> instrument UI (wheels, sliders); a list of techniques -> numbered SOP card; "save as a skill" -> an amber document that receives the
lines; time saved -> clock + bar filling + badge; learning loop -> curve with curved text; history of tools -> tabbed ladder with real logos;
the product -> a remake of the student's own product page (grid with real thumbnails, a vault door that opens onto the student's own tool UI);
old chores -> a list struck off one by one with an "AI boleh" stamp. Make new graphics for new scripts; do not copy these.

## Storyboard first (must)

Use the `storyboard-frames` skill before any render: build, snapshot one still per beat (about 58 frames on 8 sheets for a ~97 s ad, 8 per sheet
at 360x640), let the student refine frame by frame, render only after the student says to (storyboard approved). A render made before approval
caused rework on the first build: never render ahead of an explicit "ok storyboard / render".

## Workflow

1. **Plan.** Transcribe (`scripts/transcribe.py`, faster-whisper large-v3 `ms`), snap word starts to the voice-energy envelope (Whisper drifts 0.2-0.3 s). PLAN.md: beat table (time | words | visual | SFX), analogies, plate per argument, what is raw. Ask for the song and the logos needed.
2. **Matte + head track.** `npx hyperframes remove-background raw.mov -o build/matte.webm --quality best` (about 5.5 min for 97 s). `scripts/person_exact.sh` -> `hf/assets/person.webm`. `scripts/headtrack.py` -> `build/headtrack.json`.
3. **Assets.** `base.mp4` (libx264 crf 14 GOP 15 BT.709, no audio), ChatGPT B-roll images, real logos (the student's own as `logo.png`), real product thumbnails, 3 past-video preview clips (`pv1-3.mp4`). Blur anything private (names, IDs, API keys).
4. **Build.** Edit `build.py` blocks -> `hf/index.html`. `npx hyperframes check` (0 errors).
5. **Audio.** Edit `mix.py` (CUES, DUR) and run it with the inputs as env vars: `RAW=build/raw.mov MUSIC=<song> SFX_DIR=<sfx folder> /usr/bin/python3 scripts/mix.py`. It stops with a clear message if one is missing.
6. **Storyboard sheets** with `sheets.py <tag>` -> `storyboard/storyboard_<tag>_N_of_M.jpg`. Iterate. Back up `build.py` before big changes.
7. **Render** after approval, `run_in_background` directly, mux, verify with ffprobe/ebur128, spot-check frames, copy to the student's output folder. Delete older versions only when the student asks.

## Known gotchas

- Run Python with `/usr/bin/python3` (numpy, scipy, cv2, PIL). `glob` breaks on folder names with square brackets (`[...]`): use `os.listdir`.
- HyperFrames: a render started in a `( ... &)` subshell is cancelled; run it directly with `run_in_background`. Never `pkill` hyperframes globally.
- Hide a full-screen layer once the next one covers it (the product-page layer `mi7` must go to opacity 0 at 79.05 or the tool UI shows over the ending).
- Plate fade is the **plate mask**, not a blur on `#base`: this was an explicit correction on the first build.
- Hook text only in the clear wall zone (y 186-395) above the cap; keep chips off the cap and off any logo on the shirt.
- Social safe zone: keep captions/lockups out of the right rail and the bottom UI band; check Reels/TikTok margins on QC frames.
- Never reuse another video's hero effect (see Premium Black battery, Orangy Blues): invent a new analogy for the new script.
- Captions voice: casual Malay, saya + korang, never aku/kau.

## 16:9 landscape adaptation (first tested on a 16.6 s landscape clip)

The identity table stays. Only the layout changes (the portrait numbers above assume 1080x1920).
- **Plate on the open side.** The presenter steps to the right (head x about 1450) or left (about 520) per plate, content stays on the other half (x 100-860 or 1020-1820). The plate fades **sideways** towards him (`mask()` smoothstep: opaque to 38 %, 0.08 at 86 %), so the REAL room shows around him. Mirror the gradient for a left-side presenter.
- **Exposed footage edge.** When the presenter is shifted 300-500 px the base video's edge is exposed; it must sit under the opaque part of the plate. So do not clamp Tx on plate segments, and run the pose glide only AFTER the slide has covered the frame (slide at t, glide t+.62 -> t+1.3).
- **Camera.** No tracking at all: fixed pose per segment, slow pure push (S0 -> S1, about 4-6 %), pivot = median head position of that segment. Do not low-pass a noisy head track.
- **Hook on a dark real background.** Ink text is unreadable on trees: put the hook lockups in a white `.card` (render the card BEFORE the lockups in the DOM, or it covers them).
- **Type.** Same sizes as portrait (kicker 30-34, headline 104-150, hero Archivo 130), left-aligned blocks (`x`, `w`, `al` options on LOCKS), keep the head clear (check the last frame: the presenter drifts and can overlap a long hero word).
- **Short videos.** A 16 s script gets 4 slides and about 23 SFX cues; the raw hook shrinks to the first spoken sentence (about 2.5 s). `hyperframes check` will warn `line_unread` for lines held under 1 s: accept it when the voice itself says the line that fast.
- **Source.** Use the supplied raw as is (it is already cut and punched in). Do not reframe a landscape raw to 9:16 unless asked: a 608 px crop upscaled 1.78x is soft.
