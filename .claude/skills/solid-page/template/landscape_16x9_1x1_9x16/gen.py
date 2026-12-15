#!/usr/bin/env python3
"""Generates hf/index.html for a Solid Page landscape ad (1920x1080 -> 2560x1440, 30 fps),
plus FMT=1x1 (hf_sq/) and FMT=9x16 (hf_pt/) variants from the same script.
Worked example: a 66 s landscape talking-head ad about a Claude subscription plan.
3 modes: A (face + 3D wall + white words behind head), B (white stage + full-bleed dark screen band + blue word),
C (solid #0100FD + white word). DUR, every word list, the stage times and the UI dict belong to the worked
example: re-script them for each new video. Reads src/snaps.json (pre-computed voice-energy onset snaps,
{"nominal_time": snapped_time}); the native 9:16 template computes the snap itself from src/voice.wav.
Run:  python3 src/gen.py            FMT=1x1 python3 src/gen.py            FMT=9x16 python3 src/gen.py
"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import os as _os
_FMT = _os.environ.get("FMT", "16x9")
PT = _FMT == "9x16"
SQ = _FMT in ("1x1", "9x16")   # narrow (1080 wide) behaviours
SW = 1080 if SQ else 1920          # stage width (design units)
RW = 1440 if SQ else 2560          # output width
SH = 1920 if PT else 1080          # stage height (design units)
RH = 2560 if PT else 1440
KV = SH / 1080
VL = -1327 if PT else (-510 if SQ else 0)   # presenter crop offset
OUTDIR = "hf_pt" if PT else ("hf_sq" if SQ else "hf")
BT = 560 if PT else 318            # dark band top
BWP = 330 if PT else 128           # blue word padding-top
AWP = 250 if PT else 0             # hook word padding-top
DESKPOLY = "polygon(%dpx %dpx,%dpx %dpx,%dpx %dpx,%dpx %dpx)" % (150*KV, 1043*KV, 1800*KV, 1017*KV, 1800*KV, SH, 150*KV, SH)
ZOOM = {"plan": .86, "free": 1.1, "price": .76, "battery": 1.0, "meters": 1.0, "reset": 1.0, "cal": .78, "three": .58, "roles": .95, "burn": 1.0}
if PT:
    ZOOM = {"plan": 1.12, "free": 1.0, "price": 1.2, "battery": 1.2, "meters": 1.15, "reset": 1.15, "cal": 1.25, "three": .95, "roles": 1.3, "burn": 1.05}
DUR = 66.3
BLUE_STAGE = "#0100FD"
BLUE_WORD = "#1F1FE6"

# ---- word beats -------------------------------------------------------------
# (text, start, end[, size override])
A1 = [("edit", .77, 1.05), ("video", 1.05, 1.72), ("claude", 1.72, 2.39), ("ai", 2.39, 2.84),
      ("mesti", 2.84, 3.59), ("subscribe", 3.59, 4.7), ("pro", 4.7, 5.45)]
C1 = [("pakej", 5.47, 6.27, 210), ("20 usd", 6.27, 7.16, 400), ("bulanan", 7.16, 7.84, 210)]
B1 = [("boleh", 8.33, 8.68), ("cancel", 8.68, 9.1), ("anytime", 9.1, 9.6)]
B2 = [("free", 10.31, 10.67), ("limit", 10.67, 11.3), ("tak cukup", 11.3, 12.21), ("satu video", 12.21, 13.0)]
B3 = [("bukan", 13.18, 13.91), ("20 usd", 13.91, 14.58), ("berapa", 14.58, 14.94), ("banyak", 14.94, 15.31), ("video", 15.31, 16.28)]
B4 = [("konsep", 16.99, 17.42), ("claude edit", 17.42, 19.03), ("bateri", 19.03, 19.52), ("100%", 19.52, 20.24)]
B5 = [("100%", 20.77, 22.63), ("weekly", 22.63, 24.32), ("daily", 24.32, 25.08)]
B6 = [("habis", 26.25, 27.18), ("reset", 27.18, 28.74)]
C2 = [("5 jam", 28.9, 30.6, 420)]
B7 = [("weekly", 30.89, 31.8), ("isnin", 31.8, 33.88), ("100%", 33.88, 35.6)]
B8 = [("video", 37.48, 38.51), ("website", 38.51, 39.63), ("app", 39.63, 40.2)]
A2 = [("tutorial", 40.77, 41.39), ("nama brand", 41.39, 42.4), ("edit video", 43.41, 43.92), ("footage", 44.36, 45.42),
      ("one shot", 45.42, 46.04), ("multi shot", 46.04, 47.09), ("puluh gb", 47.25, 48.64), ("motion", 49.53, 51.0)]
B9 = [("content", 51.0, 53.56), ("pendidik", 53.56, 56.22), ("owner", 56.22, 56.88), ("marketer", 56.88, 59.13),
      ("malas", 60.71, 62.86), ("burnout", 62.86, 63.72)]
C3 = [("tekan link", 63.72, 65.5, 380)]
A3 = [("sesuai ke tak?", 65.5, 66.3, 230)]

# --- voice-energy snap (word onsets aligned to the 10 ms envelope; Whisper drifts 0.2-0.3 s) ---
import json as _j
_SN={float(k):v for k,v in _j.load(open(os.path.join(ROOT,'src','snaps.json'))).items()}
def _sn(t):
    for k,v in _SN.items():
        if abs(k-t)<0.011: return v
    return t
def _remap(lst):
    out=[]
    for it in lst:
        a=_sn(it[0] if False else it[1]); b=_sn(it[2])
        if b<a+0.2: b=it[2]
        out.append((it[0],a,b)+tuple(it[3:]))
    return out
for _n in ["A1","C1","B1","B2","B3","B4","B5","B6","C2","B7","B8","A2","B9","C3","A3"]:
    globals()[_n]=_remap(globals()[_n])
B10 = B9[4:]; B9 = B9[:4]; A5 = B7[2:]; B7 = B7[:2]
A2 = A2[2:]

# ---- screen (band) contents -------------------------------------------------
def meter(label, pct, col="#4d6bff", mid=""):
    return f'''<div class="meter"><div class="ml">{label}</div><div class="mb"><i id="{mid}f" style="width:{pct}%;background:{col}"></i></div><div class="mp" id="{mid}n">{pct}%</div></div>'''

def battery(pct):
    return f'''<div class="bat"><div class="batb"><i style="width:{pct}%"></i></div><div class="batn"></div></div>'''

MINI = "".join(f'<i class="mv" style="background-image:url(assets/wall{n}.jpg)"></i>' for n in ["03","04","07","08","12","17","18","22","23","03"])
UI = {
 "plan": '<div class="pg"><div class="prow"><div class="pcard "><svg viewBox="0 0 60 60" width="60" height="60" fill="none" stroke="#1a1a1a" stroke-width="2.2" stroke-linecap="round"><circle cx="30" cy="12" r="5"/><path d="M30 17v38M30 30c-9 0-13-5-13-9M30 30c9 0 13-5 13-9" opacity=".0"/><path d="M30 17v36"/><circle cx="19" cy="30" r="4.5"/><circle cx="41" cy="30" r="4.5"/><path d="M30 38c-6 0-11-3-11-4M30 38c6 0 11-3 11-4"/></svg><h3>Free</h3><div class="ptag">Try Claude</div><div class="pprice">$0</div><div class="pnote">Free for everyone</div><div class="pbtn">Try Claude</div></div><div class="pcard pro"><svg viewBox="0 0 60 60" width="60" height="60" fill="none" stroke="#1a1a1a" stroke-width="2.2" stroke-linecap="round"><circle cx="30" cy="11" r="5"/><path d="M30 16v38"/><circle cx="16" cy="29" r="4.5"/><circle cx="44" cy="29" r="4.5"/><path d="M30 38c-8 0-14-4-14-9M30 38c8 0 14-4 14-9"/><path d="M30 48l-12-8M30 48l12-8"/></svg><h3>Pro</h3><div class="ptag">For everyday work</div><div class="pprice">$17</div><div class="pnote">Per month with annual subscription discount ($200 billed up front). <u>$20 if billed monthly.</u></div><div class="pbtn">Try Claude</div></div><div class="pcard "><svg viewBox="0 0 60 60" width="60" height="60" fill="none" stroke="#1a1a1a" stroke-width="2.2" stroke-linecap="round"><circle cx="30" cy="9" r="5"/><path d="M30 14v42"/><circle cx="14" cy="26" r="4.5"/><circle cx="46" cy="26" r="4.5"/><circle cx="22" cy="40" r="4"/><circle cx="38" cy="40" r="4"/><path d="M30 34c-9 0-16-3-16-8M30 34c9 0 16-3 16-8M30 48c-5 0-8-4-8-8M30 48c5 0 8-4 8-8"/></svg><h3>Max</h3><div class="ptag">For all-day work</div><div class="pprice">$100</div><div class="pnote">Per month</div><div class="pbtn">Try Claude</div></div><div class="pcard "><svg viewBox="0 0 60 60" width="60" height="60" fill="none" stroke="#1a1a1a" stroke-width="2.2" stroke-linecap="round"><circle cx="30" cy="30" r="22"/><circle cx="30" cy="30" r="8"/><path d="M30 8v14M30 38v14M8 30h14M38 30h14M14 14l10 10M36 36l10 10M46 14L36 24M24 36L14 46"/></svg><h3>Ultra</h3><div class="ptag">For your longest tasks</div><div class="pprice">$200</div><div class="pnote">Per month</div><div class="pbtn">Try Claude</div></div></div></div>',
 "free": '<div class="pg"><div class="prow one"><div class="pcard"><svg viewBox="0 0 60 60" width="60" height="60" fill="none" stroke="#1a1a1a" stroke-width="2.2" stroke-linecap="round"><circle cx="30" cy="12" r="5"/><path d="M30 17v38M30 30c-9 0-13-5-13-9M30 30c9 0 13-5 13-9" opacity=".0"/><path d="M30 17v36"/><circle cx="19" cy="30" r="4.5"/><circle cx="41" cy="30" r="4.5"/><path d="M30 38c-6 0-11-3-11-4M30 38c6 0 11-3 11-4"/></svg><h3>Free</h3><div class="ptag">Try Claude</div><div class="pprice">$0</div><div class="pnote">Free for everyone</div><div class="pbtn">Try Claude</div><div class="plist"><div class="pli hl"><b>Limited usage</b> every 5 hours and every week*</div><div class="pli">Chat on web, desktop, and mobile</div><div class="pli">Memory across conversations</div></div></div></div></div>',
 "price": f'''<div class="row g50"><div class="card hot big"><h4>USD 20</h4><p>sebulan</p></div><div class="eq">=</div><div class="card dim big"><h4 id="qv">? video</h4><p>tak tetap</p><div class="mini" id="mini">{MINI}</div></div></div>''',
 "battery": '<div class="col g30" style="position:relative"><div class="bat"><div class="batb"><i id="batf" style="width:0%"></i></div><div class="batn"></div></div><div class="big100" id="batn">0%</div><div class="vchip" id="vc1" style="background-image:url(assets/wall22.jpg)"></div><div class="vchip" id="vc2" style="background-image:url(assets/wall03.jpg)"></div><div class="vchip" id="vc3" style="background-image:url(assets/wall08.jpg)"></div></div>',
 "meters": f'''<div class="col g40" style="width:1000px">{meter("DAILY", 0, mid="md")}{meter("WEEKLY", 0, mid="mw")}<div class="lab" id="mlab" style="opacity:0">tiap 5 jam &nbsp;&middot;&nbsp; tiap minggu</div></div>''',
 "reset": f'''<div class="col g40" style="width:1000px;position:relative">{meter("DAILY", 100, "#4d6bff", "rd")}{meter("WEEKLY", 100, "#4d6bff", "rw")}<div class="lab" id="rlab"><span id="rl1">habis</span> &rarr; <span id="rl2" class="ring">&#8635;</span> reset &rarr; <span id="rl3">100%</span></div></div>''',
 "cal": '''<div class="col g30"><div class="row g16 cal-days">
   <div class="day on" id="dy0">ISN</div><div class="day" id="dy1">SEL</div><div class="day" id="dy2">RAB</div><div class="day" id="dy3">KHA</div><div class="day" id="dy4">JUM</div><div class="day" id="dy5">SAB</div><div class="day" id="dy6">AHD</div></div>
   <div class="ctrack"><i id="ctf"></i></div><div class="lab" id="clab">Weekly limit reset &middot; 100%</div></div>''',
 "three": '<div class="tri"><div id="tri-v" class="tp"><div class="fr" style="background-image:url(assets/wall22.jpg)"></div><div class="fr f2" style="background-image:url(assets/wall03.jpg)"></div><div class="fr" style="background-image:url(assets/wall08.jpg)"></div></div>\n<div id="tri-w" class="tp"><div class="br b1" style="background-image:url(assets/prev/site1.jpg)"></div><div class="br b2" style="background-image:url(assets/prev/site2.jpg)"></div></div>\n<div id="tri-a" class="tp"><div class="br b3" style="background-image:url(assets/prev/dash.jpg)"></div><div class="ph p1" style="background-image:url(assets/prev/app_hero.jpg)"></div><div class="ph p2" style="background-image:url(assets/prev/sistem.jpg)"></div></div></div>',
 "roles": '''<div class="col g40"><div class="lab" id="rhead">Siapa yang patut guna?</div><div class="grid4"><div class="role" id="r0">Pendidik</div><div class="role" id="r1">Owner business</div><div class="role wide" id="r2">Marketer</div></div></div>''',
 "burn": '''<div class="role warn2 huge" id="r3">Burnout edit manual</div>''',
}

# (id, start, end, ui, wordsList)
B_STAGES = [
    ("b1", 7.84, 9.6, "plan", B1), ("b2", 9.6, 13.0, "free", B2), ("b3", 13.0, 16.28, "price", B3),
    ("b4", 16.28, 20.24, "battery", B4), ("b5", 20.24, 25.08, "meters", B5), ("b6", 25.08, 28.74, "reset", B6),
    ("b7", 30.6, 33.88, "cal", B7), ("b8", 37.2, 40.2, "three", B8), ("b9", 51.0, 59.13, "roles", B9), ("b10", 60.71, 63.72, "burn", B10),
]
C_STAGES = [("c1", 5.47, 7.84, C1), ("c2", 28.74, 30.6, C2), ("c3", 63.72, 65.5, C3)]
A_WIN = [("a1", 0, 5.47, A1), ("a5", 33.88, 37.2, A5), ("a2", 42.5, 51.0, A2), ("a4", 59.13, 60.71, []), ("a3", 65.5, DUR, A3)]

CARDS = [  # img, left, top, rotY, rotX, rotZ, scale, delay
    ("03", 10, 20, 24, 5, -5, 1.0, 0.00), ("08", 210, 390, 16, 3, 3, .86, .12), ("12", -70, 560, 28, -4, 5, 1.0, .22),
    ("07", 1580, 20, -24, 5, 5, 1.0, .06), ("23", 1370, 400, -16, 3, -3, .86, .16), ("17", 1650, 560, -28, -4, -5, 1.0, .26),
]

out = []
tl = []  # js lines


def clip(cls, start, end, body, style="", extra=""):
    return f'<div class="clip {cls}" data-start="{start}" data-duration="{round(end-start,3)}" {extra} style="{style}">{body}</div>'


def words_html(prefix, lst, kind):
    h = []
    for i, w in enumerate(lst):
        text, s, e = w[0], w[1], w[2]
        size = (int(w[3] * (0.7 if SQ else 1)) if len(w) > 3 else None)
        wid = f"{prefix}w{i}"
        if size is None:
            n = len(text)
            if kind == "A":
                size = min(300, int((SW - 270) / (0.55 * max(n, 3))))
            elif kind == "B":
                size = 104
            else:
                size = min(300, int((SW - 220) / (0.55 * max(n, 3))))
        h.append(clip(f"wd w{kind}", s, e,
                      f'<span id="{wid}" class="wi" style="font-size:{size}px">{html.escape(text)}</span>',
                      extra="data-layout-allow-overflow data-layout-allow-overlap"))
        # entrance
        if kind == "A":
            tl.append(f'tl.fromTo("#{wid}",{{opacity:0,scale:.9,y:24,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:.16,ease:"power2.out"}},{s});')
        elif kind == "B":
            tl.append(f'tl.fromTo("#{wid}",{{opacity:0,x:-70,filter:"blur(14px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:.2,ease:"power3.out"}},{s});')
        else:
            tl.append(f'tl.fromTo("#{wid}",{{opacity:0,x:-120,filter:"blur(22px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:.22,ease:"power3.out"}},{s});')
    return "\n".join(h)


# ---- A windows: orbit wall (3 rows x 4 cols on a cylinder) + words ----------------
ORBIT_R = 1100
ORBIT_COLS = [-50, -27, 27, 50] if SQ else [-62, -38, 38, 62]
ORBIT_ROWS = [-1, 0, 1]
_im = [["07","12","17","04"],["03","08","23","22"],["18","19","14","10"]]
ORBIT_IMG = {(ORBIT_COLS[c], r - 1): _im[r][c] for r in range(3) for c in range(4)}
a_html = []
for aid, s_, e_, lst in A_WIN:
    if aid == "a2":   # different style: flat marquee columns drifting up / down
        ncol = 2 if SQ else 3; nrow = 8 if PT else (5 if SQ else 4)
        cw = SW // ncol; ch = int((cw - 8) * 9 / 16)
        ids = ["%02d" % n for n in (1, 5, 9, 3, 7, 11, 2, 6, 10, 4, 8, 1)]
        dur_ = round(e_ - s_, 2)
        cols = []
        k = 0
        for c in range(ncol):
            cs = []
            for r in range(nrow):
                cid = f"a2m{c}_{r}"
                img = ids[(c * nrow + r) % 12]
                off = (k * 11) % 90
                pos = f"{(off % 10) * 100 / 9:.2f}% {(off // 10) * 100 / 8:.2f}%"
                cs.append(f'<div id="{cid}" class="mcard" style="top:{r*(ch+8)}px;width:{cw-8}px;height:{ch}px;background-image:url(assets/spr3/s{img}.jpg);background-size:1000% 900%;background-position:{pos}"></div>')
                tl.append(f'(function(){{var o={{f:{off}}},el=document.getElementById("{cid}");tl.to(o,{{f:{off + int(dur_*10)},duration:{dur_},ease:"none",onUpdate:function(){{var i=Math.floor(o.f)%90;el.style.backgroundPosition=((i%10)*100/9)+"% "+(Math.floor(i/10)*100/8)+"%";}}}},{s_});}})();')
                k += 1
            top0 = -int((nrow * ch + (nrow - 1) * 8 - SH) / 2)
            cols.append(f'<div id="a2c{c}" class="mcol" style="left:{c*cw+4}px;top:{top0}px;width:{cw-8}px">{"".join(cs)}</div>')
            d = (190 if SQ else 165) * (1 if c % 2 == 0 else -1)
            tl.append(f'tl.fromTo("#a2c{c}",{{y:{-d}}},{{y:{d},duration:{dur_},ease:"none"}},{s_});')
            tl.append(f'tl.fromTo("#a2c{c}",{{opacity:0}},{{opacity:1,duration:.35,ease:"power2.out"}},{round(s_+0.06*c,2)});')
        tl.append(f'tl.set("#a2m",{{opacity:0}},{e_});')
        a_html.append(clip("wallA", s_, e_, f'<div id="a2m" class="wall" style="perspective:none">{"".join(cols)}</div>', "z-index:2;background:#0b0b0f"))
        a_html.append(f'<div class="layer a2w" style="z-index:3">{words_html(aid, lst, "A")}</div>')
        continue
    cards = []
    k = 0
    for r in ORBIT_ROWS:
        for th in ORBIT_COLS:
            cid = f"{aid}-o{k}"
            img = ORBIT_IMG[(th, r)]
            off = (k * 13) % 90
            pos = f"{(off % 10) * 100 / 9:.2f}% {(off // 10) * 100 / 8:.2f}%"
            cards.append(f'<div id="{cid}" class="ocard" style="background-image:url(assets/spr2/s{img}.jpg);background-size:1000% 900%;background-position:{pos};'
                         f'transform:translateY({r*960}px) rotateY({th}deg) translateZ(-{ORBIT_R}px)"></div>')
            dur_ = round(e_ - s_, 2)
            tl.append(f'(function(){{var o={{f:{off}}},el=document.getElementById("{cid}");tl.to(o,{{f:{off + int(dur_*10)},duration:{dur_},ease:"none",onUpdate:function(){{var i=Math.floor(o.f)%90;el.style.backgroundPosition=((i%10)*100/9)+"% "+(Math.floor(i/10)*100/8)+"%";}}}},{s_});}})();')
            tl.append(f'tl.set("#{cid}",{{opacity:0}},{e_});')
            tl.append(f'tl.fromTo("#{cid}",{{opacity:0}},{{opacity:.96,duration:.5,ease:"power2.out"}},{round(s_+0.25+0.07*k,2)});')
            k += 1
    a_html.append(clip("wallA", s_, e_, f'<div id="{aid}-wall" class="wall"><div id="{aid}-ring" class="ring">{"".join(cards)}</div></div>', "z-index:2"))
    tl.append(f'tl.fromTo("#{aid}-ring",{{rotationY:-3}},{{rotationY:3,duration:{round(e_-s_,2)},ease:"none"}},{s_});')
    a_html.append(f'<div class="layer" style="z-index:3">{words_html(aid, lst, "A")}</div>')

# ---- B stages ---------------------------------------------------------------
b_html = []
for bid, s, e, ui, lst in B_STAGES:
    inner = UI[ui]
    d = round(e - s, 2)
    bgc = ' style="background:#FAF9F5"' if ui in ("plan", "free") else ""
    band = f'<div id="{bid}-band" class="band"{bgc}><div id="{bid}-ui" class="ui{' nz' if ui == 'three' else ''}"{(' style="zoom:%s"' % ZOOM[ui]) if SQ else ''}>{inner}</div></div>'
    b_html.append(clip("stageB", s, e, band + words_html(bid, lst, "B"), "z-index:10",
                       'data-layout-allow-overflow data-layout-allow-overlap'))
    tl.append(f'tl.fromTo("#{bid}-band",{{scale:.55,opacity:0,filter:"blur(12px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:.32,ease:"power3.out"}},{s});')
    tl.append(f'tl.to("#{bid}-band",{{scale:1.035,duration:{max(d-.32,.1)},ease:"none"}},{round(s+.32,2)});')

for tid, t0 in (("tri-v", 37.3), ("tri-w", 38.45), ("tri-a", 39.55)):
    tl.fromTo("#" + tid, {"opacity": 0}, {"opacity": 1, "duration": .3}, t0) if False else tl.append(f'tl.fromTo("#{tid}",{{opacity:0,y:36}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{t0});')


# ---- analogy animations ------------------------------------------------------
def fill(fids, nids, frm, to, t, dur, ease="none"):
    sets = "".join(f'document.getElementById("{i}").style.width=o.v+"%";' for i in fids) + "".join(f'document.getElementById("{i}").textContent=r+"%";' for i in nids)
    tl.append(f'(function(){{var o={{v:{frm}}};tl.to(o,{{v:{to},duration:{dur},ease:"{ease}",onUpdate:function(){{var r=Math.round(o.v);{sets}}}}},{round(t,2)});}})();')
def tw(js): tl.append(js)
# plan: cards rise in, Pro pulses
tw('tl.fromTo("#b1-ui .pcard",{opacity:0,y:50},{opacity:1,y:0,duration:.35,stagger:.08,ease:"power3.out"},7.98);')
tw('tl.fromTo("#b1-ui .pcard.pro",{scale:1},{scale:1.06,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"},8.75);')
# free: highlighted bullet sweeps
tw('tl.fromTo("#b2-ui .pli.hl",{backgroundColor:"#eef0ff"},{backgroundColor:"#c9ceff",duration:.35,yoyo:true,repeat:5,ease:"sine.inOut"},10.9);')
# price: videos pile up in the "? video" card
for i in range(10):
    tw(f'tl.fromTo("#mini .mv:nth-child({i+1})",{{opacity:0,scale:.2,y:30}},{{opacity:1,scale:1,y:0,duration:.25,ease:"back.out(2)"}},{round(14.62+0.17*i,2)});')
tw('tl.fromTo("#b3-ui .card.hot",{scale:1},{scale:1.05,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"},13.95);')
# battery: charge -> alive, drained by video chips -> refill
fill(["batf"], ["batn"], 0, 100, 16.65, .8, "power2.out")
tw('tl.fromTo("#batf",{filter:"brightness(1)"},{filter:"brightness(1.4)",duration:.45,yoyo:true,repeat:7,ease:"sine.inOut"},17.5);')
for j, (tt, lo, hi) in enumerate([(17.55, 100, 74), (17.95, 74, 50), (18.35, 50, 26)]):
    vc = f"vc{j+1}"
    tw(f'tl.fromTo("#{vc}",{{opacity:0,y:-250,scale:1}},{{opacity:1,y:-10,scale:.95,duration:.32,ease:"power2.in"}},{tt-.1});')
    tw(f'tl.to("#{vc}",{{opacity:0,scale:.25,y:120,duration:.22,ease:"power2.in"}},{round(tt+.22,2)});')
    fill(["batf"], ["batn"], lo, hi, tt + .22, .3, "power2.out")
fill(["batf"], ["batn"], 26, 100, 19.5, .55, "power2.out")
tw('tl.fromTo("#b4-ui .bat",{scale:1},{scale:1.07,duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"},19.5);')
# meters: fill, then live drain
fill(["mdf"], ["mdn"], 0, 100, 20.55, .5, "power2.out"); fill(["mwf"], ["mwn"], 0, 100, 20.7, .5, "power2.out")
fill(["mdf"], ["mdn"], 100, 58, 21.4, 1.2, "sine.inOut"); fill(["mwf"], ["mwn"], 100, 80, 22.7, 1.5, "sine.inOut")
fill(["mdf"], ["mdn"], 58, 34, 24.3, .75, "sine.inOut")
tw('tl.fromTo("#mlab",{opacity:0,y:14},{opacity:1,y:0,duration:.35},22.0);')
# reset: usage runs out, resets, usage climbs again
fill(["rdf"], ["rdn"], 100, 0, 25.45, .8, "power1.in"); fill(["rwf"], ["rwn"], 100, 0, 25.5, .9, "power1.in")
tw('tl.fromTo("#rl1",{color:"#cfd2ff",scale:1},{color:"#ff6b6b",scale:1.25,duration:.25,ease:"power2.out"},26.25);')
tw('tl.fromTo("#rl2",{rotation:0},{rotation:360,duration:.7,ease:"power2.inOut"},27.18);')
fill(["rdf"], ["rdn"], 0, 100, 27.2, .5, "power3.out"); fill(["rwf"], ["rwn"], 0, 100, 27.25, .5, "power3.out")
fill(["rdf"], ["rdn", "rl3"], 100, 84, 27.85, .85, "sine.inOut"); fill(["rwf"], ["rwn"], 100, 94, 27.85, .85, "sine.inOut")
# calendar: the week passes, then resets
tw('tl.fromTo("#ctf",{width:"0%"},{width:"100%",duration:2.1,ease:"none"},31.0);')
tw('tl.to("#dy0",{backgroundColor:"#1c2260",color:"#8e96ff",borderColor:"#1c2260",duration:.12},31.1);')
for i in range(1, 7):
    t0 = 31.1 + (i - 1) * .32
    tw(f'tl.to("#dy{i}",{{backgroundColor:"#3b45ff",color:"#fff",borderColor:"#3b45ff",duration:.12}},{round(t0,2)});')
    if i < 6:
        tw(f'tl.to("#dy{i}",{{backgroundColor:"#1c2260",color:"#8e96ff",borderColor:"#1c2260",duration:.12}},{round(t0+.32,2)});')
tw('tl.to("#dy6",{backgroundColor:"#15161c",color:"#778",borderColor:"#2a2c36",duration:.15},33.2);')
tw('tl.to("#ctf",{width:"0%",duration:.3,ease:"power2.in"},33.2);')
tw('tl.to("#dy0",{backgroundColor:"#3b45ff",color:"#fff",borderColor:"#3b45ff",scale:1.12,duration:.2,yoyo:true,repeat:1},33.2);')
# roles + burnout
tw('tl.fromTo("#rhead",{opacity:0,y:16},{opacity:1,y:0,duration:.4},51.3);')
for rid, t0 in (("r0", 53.56), ("r1", 56.22), ("r2", 56.88)):
    tw(f'tl.fromTo("#{rid}",{{opacity:0,y:50,scale:.9}},{{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(1.6)"}},{t0});')
tw('tl.fromTo("#r3",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.4,ease:"back.out(1.6)"},60.9);')
tw('tl.fromTo("#r3",{x:0},{x:10,duration:.05,yoyo:true,repeat:7,ease:"none"},62.86);')
tw('tl.fromTo("#r3",{boxShadow:"0 0 0 rgba(255,91,91,0)"},{boxShadow:"0 0 60px rgba(255,91,91,.6)",duration:.5,yoyo:true,repeat:3},62.0);')


# ---- tutorial b-roll: many tutorial previews around the brand logo (assets/logo.png = the student's own logo) ----
TG0, TB1 = 40.35, 42.5
if PT:
    tcol, trow, ttw, tth = 3, 9, 360, 213
elif SQ:
    tcol, trow, ttw, tth = 4, 7, 270, 152
else:
    tcol, trow, ttw, tth = 5, 5, 384, 216
ty0 = (SH - trow * tth) // 2
tut_html = [f'<div id="tg" style="position:absolute;inset:0;z-index:8;background:#0a0a0d;opacity:0">']
_dur = round(TB1 - TG0, 2)
for _r in range(trow):
    for _c in range(tcol):
        _k = _r * tcol + _c
        _id = f"tt{_k}"
        _img = "%02d" % ((_k * 3) % 11 + 1)
        _off = (_k * 17) % 90
        _pos = f"{(_off % 10) * 100 / 9:.2f}% {(_off // 10) * 100 / 8:.2f}%"
        tut_html.append(f'<div id="{_id}" style="position:absolute;left:{_c*ttw+2}px;top:{ty0+_r*tth+2}px;width:{ttw-4}px;height:{tth-4}px;border-radius:7px;opacity:0;'
                        f'background-image:url(assets/spr3/s{_img}.jpg);background-size:1000% 900%;background-position:{_pos}"></div>')
        _dist = abs(_c - (tcol - 1) / 2) + abs(_r - (trow - 1) / 2)
        tl.append(f'tl.fromTo("#{_id}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.22,ease:"power3.out"}},{round(TG0+0.06*_dist,2)});')
        tl.append(f'(function(){{var o={{f:{_off}}},el=document.getElementById("{_id}");tl.to(o,{{f:{_off + int(_dur*10)},duration:{_dur},ease:"none",onUpdate:function(){{var i=Math.floor(o.f)%90;el.style.backgroundPosition=((i%10)*100/9)+"% "+(Math.floor(i/10)*100/8)+"%";}}}},{TG0});}})();')
tut_html.append('</div>')
_ls = 540 if SQ else 620
tut_html.append(f'<div id="tlogo" style="position:absolute;left:{SW//2-_ls//2}px;top:{SH//2-_ls//2}px;width:{_ls}px;height:{_ls}px;z-index:9;opacity:0;border-radius:40px;background:#0a0a0d;border:2px solid rgba(124,255,61,.55);box-shadow:0 0 90px rgba(124,255,61,.28),0 30px 80px rgba(0,0,0,.6);overflow:hidden"><img src="assets/logo.png" style="position:absolute;left:0;top:0;width:100%;height:100%"></div>')
tl.append(f'tl.fromTo("#tg",{{opacity:0}},{{opacity:1,duration:.1}},{TG0});')
tl.append(f'tl.fromTo("#tg",{{scale:1}},{{scale:1.04,duration:{_dur},ease:"none"}},{TG0});')
tl.append(f'tl.set("#tg",{{opacity:0}},{TB1});')
tl.append(f'tl.fromTo("#tlogo",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.7)"}},{round(TG0+0.35,2)});')
tl.append(f'tl.set("#tlogo",{{opacity:0}},{TB1});')

# ---- C stages ---------------------------------------------------------------
c_html = []
for cid, s, e, lst in C_STAGES:
    c_html.append(clip("stageC", s, e, words_html(cid, lst, "C"), "z-index:11",
                       'data-layout-allow-overflow data-layout-allow-overlap'))

TRIPT = """
.pg{width:100%;height:100%;padding-top:0;align-items:center}
.prow{flex-wrap:wrap;width:618px;justify-content:center;gap:22px}
.prow.one{zoom:1.9;width:auto}.prow.one .pcard{margin-top:0}
.row.g50{flex-direction:column;gap:30px}.eq{font-size:70px}
.meter{display:grid;grid-template-columns:1fr auto;align-items:end;row-gap:16px;column-gap:20px;width:100%}
.ml{width:auto;font-size:54px}.mp{width:auto;font-size:80px}.mb{grid-column:1/3;grid-row:2;height:110px;border-radius:55px;flex:none}.mb i{border-radius:55px}
.col.g40[style*="1000px"]{width:900px!important;gap:70px}.lab{font-size:44px}
.cal-days{flex-wrap:wrap;width:728px;justify-content:center}.day{width:170px;height:170px}.ctrack{width:728px;height:14px}
.tri{flex-direction:column;width:620px;height:1330px;gap:10px}.tp{height:430px}
.grid4{grid-template-columns:800px}.role.wide{grid-column:auto}
.role.huge{max-width:900px;padding:60px 50px}
""" if PT else ""
CSS = f'''
html,body{{margin:0;background:#000}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;font-family:"Inter",sans-serif;background:#000}}
.layer,.stageB,.stageC,.wallA,.cut,.base{{position:absolute;inset:0}}
video.base,video.cut,video.desk{{position:absolute;left:{VL}px;top:0;width:{int(1920*KV)}px;height:{SH}px}}
.wall{{position:absolute;inset:0;perspective:1500px;perspective-origin:50% 50%}}
.ring{{position:absolute;left:{SW//2}px;top:{SH//2}px;width:0;height:0;transform-style:preserve-3d}}
.mcol{{position:absolute}} .mcard{{position:absolute;left:0;border-radius:18px;background-repeat:no-repeat;box-shadow:0 18px 40px rgba(0,0,0,.45)}}
.a2w .wA .wi{{text-shadow:0 8px 0 rgba(0,0,0,.5),0 0 60px rgba(0,0,0,.45);color:#FFE600}}
.ocard{{position:absolute;left:-260px;top:-462px;width:520px;height:925px;border-radius:34px;background-size:cover;background-position:center;border:1px solid rgba(255,255,255,.2);box-shadow:0 40px 80px rgba(0,0,0,.4);backface-visibility:hidden}}
.wcard{{position:absolute;width:330px;height:587px;border-radius:26px;background-size:cover;background-position:center;
  border:1px solid rgba(255,255,255,.18);box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.wd{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.wA{{align-items:flex-start;padding-top:{AWP}px}}
.wA .wi{{color:#fff;font-weight:800;letter-spacing:-.045em;line-height:1;white-space:nowrap;text-shadow:0 0 46px rgba(255,255,255,.38)}}
.stageB{{background:#FEFEFE}}
.wB{{align-items:flex-start;padding-top:{BWP}px}}
.wB .wi{{color:{BLUE_WORD};font-weight:800;letter-spacing:-.035em;line-height:1;white-space:nowrap;text-shadow:0 0 34px rgba(31,31,230,.35)}}
.band{{position:absolute;left:-20px;right:-20px;top:{BT}px;height:{SH-BT}px;background:#0a0a0d;box-shadow:0 -14px 40px rgba(20,20,60,.16);display:flex;align-items:center;justify-content:center;overflow:hidden}}
.ui{{zoom:1.5;display:flex;align-items:center;justify-content:center;width:100%;height:100%;color:#fff}}
.stageC{{background:{BLUE_STAGE}}}
.wC .wi{{color:#fff;font-weight:800;letter-spacing:-.045em;line-height:1;white-space:nowrap;text-shadow:0 0 50px rgba(255,255,255,.55)}}
/* pricing remake */
.pg{{width:1260px;height:508px;overflow:hidden;background:#FAF9F5;display:flex;justify-content:center;padding-top:26px;box-sizing:border-box;border-radius:0}}
.prow{{display:flex;gap:22px;align-items:flex-start}} .prow.one{{justify-content:center}} .prow.one{{zoom:1.35}} .prow.one .pcard{{margin-top:-110px;height:auto;min-height:560px;padding-bottom:12px}}
.pcard{{width:298px;height:560px;background:#fff;border:1px solid #ebe9df;border-radius:22px;padding:28px 28px;box-sizing:border-box;color:#1a1a1a;text-align:left;font-family:"Inter",sans-serif}}
.pcard.pro{{border:2px solid #2323e8;box-shadow:0 0 0 6px rgba(35,35,232,.12)}}
.pcard h3{{margin:14px 0 2px;font-family:"EB Garamond","Playfair Display",serif;font-weight:500;font-size:40px;letter-spacing:-.01em}}
.ptag{{font-size:17px;color:#444}} .pprice{{margin-top:18px;font-size:27px;font-weight:700}} .pnote{{font-size:12px;color:#555;line-height:1.35;height:34px;margin-top:6px}}
.pnote u{{text-decoration-color:#2323e8;text-decoration-thickness:2px}}
.pbtn{{margin-top:14px;background:#141414;color:#fff;border-radius:9px;text-align:center;padding:11px 0;font-size:16px;font-weight:500}}
.plist{{margin-top:18px;border-top:1px solid #ebe9df;padding-top:14px}} .pli{{font-size:15px;color:#333;margin:0 0 12px;padding-left:24px;position:relative;line-height:1.3}}
.pli:before{{content:"✓";position:absolute;left:0;color:#222}} .pli.hl{{background:#eef0ff;border-radius:8px;padding:8px 10px 8px 30px}} .pli.hl:before{{left:9px;top:8px}}
/* video / website / app panels */
.ui.nz{{zoom:1}} .tri{{display:flex;gap:40px;width:1800px;height:700px;align-items:center;justify-content:center}}
.tp{{position:relative;width:560px;height:480px}}
.fr{{position:absolute;top:40px;left:0;width:170px;height:302px;border-radius:18px;background-size:cover;background-position:center;border:1px solid rgba(255,255,255,.2);box-shadow:0 20px 40px rgba(0,0,0,.5)}}
.fr:nth-child(2){{left:190px;top:100px;width:180px;height:320px}} .fr:nth-child(3){{left:390px;top:40px}}
.br{{position:absolute;width:420px;height:262px;border-radius:14px;background-size:cover;background-position:top;border:1px solid rgba(255,255,255,.2);box-shadow:0 20px 40px rgba(0,0,0,.5)}}
.b1{{left:0;top:30px}} .b2{{left:130px;top:190px}} .b3{{left:0;top:40px;width:400px;height:250px}}
.ph{{position:absolute;width:150px;height:324px;border-radius:24px;background-size:cover;background-position:top;border:2px solid #3a3a46;box-shadow:0 20px 40px rgba(0,0,0,.5)}}
.p1{{left:290px;top:70px}} .p2{{left:410px;top:130px}}
/* ui bits */
.row{{display:flex;align-items:center;justify-content:center}} .col{{display:flex;flex-direction:column;align-items:center;justify-content:center}}
.g16{{gap:16px}}.g26{{gap:26px}}.g30{{gap:30px}}.g40{{gap:40px}}.g50{{gap:50px}}.g60{{gap:60px}}
.card{{border-radius:28px;padding:34px 44px;min-width:300px;background:#15161c;border:1px solid #2a2c36;text-align:left}}
.card h4{{margin:0 0 8px;font-size:30px;font-weight:700;color:#aab}} .card b{{font-size:78px;font-weight:800;letter-spacing:-.03em}} .card b small{{font-size:28px;font-weight:600;color:#aab}}
.card p{{margin:10px 0 0;font-size:24px;color:#99a}}
.card.hot{{background:#14173a;border-color:#3b45ff}} .card.hot h4{{color:#9aa4ff}}
.card.big{{min-width:420px;text-align:center}} .card.big h4{{font-size:84px;font-weight:800;color:#fff;margin:0}}
.chip{{display:inline-block;margin-top:18px;padding:10px 22px;border-radius:99px;background:#3b45ff;font-size:24px;font-weight:700}}
.eq{{font-size:90px;font-weight:700;color:#667}}
.lab{{font-size:34px;font-weight:600;color:#cfd2ff;letter-spacing:-.01em}} .warn{{font-size:38px;font-weight:700;color:#ff8a8a}}
.meter{{display:flex;align-items:center;gap:34px;width:100%}} .ml{{width:270px;font-size:36px;font-weight:800;letter-spacing:.04em;color:#cfd2ff}}
.mb{{flex:1;height:58px;border-radius:29px;background:#1b1d27;overflow:hidden;border:1px solid #2c2f3c}} .mb i{{display:block;height:100%;border-radius:29px}}
.mp{{width:140px;font-size:44px;font-weight:800;text-align:right}}
.bat{{display:flex;align-items:center}} .batb{{width:760px;height:260px;border:12px solid #fff;border-radius:44px;padding:14px;box-sizing:border-box}}
.batb i{{display:block;height:100%;background:#4d6bff;border-radius:26px}} .batn{{width:26px;height:110px;background:#fff;border-radius:0 12px 12px 0;margin-left:4px}}
.big100{{font-size:62px;font-weight:800;letter-spacing:-.03em}}
.day{{width:150px;height:150px;border-radius:30px;background:#15161c;border:1px solid #2a2c36;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;color:#778}}
.day.on{{background:#3b45ff;border-color:#3b45ff;color:#fff}}
.tile{{width:290px;text-align:center;padding:30px}} .tile h4{{font-size:42px;color:#fff;margin-bottom:22px}}
.ico{{height:200px;border-radius:20px;background:#0e1030;border:1px solid #2c3270}}
.ico.v{{background:linear-gradient(90deg,#0e1030 0 20%,#3b45ff 20% 26%,#0e1030 26% 100%)}}
.ico.w{{background:linear-gradient(#1b2060 0 22%,#0e1030 22%)}} .ico.a{{width:120px;margin:0 auto;border-radius:30px;background:#0e1030}}
.grid4{{display:grid;grid-template-columns:repeat(2,560px);gap:28px}}
.role{{padding:44px 20px;border-radius:26px;background:#15161c;border:1px solid #2a2c36;font-size:46px;font-weight:800;text-align:center}}
.role.warn2{{border-color:#ff5b5b;color:#ff9a9a}} .role.wide{{grid-column:1/3}} .role.huge{{font-size:72px;padding:70px 90px}}
.vchip{{position:absolute;left:50%;top:-60px;margin-left:-45px;width:90px;height:160px;border-radius:14px;background-size:cover;background-position:center;opacity:0;border:2px solid #fff}}
.mini{{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:16px;width:320px}} .mv{{width:50px;height:88px;border-radius:8px;background-size:cover;background-position:center;opacity:0;border:1px solid rgba(255,255,255,.25)}}
.ctrack{{width:1100px;height:10px;border-radius:5px;background:#1b1d27;overflow:hidden}} .ctrack i{{display:block;width:0;height:100%;background:#4d6bff}}
.ring{{display:inline-block}}
{TRIPT}
'''

html_doc = f'''<!DOCTYPE html>
<html lang="ms"><head><meta charset="utf-8"><title>Solid Page landscape</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{RW}" data-height="{RH}"><div id="stage" style="position:absolute;left:0;top:0;width:{SW}px;height:{SH}px;transform:scale(1.3333333);transform-origin:0 0;overflow:hidden">
  <video id="presenter" class="clip base" src="assets/presenter1440.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-has-audio="true" playsinline style="z-index:1"></video>
  {"".join(a_html)}
  <video id="cutout" class="clip cut" src="assets/cutout1440_clean.webm" data-start="0" data-duration="{DUR}" data-media-start="0" muted playsinline style="z-index:4"></video>
  <video id="desk" class="clip desk" src="assets/presenter1440.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" muted playsinline style="z-index:5;clip-path:{DESKPOLY}"></video>
  {"".join(tut_html)}
  {"".join(b_html)}
  {"".join(c_html)}
</div></div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
{chr(10).join(tl)}
window.__timelines["main"] = tl;
</script></body></html>'''

os.makedirs(os.path.join(ROOT, OUTDIR), exist_ok=True)
open(os.path.join(ROOT, OUTDIR, "index.html"), "w").write(html_doc)
print("wrote", len(html_doc), "bytes;", len(tl), "tweens")
