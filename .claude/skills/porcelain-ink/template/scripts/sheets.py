# portrait storyboard sheets: /usr/bin/python3 scripts/sheets.py v1   (needs PIL; edit the T list of beat times first)
import subprocess, glob, re, sys, shutil
from PIL import Image, ImageDraw, ImageFont
tag = sys.argv[1]
T = [0.8, 2.9, 4.4, 5.4, 6.9, 8.6, 9.7, 11.6, 13.0, 15.9, 17.6, 18.8, 20.9, 22.2, 24.6, 25.3, 27.0, 28.9, 30.6, 31.8, 33.6, 35.6, 38.8, 40.6, 42.4, 44.2, 45.8, 47.6, 49.6, 51.8, 55.0, 56.0, 57.3, 58.5, 60.4, 62.8, 63.5, 64.0, 66.0, 69.6, 70.9, 73.8, 74.8, 75.5, 76.3, 77.4, 77.9, 78.6, 79.9, 82.4, 85.2, 88.5, 91.7, 93.0, 93.7, 94.6, 95.4, 96.9]
T = sorted(set(T + [13.9, 25.9, 41.5, 72.4, 92.2]))
notes = {13.9: "slide", 25.9: "slide", 41.5: "slide", 72.4: "slide", 92.2: "slide"}
out = 'build/sn_sheets'; shutil.rmtree(out, ignore_errors=True)
subprocess.run(['npx', 'hyperframes', 'snapshot', '--at', ','.join(map(str, T)), '--no-end', '--describe', 'false', '-o', '../' + out], cwd='hf', check=True, capture_output=True)
fs = sorted(f for f in glob.glob(out + '/frame-*.png') if 'conflicted' not in f)
try:
    f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 22)   # macOS; any TTF works
except OSError:
    f = ImageFont.load_default()
W, H = 360, 640
per = 8; n = (len(fs) + per - 1) // per
for sh in range(n):
    sub = fs[sh * per:(sh + 1) * per]
    img = Image.new('RGB', (4 * W + 50, 2 * (H + 44) + 10), (24, 24, 24)); d = ImageDraw.Draw(img)
    for i, p in enumerate(sub):
        t = float(re.search(r'at-([\d.]+)s', p).group(1)); x = 10 + (i % 4) * (W + 10); y = 8 + (i // 4) * (H + 44)
        img.paste(Image.open(p).convert('RGB').resize((W, H)), (x, y + 34)); d.text((x, y + 4), f"{sh * per + i + 1}. {t}s {notes.get(t, '')}"[:46], font=f, fill=(255, 230, 0))
    img.save(f'storyboard/storyboard_{tag}_{sh + 1}_of_{n}.jpg', quality=88)
print(n, 'sheets')
