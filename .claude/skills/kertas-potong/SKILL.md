---
name: kertas-potong
description: >-
  "Kertas Potong": a locked 16:9 style for faceless EDUCATION explainers on a voice-over (first built for a
  Form 3 history lesson, "Pentadbiran Barat di Sarawak dan Sabah", 158 s, Dec 2026). A warm paper-cut
  diorama: cream sky, paper sun, layered teal waves and green hills with soft drop shadows and paper grain,
  simple flat figures (hats, moods, pointing arms), a hand-built SVG scene for EVERY sentence, numbered step
  headers (mustard chip + navy Poppins 800 title + 7 progress dots), cream paper tags that name people and
  places, one caption tag bottom-left per scene, a 7-step staircase that recaps the steps as they are
  named, slide-left transitions with parallax, a slow 1.025 push, the voice untouched and no music unless
  asked. Use whenever someone says "Kertas Potong", "style kertas potong", "style Sejarah", "macam video
  Sejarah tu", "video untuk cikgu", "explainer subjek sekolah", or asks for a calm classroom explainer that
  visualises every sentence of a textbook topic from a voice-over, even without naming it. NOT the red/black
  Konstruktivis paper-cut. Built with HyperFrames; renders the real MP4.
---

# Kertas Potong

First built for a **Sejarah Tingkatan 3, Bab 5** explainer (Dec 2026): a 158 s, 16:9 video on a recorded AI voice-over, made from one revision slide (the 7 ways James Brooke strengthened his rule in Sarawak). Teachers play it before the lesson, so **every sentence is visualised** and nothing is added that the source lacks.

What changes per video and what stays locked:
- **Per video:** the source material, the VO, the scene list (one scene per sentence or two), the figures, props and tags.
- **Locked:** the identity below.

Where everything else lives:
- `references/pipeline.md`: the step-by-step build, the scene catalogue from the first video, timing by energy, checks and gotchas. Read it before building.
- `template/`: the exact working build, re-verified against the final. It is a worked example with all 16 scenes, so rewrite the scenes for the new topic rather than starting from scratch.
  - `frames/scenes_src.html` + `frames/figs.js`: the SVG scenes and the helpers (`fig()`, `wave()`, `head()`, `tag()`, `cap()`, `stairs()`, `sun()`, `trees()`, `hills()`, `boat()`, `coin()`, `tick()` …).
  - `build/script.json`, `build/scenes_js.py`, `build/beats.json`, `build/build.py`, `build/dump.sh`, `build/vo_cues.py`.
  - `frames/render_frame.sh`: screenshot one finished scene.
  - `hf/`: `hyperframes.json` and `package.json`.

## Locked identity

| Layer | Rule |
|---|---|
| Format | 16:9, 1920×1080 (classroom projector). Ask before making 9:16 |
| Palette | Navy `#1F2A44` (titles, text), cream `#F4EBD6` (tags, background), terracotta `#C8573A` (accent strip, active dots), mustard `#E2A93B` (step chip), green `#2F5D46` (ground, second tag colour). Sky gradient `#F8EBD0 → #F0CFA0`. Water `#9CC9C4 #6BB0AC #3F8F93 #2A7280 #1F5E6B`, hills `#8FB9A0 #5E9A86 #4E8D75`. Nothing neon, no pure white or black |
| Paper look | Every layer is a flat shape with a soft drop shadow (`#sh`, `#sh2`, `#shs` filters) so it reads as cut paper standing in a diorama. Paper grain (`#grain`, 13 % multiply) over every scene. No outlines, no gradients except sky and sails |
| Type | Poppins only (Google Fonts link is in the template). Title 104–118 px weight 800, step title 88 px 800, sub-line 30–38 px 500, tags 28–38 px 600–700 |
| Figures | `fig()` people, ~135 units tall, feet at the origin: body colour, hat (`pith`, `songkok`, `tengkolok`, `bicorn`, `bonnet`, `feather`, `band`), mood (`smile`, `happy`, `frown`, `worried`, `shout`), arms (`point`, `reach`, `up`, `cross`), `dress`, moustache. Keep the same colours for the same person in every scene |
| Scene layout | Title scenes: navy kicker box (subject + chapter), 2-line navy title, terracotta strip with the topic. Step scenes: `head(n, title, 'Langkah n daripada 7', n)` top-left, the picture in the middle, name tags beside people and places, ONE caption tag bottom-left (`cap()`, ≤ 6 words that sum up the sentence). Sun top-right |
| Recap | `stairs(labels)`: 7 coloured steps that light up one by one exactly when the VO names each step; the main character climbs to the top with a flag |
| Motion | Scenes enter with a slide-left (0.6 s, the outgoing scene parallaxes 220 px left with a shadow edge). Inside a scene: a slow 1.0 → 1.025 push, the header drops in, then people pop up (`popFig`), tags pop (`popTag`), the caption rises (`capIn`) and props act out the sentence (cannon arc + star burst, stamp slam + shake, coins in an arc, boats sailing, ground splitting, light cone sweeping). Calm: one action at a time, no flashes, no shakes longer than 0.3 s |
| Timing | Every action is cued to the VO by energy: `V(seconds)` = the absolute VO second where the word starts (`build/vo_cues.py`), never Whisper word times alone. Scene lengths go in `build/beats.json` |
| Audio | The voice is untouched (no EQ, no compression, no gain rides). No music or SFX unless the student asks; if asked, a soft bed about 20 LU under the voice |
| End | A closing title card that mirrors the opening card, plus a 2.5 s hold. No CTA unless asked |

## Content rules (must)

- **Source first.** Build only from the material the student gives (slide, notes, textbook page, script). Never add dates, numbers, names or claims that are not in it. If the VO says something the source does not, ask.
- **Every sentence gets a picture.** Plan one scene per sentence or pair of sentences; a scene with only text is a failure.
- **Respectful figures.** Historical or cultural groups are shown with simple, neutral, respectful costume cues (a hat, a sash, a colour), never caricature. Conflict is shown with symbols (stamps, splits, bolts, boats leaving), never violence to people.
- Names and places on tags are spelled exactly as in the source.

## Storyboard first (must)

Make storyboard frames with the `storyboard-frames` skill (`.claude/skills/storyboard-frames/`) before any MP4 render, draft or delivery:
1. Build the composition.
2. Snapshot one still per beat (each scene at its fullest moment) onto numbered sheets with the VO line under each.
3. Let the student refine frame by frame.
4. Render only after they reply "ok storyboard".

When the VO is not recorded yet, the storyboard can be made from estimated timings; retime after the VO arrives (see the pipeline).

## Workflow (short)

1. Read the source, write or check the VO script (plain text, no labels) and split it into scenes in `build/script.json`.
2. Show the plan: scene | VO line | picture | animation. Wait for "ok".
3. Draw the scenes in `frames/scenes_src.html` (reuse the helpers; one `F.sNN` block per scene; give every animated part an id `sNN-…`).
4. `bash build/dump.sh`, then `/usr/bin/python3 build/build.py`, then `npx hyperframes check` in `hf/`.
5. Put the VO at `hf/assets/vo.mp3`, run `build/vo_cues.py`, fill `beats.json` and the `V()` cues, rebuild.
6. Storyboard → "ok storyboard" → render: `npx hyperframes render --quality delivery --fps 30 -o ../output/<Name>_16x9.mp4`.

Full commands and checks: `references/pipeline.md`.

## Break pattern

Keep the identity, but draw new scenes for each topic: do not reuse the ship-and-fort, the coin arc or the Mukah split as they are. The staircase recap stays only when the topic is a list of steps; otherwise use another recap device in the same paper style (a timeline of paper cards, a map of pins, a tree of branches).
