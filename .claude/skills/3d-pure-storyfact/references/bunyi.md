# Sound that feels like a film

It should sound like watching a film, with sound that fits every situation. So score each situation, not the whole video. One looped track under everything is the thing to avoid.

## Where sound comes from

| Layer | Source | Cost |
| --- | --- | --- |
| Voice | The student's own recording. Record only after the script is locked | free |
| Score | 5–8 short pieces of 10–20 s, one per mood, from the student's own licensed music library, or generated in a music tool they already pay for | depends on their plan |
| Ambience and foley | Files the student owns or has a licence for, saved in `audio/sfx/` | depends on their plan |
| Stand-ins | Made by `adun.py` when the project has no file with that name: `hit` `braam` `riser` `lalu` (whoosh) `kocak` (splash) `titik` (blip) `jantung` (heartbeat) `ombak` (waves) `dalam` (under water) `angin` (wind) | free |

The stand-ins are simple synthesised sounds, good enough to feel the timing and to finish a video when nothing else is available. Real recordings sound better: put `audio/sfx/hit.mp3` in the project and it replaces the stand-in. There is no stand-in for music. A film with voice, ambience and effects but no score still works; say plainly that the score is missing.

If anything costs credits, say the estimate and get a yes first, and never repeat a generation call to retry, because it charges again. Music and effects from a subscription are licensed to the student who pays for it: do not copy them into this skill, push them to GitHub or hand them to someone else. If a file is missing, ask for it instead of quietly skipping the layer.

Ask for original music by mood, instruments, tempo and shape ("low strings, slow pulse, builds and stops dead at 9 s"). Never name a film, composer or song, and never imitate a known theme even when the story mentions that film.

`py bina.py dengar audio/sfx/hit.mp3` prints loudness over time. Use it on every file, because the hit is rarely at 0: it tells you the `mula_sumber` value. If a cue did not build the way you asked, look for a usable part before paying for another.

## Shape of the score

1. **Hook:** tension at once, a hit exactly on the cut.
2. **Contrast:** the tone flips when the picture does (lucu after tense). The flip is the joke.
3. **Want / hunt:** thin, few notes, heartbeat rising underneath.
4. **Peak:** riser, action sound, then **everything stops**. The second of silence after the bite was the strongest moment in the first film.
5. **Release:** record scratch or a single wrong note for the "eh".
6. **Regret / truth:** slow, one instrument.
7. **Climax number:** hold the music far under the voice, let it swell only after the sentence ends.
8. **Ending:** almost nothing. Let the last question hang.

Foley follows what is seen: every slap, pop, splash, blink-worthy arrival. Things that happen away from the camera or under water get `lp(...)`. Repeats get different source positions and pitch so they do not sound copied.

## Levels that worked (values passed to mu / am / fx)

| | Value |
| --- | --- |
| Voice | automatic gain to about −15.7 LUFS. Gain only: no EQ, compression or noise removal |
| `mu` under speech | −28 to −33 |
| `mu` in a gap or at the climax | −20 to −25 |
| `am` | −28 (it is the subject) to −46 (barely there) |
| `fx` ordinary | −13 to −20 |
| `fx` big hit | −4 to −9 |
| Final mix | about −15 LUFS, peak under −1 dBFS |

`vo.jeda` inserts silence into the voice at a point (`pada` = seconds inside the VO file) so the peak can breathe. `vo.naik` lifts a sentence the voice delivered too softly, by gain.

## Checking what you cannot hear

You cannot hear the mix, so prove it another way, and tell the student to listen with headphones.

1. `bina.py bunyi` prints voice, music, ambience and effects per second. A flagged second in the middle of a sentence needs fixing; a flagged second on a pause or a hit is intended.
2. Transcribe the finished mix (`bina.py semak` does it) and compare with the script. If a line is garbled in the mix but clean in `audio/stem/vo.wav`, the backing is covering it: lower the music and ambience there first, then use `naik`.
3. Transcribe the doubtful line alone (cut 4–6 s) before deciding. Whisper mishears odd words in Malay on clean audio too; report those as "tolong dengar sendiri", with the time.
