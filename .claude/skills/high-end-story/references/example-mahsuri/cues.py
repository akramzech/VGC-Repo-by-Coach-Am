# Sound cues of the finished example (run by cinema.py). The names are effect files; without them cinema.py synthesizes stand-ins.
# ---- ambience per scene ----
bed(0, 7.8, gusts(7.8), -24, .1); bed(7.8, 14.65, meadow(6.85), -24); bed(14.65, 17.25, gusts(2.6), -18)
bed(17.25, 26.5, crickets(9.25), -33); bed(22.6, 26.5, gusts(3.9), -28); bed(28.55, 30.0, murmur(1.45), -20, .1, .1)
bed(30.0, 33.3, crickets(3.3), -36); bed(30.0, 33.3, room(3.3), -26); bed(33.3, 47.2, gusts(13.9), -22); bed(34.95, 41.15, murmur(6.2, 200, 700, 3), -27)
bed(48.8, 54.5, gusts(5.7), -13); bed(51.3, 54.5, rain(3.2), -18, .25, .5); bed(54.5, 59.2, crickets(4.7), -34); bed(56.0, 63.0, gusts(7.0), -23, 1.0, 1.0)
# ---- 1 hook: whoosh in, spear stops dead ----
lib(.35, 'Swooshes, Whoosh, Fast, Close, Airy, Zoom 01', -8)
lib(.35, 'Weapons, Arrow, Arrow Impact, Whistling Into Metal Hit', -3, length=1.2, fo=.5)
lib(.35, 'Designed, Boom, Impact, Dark, Cinematic, Low HIt', -5, length=1.8, fo=1.0)
lib(1.7, 'Designed, Whoosh, Soft Airy', -16)
# ---- 2 spears do not go in ----
lib(3.6, 'Swooshes, Swish, Air Whip', -10); lib(3.62, 'Weapons, Arrow, Arrow Impact, Whistling Into Metal Hit', -9, length=.9, fo=.4); lib(3.62, 'Thud, Body Hit, Small, Medium, Punchy, Generic 02', -10, low=2500)
# ---- 3 she lifts her head ----
lib(4.3, 'Swooshes, Whoosh, Softs', -16); syn(4.9, rustle(1.0, 1), -24); syn(6.1, breath(True, 1), -20); lib(7.75, 'Designed, Riser, Transition, Reverse, Eerie, Fast, Short', -14, fo=.05)
# ---- 4-5 birth and fortune ----
lib(7.85, 'Magic, Shimmer, Spell, Cast, Transform, Shimmer, Sparkle, Twinkle 03', -20, length=2.0, fo=.8)
for k in range(5): syn(8.3 + k * 1.1, chirp(1), -23 - k % 2 * 3, rng.uniform(-.8, .8))
for t in [11.0, 11.8, 12.6, 13.4, 14.0]: syn(t, thud(1, 90, .25), -20, rng.uniform(-.4, .4))
lib(12.1, 'Objects, Coin, Money, Drop Coins', -15, 'start', pan=-.2); lib(13.3, 'Objects, Coin, Money, Coins, Drop 01', -15, 'start', pan=.25)
# ---- 6 husband marches away ----
lib(14.65, 'Designed, Boom, Low Hit', -14, length=1.6, fo=1.0, rate=.85)
for k, t in enumerate(np.arange(14.85, 17.1, .46)): syn(t, step('dirt', 1), -15 - k * 2.2, .1 + k * .12)
syn(14.7, timp(55, 1, 2.0), -18); syn(15.6, timp(55, 1, 2.0), -22)
# ---- 7-10 Wan Mahora ----
lib(17.25, 'Designed, Stinger, Impact, Suspense Hit 01', -15, length=2.5, fo=1.2)
lib(20.55, 'Swooshes, Whoosh, Short, Deep Reversed, Dry', -12); lib(20.6, 'Designed, Bass Dive, Bass Drop, Deep Sub, 50Hz', -12, length=1.6, fo=.8)
for t in np.arange(22.9, 25.0, .52): syn(t, step('wood', 1), -18, -.3)
lib(25.6, 'Designed, Riser, Short, Build Up, Horror, Mysterious, Suspense', -18, length=1.8)
lib(26.5, 'Designed, Impact, Cinematic, Riser, Fast, Mysterious, Hit', -14, length=2.0, fo=.8)
# ---- 11 the rumour ----
for t, d, p, db in [(27.6, 2.4, -.8, -17), (28.1, 2.0, .8, -18), (28.6, 1.5, -.3, -15), (28.9, 1.2, .5, -16)]: whisper(t, d, p, db)
lib(28.6, 'Designed, Boom, Cinematic, Impact, Big, Deep, Reverberant, Suspense, Intriguing', -6, length=2.6, fo=1.5)
# ---- 12-13 alone, then tied ----
lib(30.0, 'Swooshes, Whoosh, Transition, Washed Reversed, Eerie', -18, length=1.5)
lib(31.0, 'Human, Heartbeat, Designed, Heartbeats, Loopable 02', -13, 'start', length=2.4, fo=.5)
for t in [33.35, 33.62, 34.05]: lib(t, 'Swooshes, Swish, Rope', -9, rate=.85, pan=rng.uniform(-.4, .4)); syn(t + .12, creak(.45, 1), -17)
# ---- 14 parents beg ----
syn(35.0, thud(1, 70, .35), -17, -.3); syn(35.35, thud(1, 75, .3), -19, -.1)
lib(36.1, 'Objects, Coin, Money, Drop Coins', -13, 'start'); lib(37.7, 'Objects, Coin, Money, Coins, Drop 01', -16, 'start', pan=-.3)
syn(36.4, rustle(1.2, 1), -23, -.3)
# ---- 15 backs turned ----
lib(39.62, 'Designed, Boom, Cinematic Hit, Low Boom', -14, length=1.5, fo=.8)
for k, t in enumerate([39.75, 39.95, 40.2]): syn(t, step('dirt', 1), -14, -.6 + k * .6)
# ---- 16 spear after spear: each hit heavier ----
for k, t in enumerate([41.55, 42.35, 43.3]):
    lib(t, 'Swooshes, Swish, Short, Harsh, Dry 02', -11 + k)
    lib(t, 'Weapons, Arrow, Arrow Impact, Whistling Into Metal Hit', -10 + k * 2, length=.8, fo=.35, rate=1.0 - k * .08)
    lib(t, 'Thud, Body Hit, Small, Medium, Punchy, Generic 02', -12 + k * 2, low=2500)
lib(43.3, 'Designed, Boom, Low Hit', -9, length=1.6, fo=1.0)
# ---- 17-18 she gives up the secret ----
lib(44.1, 'Human, Heartbeat, Designed, Heartbeats, Loopable 02', -10, 'start', length=3.0, fo=.6, rate=.85)
syn(45.3, breath(False, 1), -18); syn(46.4, breath(True, 1), -20)
lib(47.2, 'Designed, Riser, Transition, Reverse, Eerie, Fast, Short', -12, fo=.05)
lib(47.25, 'Bells, Gong, Kung Fu, Hit, Short', -15, 'start', length=2.2, fo=1.4, rate=.7)
lib(47.9, 'Magic, Shimmer, Spell, Cast, Transform, Shimmer, Sparkle, Twinkle 01', -18, length=1.4, fo=.6)
# ---- 19-20 the oath and the storm ----
lib(48.8, 'Designed, Riser, Long Riser, Rumble, Impact, Softs', -12, length=3.2, fo=.6)
syn(49.2, rustle(1.8, 1), -19)
lib(51.9, 'Designed, Braam, Distorted Straight (E)', -15, length=2.2, fo=1.0, rate=.8)
for t, db in [(51.9, -5), (53.4, -8)]:
    crack = hp(noise(.18), 1500) * np.exp(-tt(.18) * 22); syn(t, crack, db - 4)
    roll = lp(brown(2.4) + .2 * noise(2.4), 160) * np.exp(-tt(2.4) * 1.3); syn(t + .06, roll, db - 2)
    lib(t + .05, 'Designed, Boom, Cinematic, Deep, Boom, Impact', db - 3, length=2.0, fo=1.2)
# ---- 21 seven generations ----
for i in range(7): syn(54.6 + i * .13, bell(mf(62 + [0, 3, 5, 7, 10, 12, 15][i]), 1.8), -17, -.75 + i * .25)
lib(54.5, 'Designed, Boom, Cinematic Hit, Low Boom', -9, length=2.0, fo=1.2)
# ---- 22-23 what is left behind ----
lib(56.05, 'Designed, Whoosh, Soft Airy', -18); lib(59.3, 'Objects, Coin, Money, Coins, Drop 01', -19, 'start')
syn(60.2, rustle(1.4, 1), -24); lib(61.5, 'Designed, Boom, Impact, Dark, Cinematic, Low HIt', -11, length=1.5, fo=1.0)
# ---- score: low and sparse, gets out of the way ----
for t0, t1, chord_ in [(0, 7.8, (38, 45, 53)), (7.8, 14.65, (50, 57, 66)), (14.65, 22.6, (38, 45, 53)), (22.6, 30.0, (37, 44, 52)), (30.0, 39.6, (46, 53, 62)),
                       (39.6, 47.2, (38, 45, 50)), (47.2, 54.5, (36, 43, 51)), (54.5, 63.0, (50, 57, 65))]:
    for m in chord_: note(t0, m, t1 - t0 + .8, -27)
for t, m in [(8.2,74),(9.4,78),(10.6,81),(12.0,78),(13.2,74),(30.4,69),(31.6,65),(34.9,69),(36.4,72),(37.9,70),(56.2,74),(57.6,72),(59.0,69),(60.5,65),(61.6,62)]:
    note(t, m, 2.4, -22, pluck)
