---
name: review-produk
description: >-
  "Review Produk": Coach Am's locked 9:16 editing style for turning ONE long product-review take (2+ min, Cam A voice + face,
  Cam B product close-ups) into 2-3 short conversion cuts (25-40 s each, same demo + CTA, different hook/angle: price+quality,
  convenience, unboxing/trust). Pinterest HUD-callout reel DNA: HUD callouts that explain the spoken USP (white tab +
  dotted outlined box typed in, spec stack with icon box + big word + letter-spaced sub-line, dot + thin line to the product,
  thin white tick arc floating outside the product edge), 1-3 word wide-caps subtitles in the CENTRE of the frame, yellow Anton hero
  title, calm zoom on the product (never the same zoom twice in a row), Cam B for wire/cable/button close-ups, callout positions
  that BREAK PATTERN every beat (never always top-left), no price written, CTA "TEKAN LINK" on one line at chest height with the
  creator's own spoken CTA, quiet soundtrack under an untouched voice. Use whenever the student says "review produk", "style review
  produk", "macam video review monitor tu", "pecahkan video review jadi 3", "callout label tracking produk", or asks for a
  product-review / affiliate short with HUD callouts, even without naming it. Built with HyperFrames; renders the real MP4.
---

# Review Produk

First built for a **17" portable monitor** review, Dec 2026: one 2:33 raw (Cam A, 1440x2560, voice + face) plus the same
take from a lower angle (Cam B) became three videos: **A** "Murah Tapi Berbaloi", **B** "Tak Ada Wayar
Berselirat", **C** "Apa Dalam Kotak". Rendered to `output/` (see Delivery).

`template/scripts/build.py` is the latest generator (video C). Copy it into a new project and edit the config blocks (VO,
beats, overlays, SONG); do not rewrite it. `template/tools/` holds the checks (glitch, source jump-cut scan, contact sheet).
Numbers and gotchas: `references/pipeline.md`.

## Locked rules (latest wins)

| Layer | Rule |
|---|---|
| Split | One review becomes 2-3 cuts of 25-40 s: same demo + CTA, different hook and middle. Per cut ONE pain and ONE USP. Plan: A price/quality, B convenience (no wires), C unboxing/trust |
| Cams | Cam A = voice + face + natural-sync moments. Cam B = close-ups (cables, plug-in, screen on, back of the product). When the student says "tunjuk wire guna Cam B", wires always come from B |
| Callout look | White tab label (small caps, white box, black text) + outlined box with dotted texture, text typed in; OR spec stack: 62 px outlined icon box, big word (Montserrat 800 54 px), tiny letter-spaced sub-line with underline. Dot + thin 2 px line from the stack to a product corner when pointing. White only, soft shadow. Yellow `#FFE600` only for the hero title, the VS accent and the icon tick |
| **Position (break pattern)** | **Callout positions change every beat.** Never the same corner twice in a row, never always top-left. Rotate zones: left/right x upper/mid/lower. Choose the zone by content: over dark areas (hoodie, black monitor, dark floor), never over white foam, bright cardboard or box print. A beat with two ideas may use two zones. Coach Am rejected a "template" look twice: check the storyboard sheet for repeated zones before sending |
| Tick arc / "ring" | **No thick coloured ring or rounded rectangle** (Coach Am: "nampak murah"). Use a thin white dashed tick arc (stroke 6, dasharray 4 14, fading to 0 at both ends via a userSpace gradient) floating ~16 px OUTSIDE the bezel, plus a spec stack with icon box and the dot + line. Camera for that beat is static (S = S2) and the corners are MEASURED on a gridded storyboard frame, never guessed. Show it only after the object has settled (last ~2 s of the beat). Never point at a moving object unless tracked; CSRT drifted on a lifted monitor |
| Subtitles | 1-3 words, uppercase, Montserrat 800 46 px, letter-spacing .16em, white, no box, hard soft shadow, **centre of the frame (top 930)** |
| Hero title | Anton, `#FFE600`, one 2-line title + ghost outline word under it, only on the hook. Position varies per video (lower third, top, ...) |
| Camera | Cam source is cover-fitted in a 1080x1920 div, per-beat sine glide S -> S2. Never two similar zoom sizes in a row. Calm, no snaps or shakes. 1.33x is pixel sharp, ~1.5x fine, 1.7-1.8x is soft (only for a short detail close-up like fingers on a button or arm slot). Put the product so it never collides with the centre subtitle |
| No price | Never write a price. Do not hype unverified specs (brightness, colour accuracy). Use only facts from the listing the student showed. Do not use a number the voice says that came from someone else |
| CTA | "TEKAN LINK" ONE line, Anton 150 px, at chest height (top 760). Plus the creator's OWN spoken CTA from the raw ("tekan link yang ada") played from the start of the CTA beat, untouched, with the music ducked. Captions never say "tekan link", Shopee or bio |
| Voice | Raw voice never processed: left channel copied to both sides, segments trimmed on energy dips (10 ms RMS, `snap`), 0.12 s gaps. Whisper medium word times drift 0.2-0.3 s: use them for text, not for cuts. Check source L/R polarity |
| Music | Quiet under the voice (~13 LU below), lifts a little on the silent demo, ducks under the CTA voice, fades out. For a song with loud sections choose a quiet stretch (use envelope per second). No cute SFX: one soft UI click (volume .12) per callout |
| Source hidden jump cuts | The "Retouch" raw has hidden jump cuts. Run `tools/srcscan.py` on each cam (spikes > 20) and keep every beat's source range clear of them (end the beat before, or start the source earlier). Otherwise a ~1 s "glitch" shows |
| QC | Final scan with `tools/glitch.py` (frozen runs, spikes only at planned cuts). `blackdetect` = 0. Loudness -14 LUFS by linear gain only |
| Delivery | 1080x1920, 30 fps, SDR BT.709, `-q delivery`, ~16 Mbps (Full HD is enough, 4K is not needed). Files: `output/<Produk> <A/B/C> - <Tajuk> 9x16.mp4`. Delete older versions when a newer one is saved |

## Workflow

1. **Facts first.** Ask for the Shopee/listing screenshot: size, resolution, ports, cables, what is NOT a strength. Note what the product is used with (e.g. the student's laptop). Decide the 3 angles and one pain + one USP each.
2. **Study the raw.** Whisper (`-l ms -ml 1 -sow -ojf`, medium) -> `words_camA.json`; 2 s contact sheets of both cams (`tools/sheet.py <assets> <out>`); `srcscan.py` for jump cuts; find which Cam B moments show cables, plug-in, screen-on. Check whether audio at the tail is the creator's own vlog (in the first build it was: the demo footage was the creator's own vlog, saying "tekan link yang ada").
3. **Pick voice segments per cut** (3-8 s each) from the raw; total voice ~25-32 s + silent demo 3.8 s + CTA 3.2 s. Snap boundaries.
4. **Build** `build.py`: VO list, beats (cam, source time, S -> S2, focus, target), overlays with distinct zones, SONG + offset, CTA voice. `npx --yes hyperframes@0.10.36 check --json` must be `ok`.
5. **Storyboard** with `storyboard-frames` (`/usr/bin/python3`, set `HF="npx --yes hyperframes@0.10.36"`). `build.py` rewrites `storyboard.json` each run: re-apply frame times, `changed` flags and version after every build. Send the sheet, wait for "ok storyboard" (or an explicit "proceed render").
6. **Render** in the background: `npx --yes hyperframes@0.10.36 render "$PWD" -o ../output/X_raw.mp4 -f 30 -q delivery --sdr --quiet`, then `ffmpeg -af volume=-4.1dB -c:v copy -c:a aac -b:a 256k` (raw lands ~-10 LUFS because the voice is hot; re-measure, adjust the gain if the song changes).
7. **Check** glitch scan, black frames, LUFS, a 9-frame contact strip. Copy to the delivery folder; remove old versions.
8. **Caption** (when asked): BM, "saya + korang", short like speech, pain first then USP, no emoji lists, no AI-sounding lines, no link/Shopee/bio mention, soft CTA, exactly 5 hashtags, <= 150 words including hashtags. Set A/B/C hooks to match each video's pain.

## Known gotchas

- `/usr/bin/python3` has PIL/numpy/cv2; Homebrew python does not. zsh does not word-split `$VAR` lists: use `bash -c`. macOS `sed -i ''`. ffmpeg in loops needs `-nostdin`.
- GSAP tweens of `left/top` fail lint: use `x/y` offsets or SVG paths with fixed coordinates.
- Never `pkill` hyperframes globally; stop by task id/PID.
- Do not render before the storyboard is approved; Coach Am stopped a render once for an ugly ring. Give the student the output path for videos (chat upload limits are small).
- Calm, low-stimulus: one focal point, no flashes, no overlay on the face.
