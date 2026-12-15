#!/bin/bash
# Presenter cut-out that is pixel-identical to the footage: source Y/U/V + matte alpha (no RGB round trip, no edge
# recolouring), tagged BT.709, so it never looks "layered" or shifts the grade.
# Usage: scripts/person_exact.sh <footage.mov> <out person.webm> <matte.webm> [matte_part2.webm ...]
# (several matte parts are concatenated in order, e.g. when a matte job had to be resumed for the tail)
set -e
SRC="$1"; OUT="$2"; shift 2
IN=(); CAT=""; i=1
for m in "$@"; do IN+=(-c:v libvpx-vp9 -i "$m"); CAT+="[$i:v]"; i=$((i+1)); done
N=$#
ffmpeg -v error -y -i "$SRC" "${IN[@]}" \
  -filter_complex "${CAT}concat=n=$N:v=1,format=yuva420p,alphaextract[a];[0:v]format=yuv420p[v];[v][a]alphamerge,format=yuva420p[o]" \
  -map "[o]" -an -c:v libvpx-vp9 -pix_fmt yuva420p -crf 12 -b:v 0 -deadline good -cpu-used 3 -row-mt 1 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv "$OUT"
echo "done -> $OUT"
