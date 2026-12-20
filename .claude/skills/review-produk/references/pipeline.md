# Review Produk pipeline numbers

- Canvas 1080x1920, 30 fps. Cam files are 1440x2560 cover-fitted; `cam_tf(S, f, c)` puts source focus fraction f at screen target c, clamped to [W(1-S), 0].
- Beat tuple: `beat(n, t0, t1, cam, src_time, S, S2, f, c, **kw)`; `pos(b, p, a)` converts a source fraction to screen px at glide progress a.
- Voice: `VO=[(src_a, src_b), ...]` in Cam A seconds, each snapped on the energy envelope; final times `vo_final`; `VO_END`, `DEMO_END = VO_END + 3.8`, `DUR = DEMO_END + 3.2`.
- Bed: gain envelope on the song WAV: BASE under voice, HI after VO_END (ramp .5 s), duck to BASE at DEMO_END (CTA voice), fade out the last 2 s. Values used so far: a soft bed BASE -12 / HI -6; a quiet bed -6 / -0.5; a song with loud sections started at a quiet stretch (`MUSIC_START`), BASE -7.5 / HI -2.5, mute ramp before the loud part.
- Click SFX: one soft glassy UI click (`SFX_CLICK`) trimmed to 0.34 s, volume .12 per callout.
- CTA voice: `ffmpeg -ss <snap(t0)> -t <len> -af pan=stereo|c0=c0|c1=c0` from the creator's raw, placed at DEMO_END + 0.25.
- Final gain: raw render ~-9.9 LUFS -> `volume=-4.1dB` -> -14.0 LUFS, peak ~-5 dBFS.
- Tick arc: `path stroke=url(#gradient) stroke-width=6 stroke-dasharray="4 14"`, animate `strokeDashoffset` -54 over 2.4 s; offset the polyline ~16 px outside the measured bezel; gradient stops 0/.18/.8/1 with opacity 0/1/1/0.
- Storyboard instant per beat: min(t1 - .15, t0 + 1.25) unless overridden; for late-appearing graphics set the frame time to t1 - 0.6.
- Frame-diff glitch rules: planned cuts show spikes > 60; mid-beat spikes of 12-20 for a few frames are hand motion; a single spike mid-beat near a source cut time is a hidden jump cut.
