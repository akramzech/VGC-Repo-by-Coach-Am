---
name: morph-toon
description: >-
  "Morph Toon": turns any script plus the person's own voiceover into a finished 9:16 flat line-cartoon short (white
  round head, navy quiff, hoodie with their own word on it) that acts with smooth shape-morph expressions, changes
  camera angle every few seconds, shows the point on laptop/phone screens, comment bubbles, lists and graphs, puts real
  before/after footage inside a phone, and has one-line captions, sound effects and music, rendered to a real MP4 with
  HyperFrames. Use whenever the user says "Morph Toon", "style morph toon", "video kartun", "animasi lukisan", "watak
  hoodie", or asks for an animated cartoon explainer / storytelling short from a script or voiceover, on any topic, even
  without naming the style.
---

# Morph Toon

A vertical cartoon short where one character acts out the voiceover. The drawing and motion engine is already built: your job is to direct it. Read the script, decide what the viewer should see on each phrase, write `projek.json`, and let `scripts/bina.py` build, check and render. Reply in casual Bahasa Melayu, matching the user, and avoid technical words unless they use them.

`<skill>` below means the folder that holds this file (`.claude/skills/morph-toon` in this repo). The engine draws everything itself, so there is no `template/` or `references/pipeline.md` to copy: `projek.json` is the only file you write.

## What the student gives

| Item | Needed? | Notes |
| --- | --- | --- |
| Voiceover (mp3/wav/m4a) | yes | Their own voice. It is never processed, only cut where a silent demo is inserted. If they have only a script, ask them to record it; generate a voice only if they ask for that. |
| Script or topic | yes | If only a topic, write a 25–40 s script first and get it approved before they record. |
| Hoodie word and colour | ask once | Default is `VGC` on mustard. Short words (2–6 letters) read best. |
| App or brand logos | when one is named | Official files only (the brand's press kit or the installed app). Never draw a lookalike. |
| Footage or screenshots | only for a demo | For the `telefon` scene. Real material they own. |
| Music | optional | A licensed file they have (their own music subscription or library). |
| Sound effects | no | Synthesised automatically. `sfx/SFX_<name>.wav` in the project replaces one. |

## Requirements

`ffmpeg`, Node.js 22+ (for `npx hyperframes`), Python 3.9+. Transcription uses HyperFrames' Whisper; the first run may download the model (about 500 MB), so tell the student before it does. Fonts and GSAP are bundled. No Python packages needed.

## Workflow

1. **Set up.** Make a project folder (`work/<project-name>/` in this repo), copy in the voiceover as `vo.mp3`, plus any `logos/`, `footage/`, music.
2. **Plan the scenes.** Show a short table: scene, the words spoken, angle, what happens on screen. One row per scene. Wait for "ok". This is cheap to change; a render is not.
3. **Write `projek.json`.** Start from `<skill>/contoh/projek.json`. Read `references/projek.md` for every scene type and field.
4. **Storyboard first (must).** Never render an MP4 before the student replies "ok storyboard". This style makes its own sheets, so the `storyboard-frames` skill is not needed:
   ```bash
   python3 <skill>/scripts/bina.py <project> papan
   ```
   It transcribes if `transcript.json` is missing, builds, runs `hyperframes check`, and saves two stills per scene in `<project>/storyboard/` (the last image is an extra end frame). Open every contact sheet and look for overlaps, clipped text, wrong logo, a screen that does not match the words. Fix, re-run, then show the student with the scene number and caption for each still, and wait for "ok storyboard". If they ask for a change, edit that scene in `projek.json` and run `papan` again.
5. **Render.**
   ```bash
   python3 <skill>/scripts/bina.py <project> render
   ```
   Output is `<project>/output/<tajuk>_vN.mp4`; earlier versions are kept. In this repo, copy the approved MP4 to `output/<project-name>_9x16.mp4`.
6. **Report.** Sample a few frames of the MP4 and look at them. Say what you checked. You cannot hear audio, so ask the student to check the balance of voice, music and effects, and that captions match what they said.

On Windows use `python` in place of `python3`.

## What makes it look good

These came from rounds of correction on the first video, so keep them unless the student asks otherwise.

- **One-line captions, 2–4 words each, 28 characters at most.** No box and no outline; only the highlighted word gets a green or red pill. Three-line captions were rejected.
- **Show what is being said.** Pick the scene type by meaning, not for variety alone: a number falling is a graph, people reacting is comment bubbles, "just do this" is the character talking, a list of steps is a checklist.
- **Captions sit slightly left of centre on purpose**, clear of the buttons down the right side of TikTok and Reels.
- **Change angle every scene.** A scene lasts 2–4 s (1.5–7 s is the range). The same type twice in a row reads as a stuck video. Aim to open on `meja` (the burst of cards is the hook) and close on `tanya`.
- **The character acts, calmly.** Each scene already has a few held expressions that morph slowly. Do not add shakes, quick face swaps or mouth movement driven by volume: that is what made an early version look like a glitch. Override `muka` only when the default feeling is wrong, and keep it to about three changes per scene.
- **Short chips and bubbles.** Text inside drawings is read in a second: 1–3 words.
- **Honest demos.** `SEBELUM` and `SELEPAS` must be their real before and after. Screens, comments and numbers in the drawing are illustrations; do not present invented results or testimonials as real.
- **Own material.** This character and these drawings are the style. Copy only the kind of motion from a reference video, not its character, art, voice or music.

## When no scene type fits

Read `references/babak-sendiri.md` and add one in `<project>/babak_tambahan.py`, so the skill itself stays unchanged. If a `babak_tambahan.py` arrived with someone else's project folder, read it before running: it is ordinary Python and runs on this machine.

## Common errors

| Message | Fix |
| --- | --- |
| `kurang separuh perkataan padan` | The `sarikata` lines must follow the voiceover word for word, in order. If the transcript itself is badly wrong, set `"model": "medium"` and delete `transcript.json`. |
| `baris sari kata terlalu panjang` | Split the line into two. |
| `AMARAN: babak ... pendek sangat` | Merge it with a neighbour. |
| Many warnings from `check` | Normal for this style: `line_unread` (captions follow speech), `container_overflow` (the camera zoom), `text_over_line`, `contrast` on small drawing text and the green pill, and the craft notes. Errors must be fixed. A warning is not a substitute for looking at the stills. |
