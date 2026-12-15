#!/bin/bash
# Build one wall sprite sheet from any of the student's own videos (the sheets of the original ads are not shipped).
# A sheet = 90 frames sampled at 10 fps (9 s of video), tiled 10 columns x 9 rows; gen.py steps through it with
# background-size:1000% 900%, so the card "plays" even inside preserve-3d (a <video> there renders black).
#
# usage: make_sprites.sh <project_dir> <orbit|tile> <NN> <video> [start_sec]
#   orbit -> <project_dir>/hf/assets/spr2/sNN.jpg  (9:16 frames, 360x640 each; orbit cards, vertical video cards)
#            and a still <project_dir>/hf/assets/wallNN.jpg (540x960) for the thumbnail/mini cards
#   tile  -> <project_dir>/hf/assets/spr3/sNN.jpg  (16:9 frames, 480x270 each; marquee columns, tutorial burst)
#   NN    -> two digits, e.g. 03. The templates expect spr2: 03 04 07 08 10 12 14 17 18 19 22 23 and spr3: 01-11
#            (see references/pipeline.md); reuse the same video for several numbers if needed.
#   start_sec -> where the 9 s sample starts (default 0). Pick a moving, readable part of the video.
# Frames are scaled to cover and centre-cropped, never stretched.
set -euo pipefail
if [ $# -lt 4 ]; then
  sed -n '2,13p' "$0"; exit 1
fi
PROJ="$1"; KIND="$2"; NN="$3"; SRC="$4"; START="${5:-0}"
[ -f "$SRC" ] || { echo "video not found: $SRC" >&2; exit 1; }
case "$KIND" in
  orbit) W=360; H=640; OUT="$PROJ/hf/assets/spr2" ;;
  tile)  W=480; H=270; OUT="$PROJ/hf/assets/spr3" ;;
  *) echo "kind must be orbit or tile" >&2; exit 1 ;;
esac
mkdir -p "$OUT"
ffmpeg -v error -y -ss "$START" -t 9.2 -i "$SRC" -an \
  -vf "fps=10,scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1,tile=10x9" \
  -frames:v 1 -q:v 3 "$OUT/s${NN}.jpg"
if [ "$KIND" = orbit ]; then
  ffmpeg -v error -y -ss "$START" -i "$SRC" -an \
    -vf "scale=540:960:force_original_aspect_ratio=increase,crop=540:960,setsar=1" \
    -frames:v 1 -q:v 3 "$PROJ/hf/assets/wall${NN}.jpg"
fi
echo "wrote $OUT/s${NN}.jpg ($((W*10))x$((H*9)))"
