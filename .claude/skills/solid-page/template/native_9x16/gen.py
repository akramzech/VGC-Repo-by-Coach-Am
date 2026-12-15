#!/usr/bin/env python3
"""Generates hf/index.html for a Solid Page native 9:16 ad (stage 1080x1920 -> 1440x2560, 30 fps).
Worked example: an 80 s native 9:16 talking-head ad. Style DNA (same as the landscape template):
A = presenter + wall + words behind head, B = white top + dark band + one blue word, C = solid #0100FD + white word.
DUR, the window map, the word lists, the eye point and every ui_* graphic belong to the worked example:
re-script all of them for each new video (graphics are always invented from the new script).
Run:  python3 src/gen.py      (writes hf/index.html and src/windows.json, which mix.py reads)
"""
import os, html, wave, array, math, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SW, SH, RW, RH = 1080, 1920, 1440, 2560
DUR = 79.85
BT = 560                      # dark band top
BWP, AWP = 290, 330           # blue word padding-top, head-word padding-top
EX, EY = 554, 650             # eye point (zoom anchor) in stage units
BLUE_STAGE, BLUE_WORD = "#0100FD", "#1F1FE6"

# ---------------- voice-energy snap: word onsets -> real onsets (Whisper drifts 0.2-0.3 s) ----------------
_w = wave.open(os.path.join(ROOT, "src", "voice.wav")); _a = array.array("h", _w.readframes(_w.getnframes()))
_step = _w.getframerate() // 100
DB = [10 * math.log10(sum(x * x for x in _a[i:i + _step]) / _step + 1) for i in range(0, len(_a) - _step, _step)]
_cache = {}
def SN(t):
    k = round(t, 3)
    if k in _cache: return _cache[k]
    best, bi = 0, None
    for i in range(max(int((t - .20) * 100), 2), min(int((t + .20) * 100), len(DB) - 6)):
        rise = DB[i + 4] - DB[i]
        if rise > best and DB[i + 4] > 20: best, bi = rise, i
    r = round((bi + 2) / 100, 2) if bi is not None and best >= 10 else round(t, 2)
    _cache[k] = r
    return r

tl = []
def T(s): tl.append(s)
def clip(cls, s, e, body, style="", extra=""):
    return f'<div class="clip {cls}" data-start="{s}" data-duration="{round(e - s, 3)}" {extra} style="{style}">{body}</div>'
def J(tpl, **kw):
    for k, v in kw.items(): tpl = tpl.replace("@" + k, str(v))
    return tpl
def fi(sel, t, dur=.35, y=36, ease="power3.out"):
    T(f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{dur},ease:"{ease}"}},{round(t, 2)});')
def pop(sel, t, dur=.32):
    T(f'tl.fromTo("{sel}",{{opacity:0,scale:.55}},{{opacity:1,scale:1,duration:{dur},ease:"back.out(1.8)"}},{round(t, 2)});')
def counter(eid, frm, to, t, dur, suffix=" klip", ease="power2.out"):
    T(J('(function(){var o={v:@f},el=document.getElementById("@id");tl.to(o,{v:@t,duration:@d,ease:"@e",onUpdate:function(){el.textContent=Math.round(o.v).toLocaleString("en-US")+"@s";}},@at);})();',
        f=frm, id=eid, t=to, d=dur, e=ease, s=suffix, at=round(t, 2)))
def sprite(eid, off, t0, dur):
    T(J('(function(){var o={f:@o},el=document.getElementById("@id");tl.to(o,{f:@o2,duration:@d,ease:"none",onUpdate:function(){var i=Math.floor(o.f)%90;el.style.backgroundPosition=((i%10)*100/9)+"% "+(Math.floor(i/10)*100/8)+"%";}},@t);})();',
        o=off, id=eid, o2=off + int(dur * 10), d=round(dur, 2), t=round(t0, 2)))
def spos(off): return f"{(off % 10) * 100 / 9:.2f}% {(off // 10) * 100 / 8:.2f}%"
def typing(eid, text, t0, dur):
    T(J('(function(){var o={n:0},el=document.getElementById("@id"),s=@txt;tl.to(o,{n:s.length,duration:@d,ease:"none",onUpdate:function(){el.textContent=s.slice(0,Math.round(o.n));}},@t);})();',
        id=eid, txt=json.dumps(text), d=dur, t=round(t0, 2)))

# ---------------- word beats: (text, nominal start[, size]) ; window end given separately ----------------
def words_html(prefix, lst, wend, kind, wstart=0.0):
    out = []; out_prev = []
    for i, w in enumerate(lst):
        text, s0 = w[0], w[1]
        s = max(SN(s0), wstart)
        if out_prev and s < out_prev[-1] + .18: s = max(s0, out_prev[-1] + .18)
        out_prev.append(s)
        e = max(SN(lst[i + 1][1]), wstart + .2) if i + 1 < len(lst) else wend
        if e <= s + .15: e = s + .3
        n = len(text)
        size = w[2] if len(w) > 2 else (min(250, int((SW - 200) / (0.55 * max(n, 3)))) if kind == "A" else
                                       min(118, int((SW - 120) / (0.58 * max(n, 3)))) if kind == "B" else
                                       min(320, int((SW - 160) / (0.55 * max(n, 3)))))
        wid = f"{prefix}w{i}"
        out.append(clip(f"wd w{kind}", s, round(e, 2), f'<span id="{wid}" class="wi" style="font-size:{size}px">{html.escape(text)}</span>',
                        extra="data-layout-allow-overflow data-layout-allow-overlap"))
        if kind == "A":
            T(f'tl.fromTo("#{wid}",{{opacity:0,scale:.9,y:24,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:.16,ease:"power2.out"}},{s});')
        elif kind == "B":
            T(f'tl.fromTo("#{wid}",{{opacity:0,x:-70,filter:"blur(14px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:.2,ease:"power3.out"}},{s});')
        else:
            T(f'tl.fromTo("#{wid}",{{opacity:0,x:-120,filter:"blur(22px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:.22,ease:"power3.out"}},{s});')
    return "\n".join(out)

# ---------------- window map (nominal word-start times; snapped) ----------------
P = SN
W = {}  # name -> (start, end)
order = [("A1", 0.0), ("B1", 4.57), ("C1", 8.04), ("A2", 9.87), ("B2", 11.40), ("B3", 19.59), ("A3", 24.70), ("B4", 28.79),
         ("B5", 32.45), ("A4", 35.99), ("B6", 41.52), ("B7", 43.31), ("A5", 48.42), ("B8", 51.00), ("A6", 54.40), ("B9", 57.20),
         ("B10", 59.63), ("A7", 64.00), ("T", 65.61), ("B11", 67.42), ("B12", 70.62), ("A8", 74.39), ("END", DUR)]
bounds = [0.0 if n == "A1" else (DUR if n == "END" else P(t)) for n, t in order]
for i, (n, _) in enumerate(order[:-1]): W[n] = (bounds[i], bounds[i + 1])

A_WORDS = {
    "A1": ("plain", [("footage", .91), ("banyak", 1.31), ("gila", 1.70), ("handphone", 2.56), ("harddisk", 3.85)]),
    "A2": ("marq", [("semua tahu", 10.11)]),
    "A3": ("orbit", [("banyak footage", 25.24), ("belajar", 26.69), ("claude ai", 27.27)]),
    "A4": ("marq", [("pengalaman", 37.91), ("pun boleh", 38.80), ("powerful", 40.28)]),
    "A5": ("orbit", [("semua konten", 48.59)]),
    "A6": ("marq", [("jangan lambat", 54.43), ("teknologi laju", 55.53)]),
    "A7": ("orbit", [("belajar mana?", 64.65)]),
    "A8": ("marq", [("grup support", 74.62), ("website", 75.65), ("feedback", 76.61), ("modul", 77.31), ("register", 79.00, 200)]),
}
B_WORDS = {
    "B1": [("google drive", 4.83), ("bersepah", 5.51), ("footage", 6.52)],
    "B2": [("capcut", 11.53), ("premiere", 12.09), ("davinci", 12.94), ("sosial media", 14.37), ("subtitle", 16.33), ("b-roll", 17.72), ("animation", 18.91)],
    "B3": [("3-4 hari", 20.25), ("satu konten", 21.10), ("heavy editing", 23.57)],
    "B4": [("manual", 29.63), ("keyframe", 30.72), ("by keyframe", 31.44)],
    "B5": [("claude", 32.45), ("selesaikan", 33.07), ("arahan", 34.47)],
    "B6": [("claude", 41.85), ("selesaikan", 42.53)],
    "B7": [("font", 43.77), ("color grading", 44.17), ("composition", 45.12), ("zoom in", 46.09), ("zoom out", 46.61), ("potong", 47.20)],
    "B8": [("fokus", 51.24), ("storytelling", 51.58), ("kualiti", 52.98), ("konten", 53.78)],
    "B9": [("sentimental", 57.32), ("seni sendiri", 58.19)],
    "B10": [("masukkan", 61.16), ("claude", 61.86), ("sop", 63.13)],
    "B11": [("chatgpt", 67.42), ("claude", 68.59), ("dua-dua", 70.31)],
    "B12": [("laptop", 71.52), ("handphone", 72.28), ("ipad", 72.98), ("tablet", 73.40)],
}
C_WORDS = {"C1": [("tak ada", 8.04), ("masa", 8.90)]}

# ---------------- A windows ----------------
ORBIT_R = 1100
ORBIT_COLS = [-50, -27, 27, 50]
_im = [["07", "12", "17", "04"], ["03", "08", "23", "22"], ["18", "19", "14", "10"]]
a_html = []
for k, (aid, (sty, lst)) in enumerate(A_WORDS.items()):
    s_, e_ = W[aid]
    dur_ = round(e_ - s_, 2)
    if sty == "plain":   # hook: no wall behind the presenter, only the words behind the head
        a_html.append(f'<div class="layer" style="z-index:3">{words_html(aid, lst, e_, "A", s_)}</div>')
        continue
    if sty == "marq":
        ncol, nrow = 2, 5
        cw = SW // ncol; ch = int((cw - 8) * 9 / 16)
        top0 = -int((nrow * ch + (nrow - 1) * 8 - SH) / 2)
        cols = []
        ids = ["%02d" % n for n in ((1, 5, 9, 3, 7, 11, 2, 6, 10, 4, 8, 1)[(k * 3) % 12:] + (1, 5, 9, 3, 7, 11, 2, 6, 10, 4, 8, 1)[:(k * 3) % 12])]
        for c in range(ncol):
            cs = []
            for r in range(nrow):
                cid = f"a{k}m{c}_{r}"; img = ids[(c * nrow + r) % 12]; off = (c * 31 + r * 17 + k * 7) % 90
                cs.append(f'<div id="{cid}" class="mcard" style="top:{r*(ch+8)}px;width:{cw-8}px;height:{ch}px;background-image:url(assets/spr3/s{img}.jpg);background-size:1000% 900%;background-position:{spos(off)}"></div>')
                sprite(cid, off, s_, dur_)
            cols.append(f'<div id="a{k}c{c}" class="mcol" style="left:{c*cw+4}px;top:{top0}px;width:{cw-8}px">{"".join(cs)}</div>')
            d = 165 * (1 if c % 2 == 0 else -1)
            T(f'tl.fromTo("#a{k}c{c}",{{y:{-d}}},{{y:{d},duration:{dur_},ease:"none"}},{s_});')
            T(f'tl.fromTo("#a{k}c{c}",{{opacity:0}},{{opacity:1,duration:.35,ease:"power2.out"}},{round(s_+0.06*c,2)});')
        a_html.append(clip("wallA", s_, e_, f'<div class="wall" style="perspective:none">{"".join(cols)}</div>', "z-index:2;background:#0b0b0f"))
        a_html.append(f'<div class="layer a2w" style="z-index:3">{words_html(aid, lst, e_, "A", s_)}</div>')
    else:
        cards = []; kk = 0
        for r in (-1, 0, 1):
            for ci, th in enumerate(ORBIT_COLS):
                cid = f"a{k}o{kk}"; img = _im[r + 1][ci]; off = (kk * 13 + k * 5) % 90
                cards.append(f'<div id="{cid}" class="ocard" style="background-image:url(assets/spr2/s{img}.jpg);background-size:1000% 900%;background-position:{spos(off)};'
                             f'transform:translateY({r*960}px) rotateY({th + (6 if k % 4 == 2 else 0)}deg) translateZ(-{ORBIT_R}px)"></div>')
                sprite(cid, off, s_, dur_)
                T(f'tl.fromTo("#{cid}",{{opacity:0}},{{opacity:.96,duration:.5,ease:"power2.out"}},{round(s_+0.2+0.06*kk,2)});')
                kk += 1
        a_html.append(clip("wallA", s_, e_, f'<div class="wall"><div id="a{k}ring" class="ring">{"".join(cards)}</div></div>', "z-index:2"))
        T(f'tl.fromTo("#a{k}ring",{{rotationY:-3}},{{rotationY:3,duration:{dur_},ease:"none"}},{s_});')
        a_html.append(f'<div class="layer" style="z-index:3">{words_html(aid, lst, e_, "A", s_)}</div>')

# ---------------- B graphics (each returns band inner html; tweens use absolute times) ----------------
def ico_phone():
    return '<svg viewBox="0 0 80 120" width="86" height="130" fill="none" stroke="#fff" stroke-width="5"><rect x="12" y="6" width="56" height="108" rx="12"/><path d="M34 100h12" stroke-linecap="round"/></svg>'
def ico_hdd():
    return '<svg viewBox="0 0 140 100" width="150" height="107" fill="none" stroke="#fff" stroke-width="5"><rect x="8" y="14" width="124" height="72" rx="12"/><circle cx="48" cy="50" r="18"/><circle cx="48" cy="50" r="4" fill="#fff"/><circle cx="112" cy="68" r="4" fill="#fff"/></svg>'
def ico_laptop():
    return '<svg viewBox="0 0 160 110" width="220" height="151" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"><rect x="26" y="10" width="108" height="68" rx="8"/><path d="M8 96h144l-12-18H20z"/></svg>'
def ico_tablet(land=False):
    return ('<svg viewBox="0 0 140 110" width="220" height="173" fill="none" stroke="#fff" stroke-width="5"><rect x="8" y="12" width="124" height="86" rx="12"/><circle cx="124" cy="55" r="3" fill="#fff"/></svg>' if land else
            '<svg viewBox="0 0 110 140" width="173" height="220" fill="none" stroke="#fff" stroke-width="5"><rect x="12" y="8" width="86" height="124" rx="12"/><circle cx="55" cy="124" r="3" fill="#fff"/></svg>')

THUMBS = ["03", "04", "07", "08", "12", "17", "18", "22", "23"]
UI = {}; UI_TIMES = {}

# ---- B1 storage piles ----
def ui_store(s, e):
    rows = [("st0", "HANDPHONE", ico_phone(), 1284, s + .05), ("st1", "HARDDISK", ico_hdd(), 3906, s + .20), ("st2", "GOOGLE DRIVE", '<img src="assets/logos/gdrive.png" style="width:128px">', 5412, P(4.83))]
    h = ['<div class="col g40" style="width:940px">']
    for i, (sid, name, ic, n, t) in enumerate(rows):
        th = "".join(f'<i id="{sid}t{j}" class="th" style="background-image:url(assets/wall{THUMBS[(i*3+j)%9]}.jpg)"></i>' for j in range(9))
        h.append(f'<div id="{sid}" class="scard"><div class="sico">{ic}</div><div class="sbody"><div class="sname">{name}</div><div class="snum" id="{sid}n">0 klip</div><div class="sthumbs">{th}</div></div></div>')
        fi(f"#{sid}", t, .38, 60); counter(f"{sid}n", 0, n, t + .1, max(e - t - .6, 1.5))
        for j in range(9): pop(f"#{sid}t{j}", t + .3 + .22 * j, .22)
    h.append('</div>')
    return "".join(h)

# ---- B2 apps + tasks ----
def ui_apps(s, e):
    apps = [("capcut", "CapCut.png", 11.53), ("prem", "premiere.png", 12.36), ("dav", "davinci.png", 12.94)]
    h = ['<div class="col g40" style="width:960px;height:1200px;justify-content:flex-start;padding-top:170px">',
         '<div class="row g40">']
    for i, (aid, f, t) in enumerate(apps):
        h.append(f'<img id="{aid}" class="applogo" src="assets/logos/{f}">'); pop(f"#{aid}", P(t) - .05, .38)
    h.append('</div><div class="cap" id="appcap">edit konten sosial media, mesti ada:</div>')
    fi("#appcap", P(14.37), .4, 20)
    tasks = [("tk0", "SUBTITLE", 16.33), ("tk1", "B-ROLL", 17.72), ("tk2", "ANIMATION", 18.91)]
    for i, (tid, name, t) in enumerate(tasks):
        h.append(f'<div id="{tid}" class="task"><div class="tname">{name}</div><div class="tbar"><i id="{tid}f"></i></div><div class="tclk" id="{tid}c">belum siap</div></div>')
        fi(f"#{tid}", P(t), .35, 40)
        T(f'tl.fromTo("#{tid}f",{{width:"0%"}},{{width:"{58 + i*9}%",duration:{round(e - P(t) - .2, 2)},ease:"power1.out"}},{P(t)});')
    h.append('</div>')
    return "".join(h)

# ---- B3 days ----
def ui_days(s, e):
    h = ['<div class="col g30" style="width:940px"><div class="dgrid">']
    for i in range(4):
        h.append(f'<div id="dd{i}" class="dcard"><div class="dtag">HARI</div><div class="dnum">{i+1}</div><div class="dbar"><i id="dd{i}f"></i></div></div>')
        fi(f"#dd{i}", s + .15 + .22 * i, .3, 40)
        T(f'tl.fromTo("#dd{i}f",{{width:"0%"}},{{width:"100%",duration:.55,ease:"power1.inOut"}},{round(P(20.25) + .5 * i, 2)});')
        T(f'tl.to("#dd{i}",{{backgroundColor:"#1a1d52",borderColor:"#3b45ff",duration:.2}},{round(P(20.25) + .5 * i + .55, 2)});')
    h.append('</div><div class="row g40" id="oneRow" style="margin-top:20px"><div class="vcard" id="vcd" style="background-image:url(assets/spr2/s08.jpg);background-size:1000% 900%;background-position:' + spos(5) + '"></div><div class="col" style="align-items:flex-start;gap:8px"><div class="eqt">= 1 konten</div><div class="eqs" id="heavy">heavy editing</div></div></div></div>')
    sprite("vcd", 5, P(21.10), 3.4)
    pop("#oneRow", P(21.10), .4)
    T(f'tl.fromTo("#heavy",{{color:"#99a"}},{{color:"#ff6b6b",duration:.3}},{P(23.57)});')
    return "".join(h)

# ---- DaVinci-style timeline pieces ----
def tracks_html(prefix, ntrk=("V2", "V1", "A1", "A2"), w=1000):
    h = ['<div class="tlw" style="width:%dpx">' % w, '<div class="ruler">' + "".join(f'<span style="left:{i*100}px">{i*10}</span>' for i in range(10)) + '</div>']
    colors = {"V2": "#2f7f87", "V1": "#3d6fb0", "A1": "#3d8a5b", "A2": "#3d8a5b"}
    import random
    rnd = random.Random(7)
    for tr in ntrk:
        h.append(f'<div class="trk"><div class="tn">{tr}</div><div class="tc">')
        x = 6 + rnd.randint(0, 40)
        while x < w - 120:
            ww = rnd.randint(110, 230); ww = min(ww, w - 110 - x)
            wave = ('<div class="wvf"></div>' if tr.startswith("A") else "")
            h.append(f'<div class="clp" style="left:{x}px;width:{ww}px;background:{colors[tr]}">{wave}</div>')
            x += ww + 4
        h.append('</div></div>')
    h.append(f'<div id="{prefix}ph" class="phd"></div></div>')
    return "".join(h)

def ui_tl(s, e):
    h = ['<div class="col g30" style="width:1040px">', '<div class="win"><div class="wt">Timeline · Edit</div>', tracks_html("t4"), '</div>']
    import random
    rnd = random.Random(3)
    h.append('<div id="kfc" class="kfc">0 keyframe</div></div>')
    # diamonds over the tracks
    return "".join(h) + "<!--KF-->"

def ui_tl_post(s, e):
    """diamond keyframes pop on top of the clips, playhead sweeps"""
    import random
    rnd = random.Random(11)
    pts = []
    for i in range(34):
        x = 70 + rnd.randint(0, 900); y = 84 + (i % 4) * 150 + rnd.randint(-22, 22)
        pts.append((x, y))
    return pts

# ---- B4 ----
def ui_timeline(s, e):
    pts = ui_tl_post(s, e)
    dia = "".join(f'<i id="kf{i}" class="kfd" style="left:{x}px;top:{y}px"></i>' for i, (x, y) in enumerate(pts))
    body = ('<div class="col g30" style="width:1040px"><div class="win" style="position:relative"><div class="wt">Timeline · Edit</div>' + tracks_html("t4") +
            f'<div class="kfl">{dia}</div></div><div id="kfc" class="kfc">0 keyframe</div></div>')
    t0 = P(29.63)
    for i in range(len(pts)):
        pop(f"#kf{i}", t0 + 2.55 * (i / len(pts)) ** 1.1, .2)
    T(f'tl.fromTo("#t4ph",{{x:0}},{{x:930,duration:{round(e - s - .3, 2)},ease:"none"}},{s + .15});')
    counter("kfc", 0, 248, t0, e - t0 - .3, " keyframe", "power1.in")
    fi("#t4ph", s + .1, .2, 0)
    return body

# ---- B5 prompt ----
def ui_prompt(s, e):
    msg = "edit footage ni: subtitle, b-roll, animation, color grade. jadi video viral."
    body = ('<div class="col g40" style="width:960px"><div class="clglow" id="cl5"><img src="assets/logos/Claude.png" style="width:300px"></div>'
            '<div class="pbox"><div class="ptxt" id="ptxt"></div><div class="psend" id="psend">&#8593;</div></div>'
            '<div class="chk" id="ck5">' + "".join(f'<div id="ck5_{i}" class="ci"><b>&#10003;</b> {t}</div>' for i, t in enumerate(["subtitle", "b-roll", "animation", "color grade"])) + '</div></div>')
    pop("#cl5", s + .1, .45)
    T(f'tl.fromTo("#cl5",{{boxShadow:"0 0 0 rgba(224,120,86,0)"}},{{boxShadow:"0 0 110px rgba(224,120,86,.55)",duration:.8,yoyo:true,repeat:3,ease:"sine.inOut"}},{s + .2});')
    fi(".pbox", P(33.80), .35, 40)
    typing("ptxt", msg, P(34.0), 1.4)
    T(f'tl.fromTo("#psend",{{scale:1,backgroundColor:"#3a3a42"}},{{scale:1.2,backgroundColor:"#d97757",duration:.2,yoyo:true,repeat:1}},{round(P(35.72) - .1, 2)});')
    for i in range(4): fi(f"#ck5_{i}", P(34.9) + .22 * i if False else s + 2.0 + .3 * i, .25, 20)
    return body

# ---- B6 claude pulse ----
def ui_claude(s, e):
    body = ('<div class="col g40" style="position:relative;width:960px;height:900px"><div class="rg" id="rg0"></div><div class="rg" id="rg1"></div>'
            '<img id="cl6" src="assets/logos/Claude.png" style="width:420px;position:relative;z-index:2">'
            '<div class="row g30" style="flex-wrap:wrap;width:900px;position:relative;z-index:2">' + "".join(f'<div id="c6_{i}" class="chip6">&#10003; {t}</div>' for i, t in enumerate(["subtitle", "b-roll", "animation", "grade"])) + '</div></div>')
    pop("#cl6", s + .08, .45)
    for i in range(2):
        T(f'tl.fromTo("#rg{i}",{{scale:.5,opacity:.7}},{{scale:2.1,opacity:0,duration:1.1,repeat:1,ease:"power2.out"}},{round(s + .35 + .45 * i, 2)});')
    for i in range(4): fi(f"#c6_{i}", P(42.53) - .1 + .2 * i, .25, 20)
    return body

# ---- B7 DaVinci-look panels ----
FONTS = [("Inter", "Inter"), ("Poppins", "Poppins"), ("Anton", "Anton"), ("Playfair Display", "Playfair Display"), ("Archivo Black", "Archivo Black"), ("Montserrat", "Montserrat")]
def ui_resolve(s, e):
    rows = "".join(f'<div id="fr{i}" class="frow" style="font-family:\'{f}\'">{n}</div>' for i, (n, f) in enumerate(FONTS))
    p1 = ('<div id="pn1" class="win pn"><div class="wt">Inspector · Text+</div><div class="fbody"><div class="flist"><div id="fhl" class="fhl"></div>' + rows +
          '</div><div class="fprev"><div id="fpv" class="fpv">Aa Footage</div><div class="fsub" id="fnm">Inter</div></div></div></div>')
    wheels = "".join(f'<div class="wcol"><div class="wheel" id="wh{i}"><i id="pk{i}" class="puck"></i></div><div class="wl">{n}</div></div>' for i, n in enumerate(["LIFT", "GAMMA", "GAIN"]))
    import random
    rnd = random.Random(5)
    bars = ""
    for ch, col in enumerate(["#ff5a52", "#4fd36b", "#4f8dff"]):
        bars += f'<div class="pch">' + "".join(f'<i class="pb pb{ch}" style="height:{rnd.randint(40, 120)}px;background:{col}"></i>' for _ in range(24)) + '</div>'
    p2 = ('<div id="pn2" class="win pn"><div class="wt">Color · Primaries</div><div class="cbody"><div class="wheels">' + wheels + '</div><div class="crow"><div class="scope">' + bars +
          '</div><div id="cpv" class="cpv" style="background-image:url(assets/pv_frame.jpg);background-size:cover;background-position:center"></div></div></div></div>')
    p3 = ('<div id="pn3" class="win pn"><div class="wt">Edit · Viewer</div><div class="vbody"><div class="vwrap"><div id="vimg" class="vimg" style="background-image:url(assets/pv_frame.jpg);background-size:cover;background-position:center"></div>'
          '<div id="thirds" class="thirds"></div></div><div class="vright"><div class="vlab"><span id="zl0">composition · rule of thirds</span><span id="zl1">ZOOM IN · 125%</span><span id="zl2">ZOOM OUT · 100%</span><span id="zl3">CUT</span></div>'
          '<div class="mt"><div id="mc0" class="mclip"></div><div id="mc1" class="mclip"></div><div id="mph" class="mph"></div></div></div></div></div>')
    # tweens
    fi("#pn1", s + .05, .4, 50)
    for i, (n, f) in enumerate(FONTS):
        t = s + .25 + i * .14
        T(f'tl.set("#fpv",{{fontFamily:"{f}"}},{round(t, 2)});tl.set("#fnm",{{textContent:"{n}"}},{round(t, 2)});')
        T(f'tl.to("#fhl",{{y:{i*54},duration:.12,ease:"power2.out"}},{round(t - .05, 2)});')
    fi("#pn2", P(44.17) - .05, .4, 50)
    T(f'tl.to("#cpv",{{filter:"grayscale(0) saturate(1.35) contrast(1.12) sepia(.25)",duration:1.1,ease:"sine.inOut"}},{P(44.17) + .3});')
    T('tl.set("#cpv",{filter:"grayscale(1) contrast(.8) brightness(.85)"},0);')
    for i, (dx, dy) in enumerate([(-30, 22), (8, -26), (34, 14)]):
        T(f'tl.fromTo("#pk{i}",{{x:0,y:0}},{{x:{dx},y:{dy},duration:.9,ease:"sine.inOut",yoyo:true,repeat:1}},{round(P(44.17) + .15 * i, 2)});')
    T(f'tl.to(".pb0",{{scaleY:1.35,duration:.8,ease:"sine.inOut"}},{P(44.17) + .3});tl.to(".pb2",{{scaleY:.7,duration:.8,ease:"sine.inOut"}},{P(44.17) + .3});')
    fi("#pn3", P(45.12) - .05, .4, 50)
    T(f'tl.fromTo("#thirds",{{opacity:0}},{{opacity:1,duration:.3}},{P(45.12)});tl.to("#thirds",{{opacity:0,duration:.25}},{P(46.09) - .1});')
    T(f'tl.to("#vimg",{{scale:1.25,duration:.4,ease:"power2.inOut"}},{P(46.09)});tl.to("#vimg",{{scale:1,duration:.4,ease:"power2.inOut"}},{P(46.61)});')
    for i in range(4):
        a = [P(45.12), P(46.09), P(46.61), P(47.20)][i]; b = [P(46.09), P(46.61), P(47.20), e][i]
        T(f'tl.fromTo("#zl{i}",{{opacity:0}},{{opacity:1,duration:.12}},{round(a, 2)});tl.set("#zl{i}",{{opacity:0}},{round(b, 2)});')
    T(f'tl.fromTo("#mph",{{x:0}},{{x:300,duration:{round(P(47.62) - P(47.20), 2)},ease:"none"}},{P(47.20)});')
    T(f'tl.fromTo("#mc1",{{x:0,y:0}},{{x:26,y:10,duration:.2,ease:"back.out(2)"}},{P(47.62)});tl.fromTo("#mc0",{{x:0}},{{x:-12,duration:.2,ease:"back.out(2)"}},{P(47.62)});')
    return '<div class="col" style="gap:34px">' + p1 + p2 + p3 + '</div>'

# ---- B8 storytelling vs manual ----
def ui_story(s, e):
    man = "".join(f'<div class="mr">{t}</div>' for t in ["keyframe satu-satu", "trim klip", "tulis subtitle", "grade manual"])
    sto = "".join(f'<div class="sr">{t}</div>' for t in ["hook yang kuat", "cerita yang jelas", "emosi penonton"])
    body = ('<div class="col g40" style="width:940px"><div id="cm" class="scd man"><div class="sh">KERJA MANUAL</div>' + man + '</div>'
            '<div id="cs" class="scd sto"><div class="sh">STORYTELLING</div>' + sto + '<div class="qrow"><span>KUALITI</span><div class="qbar"><i id="qf"></i></div><b id="qn">0%</b></div></div></div>')
    fi("#cm", s + .1, .35, 40)
    T(f'tl.to("#cm",{{opacity:.35,scale:.94,duration:.5}},{P(51.24)});tl.to("#cm .mr",{{textDecoration:"line-through",color:"#667",duration:.2,stagger:.1}},{P(51.24)});')
    fi("#cs", P(51.58) - .1, .4, 50)
    T(f'tl.fromTo("#cs",{{boxShadow:"0 0 0 rgba(59,69,255,0)"}},{{boxShadow:"0 0 90px rgba(59,69,255,.55)",duration:.6}},{P(51.58)});')
    T(f'(function(){{var o={{v:0}};tl.to(o,{{v:100,duration:{round(e - P(52.98) - .15, 2)},ease:"power2.out",onUpdate:function(){{document.getElementById("qf").style.width=o.v+"%";document.getElementById("qn").textContent=Math.round(o.v)+"%";}}}},{P(52.98)});}})();')
    return body

# ---- B9 teknologi vs seni ----
def ui_tech(s, e):
    body = ('<div class="col g40" style="width:960px"><div class="lane"><div class="ln">TEKNOLOGI</div><div class="lt"><i id="lt1"></i><b id="lt1d">&#9654;</b></div></div>'
            '<div class="lane"><div class="ln">SENI SENDIRI</div><div class="lt"><i id="lt2"></i><b id="lt2d">&#9829;</b></div></div>'
            '<div class="cap" id="sent">sentimental = tinggal belakang</div></div>')
    T(f'tl.fromTo("#lt1",{{width:"4%"}},{{width:"96%",duration:{round(e - s - .2, 2)},ease:"power2.in"}},{s + .1});tl.fromTo("#lt1d",{{left:"4%"}},{{left:"96%",duration:{round(e - s - .2, 2)},ease:"power2.in"}},{s + .1});')
    T(f'tl.fromTo("#lt2",{{width:"4%"}},{{width:"16%",duration:{round(e - s - .2, 2)},ease:"power1.out"}},{s + .1});tl.fromTo("#lt2d",{{left:"4%"}},{{left:"16%",duration:{round(e - s - .2, 2)},ease:"power1.out"}},{s + .1});')
    T(f'tl.fromTo("#lt2d",{{scale:1}},{{scale:1.35,duration:.35,yoyo:true,repeat:5,ease:"sine.inOut"}},{P(57.32)});')
    fi("#sent", P(58.19), .35, 20)
    return body

# ---- B10 SOP ----
def ui_sop(s, e):
    chips = ["edit video", "subtitle", "b-roll", "animation"]
    av = [("A", "#3b45ff", 150, 250), ("B", "#d97757", 800, 250), ("C", "#2fa86d", 150, 1020), ("D", "#a050e0", 800, 1020)]
    body = ('<div style="position:relative;width:1000px;height:1240px">' +
            "".join(f'<div id="sc{i}" class="mchip" style="left:{20 if i % 2 == 0 else 640}px;top:{40 + i * 62}px">{t}</div>' for i, t in enumerate(chips)) +
            '<img id="hub" src="assets/logos/Claude.png" style="position:absolute;left:340px;top:480px;width:320px">'
            '<svg style="position:absolute;inset:0" width="1000" height="1240">' +
            "".join(f'<line id="ln{i}" x1="500" y1="640" x2="{x+55}" y2="{y+55}" stroke="#4d6bff" stroke-width="5" stroke-dasharray="700" stroke-dashoffset="700"/>' for i, (_, _, x, y) in enumerate(av)) + '</svg>' +
            "".join(f'<div id="av{i}" class="avt" style="left:{x}px;top:{y + (0 if y < 640 else 0)}px;background:{c}">{l}</div>' for i, (l, c, x, y) in enumerate(av)) +
            '<div id="sopl" class="sopl">SOP · satu arahan, semua tim</div></div>')
    for i in range(4):
        fi(f"#sc{i}", s + .1 + .12 * i, .25, 20)
        T(f'tl.to("#sc{i}",{{x:{(480 - (20 if i % 2 == 0 else 640)) - 110},y:{600 - (40 + i * 62)},scale:.3,opacity:0,duration:.4,ease:"power2.in"}},{round(P(61.16) + .12 * i, 2)});')
    pop("#hub", s + .05, .4)
    T(f'tl.fromTo("#hub",{{scale:1}},{{scale:1.12,duration:.25,yoyo:true,repeat:1}},{round(P(61.86), 2)});')
    for i in range(4):
        T(f'tl.to("#ln{i}",{{strokeDashoffset:0,duration:.45,ease:"power2.out"}},{round(P(63.13) + .08 * i, 2)});')
        pop(f"#av{i}", P(63.13) + .08 * i + .25, .3)
    fi("#sopl", P(63.13) + .3, .3, 20)
    return body

# ---- B11 chatgpt + claude ----
def ui_ai(s, e):
    body = ('<div class="col g40" style="width:960px"><div class="row g40"><div id="ai0" class="aitile"><img src="assets/logos/ChatGPT.png" style="width:300px"><div>ChatGPT</div><b id="ok0">&#10003;</b></div>'
            '<div id="ai1" class="aitile"><img src="assets/logos/Claude.png" style="width:300px"><div>Claude</div><b id="ok1">&#10003;</b></div></div>'
            '<div id="both" class="bigt">dua-dua boleh</div></div>')
    pop("#ai0", P(67.70) - .1, .4); pop("#ai1", P(68.59) - .1, .4)
    T(f'tl.fromTo("#ok0,#ok1",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,stagger:.12,ease:"back.out(2)"}},{P(70.31)});')
    fi("#both", P(70.31), .35, 30)
    return body

# ---- B12 devices ----
def ui_dev(s, e):
    items = [("d0", ico_laptop(), "LAPTOP", 71.52), ("d1", ico_phone(), "HANDPHONE", 72.28), ("d2", ico_tablet(False), "iPAD", 72.98), ("d3", ico_tablet(True), "TABLET", 73.40)]
    body = '<div class="dgrid2">' + "".join(f'<div id="{i}" class="dev"><div class="dic">{ic}</div><div class="dnm">{n}</div></div>' for i, ic, n, t in items) + '</div>'
    for i, ic, n, t in items: pop(f"#{i}", P(t) - .05, .38)
    return body

B_STAGES = [("B1", ui_store), ("B2", ui_apps), ("B3", ui_days), ("B4", ui_timeline), ("B5", ui_prompt), ("B6", ui_claude), ("B7", ui_resolve),
            ("B8", ui_story), ("B9", ui_tech), ("B10", ui_sop), ("B11", ui_ai), ("B12", ui_dev)]
b_html = []
for bid, fn in B_STAGES:
    s, e = W[bid]
    inner = fn(s, e)
    band = f'<div id="{bid}-band" class="band"><div class="ui">{inner}</div></div>'
    b_html.append(clip("stageB", s, e, band + words_html(bid, B_WORDS[bid], e, "B", s), "z-index:10", 'data-layout-allow-overflow data-layout-allow-overlap'))
    T(f'tl.fromTo("#{bid}-band",{{scale:.55,opacity:0,filter:"blur(12px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:.32,ease:"power3.out"}},{s});')
    T(f'tl.to("#{bid}-band",{{scale:1.03,duration:{max(round(e - s - .32, 2), .1)},ease:"none"}},{round(s + .32, 2)});')

c_html = []
for cid, lst in C_WORDS.items():
    s, e = W[cid]
    c_html.append(clip("stageC", s, e, words_html(cid, lst, e, "C", s), "z-index:11", 'data-layout-allow-overflow data-layout-allow-overlap'))

# ---------------- tutorial window T: many tutorials around the brand logo (assets/logo.png = the student's own logo) ----------------
TG0, TB1 = W["T"]
tcol, trow, ttw, tth = 3, 9, 360, 213
ty0 = (SH - trow * tth) // 2
tut = ['<div id="tg" style="position:absolute;inset:0;z-index:8;background:#0a0a0d;opacity:0">']
dur_t = round(TB1 - TG0, 2)
for r in range(trow):
    for c in range(tcol):
        k = r * tcol + c; tid = f"tt{k}"; img = "%02d" % ((k * 3) % 11 + 1); off = (k * 17) % 90
        tut.append(f'<div id="{tid}" style="position:absolute;left:{c*ttw+2}px;top:{ty0+r*tth+2}px;width:{ttw-4}px;height:{tth-4}px;border-radius:7px;opacity:0;background-image:url(assets/spr3/s{img}.jpg);background-size:1000% 900%;background-position:{spos(off)}"></div>')
        dist = abs(c - (tcol - 1) / 2) + abs(r - (trow - 1) / 2)
        T(f'tl.fromTo("#{tid}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.22,ease:"power3.out"}},{round(TG0 + .06 * dist, 2)});')
        sprite(tid, off, TG0, dur_t)
tut.append('</div>')
ls = 540
tut.append(f'<div id="tlogo" style="position:absolute;left:{SW//2-ls//2}px;top:{SH//2-ls//2}px;width:{ls}px;height:{ls}px;z-index:9;opacity:0;border-radius:40px;background:#0a0a0d;border:2px solid rgba(124,255,61,.55);box-shadow:0 0 90px rgba(124,255,61,.28),0 30px 80px rgba(0,0,0,.6);overflow:hidden"><img src="assets/logo.png" style="position:absolute;inset:0;width:100%;height:100%"></div>')
T(f'tl.fromTo("#tg",{{opacity:0}},{{opacity:1,duration:.1}},{TG0});tl.fromTo("#tg",{{scale:1}},{{scale:1.04,duration:{dur_t},ease:"none"}},{TG0});tl.set("#tg",{{opacity:0}},{TB1});')
T(f'tl.fromTo("#tlogo",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.7)"}},{round(TG0 + .35, 2)});tl.set("#tlogo",{{opacity:0}},{TB1});')

# ---------------- camera: zoom about the EYE POINT (eyes never move), emotion-driven ----------------
CAM = [(0, 1.00), (W["B1"][0], 1.12), (W["A2"][0], 1.17), (W["B2"][0], 1.15), (W["B3"][0], 1.05), (W["A3"][0], 1.16), (W["B4"][0], 1.00),
       (W["A4"][0], 1.00), (W["B6"][0], 1.14), (W["A5"][0], 1.10), (W["B8"][0], 1.14), (W["A6"][0], 1.18), (W["B9"][0], 1.22),
       (W["A7"][0], 1.06), (W["A8"][0], 1.06), (DUR, 1.13)]
for i in range(len(CAM) - 1):
    (t0, z0), (t1, z1) = CAM[i], CAM[i + 1]
    T(f'tl.fromTo("#camP,#camF",{{scale:{z0}}},{{scale:{z1},duration:{round(t1 - t0, 2)},ease:"sine.inOut"}},{round(t0, 2)});')

CSS = '''
html,body{margin:0;background:#000}
#root{position:relative;width:100%;height:100%;overflow:hidden;font-family:"Inter",sans-serif;background:#000}
.layer,.stageB,.stageC,.wallA{position:absolute;inset:0}
#camP,#camF{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:__EX__px __EY__px}
video.base,video.cut,video.desk{position:absolute;left:0;top:0;width:1080px;height:1920px}
.wall{position:absolute;inset:0;perspective:1500px;perspective-origin:50% 50%}
.ring{position:absolute;left:540px;top:960px;width:0;height:0;transform-style:preserve-3d}
.mcol{position:absolute} .mcard{position:absolute;left:0;border-radius:18px;background-repeat:no-repeat;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.a2w .wA .wi{text-shadow:0 8px 0 rgba(0,0,0,.5),0 0 60px rgba(0,0,0,.45);color:#FFE600}
.ocard{position:absolute;left:-260px;top:-462px;width:520px;height:925px;border-radius:34px;background-size:cover;background-position:center;border:1px solid rgba(255,255,255,.2);box-shadow:0 40px 80px rgba(0,0,0,.4);backface-visibility:hidden}
.wd{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.wA{align-items:flex-start;padding-top:__AWP__px}
.wA .wi{color:#fff;font-weight:800;letter-spacing:-.045em;line-height:1;white-space:nowrap;text-shadow:0 0 46px rgba(255,255,255,.38)}
.stageB{background:#fff}
.wB{align-items:flex-start;padding-top:__BWP__px}
.wB .wi{color:__BW__;font-weight:800;letter-spacing:-.035em;line-height:1;white-space:nowrap;text-shadow:0 0 34px rgba(31,31,230,.35)}
.band{position:absolute;left:-20px;right:-20px;top:__BT__px;height:__BH__px;background:#0c0c0e;box-shadow:0 -14px 40px rgba(20,20,60,.16);display:flex;align-items:center;justify-content:center;overflow:hidden}
.ui{display:flex;align-items:center;justify-content:center;width:1080px;height:100%;color:#fff}
.stageC{background:__BS__}
.wC .wi{color:#fff;font-weight:800;letter-spacing:-.045em;line-height:1;white-space:nowrap;text-shadow:0 0 50px rgba(255,255,255,.55)}
.row{display:flex;align-items:center;justify-content:center}.col{display:flex;flex-direction:column;align-items:center;justify-content:center}
.g30{gap:30px}.g40{gap:40px}
.cap{font-size:40px;font-weight:700;color:#cfd2ff;letter-spacing:-.01em;text-align:center}
/* B1 storage */
.scard{width:940px;height:330px;border-radius:30px;background:#15161c;border:1px solid #2a2c36;display:flex;align-items:center;gap:36px;padding:0 44px;box-sizing:border-box;opacity:0}
.sico{width:170px;display:flex;align-items:center;justify-content:center}.sbody{flex:1}.sname{font-size:30px;font-weight:800;letter-spacing:.06em;color:#9aa4ff}
.snum{font-size:92px;font-weight:800;letter-spacing:-.03em;line-height:1.05;margin:4px 0 14px}
.sthumbs{display:flex;gap:8px}.th{display:block;width:56px;height:90px;border-radius:8px;background-size:cover;background-position:center;border:1px solid rgba(255,255,255,.25);opacity:0}
/* B2 apps */
.applogo{width:250px;height:250px;border-radius:56px;opacity:0;box-shadow:0 20px 50px rgba(0,0,0,.5);object-fit:contain;background:transparent}
.task{width:940px;height:170px;border-radius:26px;background:#15161c;border:1px solid #2a2c36;display:flex;align-items:center;gap:34px;padding:0 40px;box-sizing:border-box;opacity:0}
.tname{width:260px;font-size:38px;font-weight:800;letter-spacing:.04em}.tbar{flex:1;height:42px;border-radius:21px;background:#1b1d27;overflow:hidden;border:1px solid #2c2f3c}
.tbar i{display:block;height:100%;width:0;background:#4d6bff;border-radius:21px}.tclk{font-size:26px;color:#ff8a8a;font-weight:700;width:170px;text-align:right}
/* B3 days */
.dgrid{display:grid;grid-template-columns:repeat(2,450px);gap:24px}.dcard{height:300px;border-radius:30px;background:#15161c;border:2px solid #2a2c36;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;opacity:0}
.dtag{font-size:32px;font-weight:800;letter-spacing:.12em;color:#9aa4ff}.dnum{font-size:150px;font-weight:800;line-height:1}.dbar{width:340px;height:18px;border-radius:9px;background:#1b1d27;overflow:hidden;margin-top:8px}.dbar i{display:block;width:0;height:100%;background:#4d6bff}
.vcard{width:200px;height:355px;border-radius:22px;background-repeat:no-repeat;border:2px solid #fff;box-shadow:0 20px 40px rgba(0,0,0,.5)}.eqt{font-size:86px;font-weight:800;letter-spacing:-.03em}.eqs{font-size:44px;font-weight:700;color:#99a}
#oneRow{opacity:0}
/* DaVinci-look windows */
.win{background:#232327;border:1px solid #3a3a41;border-radius:14px;box-shadow:0 24px 60px rgba(0,0,0,.55);overflow:hidden;color:#c9c9d1;font-family:"Inter",sans-serif}
.wt{height:46px;line-height:46px;padding:0 20px;font-size:21px;font-weight:600;background:#2c2c31;border-bottom:1px solid #3a3a41;letter-spacing:.03em;color:#aeaeb8}
.tlw{position:relative;margin:0;padding:10px 0 20px 0;background:#18181b}.ruler{position:relative;height:30px;margin-left:56px;border-bottom:1px solid #3a3a41}.ruler span{position:absolute;top:6px;font-size:15px;color:#7c7c86}
.trk{display:flex;height:150px;border-bottom:1px solid #2a2a30}.tn{width:56px;flex:none;background:#232327;display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:700;color:#8c8c96}
.tc{position:relative;flex:1;background:#1c1c20}.clp{position:absolute;top:12px;height:124px;border-radius:6px;border:1px solid rgba(255,255,255,.25);box-sizing:border-box}
.wvf{position:absolute;inset:30px 6px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.55) 0 3px,transparent 3px 7px);opacity:.6}
.phd{position:absolute;left:56px;top:10px;width:4px;height:640px;background:#ff4a3d;box-shadow:0 0 10px rgba(255,74,61,.8);opacity:0}
.kfl{position:absolute;left:56px;top:46px;right:0;bottom:0}
.kfd{position:absolute;width:20px;height:20px;background:#ffb020;transform:rotate(45deg);border:2px solid #fff;margin:-10px 0 0 -10px;opacity:0;border-radius:3px}
.kfc{font-size:84px;font-weight:800;color:#ffb020;letter-spacing:-.02em}
.pn{width:960px;height:410px}
.fbody{display:flex;height:364px}.flist{position:relative;width:340px;padding:20px 0;border-right:1px solid #3a3a41;background:#1c1c20}.fhl{position:absolute;left:0;right:0;top:20px;height:54px;background:#34507a;opacity:.9}
.frow{position:relative;height:54px;line-height:54px;padding-left:28px;font-size:30px;color:#e4e4ea}.fprev{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;background:#141416}
.fpv{font-size:96px;color:#fff;line-height:1.1;text-align:center;padding:0 14px}.fsub{font-size:24px;color:#8c8c96;font-weight:600}
.cbody{display:flex;flex-direction:column;height:364px;padding:14px 20px;gap:12px;box-sizing:border-box}.wheels{display:flex;justify-content:space-around}
.wcol{display:flex;flex-direction:column;align-items:center;gap:6px}.wl{font-size:17px;font-weight:700;letter-spacing:.14em;color:#9a9aa4}
.wheel{position:relative;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,#2a2a2f 0%,rgba(42,42,47,.15) 72%),conic-gradient(#ff3b30,#ffe600,#35e65a,#2fd7ff,#3b45ff,#ff2fd0,#ff3b30);border:3px solid #3a3a41}
.puck{position:absolute;left:62px;top:62px;width:22px;height:22px;border-radius:50%;background:#fff;border:3px solid #1c1c20;box-shadow:0 0 8px rgba(0,0,0,.6)}
.crow{display:flex;gap:20px;align-items:flex-end;flex:1}.scope{flex:1;height:150px;display:flex;gap:10px;align-items:flex-end;background:#101012;border:1px solid #3a3a41;padding:6px;box-sizing:border-box;border-radius:6px}
.pch{flex:1;height:100%;display:flex;gap:2px;align-items:flex-end}.pb{display:block;flex:1;transform-origin:bottom;opacity:.85;max-height:100%}
.cpv{width:120px;height:150px;border-radius:8px;background-repeat:no-repeat;border:1px solid #3a3a41}
.vbody{display:flex;height:364px;padding:18px 24px;gap:26px;box-sizing:border-box;align-items:center}
.vwrap{position:relative;width:190px;height:338px;overflow:hidden;border-radius:6px;border:1px solid #3a3a41;flex:none}.vimg{position:absolute;inset:0;background-repeat:no-repeat;transform-origin:center}
.thirds{position:absolute;inset:0;opacity:0;background:linear-gradient(90deg,transparent 33%,rgba(255,255,255,.7) 33% 33.6%,transparent 33.6% 66%,rgba(255,255,255,.7) 66% 66.6%,transparent 66.6%),linear-gradient(transparent 33%,rgba(255,255,255,.7) 33% 33.6%,transparent 33.6% 66%,rgba(255,255,255,.7) 66% 66.6%,transparent 66.6%)}
.vright{flex:1;display:flex;flex-direction:column;gap:30px}.vlab{position:relative;height:40px}.vlab span{position:absolute;left:0;top:0;font-size:32px;font-weight:800;color:#ffb020;opacity:0;white-space:nowrap;letter-spacing:-.01em}
.mt{position:relative;height:72px;background:#18181b;border:1px solid #3a3a41;border-radius:6px}.mclip{position:absolute;top:8px;height:54px;border-radius:6px;background:#3d6fb0;border:1px solid rgba(255,255,255,.3)}
#mc0{left:20px;width:300px}#mc1{left:320px;width:280px}.mph{position:absolute;left:20px;top:0;width:3px;height:100%;background:#ff4a3d;box-shadow:0 0 8px rgba(255,74,61,.8)}
/* B5 prompt */
.clglow{border-radius:70px;opacity:0}.pbox{width:940px;min-height:190px;border-radius:30px;background:#1d1d22;border:1px solid #3a3a42;padding:34px 40px;box-sizing:border-box;position:relative;opacity:0}.ptxt{font-size:40px;line-height:1.35;color:#fff;font-weight:500;padding-right:90px}
.ptxt:after{content:"";display:inline-block;width:3px;height:40px;background:#d97757;margin-left:4px;vertical-align:-6px}.psend{position:absolute;right:30px;bottom:30px;width:64px;height:64px;border-radius:50%;background:#3a3a42;color:#fff;font-size:36px;display:flex;align-items:center;justify-content:center}
.chk{display:grid;grid-template-columns:repeat(2,450px);gap:18px}.ci{font-size:36px;font-weight:700;background:#14201a;border:1px solid #2f6b4a;border-radius:20px;padding:22px 28px;color:#c8f5dc;opacity:0}.ci b{color:#4fd36b;margin-right:10px}
/* B6 */
.rg{position:absolute;left:50%;top:50%;width:420px;height:420px;margin:-300px 0 0 -210px;border-radius:50%;border:5px solid rgba(217,119,87,.7);opacity:0}
.chip6{font-size:38px;font-weight:700;background:#14201a;border:1px solid #2f6b4a;color:#c8f5dc;border-radius:99px;padding:16px 34px;opacity:0}
/* B8 */
.scd{width:940px;border-radius:30px;padding:36px 44px;box-sizing:border-box;background:#15161c;border:1px solid #2a2c36;opacity:0}.scd.sto{background:#14173a;border-color:#3b45ff}
.sh{font-size:32px;font-weight:800;letter-spacing:.1em;color:#9aa4ff;margin-bottom:16px}.mr,.sr{font-size:46px;font-weight:700;padding:8px 0}.sr{color:#fff}.mr{color:#cfd2ff}
.qrow{display:flex;align-items:center;gap:24px;margin-top:20px;font-size:30px;font-weight:800;color:#9aa4ff}.qbar{flex:1;height:34px;border-radius:17px;background:#0e1030;overflow:hidden}.qbar i{display:block;width:0;height:100%;background:#4d6bff}.qrow b{font-size:44px;color:#fff;width:120px;text-align:right}
/* B9 */
.lane{width:960px;background:#15161c;border:1px solid #2a2c36;border-radius:28px;padding:36px 40px;box-sizing:border-box}.ln{font-size:34px;font-weight:800;letter-spacing:.08em;color:#9aa4ff;margin-bottom:22px}
.lt{position:relative;height:60px;border-radius:30px;background:#1b1d27;overflow:visible}.lt i{position:absolute;left:0;top:0;height:100%;width:4%;border-radius:30px;background:#4d6bff}.lt b{position:absolute;left:4%;top:-6px;width:72px;height:72px;margin-left:-36px;border-radius:50%;background:#fff;color:#1F1FE6;font-size:34px;display:flex;align-items:center;justify-content:center}
#sent{opacity:0}
/* B10 */
.mchip{position:absolute;font-size:36px;font-weight:700;background:#1d1d22;border:1px solid #3a3a42;border-radius:99px;padding:14px 32px;opacity:0}
.avt{position:absolute;width:110px;height:110px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:54px;font-weight:800;opacity:0}
.sopl{position:absolute;left:0;right:0;top:1150px;text-align:center;font-size:46px;font-weight:800;color:#cfd2ff;opacity:0}
/* B11/B12 */
.aitile{position:relative;width:450px;height:560px;border-radius:40px;background:#15161c;border:1px solid #2a2c36;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;font-size:50px;font-weight:800;opacity:0}
.aitile b{position:absolute;right:26px;top:22px;width:70px;height:70px;border-radius:50%;background:#2fa86d;color:#fff;font-size:44px;display:flex;align-items:center;justify-content:center;opacity:0}
.bigt{font-size:84px;font-weight:800;letter-spacing:-.03em;opacity:0}
.dgrid2{display:grid;grid-template-columns:repeat(2,450px);gap:30px}.dev{height:460px;border-radius:36px;background:#15161c;border:1px solid #2a2c36;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;opacity:0}
.dic{height:230px;display:flex;align-items:center;justify-content:center}.dnm{font-size:46px;font-weight:800;letter-spacing:.06em;color:#cfd2ff}
'''
for k, v in {"__EX__": EX, "__EY__": EY, "__AWP__": AWP, "__BWP__": BWP, "__BW__": BLUE_WORD, "__BT__": BT, "__BH__": SH - BT, "__BS__": BLUE_STAGE}.items():
    CSS = CSS.replace(k, str(v))

DESK = "polygon(0px 1640px,600px 1800px,980px 1880px,980px 1920px,0px 1920px)"
doc = f'''<!DOCTYPE html>
<html lang="ms"><head><meta charset="utf-8"><title>Solid Page 9x16</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{RW}" data-height="{RH}"><div id="stage" style="position:absolute;left:0;top:0;width:{SW}px;height:{SH}px;transform:scale(1.3333333);transform-origin:0 0;overflow:hidden">
  <div id="camP" style="z-index:1"><video id="presenter" class="clip base" src="assets/presenter.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-has-audio="true" playsinline></video></div>
  {"".join(a_html)}
  <div id="camF" style="z-index:4"><video id="cutout" class="clip cut" src="assets/cutout_clean.webm" data-start="0" data-duration="{DUR}" data-media-start="0" muted playsinline></video>
  <video id="desk" class="clip desk" src="assets/presenter.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" muted playsinline style="clip-path:{DESK}"></video></div>
  {"".join(tut)}
  {"".join(b_html)}
  {"".join(c_html)}
</div></div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
{chr(10).join(tl)}
window.__timelines["main"] = tl;
</script></body></html>'''
os.makedirs(os.path.join(ROOT, "hf"), exist_ok=True)
open(os.path.join(ROOT, "hf", "index.html"), "w").write(doc)
json.dump({k: list(v) for k, v in W.items()}, open(os.path.join(ROOT, "src", "windows.json"), "w"), indent=1)
print("wrote", len(doc), "bytes;", len(tl), "tweens")
print({k: v for k, v in W.items()})
