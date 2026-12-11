# Red Blue Grade: the BEFORE / AFTER video (companion, 9:16)

Source project: `template/before_after/index.html` (+ `example_storyboard_p1/p2.jpg` as the approved storyboard). Inputs: the approved
final (`final.mp4`, audio kept), the student's REAL raw file, a background photo chosen by the student.

## Structure (166 s, one continuous video, both videos keep playing)
1. **0-~11 s hook = full-screen slider.** Cards are full-bleed 1080x1920 (no margins, no corners, no photo visible). The edit side opens from the right edge to 50% (0.4-1.4 s), then glides left at 8.5-9.5 s so the whole ChatGPT card is revealed (a fixed 50% cut leaves half-words that read as a text glitch). Pills "Sebelum" / "Selepas" at the top; the pill "Sebelum" fades when the line passes. Left side = the raw PLATE (see below).
2. **~11-12.4 s transition = Option A "pull-back":** both cards leave the full-screen frame in ONE move (same start, same `expo.inOut` ease, 1.4 s), the line fades, the photo fades in over 1.2 s while zooming from 1.18 to 1. Cross-fade the left card from the plate to the REAL raw at 11.3-11.8 (same footage, same moment, hidden by the motion). Other options the student saw: B "deal from the stack", C "push-through" (preview clips = 3 s renders with `--start/--end`).
3. **After:** small raw card bottom-left (scale 0.259, x 60 y 700, label "Sebelum") + big edit card right (scale 0.593, x 380 y 380, pill "Claude edit" with the Claude logo). Background = the student's photo, brightness -10%, no blur.
4. **Montage window:** the raw card dims with a solid dark layer (not transparency, or the photo shows through) and the raw pauses; it resumes when the presenter returns.

## Raw sources (important)
- The hook keeps the **raw plate** (a-roll rendered from the ad's own composition with the grade removed and all graphics hidden: copy the project, strip `data-color-grading`, add CSS `#root > *:not(#cam){display:none!important}`). Hiding `#cam > *` makes it black.
- After the split the Before card plays the student's **real raw file**, cover-cropped to portrait at the same crop as the ad (`#cRaw .rv{left:-1190px;width:3413px;height:1920px}` for a 1920x1080 raw with the presenter near x 975).
- Sync: run `scripts/align_raw.py RAW final.mp4`. In this project raw time = edit time until 123.0 s, then the edit froze the a-roll for 14.58 s: raw clip 1 = 0-123.0 at 0, a still of the raw frame at 123.0 held 123.0-137.58, raw clip 2 = media-start 123.0 at 137.58 (so the raw ends with the edit).
- Never use edited footage as "raw" after the student supplied the original file (but keep the approved hook as it was).

## Build and render gotchas
- Render server cannot follow symlinks: copy assets (`cp -Rc`). Snapshot works with symlinks.
- Slider = `clip-path: inset(0 0 0 X%)` on a WRAPPER around the edit card, driven by a proxy object and an `onUpdate`; never put a CSS transform on a GSAP-animated element.
- Use `data-media-start` for the second raw clip; use one video per timed segment, never seek.
- Render: `scripts/render_final.sh <hf_dir> <final.mp4> <out.mp4>` (CRF 14, PNG frames, original audio remuxed, black/duplicate-frame check, phone and 25 MB chat copies). The full file is ~140 MB: chat only accepts 30 MB, so send the chat copy and give the path of the full file.
- Check at the end: 0 black frames, 0 identical consecutive frames, -12.4 LUFS / peak -1 dBFS (same as the source), frames at the transition (10.8-13 s) and the montage window.
