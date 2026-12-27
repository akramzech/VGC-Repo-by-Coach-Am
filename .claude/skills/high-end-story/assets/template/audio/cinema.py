# Film-style sound design: layered effects + synthesized ambience and foley + sparse score, ducked under the voice.
# Effects come from files the student has the right to use: sfx/ in the project, or the folder in SFX_LIB. A missing file gets a synthesized stand-in.
# usage: ./py audio/cinema.py  ->  build/audio.wav (full mix) and build/sfx-only.wav
import sys, os, subprocess, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
from scipy.ndimage import uniform_filter1d
LIBS = ['sfx'] + [os.path.expanduser(p) for p in [os.environ.get('SFX_LIB')] if p]
D = beats()['duration']; N = int(SR * D)
AMB, FX, MUS = (np.zeros((2, N)) for _ in range(3))
USED, STAND_IN = [], set()
def find(name):
    for d in LIBS:
        for f in (f'{name}.wav', f'{name}.mp3', f'ES_{name} - Epidemic Sound.mp3', f'ES_{name} - Epidemic Sound.wav'):
            if os.path.exists(os.path.join(d, f)): return os.path.join(d, f)
def stand_in(name):  # no file: build a similar sound from the name, so every cue still lands
    k = name.lower(); has = lambda *w: any(x in k for x in w)
    if has('heartbeat'):
        x = np.zeros(int(SR * 3.4))
        for t0 in np.arange(0, 3, .9):
            for dt, g in ((0, 1), (.22, .7)): h = thud(g, 48, .3); i = int((t0 + dt) * SR); x[i:i + len(h)] += h[:len(x) - i]
        return x
    if has('riser', 'reverse'): n = tt(1.8); return sweep_noise(1.8, 200, 3200) * (n / 1.8) ** 2
    if has('coin'):
        x = np.zeros(int(SR * 1.4))
        for i in range(7): h = bell(rng.uniform(2600, 5200), .5); a = int(rng.uniform(0, .7) * SR); x[a:a + len(h)] += h[:len(x) - a] * rng.uniform(.4, 1)
        return x
    if has('gong', 'bell'): return bell(196, 3.0)
    if has('shimmer', 'magic', 'sparkle'): return shimmer(2.0)
    if has('rope', 'creak'): return creak(.6)
    if has('braam', 'stinger', 'bass'): return lp(brown(2.4), 180) * np.exp(-tt(2.4) * 1.2)
    if has('arrow', 'metal', 'sword'): x = bell(1900, .9) * .5; h = thud(1, 90, .3); x[:len(h)] += h; return x
    if has('whoosh', 'swoosh', 'swish', 'whip'): return whoosh(.45 if has('short', 'fast', 'swish') else .9)
    if has('boom', 'impact', 'hit', 'thud'): x = timp(46, 1, 2.2); h = thud(1, 52, .7); x[:len(h)] += h; return x
    return rustle(.5)
def load(name):
    p = find(name)
    if not p: STAND_IN.add(name); x = stand_in(name); x = np.stack([x, x])
    else:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2).T.astype(float)
    return x / (np.abs(x).max() + 1e-9)
def put(bus, t, x, g=1.0, pan=0.0):
    if x.ndim == 1: x = np.stack([x, x])
    i = int(t * SR); s = max(0, -i); i = max(0, i); x = x[:, s:s + max(0, N - i)]
    if not x.shape[1]: return
    l, r = min(1, 1 - pan), min(1, 1 + pan)
    bus[0, i:i + x.shape[1]] += x[0] * g * l; bus[1, i:i + x.shape[1]] += x[1] * g * r
def lib(t, name, db, align='peak', length=None, pan=0.0, fi=0.005, fo=0.12, low=None, rate=1.0):
    x = load(name); USED.append((round(t, 2), name))
    if rate != 1.0:  # pitch/time shift for weight
        n = int(x.shape[1] / rate); x = np.stack([np.interp(np.linspace(0, x.shape[1] - 1, n), np.arange(x.shape[1]), c) for c in x])
    env = np.sqrt(uniform_filter1d((x ** 2).mean(0), int(SR * .03)).clip(0))
    at = int(np.argmax(env)) if align == 'peak' else int(np.argmax(env > env.max() * .08))
    if length:  # keep `length` s around the alignment point
        a = max(0, at - int(SR * (length * .35 if align == 'peak' else 0))); x = x[:, a:a + int(SR * length)]; at -= a
    x = x.copy(); n = x.shape[1]; a, b = min(n, int(fi * SR)), min(n, int(fo * SR))
    x[:, :a] *= np.linspace(0, 1, a); x[:, n - b:] *= np.linspace(1, 0, b)
    if low: x = np.stack([lp(c, low) for c in x])
    put(FX, t - at / SR, x, 10 ** (db / 20), pan)
def bed(t0, t1, sig, db, fi=.5, fo=.6):
    if sig.ndim == 1: sig = np.stack([sig, np.roll(sig, int(.013 * SR))])
    n = int((t1 - t0) * SR); sig = sig[:, :n].copy(); sig /= np.abs(sig).max() + 1e-9
    a, b = int(fi * SR), int(fo * SR); sig[:, :a] *= np.linspace(0, 1, a); sig[:, -b:] *= np.linspace(1, 0, b)
    put(AMB, t0, sig, 10 ** (db / 20))
# ---- synthesized ambience / foley ----
def gusts(d): x = bp(brown(d) + .25 * noise(d), 180, 1100); t = tt(d); return x * (.6 + .3 * np.sin(t * 1.3) + .2 * np.sin(t * .47 + 2))[:len(x)]
def crickets(d):
    t = tt(d); o = np.zeros_like(t)
    for f, r, ph in [(4300, 13, 0), (5100, 17, 1.7), (3800, 11, 3.1)]:
        o += np.sin(2 * np.pi * f * t) * (np.sin(2 * np.pi * r * t + ph) > .3) * (np.sin(2 * np.pi * .7 * t + ph) > -.2)
    return lp(o, 7000)
def rain(d): x = hp(noise(d), 1400); return lp(x, 8000) * .7 + .5 * bp(noise(d), 300, 900) * .4
def murmur(d, lo=250, hi=900, rate=5):
    n = int(SR * d); o = np.zeros(n)
    for k in range(6):
        e = np.clip(lp(rng.standard_normal(n), rate + k * .7, 2) * 18, 0, None)
        o += bp(rng.standard_normal(n), lo + k * 60, hi + k * 110) * e
    return o
def whisper(t, d, pan, db):
    x = murmur(d, 1800, 4800, 7); x /= np.abs(x).max() + 1e-9; x *= np.minimum(1, np.minimum(np.arange(len(x)) / (.15 * SR), (len(x) - np.arange(len(x))) / (.25 * SR)))
    put(FX, t, x, 10 ** (db / 20), pan)
def syn(t, x, db, pan=0.0): x = x / (np.abs(x).max() + 1e-9); put(FX, t, x, 10 ** (db / 20), pan)

# ---- score helper ----
def note(t, m, d, db, inst=pad):
    x = pad([m], d, 1.2, 1.5, 1400) if inst is pad else inst(mf(m), d); x = x / (np.abs(x).max() + 1e-9); put(MUS, t, x, 10 ** (db / 20))
# ---- the story's own cue list ----
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cues.py'), encoding='utf-8').read())
# ---- voice and ducking ----
VOX = np.zeros((2, N))
if os.path.exists('vo/full.mp3'):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/full.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    put(VOX, beats()['vo'], np.frombuffer(raw, np.float32).reshape(-1, 2).T.astype(float))
else:
    print('no vo/full.mp3 yet: mixing sound effects only')
env = uniform_filter1d(np.abs(VOX).mean(0), int(SR * .25)); speaking = np.clip(env / .025, 0, 1)
duck = lambda db: 10 ** (db * speaking / 20)
def room_verb(x, d=1.8, wet=.18):
    r = np.random.default_rng(5); n = int(d * SR); ir = lp(r.standard_normal(n) * np.exp(-np.arange(n) / SR * 6.9 / d), 4500); ir /= np.sqrt((ir ** 2).sum())
    return x + wet * np.stack([fftconvolve(c, ir)[:len(c)] for c in x])
bedmix = room_verb(FX) * duck(-4) * .62 + AMB * duck(-5) * .8 + room_verb(MUS, 2.6, .35) * duck(-4) * .7
def write(path, x):
    x = x.copy(); n = int(.8 * SR); x[:, -n:] *= np.linspace(1, 0, n)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'alimiter=limit=0.89:level=false', '-c:a', 'pcm_s16le', path], input=x.T.astype(np.float32).tobytes(), check=True)
write('build/sfx-only.wav', bedmix)
write('build/audio.wav', bedmix + VOX * 10 ** (4 / 20))
print(len(USED), 'effect hits,', len({n for _, n in USED}), 'different sounds,', len(STAND_IN), 'synthesized (no file found)')
for n in sorted(STAND_IN): print('  synth:', n)
