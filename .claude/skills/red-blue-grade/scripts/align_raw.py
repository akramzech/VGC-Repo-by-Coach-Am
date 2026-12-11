#!/usr/bin/env python3
"""Time-align the student's RAW take with the finished edit's a-roll (audio envelope cross-correlation).
usage: align_raw.py RAW.mov FINAL_OR_AROLL.mp4 [window_s=6] [step_s=10]
Prints, per window of the edit, the lag (raw_time = edit_time + lag) and the correlation (>0.85 = trustworthy).
Silence windows give None / low correlation: those are the places where the edit stretched the a-roll (hold frame).
Needs ffmpeg + numpy (use /usr/bin/python3)."""
import subprocess, sys, tempfile, os, numpy as np
raw, fin = sys.argv[1], sys.argv[2]
w = float(sys.argv[3]) if len(sys.argv) > 3 else 6
step = float(sys.argv[4]) if len(sys.argv) > 4 else 10
def load(p):
    t = tempfile.mktemp(suffix='.f32')
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-ac','1','-ar','8000','-f','f32le',t],check=True)
    x = np.fromfile(t, dtype='<f4'); os.remove(t); return x
def env(x, hz=50):
    h = 8000 // hz; n = len(x) // h
    e = np.abs(x[:n*h]).reshape(n, h).mean(1); e = np.convolve(e, np.ones(3)/3, 'same')
    return (e - e.mean()) / (e.std() + 1e-9)
er, ef = env(load(raw)), env(load(fin)); hz = 50
def lag(e0, lo=-20, hi=10):
    a = ef[int(e0*hz):int((e0+w)*hz)]
    if len(a) < w*hz or a.std() < 0.05: return None
    best = None
    for L in np.arange(lo, hi, 0.02):
        s = int((e0+L)*hz)
        if s < 0 or s+len(a) > len(er): continue
        c = np.corrcoef(a, er[s:s+len(a)])[0, 1]
        if best is None or c > best[1]: best = (round(float(L), 2), round(float(c), 2))
    return best
t = 0.0
while t + w <= len(ef)/hz:
    print(f'edit {t:7.1f}s  ->', lag(t)); t += step
