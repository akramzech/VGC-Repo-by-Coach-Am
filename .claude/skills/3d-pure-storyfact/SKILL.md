---
name: 3d-pure-storyfact
description: >-
  "3D Pure Storyfact": turns a surprising TRUE fact into a 9:16 real-3D animated short (60-90 s) that is nothing but story: no niche, no soft sell, no CTA. One character wants one thing, Tapi/Jadi carries it, and the last line flips the fact back on the viewer. Real Three.js 3D made by code (no AI video, no Blender), tilted red / straight green word labels, no captions, the student's own voice, and a film-style score with foley for every situation. Use whenever someone says "3D Pure Storyfact", "Pure Storyfact", "storyfact", "style Jerung Salah Orang", "macam video jerung tu", "buat video fakta 3D", "animasi 3D pasal fakta", or hands over a fact, myth, documentary or link to become a 3D story short. For hikayat, legends and subtitled 3D cartoons use 3d-storyteller; for painted 2D stories use high-end-story; for flat hoodie cartoons use morph-toon.
---

# 3D Pure Storyfact

A true fact told as a story, in real 3D made by code. The viewer should finish it, be surprised, and send it to someone. That is the whole job: it is awareness content, meant to widen the pool of people who find the student, so a business lesson or product bridge works against it. For a video that sells, pick another style.

Reply in casual, simple Bahasa Melayu unless the student writes in another language. `<skill>` is the folder holding this file; in this repo that is `.claude/skills/3d-pure-storyfact`. `py` is the Python that `setup.sh` prepared: `/usr/bin/python3` on a Mac, `python` on Windows. Every project gets its own copy of the engine, so there is no `references/pipeline.md` to look for.

Look at `contoh/jerung/helaian.jpg` before you start. It is the approved film, and the standard to match.

## Needs a computer

Tested on an Apple Silicon Mac only, where the 80-second example renders in about a minute (M3 Pro). Windows and Linux are supported in the code but untested, so say so. A cloud or phone session has no graphics chip: write the script and `projek.json` there, and render on a laptop. The first time, `baru.sh` reports that three.js and esbuild are missing; after the student agrees, run the `npm install` line it prints (one time, both free and open source). Chrome comes from `npx hyperframes browser ensure`, which `setup.sh` already ran.

## Workflow

Approvals: the script, the storyboard, the preview. Do not skip ahead of one; each is cheap to change before its gate and expensive after it.

1. **Topic and facts.** Write with REN Story in `vgc-master-knowledge` (Part 1 §5A: R.E.N. hook, WTS chain). Open the real sources and keep them in the project. If the topic came from someone's video, take the topic only: write new sentences, and drop any claim you cannot confirm yourself.
2. **Script, then lock it.** 150–200 spoken words. See "The story" below. Once locked, do not change a word, and say so if the recording differs.
3. **Start the project.** `bash <skill>/scripts/baru.sh work/<name>` copies the engine and checks the tools. If something is missing, ask before installing it. Add the word `contoh` at the end to get the shark film instead, to look at how it is built.
4. **Beats.** Fill `projek.json` (fields below): 12–16 shots, a new picture every 2–6 s, with estimated times (155 words a minute). Give each shot one label at most.
5. **Build the shots** in `src/beats.js`, and the story's own characters in `src/watak.js`. Read `references/kit.md` first. The template's three shots are placeholders; replace them. Look at your work constantly: `py bina.py lihat "3:t=.5,2"` takes seconds and writes `semak/lihat.jpg`, with full-size frames in `semak/penuh/`. Stills are taken from `tick`, so write at least the pose at the storyboard moment now; the acting comes in step 10.
6. **Supervisor check, three rounds.** Do not show 3D until it has been inspected like a supervisor would, three times. Round 1 anatomy and shape, round 2 placement and light, round 3 every frame at full size (`semak/penuh/` or `papan/frames/`). Fix between rounds. Checklist below.
7. **Storyboard.** `py bina.py papan` makes the numbered sheets, so the `storyboard-frames` skill is not needed. Look at them, send them, wait for "ok storyboard". Changes: edit, raise `versi`, then `papan 3 7` redraws only those and marks them DIUBAH. If there is a reference video, put 3–4 of its frames beside yours for comparison.
8. **Voice.** The student's own recording saved as `audio/vo.mp3`, one take, unprocessed. If they would rather use a voice they own on ElevenLabs, use `elevenlabs-voiceover` with their own key and say the credit estimate first. Never use another person's voice.
9. **Real timing.** `py bina.py transkrip audio/vo.mp3`, then set `t0`/`t1` and label times on the actual words (video time = VO time + `lead` + any `jeda` before it). Shots must join without gaps; the tool refuses otherwise.
10. **Motion.** Finish each `tick`: arrival, acting, reaction, camera. Then `py bina.py gerak` shows six moments per shot. A still hides hands through bodies, props that vanish, and cameras inside grass.
11. **Clips.** `py bina.py klip` renders everything; `klip 6 9` redoes two. Time one shot first and tell the student the honest total.
12. **Sound.** Read `references/bunyi.md`, collect the files, write `bunyi.py`, run `py bina.py bunyi`.
13. **Preview.** `py bina.py preview 1` joins, writes a phone copy under 30 MB, and checks it. Read the transcript against the script and look at the sheet. Send the phone copy and say what you could not verify.
14. **Final, after the student approves the preview.** `py bina.py final 1` exports the same clips and mix at higher quality and proves it matches. It refuses if anything changed since that preview, because the student approved what they saw. Copy the result to `output/<name>_9x16.mp4`.

## The story

These rules come from comparing the first draft, which was hard to follow, with the version that was approved.

- **One character, one want, said out loud.** "Ada seekor jerung putih. Dia lapar. Dia nak makan anjing laut."
- **Every step is a spoken "Tapi" or "Jadi".** If two sentences only connect with "dan lepas tu", the chain is broken.
- **Hook:** a famous name or common belief, a number that breaks it, then the question "kenapa…?".
- **Mirror and flip:** the character's mistake turns out to be ours too, then the numbers are turned around, and the film ends on a question. No answer, no CTA.
- **No bridge to business, editing, marketing or the student's niche.** It is purely a storyline.
- **Plain spoken Malay.** Short sentences you would say to a friend. Numbers as words in the script.
- **Do not invent** causes, feelings of real people, numbers or quotes. "Saintis kata, sebahagian…" is honest; "saintis buktikan semua…" is not.

## The look

- **Real 3D**, and never call a 2D move 3D.
- **Body from life, eyes from cartoons.** Study photos of the real animal or object and match its proportions; put all the comedy into the eyes, lids and mouth. A soft toy version of the shark looked strange and was dropped.
- **Labels only.** Two to four words, capitals. Red and tilted = problem. Green, straight and starting with "+" = action or answer. They have to carry the story with the sound off. No captions, no meters or icon bars.
- **Vary the camera's place**, not just its size: above, below, inside the mouth, over the shoulder, split screen. Never two similar shots in a row.
- **Each mood has its own light:** day for comedy, gold for danger arriving, dusk for regret, dark water for the ending.
- **Always moving, one main action per shot**, landing on the word that names it.
- **One held second of black silence** at the peak.

## Supervisor checklist

- Anatomy: right number of fins, limbs and fingers; joints connect; teeth sit in gums; eyes look at the thing they are meant to see.
- Nothing floating, sunk, clipped, inside-out, or with light leaking through a seam.
- Subject large and readable at phone size within half a second. Not cropped at the snout or the hands.
- Label clear of faces, spelled right, within the frame. Nothing vital in the top 170 px, the bottom 400 px or the right edge, where the app's buttons sit.
- The key action is actually visible: if the line says it stings, we see the sting, and the other character reacts.
- No empty frame at the start of a shot: something is already there or arriving in the first 0.3 s.
- Same character, same clothes, same props across shots.
- Say plainly which shots you checked only as stills.

## projek.json

```json
{"tajuk":"…","slug":"…","versi":1,"fps":30,"total":79.8,
 "gambar":{"poster":"gambar/poster.jpg"},
 "vo":{"fail":"audio/vo.mp3","lead":0.6,"jeda":[{"pada":29.95,"saat":0.7}],"naik":[{"dari":68,"ke":72.9,"db":2.5}]},
 "beats":[{"id":"1","t0":0,"t1":3.2,"ayat":"…","visual":"…","label":{"teks":"MAKAN ORANG?","jenis":"merah","masa":0.95},"hud":"biasa","papan":1.6}]}
```

`label.masa` and `papan` (the storyboard moment) count from the start of the shot; `jeda.pada` counts inside the VO file; `naik` uses video time. `hud`: `biasa` (light vignette), `teropong` (blurred point of view), `belah` (split screen bar), `gelap` (heavy vignette), `tiada`. `gambar`, `jeda`, `naik`, `label`, `hud` and `papan` are optional.

## Rights and honesty

- From a reference video take the visual language: pacing, label style, camera ideas. Never its footage, characters, logo, voice, music or text. Respect access settings; do not get around a login.
- Posters, logos and photos of other people's work appear only if the student supplies them and has the right to use them. Otherwise draw your own version in code, as shot 1a of the example does with its poster.
- Keep observed, estimated and unknown apart when you analyse a reference.
- You cannot hear the audio. Report measurements and the transcript, and ask the student to listen with headphones.

## Files

| Path | Use |
| --- | --- |
| `references/kit.md` | every world, prop, character and motion call, recipes by shot, traps. Read before step 5 |
| `references/bunyi.md` | score, foley, levels, costs, checking. Read before step 12 |
| `contoh/jerung/` | the approved film: `skrip.md`, `projek.json`, `src/beats.js`, `src/shark.js`, `bunyi.py`, `helaian.jpg`. Take staging and technique; a new story gets new characters. `baru.sh <folder> contoh` makes a copy whose pictures render as they are, with a poster drawn in code; the voice, music and effects are not included, so `bunyi` will list files it cannot find |
| `contoh/lebah/` | four test shots of a honeybee: a land animal, macro scale, a big hand. A technique test, not a finished film |
| `template/` | the engine copied by `scripts/baru.sh`. `py bina.py` lists every command |
