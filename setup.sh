#!/usr/bin/env bash
# VGC Repo by Coach Am: one-time setup (macOS or Linux / Claude Code cloud).
# Installs what is missing: Node.js >= 22.19, ffmpeg, the Python packages the styles use, the HyperFrames browser.
# Exits with an error when a required part is missing, so a broken setup is never reported as ready.
# Windows: do not run this file. Use the prompt in setup/SETUP_CORE_14.md.
set -e
say() { printf "\n\033[1m%s\033[0m\n" "$1"; }
has() { command -v "$1" >/dev/null 2>&1; }
fail() { printf "\nBELUM SIAP: %s\n" "$1"; exit 1; }
# HyperFrames needs Node 22.19 or newer
node_ok() { "${1:-node}" -e 'const [a,b]=process.versions.node.split(".").map(Number);process.exit(a>22||(a===22&&b>=19)?0:1)' >/dev/null 2>&1; }

OS="$(uname -s)"
say "1/4 Node.js + ffmpeg"
case "$OS" in
  Darwin)
    if ! node_ok || ! has ffmpeg; then
      has brew || fail "Homebrew belum ada. Pasang dari https://brew.sh dahulu, kemudian jalankan semula: bash setup.sh"
    fi
    node_ok    || brew upgrade node 2>/dev/null || brew install node
    has ffmpeg || brew install ffmpeg
    ;;
  Linux)
    SUDO=""; [ "$(id -u)" != "0" ] && has sudo && SUDO="sudo"
    if ! node_ok || ! has ffmpeg; then
      $SUDO apt-get update -y
      has ffmpeg || $SUDO apt-get install -y ffmpeg
      if ! node_ok; then
        has curl || $SUDO apt-get install -y curl ca-certificates
        curl -fsSL https://deb.nodesource.com/setup_22.x -o /tmp/nodesource_setup.sh
        $SUDO bash /tmp/nodesource_setup.sh
        $SUDO apt-get install -y nodejs
      fi
    fi
    ;;
  *) fail "setup.sh hanya untuk Mac dan Linux. Di Windows, guna prompt dalam setup/SETUP_CORE_14.md" ;;
esac
hash -r
if ! node_ok; then
  # An older Node may still come first in PATH
  for d in /opt/homebrew/bin /usr/local/bin /usr/bin; do
    if [ -x "$d/node" ] && node_ok "$d/node"; then
      export PATH="$d:$PATH"; hash -r
      echo "Nota: Node lama masih di depan dalam PATH. Letak $d di depan PATH supaya Node baharu digunakan."
      break
    fi
  done
fi
node_ok    || fail "Node.js mesti 22.19 ke atas (sekarang: $(node --version 2>/dev/null || echo tiada))."
has ffmpeg || fail "ffmpeg tiada."
node --version; ffmpeg -version | head -1

say "2/4 Python packages"
# Pick a python that can install packages (macOS system python first, it is what the style scripts were tested with)
PY=python3; [ "$OS" = "Darwin" ] && [ -x /usr/bin/python3 ] && PY=/usr/bin/python3
PKGS="numpy scipy pillow opencv-python-headless pypdf soundfile faster-whisper matplotlib"
py_ok() { $PY -c "import numpy, scipy, PIL, cv2, pypdf, soundfile, faster_whisper, matplotlib" >/dev/null 2>&1; }
if ! py_ok; then
  $PY -m pip install --user $PKGS 2>/dev/null \
    || $PY -m pip install --user --break-system-packages $PKGS \
    || true
fi
py_ok || { $PY -c "import numpy, scipy, PIL, cv2, pypdf, soundfile, faster_whisper, matplotlib" || true; fail "ada package Python yang tak boleh dimuatkan (lihat ralat di atas)."; }
echo "python ok: $PY"

say "3/4 HyperFrames + render browser"
npx --yes hyperframes --version        || fail "HyperFrames tak boleh dijalankan."
npx --yes hyperframes browser ensure   || fail "Browser untuk render tak dapat dipasang. Dalam cloud, semak Network access environment."

say "4/4 Check"
npx --yes hyperframes doctor || fail "hyperframes doctor jumpa masalah (lihat senarai di atas). Betulkan dan jalankan semula: bash setup.sh"
mkdir -p input output work
echo
echo "Siap! Letak fail dalam input/ dan beritahu Claude style yang kau nak."
