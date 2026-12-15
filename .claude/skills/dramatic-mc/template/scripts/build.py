#!/usr/bin/env python3
"""Dramatic MC, 9:16 build (worked example: times of the first video, placeholder words).
Generates index.html + assets/bed.wav + beats.json from the beat data below.
Everything is in RAW time (seconds into the raw take) and mapped to FINAL time by F().
Put this file in the project root (next to assets/), then run:
  MUSIC=/path/to/song.mp3 SFX_DIR=/path/to/sfx /usr/bin/python3 build.py
MUSIC   = the student's song for the bed (copied to assets/song.mp3)
SFX_DIR = folder with one file per SFX role (see SFX below), named <role>.mp3 / .wav (copied to assets/sfx/<role>.mp3)
Both may be skipped if assets/song.mp3 and assets/sfx/<role>.mp3 already exist.
"""
import json, subprocess, os, re, math, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
# style palette (graphics only; footage grade and fonts unchanged)
LIME, INK, CREAM, CHAR = "#C3DE55", "#1F2519", "#F2F1E9", "#1F2519"
RED = INK
FPS = 25

# ---- timeline mapping --------------------------------------------------
HK = [1.50, 1.55, 1.80]   # hook B-roll windows (slower: each word readable ~1.2 s)
HOOK = sum(HK)         # face reveal
AOFF = HOOK - 0.5      # voice starts 0.5 s before the face (J-cut)
CUT1, CUT2 = 19.92, 60.46   # raw split points (breaths)
DIP1, DIP2 = 0.83, 0.50
def F(raw):
    if raw < CUT1: return raw + AOFF
    if raw < CUT2: return raw + AOFF + DIP1
    return raw + AOFF + DIP1 + DIP2
RAW_END = 74.23
VO_END = F(RAW_END)                 # ~78.40
A0, A1 = AOFF, AOFF + CUT1          # 2.84 .. 22.76
B0 = A1 + DIP1                      # 23.59
B1 = B0 + (CUT2 - CUT1)             # 64.13
C0 = B1 + DIP2                      # 64.63
C1 = C0 + (RAW_END - CUT2)          # 78.40
E_DUR = 2.7           # sphere end wall
E0 = VO_END - 0.10
L0 = E0 + E_DUR
DUR = L0 + 2.2

# ---- words -> subtitle chunks -----------------------------------------
# Whisper mishearings: wrong word -> right word (edit per video after checking the script line by line)
FIX = {"berejam": "berjam-jam", "rehad,": "rehat,", "kampen": "kempen", "nima": "nak", "and": "dan"}
words = json.load(open(os.path.join(HERE, "..", "work", "raw_words.json")))["transcription"]
words = [(s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000, FIX.get(s["text"].strip(), s["text"].strip()))
         for s in words if s["text"].strip()]
# merge "prompt dulu," split artefacts
chunks, cur = [], []
def flush():
    global cur
    if cur: chunks.append(cur); cur = []
for i, (a, b, t) in enumerate(words):
    cur.append((a, b, t))
    txt = " ".join(x[2] for x in cur)
    end_p = t[-1] in ".?!," and len(cur) >= 2
    dur = b - cur[0][0]
    nxt = words[i + 1][0] if i + 1 < len(words) else 999
    gap = nxt - b
    if (t[-1] in ".?!") or (end_p and (len(txt) >= 14)) or len(txt) >= 30 or dur >= 2.0 or gap > 0.35:
        flush()
flush()
def wrap2(txt):
    if len(txt) <= 17: return txt
    ws = txt.split(" "); best = None
    for k in range(1, len(ws)):
        a, b = " ".join(ws[:k]), " ".join(ws[k:])
        sc = abs(len(a) - len(b))
        if best is None or sc < best[0]: best = (sc, a, b)
    return best[1] + "<br>" + best[2]
caps = []
for ch in chunks:
    t0 = F(ch[0][0]) - 0.03
    t1 = F(ch[-1][1]) + 0.18
    caps.append([t0, t1, wrap2(" ".join(x[2] for x in ch))])
for i in range(len(caps) - 1):          # never overlap
    if caps[i][1] > caps[i + 1][0]: caps[i][1] = caps[i + 1][0]
caps[-1][1] = min(caps[-1][1], VO_END + 0.2)
for c in caps:
    for d0, d1 in ((A1, B0), (B1, C0 + 0.5)):
        if c[0] < d0 < c[1]: c[1] = d0 - 0.02
        elif d0 <= c[0] < d1: c[0] = d1
caps = [c for c in caps if c[1] - c[0] > 0.12]

# ---- beats -------------------------------------------------------------
# kinetic cards: (id, final start, final end, msgs)  msg = (t_in_rel, label|None, [kw lines (text, accent?)])
def card(cid, r0, r1, msgs, bg=CREAM, fg=INK): return dict(id=cid, t0=F(r0), t1=F(r1), msgs=msgs, bg=bg, fg=fg)
CARDS = [
    card("c1", 11.25, 14.95, [(0.0, "BAHAN DAH ADA", [("TAPI TUNGGU", 0)]), (1.85, "BERJAM-JAM", [("KADANG BERHARI", 0)])]),
    card("c2", 24.20, 26.70, [(0.0, "BILA TEAM ADAPT", [("SISTEM", 0), ("BARU", 1)])]),
    card("c3a", 36.20, 38.00, [(0.0, "SEBELUM LUNCH", [("MULA", 0)])]),
    card("c3b", 39.40, 41.00, [(0.0, "SEBELUM LUNCH", [("KERJA SIAP", 1)])]),
    card("c4", 52.19, 54.60, [(0.0, "SATU SEMAKAN", [("HASIL TERBAIK", 1)])]),
    card("c5", 57.55, 60.46, [(0.0, None, [("IDEA", 0)]), (0.40, None, [("IDEA", 0), ("STORYTELLING", 0)]),
                              (1.95, None, [("IDEA", 0), ("STORYTELLING", 0), ("DIRECTION", 1)])]),
]
for c in caps:   # no subtitles over hook / kinetic cards / end wall (cards carry their own text)
    for d0, d1 in [(0, HOOK)] + [(k["t0"], k["t1"]) for k in CARDS] + [(VO_END - 0.1, DUR)]:
        if c[0] < d0 < c[1]: c[1] = d0 - 0.02
        elif d0 <= c[0] < d1: c[0] = d1
caps = [c for c in caps if c[1] - c[0] > 0.12]
# hook (dark b-roll + lime type), final time
HOOKS = [(0.0, HK[0], "h1", None, "KERJA"), (HK[0], HK[0] + HK[1], "h2", None, "LAMBAT"), (HK[0] + HK[1], HOOK, "h3", None, "MAKAN MASA")]
# b-roll cutaways over the voice (raw time)
BR_LEN = dict(m1=1.70, i2a=1.10, i2c=1.30, i2b=1.58, t1=1.70, t2=1.58, t3=1.70)
def seq(start, names):
    out, t = [], start
    for n in names: out.append((n, round(t, 3), round(t + BR_LEN[n], 3))); t += BR_LEN[n]
    return out
BROLL = seq(27.50, ["m1"]) + seq(44.00, ["i2a", "i2c", "i2b"]) + seq(61.80, ["t1", "t2", "t3"])

# face cut sizes; camera keeps the EYE LINE at one fixed screen point at every size
EYE_X, EYE_Y = 540, 650
SCALES = [1.20, 1.50, 1.32, 1.44, 1.25, 1.52, 1.36, 1.46]
occupied = [(0, HOOK)] + [(c["t0"], c["t1"]) for c in CARDS] + [(F(a), F(b)) for _, a, b in BROLL] + \
           [(A1, B0), (B1, C0 + 0.5), (C1 + 0.0, DUR)]
occupied.sort()
free, t = [], HOOK
for a, b in occupied:
    if a > t + 0.02: free.append((t, a))
    t = max(t, b)
DURS = [2.1, 1.6, 2.4, 1.8, 2.9, 1.5, 2.2, 1.9]
cuts, di, first = [], 0, True
for a, b in free:
    L = b - a
    if first:                          # first shot: name key, then punch-in (as the benchmark)
        segs = [(a, a + 2.08), (a + 2.08, a + 4.21)]
        a2 = a + 4.21; rest = b - a2
        n = max(1, round(rest / 2.2)); edges = [a2 + rest * i / n for i in range(n + 1)]
        segs += list(zip(edges, edges[1:])); first = False
    else:
        n = max(1, round(L / 2.2))
        if L < 1.0: n = 1
        w = [DURS[(di + i) % len(DURS)] for i in range(n)]; di += n
        sm = sum(w); edges = [a]
        for x in w: edges.append(edges[-1] + L * x / sm)
        segs = list(zip(edges, edges[1:]))
    for s0, s1 in segs: cuts.append((s0, s1))

# eye track (Apple Vision, 5 fps) -> smoothed lookup by RAW time
_eyes = json.load(open(os.path.join(HERE, "eyes.json")))
def _sm(i, k):
    lo, hi = max(0, i - 1), min(len(_eyes) - 1, i + 1)
    return sum(_eyes[j][k] for j in range(lo, hi + 1)) / (hi - lo + 1)
def eye_at(r):
    f = max(0.0, min(len(_eyes) - 1.001, r / 0.2)); i = int(f); u = f - i
    return tuple(_sm(i, k) * (1 - u) + _sm(i + 1, k) * u for k in (1, 2))
def raw_of(t):
    return t - AOFF if t < A1 else (t - B0 + CUT1 if t < B1 else t - C0 + CUT2)
def cam_for(t):
    return "camA" if t < A1 else ("camB" if t < B1 else "camC")
cam_plan = []     # (cam id, s0, s1, scale, [(t, x, y)]) -- STATIC per cut: no head tracking, only the eye LINE is matched at every size
prev_sc = None
for ci, (s0, s1) in enumerate(cuts):
    n = max(1, int(round((s1 - s0) / 0.2))); ts = [s0 + (s1 - s0) * k / n for k in range(n + 1)]
    pts = [eye_at(raw_of(min(t, s1 - 0.01))) for t in ts]
    ex = sum(p[0] for p in pts[:3]) / len(pts[:3]); ey = sum(p[1] for p in pts[:3]) / len(pts[:3])   # eye position right at the cut, so every cut lands on the same eye line
    need = max(540.0 / min(ex, 1080 - ex), (1920 - EYE_Y) / (1920 - ey))
    sc = max(SCALES[ci % len(SCALES)], min(need * 1.02, 1.75))
    if prev_sc is not None and abs(sc - prev_sc) < 0.12:      # always a clear size change on a cut
        sc = SCALES[(ci + 3) % len(SCALES)] if abs(SCALES[(ci + 3) % len(SCALES)] - prev_sc) >= 0.12 else sc + 0.2
    prev_sc = sc
    x = max(1080 - 1080 * sc, min(0.0, EYE_X - sc * ex)); y = max(1920 - 1920 * sc, min(0.0, EYE_Y - sc * ey))
    cam_plan.append((cam_for(s0 + 0.01), s0, s1, sc, [(s0, x, y)]))
cuts_info = [(a, b, round(sc, 2)) for _, a, b, sc, _ in cam_plan]

# ---- sfx (final time, role, gain, max dur, media-start) --------------------
# roles (the student supplies one file each in SFX_DIR): lowboom = low boom, riserlong = long riser, cloth = cloth hit,
# bassvs = very short bass drop, lowhit = low hit, bigdark = big dark cinematic impact, bass60 = 60 Hz bass drop,
# impdark = dark low impact, stinger = suspense stinger, slam = cinematic slam. No swoosh/ting/chime.
# The riserlong media-start offsets (6.75, 5.9, 4.3) fit the first riser file: re-time them so its peak lands on the cut.
SFX = [
    (0.00, "lowboom", 1.0, 1.6, 0), (0.00, "riserlong", 0.7, HOOK - 0.05, 6.75 - (HOOK - 0.05)), (HK[0], "cloth", 0.9, 0.5, 0), (HK[0] + HK[1], "bassvs", 1.0, 1.4, 0),
    (CARDS[0]["t0"], "lowhit", 0.9, 1.6, 0), (A1 - 0.85, "riserlong", 0.9, 0.85, 5.9), (B0, "bigdark", 1.0, 2.2, 0),
    (CARDS[1]["t0"], "bass60", 0.8, 1.3, 0), (CARDS[2]["t0"], "impdark", 0.9, 1.4, 0), (CARDS[3]["t0"], "lowhit", 0.8, 1.2, 0),
    (CARDS[4]["t0"], "bass60", 0.8, 1.3, 0),
    (F(57.72), "bassvs", 0.9, 0.9, 0), (F(58.09), "lowhit", 0.8, 1.0, 0), (F(59.71), "impdark", 1.0, 1.6, 0),
    (B1 + 0.0, "stinger", 0.9, 1.8, 0),
    (VO_END - 2.6, "riserlong", 0.8, 2.6, 4.3), (VO_END - 0.05, "slam", 1.0, 2.4, 0), (VO_END + 3.2, "cloth", 0.8, 0.5, 0),
]

# ---- music bed bake -----------------------------------------------------
BED_SKIP = HOOK - 3.34      # song delayed so its 61-63 s hit still lands on card C5 (hit times + beat grid belong to the first song: re-measure)
def bake_bed():
    pts = [(0, 2), (HOOK - 0.9, 2), (HOOK - 0.3, -6), (A1 - 1.0, -6), (A1 - 0.1, -4), (A1 + 0.05, -40), (B0 - 0.05, -40), (B0, 0), (B0 + 0.5, -6),
           (B1 - 0.2, -6), (B1, -26), (C0, -26), (C0 + 0.5, -6), (C1 - 1.4, -6), (C1 - 0.4, 2), (DUR - 2.8, 2), (DUR - 0.5, -30), (DUR, -40)]
    expr = "%f" % db_to_lin(pts[-1][1])
    for (t0, g0), (t1, g1) in reversed(list(zip(pts, pts[1:]))):
        l0, l1 = db_to_lin(g0), db_to_lin(g1)
        expr = "if(lt(t,%.3f),%.4f+(%.4f)*(t-%.3f)/%.3f,%s)" % (t1, l0, l1 - l0, t0, t1 - t0, expr)
    expr = "if(lt(t,%.3f),%.4f,%s)" % (pts[0][0], db_to_lin(pts[0][1]), expr)
    out = os.path.join(HERE, "assets", "bed.wav")
    # Music starts at t=0 (no silent lead-in). To keep the song's 61-63 s / 77-80 s hits on their cards after the longer hook,
    # the first bars are spliced on the beat grid: play song[O..O+X], jump back J = 4 beats, continue -> song time = final time - SHIFT.
    SHIFT = HOOK - 3.34; P = 0.501; J = 4 * P; O = J - SHIFT
    X = 0.87 + 6 * P - O                      # splice lands on a beat of the song (beat grid 0.87 + k*P)
    XF = 0.06
    fc = ("[0:a]atrim=%.4f:%.4f,asetpts=PTS-STARTPTS[a];[0:a]atrim=start=%.4f,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=%.3f:c1=tri:c2=tri,"
          "atrim=0:%.3f,volume='%s':eval=frame,aresample=44100[o]") % (O, O + X + XF, O + X - J, XF, DUR, expr)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", SONG, "-filter_complex", fc, "-map", "[o]",
                    "-c:a", "pcm_s16le", out], check=True)
def db_to_lin(d): return 10 ** (d / 20.0)

# ---- on-screen words (per video) ------------------------------------------------
NK_NAME, NK_SUB = "NAMA ANDA", "NAMA BRAND"           # name key: presenter's name (lime box) over the brand name
END_1, END_2 = "TAWARAN KHAS", "UNTUK BISNES ANDA"     # sphere end wall: white 150 px line, then lime 100 px line

# ---- student media: MUSIC and SFX_DIR (copied into assets/: the render server cannot follow symlinks) ----
SONG = os.path.join(HERE, "assets", "song.mp3")
def _die(msg):
    sys.exit("build.py: " + msg)
_music = os.environ.get("MUSIC")
if _music:
    if not os.path.isfile(_music): _die("MUSIC=%s does not exist. Point MUSIC at the student's song file." % _music)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", _music, "-vn", "-c:a", "libmp3lame", "-q:a", "2", SONG], check=True)
if not os.path.isfile(SONG):
    _die("no music. Set MUSIC=/path/to/song (the student's own track) or put it at assets/song.mp3.")
_sfx_dir = os.environ.get("SFX_DIR")
_roles = sorted({r for _, r, _, _, _ in SFX})
os.makedirs(os.path.join(HERE, "assets", "sfx"), exist_ok=True)
if _sfx_dir:
    if not os.path.isdir(_sfx_dir): _die("SFX_DIR=%s is not a folder." % _sfx_dir)
    for r in _roles:
        src = next((os.path.join(_sfx_dir, r + e) for e in (".mp3", ".wav", ".m4a", ".aif", ".aiff") if os.path.isfile(os.path.join(_sfx_dir, r + e))), None)
        if src:
            dst = os.path.join(HERE, "assets", "sfx", r + ".mp3")
            if src.endswith(".mp3"): shutil.copyfile(src, dst)
            else: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-c:a", "libmp3lame", "-q:a", "2", dst], check=True)
_missing = [r for r in _roles if not os.path.isfile(os.path.join(HERE, "assets", "sfx", r + ".mp3"))]
if _missing:
    _die("missing SFX roles: %s. Set SFX_DIR to a folder with one file per role (e.g. lowboom.mp3)." % ", ".join(_missing))

# ---- html helpers ------------------------------------------------------------
def kwsize(txt, wmax=640, cap=330):
    return min(cap, int(wmax / (len(txt) * 0.455)))

html = []
js = []
def add(s): html.append(s)
def tw(s): js.append(s)

add(f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:'AntonLocal';src:url('assets/fonts/anton.woff2') format('woff2');font-weight:400}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}}
#root{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:#000;font-family:'Inter',sans-serif}}
.fill{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden}}
.cam{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;transform-origin:0 0}}
.cam video,.bw video{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover}}
.bw{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden}}
.b43{{position:absolute;left:0;top:555px;width:1080px;height:810px;overflow:hidden}}
.b43 video{{position:absolute;left:0;top:0;width:1080px;height:810px;object-fit:cover}}
.band{{position:absolute;left:0;width:1080px;height:556px;overflow:hidden}}
.band video{{position:absolute;left:0;top:0;width:1080px;height:556px;object-fit:cover}}
.bgv{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover}}
.hl{{background:{LIME};color:{INK};padding:0 .16em;border-radius:8px}}
.card{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background-image:linear-gradient(rgba(31,37,25,.055) 1px,transparent 1px),linear-gradient(90deg,rgba(31,37,25,.055) 1px,transparent 1px);background-size:54px 54px}}
.msg{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px}}
.lab{{font-family:'Montserrat',sans-serif;font-weight:700;font-size:46px;letter-spacing:.02em;text-transform:uppercase;line-height:1.1;text-align:center;overflow:hidden;padding:4px 0}}
.mk{{overflow:hidden;line-height:1;padding:0 12px}}
.kw{{font-family:'AntonLocal',sans-serif;font-weight:400;text-transform:uppercase;line-height:.98;white-space:nowrap;display:block;text-align:center}}
.cap{{position:absolute;left:100px;width:880px;top:1190px;height:150px;display:flex;align-items:flex-end;justify-content:center;text-align:center;
  font-family:'Inter',sans-serif;font-weight:700;font-size:54px;line-height:1.16;color:#fff;
  text-shadow:0 3px 0 rgba(0,0,0,.6),0 0 16px rgba(0,0,0,.7),0 2px 24px rgba(0,0,0,.5)}}
.badge{{position:absolute;right:150px;top:272px;width:330px;height:84px;border-radius:7px;background:rgba(204,62,38,.62);
  display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff}}
.badge b{{font-family:'Inter',sans-serif;font-weight:800;font-size:33px;letter-spacing:.01em;line-height:1.05}}
.badge i{{font-style:normal;font-family:'Inter',sans-serif;font-weight:600;font-size:15px;letter-spacing:.08em;opacity:.85;margin-top:5px}}
.nk{{position:absolute;left:0;top:1050px;width:{W}px;height:130px;display:flex;flex-direction:column;align-items:center;gap:12px}}
.nk .box{{background:{LIME};color:{INK};font-family:'AntonLocal',sans-serif;font-size:46px;padding:4px 18px 6px;text-transform:uppercase;letter-spacing:.01em}}
.nk .sub{{color:#fff;font-family:'Inter',sans-serif;font-weight:700;font-size:29px;letter-spacing:.06em;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
.dip{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:#000}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
""")

tid = 0
def nextid():
    global tid; tid += 1; return tid

# 1) face: three picture segments (voice audio is separate); picture is the de-juddered 25 fps copy
segsrc = [("camA", A0, 0.0, A1 - A0), ("camB", B0, CUT1, B1 - B0), ("camC", C0, CUT2, C1 - C0)]
for cid, st, ms, du in segsrc:
    add(f'<div id="{cid}" class="cam" style="z-index:1"><video id="{cid}v" class="clip" src="assets/raw25.mp4" muted playsinline '
        f'data-start="{st:.3f}" data-duration="{du:.3f}" data-media-start="{ms:.3f}" data-track-index="0"></video></div>')
for cid, s0, s1, sc, seg in cam_plan:
    t, x, y = seg[0]
    tw(f'tl.set("#{cid}",{{scale:{sc:.4f},x:{x:.1f},y:{y:.1f}}},{s0:.3f});')
    for (ta, xa, ya), (tb, xb, yb) in zip(seg, seg[1:]):
        tw(f'tl.to("#{cid}",{{x:{xb:.1f},y:{yb:.1f},duration:{tb - ta:.3f},ease:"none"}},{ta:.3f});')

# 2) b-roll over voice: 4:3 centre crop on black (plate + picture are siblings, only the picture is timed against media)
def broll43(name, t0, dur, z, track, bg=True, plate=True):
    if bg:      # same footage enlarged, blurred, 50 % opacity (baked) behind the 4:3 picture
        add(f'<video id="bg_{name}" class="clip bgv" src="assets/broll/bg_{name}.mp4" muted playsinline style="z-index:{z}" '
            f'data-start="{t0:.3f}" data-duration="{dur:.3f}" data-track-index="{track - 1}"></video>')
    elif plate:
        add(f'<div id="bp_{name}" class="dip clip" style="z-index:{z}" data-start="{t0:.3f}" data-duration="{dur:.3f}" data-track-index="{track}"></div>')
    add(f'<div class="b43" style="z-index:{z + 1}"><video id="v_{name}" class="clip" src="assets/broll/{name}.mp4" muted playsinline '
        f'data-start="{t0:.3f}" data-duration="{dur:.3f}" data-track-index="{track + 1}"></video></div>')
    tw(f'tl.fromTo("#v_{name}",{{scale:1.0}},{{scale:1.05,duration:{dur:.3f},ease:"none"}},{t0:.3f});')
for name, r0, r1 in BROLL:
    broll43(name, F(r0), r1 - r0, 2, 20 + 2 * nextid())

# 3) subtitles
for i, (t0, t1, txt) in enumerate(caps):
    if t1 - t0 < 0.1: continue
    add(f'<div id="cap{i}" class="cap clip" style="z-index:6" data-layout-allow-safe-zone data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{40}"><span>{txt}</span></div>')

# 4) badge (statik) + name key
add(f'<div id="nk" class="nk clip" data-layout-allow-safe-zone style="z-index:7" data-start="{HOOK:.3f}" data-duration="2.08" data-track-index="42">'
    f'<div class="box">{NK_NAME}</div><div class="sub">{NK_SUB}</div></div>')

# 5a) hook side bands: different footage above and below the 4:3 picture, swapping on staggered cuts
TOP = [("u1", 0.00, 1.05), ("u2", 1.05, 2.35), ("u3", 2.35, 3.55), ("u4", 3.55, HOOK)]
BOT = [("d1", 0.00, 0.60), ("d2", 0.60, 1.80), ("d3", 1.80, 3.00), ("d4", 3.00, 4.20), ("d5", 4.20, HOOK)]
for grp, topy in ((TOP, 0), (BOT, 1364)):
    for nm, a0, a1 in grp:
        add(f'<div class="band" style="z-index:8;top:{topy}px"><video id="v_{nm}" class="clip" src="assets/broll/{nm}.mp4" muted playsinline '
            f'data-start="{a0:.3f}" data-duration="{a1 - a0:.3f}" data-track-index="{60 + 2 * nextid()}"></video></div>')
# 5) hook: presenter-in-front-of-crowd B-roll (4:3 on black) + one lime word per shot, fully readable
for (s0, s1, clip, lab, kw) in HOOKS:
    broll43(clip, s0, s1 - s0, 8, 50 + 2 * nextid(), bg=False, plate=False)
    add(f'<div class="msg clip" id="hm_{clip}" style="z-index:10;color:{LIME};text-shadow:0 5px 0 rgba(0,0,0,.75),0 0 30px rgba(0,0,0,.6)" data-start="{s0:.3f}" data-duration="{s1 - s0:.3f}" data-track-index="{50 + nextid()}">'
        + (f'<div class="lab" id="hl_{clip}" style="font-size:54px">{lab}</div>' if lab else '')
        + f'<div class="mk"><span class="kw" id="hk_{clip}_w" style="font-size:{kwsize(kw, 640, 300)}px">{kw}</span></div></div>')
    tw(f'tl.fromTo("#hk_{clip}_w",{{opacity:0,y:36}},{{opacity:1,y:0,duration:.38,ease:"power3.out"}},{s0 + .06:.3f});')
    if lab: tw(f'tl.fromTo("#hl_{clip}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{s0 + .02:.3f});')

# 6) kinetic cards
def msg_html(cid, mi, label, kws, fg, show_label=True):
    out = f'<div class="msg" id="{cid}_m{mi}" style="color:{fg}">'
    if label: out += f'<div class="lab" id="{cid}_m{mi}_l">{label}</div>'
    size = min(kwsize(t, 640, 330) for t, _ in kws) if len(kws) == 1 else min(int(900 / (max(len(t) for t, _ in kws) * 0.455)), 250)
    for j, (t, acc) in enumerate(kws):
        inner = f'<span class="hl">{t}</span>' if acc else t
        out += f'<div class="mk"><span class="kw" id="{cid}_m{mi}_k{j}" style="font-size:{size}px;color:{fg}">{inner}</span></div>'
    return out + '</div>'
for c in CARDS:
    cid, t0, t1 = c["id"], c["t0"], c["t1"]
    add(f'<div id="{cid}" class="card clip" style="z-index:12;background-color:{c["bg"]}" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{60 + nextid()}">')
    msgs = c["msgs"]
    for mi, (tin, lab, kws) in enumerate(msgs):
        add(msg_html(cid, mi, lab, kws, c["fg"]))
    add('</div>')
    for mi, (tin, lab, kws) in enumerate(msgs):
        ts = t0 + tin
        nxt = t0 + msgs[mi + 1][0] if mi + 1 < len(msgs) else None
        same_label = mi > 0 and lab == msgs[mi - 1][1] and lab is not None
        if mi > 0: tw(f'tl.set("#{cid}_m{mi}",{{opacity:0}},0);tl.set("#{cid}_m{mi}",{{opacity:1}},{ts:.3f});')
        if lab and not same_label:
            tw(f'tl.fromTo("#{cid}_m{mi}_l",{{y:46,opacity:0}},{{y:0,opacity:1,duration:.26,ease:"power3.out"}},{ts + .02:.3f});')
        for j in range(len(kws)):
            isnew = not (len(kws) > 1 and mi > 0 and j < len(msgs[mi - 1][2]))
            if isnew:
                dl = .12 + .14 * j
                tw(f'tl.fromTo("#{cid}_m{mi}_k{j}",{{y:260,opacity:0}},{{y:0,opacity:1,duration:.34,ease:"power3.out"}},{ts + dl:.3f});')
        if nxt:
            # blur + rise out (kw only when label continues)
            tw(f'tl.to("#{cid}_m{mi} .mk",{{y:-60,opacity:0,filter:"blur(10px)",duration:.13,ease:"power2.in"}},{nxt - .13:.3f});')
            if lab and not (msgs[mi + 1][1] == lab):
                tw(f'tl.to("#{cid}_m{mi}_l",{{opacity:0,duration:.1}},{nxt - .1:.3f});')
            tw(f'tl.set("#{cid}_m{mi}",{{opacity:0}},{nxt:.3f});')

# 7) black dips (+ fade-in) and end card
add(f'<div id="dip1" class="dip clip" style="z-index:30" data-start="{A1:.3f}" data-duration="{DIP1:.3f}" data-track-index="80"></div>')
add(f'<div id="dip2" class="dip clip" style="z-index:30" data-start="{B1:.3f}" data-duration="{DIP2:.3f}" data-track-index="81"></div>')
add(f'<div id="fin" class="dip clip" style="z-index:30" data-start="{C0:.3f}" data-duration="0.52" data-track-index="82"></div>')
tw(f'tl.fromTo("#fin",{{opacity:1}},{{opacity:0,duration:.5,ease:"power1.out"}},{C0:.3f});')

add(f'<video id="bg_vs" class="clip bgv" src="assets/broll/bg_vs.mp4" muted playsinline style="z-index:40" data-start="{E0:.3f}" data-duration="{E_DUR:.3f}" data-track-index="83"></video>')
add(f'<div class="b43" style="z-index:41"><video id="vs" class="clip" src="assets/sphere.mp4" muted playsinline data-start="{E0:.3f}" data-duration="{E_DUR:.3f}" data-media-start="1.367" data-track-index="84"></video></div>')
add(f'<div id="et" class="fill clip" style="z-index:42" data-start="{E0:.3f}" data-duration="{E_DUR:.3f}" data-track-index="85">'
    f'<div class="msg" id="e_m0" style="color:#fff;top:250px;height:305px"><div class="mk"><span class="kw" id="e_k0" style="font-size:150px">{END_1}</span></div></div>'
    f'<div class="msg" id="e_m1" style="color:{LIME};top:250px;height:305px"><div class="mk"><span class="kw" id="e_k1" style="font-size:100px">{END_2}</span></div></div></div>')
tw(f'tl.fromTo("#vs",{{scale:1.0}},{{scale:1.08,duration:{E_DUR:.3f},ease:"none"}},{E0:.3f});')
tw(f'tl.fromTo("#e_k0",{{opacity:0,filter:"blur(14px)",y:30}},{{opacity:1,filter:"blur(0px)",y:0,duration:.35,ease:"power3.out"}},{E0 + .4:.3f});')
tw(f'tl.to("#e_m0",{{opacity:0,duration:.12}},{E0 + 1.3:.3f});')
tw(f'tl.set("#e_m1",{{opacity:0}},0);tl.set("#e_m1",{{opacity:1}},{E0 + 1.3:.3f});')
tw(f'tl.fromTo("#e_k1",{{opacity:0,filter:"blur(14px)",y:30}},{{opacity:1,filter:"blur(0px)",y:0,duration:.35,ease:"power3.out"}},{E0 + 1.35:.3f});')
tw(f'tl.to("#e_m1",{{opacity:0,filter:"blur(12px)",duration:.2}},{E0 + E_DUR - 0.25:.3f});')
add(f'<div id="logo" class="fill clip" style="z-index:41;background:{CHAR}" data-start="{L0:.3f}" data-duration="{DUR - L0:.3f}" data-track-index="85">'
    f'<img id="lg" src="assets/logos/logo.png" style="position:absolute;left:300px;top:640px;width:480px;height:480px"/>'
    f'<div class="msg" style="top:300px;height:300px"><div class="mk"><span class="kw" id="l_k0" style="font-size:120px;color:#fff">TEKAN <span id="l_k1" style="color:{LIME}">LINK</span></span></div></div></div>')
tw(f'tl.fromTo("#lg",{{opacity:0,scale:.86}},{{opacity:1,scale:1,duration:.5,ease:"power3.out"}},{L0 + .05:.3f});')
tw(f'tl.fromTo("#l_k0",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{L0 + .55:.3f});')

# 8) audio
add(f'<audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{DUR}" data-volume="1" data-track-index="90"></audio>')
for cid, st, ms, du in segsrc:
    add(f'<audio id="vo_{cid}" src="assets/voice.wav" data-start="{st:.3f}" data-duration="{du:.3f}" data-media-start="{ms:.3f}" data-volume="1" data-track-index="91"></audio>')
for i, (st, f, g, du, ms) in enumerate(SFX):
    add(f'<audio id="sfx{i}" src="assets/sfx/{f}.mp3" data-start="{st:.3f}" data-duration="{du:.3f}" data-media-start="{ms}" data-volume="{g}" data-fade-out="0.12" data-track-index="{92 + i % 6}"></audio>')

add("</div>\n<script>\nconst tl = gsap.timeline({paused:true});\n" + "\n".join(js) + '\nwindow.__timelines={"main":tl};\n</script></body></html>')
open(os.path.join(HERE, "index.html"), "w").write("\n".join(html))
bake_bed()
print("OK", len(caps), "captions,", len(cuts), "face cuts, ASL", round((C1 - HOOK) / max(1, len(cuts)), 2), "HOOK", HOOK, "DUR", round(DUR, 2))
json.dump({"cards": [(c["id"], round(c["t0"], 2), round(c["t1"], 2)) for c in CARDS], "cuts": cuts_info, "HOOK": HOOK, "DUR": DUR, "E0": E0, "L0": L0, "broll": BROLL,
           "caps": [(round(a, 2), round(b, 2), t) for a, b, t in caps], "VO_END": VO_END, "A1": A1, "B0": B0, "B1": B1, "C0": C0},
          open(os.path.join(HERE, "beats.json"), "w"), indent=1, ensure_ascii=False)
