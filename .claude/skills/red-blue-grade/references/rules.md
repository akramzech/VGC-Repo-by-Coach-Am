# Red Blue Grade: rules and numbers

## Tokens (copy from template/index_9x16.html `:root` and `.stage`)
- `--ink #EEF0F2`, `--mute #5C6168`, `--mute2 #8A9098`, `--acc #0A9DE8`, `--box #15A9F2`, `--icon #26D7FF`, `--dark #0A1018`, `--line rgba(255,255,255,.14)`.
- Highlight box gradient: `#52CBFF -> #17A8F4 48% -> #0A86D8`, lip `0 6px 0 #0A6BB0`, glow `0 18px 44px rgba(21,169,242,.38)`.
- Chip: `linear-gradient(160deg,#14182A,#05060F)`, 1 px `rgba(255,255,255,.16)` border, inner top light, soft blue underglow.
- Stage background (also the Before/After `#bg`): see SKILL.md table; keep both glows, never add a third.
- Video cards (`.vc`): 18 px radius, 1 px `rgba(255,255,255,.22)` border, deep shadow plus a faint red halo `0 0 60px rgba(222,44,64,.14)`.

## Layout (1080x1920)
- Content centred on x = 540. Measure L and R margins on snapshots (Vision); fix anything off by > 1 px.
- Captions (`.cap`) full width 0..1080, centred, top 1150; chips/question cards `bottom:680px`; chin-following stacks ride under the chin.
- Camera = one a-roll with jump-cut punch-ins (same take, changing scale) + a face-tracked offset array `OX[]` (0.2 s steps) tweening x on the a-roll and the cut-out so the head stays on 540.
- 16:9 port: rebuild the layout (do not stretch the 9:16 one); storyboard it again before rendering.

## Timing habits
- Stage in/out: blur or slide 0.3-0.45 s; text blur-in on the spoken word (energy envelope).
- Montage clips: >= 7-8 s each, end at a complete point; they may carry their own sound (one plays with its own sound, another +6 dB).
- Extending a gap: freeze the a-roll and pad the music bed with silence at a quiet point, then shift every later time and the `OX[]` array by the same amount (this build: +14.6 s at 123.0).

## Never
- No coloured overlay, scrim or vignette on the presenter; no grade on the footage unless asked.
- No green, no terminal glyphs, no white flashes.
- No hard instant-start fades: set initial states with `fromTo`.
- No logos of clients; tool logos are fine when they are the topic.
