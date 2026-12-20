#!/usr/bin/env python3
"""Find where each spoken phrase starts in the VO, by energy (silence gaps), not Whisper word times.

usage: /usr/bin/python3 build/vo_cues.py hf/assets/vo.mp3 [noise_dB=-35] [min_gap_s=0.22]

Prints every speech phrase as  start - end  (seconds). Use the phrase starts as
V(seconds) cues in build/scenes_js.py, and the starts of each scene's first phrase to fill
build/beats.json (a scene lasts from its first phrase to the next scene's first phrase;
the last scene also gets ~2.5 s of hold after the voice ends).
"""
import re, subprocess, sys

src = sys.argv[1]
noise = sys.argv[2] if len(sys.argv) > 2 else '-35'
gap = sys.argv[3] if len(sys.argv) > 3 else '0.22'
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                           capture_output=True, text=True).stdout.strip())
log = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', src, '-af',
                      'silencedetect=noise=%sdB:d=%s' % (noise, gap), '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
# speech = gaps between silences
speech, t = [], 0.0
for s0, s1 in zip(starts, ends + [dur]):
    if s0 - t > 0.05:
        speech.append((t, s0))
    t = s1
if dur - t > 0.05:
    speech.append((t, dur))
print('VO length %.2f s, %d phrases' % (dur, len(speech)))
for i, (a, b) in enumerate(speech, 1):
    print('%3d  %7.2f - %7.2f  (%.2f s)' % (i, a, b, b - a))
