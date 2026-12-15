#!/usr/bin/env python3
"""eyes.tsv (from eyes.swift) -> eyes.json [[t, eye_x_px, eye_y_px, face_w_px], ...] at 5 fps, frame size 1080x1920.
Usage:
  mkdir fr && ffmpeg -i raw25.mp4 -vf fps=5,scale=1080:1920 fr/%04d.png
  swift eyes.swift fr > eyes.tsv
  /usr/bin/python3 eyes_to_json.py eyes.tsv eyes.json
Missing faces ('-') are filled from the nearest valid sample."""
import sys, json
W, H = 1080, 1920
rows = {}
for ln in open(sys.argv[1]):
    p = ln.split()
    if len(p) >= 4: rows[int(p[0])] = (float(p[1]) * W, float(p[2]) * H, float(p[3]) * W)
n = max(int(l.split()[0]) for l in open(sys.argv[1])) + 1
ks = sorted(rows); out = []
for i in range(n):
    k = i if i in rows else min(ks, key=lambda x: abs(x - i))
    out.append([round(i * 0.2, 2), *rows[k]])
json.dump(out, open(sys.argv[2], "w"))
print(len(out), "samples")
