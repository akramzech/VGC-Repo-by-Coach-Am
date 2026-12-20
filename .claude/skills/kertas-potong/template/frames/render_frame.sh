#!/bin/bash
# Screenshot one finished scene (all elements visible) for style frames or a quick look.
# usage: bash frames/render_frame.sh s04 out/s04.png      (run from the project root)
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -x "$CHROME" ] || CHROME="$(command -v google-chrome || command -v chromium || command -v chromium-browser)"
mkdir -p "$(dirname "$2")"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1920,1080 \
  --virtual-time-budget=4000 --screenshot="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")" \
  "file://$ROOT/frames/scenes_src.html#$1" >/dev/null 2>&1
echo "saved $2"
