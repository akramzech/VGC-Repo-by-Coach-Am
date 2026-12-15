#!/usr/bin/env python3
"""Final audio mix for a Solid Page landscape / 1:1 / 9:16 render.

Usage:  MUSIC=/path/song.mp3 SFX_DIR=/path/sfx python3 src/mix.py output/_video_only.mp4 output/final.mp4

- Voice: the raw presenter audio (hf/assets/presenter.mp4, or VOICE=...), never processed.
- MUSIC: a calm instrumental the student supplies, about -12 dB under the voice (fade-in 1.5 s, fade-out 4 s).
- SFX_DIR: a folder with the student's own soft SFX under these role names (missing ones are skipped):
    click.mp3, key.mp3, low_hit.mp3, thud.mp3, counter.mp3, plus optional dark_hit.mp3 (dark cinematic low hit),
    unplug.mp3 (battery/charger pull), page_flip.mp3, soft_whoosh.mp3.
- DUR (66.3) and every timestamp in EV are the WORKED EXAMPLE (a 66 s landscape ad): edit them for every new
  video (set DUR=... or edit the default) so each SFX sits on a visible action.
"""
import subprocess, os, sys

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
DUR = float(os.environ.get("DUR", 66.3))

CL, KP, LH, TH, NC = "click.mp3", "key.mp3", "low_hit.mp3", "thud.mp3", "counter.mp3"
DK, BT, FP, WH = "dark_hit.mp3", "unplug.mp3", "page_flip.mp3", "soft_whoosh.mp3"
# (time s, sfx, gain dB, length s)  -- worked example, edit per video
EV = [(5.47, LH, -9, 1.6), (7.84, CL, -7, .3), (9.6, KP, -8, .3), (13.0, CL, -7, .3), (16.28, BT, -8, .8), (17.77, TH, -16, .3), (18.17, KP, -12, .3), (18.57, TH, -16, .3),
      (19.5, NC, -16, 1.4), (20.24, CL, -7, .3), (25.08, KP, -8, .3), (26.25, DK, -13, 1.5), (27.18, CL, -6, .3), (28.74, LH, -9, 1.6), (30.6, CL, -7, .3), (33.88, KP, -8, .3),
      (37.2, FP, -10, 1.4), (37.3, KP, -10, .3), (38.45, CL, -9, .3), (39.55, KP, -10, .3), (40.2, WH, -12, 1.4), (41.65, CL, -8, .3), (51.0, CL, -7, .3), (53.56, KP, -9, .3), (56.22, CL, -8, .3),
      (56.88, KP, -9, .3), (60.71, CL, -7, .3), (62.86, TH, -12, .3), (63.72, LH, -8, 1.6)]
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
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=longest,atrim=0:{DUR},volume=-1dB[mx]")
cmd += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[mx]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(DUR), sys.argv[2]]
subprocess.run(cmd, check=True)
print("ok", len(EV), "sfx")
