# VGC Repo by Coach Am

This repo is a starter kit from Coach Am (Video Guna Code). Students drop their footage or voice-over into `input/`, name a style, and the agent (Claude Code or Codex) builds and renders a finished MP4 with HyperFrames. Every style is a skill in `.claude/skills/`, and every style renders with HyperFrames (HTML + GSAP, rendered to MP4).

This file is read by both tools: Codex reads `AGENTS.md` directly, and Claude Code reads it through `CLAUDE.md`. Codex finds the skills through `.agents/skills`, a link to the same `.claude/skills/` folder, so there is only one copy of every skill. Paths below such as `.claude/skills/<name>/` work in both tools.

Talk to the student in Bahasa Melayu (casual, like Coach Am) unless they write in English.

## Style menu

### Footage Sendiri (talking-head footage of the student)
| Skill | Say | Look |
|---|---|---|
| `native-viral-styles` | "Native Viral" | A Claude Code chip types a command, then the effect happens. Two-tier top captions, cut-out words behind the head |
| `astra-styles` | "Astra Style" | Magenta two-tone type that blurs in, rack focus, dark-stage UI scenes |
| `glow-keyword-style` | "Glow Keyword" | White italic keywords, blue highlight box, neon script with glow, RGB split |
| `pip-explainer-style` | "PiP Explainer" | Presenter swaps between a close-up and a small PiP card, with diagrams above |
| `storyteller-edu-style` | "Storyteller Edu" | Calm storyteller rhythm: chapter cards, white line diagrams, 3D tilt screens |
| `journey-map-hook` | "Journey Map Hook" | Travel ad that opens on a cinematic 3D terrain map, then real footage behind a cut-out |
| `epic-style` | "Epic Style" | 9:16 travel ad: flag-colour act then brand act, lift transitions, map trail, 3D itinerary |
| `travel-style` | "Travel Style" | 9:16 travel lifestyle / holiday package: navy + gold, cleaned phone takes, flight-map trail |
| `neon-caption-explainer` | "Neon Caption Explainer" | Raw talking-head or workshop clip → big yellow neon captions, head-tracked punch-ins, explainer B-roll drawn on the spoken word. 16:9 first, then 9:16 |
| `long-form-video` | "Long-Form Video" | 3–10 min YouTube vlog: a cold-open hook from the climax line, full-screen analogy stages, behind-the-head scenes; also cuts 9:16 Shorts |
| `orangy-blues` | "Orangy Blues" | Long 9:16 talking-head clip (1–3 min): big orange words behind the head, an analogy animation per idea, a different card layout per section, full-screen B-roll, trailer-style music, blurred "Result & Feedback" outro |
| `premium-black` | "Premium Black" | Premium black and white: the presenter alternates with full-frame black stages (drifting contour lines, Playfair italic + Archivo Black lines, white line art), giant white words behind the head, glass holograms on the open side, a chat-bubble hook, a calm head-pivot camera and a quiet mix. 16:9 first, then 9:16 from the same build |
| `red-blue-grade` | "Red Blue Grade" | Dark stage with a red glow rising from the bottom and a faint blue glow at the top, cyan glass chips and blue highlight boxes, chrome numerals, real proof cards (ChatGPT-style simulation, towers of video cards, a window scanning a folder). Includes a Before/After video: full-screen slider that splits into a small raw card + a big edit card. 9:16 and 16:9 |
| `porcelain-ink` | "Porcelain Ink" | Calm, light 9:16 explainer shot in a real room: the first seconds are untouched raw footage, then the cut-out presenter sits on porcelain plates with a dot grid while the real room shows lower down. One keyword lockup per sentence (ink + ultramarine), an analogy B-roll per sentence, slide-left transitions and iris reveals only, an ultramarine ending |
| `dramatic-mc` | "Dramatic MC" | One single-camera 9:16 take cut to feel multi-camera: a new zoom size every ~2.2 s with the eye line locked on the same screen point. Kinetic one-word lime hook over 4:3 B-roll, cream/ink grid cards with 2-3 word imperatives, 4:3 cut-aways on a blurred copy, a sphere end wall + logo card + "TEKAN LINK" |
| `solid-page` | "Solid Page" | Single-camera talking-head ad (60-90 s) in three modes cut on the voice: presenter cut-out with a wall of the student's own videos and huge words behind the head; a white strip with ONE blue word above a dark band holding a full-screen animated graphic invented per sentence; and a solid blue page with one giant white word. Zoom anchored on the eyes. Native 9:16, or 16:9 then 1:1 / 9:16 |
| `review-produk` | "Review Produk" | One long product-review take (Cam A voice + face, Cam B product close-ups) cut into 2-3 short 9:16 conversion videos (25-40 s), each with its own hook: price/quality, convenience, unboxing. White HUD callouts that explain the spoken USP (tab label, dotted box, spec stack, thin tick arc outside the product), positions change every beat, 1-3 word captions in the centre, yellow Anton hook title, calm product zooms, "TEKAN LINK" with the creator's own spoken CTA, no price written |

### Motion Ad (100 % motion: voice-over, plus at most a few photos)
| Skill | Say | Look |
|---|---|---|
| `clean-launch-motion` | "Clean Launch" | Near-white premium launch look, blue gradient headlines, phone mockups |
| `konstruktivis-paper-cut` | "Konstruktivis" | Red / black / cream paper-cut with no hard cuts. Each scene zooms through a shape |
| `sketch-whiteboard-style` | "Sketch Whiteboard" | Hand-drawn whiteboard: a blue pencil draws in sync with the voice |
| `break-pattern-story-style` | "Break Pattern" | Cut-out photos of the student change pose per beat, beside neo-paper cards (mustard / navy) |
| `high-motion-ui` | "High Motion UI" | 16:9 ad for a digital product, course or app: Apple-style glass UI, a named cursor builds the logo live, real features demoed as clickable UI, dark/light pages joined by board-pan slides, upbeat funk under the voice |
| `kertas-potong` | "Kertas Potong" | 16:9 classroom explainer from a voice-over and a source (slide, notes, textbook page): warm paper-cut diorama (cream sky, paper sun, teal waves, green hills, soft shadows, grain), a flat SVG scene with simple figures for every sentence, numbered step headers, cream name tags, a staircase recap that lights up as each step is named, slide-left transitions, voice untouched, no music unless asked |
| `morph-toon` | "Morph Toon" | 9:16 flat line-cartoon short from the student's own voice-over and script: a white round-headed character in a hoodie with their word on it acts out every phrase with smooth morphing expressions. A new camera angle every 2-4 s (desk with cards bursting out, over the shoulder, laptop screen, comment bubbles, checklist, graph, before/after footage in a phone), one-line captions with green/red highlights, sound effects made by the script. The engine is ready: write `projek.json`, then `scripts/bina.py` builds, makes the storyboard and renders |
| `3d-storyteller` | "3D Storyteller" | 9:16 narrated story (hikayat, history, brand story, kids' story) from the student's own voice-over and script, shown as real 3D cartoon scenes made by code: sculpted characters with hair and cloth, sea, ships, a giant bird, wooden houses, mountains, plus laptop, phone, book and signboard. Characters breathe, blink and gesture, the camera glides, subtitles pop in with one yellow keyword, sound effects are synthesised. The engine is ready: write `projek.json` + `babak.js`, then `scripts/bina.py` makes the storyboard and renders. **Needs a computer with a GPU** (tested on an Apple Silicon Mac): it cannot render in a cloud or phone session, and takes about 70-85 minutes per minute of video |
| `high-end-story` | "High End Story" | 9:16 hand-painted animated short (legend, history, brand story, true event) from the student's own voice-over and script, drawn entirely in code: soft painted skies, hand-inked characters, a new picture every 2-4 s, serif captions that follow the voice, layered film-style sound (their own files or synthesized). Two approvals: script, then storyboard. **Needs one free download first**: the drawing engine by Paul J Lipsky, which is not in this repo (`references/enjin.md`). Tested on a Mac |
| `3d-pure-storyfact` | "3D Pure Storyfact" | 9:16 real-3D animated short (60-90 s) of one surprising true fact, from the student's own voice-over and script: pure story, no CTA and no niche. One character wants one thing, Tapi/Jadi carries it, the last line flips the fact back on the viewer. Three.js worlds (sea, under water, grassland, studio), people, boats and animals modelled in code with comic eyes, a new camera place every 2-6 s, tilted red / straight green word labels, no captions, a sound for every situation. Three approvals: script, storyboard, preview. `bina.py` does every step and renders fast. Tested on an Apple Silicon Mac; render on a laptop, not in the cloud |

If the student doesn't know which style to pick, ask what they have (footage or only a voice-over), the platform (9:16 or 16:9) and the mood. Then suggest two styles from the matching category.

### Scripts and marketing: `vgc-master-knowledge`
Whenever a student asks for a script, hook, copy, CTA, brief, plan or review, first read `.claude/skills/vgc-master-knowledge/` and use Coach Am's formulas: **HKA** (~8 s), **HIKA** (~20 s) and **SEEIUWTOA** (~40 s), with the exact definitions in the knowledge file. Those three are for **sales** videos. For storytelling, awareness or authority videos (not sales) use **REN Story** (Part 1 §5A: R.E.N. hook, WTS zigzag, Bedah Brand structure, fact-check). Never invent testimonials, prices or offers. Every video plan starts from an approved script.

Before editing any footage or copying a reference style, read **Part 0 (VGC Editing Rules 2027)** of the same knowledge file: cut list before cutting (silences, fillers, retakes, keep the last complete take), face clear with captions under the chin, social safe zones, grade and voice untouched, and the Copy DNA steps (study editing and motion, map techniques to components, check the Core 14 / Advanced 18 components are installed, side-by-side storyboard).

### Helper skills (engine, not styles)
- `hyperframes`, `hyperframes-core`, `hyperframes-animation`, `hyperframes-audio`, `hyperframes-cli`, `hyperframes-creative`, `hyperframes-keyframes`, `hyperframes-registry`, `hyperframes-studio`, `media-use`, `general-video` and `faceless-explainer` are the HyperFrames engine. Read `hyperframes` first whenever you build or render.
- `storyboard-frames` turns the built composition into numbered storyboard sheets for review. Every style goes through it before rendering.
- `elevenlabs-voiceover` makes a voice-over from a script. It uses the student's own ElevenLabs key.

## How every job runs
1. **Look at the inputs** in `input/`: duration, resolution, HDR or SDR, and whether there is a song, a logo or a brand kit.
2. **Read the chosen style's SKILL.md and its `references/pipeline.md`** before planning.
3. **Plan first.** Transcribe, then show a short beat table (time | words | visual) and the list of assets needed. Wait for "ok" before building.
4. **Build in `work/<project-name>/`.** Copy the style's `template/` there and edit its data. Never write the template from scratch.
5. **Check.** `npx hyperframes check` must show 0 errors.
6. **Storyboard frames (must).**
   1. Follow `.claude/skills/storyboard-frames/`. Snapshot one still per beat onto numbered sheets, check them yourself, and send them to the student.
   2. Refine frame by frame. Re-snapshot only the frames that changed.
   3. Don't render any MP4 until the student replies "ok storyboard". The only exception is a student who says to skip it.
7. **Render** to `output/<project-name>_<9x16|16x9>.mp4`.
   1. Copy the approved sheet next to the video as `output/<project-name>_storyboard.jpg`.
   2. Verify the video with ffprobe and confirm loudness is about −14 LUFS.

## House rules (from Coach Am's builds)
- **The student's brand only.** Every style was first built for a real brand. The templates ship with neutral placeholders ("LOGO", "Nama Brand", "namabrand.com"); swap in the student's own logo, colours, CTA and handle. Never use another company's logo or name.
- **Footage grade is untouched.** Change only the colours of captions and graphics. Never put a coloured overlay on the face.
- **Sync to the voice energy.** Whisper word times drift 0.2–0.3 s, so snap cuts and captions to the dips in the audio envelope.
- **Voice on top.** Keep the song low and slow, about 18–22 dB under the voice, ducked under speech. Use soft SFX with variety, not swoosh after swoosh.
- **Tight pace.** Squeeze long silences to about 0.2 s, and never cut inside a word.
- **Fresh every video.** Don't reuse the last video's signature effect. Keep the style's identity, but invent new metaphors.
- **Privacy.** Blur API keys, account IDs, card numbers and personal names in screen recordings before rendering.
- Never commit videos, audio or `work/` to git; `.gitignore` already excludes them.

## Environment
- Mac / Linux cloud: run `bash setup.sh` once. It installs Node (>= 22.19), ffmpeg, the Python packages and the HyperFrames render browser, and exits with an error when a required check fails. Never tell the student the setup is ready after a failed run.
- Windows, or a guided check with a test render: follow `setup/SETUP_CORE_14.md` (14 components) or `setup/SETUP_ADVANCED_18.md` (adds Three.js, Lottie, D3.js and MediaPipe). If `VGC_ENV.md` exists in the project root, use the Python recorded there.
- Use a Python that has numpy, scipy, Pillow, opencv and pypdf. On macOS that is often `/usr/bin/python3`, not Homebrew's.
- `npx hyperframes doctor` diagnoses a broken setup.
- If plain `npx hyperframes` fails with ETARGET (a fresh release not yet served), pin a known-good version, for example `npx hyperframes@0.8.212 …`. The ported skills already pin one.
