---
name: 3d-storyteller
description: >-
  "3D Storyteller": turns a script plus voiceover into a finished 9:16 story video with REAL 3D cartoon rendering (animated-film look: sculpted characters with hair strands, cloth, soft light, sea, ships, giant bird, houses, mountains) AND its motion (characters breathe, blink and gesture, sails and capes move, waves roll, camera glides), made entirely by code, with no AI image or video generation and no Blender. Adds pop-in subtitles, music and sound effects, and renders the real MP4. Use whenever the user says "3D Storyteller", "video 3D kartun", "style Merong", "macam video Merong Mahawangsa", "3D macam filem animasi", "animasi 3D guna code", or wants a hikayat, sejarah, legenda, cerita rakyat, brand story, kids' story or any narrated story shown as 3D animation, even if they only hand over a script or voiceover and say "buat video 3D". Not for flat 2D cartoons (use morph-toon) or edits of real footage.
---

# 3D Storyteller

One story, told in 3D scenes that are modelled, lit, animated and path-traced by code. The engine, characters, props and motion helpers are built already. Your job is to direct: decide what the viewer sees on each line, write the scenes in `babak.js`, look hard at the pictures, and let `scripts/bina.py` do the rest.

Reply in casual, simple Bahasa Melayu unless the user writes in another language. `<skill>` below is the folder that holds this file; in this repo that is `.claude/skills/3d-storyteller`. `py` is a Python that has numpy and Pillow (the one `setup.sh` prepared: `/usr/bin/python3` on a Mac, `python` on Windows). The engine is ready and every project gets its own copy of the kit, so there is no `references/pipeline.md` to look for and no template to copy by hand.

## Needs a computer with a GPU

Scenes are path-traced on the graphics chip, so this style renders only on the student's own computer. Tested on an Apple Silicon Mac; Windows is supported in the code but has not been tested, so say so. Claude Code on the web, on a phone, or any cloud session has no GPU: there you can write the script, the scene table, `projek.json` and `babak.js`, but not make pictures. Say this at the start, before the student spends time, and offer `morph-toon` (flat 2D cartoon) if they have no suitable computer.

## What the user gives

| Item | Needed? | Notes |
| --- | --- | --- |
| Voiceover (mp3/wav/m4a) | yes, before motion | Their own or licensed. Never processed. Without one, set `"tempoh"` and plan from the script, but get the VO before the full render because it sets every scene's length. |
| Script | helpful | Gives the correct spelling for subtitles. |
| Music | optional | A licensed file they have (their own music subscription or library). Do not buy, download or accept a licence for them. |
| Sound effects | no | 14 are synthesised. A file `sfx/<name>.wav` in the project replaces one. |
| Pictures or logo shown inside the story | only if a scene needs one | Real files in `gambar/`. Never draw a lookalike logo. |

## Workflow

1. **Check the computer once.** `py <skill>/scripts/bina.py semak`. It lists what is missing. Ask before installing anything.
2. **Start a project.** `py <skill>/scripts/bina.py work/<name> baru`, copy in the VO as `vo.mp3`. Each project gets its own copy of the kit, so improving one video never changes an older one.
3. **Transcribe.** `… transkrip` prints every word with its time. Scene cuts go on those times.
4. **Scene table.** Show a short table: scene, time, words spoken, what we see, what moves. Wait for "ok". Changing a row here is free; changing it later costs a render.
5. **Write `projek.json` and `babak.js`.** Read `references/kit.md` first (every prop and character option, with a picture catalogue), and `references/projek.md` for the JSON fields. `contoh/merong/` holds the 15 scenes of the first film: find the closest one in `contoh/merong/babak.jpg`, then open its code in `shots.js` + `anim.js` and adapt it. New story, new characters and objects: do not reuse Merong himself.
6. **Look, fix, repeat.** `… lihat 3` renders scene 3 in about 10 seconds. Open `semak_lihat.jpg` every time and judge it against the checklist below. This loop is where the quality comes from; expect 2–4 rounds per scene.
7. **Storyboard (must).** `… papan` makes numbered sheets with the real subtitles, so the `storyboard-frames` skill is not needed. Check them, send them to the student, and wait for "ok storyboard". For changes: `… papan --only 3,7`.
8. **Motion.** Write or refine `gerak` for each scene (`references/gerakan.md`), then `… uji`, which shows six moments per scene in one sheet. A still picture hides problems that only appear mid-move: a hand through a body, a camera inside a tree.
9. **Render.** `… render` in the background. It runs two scenes at a time and resumes if stopped. Tell the student the honest time first: on an M3 Pro it averages 2.3–2.9 s per frame overall, so about 70–85 minutes for each minute of video. After a minute of rendering, count the frames and give a better estimate. Run it with `caffeinate -i` so the Mac does not sleep.
10. **Finish.** `… siap` joins the frames, adds subtitles and sound, writes a full copy and a phone copy to `output/`, and checks length, black frames, frozen frames and loudness. Open `semak_akhir.jpg`, then look at frames around the joins before sending. In this repo, copy the approved MP4 to `output/<project-name>_9x16.mp4`. You cannot hear audio, so ask the student to check the balance of voice, music and effects.

Do not run the full render before the storyboard is approved, unless the student says to skip it: it is the one slow step.

## What makes it look like a film

These came from rounds of correction on the first video, so treat them as the house style.

- **Smooth, joined forms.** Bodies must read as one sculpted shape, never as balls and cylinders pushed together. New props use `surf`, `mesh` (SDF with `smin`) or `rbG` rounded boxes, not bare `BoxGeometry`.
- **Warm key, cool fill, one bright rim.** A sky preset plus one or two `rect` lights. A flat scene almost always lacks the rim light behind the subject.
- **One clear subject**, large in frame, with foreground, middle and background. Vary shot size from scene to scene: wide, medium, close.
- **Faces and hands stay clear.** Subtitles sit at y ≈ 1330 of 1920, so keep faces above the middle and nothing important behind the text. The top 170 px and the right rail belong to the app's buttons.
- **Subtitles only.** No labels, titles or cards at the top; the subtitles already say it.
- **Everything alive, nothing frantic.** Someone on screen always breathes and blinks, something in the background moves, the camera drifts slowly. One main action per scene, timed to the word that names it.
- **Things that touch must touch.** Feet on the ground (`s.userData.tanam`), hand on the object; check contact in a close `lihat --w 720`.

## Honesty and rights

- Tell the story as the script does. If the script presents legend as legend ("menurut hikayat"), keep it that way. Do not add facts. End where the story ends: do not add a CTA, sign-up button, offer or brand unless this user asks for one in their own script.
- If the user gives a reference video, take its craft (light, pace, camera), not its characters, logo, voice, music or text.
- Depicting prophets or sacred figures as characters is offensive to many of this audience. Ask first, and suggest showing places, objects or light instead.
- Real people: draw them only as a generic character unless the user has the right to show them.

## Files

| Read | When |
| --- | --- |
| `references/kit.md` | before writing scenes: characters, props, skies, light, modern objects, building new props |
| `references/gerakan.md` | before writing `gerak`: motion recipes and camera |
| `references/projek.md` | JSON fields, subtitles, sound, every command and option |
| `references/masalah.md` | when something fails, looks wrong or is slow |
| `contoh/merong/babak.js` | Coach Am's first film as a complete worked example, numbered as in `babak.jpg`; imports expect the project's `kit/` |
