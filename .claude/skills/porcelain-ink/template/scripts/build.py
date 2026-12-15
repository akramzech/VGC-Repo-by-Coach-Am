#!/usr/bin/env python3
"""Porcelain Ink worked example: 9:16 (1080x1920) build of a 97 s Malay talking-head ad about AI-assisted editing.
Presenter cut-out on tinted porcelain plates, keyword lockups, analogy B-roll built in HTML/SVG. Writes hf/index.html.
All times, words and assets below belong to that example: re-script SEGS, LOCKS, plates_html, the JS beats and the
product remake (hub_html) for the new video. Logo = placeholder assets/img/logo.png ("Nama Brand").
Run from the project root:
    /usr/bin/python3 scripts/build.py"""
import json, os

W, H = 1080, 1920
DUR = 97.4
INK, ULT, AMB, ORG, PORC, RED, GRN = "#0E1330", "#2D4BFF", "#FFB020", "#D97757", "#F5F3EE", "#E5271D", "#1FB66B"
HT = json.load(open("build/headtrack.json")) if os.path.exists("build/headtrack.json") else None

# ---- presenter poses: (t0, t1, scale, head centre x on screen, head top y on screen, raw?) ---------------------------
# between segments the pose glides (smoothstep); gaps between segments = slow glide under the slide transitions
SEGS = [
    (0.0, 13.4, 1.10, 560, 445, 1),   # first ~13 s = untouched raw footage (no cut-out, no plate)
    (14.2, 19.6, 1.2, 730, 830, 0), (20.4, 25.4, 1.2, 370, 830, 0),
    (26.2, 31.9, 1.08, 540, 930, 0),
    (32.7, 41.0, 1.2, 730, 860, 0), (41.9, 46.0, 1.2, 370, 860, 0),
    (46.8, 53.4, 1.10, 560, 445, 1),
    (54.3, 59.0, 1.2, 720, 1010, 0), (59.9, 64.0, 1.2, 700, 950, 0), (64.8, 72.0, 1.2, 680, 890, 0),
    (72.8, 91.8, 1.10, 540, 905, 0), (92.6, DUR, 1.30, 760, 720, 0),
]
# plate-time windows where the soft shadow under the cut-out is on (never on raw segments: matte must equal footage)
SHADOW = [(13.6, 46.6), (53.9, DUR)]

def _med(vals):
    v = sorted(vals); return v[len(v) // 2]

def head_at(t):
    if not HT:
        return 440, 600
    pts = [(tt, y, x) for tt, y, x in HT if abs(tt - min(t, 97.2)) <= 1.2] or [HT[0]]
    return _med([p[1] for p in pts]), _med([p[2] for p in pts])

def pose_at(t):
    s0 = SEGS[0]
    if t <= s0[0]: return s0
    for i, s in enumerate(SEGS):
        if s[0] <= t <= s[1]: return s
        if i + 1 < len(SEGS) and s[1] < t < SEGS[i + 1][0]:
            n = SEGS[i + 1]; u = (t - s[1]) / (n[0] - s[1]); w = u * u * (3 - 2 * u)
            return (t, s[2] + (n[2] - s[2]) * w, s[3] + (n[3] - s[3]) * w, s[4] + (n[4] - s[4]) * w, s[5] if w < .5 else n[5])
    return SEGS[-1]

ZOOM_CALM = 0.7     # compress every zoom amount towards 1.0 (calmer zoom in / out)
SMOOTH_S = 2.2      # seconds: triangular low-pass on the camera path (no jitter, slow glides)

def cam_nodes():
    import numpy as np
    step = .125
    ts = [round(i * step, 3) for i in range(int(DUR / step) + 1)] + [DUR]
    rows = []
    for t in ts:
        t_ = min(t, DUR)
        p = pose_at(t_)
        for s_ in SEGS:
            if s_[0] <= t_ < s_[1] or (s_ is SEGS[-1] and t_ <= s_[1]): p = s_; break
        S0, hx, top, raw = p[2], p[3], p[4], p[5]
        S = 1.0 + (S0 - 1.0) * ZOOM_CALM
        ty0, cx0 = head_at(t_)
        rows.append([S, hx - S * cx0, top - S * ty0, raw])
    a = np.array([[r[0], r[1], r[2]] for r in rows], float)
    k = max(1, int(round(SMOOTH_S / step / 2)))
    ker = np.concatenate([np.arange(1, k + 1), np.arange(k - 1, 0, -1)]).astype(float); ker /= ker.sum()
    pad = len(ker) // 2
    sm = np.stack([np.convolve(np.pad(a[:, c], (pad, pad), mode='edge'), ker, mode='valid') for c in range(3)], 1)
    out = []
    for t, r, (S, Tx, Ty) in zip(ts, rows, sm):
        Tx = max(W - S * W, min(0, Tx))
        w = 0.0
        for s_ in SEGS:
            if s_[5]:
                d = max(s_[0] - 0.6 - t, t - (s_[1] + 0.6), 0.0)
                x = min(1.0, d / 1.4); w = max(w, 1 - x * x * (3 - 2 * x))
        Tyc = max(H - S * H, min(0, Ty))
        Ty = w * Tyc + (1 - w) * Ty      # no exposed top edge while the slide is still covering the raw shot
        out.append([round(t, 3), round(float(S), 4), round(float(Tx), 1), round(float(Ty), 1)])
    return out

TABI = ["".join([f'<img src="assets/logos/{f}" style="position:static;width:44px;height:44px;border-radius:11px;object-fit:contain"/>',
                  f'<span style="position:static;font-size:28px;letter-spacing:0">{n}</span>']) for f, n in (("premiere.svg", "Premiere"), ("capcut.png", "CapCut"), ("claude.png", "Claude"))]

LOCKS = [
 # ---- hook (raw footage, text only in the clear wall zone above the cap, y 180-395)
 dict(id="k1", cls="k", y=186, size=32, color=INK, words=[("EDIT", 0.0), ("VIDEO", .18), ("GUNA", .5)], t1=3.2),
 dict(id="s1", cls="s", y=232, size=118, color=ULT, words=[("Claude", .92), ("AI", 1.12)], t1=3.2),
 dict(id="s2", cls="p", y=352, size=50, color=INK, words=[("takat buat", 1.74), ("animation", 2.3), ("je ke?", 2.62)], t1=3.2),
 dict(id="k2", cls="k", y=186, size=32, color=INK, words=[("KELUAR", 3.3)], t1=4.95),
 dict(id="s3", cls="s", y=232, size=118, color=ULT, words=[("text", 3.76), ("effect", 3.96)], t1=4.95),
 dict(id="s4", cls="p", y=352, size=54, color=INK, words=[("macam-macam?", 4.3)], t1=4.95),
 dict(id="s5", cls="s", y=196, size=74, color=INK, words=[("Sebenarnya", 5.3)], t1=6.3),
 dict(id="h1", cls="s", y=282, size=112, color=ULT, words=[("tak.", 5.66)], t1=6.3),
 # ---- enhance (raw footage, ink text)
 dict(id="e1", cls="k", y=186, size=32, color=INK, words=[("AI", 6.56), ("DATANG", 6.7), ("NI", 7.18)], t1=8.9),
 dict(id="e2a", cls="p", y=236, size=58, color=INK, words=[("bukan", 7.24)], t1=8.9),
 dict(id="e2b", cls="s", y=300, size=92, color=INK, words=[("ganti kita", 7.72)], t1=8.9),
 dict(id="e3", cls="s", y=208, size=140, color=ULT, words=[("enhance", 9.06)], t1=10.5),
 dict(id="e4", cls="p", y=344, size=48, color=INK, words=[("siapa", 9.44), ("kita.", 9.94)], t1=10.5),
 # ---- raw B
 dict(id="rb0", cls="k", y=190, size=34, color=INK, words=[("AI", 46.3), ("NI", 46.48)], t1=49.0),
 dict(id="rb1", cls="s", y=232, size=100, color=INK, words=[("bukan", 46.68), ("magic", 46.82)], t1=49.0),
 dict(id="rb2", cls="k", y=190, size=34, color=INK, words=[("TAPI", 49.1), ("AI", 49.38), ("BOLEH", 49.7)], t1=51.1),
 dict(id="rb3", cls="s", y=232, size=170, color=ULT, words=[("SOP", 50.24)], t1=51.1),
 dict(id="rb4", cls="h", y=232, size=130, color=INK, words=[("autokan", 51.44)], t1=53.4),
 dict(id="rb5", cls="k", y=190, size=34, color=INK, words=[("SEMUA", 52.14), ("TEKNIK", 52.48), ("MANUAL", 53.12)], t1=53.4),
 # ---- final (on ultramarine)
 dict(id="f1", cls="s", y=290, size=96, color="#fff", words=[("Direction", 92.4), ("clear,", 92.76)], t1=93.2),
 dict(id="f2", cls="s", y=290, size=96, color="#fff", words=[("ada", 93.42), ("clarity,", 93.66)], t1=94.0),
 dict(id="f3a", cls="p", y=272, size=52, color="#fff", words=[("VIDEO", 94.36), ("HASIL", 94.7)], t1=97.3),
 dict(id="f3b", cls="h", y=352, size=190, color="#fff", words=[("POWER.", 95.1)], t1=97.3),
]

CSS = """
:root{--ink:__INK__;--ult:__ULT__;--amb:__AMB__;--org:__ORG__}
*{margin:0;padding:0;box-sizing:border-box}
html,body{margin:0;width:__W__px;height:__H__px;overflow:hidden;background:#000}
#root{position:relative;width:__W__px;height:__H__px;overflow:hidden;background:#000;font-family:'Poppins',sans-serif;color:var(--ink)}
#foot,#plates,#pmatw,#fx,#fg,#wave{position:absolute;left:0;top:0;width:__W__px;height:__H__px}
#foot{z-index:1;overflow:hidden;background:#9ba6b0} #plates{z-index:5} #pmatw{z-index:20;overflow:hidden} #fg{z-index:40} #wave{z-index:70;pointer-events:none}
#cam,#camP{position:absolute;left:0;top:0;width:__W__px;height:__H__px;transform-origin:0 0}
#base,#pmat{position:absolute;left:0;top:0;width:__W__px;height:__H__px}
.plate{position:absolute;left:0;top:0;width:__W__px;height:__H__px;overflow:hidden;opacity:0}
.plate *{position:absolute}
.plate .bgw{left:0;top:0;width:__W__px;height:__H__px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,1.000) 0%,rgba(0,0,0,1.000) 5%,rgba(0,0,0,1.000) 10%,rgba(0,0,0,1.000) 15%,rgba(0,0,0,1.000) 20%,rgba(0,0,0,0.999) 25%,rgba(0,0,0,0.982) 30%,rgba(0,0,0,0.943) 35%,rgba(0,0,0,0.886) 40%,rgba(0,0,0,0.813) 45%,rgba(0,0,0,0.729) 50%,rgba(0,0,0,0.637) 55%,rgba(0,0,0,0.539) 60%,rgba(0,0,0,0.441) 65%,rgba(0,0,0,0.344) 70%,rgba(0,0,0,0.253) 75%,rgba(0,0,0,0.171) 80%,rgba(0,0,0,0.101) 85%,rgba(0,0,0,0.047) 90%,rgba(0,0,0,0.012) 95%,rgba(0,0,0,0.000) 100%);mask-image:linear-gradient(180deg,#000 0%,#000 36%,rgba(0,0,0,.6) 55%,rgba(0,0,0,.3) 74%,rgba(0,0,0,.2) 92%)}
.plate .bgc{left:0;top:0;width:100%;height:100%}
.plate .dots{left:-60px;top:-60px;width:1200px;height:2040px;background-image:radial-gradient(rgba(14,19,61,.11) 2.4px,transparent 3px);background-size:50px 50px}
#pE .dots,#pF .dots{background-image:radial-gradient(rgba(255,255,255,.16) 2.4px,transparent 3px)}
#pH .bgc{background:linear-gradient(180deg,#F9F8F4,#EDEAE1)} #pG .bgc{background:linear-gradient(180deg,#FBF4E8,#F0E8D8)}
#pK .bgc{background:linear-gradient(180deg,#FFF6DF,#F6E8C4)} #pT .bgc{background:linear-gradient(180deg,#F1F4FA,#E1E7F3)}
#pL .bgc{background:linear-gradient(180deg,#F3F6F1,#E4EAE0)} #pLad .bgc{background:linear-gradient(180deg,#EEF0F7,#DFE3F0)}
#pV .bgc{background:linear-gradient(180deg,#F8F7F3,#ECE9E0)} #pB .bgc{background:linear-gradient(180deg,#F6F5F1,#E9E6DD)}
#pE .bgc,#pF .bgc{background:radial-gradient(130% 80% at 50% 18%,#5A74FF 0%,#2D4BFF 46%,#1B2FC4 100%)}
.lk{position:absolute;left:0;width:__W__px;text-align:center;white-space:nowrap;line-height:1}
.lk .w{display:inline-block;opacity:0;margin:0 .13em}
.lk.k .w{font-family:'Poppins',sans-serif;font-weight:700;letter-spacing:.16em}
.lk.s .w{font-family:'Poppins',sans-serif;font-weight:800;letter-spacing:-.025em}
.lk.h .w{font-family:'Archivo Black',sans-serif;letter-spacing:-.015em}
.lk.p .w{font-family:'Poppins',sans-serif;font-weight:600}
.card{background:#fff;border-radius:38px;box-shadow:0 30px 70px rgba(14,19,61,.16),0 2px 0 rgba(255,255,255,.8) inset}
.pill{background:#fff;border-radius:999px;box-shadow:0 14px 36px rgba(14,19,61,.16);font-weight:700;white-space:nowrap}
.ser{font-family:'Poppins',sans-serif;font-weight:800;letter-spacing:-.02em;white-space:nowrap;line-height:1}
.hv{font-family:'Archivo Black',sans-serif;white-space:nowrap;line-height:1}
.ps{font-family:'Poppins',sans-serif;font-weight:600;white-space:nowrap;line-height:1.1}
.o{opacity:0}
svg{overflow:visible}
#chip{position:absolute;left:0;top:176px;width:__W__px;height:70px;z-index:60}
.chipf{position:absolute;left:390px;top:0;width:300px;height:68px;border-radius:999px;background:#fff;box-shadow:0 12px 30px rgba(14,19,61,.2);display:flex;align-items:center;justify-content:center;gap:16px;font-family:'Poppins',sans-serif;font-weight:700;font-size:30px;letter-spacing:.14em;opacity:0}
.chipf i{display:block;width:20px;height:20px;border-radius:50%}
#wave svg{position:absolute;left:0;top:0}
#mir{position:absolute;left:0;top:0;width:__W__px;height:__H__px;z-index:30;pointer-events:none}
.mi{position:absolute;left:0;top:0;width:__W__px;height:__H__px;overflow:hidden;opacity:0;clip-path:circle(0% at 50% 62%);background:#222}
.mi *{position:absolute}
.mi>img{left:0;top:0;width:__W__px;height:1920px;object-fit:cover}
"""

def sil(cx, cy, s=1.0, col=INK, op=1):
    return (f'<g transform="translate({cx} {cy}) scale({s})" fill="{col}" opacity="{op}"><circle cx="0" cy="-34" r="26"/>'
            f'<path d="M-52 58 Q-52 4 0 4 Q52 4 52 58 Z"/></g>')

def lk_html():
    out = []
    for c in LOCKS:
        ws = "".join(f'<span class="w" id="{c["id"]}w{i}">{w}</span>' for i, (w, t) in enumerate(c["words"]))
        out.append(f'<div class="lk {c["cls"]}" id="{c["id"]}" style="top:{c["y"]}px;font-size:{c["size"]}px;color:{c["color"]}">{ws}</div>')
    return "\n".join(out)

def cube(x, y, s):
    return (f'<svg style="left:{x}px;top:{y}px;width:{s}px;height:{s}px" viewBox="0 0 100 100"><polygon points="50,6 92,28 50,50 8,28" fill="#9FB0FF"/>'
            f'<polygon points="8,28 50,50 50,94 8,72" fill="#5A74FF"/><polygon points="92,28 50,50 50,94 92,72" fill="{ULT}"/></svg>')

def landscape(w, h):
    return (f'<svg viewBox="0 0 900 380" style="left:0;top:0;width:{w}px;height:{h}px" preserveAspectRatio="xMidYMid slice"><defs>'
            '<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E7BFF"/><stop offset=".62" stop-color="#FFB27A"/><stop offset="1" stop-color="#FFE3B0"/></linearGradient>'
            '<linearGradient id="lk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF9A62"/><stop offset="1" stop-color="#1F5BD8"/></linearGradient></defs>'
            '<rect width="900" height="380" fill="url(#sk)"/><circle cx="650" cy="190" r="64" fill="#FFE27A"/>'
            '<polygon points="0,250 160,120 300,230 430,150 600,250 760,170 900,260 900,300 0,300" fill="#7A5BD9"/>'
            '<polygon points="0,290 120,200 260,290 420,190 580,296 740,210 900,300 900,320 0,320" fill="#2B3A95"/>'
            '<rect y="300" width="900" height="80" fill="url(#lk)"/><rect x="560" y="304" width="170" height="6" rx="3" fill="#FFE9B0" opacity=".8"/>'
            '<rect x="600" y="320" width="100" height="5" rx="2.5" fill="#FFE9B0" opacity=".6"/></svg>')

def slider(i, x, y, w, label, val):
    return (f'<div class="ps o" id="sl{i}l" style="left:{x}px;top:{y}px;font-size:24px;letter-spacing:.16em;color:#C9CCD8">{label}</div>'
            f'<div class="o" id="sl{i}t" style="left:{x}px;top:{y + 56}px;width:{w}px;height:10px;border-radius:5px;background:rgba(255,255,255,.2)"></div>'
            f'<div class="o" id="sl{i}f" style="left:{x}px;top:{y + 56}px;width:{w}px;height:10px;border-radius:5px;background:#6C86FF;transform-origin:0 50%"></div>'
            f'<div class="o" id="sl{i}h" style="left:{x - 18}px;top:{y + 38}px;width:46px;height:46px;border-radius:50%;background:#fff;box-shadow:0 6px 16px rgba(0,0,0,.5);border:4px solid #6C86FF"></div>'
            f'<div class="ps o" id="sl{i}v" style="left:{x + w - 90}px;top:{y}px;width:90px;text-align:right;font-size:26px;color:#9FB2FF">{val}</div>')

def plates_html():
    p = []
    dots = '<div class="bgw"><div class="bgc"></div><div class="dots"></div></div>'
    # ---- pH hook
    chips = ('<div class="pill o" id="hc1" style="left:30px;top:790px;padding:18px 30px;font-family:\'Archivo Black\';font-size:34px;color:%s;transform:rotate(-5deg)">TEXT BOUNCE</div>'
             '<div class="pill o" id="hc2" style="left:770px;top:800px;padding:18px 30px;font-family:\'Archivo Black\';font-size:34px;color:%s;text-shadow:5px 0 #ff3d6e,-5px 0 #19c9ff;transform:rotate(4deg)">GLITCH</div>'
             '<div class="pill o" id="hc3" style="left:50px;top:930px;padding:18px 34px;background:%s;font-family:\'Archivo Black\';font-size:34px;color:#9FE9FF;text-shadow:0 0 18px #4fd8ff;transform:rotate(-2deg)">NEON</div>') % (INK, INK, INK)
    crack = ('<svg id="hcr" style="left:0;top:700px;width:1080px;height:300px;opacity:0" viewBox="0 0 1080 300"><path id="hcr1" d="M120 40 L190 120 L150 170 L230 260" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path id="hcr2" d="M850 100 L820 170 L880 210 L850 290" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path id="hcr3" d="M110 230 L170 270 L140 300" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    # ---- pG grading (G1 swatches + LUT, G2 landscape + sliders + SOP list)
    WH = "background:radial-gradient(circle closest-side,#6a6a70 0%,rgba(106,106,112,.0) 74%),conic-gradient(from 0deg,#e8504a,#e8c04a,#58d46a,#4adbd0,#4a78e8,#d04ae8,#e8504a)"
    wheels = ""
    for i, (nm, cx) in enumerate([("SHADOWS", 160), ("MIDTONES", 480), ("HIGHLIGHTS", 800)]):
        wheels += (f'<div class="ps" style="left:{cx - 95}px;top:16px;width:190px;text-align:center;font-size:21px;letter-spacing:.2em;color:#9AA0B4">{nm}</div>'
                   f'<div style="left:{cx - 106}px;top:44px;width:212px;height:212px;border-radius:50%;border:3px solid rgba(255,255,255,.22)"></div>'
                   f'<div style="left:{cx - 95}px;top:55px;width:190px;height:190px;border-radius:50%;{WH};box-shadow:0 0 0 5px #0A0B10,inset 0 0 22px rgba(0,0,0,.5)"></div>'
                   f'<div style="left:{cx - 95}px;top:149px;width:190px;height:2px;background:rgba(255,255,255,.25)"></div><div style="left:{cx - 1}px;top:55px;width:2px;height:190px;background:rgba(255,255,255,.25)"></div>'
                   f'<div id="pk{i}" style="left:{cx - 13}px;top:137px;width:26px;height:26px;border-radius:50%;background:#fff;border:4px solid #0A0B10;box-shadow:0 4px 10px rgba(0,0,0,.5)"></div>'
                   f'<div style="left:{cx - 95}px;top:272px;width:190px;height:6px;border-radius:3px;background:rgba(255,255,255,.2)"></div>'
                   f'<div id="wk{i}" style="left:{cx - 8}px;top:263px;width:22px;height:22px;border-radius:50%;background:#fff;border:3px solid #0A0B10"></div>')
    wp = f'<div class="o" id="wp" style="left:60px;top:508px;width:960px;height:306px;border-radius:36px;background:#14161D;box-shadow:0 30px 70px rgba(14,19,61,.35)">{wheels}</div>'
    g1 = (wp + f'<div class="card o" id="lutc" style="left:600px;top:250px;width:420px;height:230px">{cube(26, 34, 150)}'
          f'<div class="ps" style="left:196px;top:62px;font-size:40px;color:{INK}">my_look</div><div class="hv" style="left:196px;top:116px;font-size:30px;color:{ULT}">.cube LUT</div></div>'
          f'<div class="pill o" id="own" style="left:60px;top:822px;padding:14px 28px;font-size:30px;color:{INK}">setting sendiri</div>'
          f'<div class="o" id="b01" style="left:640px;top:250px;width:380px;height:230px;border-radius:30px;overflow:hidden;box-shadow:0 30px 70px rgba(14,19,61,.28);border:6px solid #fff;transform:rotate(2deg)"><img src="assets/gen/B01.png" style="left:-40px;top:-140px;width:560px;height:995px"/></div>')
    g2 = (f'<div class="card o" id="lcard" style="left:90px;top:250px;width:900px;height:390px;overflow:hidden;transform-origin:0 0"><div id="lscene" style="left:0;top:0;width:900px;height:390px"><img src="assets/gen/B02.png" style="left:0;top:-880px;width:900px;height:1600px"/></div></div>'
          + '<div class="o" id="spn" style="left:70px;top:652px;width:940px;height:150px;border-radius:30px;background:#14161D"></div>' + slider(1, 120, 668, 380, "SATURATION", "−40%") + slider(2, 580, 668, 380, "GAMMA", "0.8")
          + f'<div class="card o" id="sopc" style="left:520px;top:250px;width:470px;height:520px"><div class="ps" style="left:36px;top:30px;font-size:26px;letter-spacing:.16em;color:{INK}">SOP · GAYA GRADING</div>'
          + "".join(f'<div class="o" id="sop{i}" style="left:30px;top:{104 + i * 128}px;width:410px;height:100px;border-radius:26px;background:#F3F4FA"><div class="hv" style="left:24px;top:30px;font-size:40px;color:{ULT}">{i + 1}</div>'
                    f'<div class="ps" style="left:84px;top:34px;font-size:{34}px;color:{INK}">{t}</div></div>' for i, t in enumerate(["Saturation −8", "Gamma 1.10", "LUT my_look"]))
          + f'<div class="o" id="sopst" style="left:330px;top:440px;width:150px;height:150px;border-radius:50%;background:{AMB};border:6px solid {INK};display:flex;align-items:center;justify-content:center;transform:rotate(12deg)"><div class="hv" style="position:static;font-size:46px;color:{INK}">SOP</div></div></div>')
    VARS = [('warm', 'sepia(.4) saturate(1.45) contrast(1.05)', ''), ('moody', 'contrast(1.35) brightness(.78) saturate(.9)', ''), ('cool', 'saturate(.7) contrast(1.1) brightness(.95)', 'rgba(70,120,255,.55)')]
    gv = "".join(f'<div class="o" id="vr{i}" style="left:{90 + i * 134}px;top:462px;width:120px;height:150px;border-radius:18px;overflow:hidden;border:4px solid #fff;box-shadow:0 12px 28px rgba(14,19,61,.25)"><img src="assets/gen/B02.png" style="left:0;top:-355px;width:360px;height:640px;filter:{f}"/>'
                  + (f'<div style="left:0;top:0;width:120px;height:150px;background:{ov};mix-blend-mode:multiply"></div>' if ov else '') + f'</div><div class="ps o" id="vrl{i}" style="left:{90 + i * 134}px;top:622px;width:120px;text-align:center;font-size:22px;color:{INK}">{n}</div>' for i, (n, f, ov) in enumerate(VARS))
    gv += f'<div class="ser o" id="vrt" style="left:80px;top:664px;font-size:40px;line-height:1.15;color:{INK}">satu gambar,<br>banyak gaya</div>'
    p.append(f'<div class="plate" id="pG">{dots}{g1}{g2}{gv}</div>')
    # ---- pK skills.md
    doc = (f'<div class="card o" id="doc" style="left:80px;top:250px;width:690px;height:500px"><div style="left:0;top:0;width:690px;height:96px;border-radius:38px 38px 0 0;background:{AMB}"></div>'
           f'<div class="hv" style="left:40px;top:28px;font-size:40px;color:{INK}">skills.md</div>'
           f'<div class="ps o" id="dl0" style="left:40px;top:128px;font-size:36px;color:{INK}"># Gaya color grade saya</div>'
           + "".join(f'<div class="ps o" id="dl{i + 1}" style="left:40px;top:{206 + i * 84}px;font-size:34px;color:{INK}"><span style="position:static;color:{AMB}">▍</span> {t}</div>' for i, t in enumerate(["Saturation −8", "Gamma 1.10", "LUT my_look.cube"]))
           + f'<div class="o" id="dst" style="left:480px;top:330px;width:170px;height:170px;border-radius:50%;border:8px solid {AMB};display:flex;align-items:center;justify-content:center;transform:rotate(-12deg)"><div class="hv" style="position:static;font-size:52px;color:{AMB}">SOP</div></div></div>')
    cl = (f'<div class="o" id="clb" style="left:790px;top:300px;width:220px;height:220px;border-radius:50%;background:#fff;box-shadow:0 20px 50px rgba(217,119,87,.35)"><img src="assets/logos/claude.png" style="left:40px;top:40px;width:140px;height:140px;border-radius:32px"/></div>'
          f'<div class="o" id="clr" style="left:790px;top:300px;width:220px;height:220px;border-radius:50%;border:6px solid {ORG}"></div>'
          f'<div class="ps o" id="cll" style="left:790px;top:540px;width:220px;text-align:center;font-size:32px;color:{ORG}">Claude</div>'
          + "".join(f'<div class="pill o" id="cp{i}" style="left:300px;top:500px;padding:12px 24px;font-size:26px;color:{INK};background:{AMB}">{t}</div>' for i, t in enumerate(["Saturation", "Gamma", "LUT"]))
          + f'<svg class="o" id="clk" style="left:850px;top:560px;width:100px;height:80px" viewBox="0 0 100 80"><path id="clkp" d="M10 42 L38 68 L90 10" fill="none" stroke="{GRN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    p.append(f'<div class="plate" id="pK">{dots}{doc}{cl}</div>')
    # ---- pT time
    cam = (f'<svg class="o" id="icam" style="left:70px;top:290px;width:150px;height:130px" viewBox="0 0 150 130"><rect x="6" y="30" width="138" height="90" rx="22" fill="none" stroke="{INK}" stroke-width="8"/><circle cx="75" cy="75" r="26" fill="none" stroke="{INK}" stroke-width="8"/><path d="M40 30 L52 8 H98 L110 30" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></svg>'
           f'<svg class="o" id="iclp" style="left:270px;top:290px;width:150px;height:130px" viewBox="0 0 150 130"><rect x="8" y="48" width="134" height="76" rx="12" fill="none" stroke="{INK}" stroke-width="8"/><path d="M8 48 L22 12 L142 30 L134 48" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M42 22 L56 46 M78 26 L92 50 M112 30 L124 52" stroke="{INK}" stroke-width="8"/></svg>')
    clock = (f'<div class="o" id="auto" style="left:90px;top:610px;width:320px;height:160px;border-radius:80px;background:{ULT};display:flex;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(45,75,255,.4)"><div class="hv" style="position:static;font-size:64px;color:#fff;letter-spacing:.03em">AUTO</div></div>')
    badge = (f'<div class="o" id="bdg" style="left:560px;top:250px;width:440px;height:230px;border-radius:40px;background:{AMB};box-shadow:0 26px 60px rgba(255,176,32,.45);transform:rotate(-4deg)">'
             f'<div style="left:206px;top:-26px;width:44px;height:44px;border-radius:50%;background:{RED};box-shadow:0 6px 12px rgba(0,0,0,.3)"></div>'
             f'<div class="hv" style="left:0;top:34px;width:440px;text-align:center;font-size:110px;color:{INK}">30</div><div class="ser" style="left:0;top:152px;width:440px;text-align:center;font-size:48px;color:{INK}">minit sahaja</div></div>')
    tiles = "".join(f'<div class="o" id="tl{i}" style="left:{50 + (i % 4) * 118}px;top:{980 + (i // 4) * 118}px;width:104px;height:104px;border-radius:20px;background:#C9CCD6;overflow:hidden">'
                    f'<div id="tg{i}" style="left:0;top:0;width:104px;height:104px;opacity:0;background:linear-gradient(135deg,{c1},{c2})"></div></div>'
                    for i, (c1, c2) in enumerate([("#FF9A62", "#2B3A95"), ("#FFD25A", "#7A5BD9"), ("#3E7BFF", "#FFB27A"), ("#2DBE8C", "#2B3A95")] * 3))
    p.append(f'<div class="plate" id="pT">{dots}{clock}{badge}{tiles}</div>')
    # ---- pL teach: learning curve
    gx = (f'<div class="card o" id="gcard" style="left:60px;top:260px;width:960px;height:530px"></div>'
          f'<svg style="left:60px;top:260px;width:960px;height:530px" viewBox="0 0 960 530"><path d="M70 460 H900 M70 460 V60" stroke="rgba(14,19,61,.25)" stroke-width="5" stroke-linecap="round" fill="none"/>'
          f'<path id="gcur" d="M90 430 C200 440 260 330 400 330 C560 330 640 250 840 130" stroke="{ULT}" stroke-width="12" stroke-linecap="round" fill="none"/>'
          f'<path id="garc" d="M110 250 Q440 70 850 40" fill="none" stroke="none"/>'
          f'<text id="gtxt" font-family="Poppins" font-weight="800" font-size="46" fill="{INK}"><textPath href="#garc"><tspan id="gt0" opacity="0">makin </tspan><tspan id="gt1" opacity="0">lama </tspan><tspan id="gt2" opacity="0">makin </tspan><tspan id="gt3" opacity="0" fill="{ULT}">faham</tspan></textPath></text>'
          f'<g id="gd1" opacity="0"><circle cx="150" cy="432" r="22" fill="#fff" stroke="{INK}" stroke-width="8"/></g><g id="gd2" opacity="0"><circle cx="440" cy="330" r="22" fill="#fff" stroke="{INK}" stroke-width="8"/></g>'
          f'<g id="gd3" opacity="0"><circle cx="840" cy="130" r="26" fill="{ULT}" stroke="#fff" stroke-width="8"/></g></svg>'
          f'<div class="pill o" id="gv1" style="left:100px;top:600px;padding:12px 26px;font-size:30px;color:{INK}">v1 · tak perfect</div>'
          f'<div class="pill o" id="gv2" style="left:420px;top:540px;padding:12px 26px;font-size:30px;color:{INK}">v2 · hampir</div>'
          f'<div class="pill o" id="gv3" style="left:760px;top:300px;padding:12px 26px;font-size:30px;color:#fff;background:{ULT}">v3 · faham</div>')
    b05 = (f'<div class="o" id="b05" style="left:60px;top:260px;width:960px;height:530px;border-radius:38px;overflow:hidden;border:6px solid #fff;box-shadow:0 30px 70px rgba(14,19,61,.22)"><img src="assets/gen/B05.png" style="left:0;top:-420px;width:960px;height:1706px"/>'
           f'<div class="pill" style="left:30px;top:442px;padding:14px 30px;font-size:30px;color:{INK}">hasil pertama</div></div>')
    p.append(f'<div class="plate" id="pL">{dots}{gx}{b05}</div>')
    # ---- pLad ladder: 3 eras
    tabs = "".join(f'<div class="pill" id="tab{i}" style="left:{60 + i * 330}px;top:260px;width:300px;height:68px;display:flex;align-items:center;justify-content:center;gap:12px;font-size:26px;letter-spacing:0;color:{INK}">{TABI[i]}</div>'
                   for i, n in enumerate(["PREMIERE", "CAPCUT", "CLAUDE"]))
    frames = "".join(f'<div style="left:{40 + i * 176}px;top:90px;width:156px;height:210px;border-radius:18px;background:#EEF0F7;overflow:hidden"><svg viewBox="0 0 156 210" style="left:0;top:0;width:156px;height:210px">{sil(78, 120, 1.25, "#9AA3C0")}'
                     f'<path id="mk{i}" d="M24 170 Q22 90 78 54 Q134 90 132 170" fill="none" stroke="{ULT}" stroke-width="5" stroke-dasharray="9 8" opacity="0"/></svg></div>' for i in range(5))
    dia = "".join(f'<div class="o" id="dm{i}" style="left:{44 + i * 72}px;top:350px;width:34px;height:34px;background:{ULT};transform:rotate(45deg);border-radius:6px"></div>' for i in range(12))
    e1 = ''
    e2 = ''
    bars = "".join(f'<div class="o" id="wb{i}" style="left:{60 + i * 22}px;top:{240 - 40}px;width:12px;height:80px;border-radius:6px;background:{ULT};transform-origin:50% 50%"></div>' for i in range(14))
    e3 = (f'<div class="card o" id="e3c" style="left:60px;top:350px;width:960px;height:500px"><div class="ser" style="left:40px;top:24px;font-size:64px;color:{INK}">cakap je</div>'
          f'<div class="o" id="b07" style="left:40px;top:100px;width:330px;height:290px;border-radius:26px;overflow:hidden"><img src="assets/gen/B07.png" style="left:0;top:-110px;width:330px;height:586px"/></div>'
          f'<div class="o" id="mic" style="left:56px;top:300px;width:84px;height:84px;border-radius:42px;background:{INK};border:4px solid #fff"><svg viewBox="0 0 110 110" style="left:0;top:0;width:76px;height:76px"><rect x="40" y="22" width="30" height="48" rx="15" fill="#fff"/><path d="M30 58 Q30 84 55 84 Q80 84 80 58" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg></div>'
          f'<div class="o" id="wbk" style="left:150px;top:318px;width:210px;height:52px;border-radius:26px;background:rgba(14,19,61,.72)"></div>'
          + "".join(f'<div class="o" id="wb{i}" style="left:{166 + i * 14}px;top:332px;width:7px;height:24px;border-radius:4px;background:#fff;transform-origin:50% 50%"></div>' for i in range(14)) +
          f'<svg class="o" id="arr" style="left:392px;top:215px;width:90px;height:60px" viewBox="0 0 90 60"><path d="M4 30 H76 M54 8 L80 30 L54 52" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
          f'<div class="o" id="vid" style="left:520px;top:100px;width:380px;height:290px;border-radius:28px;background:linear-gradient(135deg,{ULT},#1B2FC4);box-shadow:0 26px 56px rgba(45,75,255,.35)"><svg viewBox="0 0 380 290" style="left:0;top:0;width:380px;height:290px"><circle cx="190" cy="145" r="54" fill="#fff"/><path d="M174 117 L220 145 L174 173 Z" fill="{ULT}"/></svg></div>'
          f'<div class="ps o" id="e3t" style="left:44px;top:424px;font-size:34px;color:{INK}">voice → video, ikut arahan kita</div>'
          f'<img class="o" id="e3s" src="assets/logos/claude.png" style="left:820px;top:16px;width:96px;height:96px;border-radius:22px"/></div>')
    defs = '<svg style="left:0;top:0;width:0;height:0"><defs><pattern id="chk" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="#fff"/><rect width="14" height="14" fill="#D9DCE8"/><rect x="14" y="14" width="14" height="14" fill="#D9DCE8"/></pattern></defs></svg>'
    p.append(f'<div class="plate" id="pLad">{dots}{tabs}{e1}{e3}</div>')
    # ---- pV brand (placeholder logo)
    vg = (f'<div class="o" id="vcard" style="left:140px;top:250px;width:800px;height:270px;border-radius:40px;background:{INK};box-shadow:0 30px 70px rgba(14,19,61,.35)"><img src="assets/img/logo.png" style="left:130px;top:-8px;width:540px"/></div>')
    p.append(f'<div class="plate" id="pV">{dots}{vg}</div>')
    # ---- pB list
    rows = [("cari sound effect satu-satu", 82.0), ("gabung footage satu-satu", 85.0), ("cari B-roll", 88.0), ("animate keyframe manual", 89.0)]
    rh = ""
    for i, (t, _) in enumerate(rows):
        y = 262 + i * 146
        rh += (f'<div class="card o" id="rw{i}" style="left:70px;top:{y}px;width:940px;height:118px;border-radius:30px"><div class="ps" id="rwt{i}" style="left:40px;top:36px;font-size:40px;color:{INK}">{t}</div>'
               f'<div id="rws{i}" style="left:34px;top:58px;width:0;height:7px;border-radius:4px;background:{INK}"></div>'
               f'<div class="o" id="rwk{i}" style="left:640px;top:14px;width:270px;height:90px;border-radius:18px;background:{ULT};border:5px solid {INK};display:flex;align-items:center;justify-content:center;transform:rotate(-5deg)"><div class="hv" style="position:static;font-size:38px;color:#fff;letter-spacing:.03em">AI BOLEH</div></div></div>')
    p.append(f'<div class="plate" id="pB">{dots}{rh}</div>')
    # ---- pF final
    p.append(f'<div class="plate" id="pF">{dots}</div>')
    return "\n".join(p)

JS = r"""
const D = __DATA__;
const tl = gsap.timeline({ paused: true });
const EASE = 'power3.out';
const IN = (sel, t, d = .4, dy = 18, blur = 10) => tl.fromTo(sel, { opacity: 0, y: dy, filter: `blur(${blur}px)` }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: d, ease: EASE }, t);
const OUT = (sel, t, d = .28) => tl.to(sel, { opacity: 0, filter: 'blur(8px)', duration: d, ease: 'power2.in' }, t);
const POP = (sel, t, d = .5) => tl.fromTo(sel, { opacity: 0, scale: .55, y: 24 }, { opacity: 1, scale: 1, y: 0, duration: d, ease: 'back.out(1.8)' }, t);
const SIN = (sel, t, d = .6, dx = 90, blur = 12) => tl.fromTo(sel, { opacity: 0, x: dx, filter: `blur(${blur}px)` }, { opacity: 1, x: 0, filter: 'blur(0px)', duration: d, ease: 'power4.out' }, t);
const SOUT = (sel, t, d = .45, dx = -90) => tl.to(sel, { opacity: 0, x: dx, filter: 'blur(10px)', duration: d, ease: 'power3.in' }, t);
const FADE = (sel, t, d = .3) => tl.to(sel, { opacity: 0, duration: d }, t);
const draw = (sel, t, d = .7) => {
  const el = typeof sel === 'string' ? document.querySelector(sel) : sel; const L = el.getTotalLength ? el.getTotalLength() : 1000;
  gsap.set(el, { strokeDasharray: L, strokeDashoffset: L, opacity: 0 });
  tl.set(el, { opacity: 1 }, t);
  tl.to(el, { strokeDashoffset: 0, duration: d, ease: 'power2.inOut' }, t);
};
const IRIS_IN = (id, t, cx = '50%', cy = '62%', d = .75) => { tl.set('#' + id, { opacity: 1 }, t - .01); tl.fromTo('#' + id, { clipPath: `circle(0% at ${cx} ${cy})` }, { clipPath: `circle(100% at ${cx} ${cy})`, duration: d, ease: 'power3.inOut' }, t); };
const IRIS_OUT = (id, t, cx = '50%', cy = '40%', d = .6) => { tl.to('#' + id, { clipPath: `circle(0% at ${cx} ${cy})`, duration: d, ease: 'power3.inOut' }, t); tl.set('#' + id, { opacity: 0 }, t + d + .02); };
const KB = (sel, t, d, s0 = 1.0, s1 = 1.09) => tl.fromTo(sel, { scale: s0 }, { scale: s1, duration: d, ease: 'none' }, t);
gsap.set('.plate', { opacity: 0 });

// ---- camera: person + base share one transform --------------------------------------------------
D.cam.forEach((k, i) => {
  if (i === 0) { gsap.set(['#cam', '#camP'], { scale: k[1], x: k[2], y: k[3] }); return; }
  const p = D.cam[i - 1];
  tl.to(['#cam', '#camP'], { scale: k[1], x: k[2], y: k[3], duration: Math.max(.001, k[0] - p[0]), ease: 'none' }, p[0]);
});

// ---- plate dots drift --------------------------------------------------------------------------
[['pG', 13.3, 25.9], ['pK', 25.7, 32.8], ['pT', 31.9, 41.5], ['pL', 41.3, 46.9], ['pLad', 53.5, 72.5], ['pV', 72.2, 81.7], ['pB', 80.9, 92.3], ['pF', 92.0, 97.4]].forEach(([id, a, b]) =>
  tl.fromTo(`#${id} .dots`, { x: -26, y: -20 }, { x: 26, y: 32, duration: b - a, ease: 'none' }, a));

// ---- wave wipes (ultramarine band with white edges) -------------------------------------------
gsap.set('#wave', { opacity: 1 }); gsap.set('#wband', { y: 1960 });
const WAVE = tc => tl.fromTo('#wband', { y: 1960 }, { y: -2700, duration: 1.4, ease: 'power2.inOut' }, tc - .7);
const PLATE_ON = (id, t) => tl.set('#' + id, { opacity: 1, x: 0 }, t);
const PLATE_OFF = (id, t) => tl.set('#' + id, { opacity: 0 }, t);
const SLIDE_IN = (id, t, d = .8) => { tl.set('#' + id, { opacity: 1, x: 1080 }, t - .01); tl.to('#' + id, { x: 0, duration: d, ease: 'power3.inOut' }, t); };
const SLIDE_OUT = (id, t, d = .8) => { tl.to('#' + id, { x: -1080, duration: d, ease: 'power3.inOut' }, t); tl.set('#' + id, { opacity: 0, x: 0 }, t + d + .02); };

// ---- lockups ----------------------------------------------------------------------------------
D.locks.forEach(c => {
  c.words.forEach(([w, t], i) => IN(`#${c.id}w${i}`, t, c.cls === 's' || c.cls === 'h' ? .5 : .3, 16, 12));
  const dI = c.cls === 's' || c.cls === 'h' ? .5 : .3, tI = c.words[c.words.length - 1][1] + dI + .08;
  OUT(c.words.map((_, i) => `#${c.id}w${i}`), Math.min(Math.max(c.t1, tI), D.dur - .05), .25);
});

// ===================== HOOK (0 - 10.9): raw footage, calm; previews of past videos while he says "macam-macam" =====================
[['#pv1', 3.4], ['#pv2', 3.95], ['#pv3', 4.5]].forEach(([sel, t]) => tl.fromTo(sel, { opacity: 0, y: 28 }, { opacity: 1, y: 0, duration: .8, ease: 'power2.out' }, t));
tl.to(['#pv1', '#pv2', '#pv3'], { opacity: 0, duration: .7, ease: 'power1.inOut' }, 5.1);

// ===================== ENHANCE (6.5 - 10.9) =====================
draw('#estrp', 8.18, .35); tl.set('#estrp', { opacity: 1 }, 8.18);
tl.to('#estrp', { opacity: 0, duration: .3 }, 8.9);

// ===================== RAW A: role chips (10.4 - 13.8) =====================
const RC = [['#rc0', 10.9], ['#rc1', 12.3], ['#rc2', 13.1]];
RC.forEach(([s, t]) => { POP(s, t); FADE(s, 13.55, .3); });
SLIDE_IN('pG', 13.4, .8);

// ===================== GRADING G1 (14 - 19.8) =====================
IN('#gl1w0', 14.7, .5, 16, 12); IN('#gl1w1', 15.02, .5, 16, 12);
tl.fromTo('#wp', { opacity: 0, y: 50, filter: 'blur(10px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: .6, ease: EASE }, 15.0);
tl.to('#pk0', { x: -12, y: 50, duration: 1.0, ease: 'power2.inOut' }, 15.7); tl.to('#wk0', { x: -52, duration: 1.0, ease: 'power2.inOut' }, 15.7);
tl.to('#pk2', { x: 48, y: -36, duration: 1.0, ease: 'power2.inOut' }, 16.2); tl.to('#wk2', { x: 40, duration: 1.0, ease: 'power2.inOut' }, 16.2);
tl.to('#pk1', { x: 10, y: 8, duration: 1.0, ease: 'power2.inOut' }, 17.2); tl.to('#wk1', { x: -20, duration: 1.0, ease: 'power2.inOut' }, 17.2);
POP('#lutc', 16.6); SOUT('#lutc', 18.15, .4, -60); POP('#b01', 18.35, .6); POP('#own', 18.5);
['#wp', '#own', '#b01', '#gl1w0', '#gl1w1'].forEach(s => SOUT(s, 19.55, .45));
// G2 landscape + sliders
tl.fromTo('#lcard', { opacity: 0, x: 120, filter: 'blur(12px)' }, { opacity: 1, x: 0, filter: 'blur(0px)', duration: .7, ease: 'power4.out' }, 19.7);
gsap.set('#lscene', { filter: 'saturate(.35) contrast(.8) brightness(1.06)' });
IN('#spn', 19.95, .4, 14, 6);
['sl1', 'sl2'].forEach((s, i) => ['l', 't', 'f', 'h', 'v'].forEach(k => IN(`#${s}${k}`, 20.0 + i * .1, .4, 14, 6)));
gsap.set(['#sl1f', '#sl2f'], { scaleX: .15 }); gsap.set(['#sl1h'], { x: 0 }); gsap.set(['#sl2h'], { x: 0 });
tl.to('#sl1f', { scaleX: .7, duration: 1.0, ease: 'power2.inOut' }, 20.32); tl.to('#sl1h', { x: 380 * .55, duration: 1.0, ease: 'power2.inOut' }, 20.32);
tl.to('#lscene', { filter: 'saturate(1.2) contrast(.82) brightness(1.06)', duration: 1.0, ease: 'power2.inOut' }, 20.32);
tl.to('#sl2f', { scaleX: .6, duration: 1.0, ease: 'power2.inOut' }, 21.7); tl.to('#sl2h', { x: 380 * .45, duration: 1.0, ease: 'power2.inOut' }, 21.7);
tl.to('#lscene', { filter: 'saturate(1.25) contrast(1.14) brightness(1.0)', duration: 1.0, ease: 'power2.inOut' }, 21.7);
// SOP list
['spn', 'sl1l', 'sl1t', 'sl1f', 'sl1h', 'sl1v', 'sl2l', 'sl2t', 'sl2f', 'sl2h', 'sl2v'].forEach(s => SOUT('#' + s, 22.85, .4, -80));
tl.to('#lcard', { scale: .46, x: -20, y: -6, duration: .7, ease: 'power3.inOut' }, 22.9);
tl.fromTo('#sopc', { opacity: 0, x: 140, filter: 'blur(12px)' }, { opacity: 1, x: 0, filter: 'blur(0px)', duration: .7, ease: 'power4.out' }, 23.0);
[['#sop0', 23.14], ['#sop1', 23.74], ['#sop2', 24.34]].forEach(([s, t]) => SIN(s, t, .5, 60, 8));
POP('#sopst', 24.94, .55);
[['vr0', 23.5], ['vr1', 23.85], ['vr2', 24.2]].forEach(([s, t], i) => { POP('#' + s, t, .45); IN('#vrl' + i, t + .1, .35, 8, 4); });
IN('#vrt', 24.6, .5, 10, 4);
tl.to('#sopst', { rotation: 6, duration: .3, yoyo: true, repeat: 1 }, 25.5);

// ===================== SKILLS.md (25.8 - 32) =====================
SLIDE_IN('pK', 25.5, .8); PLATE_OFF('pG', 26.34);
tl.fromTo('#doc', { opacity: 0, y: 60, filter: 'blur(12px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: .6, ease: EASE }, 26.35);
[['#dl0', 26.5], ['#dl1', 27.0], ['#dl2', 27.5], ['#dl3', 27.9]].forEach(([s, t]) => IN(s, t, .35, 10, 4));
POP('#dst', 28.3, .6);
tl.fromTo('#clb', { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, duration: .6, ease: 'back.out(2)' }, 29.38);
tl.fromTo('#clr', { opacity: .9, scale: .6 }, { opacity: 0, scale: 1.7, duration: .9, ease: 'power2.out' }, 29.38);
IN('#cll', 29.6, .4, 10, 4);
[['#cp0', 30.56], ['#cp1', 31.06], ['#cp2', 31.34]].forEach(([s, t], i) => {
  tl.set(s, { opacity: 1 }, t);
  tl.fromTo(s, { x: 0, y: 40 + i * 90, scale: .8 }, { x: 560, y: -150 + i * 20, scale: .55, duration: .6, ease: 'power2.inOut' }, t);
  tl.to(s, { opacity: 0, duration: .15 }, t + .55);
});
IN('#clk', 31.62, .35, 8, 2); draw('#clkp', 31.62, .4);

// ===================== TIME (32 - 41.4) =====================
// mirror B03 -> B04 covers 32.35-37.1 (plate swap hidden underneath)
PLATE_ON('pT', 33.1); PLATE_OFF('pK', 33.1);
IRIS_IN('mi3', 32.35); KB('#mi3 img', 32.35, 2.9);
tl.set('#mi4', { opacity: 1 }, 34.49); tl.fromTo('#mi4', { clipPath: 'inset(0% 0% 0% 100%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: .6, ease: 'power3.inOut' }, 34.5);
KB('#mi4 img', 34.5, 2.6, 1.0, 1.08);
tl.fromTo('#mclk', { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .5, ease: 'back.out(1.6)' }, 34.9);
tl.to('#mhand', { rotation: 360 * 2, svgOrigin: '190 190', duration: 2.0, ease: 'power1.inOut' }, 34.95);
IN('#mtx', 35.05, .5, 14, 8);
IRIS_OUT('mi4', 36.5, '50%', '40%', .6); tl.set('#mi3', { opacity: 0 }, 37.2);
tl.fromTo('#auto', { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .55, ease: 'back.out(2)' }, 37.14);
tl.fromTo('#bdg', { opacity: 0, scale: .4, rotation: -20 }, { opacity: 1, scale: 1, rotation: -4, duration: .7, ease: 'back.out(1.8)' }, 38.3);
tl.to('#auto', { y: 360, scale: .6, duration: .5, ease: 'power3.inOut' }, 38.9);
for (let i = 0; i < 12; i++) {
  tl.fromTo('#tl' + i, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: 'back.out(1.8)' }, 39.2 + i * .06);
  tl.fromTo('#tg' + i, { opacity: 0 }, { opacity: 1, duration: .25 }, 39.66 + i * .11);
}

// ===================== TEACH (41.4 - 46.9) =====================
SLIDE_IN('pL', 41.1, .8); PLATE_OFF('pT', 41.94);
tl.fromTo('#b05', { opacity: 0, y: 40, filter: 'blur(10px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: .6, ease: EASE }, 41.6);
tl.to('#b05', { opacity: 0, x: -120, filter: 'blur(10px)', duration: .4, ease: 'power2.in' }, 42.95);
tl.fromTo('#gcard', { opacity: 0, y: 40, filter: 'blur(10px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: .6, ease: EASE }, 43.0);
tl.fromTo('#gcur', { strokeDasharray: 1100, strokeDashoffset: 1100 }, { strokeDashoffset: 0, duration: 2.7, ease: 'power1.inOut' }, 43.1);
tl.set(['#gd1'], { opacity: 1 }, 43.2); POP('#gv1', 43.3);
tl.set('#gd2', { opacity: 1 }, 44.1); POP('#gv2', 44.15);
tl.set('#gd3', { opacity: 1 }, 45.5); POP('#gv3', 45.55);
[['#gt0', 44.72], ['#gt1', 45.06], ['#gt2', 45.18], ['#gt3', 45.5]].forEach(([s, t]) => tl.fromTo(s, { opacity: 0 }, { opacity: 1, duration: .25 }, t));
SLIDE_OUT('pL', 46.0, .8);

// ===================== RAW B (46.8 - 53.5): strike / SOP / loop =====================
tl.to('#rbstrike', { width: 275, duration: .35, ease: 'power3.out' }, 47.2);
tl.to('#rbstrike', { opacity: 0, duration: .2 }, 48.85);
POP('#rbloop', 51.5, .5); tl.to('#rbloop', { rotation: 360, duration: 1.8, ease: 'power1.inOut' }, 51.7);
FADE('#rbloop', 53.1, .3);
SLIDE_IN('pLad', 53.5, .8);

// ===================== LADDER (54 - 72.3) =====================
const tab = (i, t) => [0, 1, 2].forEach(j => tl.to('#tab' + j, { backgroundColor: j === i ? '__ULT__' : '#ffffff', color: j === i ? '#ffffff' : '__INK__', duration: .3 }, t));
tab(0, 54.2);
const PT = D.pts, NP = PT.length;
IRIS_IN('mi5', 53.85, '50%', '45%', .7);
gsap.set('#m5cur', { x: 840, y: 1180 });
IN('#m5t', 54.3, .5, 14, 8);
tl.set('#m5cur', { opacity: 1 }, 54.5);
const dt5 = 2.2 / NP;
PT.forEach(([x, y], i) => {
  const t = 54.8 + i * dt5;
  tl.to('#m5cur', { x: x - 6, y: y - 4, duration: dt5 * .9, ease: 'none' }, t - dt5 * .9);
  tl.set('#ma' + i, { opacity: 1 }, t);
  if (i > 0) tl.set('#ml' + i, { opacity: 1 }, t);
});
tl.set('#ml' + NP, { opacity: 1 }, 54.8 + NP * dt5 + .05);
tl.fromTo('#m5fill', { opacity: 0 }, { opacity: 1, duration: .4 }, 57.1);
tl.to('#m5cur', { opacity: 0, duration: .2 }, 57.2);
tl.fromTo('#m5p', { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .5, ease: EASE }, 56.2);
const K5 = document.querySelector('#m5n'), c5 = { v: 0 };
tl.to(c5, { v: 240, duration: 2.0, ease: 'power2.in', onUpdate: () => { K5.textContent = 'KEYFRAME #' + Math.round(c5.v); } }, 57.0);
for (let i = 0; i < 20; i++) tl.fromTo('#m5d' + i, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .2, ease: 'back.out(2)' }, 57.0 + i * .1);
tl.fromTo('#m5ph', { x: 0 }, { x: 900, duration: 2.0, ease: 'power2.in' }, 57.0);
for (let k = 0; k < 8; k++) tl.to('#m5g', { x: (k % 2 ? -7 : 7), y: (k % 3 - 1) * 5, duration: .12, ease: 'none' }, 57.15 + k * .25);
// era 2: full-screen mirror B06 -> real cut-out
tab(1, 59.3);
IRIS_IN('mi6', 59.35, '50%', '55%'); tl.set('#mi5', { opacity: 0 }, 60.2);
IN('#m6t', 59.9, .5, 14, 8);
POP('#m6b', 61.2, .5); SIN('#m6cur', 61.75, .7, 300, 4);
tl.to('#m6cur', { x: -120, y: -60, duration: .75, ease: 'power2.inOut' }, 61.75);
tl.to('#m6b', { scale: .92, duration: .1, yoyo: true, repeat: 1 }, 62.65);
tl.fromTo('#m6r', { opacity: .9, scale: .4 }, { opacity: 0, scale: 2.4, duration: .7, ease: 'power2.out' }, 62.7);
tl.to('#m6cur', { opacity: 0, duration: .2 }, 63.0); tl.to('#m6b', { opacity: 0, duration: .3 }, 63.1);
tl.set('#m6s', { opacity: 1 }, 62.95);
tl.fromTo('#m6s', { y: 0 }, { y: 1910, duration: .8, ease: 'power2.inOut' }, 62.95); tl.set('#m6s', { opacity: 0 }, 63.78);
tl.fromTo('#m6o', { clipPath: 'inset(0% 0% 0% 0%)' }, { clipPath: 'inset(100% 0% 0% 0%)', duration: .8, ease: 'power2.inOut' }, 62.95);
tl.to('#m6l', { opacity: 1, duration: .3 }, 63.8);
POP('#m6d', 63.95, .45);
IRIS_OUT('mi6', 64.15, '50%', '55%', .6);
// era 3
tab(2, 64.38);
tl.fromTo('#e3c', { opacity: 0, x: 1000 }, { opacity: 1, x: 0, duration: .8, ease: 'power3.out' }, 64.5);
POP('#e3s', 65.14, .5);
POP('#b07', 65.3, .6);
POP('#mic', 68.4, .5); tl.set('#wbk', { opacity: 1 }, 68.6);
for (let i = 0; i < 14; i++) {
  tl.set('#wb' + i, { opacity: 1 }, 68.68);
  tl.fromTo('#wb' + i, { scaleY: .25 }, { scaleY: 1.6 + (i % 5) * .35, duration: .22 + (i % 4) * .05, repeat: 7, yoyo: true, ease: 'sine.inOut' }, 68.68 + i * .03);
  tl.to(['#wb' + i], { opacity: 0, duration: .2 }, 70.3);
  if (i === 0) tl.to('#wbk', { opacity: 0, duration: .2 }, 70.3);
}
tl.fromTo('#arr', { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: .4, ease: EASE }, 70.3);
tl.fromTo('#vid', { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .6, ease: 'back.out(1.6)' }, 70.4);
IN('#e3t', 70.84, .5, 10, 4);

// ===================== PRODUCT (72.35 - 81): remake of the student's own product page + tool (door analogy) + devices =====================
SLIDE_IN('pV', 72.05, .8); PLATE_OFF('pLad', 72.88);
tl.fromTo('#vcard', { opacity: 0, y: 60, filter: 'blur(12px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: .6, ease: EASE }, 72.7);
IRIS_IN('mi7', 73.35, '50%', '35%', .65);
tl.fromTo('#hc1', { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .5, ease: EASE }, 73.9);
tl.fromTo('#hc2', { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .5, ease: EASE }, 74.05);
tl.set('#hcur', { opacity: 1, x: 900, y: 1560 }, 74.15);
tl.to('#hcur', { x: 554, y: 1172, duration: .5, ease: 'power2.out' }, 74.15);
tl.to('#hb1', { scale: .96, duration: .08, yoyo: true, repeat: 1 }, 74.7);
tl.fromTo('#hrp', { opacity: .95, scale: .4 }, { opacity: 0, scale: 2.2, duration: .6, ease: 'power2.out' }, 74.72);
tl.to('#hcur', { opacity: 0, duration: .15 }, 74.95);
tl.to('#hA', { x: -1080, duration: .45, ease: 'power3.in' }, 74.85);
tl.fromTo('#hB', { opacity: 1, x: 1080 }, { opacity: 1, x: 0, duration: .5, ease: 'power3.out' }, 74.95);
for (let i = 0; i < 17; i++) tl.fromTo('#ht' + i, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .28, ease: 'back.out(1.6)' }, 75.25 + i * .065);
gsap.set('#hpf', { scaleX: .03 });
tl.to('#hpf', { scaleX: 1, duration: 1.3, ease: 'power2.inOut' }, 75.25); tl.to('#hpk', { x: 930, duration: 1.3, ease: 'power2.inOut' }, 75.25);
tl.to('#hgi', { y: -300, duration: 1.0, ease: 'power1.inOut' }, 75.6);
tl.to('#hB', { x: -1080, duration: .4, ease: 'power3.in' }, 76.5);
tl.set('#hV', { opacity: 1 }, 76.45); tl.set('#hC', { opacity: 1 }, 76.45);
tl.fromTo('#vdoor', { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: 'back.out(1.4)' }, 76.5);
tl.to('#vwh', { rotation: 200, svgOrigin: '300 300', duration: .9, ease: 'power2.inOut' }, 76.85);
tl.to('#vdoor', { rotationY: -92, transformPerspective: 1800, transformOrigin: '0% 50%', duration: .6, ease: 'power3.inOut' }, 77.35);
tl.to('#hV', { opacity: 0, duration: .35 }, 77.55);
[['#vc1', 77.6], ['#vc2', 77.72], ['#vsh', 77.85], ['#vp0', 77.95], ['#vp1', 78.1]].forEach(([sel, t]) => tl.fromTo(sel, { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: .45, ease: EASE }, t));
IRIS_IN('mi8', 78.4, '50%', '58%', .55); KB('#mi8 img', 78.4, 2.6, 1.0, 1.07);
[['0', 78.6, 'mr0'], ['1', 79.0, ''], ['2', 79.42, 'mr2'], ['3', 79.78, 'mr3']].forEach(([i, t, r]) => {
  POP('#mp' + i, t - .1, .45); POP('#mk' + i, t + .4, .35);
  if (r) tl.fromTo('#' + r, { opacity: .95, scale: .4 }, { opacity: 0, scale: 1.5, duration: .8, ease: 'power2.out' }, t);
});
IRIS_OUT('mi8', 80.7, '50%', '40%', .55); tl.set('#mi7', { opacity: 0 }, 79.05);

// ===================== LIST (81.2 - 92.2) =====================
PLATE_ON('pB', 80.9); PLATE_OFF('pV', 80.9);
[[0, 81.2, 83.56], [1, 84.76, 86.92], [2, 87.96, 91.32], [3, 89.02, 91.32]].forEach(([i, a, b]) => {
  tl.fromTo('#rw' + i, { opacity: 0, x: 80, filter: 'blur(10px)' }, { opacity: 1, x: 0, filter: 'blur(0px)', duration: .5, ease: 'power4.out' }, a);
  const W2 = [560, 520, 260, 500][i];
  tl.to('#rws' + i, { width: W2, duration: .35, ease: 'power3.out' }, b - .1);
  tl.fromTo('#rwk' + i, { opacity: 0, scale: 1.8, rotation: -20 }, { opacity: 1, scale: 1, rotation: -5, duration: .35, ease: 'back.out(2.2)' }, b + (i === 3 ? .12 : 0));
  tl.to('#rwt' + i, { opacity: .45, duration: .3 }, b);
});

// ===================== FINAL (92.2 - 97.4) =====================
SLIDE_IN('pF', 91.9, .8); PLATE_OFF('pB', 92.72);
tl.fromTo('#rawc', { opacity: 0, x: -140, filter: 'blur(12px)' }, { opacity: 1, x: 0, filter: 'blur(0px)', duration: .7, ease: 'power4.out' }, 92.5);

window.__timelines['main'] = tl;
tl.seek(0);
"""

B06_PTS = json.load(open("build/b06_pts.json"))

def bx(id_, l, t, w, h, style="", inner="", cls=""):
    idp = f' id="{id_}"' if id_ else ""
    c = f' class="{cls}"' if cls else ""
    return f'<div{idp}{c} style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;{style}">{inner}</div>'

def tx(l, t, w, size, color, txt, weight=700, extra="", id_=""):
    idp = f' id="{id_}"' if id_ else ""
    return f'<div{idp} style="left:{l}px;top:{t}px;width:{w}px;font-family:Poppins;font-weight:{weight};font-size:{size}px;color:{color};line-height:1.15;{extra}">{txt}</div>'

def mir5_html():
    n = len(B06_PTS)
    tabs = "".join(f'<div class="pill" style="left:{60 + i * 330}px;top:260px;width:300px;height:68px;display:flex;align-items:center;justify-content:center;gap:12px;font-size:26px;letter-spacing:0;color:{"#fff" if i == 0 else INK};background:{ULT if i == 0 else "#fff"}">{TABI[i]}</div>' for i, nm in enumerate(["PREMIERE", "CAPCUT", "CLAUDE"]))
    poly = " ".join(f"{x},{y}" for x, y in B06_PTS)
    segs = "".join(f'<line class="o" id="ml{i}" x1="{B06_PTS[i - 1][0]}" y1="{B06_PTS[i - 1][1]}" x2="{B06_PTS[i][0]}" y2="{B06_PTS[i][1]}" stroke="#4D7BFF" stroke-width="6" stroke-linecap="round"/>' for i in range(1, n))
    segs += f'<line class="o" id="ml{n}" x1="{B06_PTS[-1][0]}" y1="{B06_PTS[-1][1]}" x2="{B06_PTS[0][0]}" y2="{B06_PTS[0][1]}" stroke="#4D7BFF" stroke-width="6" stroke-linecap="round"/>'
    anchors = "".join(f'<rect class="o" id="ma{i}" x="{x - 11}" y="{y - 11}" width="22" height="22" fill="#fff" stroke="#4D7BFF" stroke-width="5"/>' for i, (x, y) in enumerate(B06_PTS))
    svg = (f'<svg id="m5svg" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920"><g id="m5g"><polygon class="o" id="m5fill" points="{poly}" fill="rgba(77,123,255,.22)"/>{segs}{anchors}</g></svg>')
    cur = f'<svg class="o" id="m5cur" style="left:0;top:0;width:70px;height:90px" viewBox="0 0 70 90"><path d="M6 4 L6 66 L22 52 L34 80 L46 74 L34 48 L56 46 Z" fill="{INK}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></svg>'
    dias = "".join(f'<div class="o" id="m5d{i}" style="left:{92 + i * 44}px;top:1592px;width:24px;height:24px;background:{AMB};transform:rotate(45deg);border-radius:5px"></div>' for i in range(20))
    panel = (bx("m5p", 40, 1380, 1000, 290, "border-radius:34px;background:#14161D;box-shadow:0 30px 70px rgba(0,0,0,.4)",
                tx(40, 30, 500, 24, "#9AA0B4", "MASK PATH · PREMIERE", 700, "letter-spacing:.16em") +
                tx(480, 18, 480, 44, "#fff", "KEYFRAME #0", 400, "text-align:right;font-family:'Archivo Black'", "m5n") +
                bx(None, 40, 100, 920, 72, "border-radius:14px;overflow:hidden;background:#2A3150 url(assets/gen/B06.png) 0 -34px/118px auto repeat-x") +
                bx("m5ph", 40, 86, 6, 190, f"background:{AMB};border-radius:3px;box-shadow:0 0 14px {AMB}")) + dias)
    return ('<div class="mi" id="mi5"><img src="assets/gen/B06.png"/>' + svg + tabs +
            f'<div class="pill o" id="m5t" style="left:60px;top:352px;padding:14px 34px"><span class="ser" style="position:static;font-size:60px;color:{INK}">keyframe masking</span></div>'
            + panel + cur + '</div>')

LIME = "#7CFF3D"
def hub_html():
    h = ['<div class="mi" id="mi7" style="background:#0A0D12">',
         '<div id="hpanel" style="left:108px;top:152px;width:864px;height:1536px;overflow:hidden;border-radius:44px;background:#0A0D12;box-shadow:0 0 0 2px #1B2430">'
         '<div id="hin" style="left:0;top:0;width:1080px;height:1920px;transform:scale(.8);transform-origin:0 0">']
    h.append(f'<img id="hlogo" src="assets/img/logo.png" style="left:330px;top:70px;width:420px;height:auto"/>')
    nav = ""
    for i, (nm, w) in enumerate([("Dashboard", 250), ("Modul", 200), ("Sumber", 220), ("Affiliate", 230)]):
        x = 72 + sum([250, 200, 220, 230][:i]) + i * 12
        act = i == 0
        nav += bx(f"hn{i}", x, 330, w, 76, f"border-radius:22px;background:{'#1A2B16' if act else '#141B24'};border:2px solid {LIME if act else '#26303C'};display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:600;font-size:30px;color:#fff", nm)
    h.append(nav)
    # ---- A: dashboard
    A = (tx(52, 470, 900, 24, "#A9C6A0", "RUANG PELAJAR NAMA BRAND", 700, "letter-spacing:.18em") +
         tx(52, 520, 980, 78, "#fff", "Jom, hasilkan video<br>seterusnya.", 800, "letter-spacing:-.02em;line-height:1.08") +
         tx(52, 700, 900, 30, "#AEB6C4", "Belajar, cuba dan dapatkan bantuan. Pilih ruang yang diperlukan.", 400) +
         bx("hc1", 52, 810, 976, 400, "border-radius:38px;background:#E3EFD9",
            bx(None, 36, 34, 74, 74, "border-radius:20px;background:#CFE0C3", '<svg viewBox="0 0 74 74" style="left:0;top:0;width:74px;height:74px"><rect x="20" y="22" width="34" height="30" rx="6" fill="none" stroke="#1F2A1C" stroke-width="4"/><path d="M33 31 L45 37 L33 43 Z" fill="#1F2A1C"/></svg>') +
            tx(560, 56, 380, 24, "#3D4A38", "MULA DI SINI", 700, "letter-spacing:.12em;text-align:right") +
            tx(36, 140, 900, 60, "#1F2A1C", "Belajar ikut langkah.", 800, "letter-spacing:-.02em") +
            tx(36, 222, 880, 30, "#4B5A45", "Mulakan dengan modul asas, kemudian terokai modul bonus.", 400) +
            bx("hb1", 36, 304, 904, 76, "border-radius:20px;background:#1F2D1D;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:800;font-size:30px;color:#fff", "Lihat modul pembelajaran")) +
         bx("hc2", 52, 1240, 976, 400, "border-radius:38px;background:#141B24;border:2px solid #26303C",
            bx(None, 36, 34, 74, 74, "border-radius:20px;background:#1F2A36", '<svg viewBox="0 0 74 74" style="left:0;top:0;width:74px;height:74px"><rect x="18" y="22" width="38" height="30" rx="7" fill="none" stroke="#fff" stroke-width="4"/><path d="M26 33 L33 38 L26 43 M38 44 H48" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>') +
            tx(560, 56, 380, 24, "#AEB6C4", "TERUS PRAKTIK", 700, "letter-spacing:.12em;text-align:right") +
            tx(36, 140, 900, 60, "#fff", "Nama Tool.", 800, "letter-spacing:-.02em") +
            tx(36, 222, 880, 30, "#AEB6C4", "Pilih templat dan susun arahan untuk video yang nak dibuat.", 400) +
            bx(None, 36, 304, 904, 76, "border-radius:20px;background:#1F2A36;border:2px solid #2F3B49;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:800;font-size:30px;color:#fff", "Buka Nama Tool")) +
         bx("hrp", 450, 1128, 100, 100, f"border-radius:50%;border:6px solid {LIME}", "", "o"))
    h.append(f'<div id="hA" style="left:0;top:0;width:1080px;height:1920px">{A}</div>')
    # ---- B: modul list with many real thumbnails
    thumbs = "".join(f'<img class="o" id="ht{i}" src="assets/thumbs/r{i + 1:02d}.jpg" style="left:{52 + (i % 3) * 330}px;top:{(i // 3) * 196}px;width:316px;height:178px;border-radius:16px;border:2px solid #26303C;object-fit:cover"/>' for i in range(17))
    B = (tx(52, 470, 900, 24, "#A9C6A0", "KOLEKSI PEMBELAJARAN", 700, "letter-spacing:.18em") +
         tx(52, 512, 700, 92, "#fff", "Modul Nama Brand", 800, "letter-spacing:-.02em") +
         tx(700, 548, 330, 30, LIME, "17 video", 700, "text-align:right") +
         tx(52, 652, 400, 26, "#fff", "ZERO", 700, "letter-spacing:.16em") + tx(628, 652, 400, 26, LIME, "ADVANCE", 700, "letter-spacing:.16em;text-align:right") +
         bx(None, 52, 700, 976, 14, "border-radius:7px;background:#26303C") + bx("hpf", 52, 700, 976, 14, f"border-radius:7px;background:{LIME};transform-origin:0 50%") +
         bx("hpk", 40, 684, 46, 46, f"border-radius:50%;background:#fff;border:5px solid {LIME}") +
         bx(None, 0, 770, 1080, 880, "overflow:hidden", bx("hgi", 0, 0, 1080, 1200, "", thumbs)))
    h.append(f'<div id="hB" style="left:0;top:0;width:1080px;height:1920px;opacity:0">{B}</div>')
    # ---- C: the student's own tool page (light UI, rebuild from a real screenshot), covered by a vault door
    C = (bx(None, 0, 0, 1080, 1920, "background:#F6F8FB") + bx(None, 0, 0, 1080, 250, "background:#14232E",
            '<img src="assets/img/logo.png" style="left:60px;top:28px;width:330px;height:194px"/>' + tx(420, 108, 600, 32, "#E8EEF4", "Nama Brand · Nama Tool", 700, "text-align:right")) +
         tx(52, 284, 980, 90, "#1B2F45", 'Koleksi <span style="position:static;color:#3B82B6">Nama Brand.</span>', 800, "letter-spacing:-.02em") +
         tx(52, 392, 900, 26, "#5B6B7C", "KOLEKSI NAMA BRAND · 17 ITEM", 800, "letter-spacing:.14em") +
         bx("vc1", 48, 440, 984, 210, "border-radius:30px;background:#fff;border:3px solid #C9D5E6;border-left:12px solid #4E7FD6;box-shadow:0 10px 30px rgba(27,47,69,.08)",
            tx(40, 24, 900, 44, "#1B2F45", "Kategori pertama", 800) + tx(40, 88, 900, 30, "#3E5266", "Tukar teks ini dengan kandungan produk anda. 12 item.", 400) + tx(40, 160, 600, 28, "#1B2F45", "Kategori A · 12", 800)) +
         bx("vc2", 48, 680, 984, 210, "border-radius:30px;background:#fff;border:3px solid #E7D3A8;border-left:12px solid #D9A441;box-shadow:0 10px 30px rgba(27,47,69,.08)",
            tx(40, 24, 900, 44, "#1B2F45", "Kategori kedua", 800) + tx(40, 88, 900, 30, "#3E5266", "Tukar teks ini dengan kandungan produk anda. 5 item.", 400) + tx(40, 160, 600, 28, "#1B2F45", "Kategori B · 5", 800)) +
         bx("vsh", 48, 930, 984, 80, "", bx(None, 0, 4, 10, 70, "background:#4E7FD6;border-radius:5px") + tx(30, 6, 700, 48, "#1B2F45", "Kategori pertama", 800) + bx(None, 800, 12, 184, 56, "border-radius:28px;background:#E8EEF5;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:600;font-size:28px;color:#3E5266", "12 item")) +
         "".join(bx(f"vp{i}", 48 + i * 500, 1040, 484, 700, "border-radius:30px;background:#14232E;overflow:hidden;box-shadow:0 18px 40px rgba(27,47,69,.22)",
                    f'<img src="assets/pv/{nm}.jpg" style="left:20px;top:20px;width:444px;height:790px;border-radius:20px"/>' + bx(None, 34, 34, 250, 54, "border-radius:12px;background:#4E7FD6;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:600;font-size:24px;color:#fff;letter-spacing:.04em", "CONTOH"))
                 for i, nm in enumerate(["shot1", "shot2"])) +
         bx(None, 0, 1780, 1080, 140, "background:#fff;border-top:2px solid #DCE4EE",
            bx(None, 380, 14, 320, 112, "border-radius:28px;background:#E5F0F7") + tx(0, 52, 360, 30, "#4A5B6C", "Mula", 700, "text-align:center") + tx(380, 52, 320, 30, "#1B2F45", "Buat Video", 800, "text-align:center") + tx(720, 52, 360, 30, "#4A5B6C", "Lagi", 700, "text-align:center")))
    h.append(f'<div id="hC" style="left:0;top:0;width:1080px;height:1920px;opacity:0">{C}</div>')
    # ---- V: the vault door (cover) -> analogy for the student's own tool
    bolts = "".join(f'<circle cx="{300 + 232 * __import__("math").cos(k * 3.14159 / 6):.1f}" cy="{300 + 232 * __import__("math").sin(k * 3.14159 / 6):.1f}" r="11" fill="#2A323D" stroke="{LIME}" stroke-width="3"/>' for k in range(12))
    spokes = "".join(f'<path d="M300 300 L{300 + 120 * __import__("math").cos(k * 3.14159 / 3):.1f} {300 + 120 * __import__("math").sin(k * 3.14159 / 3):.1f}" stroke="{LIME}" stroke-width="14" stroke-linecap="round"/>' for k in range(6))
    door = (f'<svg id="vdoorsvg" viewBox="0 0 600 600" style="left:0;top:0;width:600px;height:600px"><circle cx="300" cy="300" r="290" fill="#1A2029" stroke="#2A323D" stroke-width="20"/>'
            f'<circle cx="300" cy="300" r="262" fill="#10151C" stroke="{LIME}" stroke-width="8"/>{bolts}'
            f'<g id="vwh"><circle cx="300" cy="300" r="140" fill="#0C1015" stroke="{LIME}" stroke-width="10"/>{spokes}<circle cx="300" cy="300" r="34" fill="#fff"/></g></svg>')
    V = (bx("hVbg", 0, 0, 1080, 1920, "background:radial-gradient(circle at 50% 46%,#18301A 0%,#0A0D12 62%)") +
         tx(0, 300, 1080, 26, "#A9C6A0", "TERUS PRAKTIK", 700, "letter-spacing:.2em;text-align:center") +
         tx(0, 350, 1080, 104, "#fff", f'Nama <span style="position:static;color:{LIME}">Tool.</span>', 800, "text-align:center;letter-spacing:-.02em") +
         bx("vdoor", 240, 640, 600, 600, "", door))
    h.append(f'<div id="hV" style="left:0;top:0;width:1080px;height:1920px;opacity:0">{V}</div>')
    cur = f'<svg class="o" id="hcur" style="left:0;top:0;width:70px;height:90px" viewBox="0 0 70 90"><path d="M6 4 L6 66 L22 52 L34 80 L46 74 L34 48 L56 46 Z" fill="#fff" stroke="#0A0D12" stroke-width="5" stroke-linejoin="round"/></svg>'
    h.append(cur)
    h.append('</div></div></div>')
    return "\n".join(h)

def mir_html():
    m = []
    m.append('<div class="mi" id="mi3"><img src="assets/gen/B03.png"/></div>')
    m.append('<div class="mi" id="mi4"><img src="assets/gen/B04.png"/>'
             '<div class="o" id="mclk" style="left:700px;top:330px;width:290px;height:290px;border-radius:50%;background:#fff;box-shadow:0 24px 60px rgba(0,0,0,.35)">'
             f'<svg viewBox="0 0 380 380" style="left:35px;top:35px;width:220px;height:220px"><circle cx="190" cy="190" r="170" fill="none" stroke="{INK}" stroke-width="14"/><path id="mhand" d="M190 190 L190 70" stroke="{ULT}" stroke-width="18" stroke-linecap="round"/><path d="M190 190 L255 224" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><circle cx="190" cy="190" r="16" fill="{INK}"/></svg></div>'
             f'<div class="o" id="mtx" style="left:240px;top:1330px;width:600px;height:150px;border-radius:75px;background:#fff;box-shadow:0 24px 60px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center"><div class="ser" style="position:static;font-size:92px;color:{INK}">1–2 jam</div></div></div>')
    tabs = "".join(f'<div class="pill" style="left:{60 + i * 330}px;top:260px;width:300px;height:68px;display:flex;align-items:center;justify-content:center;gap:12px;font-size:26px;letter-spacing:0;color:{"#fff" if i == 1 else INK};background:{ULT if i == 1 else "#fff"}">{TABI[i]}</div>' for i, n in enumerate(["PREMIERE", "CAPCUT", "CLAUDE"]))
    chk = ('background-color:#fff;background-image:linear-gradient(45deg,#D9DCE8 25%,transparent 25%,transparent 75%,#D9DCE8 75%),linear-gradient(45deg,#D9DCE8 25%,transparent 25%,transparent 75%,#D9DCE8 75%);background-size:56px 56px;background-position:0 0,28px 28px')
    m.append(mir5_html())
    m.append(f'<div class="mi" id="mi6"><div style="left:0;top:0;width:1080px;height:1920px;{chk}"></div>'
             '<img src="assets/gen/B06_cut.png"/><img class="o" id="m6l" src="assets/gen/B06_outline.png"/><img id="m6o" src="assets/gen/B06.png"/>'
             f'<div id="m6s" style="left:0;top:0;width:1080px;height:10px;background:{ULT};box-shadow:0 0 40px 10px rgba(45,75,255,.7);opacity:0"></div>{tabs}'
             f'<div class="pill o" id="m6t" style="left:60px;top:352px;padding:14px 34px"><span class="ser" style="position:static;font-size:64px;color:{INK}">satu klik</span></div>'
             f'<div class="o" id="m6b" style="left:330px;top:1440px;width:420px;height:128px;border-radius:64px;background:{ULT};display:flex;align-items:center;justify-content:center;box-shadow:0 20px 44px rgba(45,75,255,.5)"><div class="hv" style="position:static;font-size:50px;color:#fff">Cut out</div></div>'
             f'<div class="o" id="m6r" style="left:590px;top:1452px;width:100px;height:100px;border-radius:50%;border:6px solid #fff"></div>'
             f'<svg class="o" id="m6cur" style="left:760px;top:1560px;width:70px;height:90px" viewBox="0 0 70 90"><path d="M6 4 L6 66 L22 52 L34 80 L46 74 L34 48 L56 46 Z" fill="{INK}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></svg>'
             f'<div class="pill o" id="m6d" style="left:240px;top:1620px;padding:16px 36px;font-size:34px;color:{INK};display:flex;align-items:center;gap:14px"><svg viewBox="0 0 44 44" style="position:static;width:40px;height:40px"><circle cx="22" cy="22" r="20" fill="{GRN}"/><path d="M12 23 L19 30 L32 14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>background dibuang</div></div>')
    ring = lambda i, x, y: f'<div class="o" id="mr{i}" style="left:{x - 100}px;top:{y - 100}px;width:200px;height:200px;border-radius:50%;border:9px solid {ULT};box-shadow:0 0 30px rgba(45,75,255,.6)"></div>'
    pills = "".join(f'<div class="pill o" id="mp{i}" style="left:{60 + (i % 2) * 480}px;top:{1370 + (i // 2) * 130}px;padding:18px 34px;font-size:36px;color:{INK};display:flex;align-items:center;gap:16px">{n}'
                    f'<svg class="o" id="mk{i}" viewBox="0 0 44 44" style="position:static;width:42px;height:42px"><circle cx="22" cy="22" r="20" fill="{GRN}"/><path d="M12 23 L19 30 L32 14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>' for i, n in enumerate(["laptop", "computer", "iPhone", "tablet"]))
    m.append(hub_html())
    m.append(f'<div class="mi" id="mi8"><img src="assets/gen/B08.png"/>{ring(0, 195, 689)}{ring(2, 190, 1245)}{ring(3, 861, 654)}{pills}</div>')
    return "\n".join(m)

def pv_html():
    """previews of three earlier finished videos (different looks) + the strike line of 'ganti kita'"""
    cards = [(1, 24, 450, 288, -1.5, 3.4), (2, 768, 500, 288, 1.5, 3.95), (3, 40, 1010, 252, -1, 4.5)]
    out = []
    for i, x, y, w, rot, t0 in cards:
        h = round(w * 16 / 9)
        out.append(f'<div class="o" id="pv{i}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:28px;overflow:hidden;border:6px solid #fff;box-shadow:0 22px 56px rgba(14,19,61,.30);transform:rotate({rot}deg)">'
                   f'<video id="pvv{i}" class="clip" src="assets/pv/pv{i}.mp4" data-start="{t0}" data-duration="2.7" data-track-index="{5 + i}" muted playsinline style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></video></div>')
    out.append('<svg id="estr" style="position:absolute;left:0;top:0;width:1080px;height:600px" viewBox="0 0 1080 600"><path id="estrp" d="M312 345 L780 345" stroke="__ULT__" stroke-width="9" stroke-linecap="round" fill="none" opacity="0"/></svg>'.replace('__ULT__', ULT))
    return "\n".join(out)

def fg_html():
    ic = {
        "film": '<svg viewBox="0 0 40 40" style="position:static;width:40px;height:40px"><rect x="4" y="6" width="32" height="28" rx="5" fill="none" stroke="%s" stroke-width="3.5"/><path d="M12 6 V34 M28 6 V34 M4 15 H12 M4 25 H12 M28 15 H36 M28 25 H36" stroke="%s" stroke-width="3"/></svg>' % (ULT, ULT),
        "spark": '<svg viewBox="0 0 40 40" style="position:static;width:40px;height:40px"><path d="M20 3 L24 16 L37 20 L24 24 L20 37 L16 24 L3 20 L16 16 Z" fill="%s"/></svg>' % ULT,
        "target": '<svg viewBox="0 0 40 40" style="position:static;width:40px;height:40px"><circle cx="20" cy="20" r="16" fill="none" stroke="%s" stroke-width="3.5"/><circle cx="20" cy="20" r="8" fill="none" stroke="%s" stroke-width="3.5"/><circle cx="20" cy="20" r="2.5" fill="%s"/></svg>' % (ULT, ULT, ULT),
    }
    chips = ""
    for i, (txt, k, x, y) in enumerate([("VIDEO EDITOR", "film", 30, 470), ("KREATIF", "spark", 740, 340), ("MARKETER", "target", 30, 640)]):
        chips += (f'<div class="pill o" id="rc{i}" style="position:absolute;left:{x}px;top:{y}px;padding:16px 28px;display:flex;align-items:center;gap:14px;font-size:30px;color:{INK};letter-spacing:.06em">{ic[k]}{txt}</div>')
    chips += (f'<div id="rbstrike" style="position:absolute;left:548px;top:296px;width:0;height:10px;border-radius:5px;background:{INK};z-index:3"></div>'
              f'<svg class="o" id="rbloop" style="position:absolute;left:890px;top:205px;width:110px;height:120px" viewBox="0 0 120 120"><path d="M92 40 A40 40 0 1 0 100 70" fill="none" stroke="{ULT}" stroke-width="12" stroke-linecap="round"/><path d="M96 14 L96 44 L68 44" fill="none" stroke="{ULT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    # gradients lockups for grading G1 (on plate pG but need to be above person? keep in fg)
    chips += ('<div class="lk s" id="gl1" style="position:absolute;left:60px;width:520px;top:262px;font-size:100px;color:%s;text-align:left"><span class="w" id="gl1w0" style="margin:0 .13em 0 0">color</span><br><span class="w" id="gl1w1" style="margin:0">grading</span></div>' % INK)
    raw_card = (f'<div class="o" id="rawc" style="position:absolute;left:34px;top:1090px;width:270px;height:480px;border-radius:34px;overflow:hidden;box-shadow:0 26px 60px rgba(14,19,61,.45);border:5px solid #fff">'
                f'<video id="rawv" class="clip" src="assets/src/base.mp4" data-start="92.2" data-duration="5.2" data-media-start="92.2" data-track-index="2" muted playsinline style="position:absolute;left:-1px;top:-1px;width:272px;height:484px;object-fit:cover"></video>'
                '</div>')
    chip = ''
    return chips + raw_card + chip

def wave_html():
    def edge(y, amp, flip=1):
        pts = []; n = 12
        d = f"M0 {y}"
        for i in range(n):
            x0 = i * W / n; x1 = (i + 1) * W / n
            d += f" Q{(x0 + x1) / 2:.0f} {y + (amp if i % 2 == 0 else -amp) * flip} {x1:.0f} {y}"
        return d
    top = edge(120, 70); bot = edge(2480, 70, -1)
    fill = top + " L1080 2480 " + bot.replace("M0 2480", "L0 2480").split(" Q", 1)[0] + ""
    # build closed band: top edge left->right, then bottom edge right->left
    d_top = edge(120, 70)
    segs = []; n = 12
    for i in range(n - 1, -1, -1):
        x0 = i * W / n; x1 = (i + 1) * W / n
        segs.append(f" Q{(x0 + x1) / 2:.0f} {2480 + (-70 if i % 2 == 0 else 70)} {x0:.0f} 2480")
    band = d_top + f" L1080 2480" + "".join(segs) + " Z"
    return (f'<svg id="wband" width="1080" height="2600" viewBox="0 0 1080 2600"><path d="{band}" fill="{ULT}"/>'
            f'<path d="{d_top}" fill="none" stroke="#fff" stroke-width="9"/><path d="{d_top}" fill="none" stroke="rgba(255,255,255,.45)" stroke-width="3" transform="translate(0 34)"/></svg>')

def main():
    data = dict(dur=DUR, cam=cam_nodes(), locks=LOCKS, pts=B06_PTS)
    css = CSS
    for k, v in dict(__INK__=INK, __ULT__=ULT, __AMB__=AMB, __ORG__=ORG, __W__=str(W), __H__=str(H)).items():
        css = css.replace(k, v)
    js = JS.replace('__DATA__', json.dumps(data)).replace('__ULT__', ULT).replace('__INK__', INK)
    html = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<div id="foot"><div id="cam"><video id="base" class="clip" src="assets/src/base.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted playsinline></video></div></div>
<div id="plates" data-layout-allow-overlap>{plates_html()}</div>
<div id="pmatw"><div id="camP"><video id="pmat" class="clip" src="assets/person.webm" data-start="0" data-duration="{DUR}" data-track-index="1" muted playsinline></video></div></div>
<div id="mir" data-layout-allow-overlap>{mir_html()}</div>
<div id="fg" data-layout-allow-overlap>{pv_html()}{lk_html()}{fg_html()}</div>
<div id="wave">{wave_html()}</div>
</div>
<script>{js}</script>
</body></html>"""
    open("hf/index.html", "w").write(html)
    print("wrote hf/index.html", len(html))

if __name__ == "__main__":
    main()
