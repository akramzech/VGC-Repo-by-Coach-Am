---
name: high-end-story
description: >-
  "High End Story": turns a story, legend, brand story or true event into a 9:16 hand-painted animated short with no footage: a soft storybook look drawn entirely in code (warm painted skies, hand-inked characters, paper grain), the student's own voice-over, captions that follow the voice, film-style layered sound effects and a sparse score, a numbered storyboard for approval, then a real MP4. First made for "Sumpahan Mahsuri" (63 s, 23 scenes). Use whenever the user says "High End Story", "style Mahsuri", "macam video Sumpahan Mahsuri", "buat story animasi", "animasi lagenda / sejarah / kisah", "animasi lukisan tangan", or asks for an animated storytelling video from a script or topic where no footage exists, even without naming the skill. For flat hoodie-cartoon explainers use morph-toon; for real 3D cartoon scenes use 3d-storyteller; for talking-head edits use the other styles.
---

# High End Story

A story video where every frame is drawn in code, so there is nothing to film. Reply in casual, simple Bahasa Melayu unless the user writes in another language.

`<skill>` below is the folder that holds this file; in this repo that is `.claude/skills/high-end-story`. The template is ready, so there is no `references/pipeline.md` to look for. Work in `work/<name>/`.

Companions in this repo: `vgc-master-knowledge` (script, REN Story method, standing rules) and `storyboard-frames` (the review gate; this skill makes its own sheets, so you only need its approval rule).

## One download before the first video

The drawing engine (ink lines, painted regions, renderer) is **not in this repo**. It is the free "Bonus style skill" by Paul J Lipsky, and the student gets it from him: `references/enjin.md` has the steps. `new_story.sh` looks for it, and stops with instructions if it is missing. Tell the student this at the start. Never copy his files into this repo, a shared folder or another download.

## What the user gives

| Item | Needed? | Notes |
| --- | --- | --- |
| Story, topic or script | yes | A topic is enough to start; write the script with them. |
| Voice-over (mp3/wav) | yes, before drawing | Their own recording, or a voice they have the right to use (the `elevenlabs-voiceover` skill works with their own account; say the credit cost first). It sets every scene's length. Never process the voice. |
| Sound effects | optional | Files they may use, in `sfx/` or a folder named in `SFX_LIB`. Without them, every effect is synthesized. |

Tested on a Mac. It draws with an ordinary headless browser, so no special graphics chip is needed; Windows and cloud sessions are untested, so say so.

## Workflow

Two approvals: the script, then the storyboard.

1. **Script.** Use the storytelling part of `vgc-master-knowledge`. One emotional thread, spoken Malay (not report language), hook in the first two words, and an early detail that changes meaning at the end. Facts only from sources you opened; legends have versions, so say so. Get the script locked.
2. **Project.** `bash <skill>/scripts/new_story.sh work/<name>`.
3. **Voice.** Save the approved voice-over as `vo/full.mp3`.
4. **Timing.** `bash <skill>/scripts/words.sh vo/full.mp3`. Then fill `src/beats.json`: `duration` (voice + 0.4 s lead + about 2 s hold), `times` (scene starts, on the phrase that introduces them), `caps` (`[start, end, text, style]`, times inside the voice file; fix the spelling against the script), `endcard`.
5. **Draw.** One `S_()` per time in `src/10_shots.js`. Aim for a new picture every 2-4 s. Reuse the helpers in `04_kit.js`, `06_world.js` and `07_story.js`; replace the characters and props in `05_figures.js` (those are Mahsuri's) with new ones for this story. Read `references/craft.md` inside the engine folder before the first scene. Quick look: `node build.mjs && node render.mjs --stills 1,4.5,9`.
6. **Sound.** Write `audio/cues.py`, then `./py audio/cinema.py` (writes `build/audio.wav`). It ducks everything under the voice and lists which effects were synthesized.
7. **Storyboard.** Edit `storyboard/storyboard.json` (BM `line` and `visual` notes), then `node build.mjs && node storyboard.mjs`. Look at every sheet yourself, send the sheets with an mp3 of the mix, and wait for "ok storyboard". For changes: edit only the named scenes, bump `version`, set `changed`.
8. **Render.** `node build.mjs && node render.mjs --out output/<name>-9x16.mp4`. Check `build/review/contact-*.jpg`, length and loudness. Make a smaller copy too if the file is over 30 MB (`ffmpeg -i in.mp4 -b:v 2800k -c:a copy small.mp4`), because large files are hard to send to a phone. In this repo, copy the approved MP4 to `output/<name>_9x16.mp4` at the repo root.
9. **Hand over** with a post caption that names the sources and anything unverified. You cannot hear audio, so ask the student to listen once with earphones.

Do not render the full video before the storyboard is approved.

## The look

- Soft painted skies (`DUSK`, `MORN`, `STORM`, `NIGHT` in `06_world.js`), paper grain, hand-inked cel characters, slow camera pushes, characters on twos (`on2(t)`).
- Each mood gets its own sky: warm morning for blessing, storm for loss, night for waiting.
- Keep it soft. A harder flat poster look with heavy outlines was tried and rejected.
- Serif captions with a dark stroke near y = 1500 (under faces, above the app's buttons). Styles: `""` normal, `"y"` yellow for the punch line, `"big"` for the hook, `"mid"` for one or two key phrases.
- All designs are original. Never copy characters, creatures or shots from existing films.

## Sound that feels like film

Layer each event instead of dropping one effect on it: movement (whoosh or swish) + contact (impact) + weight (low boom), peak-aligned on the picture. Under it, one ambience bed per scene. Before a reveal, use a riser or a moment of near silence; repeated hits get heavier each time. Heartbeat, breath and whispers carry inner moments better than more booms.

## Lessons from the first video

- People who matter must be large and in the foreground. Small figures between bigger silhouettes read as nothing.
- Check captions against faces on the sheets.
- Background plates are taller than the frame (2340) so camera moves don't show black edges.
- Rushed, formal scripts were rejected. Let lines breathe.
- Every frame depends only on `t`: no clocks, no `Math.random`. Use `RNG(seed)`.

## Rights and care

- If the user gives a reference video, take its craft (pace, light, structure), not its characters, voice, music or text.
- Depicting prophets or sacred figures as characters is offensive to many in this audience. Ask first, and suggest places, objects or light instead.
- End where the story ends: no CTA, offer or brand unless this user's script has one.

## Worked example

`references/example-mahsuri/` holds the scenes, sound cues, beats and storyboard of the finished video. To see it move: `bash <skill>/scripts/new_story.sh work/contoh-mahsuri contoh`, then steps 6-8 (it has no voice file). Read `10_shots.js` for staging ideas (split screen, rumour as surrounding silhouettes, a payoff that brings the early coins and rice back), not to copy.
