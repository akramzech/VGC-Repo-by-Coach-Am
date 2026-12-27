#!/bin/bash
# usage: new_story.sh <project-folder> [contoh]
#   copy the template and get the tools ready; "contoh" starts from the finished Mahsuri example (23 scenes, no voice file)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; P="$1"
[ -z "$P" ] && { echo "usage: new_story.sh <project-folder> [contoh]"; exit 1; }
[ -e "$P/src/beats.json" ] && { echo "$P already has a project; not overwriting"; exit 1; }
for c in node npm ffmpeg; do command -v $c >/dev/null || { echo "missing: $c (jalankan setup.sh dalam folder repo)"; exit 1; }; done
node "$HERE/engine.mjs" "$P"
cp -R "$HERE/../assets/template/." "$P/"; mkdir -p "$P/vo" "$P/sfx" "$P/build" "$P/output"; chmod +x "$P/py"
if [ "$2" = "contoh" ]; then X="$HERE/../references/example-mahsuri"
  cp "$X/10_shots.js" "$X/beats.json" "$P/src/"; cp "$X/cues.py" "$P/audio/"; cp "$X/storyboard.json" "$P/storyboard/"; fi
cd "$P"
npm install --silent --no-audit --no-fund
node -e "import('playwright').then(p=>p.chromium.launch()).then(b=>b.close())" 2>/dev/null || npx playwright install chromium
./py -c "print('python ok')"
echo "ready: $P"
