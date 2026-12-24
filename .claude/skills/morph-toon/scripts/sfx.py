"""Bunyi kesan yang disintesis sendiri (tiada lesen, tiada kredit, tiada muat turun).
Pelajar boleh ganti mana-mana bunyi dengan letak sfx/SFX_<nama>.wav dalam folder projek."""
import math
import random
import struct
import wave
from pathlib import Path

SR = 48000


def _noise(n, seed):
    r = random.Random(seed)
    return [r.uniform(-1, 1) for _ in range(n)]


def _lowpass(x, cut):
    """cut boleh nombor atau fungsi(i) dalam Hz"""
    y, out = 0.0, []
    for i, v in enumerate(x):
        f = cut(i) if callable(cut) else cut
        a = 1 - math.exp(-2 * math.pi * f / SR)
        y += a * (v - y)
        out.append(y)
    return out


def _tone(dur, freq, decay, attack=0.004):
    out, ph = [], 0.0
    for i in range(int(dur * SR)):
        t = i / SR
        f = freq(t) if callable(freq) else freq
        ph += 2 * math.pi * f / SR
        out.append(math.sin(ph) * math.exp(-t / decay) * min(t / attack, 1))
    return out


def _at(base, t, part, gain=1.0):
    i = int(t * SR)
    base.extend([0.0] * max(0, i + len(part) - len(base)))
    for k, v in enumerate(part):
        base[i + k] += v * gain
    return base


def pop():
    return _tone(0.16, lambda t: 240 + 520 * min(t / 0.05, 1), 0.04)


def click():
    s = _at([], 0, [v * math.exp(-i / (SR * 0.004)) for i, v in enumerate(_noise(int(0.03 * SR), 3))], 0.7)
    return _at(s, 0, _tone(0.05, 1900, 0.008), 0.6)


def whoosh():
    n = int(0.55 * SR)
    x = _lowpass(_noise(n, 7), lambda i: 300 + 3200 * math.sin(math.pi * i / n) ** 2)
    low = _lowpass(x, 180)
    return [(v - w) * math.sin(math.pi * i / n) ** 2 for i, (v, w) in enumerate(zip(x, low))]


def notif():
    s = _at([], 0, _tone(0.3, 1320, 0.07))
    return _at(s, 0.09, _tone(0.45, 1760, 0.12), 0.8)


def bubble():
    return _tone(0.22, lambda t: 420 + 900 * (t / 0.22) ** 2, 0.09, 0.02)


def chime():
    s = []
    for k, f in enumerate([1046.5, 1318.5, 1568.0]):
        _at(s, k * 0.09, _tone(1.2, f, 0.35), 0.6)
        _at(s, k * 0.09, _tone(1.2, f * 2.01, 0.18), 0.15)
    return s


def typing():
    s, r, t = [], random.Random(11), 0.0
    while t < 1.5:
        hit = [v * math.exp(-i / (SR * 0.006)) for i, v in enumerate(_noise(int(0.035 * SR), int(t * 1000)))]
        _at(s, t, _lowpass(hit, r.uniform(2200, 4200)), r.uniform(0.6, 1.0))
        t += r.uniform(0.06, 0.13)
    return s


def pencil():
    n = int(0.3 * SR)
    x = _noise(n, 23)
    hi = [v - w for v, w in zip(x, _lowpass(x, 2500))]
    return [v * math.sin(math.pi * i / n) * (0.6 + 0.4 * math.sin(2 * math.pi * 38 * i / SR)) for i, v in enumerate(_lowpass(hi, 6000))]


def clock():
    s = []
    for k in range(12):
        _at(s, k * 0.5, _tone(0.06, 2100 if k % 2 else 1700, 0.012), 1.0 if k % 2 == 0 else 0.7)
    return s


def glitch():
    s, r = [], random.Random(31)
    for k in range(14):
        dur = r.uniform(0.02, 0.06)
        f = r.choice([90, 180, 360, 720, 1440, 2880])
        part = [(1 if math.sin(2 * math.pi * f * i / SR) > 0 else -1) * 0.5 + r.uniform(-0.3, 0.3) for i in range(int(dur * SR))]
        _at(s, k * 0.065, part, r.uniform(0.4, 0.9))
    return s


BUNYI = {f.__name__: f for f in (pop, click, whoosh, notif, bubble, chime, typing, pencil, clock, glitch)}


def tulis(nama, folder):
    """sintesis satu bunyi ke <folder>/SFX_<nama>.wav, puncak -3 dB"""
    x = BUNYI[nama]()
    k = 0.707 / max(abs(v) for v in x)
    path = Path(folder) / f"SFX_{nama}.wav"
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(struct.pack(f"<{len(x)}h", *(int(v * k * 32767) for v in x)))
    return path
