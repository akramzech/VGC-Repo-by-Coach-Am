---
name: solid-page
description: >-
  "Solid Page": a locked style for a single-camera talking-head ad (60-90 s) based on a talking-head ad reference.
  Three modes cut tightly to the voice: A = presenter cut-out with a wall of the student's own videos (3D orbit or flat
  drifting columns) and huge white/yellow words BEHIND the head; B = white top strip with ONE blue word above a
  full-bleed dark band holding an animated graphic invented per sentence (real app logos, counters, panels); C = solid #0100FD with one giant white word. Camera zoom is anchored on the EYE POINT so the eyes
  never move, and the zoom follows the emotion. Native 9:16, or 16:9 first then 1:1/9:16 from one generator. A calm
  instrumental low under the voice, soft clicks/thuds only. Use whenever the student says "Solid Page", "style Solid
  Page", "macam Solid Page", or asks for a talking-head ad with blue-word stages, full-screen animated analogy graphics
  and words behind the head, even without naming it. Built with HyperFrames; renders the real MP4.
---

# Solid Page

First built for a 66 s landscape talking-head ad (16:9 + 1:1 + 9:16), then re-used with all-new graphics for an 80 s
native 9:16 talking-head ad. The identity below is locked. The beats, words and graphics change with every script.
Details and recipes: `references/pipeline.md` (build, timing, audio, assets) and `references/graphics.md` (graphic
catalogue). Working code: `template/native_9x16/gen.py` (native 9:16, newest, start here) and
`template/landscape_16x9_1x1_9x16/gen.py` (landscape 1920×1080 with `FMT=1x1` / `FMT=9x16` variants). Both are the
worked examples: copy them to `<project>/src/` and re-script; asset paths in them are placeholders for the student's
own files (`assets/logo.png` = the student's own logo, `assets/logos/*.png` = real tool logos, wall sprite sheets built
with `scripts/make_sprites.sh`).

## The look (do not change)
- **A (presenter):** presenter video z1, wall z2, words z3, cut-out z4 (+ desk strip), so words sit behind the head.
  Words: Inter 800, white, ~160-250 px, behind forehead/cap. Wall = 3×4 orbit cylinder of the student's videos (sprite sheets
  that PLAY) or a flat marquee of columns drifting up/down (yellow #FFE600 words with hard shadow). Alternate the two so
  consecutive presenter windows never look the same. **The hook (first ~5 s) has NO wall**: only the room and the words.
- **B (stage):** white top (560 px of 1920), one blue word `#1F1FE6` (Inter 800, ≤118 px) slides in blurred per spoken word,
  below it a full-bleed dark band `#0c0c0e` (no bottom border) with ONE animated graphic. Band scales .55→1 with blur-in.
- **C (solid):** `#0100FD`, one giant white word with glow. Use once or twice for an emotional beat ("tak ada masa").
- Cuts happen exactly on word onsets. Hard cuts between modes, no fades, no white flashes.
- Keep it calm and low-stimulus: one focal point, little peripheral motion, no shakes.
- **Voice is never processed.** No grade/overlay on the face. Captions/words never over the face or a client logo.

## Camera (eye-level rule)
`#camP` (presenter) and `#camF` (cut-out + desk) both get the same `scale` tween with `transform-origin` = the eye point
(measure it from a real frame, e.g. (554, 650) in 1080×1920). Eyes then stay on the same screen point at every size.
Zoom by emotion: slow push-in on tension/pain (1.00→1.18), pull out on relief/solution (back to 1.00), neutral list
reading ~1.05, firm advice push to ~1.22, soft push at the call to action. Sine glides only, waypoints at window
boundaries (the presenter is hidden during B/C so the glide is invisible there). Range 1.0-1.22 is safe for a 1440×2560 source.

## Graphics rule (must)
**Every animation, full-screen B-roll and element is invented from the new script.** Never reuse the worked examples'
graphics (battery, plan cards, storage piles ...) for a new video. Say each app/brand name → show its REAL logo (take the
icon from the installed app, e.g. on macOS `/Applications/<App>.app/Contents/Resources/*.icns` with `sips -s format png`,
or from Wikimedia Commons after the student said yes to downloading; never draw fake brand marks). "DaVinci vibe" for
colour grading / fonts / timeline: dark graphite windows, colour wheels + RGB parade, font list with moving highlight,
multi-track timeline with red playhead and diamond keyframes, viewer with thirds grid + zoom + blade cut. Inspired by,
not a copy of, the real UI. Use the student's own footage in previews (grab a frame of the raw, don't use stock).

## Storyboard first (must)

Make storyboard frames with the `storyboard-frames` skill (`.claude/skills/storyboard-frames/`) before any MP4 render, draft or delivery:
1. Build the composition.
2. Snapshot one still per beat onto numbered sheets.
3. Let the student refine frame by frame.
4. Render only after they reply "ok storyboard".

## Workflow
1. Probe raw (`ffprobe`), `scripts/transcribe.sh <project> <raw>` (Malay, medium model) and write a beat table: window,
   spoken line, graphic, camera move. Tell the student the plan and wait for "ok pelan".
2. Start `scripts/prep_matte.sh <project> presenter.mp4` in the background (≈7 min per 80 s; keep it running with run_in_background).
3. Assets into `<project>/hf/assets/`: build the wall sprite sheets from the student's OWN videos with
   `scripts/make_sprites.sh <project> orbit NN <video> [start]` (→ `spr2/sNN.jpg`, 9:16, 360×640 frames, plus `wallNN.jpg`)
   and `scripts/make_sprites.sh <project> tile NN <video> [start]` (→ `spr3/sNN.jpg`, 16:9, 480×270 frames); the numbers
   the templates expect are listed in `references/pipeline.md`. Add the student's own logo as `logo.png` and real tool
   logos in `logos/`.
4. Copy the template's `gen.py` + `mix.py` to `<project>/src/`, edit `gen.py` (DUR, windows, word lists, eye point, one
   `ui_*` function per B stage). `python3 src/gen.py`, then `npx --yes hyperframes@0.8.212 check` = 0 errors.
5. Storyboard with `scripts/storyboard.py <project>/hf` (Python with Pillow; plan in `hf/storyboard/storyboard.json`) and the
   `storyboard-frames` skill; fix, re-snapshot only changed frames.
6. After "ok storyboard" (or "terus render"): foreground `hyperframes render --quality delivery --fps 30 --video-bitrate 14M`.
   Edit `src/mix.py` for THIS video first: DUR, window names and every SFX timestamp in it are from the worked example
   (the native template reads DUR and window starts from `src/windows.json`, the fixed seconds still need editing).
   Then `MUSIC=<song> SFX_DIR=<sfx folder> python3 src/mix.py <video_only> <out>`. Check LUFS/peak and sample 8-13 frames of the real render.
7. Save to the student's content folder and keep only the latest version (move replaced versions to the system Trash,
   do not hard-delete). Very large files may not send to a phone: make a smaller copy if needed and say so.

## Hard-won rules
- **Unique element ids across the whole page.** A reused id (`mc0` in two stages) made GSAP hide the wrong element.
- Voice-energy snap must be safe: search ±0.20 s, require a ≥10 dB rise, keep words monotonic (min 0.18 s apart) and clamp
  word starts to their window start. A looser snap stacked two words on one onset.
- A `<video>` cannot sit inside another *timed* element; videos inside `preserve-3d` render black, so walls use sprite
  sheets stepped by a GSAP proxy `onUpdate` (stateless seek).
- Render in the foreground (background render was cancelled). Never `pkill hyperframes` globally.
- Spell the product "Claude" (Whisper writes "cloud") and "team" (not "tim"). Copy in saya/korang voice, not aku/kau.
- If the source voice is quiet (the 9:16 example: -19.5 LUFS) raise the whole mix +4 dB with `alimiter=limit=0.89`, target ≈ -15 LUFS.
- No CTA end card when the student wants to end on the face.
- The landscape template reads `src/snaps.json` (pre-computed onset snaps); the native 9:16 template computes the snap itself from `src/voice.wav`, so prefer the native template.
