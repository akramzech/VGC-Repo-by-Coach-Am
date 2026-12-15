#!/bin/zsh
# usage: transcribe.sh <project_dir> <raw video>   -> src/voice.wav + src/transcript.json (word times, Malay)
mkdir -p "$1/src"; ffmpeg -v error -y -i "$2" -vn -ac 1 -ar 16000 "$1/src/voice.wav"
npx --yes hyperframes@0.8.212 transcribe "$1/src/voice.wav" -m medium -l ms --json -d "$1/src"
