# Solid Page: graphic catalogue (all in `template/native_9x16/gen.py`, the worked example)

Reuse the structure, replace the content. One `ui_*` function per B stage returns the band's inner HTML and registers its GSAP tweens with absolute times.

| function | what it shows | how it is animated |
|---|---|---|
| `ui_store` | three storage cards (phone / hard disk / Google Drive logo) with a live "n klip" counter and popping thumbnails | `counter()` proxy tween, `pop()` thumbs |
| `ui_apps` | real app logos popping on their spoken names, then 3 task rows whose bars never reach 100% | logos from `assets/logos/*.png` |
| `ui_days` | four "HARI n" cards filling one by one, then one video card "= 1 konten" | sequential bar tweens, sprite video |
| `ui_timeline` | DaVinci-look multi-track timeline, red playhead sweep, 34 diamond keyframes + counter | `pop()` per diamond, counter |
| `ui_prompt` | Claude logo glow + prompt box typing (`typing()`), send pulse, ticks | typed text via proxy `onUpdate` |
| `ui_claude` | big logo, expanding rings, 4 ticks | repeat tween on ring |
| `ui_resolve` | 3 stacked panels: font list (highlight slides, preview font swaps with `tl.set(fontFamily)`), colour wheels + RGB parade + before/after, viewer (thirds grid, zoom in/out, blade cut on the clip) | per-word tweens |
| `ui_story` | manual list struck through vs glowing "storytelling" card + quality bar | line-through stagger, box-shadow glow |
| `ui_tech` | two lanes: technology sprints, "seni sendiri" barely moves | width tweens |
| `ui_sop` | manual chips fly into the Claude logo, SVG lines draw to 4 team avatars | `stroke-dashoffset` |
| `ui_ai`, `ui_dev` | two real logos with ticks; four device icons | `pop()` |

Helpers: `fi` fade-up, `pop` back-ease scale-in, `counter`, `typing`, `sprite` (sprite-sheet video), `SN` (onset snap), `words_html`.
Design tokens for DaVinci-look windows: bg `#18181b`, panel `#232327`, title bar `#2c2c31`, line `#3a3a41`, text `#c9c9d1`, playhead `#ff4a3d`, keyframe `#ffb020`, clips blue `#3d6fb0` / teal `#2f7f87` / green `#3d8a5b`.
