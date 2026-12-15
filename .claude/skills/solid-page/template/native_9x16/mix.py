#!/usr/bin/env python3
"""Final audio mix for a Solid Page native 9:16 render.

Usage:  MUSIC=/path/song.mp3 SFX_DIR=/path/sfx python3 src/mix.py output/_video_only.mp4 output/final.mp4

- Voice: the raw presenter audio (hf/assets/presenter.mp4, or VOICE=...), never processed.
- MUSIC: a calm instrumental the student supplies, about -12 dB under the voice (fade-in 1.5 s, fade-out 4 s).
- SFX_DIR: a folder with the student's own soft SFX under these role names (missing ones are skipped):
    click.mp3 (soft mouse click), key.mp3 (key press), low_hit.mp3 (low boom), thud.mp3 (small punchy thud),
    counter.mp3 (mechanical number counter).
- DUR and the window names come from src/windows.json (written by gen.py). The SFX list below is the WORKED
  EXAMPLE: window names (C1, B1..B12, T, A8) and the fixed timestamps (30.0, 34.0, 47.62, 63.4 ...) must be
  edited for every new video so each SFX sits on a visible action.
"""
import subprocess, os, sys, json

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"   # project root (this file lives in src/)


def need(var):
    v = os.environ.get(var)
    if not v:
        sys.exit(f"mix.py: set {var} first, e.g. {var}=/path/to/{'song.mp3' if var == 'MUSIC' else 'sfx_folder'} python3 src/mix.py in.mp4 out.mp4")
    return os.path.expanduser(v)


if len(sys.argv) != 3:
    sys.exit("usage: MUSIC=... SFX_DIR=... python3 src/mix.py <video_only.mp4> <out.mp4>")
MUS = need("MUSIC")
SFX = need("SFX_DIR")
if not os.path.isfile(MUS):
    sys.exit(f"mix.py: MUSIC file not found: {MUS}")
if not os.path.isdir(SFX):
    sys.exit(f"mix.py: SFX_DIR folder not found: {SFX}")
VOICE = os.path.expanduser(os.environ.get("VOICE", R + "hf/assets/presenter.mp4"))

CL, KP, LH, TH, NC = "click.mp3", "key.mp3", "low_hit.mp3", "thud.mp3", "counter.mp3"
W = json.load(open(R + "src/windows.json"))
DUR = float(os.environ.get("DUR", max(e for s, e in W.values())))

# (time s, sfx, gain dB, length s)  -- worked example, edit per video
EV = [(W["C1"][0], LH, -9, 1.6), (W["B1"][0], CL, -7, .3), (W["B1"][0] + .4, NC, -17, 1.4)]
for n in ["B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B12"]:
    if n in W: EV.append((W[n][0], CL, -7, .3))
EV += [(W["T"][0], LH, -11, 1.4), (30.0, KP, -11, .3), (34.0, KP, -10, .3), (34.4, KP, -11, .3), (35.7, CL, -8, .3),
       (47.62, TH, -12, .3), (63.4, TH, -13, .3), (W["A8"][0], CL, -9, .3)]
EV = [(t, os.path.join(SFX, n), g, d) for t, n, g, d in EV if t < DUR]
missing = sorted({os.path.basename(p) for _, p, _, _ in EV if not os.path.exists(p)})
if missing: print("skipping missing SFX:", ", ".join(missing))
EV = [e for e in EV if os.path.exists(e[1])]

cmd = ["ffmpeg", "-v", "error", "-y", "-i", sys.argv[1], "-i", VOICE, "-i", MUS]
for t, p, g, d in EV: cmd += ["-i", p]
fc = [f"[1:a]aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=0:{DUR},asetpts=PTS-STARTPTS[v]",
      f"[2:a]aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=0:{DUR},asetpts=PTS-STARTPTS,volume=-12dB,afade=t=in:st=0:d=1.5,afade=t=out:st={DUR-4}:d=4[m]"]
lab = ["[v]", "[m]"]
for i, (t, p, g, d) in enumerate(EV):
    fc.append(f"[{i+3}:a]aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=0:{d},asetpts=PTS-STARTPTS,afade=t=out:st={max(d-.25,0.05)}:d=0.25,volume={g-4}dB,adelay={int(t*1000)}|{int(t*1000)}[s{i}]")
    lab.append(f"[s{i}]")
# +4 dB because the worked example's voice was quiet (-19.5 LUFS); check LUFS and adjust per video
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,atrim=0:{DUR},volume=4dB,alimiter=limit=0.89:level=disabled[mx]")
cmd += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[mx]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(DUR), sys.argv[2]]
subprocess.run(cmd, check=True); print("ok", len(EV), "sfx")
