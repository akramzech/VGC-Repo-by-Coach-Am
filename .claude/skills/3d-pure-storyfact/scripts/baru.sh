#!/bin/bash
# guna: baru.sh <folder projek> [contoh]   salin enjin ke folder baru; "contoh" = filem Jerung Salah Orang (gambar sahaja)
set -e; [ -n "$1" ] || { echo "guna: baru.sh <folder projek> [contoh]"; exit 1; }
[ -e "$1" ] && [ -n "$(ls -A "$1")" ] && { echo "Folder '$1' sudah ada isi. Pilih nama lain."; exit 1; }
K="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$1"; cp -R "$K/template/." "$1/"
if [ "$2" = contoh ]; then cp "$K/contoh/jerung/projek.json" "$K/contoh/jerung/bunyi.py" "$1/"; cp "$K/contoh/jerung/src/"*.js "$1/src/"; fi
cd "$1"; mkdir -p gambar audio/muzik audio/sfx; pwd
PY=python3; if [ "$(uname -s)" = Darwin ] && [ -x /usr/bin/python3 ]; then PY=/usr/bin/python3; elif ! python3 -c "" >/dev/null 2>&1; then PY=python; fi
"$PY" bina.py semak-alat
