#!/usr/bin/env python3
"""Review Produk example: portable monitor, Video C (9:16, apa dalam kotak), Pinterest HUD-callout style.
Cam A = voice + face + some product shots. Cam B = B-roll (same take, different angle).
Generates ../hf/index.html and ../hf/assets/voice.wav, ../hf/storyboard/storyboard.json
Run: MUSIC=/path/song.mp3 SFX_CLICK=/path/click.wav [MUSIC_START=0] /usr/bin/python3 build.py
Put the raws in ../hf/assets as camA.mp4 (voice + face) and camB.mp4 (B-roll).
"""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(HERE, "..", "hf")
W, H, FPS = 1080, 1920, 30
YEL = "#FFE600"

# ---------------------------------------------------------------- voice (Cam A raw seconds)
GAP = 0.12
VO = [  # (src_start, src_end)  Cam A raw seconds
    (11.38, 15.72),    # kotak memang nampak premium, barang di dalam terjaga
    (25.24, 28.95),    # ada plastic cover yang menutupi macam beli MacBook
    (72.18, 77.97),    # ada bagi 3 kabel ... kabel type C to type C
    (84.95, 86.45),    # kita ada HDMI
    (58.20, 65.72),    # boleh lekatkan dekat monitor arm ... masukkan dekat sini
    (116.85, 123.25),  # tak serabut, terus on
]

import numpy as np, wave
_AL = os.path.join(HF, "assets", "_aL.wav")
if not os.path.exists(_AL):
    subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-i", os.path.join(HF, "assets", "camA.mp4"), "-vn",
                    "-af", "pan=mono|c0=c0", "-ar", "16000", _AL], check=True)
_w = wave.open(_AL); _sr = _w.getframerate()
_x = np.frombuffer(_w.readframes(_w.getnframes()), dtype=np.int16).astype(float) / 32768
_h = int(_sr * 0.01)
_env = np.array([np.sqrt(np.mean(_x[i:i + _h] ** 2)) for i in range(0, len(_x) - _h, _h)])
_env = np.convolve(_env, np.ones(3) / 3, "same")
def snap(t, w=0.20):
    i0, i1 = max(0, int((t - w) * 100)), min(len(_env) - 1, int((t + w) * 100))
    seg = _env[i0:i1 + 1]
    # lowest energy, mild preference for the nearest candidate
    sc = seg + 0.0004 * np.abs(np.arange(i0, i1 + 1) - t * 100)
    return (i0 + int(np.argmin(sc))) / 100
VO = [((a if a < 0.3 else snap(a)), snap(b)) for a, b in VO]
print("VO snapped:", [(round(a, 2), round(b, 2)) for a, b in VO])

vo_final = []  # (final_start, final_end, src_start)
t = 0.0
for a, b in VO:
    vo_final.append((t, t + (b - a), a))
    t += (b - a) + GAP
VO_END = vo_final[-1][1]          # ~30.9
DEMO_END = VO_END + 3.8           # silent screen demo
DUR = DEMO_END + 3.2              # CTA

def F(src):
    """map Cam A raw second -> final second (only inside VO segments)"""
    for fs, fe, ss in vo_final:
        if ss - 0.01 <= src <= ss + (fe - fs) + 0.01:
            return fs + (src - ss)
    return None

# ---------------------------------------------------------------- words -> subtitle chunks
FIX = {"Macbook": "MacBook", "HDMI,": "HDMI,", "type": "type", "C": "C"}
raw = json.load(open(os.path.join(HERE, "words_camA.json")))["transcription"]
words = []
for s in raw:
    tx = s["text"].strip()
    if not tx:
        continue
    words.append((s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000, FIX.get(tx, tx)))
caps = []
for (a, b), (fs, fe, ss) in zip(VO, vo_final):
    seg = [w for w in words if w[0] >= a - 0.12 and w[1] <= b + 0.14]
    i = 0
    while i < len(seg):
        grp = [seg[i]]
        i += 1
        while i < len(seg) and len(grp) < 3:
            w = seg[i]
            prev = grp[-1][2]
            total = len(" ".join(g[2] for g in grp)) + len(w[2]) + 1
            if prev[-1] in ".,?!" and len(grp) >= 1: break
            if total > 20 and len(grp) >= 1 and w[2] != "C": break
            grp.append(w); i += 1
            if len(grp) >= 2 and grp[-1][2][-1] in ".,?!": break
        t0 = fs + (grp[0][0] - ss)
        t1 = fs + (grp[-1][1] - ss)
        caps.append([t0, t1, " ".join(g[2] for g in grp).rstrip(",.").upper()])
for i in range(len(caps) - 1):   # hold until next chunk (max 0.35 s), never overlap
    caps[i][1] = min(caps[i][1] + 0.35, caps[i + 1][0] - 0.01) if caps[i + 1][0] - caps[i][1] < 0.6 else caps[i][1] + 0.2
caps[-1][1] += 0.3

# ---------------------------------------------------------------- visual beats
# cam: A or B | src time | S zoom (1 = whole 9:16 frame) -> S2 | focus (fx,fy) in source | target (cx,cy) on screen
def beat(n, t0, t1, cam, st, S, S2, f, c, **kw):
    d = dict(n=n, t0=t0, t1=t1, cam=cam, st=st, S=S, S2=S2, f=f, c=c)
    d.update(kw); return d

v = vo_final
DEMO0 = VO_END + 0.05
B = [
 beat(1, 0.00, v[1][0], "B", 2.6, 1.0, 1.08, (.5, .55), (540, 960), line="Hook: kotak premium (Cam B), tajuk kuning atas"),
 beat(2, v[1][0], v[2][0], "A", 25.24, 1.22, 1.32, (.5, .80), (540, 1000), line="Plastic cover dalam kotak (Cam A, sync asal)"),
 beat(3, v[2][0], v[3][0], "B", 98.6, 1.25, 1.32, (.40, .62), (540, 900), line="3 kabel (Cam B close-up), stat 3 KABEL"),
 beat(4, v[3][0], v[4][0], "B", 112.3, 1.30, 1.36, (.5, .62), (540, 900), line="Hujung Type-C dan HDMI (Cam B), label HDMI"),
 beat(5, v[4][0], v[5][0], "B", 61.0, 1.45, 1.55, (.5, .70), (540, 900), line="Belakang monitor, monitor arm + universal (Cam B)"),
 beat(6, v[5][0], DEMO0, "B", 160.9, 1.18, 1.18, (.5, .7), (540, 1000), line="Skrin terus ON (Cam B): garisan HUD putih nipis + spec stack"),
 beat(7, DEMO0, DEMO_END, "A", 138.0, 1.40, 1.46, (.53, .60), (540, 650), line="Demo skrin senyap, IPS / HDR"),
 beat(8, DEMO_END, DUR, "A", 148.0, 1.10, 1.16, (.5, .55), (540, 900), line="CTA: TEKAN LINK"),
]
# the voice-less tail uses demo footage (A has the spoken-aloud audio from the screen here, never used)

# ---------------------------------------------------------------- HTML
html, js = [], []
def add(s): html.append(s)
def tw(s): js.append(s)

add(f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:'AntonLocal';src:url('assets/fonts/anton.woff2') format('woff2');font-weight:400}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}}
#root{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:#000;font-family:'Montserrat','Helvetica Neue',sans-serif}}
.cam{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;transform-origin:0 0}}
.cam video{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover}}
.ov{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none}}
/* subtitles: centre of frame, wide caps, 1-3 words */
.sub{{position:absolute;left:60px;width:960px;top:930px;height:100px;display:flex;align-items:center;justify-content:center;text-align:center;
  font-weight:800;font-size:46px;letter-spacing:.16em;color:#fff;text-transform:uppercase;white-space:nowrap;
  text-shadow:0 2px 0 rgba(0,0,0,.55),0 0 18px rgba(0,0,0,.75),0 3px 26px rgba(0,0,0,.55)}}
/* HUD callouts */
.tab{{position:absolute;background:#fff;color:#111;font-weight:800;font-size:25px;letter-spacing:.14em;padding:5px 14px 4px;text-transform:uppercase}}
.tbx{{position:absolute;border:2px solid rgba(255,255,255,.92);background-image:radial-gradient(rgba(255,255,255,.22) 1.2px,transparent 1.4px);background-size:9px 9px;background-color:rgba(10,10,10,.18);
  color:#fff;font-weight:800;font-size:46px;letter-spacing:.06em;padding:16px 20px 14px;text-transform:uppercase;white-space:nowrap;text-shadow:0 2px 12px rgba(0,0,0,.5)}}
.stat{{position:absolute;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.55)}}
.stat .big{{font-weight:800;font-size:54px;letter-spacing:.06em}}
.stat .sm{{font-weight:600;font-size:23px;letter-spacing:.34em;margin-top:6px;padding-bottom:8px;border-bottom:2px solid rgba(255,255,255,.9);display:inline-block}}
.line{{position:absolute;background:#fff;height:2px;transform-origin:0 50%}}
.dot{{position:absolute;width:12px;height:12px;border-radius:50%;background:#fff;box-shadow:0 0 10px rgba(255,255,255,.8)}}
.lbl{{position:absolute;color:#fff;font-weight:800;font-size:28px;letter-spacing:.12em;text-transform:uppercase;white-space:nowrap;text-shadow:0 2px 12px rgba(0,0,0,.65)}}
.br{{position:absolute;width:46px;height:46px;border:0 solid #fff}}
.hero{{position:absolute;left:0;width:{W}px;text-align:center;font-family:'AntonLocal',sans-serif;color:{YEL};text-transform:uppercase;line-height:1;text-shadow:0 4px 0 rgba(0,0,0,.35),0 0 30px rgba(0,0,0,.45)}}
.ghost{{position:absolute;left:0;width:{W}px;text-align:center;font-family:'AntonLocal',sans-serif;color:transparent;-webkit-text-stroke:2px rgba(255,255,255,.8);text-transform:uppercase;line-height:1}}
.ring{{position:absolute;border:4px solid {YEL};border-radius:28px;box-shadow:0 0 30px rgba(255,230,0,.55)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
""")

def cam_tf(S, f, c):
    x = c[0] - S * f[0] * W
    y = c[1] - S * f[1] * H
    x = min(0, max(W * (1 - S), x))
    y = min(0, max(H * (1 - S), y))
    return x, y

tid = 0
def nid():
    global tid; tid += 1; return tid

for b in B:
    cid = f"c{b['n']}"
    d = b["t1"] - b["t0"]
    src = "assets/camA.mp4" if b["cam"] == "A" else "assets/camB.mp4"
    add(f'<div id="{cid}" class="cam" style="z-index:1"><video id="{cid}v" class="clip" src="{src}" muted playsinline '
        f'data-start="{b["t0"]:.3f}" data-duration="{d:.3f}" data-media-start="{b["st"]:.3f}" data-track-index="{nid()}"></video></div>')
    x1, y1 = cam_tf(b["S"], b["f"], b["c"])
    x2, y2 = cam_tf(b["S2"], b["f"], b["c"])
    tw(f'tl.set("#{cid}",{{scale:{b["S"]},x:{x1:.1f},y:{y1:.1f}}},{b["t0"]:.3f});')
    tw(f'tl.to("#{cid}",{{scale:{b["S2"]},x:{x2:.1f},y:{y2:.1f},duration:{d:.3f},ease:"sine.inOut"}},{b["t0"]:.3f});')

# subtitles
for i, (t0, t1, tx) in enumerate(caps):
    add(f'<div id="sub{i}" class="sub clip" style="z-index:20" data-layout-allow-safe-zone data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{40}">{tx}</div>')
    tw(f'tl.from("#sub{i}",{{opacity:0,y:10,duration:.12,ease:"power2.out"}},{t0:.3f});')

def ov(id_, t0, t1, body, z=15):
    add(f'<div id="{id_}" class="ov clip" style="z-index:{z}" data-layout-allow-safe-zone data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{nid() + 50}">{body}</div>')

def type_in(sel, t, dur=.45):
    tw(f'tl.from("{sel}",{{clipPath:"inset(0 100% 0 0)",duration:{dur},ease:"power2.out"}},{t:.3f});')
def draw(sel, t, dur=.4):
    tw(f'tl.from("{sel}",{{scaleX:0,duration:{dur},ease:"power2.out"}},{t:.3f});')
def pop(sel, t):
    tw(f'tl.from("{sel}",{{opacity:0,scale:.6,duration:.25,ease:"back.out(2)"}},{t:.3f});')

def pos(b, p, a=0.5):
    """screen position of source point p (fx,fy) at progress a through the beat's camera glide"""
    S = b["S"] + (b["S2"] - b["S"]) * a
    x, y = cam_tf(S, b["f"], b["c"])
    return x + S * p[0] * W, y + S * p[1] * H
def box(b, bb, a=0.5, pad=0):
    x0, y0 = pos(b, (bb[0], bb[1]), a); x1, y1 = pos(b, (bb[2], bb[3]), a)
    return x0 - pad, y0 - pad, x1 + pad, y1 + pad
import math
def ptr(id_, tx, ty, lx, ly, text, color="#fff", lw=330):
    """dot at target (tx,ty); label left-aligned at x=lx (top=ly-38); line runs from the dot to the label's right end"""
    ex, ey = lx + lw, ly
    L = math.hypot(ex - tx, ey - ty); ang = math.degrees(math.atan2(ey - ty, ex - tx))
    return (f'<div class="dot" style="left:{tx - 6:.0f}px;top:{ty - 6:.0f}px"></div>'
            f'<div class="line" id="{id_}" style="left:{tx:.0f}px;top:{ty - 1:.0f}px;width:{L:.0f}px;transform:rotate({ang:.1f}deg)"></div>'
            f'<div class="lbl" style="left:{lx:.0f}px;top:{ey - 38:.0f}px;color:{color}">{text}</div>')
def brackets(b, bb, a=0.5, pad=10, n=46):
    x0, y0, x1, y1 = box(b, bb, a, pad)
    x0 = max(30, x0); x1 = min(W - 30, x1)
    return (f'<div class="br" style="left:{x0:.0f}px;top:{y0:.0f}px;border-top-width:5px;border-left-width:5px"></div>'
            f'<div class="br" style="left:{x1 - n:.0f}px;top:{y0:.0f}px;border-top-width:5px;border-right-width:5px"></div>'
            f'<div class="br" style="left:{x0:.0f}px;top:{y1 - n:.0f}px;border-bottom-width:5px;border-left-width:5px"></div>'
            f'<div class="br" style="left:{x1 - n:.0f}px;top:{y1 - n:.0f}px;border-bottom-width:5px;border-right-width:5px"></div>')

# 1 hook: yellow hero at the top + ghost outline
b = B[0]
ov("o1", 0.05, b["t1"], f'''
 <div class="hero" style="top:150px;font-size:140px">Apa dalam<br>kotak?</div>
 <div class="ghost" style="top:450px;font-size:84px;letter-spacing:.04em">unboxing</div>''')
tw('tl.from("#o1 .hero",{opacity:0,y:30,duration:.4,ease:"power3.out"},0.15);tl.from("#o1 .ghost",{opacity:0,duration:.4},0.4);')
tw(f'tl.to("#o1",{{opacity:0,duration:.25}},{b["t1"] - .3:.3f});')

# 2 plastic cover (right, upper)
b = B[1]
ov("o2", b["t0"] + .2, b["t1"], f'''
 <div class="tab" style="left:60px;top:560px">Siap</div>
 <div class="tbx" style="left:60px;top:602px">Plastic cover</div>''')
type_in("#o2 .tbx", b["t0"] + .35)

# 3 cables (left, lower)
b = B[2]
ov("o3", b["t0"] + .15, b["t1"], f'''
 <div class="tab" style="left:540px;top:1330px">Kabel</div>
 <div class="stat" style="left:540px;top:1376px"><div class="big">3 KABEL</div><div class="sm">TYPE-C · HDMI · USB-A</div></div>''')
type_in("#o3 .stat", b["t0"] + .3)

# 4 HDMI (right, middle)
b = B[3]
ov("o4", b["t0"] + .1, b["t1"], f'''
 <div class="tab" style="left:60px;top:330px">Kabel</div>
 <div class="tbx" style="left:60px;top:372px">HDMI</div>''')
type_in("#o4 .tbx", b["t0"] + .2)

# 5 monitor arm (left, upper) then universal (right, lower): two zones in one beat
b = B[4]
ov("o5", b["t0"] + .2, b["t0"] + 3.7, f'''
 <div class="tab" style="left:560px;top:330px">Pasang</div>
 <div class="tbx" style="left:560px;top:372px">Monitor arm</div>''')
type_in("#o5 .tbx", b["t0"] + .35)
ov("o5b", b["t0"] + 3.9, b["t1"], f'''
 <div class="tab" style="left:60px;top:700px">Padan</div>
 <div class="tbx" style="left:60px;top:742px">Universal</div>''')
type_in("#o5b .tbx", b["t0"] + 4.05)

# 6 terus ON: pin-style HUD (same measured bezel as video B: static camera, tick arc floats outside the bezel)
b = B[5]
d_ = "M262,640 L42,1266 L52,1288 L1064,1716"
ov("o6", b["t0"] + .15, b["t1"], f'''
 <svg width="{W}" height="{H}" style="position:absolute;left:0;top:0;overflow:visible">
  <defs><linearGradient id="gf6" gradientUnits="userSpaceOnUse" x1="262" y1="640" x2="1064" y2="1716">
   <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".18" stop-color="#fff" stop-opacity="1"/>
   <stop offset=".8" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
  <path id="hud6" d="{d_}" fill="none" stroke="url(#gf6)" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="butt"/>
  <line id="ln6" x1="168" y1="352" x2="277" y2="650" stroke="#fff" stroke-width="2" opacity=".9"/>
 </svg>
 <div class="dot" id="dt6" style="left:271px;top:644px"></div>
 <div class="stat" id="st6" style="left:60px;top:150px">
  <div style="width:62px;height:62px;border:2px solid #fff;border-radius:6px;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.28);margin-bottom:12px">
   <svg width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="28" height="18" rx="2"/><path d="M12 30h10M17 24v6"/><path d="M13 15l3 3 6-6" stroke="#FFE600"/></svg></div>
  <div class="big">TERUS ON</div><div class="sm">SEMUA DALAM KOTAK</div></div>''')
t_on = b["t1"] - 2.0
tw(f'tl.from("#st6",{{opacity:0,y:14,duration:.4,ease:"power2.out"}},{t_on:.3f});')
tw(f'tl.from("#ln6",{{opacity:0,duration:.4}},{t_on + .25:.3f});tl.from("#dt6",{{opacity:0,scale:0,duration:.3}},{t_on + .25:.3f});')
tw(f'tl.from("#hud6",{{opacity:0,duration:.5,ease:"power1.out"}},{t_on + .35:.3f});')
tw(f'tl.to("#hud6",{{strokeDashoffset:-54,duration:2.4,ease:"none"}},{t_on + .35:.3f});')

# 7 demo spec (right, lower-middle)
b = B[6]
ov("o7", b["t0"] + .2, b["t1"], f'''
 <div class="tab" style="left:620px;top:1060px">Spec</div>
 <div class="stat" style="left:620px;top:1106px"><div class="big">IPS · HDR</div><div class="sm">60 HZ · 16:9</div></div>''')
type_in("#o7 .stat", b["t0"] + .4)

# 8 CTA (one line, chest height)
b = B[7]
ov("o8", b["t0"] + .1, b["t1"], f'''
 <div class="hero" style="top:760px;font-size:150px;white-space:nowrap">Tekan Link</div>''')
tw(f'tl.from("#o8 .hero",{{opacity:0,y:36,duration:.45,ease:"power3.out"}},{b["t0"] + .2:.3f});')

# ---- audio: voice (Cam A, untouched), music bed (MUSIC), soft click on each callout (SFX_CLICK)
SONG = os.environ["MUSIC"]            # the student's own licensed song
CLK = os.environ["SFX_CLICK"]          # one soft UI click sound
_song = os.path.join(HF, "assets", "_song.wav")
if not os.path.exists(_song):
    subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-ss", os.environ.get("MUSIC_START", "0"), "-i", SONG, "-vn", "-ac", "2", "-ar", "48000", "-t", f"{DUR + 1:.1f}", _song], check=True)
_sw = wave.open(_song); _n = _sw.getnframes(); _srr = _sw.getframerate()
_s = np.frombuffer(_sw.readframes(_n), dtype=np.int16).reshape(-1, 2).astype(float) / 32768
_t = np.arange(len(_s)) / _srr
BASE, HI = -7.5, -2.5   # dB: song sits ~13 LU under the voice, then lifts on the silent demo
_g = np.where(_t < VO_END - 0.5, BASE, np.where(_t < VO_END, BASE + (HI - BASE) * (_t - (VO_END - 0.5)) / 0.5, HI))
_g = _g + (BASE - HI) * np.clip((_t - (DEMO_END - 0.2)) / 0.4, 0, 1)
_g = _g - np.where(_t > 134.0 - 98.3 - 0.3, np.minimum(30, 30 * (_t - (134.0 - 98.3 - 0.3)) / 0.4), 0)  # keep the next loud section out
_g = _g - np.where(_t > DUR - 2.0, np.minimum(60, 60 * (_t - (DUR - 2.0)) / 2.0), 0)
_g = _g + np.where(_t < 0.05, -60 * (1 - _t / 0.05), 0)
_bed = (_s * (10 ** (_g / 20))[:, None])[: int((DUR + 0.2) * _srr)]
_o = wave.open(os.path.join(HF, "assets", "bed.wav"), "wb"); _o.setnchannels(2); _o.setsampwidth(2); _o.setframerate(_srr)
_o.writeframes((np.clip(_bed, -1, 1) * 32767).astype(np.int16).tobytes()); _o.close()
subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-i", CLK, "-t", "0.34", "-af", "afade=t=out:st=0.18:d=0.16,aresample=48000", os.path.join(HF, "assets", "click.wav")], check=True)
add(f'<audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{DUR:.3f}" data-volume="1" data-track-index="90"></audio>')
# ending line in the creator's own voice: "tekan link yang ada" (Cam A 151.96-152.9, untouched), played at the start of the CTA
_c0, _c1 = snap(151.93), 152.92
subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-i", os.path.join(HF, "assets", "camA.mp4"), "-vn", "-ss", f"{_c0:.3f}", "-t", f"{_c1 - _c0:.3f}",
                "-af", "pan=stereo|c0=c0|c1=c0,aresample=48000", os.path.join(HF, "assets", "cta.wav")], check=True)
CTA_T = DEMO_END + 0.25
add(f'<audio id="ctav" src="assets/cta.wav" data-start="{CTA_T:.3f}" data-duration="{_c1 - _c0:.3f}" data-volume="1" data-track-index="99"></audio>')
add(f'<audio id="vo" src="assets/voice.wav" data-start="0" data-duration="{VO_END + .2:.3f}" data-volume="1" data-track-index="91"></audio>')
for i, tt in enumerate([B[0]["t0"] + .15, B[1]["t0"] + .35, B[2]["t0"] + .3, B[3]["t0"] + .2, B[4]["t0"] + .35, B[4]["t0"] + 4.05,
                        B[5]["t1"] - 2.0, B[6]["t0"] + .4, B[7]["t0"] + .2]):
    add(f'<audio id="clk{i}" src="assets/click.wav" data-start="{tt:.3f}" data-duration="0.34" data-volume="0.12" data-track-index="{92 + i % 4}"></audio>')
add("</div>\n<script>\nconst tl = gsap.timeline({paused:true});\n" + "\n".join(js) + '\nwindow.__timelines={"main":tl};\n</script></body></html>')
open(os.path.join(HF, "index.html"), "w").write("\n".join(html))

# voice.wav : each segment trimmed from Cam A audio (left channel to both sides, untouched otherwise)
parts, labels = [], []
cmd = ["ffmpeg", "-y", "-nostdin", "-v", "error", "-i", os.path.join(HF, "assets", "camA.mp4")]
fc = []
for i, (a, bb) in enumerate(VO):
    fc.append(f"[0:a]atrim={a}:{bb},asetpts=PTS-STARTPTS,pan=stereo|c0=c0|c1=c0,aresample=48000[a{i}]")
    parts.append(f"[a{i}]")
    if i < len(VO) - 1:
        fc.append(f"aevalsrc=0:d={GAP}:s=48000:c=stereo[s{i}]"); parts.append(f"[s{i}]")
fc.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1[out]")
subprocess.run(cmd + ["-filter_complex", ";".join(fc), "-map", "[out]", os.path.join(HF, "assets", "voice.wav")], check=True)

# storyboard.json
os.makedirs(os.path.join(HF, "storyboard"), exist_ok=True)
TS = {1: 1.3, 2: B[1]["t0"] + 1.4, 5: B[4]["t0"] + 1.4, 6: B[5]["t1"] - 0.6}
frames = []
def cap_at(t):
    for a, b2, tx in caps:
        if a <= t <= b2: return tx
    return ""
for b in B:
    t = TS.get(b["n"], min(b["t1"] - .15, b["t0"] + 1.25))
    frames.append({"n": b["n"], "t": round(t, 2), "line": cap_at(t) or "(tiada suara)", "visual": b["line"], "changed": False})
ver = 1
p = os.path.join(HF, "storyboard", "storyboard.json")
if os.path.exists(p):
    ver = json.load(open(p)).get("version", 1)
json.dump({"title": "Portable Monitor — Video C", "version": ver, "frames": frames}, open(p, "w"), ensure_ascii=False, indent=1)
print("DUR", round(DUR, 2), "VO_END", round(VO_END, 2), "caps", len(caps))
print([round(x[0], 2) for x in vo_final])
