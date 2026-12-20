#!/bin/bash
# Render frames/scenes_src.html in headless Chrome and save the finished DOM
# (figures, waves and auto-sized tags all expanded) to build/dump_dom.html.
# usage: bash build/dump.sh            (run from the project root)
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -x "$CHROME" ] || CHROME="$(command -v google-chrome || command -v chromium || command -v chromium-browser)"
"$CHROME" --headless=new --disable-gpu --virtual-time-budget=4000 --window-size=1920,1080 \
  --dump-dom "file://$ROOT/frames/scenes_src.html" > "$ROOT/build/dump_dom.html" 2>/dev/null
grep -q '<svg id="s01"' "$ROOT/build/dump_dom.html" && echo "dump ok: build/dump_dom.html" || { echo "dump failed"; exit 1; }
