---
name: red-blue-grade
description: >-
  "Red Blue Grade": a locked look for a talking-head explainer ad. A near-black stage with a soft RED glow rising from the bottom and a faint BLUE glow at the top, cyan/blue
  glass chips and highlight boxes, white Figtree type, grey numbers, chrome-3D big numerals, real product screens and real
  video cards as the proof (ChatGPT simulation, towers of video cards 1 -> 5 -> 10, a Claude window scanning a folder,
  a tutorial that turns into its thumbnail). The presenter stays centred and face-tracked, the voice and grade are never
  touched, everything is an overlay. Includes the companion BEFORE/AFTER video (full-screen slider that splits into a
  small raw card + a big edit card over a photo background). Use whenever the student says "Red Blue Grade", "style red
  blue", "merah biru", or asks for a dark red/blue graded talking-head ad with real-proof
  cards, a before/after slider hook, or a chip + highlight-box caption system. Built with HyperFrames; renders the real MP4.
---

# Red Blue Grade

First built for a 166 s business-coaching explainer ad (9:16 + 16:9, then a Before/After 9:16). The identity is locked; the script,
words, proof assets and which stages appear change per video. Numbers and tokens: `references/rules.md`. Stage recipes:
`references/modules.md`. The Before/After companion: `references/before-after.md`. Read all three before building.
Working source of the original ad: `template/index_9x16.html` and `template/index_16x9.html` (a real composition, ~725 lines; asset paths such as `assets/clips/clip_a.mp4` and `assets/logos/logo_tool1.png` are placeholders: put the student's own files there, with the student's own tool logos; copy
and re-script, do not rewrite from nothing). Small shared assets (Figtree, logos, SFX, gsap) are in `template/assets/`.

## Locked identity (one-glance)

| Layer | Rule |
|---|---|
| Stage | `.stage` = near-black `#10131A -> #0B0D12 -> #07080B` with a RED radial glow from the bottom (`rgba(222,44,64,.46)`, 1500x560 at 50% 112%) and a faint BLUE glow at the top (`rgba(21,169,242,.13)`). This red-bottom / blue-top pair IS the grade. |
| Accent | Cyan-blue only: `#15A9F2` boxes, `#26D7FF` icons, `#2FB6FF` accent words, `#0A9DE8` rules. Never green, never a second hue (red lives only as the stage glow and a faint red halo on video cards). |
| Type | Figtree 500/600/700/800. White `#EEF0F2`, grey numbers `#5C6168` / `#8A9098`. Titles 96 px 700, chips 52 px 600, captions 54 px 700 with a hard dark drop shadow. |
| Highlight box | The key word gets a glossy blue box (`.hl`) that wipes in (background-size 0 -> 100%) with a 6 px darker lip and a blue glow. |
| Chips | Dark glass chips (`.chip`, 92 px high, 26 px radius) with a logo or icon, riding just under the chin; stacks follow the chin. Pro tip = blue pill (`.pro`). |
| Chrome numbers | Big numerals (`.big`) with a stacked grey extrusion (white -> grey) for the 1 / 5 / 10 tower beat and the "100 idea" counter. |
| Presenter | Centred on x = 540 and face-tracked (Vision, smoothed, 0.2 s steps) so the head stays on the centre line; jump-cut punch-ins on the same take; voice and footage grade untouched, no tint or scrim on the face. |
| Proof over claim | Every claim is shown with a REAL thing: real folders, real tutorial videos, real screens, real thumbnails. Simulations (ChatGPT answer) are built to look native. Never a fake logo for someone else's brand. |
| Safe box | 9:16 safe box x 120-888, y 288-1248 (below y 840 only x 120-780); content centred on 540 and checked L = R within 1 px; platform right rail (x > ~940) stays clear. |
| Audio | Original voice untouched. A slowed low music bed under it, sparse SFX on visible actions only (click, tick, typing, marker, camon, shutter, lowhit, power). |
| Calm | One focal point at a time, muted palette, little peripheral motion (the viewer should not get eye strain). |

## Workflow (storyboard first, always)

1. Probe the footage and transcribe; take word onsets from the voice-energy envelope, not Whisper times.
2. Cut-out of the presenter only when words go behind the head; otherwise overlays on the plain a-roll.
3. Plan table (time | words | stage | proof asset). Wait for "ok".
4. Copy the template, re-script the stages, `npx hyperframes check` = 0 errors, snapshot every beat.
5. Storyboard with `storyboard-frames` (12 frames per sheet, 25+ for a 2-3 min ad). Render only after "ok storyboard".
6. Render with `scripts/render_final.sh` (CRF 14, PNG source frames, audio from the approved final, verification, phone + 25 MB chat copies).
7. Keep ONLY the latest version of each deliverable in the student's folder (move old ones to Trash).
8. If the student wants the BEFORE/AFTER, follow `references/before-after.md` (storyboard again, they choose transition options from 3 previews).

## Gotchas learned on this build (details in the references)

- The render server cannot follow symlinks: copy assets (use `cp -Rc` on APFS for instant clones).
- HyperFrames' render lowers loudness about 1.6 dB: always remux the original audio.
- Montage previews: each video plays at least 7-8 s and ends at a complete point; zoom landscape clips to the maximum width, never crop or stretch.
- Never use the old project's hero effect again (break-pattern rule): keep the identity, change the stage ideas.
- Captions in Coach Am's voice (saya + korang), never aku/kau.
