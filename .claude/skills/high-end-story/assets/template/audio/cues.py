# Sound cues for this story (run by cinema.py). Times are video seconds.
#   bed(t0, t1, gusts|meadow|crickets|rain|murmur|room(d), db)     ambience
#   lib(t, '<file name in sfx/ or SFX_LIB, without extension>', db, align='peak'|'start', length=, fo=, rate=, pan=)
#   syn(t, thud(1)|rustle(d,1)|breath(True,1)|step('dirt',1)|bell(f,d)..., db, pan)   whisper(t, d, pan, db)
#   note(t, midi, d, db [, pluck])                                  sparse score
bed(0, D, gusts(D), -24, .1)
lib(.4, 'Designed, Boom, Impact, Dark, Cinematic, Low HIt', -6, length=1.8, fo=1.0)
lib(3.0, 'Designed, Whoosh, Soft Airy', -16)
for m in (38, 45, 53): note(0, m, D, -27)
