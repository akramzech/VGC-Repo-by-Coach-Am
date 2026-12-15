#!/bin/zsh
# usage: prep_matte.sh <project_dir> <presenter.mp4 in project_dir/hf/assets>
# 1) cut-out matte (CoreML, ~7 min for 80 s)  2) clean the matte edge (erode x3 + blur) -> cutout_clean.webm
cd "$1/hf/assets" || exit 1
npx --yes hyperframes@0.8.212 remove-background "$2" -o cutout_raw.webm --quality best
ffmpeg -v error -y -c:v libvpx-vp9 -i cutout_raw.webm -vf "split[a][b];[a]alphaextract,erosion,erosion,erosion,gblur=sigma=1.4[m];[b][m]alphamerge" \
  -c:v libvpx-vp9 -pix_fmt yuva420p -crf 18 -b:v 0 -auto-alt-ref 0 -cpu-used 4 -row-mt 1 -threads 8 -an cutout_clean.webm
echo CLEANDONE
