# Contact sheet of both cams: python3 sheet.py <assets_dir> <out_dir>
# Edit the rows (file, list of source seconds) to scan the moments you need.
import subprocess, sys, os
from PIL import Image
A=sys.argv[1].rstrip("/")+"/"; D=sys.argv[2].rstrip("/")+"/"; os.makedirs(D, exist_ok=True)
rows=[("camA.mp4",[12,14,16,19,23,25,27,29]),("camB.mp4",[2,6,10,14,18,22,26,30]),("camB.mp4",[34,38,42,46,62,78,90,130])]
W=200; H=356; sheet=Image.new("RGB",(W*8,H*len(rows)))
for r,(f,ts) in enumerate(rows):
    for c,t in enumerate(ts):
        o=D+f"cc_{r}_{c}.png"
        subprocess.run(["ffmpeg","-y","-nostdin","-v","error","-ss",str(t),"-i",A+f,"-frames:v","1","-vf",f"scale={W}:{H}",o])
        sheet.paste(Image.open(o),(c*W,r*H))
sheet.save(D+"contact_sheet.png")
