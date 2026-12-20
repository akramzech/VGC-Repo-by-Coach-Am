# Kertas Potong: pipeline

## Project layout

Copy `template/` into the new project folder so it looks like this:

```
<project>/
  frames/scenes_src.html   SVG scenes (edit this)
  frames/figs.js           fig(), wave(), rnd(), sizeTags()
  frames/render_frame.sh   screenshot one scene
  build/script.json        scene id -> VO text
  build/scenes_js.py       GSAP per scene (edit this)
  build/beats.json         measured scene lengths (seconds)
  build/build.py           writes hf/compositions/*.html and hf/index.html
  build/dump.sh            renders scenes_src.html to build/dump_dom.html
  build/vo_cues.py         phrase starts in the VO by energy
  hf/                      HyperFrames project (hyperframes.json, package.json, assets/vo.mp3)
  output/                  final MP4 and storyboard
```

Needs Google Chrome (or Chromium), ffmpeg/ffprobe, Node (for `npx hyperframes`) and Python 3 (standard library only).

## Steps

1. **Script.** Write the VO as plain text (no labels, no stage directions) from the student's source. One scene per sentence or two. Save `build/script.json` as `{"s01": "...", "s02": "..."}`; the key order is the scene order. Delete `build/beats.json` for a new video (it holds the first video's timings).
2. **Plan.** Table: scene | VO line | picture | animation. Wait for "ok".
3. **Draw.** In `frames/scenes_src.html`, each scene is one `F.sNN = \`...\`` block of SVG, plus `NOTE.sNN = [VO line, visual note]` for the storyboard. Build order inside a scene: sky → sun → far hills/water → props → figures → near water/ground → tags → `head()` → `cap()` → `${grain}`. Use ids `sNN-name` on everything that moves. Look at a scene with `bash frames/render_frame.sh s05 out/s05.png`.
4. **Animate.** In `build/scenes_js.py`, one `JS['sNN']` block per scene. Helpers available inside each block:
   - `e` entrance time (0.25 s first scene, 0.5 s others), `D` scene length, `V(sec)` absolute VO second → local time, `p(f)` fraction of the scene.
   - `hdr(t)` header in, `popFig(figs[i], t, dx, dy, dur)`, `popTag(tg('Tag text start'), t)`, `capIn(t)`, `q('selector')`.
   - Write tweens with `tl.fromTo(...)` or `tl.set(...)` + `tl.to(...)`.
   Until the VO exists, cue with `e + n` or `p(0.4)`; switch to `V()` after.
5. **Build.** `bash build/dump.sh` (after every change to `scenes_src.html`), then `/usr/bin/python3 build/build.py`. It prints each scene's start, length, caption count and figure count, and flags any `tg('…')` that matches no tag. Then `cd hf && npx hyperframes check`.
6. **VO.** Put the student's VO at `hf/assets/vo.mp3` untouched. Run `/usr/bin/python3 build/vo_cues.py hf/assets/vo.mp3`. It lists every phrase start by energy. Match phrases to scenes:
   - `beats.json`: `sNN` = next scene's first phrase start − this scene's first phrase start. Scene 1 starts at 0. The last scene = VO end − its start + 2.5 s hold.
   - In `scenes_js.py`, cue each action at `V(<phrase or word start>)`. For a word inside a phrase, estimate from the phrase start and the word's position, then check by snapshot.
   - Rebuild. `build.py` warns if the VO is longer than the scenes.
7. **Storyboard.** `npx hyperframes snapshot --at <t1>,<t2>,... -o ../storyboard/frames` at each scene's fullest moment, lay them out with the `storyboard-frames` skill, wait for "ok storyboard".
8. **Render.** `cd hf && npx hyperframes render --quality delivery --fps 30 -o ../output/<Name>_16x9.mp4`. Check with `ffprobe` (1920×1080, 30 fps, AAC) and watch the first scene, one middle scene and the recap.

## Scene catalogue (first video, 16 scenes, 158 s)

| # | VO idea | Picture | Action |
|---|---|---|---|
| 1 | Title | Ship on layered waves, hero at the bow, sun | Kicker drops, title blurs in line by line, terracotta strip slides, ship glides in |
| 2 | "Seven steps" | Staircase of 7 numbered steps, hero at the foot pointing up | Steps rise one by one |
| 3 | Navy support | Hero shakes hands with a naval officer, two warships behind | Figures slide in from both sides, ships sail in, tags pop |
| 4 | Warship destroys a fort | Big ship left, longhouse fort on a hill right | Smoke puffs, recoil, cannonball on a dotted arc, star burst, debris flies, fort shakes |
| 5 | Uprisings called piracy | Locals with spears by a longhouse, hero's thought bubble | Locals pop up, bubble grows, pirate flag appears |
| 6 | Excuse to expand | Paper map: hero's area pushes into the local area | Teal piece slides in, "SAH" stamp slams, small shake, ship slides in |
| 7 | Some locals support him | Hero centre, 3 coloured supporters + ticks, 3 grey with crossed arms | Ticks pop one by one on each group named |
| 8 | Two leaders in conflict | Two leaders facing, paper lightning between, hero watching | Leaders slide in, bolt flickers in |
| 9 | Backs one side, people split | Ground splits in two, people around one leader | Ground pieces separate on "berpecah" |
| 10 | Opponent accused | Hero points, speech bubble, red "DITUDUH" stamp | Stamp slams, accused figure shakes |
| 11 | Exiled | Two boats leave, dashed arrows to two place tags (schematic, not a map) | Boats sail left one after another |
| 12 | Forts with cannons | Stone wall + palisade, three cannons, hero inspecting | Wall rises, cannons rise one by one |
| 13 | Watchtower on the river | Tower on the bank, guard, sweeping light cone, "Aman" shield | Cone sweeps, boats drift, shield pops |
| 14 | Money from a patron | Patron (left) sends coins over the sea to the hero (right) | Coins fly one by one in an arc, ship carries a chest |
| 15 | Recap | Staircase with the 7 step names, hero climbs to the top with a flag | Each step lights up as its name is spoken |
| 16 | Close | Opening card mirrored: "Cikgu akan terangkan setiap langkah" | Ship glides, 2.5 s hold |

## Numbers

- Slide-left 0.6 s, `power2.inOut`; outgoing parallax −220 px; shadow edge 70 px at 34 %.
- Push: scale 1 → 1.025 over the whole scene, linear.
- `popFig`: from y +36, scale .88, `back.out(1.25)`, 0.6 s. `popTag`: scale .7 → 1, `back.out(1.6)`, 0.45 s. `capIn`: y +34, 0.55 s.
- Stamp: scale 2.4–2.6 → 1 in 0.22 s `power4.in`, then 5 small shakes of 6–7 px.
- Header: chip drops from −36 px, title from −40 px x, sub from −30 px x, dots fade (0.12 / 0.3 / 0.4 s offsets).
- Duration estimate before the VO: words / 2.8 + 0.35 s per comma or full stop + 0.3 s, minimum 4.5 s.

## Gotchas

- The scene svg id must differ from the host clip id: `build.py` renames `<svg id="sNN">` to `sNN-svg`.
- Shared `<defs>` (ship, filters, gradients) are copied into every scene with a `sNN-d-` prefix so ids stay unique. A new shared shape goes into the `<defs>` at the top of `scenes_src.html`; one-scene clip paths can stay inside the scene but need a `sNN-` id.
- `fromTo` with a property only in the from-vars was unreliable; use `tl.set(...)` at 0 and then `tl.to(...)` (see the cannonball and coins).
- GSAP `x`/`y` on an SVG `<g>` that already has `transform="translate(…)"` replaces that translate. Wrap the element in a `<g id="…">` and animate the wrapper (every figure is already wrapped in `.figw`).
- Tags are sized by `sizeTags()` in the browser, so always re-run `build/dump.sh` after editing `scenes_src.html`; `build.py` reads only the dump.
- Run Python with `/usr/bin/python3` on a Mac (Homebrew `python3` works too; only the standard library is used).
- The builder cannot hear the mix. Ask the student to listen once.
