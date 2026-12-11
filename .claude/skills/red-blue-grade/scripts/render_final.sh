#!/bin/zsh
# Final render of a HyperFrames project at max quality, then put the ORIGINAL audio back (the renderer lowers loudness ~1.6 dB),
# verify, and make a phone copy + a 25 MB chat copy.
# usage: render_final.sh <hf_dir> <audio_source.mp4> <out.mp4>
# (audio_source = the approved final whose sound must stay untouched; for a plain ad pass the render's own audio and skip the mux)
set -e
HF="$1"; AUD="$2"; OUT="$3"
RAW="${OUT%.mp4}_novoice_tmp.mp4"
cd "$HF"
npx --yes hyperframes render -o "$RAW" --fps 30 --crf 14 --video-frame-format png --workers 3 --browser-timeout 180 --player-ready-timeout 120000
ffmpeg -v error -y -i "$RAW" -i "$AUD" -map 0:v -map 1:a -c:v copy -c:a copy -movflags +faststart "$OUT" && rm -f "$RAW"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$OUT"
ffmpeg -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+(I|Peak):' | tail -2
ffmpeg -v error -i "$OUT" -an -f framemd5 /tmp/_rb_md5.txt; grep -v '^#' /tmp/_rb_md5.txt | awk -F, '{h=$NF;n++;if(h==p)d++;p=h}END{print n" frames, "d+0" identical consecutive"}'
ffmpeg -nostats -i "$OUT" -vf blackdetect=d=0.1:pix_th=0.02 -an -f null - 2>&1 | grep -c black_start || true
ffmpeg -v error -y -i "$OUT" -vf scale=540:-2 -c:v libx264 -crf 27 -preset slow -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "${OUT%.mp4}_phone.mp4"
ffmpeg -v error -y -i "$OUT" -c:v libx264 -preset slow -b:v 1050k -maxrate 1500k -bufsize 3000k -pix_fmt yuv420p -c:a copy -movflags +faststart "${OUT%.mp4}_chat25mb.mp4"
ls -l "$OUT" "${OUT%.mp4}_phone.mp4" "${OUT%.mp4}_chat25mb.mp4" | awk '{print $5,$9}'
