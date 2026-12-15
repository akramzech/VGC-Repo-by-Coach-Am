#!/usr/bin/env python3
"""Porcelain Ink mix: raw voice (untouched) + soft unique SFX + a song the student supplies, about 14 LU under the voice.
Writes audio/mix_lim.wav (48 kHz stereo pcm24), stems and audio/cues_used.txt.

Inputs come from environment variables (nothing is hard-coded):
    RAW      the raw video (or its audio) whose voice is used untouched
    MUSIC    the song the student supplies (looped with a 4 s equal-power crossfade if shorter than the video)
    SFX_DIR  a folder of the student's own SFX files (.mp3 / .wav); each cue key below is matched against the file names
    DUR      optional, video length in seconds (default 97.4, the worked example)
Example:
    RAW=build/raw.mov MUSIC=assets/song.mp3 SFX_DIR=~/sfx /usr/bin/python3 scripts/mix.py
"""
import subprocess, os, sys
import numpy as np


def need(name):
    v = os.environ.get(name, "").strip()
    if not v:
        sys.exit(f"mix.py: set {name} (RAW = raw video, MUSIC = song, SFX_DIR = SFX folder). Example: "
                 "RAW=build/raw.mov MUSIC=assets/song.mp3 SFX_DIR=~/sfx /usr/bin/python3 scripts/mix.py")
    v = os.path.expanduser(v)
    if not os.path.exists(v):
        sys.exit(f"mix.py: {name} does not exist: {v}")
    return v


SR = 48000
DUR = float(os.environ.get("DUR", "97.4"))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = need("RAW")
BED = need("MUSIC")
LIB = need("SFX_DIR")
BED_LU = -14.0   # song integrated loudness vs the voice (LU)
DUCK = -3.0      # extra dB under speech
SFX_GAIN = 11.0   # dB on every cue so the SFX stay audible over the song
OUT = os.path.join(ROOT, "audio"); os.makedirs(OUT, exist_ok=True)


def dec(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"]
    if ss: cmd += ["-ss", str(ss)]
    cmd += ["-i", path]
    if t: cmd += ["-t", str(t)]
    cmd += ["-vn", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def db(x): return 10 ** (x / 20)


FILES = sorted(f for f in os.listdir(LIB) if f.lower().endswith(('.mp3', '.wav')))
if not FILES:
    sys.exit(f"mix.py: no .mp3/.wav files in SFX_DIR {LIB}")
def find(key, used):
    """First file whose name contains `key` (case-insensitive) and is not used yet: every cue gets a different file."""
    m = sorted((f for f in FILES if key.lower() in f.lower()), key=len)
    m = [f for f in m if f not in used]
    if not m: raise SystemExit("no unused SFX file matches: " + key)
    return os.path.join(LIB, m[0])


# (time s, file key, trim start s, length s or None, peak dBFS, fade-out s). One file per cue, all unique.
# Keys are neutral role words: rename them (or your SFX files) so each key matches a file in SFX_DIR.
# Swoosh/whoosh only on the slides (13.4, 25.5, 41.1, 53.5, 72.05, 91.9); soft airy "transition" on iris reveals;
# everything else = clicks, pops, taps, tings, paper, stamp.
CUES = [
 (3.45, "pop", 0.0, .45, -26, .1),                                     # preview card 1
 (4.0, "pop", 0.0, .45, -26, .1),                                      # preview card 2
 (4.55, "pop", 0, .4, -27, .1),                                        # preview card 3
 (8.45, "marker", 0, None, -29, .1),                                   # strike line over the "replace us" words
 (11.45, "bubble", 0, .3, -28, .1),                                    # role chip 1
 (12.95, "bubble", 0, .3, -27, .1),                                    # role chip 2
 (13.4, "whoosh", 0, .7, -30, .25),                                    # slide 1 (soft)
 (15.05, "click", 0, .4, -27, .1),                                     # wheels panel
 (16.6, "ping", 0, .8, -29, .3),                                       # LUT card
 (18.35, "click", 0, .4, -26, .1),                                     # B01 card
 (18.5, "bubble", 0, .3, -28, .1),                                     # "own settings" pill
 (21.3, "beep", 0, .25, -30, .08),                                     # slider
 (23.6, "pop", 0, .5, -28, .15),                                       # variations
 (24.94, "stamp", 0, None, -26, .15),                                  # SOP stamp
 (25.5, "swish", 0, .8, -25, .25),                                     # slide 2
 (27.2, "click", 0, .4, -27, .1),                                      # skills.md line 1
 (27.95, "click", 0, .4, -27, .1),                                     # line 2
 (28.7, "click", 0, .4, -27, .1),                                      # line 3
 (30.0, "shimmer", 0, 1.0, -31, .4),                                   # Claude spark
 (30.65, "click", 0, .4, -28, .1),                                     # copy chip
 (32.35, "transition", 0, .9, -31, .3),                                # mi3 iris (airy, soft)
 (34.5, "clock", 0, 1.5, -30, .4),                                     # clock
 (41.1, "swish", 0, .7, -26, .25),                                     # slide 3
 (41.65, "ting", 0, .8, -29, .3),                                      # B05 card
 (43.05, "chime", 0, .8, -29, .3),                                     # graph card
 (43.8, "notification", 0, .5, -29, .15),                              # v1
 (44.9, "notification", 0, .5, -29, .15),                              # v2
 (45.7, "notification", 0, .6, -29, .2),                               # v3
 (47.7, "knock", 0, .6, -29, .2),                                      # "not magic"
 (51.8, "beep", 0, .3, -30, .1),                                       # "automate"
 (53.5, "whoosh", 0, .7, -30, .25),                                    # ladder slide in
 (54.8, "mouse", 0, None, -26, .1),                                    # cursor start
 (57.1, "key", 0, None, -27, .1),                                      # fill
 (58.0, "tape", 0, .5, -33, .15),                                      # counter
 (59.35, "transition", 0, .6, -30, .2),                                # mi6 iris
 (62.65, "click", 0, .4, -26, .1),                                     # Cut out click
 (62.95, "zoom", 0, .9, -31, .25),                                     # scan line
 (63.8, "boing", 0, .5, -29, .15),                                     # outline
 (65.3, "chime", 0, .8, -30, .3),                                      # B07 card
 (72.05, "whoosh", 0, .9, -26, .3),                                    # slide 4
 (73.35, "transition", 0, .6, -30, .2),                                # mi7 iris (product page)
 (73.95, "boing", 0, .5, -30, .15),                                    # cards
 (74.7, "click", 0, .4, -26, .1),                                      # button click
 (75.3, "typing", 0.2, 1.3, -33, .3),                                  # thumbnails fill
 (77.75, "notification", 0, .8, -29, .3),                              # tool UI
 (78.4, "transition", 0, .6, -30, .2),                                 # mi8 iris
 (78.6, "ting", 0, .7, -29, .25),                                      # laptop
 (79.02, "success", 0, .8, -31, .3),                                   # computer
 (79.42, "success", 0, .9, -31, .3),                                   # iPhone
 (79.8, "typing", 0, .5, -32, .15),                                    # tablet
 (80.75, "transition", 0, .7, -32, .25),                               # iris out
 (81.35, "page", 0, .6, -30, .2),                                      # row 1
 (83.5, "thud", 0, .4, -29, .15),                                      # "AI boleh" stamp 1
 (84.9, "page", 0, .6, -31, .2),                                       # row 2
 (86.9, "knock", 0, .1, -90, .01),                                     # placeholder (silent, filtered out)
 (88.1, "thud", 0, .3, -30, .1),                                       # row 3
 (89.2, "battery", 0, .5, -30, .15),                                   # row 4
 (91.4, "register", 0, 1.0, -32, .3),                                  # all done
 (91.9, "swish", 0, .7, -26, .25),                                     # slide 5
 (92.65, "camera", 0.6, .8, -32, .2),                                  # raw card
]
CUES = [c for c in CUES if c[4] > -80]


def main():
    v = dec(RAW)
    n = int(DUR * SR)
    voice = np.zeros((n, 2), np.float32); voice[:min(n, len(v))] = v[:n]
    sfx = np.zeros((n, 2), np.float32); used, lines = set(), []
    for (t, key, ss, ln, pk, fo) in CUES:
        path = find(key, used); bn = os.path.basename(path)
        if bn in used: raise SystemExit("duplicate file: " + bn)
        used.add(bn)
        a = dec(path, ss=ss or None, t=ln)
        a = a - a.mean(0)
        a = a / (np.abs(a).max() + 1e-9) * db(pk)
        k = int(.003 * SR); a[:k] *= np.linspace(0, 1, k)[:, None]
        kf = min(int(fo * SR), len(a)); a[-kf:] *= np.linspace(1, 0, kf)[:, None]
        i = int(t * SR); j = min(n, i + len(a)); sfx[i:j] += a[:j - i]
        lines.append(f"{t:6.2f} {pk:5.1f} dB {bn[:70]}")
    open(os.path.join(OUT, "cues_used.txt"), "w").write("\n".join(lines))
    print(len(CUES), "cues, all unique")
    sfx *= db(SFX_GAIN)
    # ---- song: whole video, looped with an equal-power crossfade if shorter, voice-following duck ----
    b = dec(BED)
    if np.corrcoef(b[:, 0], b[:, 1])[0, 1] < 0: b[:, 1] *= -1
    XF = int(4.0 * SR)
    while len(b) < n:
        a, c = b[:-XF], b[-XF:]
        head = b[:XF]
        r = np.linspace(0, 1, XF)[:, None]
        mixx = c * np.cos(r * np.pi / 2) + head * np.sin(r * np.pi / 2)
        b = np.concatenate([a, mixx, b[XF:]])
    bed = b[:n].copy()
    t = np.arange(n) / SR
    fade = np.clip(t / 1.0, 0, 1) * np.clip((DUR - t) / 3.0, 0, 1)
    fr = int(.05 * SR); nf = n // fr
    e = np.sqrt((voice[:nf * fr, 0].reshape(nf, fr) ** 2).mean(1))
    act = (e > db(-45)).astype(float)
    sm = np.zeros(nf); cur = 0.0
    for i in range(nf):
        cur += (act[i] - cur) * (0.35 if act[i] > cur else 0.04)
        sm[i] = cur
    duck = np.interp(t, (np.arange(nf) + .5) * .05, 10 ** (DUCK * sm / 20))
    def lufs(x):
        tmp = os.path.join(OUT, "_l.raw"); x.astype(np.float32).tofile(tmp)
        r = subprocess.run(["ffmpeg", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        os.remove(tmp)
        return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    shaped = bed * (fade * duck)[:, None].astype(np.float32)
    vlu = lufs(voice); g = vlu + BED_LU - lufs(shaped)
    bed = shaped * db(g)
    print(f"voice {vlu:.1f} LUFS, bed gain {g:.1f} dB")
    mix = voice + sfx + bed
    print("mix peak %.2f dBFS" % (20 * np.log10(np.abs(mix).max())))
    tmp = os.path.join(OUT, "mix_f32.raw"); mix.astype(np.float32).tofile(tmp)
    wav = os.path.join(OUT, "mix.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", tmp, "-c:a", "pcm_s24le", wav], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", "volume=%.3f" % (0.944 / max(1e-9, float(np.abs(mix).max())) if np.abs(mix).max() > 0.944 else 1.0), "-c:a", "pcm_s24le", os.path.join(OUT, "mix_lim.wav")], check=True)
    os.remove(tmp)
    for nm, arr in (("voice", voice), ("sfx", sfx), ("bed", bed)):
        arr.astype(np.float32).tofile(tmp)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", tmp, os.path.join(OUT, f"stem_{nm}.wav")], check=True)
    os.remove(tmp)


main()
