#!/bin/bash
# usage: words.sh vo/full.mp3   -> vo/full.words.txt (start end word) + pauses, for timing scenes and captions
set -e
IN="$1"; [ -f "$IN" ] || { echo "usage: words.sh <audio>"; exit 1; }
B="${IN%.*}"; HERE="$(cd "$(dirname "$0")" && pwd)"
"$HERE/../assets/template/py" "$HERE/words.py" "$IN" "$B.words.txt"
echo "pauses:"; ffmpeg -hide_banner -i "$IN" -af silencedetect=n=-35dB:d=0.3 -f null - 2>&1 | grep -oE "silence_(start|end): [0-9.]+" || true
