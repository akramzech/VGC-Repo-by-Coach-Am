#!/usr/bin/env bash
# 4:3 centre crops (1080x810), single clean shot each, 25 fps, light enhance; hook side bands; blurred backdrops.
# Put this script in the project root (next to assets/, like build.py), then:
#   BROLL_DIR=/path/to/the/students/finished/videos ./make_broll.sh
# BROLL_DIR = folder of the student's own finished 16:9 videos (event aftermovies, session recaps...).
# SRC_A / SRC_B = the two source files inside it (defaults: source_a.mp4, source_b.mp4); override as needed.
# The timestamps below are the clean shots picked for the first video: replace them with clean shots from the
# student's footage (no burned-in text, no logo cards, no light-leak washes, no hidden shot changes; check at 6 fps).
set -euo pipefail

if [ -z "${BROLL_DIR:-}" ]; then
  echo "make_broll.sh: set BROLL_DIR to the folder of the student's own finished videos, e.g." >&2
  echo "  BROLL_DIR=\"\$HOME/Videos/finished\" ./make_broll.sh" >&2
  exit 1
fi
if [ ! -d "$BROLL_DIR" ]; then
  echo "make_broll.sh: BROLL_DIR=$BROLL_DIR is not a folder." >&2
  exit 1
fi
A="$BROLL_DIR/${SRC_A:-source_a.mp4}"
B="$BROLL_DIR/${SRC_B:-source_b.mp4}"
for f in "$A" "$B"; do
  [ -f "$f" ] || { echo "make_broll.sh: missing source video $f (set SRC_A / SRC_B to file names inside BROLL_DIR)." >&2; exit 1; }
done

DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="$DIR/assets/broll"; mkdir -p "$OUT"
SPHERE="${SPHERE:-$DIR/assets/sphere.mp4}"   # the student's own 3D video wall for the end card

ENH="crop=ih*4/3:ih:(iw-ih*4/3)/2:0,scale=1080:810:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7:5:5:0"
mk(){ # name src start dur [extra vf]
  ffmpeg -nostdin -v error -y -ss "$3" -t "$4" -i "$2" -vf "$ENH${5:+,$5},fps=25" -an -c:v libx264 -crf 15 -preset slow -g 10 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$OUT/$1.mp4"; }
DK="eq=contrast=1.1:brightness=-0.1:saturation=0.9"
# hook clips get a freeze-extend of 0.2 s so each word can be read (tpad clones the last frame)
mk h1 "$A" 31.15 1.3 "$DK,tpad=stop_mode=clone:stop_duration=0.2"
mk h2 "$A" 12.3 1.35 "$DK,tpad=stop_mode=clone:stop_duration=0.2"
mk h3 "$B" 49.9 1.6 "$DK,tpad=stop_mode=clone:stop_duration=0.2"
mk m1 "$B" 6.95 1.7
mk i2a "$A" 5.3 1.1
mk i2c "$B" 12.1 1.3
mk i2b "$B" 31.0 1.6
mk t1 "$B" 44.6 1.7
mk t2 "$A" 25.85 1.6
mk t3 "$B" 37.9 1.7
# hook side bands (1080x556, full-width crop of the 16:9 frame): different footage above and below the 4:3 picture, swapping on staggered cuts
BAND="crop=iw:iw*556/1080:0:(ih-iw*556/1080)/2,scale=1080:556:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.7:5:5:0,eq=contrast=1.05:brightness=-0.05"
mb(){ ffmpeg -nostdin -v error -y -ss "$3" -t "$4" -i "$2" -vf "$BAND,fps=25" -an -c:v libx264 -crf 16 -preset slow -g 10 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$OUT/$1.mp4"; }
mb u1 "$A" 34.15 1.05
mb u2 "$B" 8.90 1.30
mb u3 "$A" 10.60 1.20
mb u4 "$A" 24.38 1.35
mb d1 "$B" 28.00 0.70
mb d2 "$B" 10.55 1.25
mb d3 "$B" 39.95 1.25
mb d4 "$B" 29.50 1.25
mb d5 "$B" 41.55 0.70
# backdrops for the 4:3 cut-aways: the SAME footage enlarged to full frame, blurred, 50% opacity over black
bgmk(){ # src out [start] [dur]
  local ss=() tt=()
  [ -n "${3:-}" ] && ss=(-ss "$3")
  [ -n "${4:-}" ] && tt=(-t "$4")
  ffmpeg -nostdin -v error -y ${ss[@]+"${ss[@]}"} -i "$1" ${tt[@]+"${tt[@]}"} -vf "scale=-2:1920:flags=bicubic,crop=1080:1920,gblur=sigma=34:steps=2,format=gbrp,lutrgb=r=val*0.5:g=val*0.5:b=val*0.5,format=yuv420p,fps=25" -an -c:v libx264 -crf 18 -preset medium -g 10 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$2"; }
for n in m1 i2a i2c i2b t1 t2 t3; do bgmk "$OUT/$n.mp4" "$OUT/bg_$n.mp4"; done
if [ -f "$SPHERE" ]; then
  bgmk "$SPHERE" "$OUT/bg_vs.mp4" 1.367 2.7
else
  echo "make_broll.sh: no end wall at $SPHERE (set SPHERE=... or put sphere.mp4 in assets/); skipped bg_vs.mp4." >&2
fi
echo "B-roll written to $OUT"
