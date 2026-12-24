#!/usr/bin/env python3
"""Bina video Morph Toon daripada satu folder projek (projek.json + voiceover).

  python3 bina.py <folder>           bina hf/index.html + audio, lepas tu jalankan "hyperframes check"
  python3 bina.py <folder> papan     + satu gambar setiap babak (storyboard) untuk diluluskan
  python3 bina.py <folder> render    + render MP4 ke <folder>/output/ dan semak hasilnya
"""
import base64
import difflib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import babak as B
import lukis as L
import sfx

SKILL = Path(__file__).resolve().parent.parent
HF = [shutil.which("npx") or "npx", "--yes", f"hyperframes@{os.environ.get('HF_VERSION', '0.10.69')}"]   # which(): perlu di Windows (npx.cmd)
# (dB, panjang maksimum saat)
CUE = {"whoosh": (-16, 1.0), "pop": (-15, .6), "notif": (-16, .8), "bubble": (-15, .8), "chime": (-15, 1.6),
       "click": (-12, .6), "typing": (-19, 1.4), "pencil": (-17, .35), "clock": (-21, 3.6), "glitch": (-18, 1.0)}


def gagal(msg):
    raise SystemExit("RALAT: " + msg)


def run(cmd, **k):
    return subprocess.run(cmd, check=True, **k)


def panjang(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
              capture_output=True, text=True).stdout
    return float(out.strip())


def loudness(path):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    s = log[log.rindex("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s).group(1))


def fail_projek(P, nama, apa):
    p = Path(nama).expanduser()
    p = p if p.is_absolute() else P / p
    if not p.exists():
        gagal(f"{apa} tidak jumpa: {p}")
    return p


# ---------- transkrip dan sari kata ----------
def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def transkrip(P, cfg, vo):
    path = P / cfg.get("transkrip", "transcript.json")
    if not path.exists():
        print("transkrip belum ada; hasilkan dengan whisper (kali pertama muat turun model)...")
        run(HF + ["transcribe", str(vo), "--dir", str(P), "--model", cfg.get("model", "small"),
                  "--language", cfg.get("bahasa", "ms")])
        if not path.exists():
            gagal(f"transcribe tidak menghasilkan {path}")
    d = json.loads(path.read_text(encoding="utf-8"))
    words = d["words"] if isinstance(d, dict) else d
    return [(norm(w.get("text", w.get("word", ""))), float(w["start"]), float(w["end"])) for w in words if norm(w.get("text", w.get("word", "")))]


def padan(lines, tr):
    """masa (mula, tamat) setiap baris sari kata, dipadankan dengan perkataan voiceover.
    Ejaan whisper yang tersasar tidak mengapa: perkataan yang tidak padan dianggar daripada jiran."""
    words = [(norm(w), i) for i, line in enumerate(lines) for w in line.split() if norm(w)]
    sm = difflib.SequenceMatcher(None, [w for w, _ in words], [w for w, *_ in tr], autojunk=False)
    masa, sama = [None] * len(words), 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                masa[i1 + k] = tr[j1 + k][1:]
            sama += i2 - i1
        elif tag == "replace":
            a, b = tr[j1][1], tr[j2 - 1][2]
            step = (b - a) / (i2 - i1)
            for k in range(i2 - i1):
                masa[i1 + k] = (a + k * step, a + (k + 1) * step)
    for i, m in enumerate(masa):          # perkataan yang langsung tiada dalam transkrip
        if m is None:
            a = next((masa[k][1] for k in range(i - 1, -1, -1) if masa[k]), 0.0)
            masa[i] = (a, a + 0.25)
    nisbah = sama / max(len(words), 1)
    print(f"sari kata vs voiceover: {nisbah:.0%} perkataan padan tepat")
    if nisbah < 0.5:
        gagal("kurang separuh perkataan padan. Sari kata mesti ikut ayat sebenar dalam voiceover, ikut turutan.")
    out = []
    for i, line in enumerate(lines):
        ks = [k for k, (_, n) in enumerate(words) if n == i]
        if not ks:
            gagal(f"baris sari kata kosong: {line!r}")
        out.append((masa[ks[0]][0], masa[ks[-1]][1]))
    return out


def jeda_vo(vo):
    """bahagian senyap dalam voiceover, untuk letak potongan tepat di situ"""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(vo), "-af", "silencedetect=noise=-35dB:d=0.12", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    mula = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    tamat = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", log)]
    return list(zip(mula, tamat))


def susun(cfg, tr, vo_len, diam):
    """garis masa video: babak (a, e), sari kata, dan titik potong voiceover untuk jeda senyap"""
    babak = cfg["babak"]
    lines = [l for bk in babak for l in bk.get("sarikata", [])]
    if not lines:
        gagal("tiada sari kata dalam mana-mana babak")
    masa = padan(lines, tr)
    ekor = float(cfg.get("ekor", 1.0))
    potong, idx = [], 0                     # masa voiceover di mana setiap babak bermula
    for bk in babak:
        n = len(bk.get("sarikata", []))
        prev = masa[idx - 1][1] if idx else 0.0
        if n:
            cut = max(prev, masa[idx][0] - 0.1)
            if potong:                      # whisper boleh tersasar: rapatkan ke jeda sebenar yang terdekat
                dekat = [(s, t) for s, t in diam if s - 0.45 <= cut <= t + 0.45 and t - 0.06 > potong[-1] + 0.5]
                if dekat:
                    s, t = min(dekat, key=lambda j: abs(j[1] - cut))
                    cut = max(s + 0.02, t - 0.06)
                    masa[idx] = (max(cut + 0.04, min(masa[idx][0], cut + 0.1)), max(masa[idx][1], cut + 0.2))
            potong.append(0.0 if not potong else cut)
        else:
            if not bk.get("senyap"):
                gagal('babak tanpa sari kata perlukan "senyap": saat')
            potong.append(0.0 if not potong else prev + 0.1)
        idx += n
    total_senyap = sum(float(bk.get("senyap", 0)) for bk in babak)
    dur = round(vo_len + total_senyap + ekor, 2)
    mula, jeda, caps, milik, idx, lalu = [], [], [], [], 0, 0.0
    for b_i, (bk, cut) in enumerate(zip(babak, potong)):
        s = float(bk.get("senyap", 0))
        mula.append(round(cut + lalu, 3))
        if s:
            jeda.append((cut, s))
        lalu += s
        for line in bk.get("sarikata", []):
            caps.append([masa[idx][0] + lalu, masa[idx][1] + lalu, line])
            milik.append(b_i)
            idx += 1
    for i, c in enumerate(caps):            # baris kekal sampai baris seterusnya, kecuali ada jeda panjang
        nxt = caps[i + 1][0] if i + 1 < len(caps) else dur
        c[1] = nxt if nxt - c[1] < 0.7 or i + 1 == len(caps) else c[1] + 0.3
    masa_babak = [(a, mula[i + 1] if i + 1 < len(mula) else dur) for i, a in enumerate(mula)]
    for c, b_i in zip(caps, milik):         # sari kata habis bila babaknya habis
        c[1] = min(c[1], masa_babak[b_i][1])
    for i, (a, e) in enumerate(masa_babak):
        jenis = babak[i]["jenis"]
        if e - a < 1.2:
            print(f"AMARAN: babak {i + 1} ({jenis}) pendek sangat, {e - a:.1f}s. Gabungkan dengan jirannya.")
        if e - a > 7:
            print(f"AMARAN: babak {i + 1} ({jenis}) panjang, {e - a:.1f}s. Pecahkan jadi dua angle.")
        if i and jenis == babak[i - 1]["jenis"]:
            print(f"AMARAN: babak {i} dan {i + 1} sama-sama '{jenis}'. Tukar angle supaya tak boring.")
    return dur, masa_babak, caps, jeda


def tonjol(line, cfg):
    esc = B.esc(line)
    pairs = [(w, c) for c, ws in cfg.get("tonjol", {}).items() for w in ws]
    for w, c in sorted(pairs, key=lambda p: -len(p[0])):
        m = re.search(re.escape(B.esc(w)), esc, re.I)
        if m:
            kelas = " class='r'" if c in ("merah", "r") else ""
            return f"{esc[:m.start()]}<em{kelas}>{m.group(0)}</em>{esc[m.end():]}"
    return esc


# ---------- footage dalam telefon ----------
def klip(P, n, bk, dur, A):
    x, y, w, h = B.SCR
    senarai = bk.get("klip")
    if not senarai:
        gagal(f'babak {n} (telefon) perlukan "klip": [{{"fail": "...", "lencana": "SEBELUM"}}]')
    tetap = sum(float(k["tempoh"]) for k in senarai if "tempoh" in k)
    bebas = sum(1 for k in senarai if "tempoh" not in k)
    baki = max(dur - tetap, 0.6 * bebas) / max(bebas, 1)
    cmd, fc, masa, t = ["ffmpeg", "-y", "-loglevel", "error"], [], [], 0.0
    for i, k in enumerate(senarai):
        src = fail_projek(P, k["fail"], "klip")
        d = float(k.get("tempoh", baki))
        if i == len(senarai) - 1:
            d = max(dur - t, 0.3)
        slow = float(k.get("perlahan", 1))
        if src.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            cmd += ["-loop", "1", "-t", f"{d:.3f}", "-i", str(src)]
        else:
            cmd += ["-ss", str(k.get("mula", 0)), "-t", f"{d / slow:.3f}", "-i", str(src)]
        fc.append(f"[{i}:v]setpts={slow}*(PTS-STARTPTS),fps=30,scale={w}:{h}:force_original_aspect_ratio=increase,"
                  f"crop={w}:{h},setsar=1,tpad=stop_mode=clone:stop_duration={d:.3f},trim=0:{d:.3f},setpts=PTS-STARTPTS[v{i}]")
        masa.append((t, t + d))
        t += d
    fc.append("".join(f"[v{i}]" for i in range(len(senarai))) + f"concat=n={len(senarai)}:v=1,format=yuv420p[o]")
    out = A / f"klip{n}.mp4"
    run(cmd + ["-filter_complex", ";".join(fc), "-map", "[o]", "-an", "-c:v", "libx264", "-crf", "17", "-g", "15",
               "-movflags", "+faststart", str(out)])
    return out.name, masa


# ---------- audio ----------
def campur(P, cfg, A, vo, dur, jeda, cues):
    folder = P / "sfx"
    synth = A / "sfx"
    synth.mkdir(exist_ok=True)
    files = {}
    for name in {c[1] for c in cues}:
        own = next((folder / f"SFX_{name}{ext}" for ext in (".wav", ".mp3") if (folder / f"SFX_{name}{ext}").exists()), None)
        files[name] = own or sfx.tulis(name, synth)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(vo)]
    fc, labels = [], []
    # voiceover: tidak diproses, cuma dipotong di tempat jeda senyap
    titik = [0.0] + [c for c, _ in jeda] + [None]
    n = len(titik) - 1
    fc.append(f"[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit={n}" + "".join(f"[s{i}]" for i in range(n)))
    lalu = 0.0
    for i in range(n):
        a, b = titik[i], titik[i + 1]
        if i:
            lalu += jeda[i - 1][1]
        end = f":end={b:.3f}" if b is not None else ""
        if b is not None and b - a < 0.02:
            end = f":end={a + 0.02:.3f}"
        fc.append(f"[s{i}]atrim=start={a:.3f}{end},asetpts=PTS-STARTPTS,adelay={int((a + lalu) * 1000)}:all=1[v{i}]")
        labels.append(f"[v{i}]")
    k = 1
    if cfg.get("muzik"):
        muzik = fail_projek(P, cfg["muzik"], "muzik")
        vl, _ = loudness(vo)
        ml, _ = loudness(muzik)
        gain = (vl - float(cfg.get("muzik_bawah_db", 16))) - ml
        naik = "+".join(f"clip((t-{c + sum(s for _, s in jeda[:i]):.2f})/0.3,0,1)*clip(({c + sum(s for _, s in jeda[:i + 1]):.2f}-t)/0.3,0,1)"
                        for i, (c, _) in enumerate(jeda)) or "0"
        cmd += ["-stream_loop", "-1", "-ss", str(cfg.get("muzik_mula", 0)), "-i", str(muzik)]
        fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur},asetpts=PTS-STARTPTS,"
                  f"volume='pow(10,({gain:.2f}+8*({naik}))/20)':eval=frame,"
                  f"afade=t=in:d=0.3,afade=t=out:st={dur - 1.2:.2f}:d=1.2[m]")
        labels.append("[m]")
        k += 1
    for i, (t, name, ln) in enumerate(sorted(cues)):
        db, maks = CUE[name]
        ln = min(ln or maks, maks)
        cmd += ["-i", str(files[name])]
        fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{ln:.2f},asetpts=PTS-STARTPTS,"
                  f"afade=t=out:st={max(ln - .12, 0):.2f}:d=0.12,volume={db}dB,adelay={int(t * 1000)}:all=1[x{i}]")
        labels.append(f"[x{i}]")
        k += 1
    fc.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,apad=whole_dur={dur},atrim=0:{dur}[o]")
    raw = A / "mix_raw.wav"
    run(cmd + ["-filter_complex", ";".join(fc), "-map", "[o]", "-c:a", "pcm_f32le", str(raw)])
    loud, peak = loudness(raw)
    gain = min(-16 - loud, -1.0 - peak)     # gain lurus sahaja
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", f"volume={gain:.2f}dB", "-c:a", "pcm_s16le", str(A / "mix.wav")])
    raw.unlink()
    print(f"audio: SFX {len(cues)}, muzik {'ada' if cfg.get('muzik') else 'tiada'}, gain {gain:+.1f} dB")


# ---------- halaman ----------
def gelap(hex_):
    return "#" + "".join(f"{int(int(hex_[i:i + 2], 16) * .83):02X}" for i in (1, 3, 5))


def jenama(cfg):
    j = cfg.get("jenama", {})
    L.JENAMA["teks"] = B.esc(j.get("teks", ""))
    warna = j.get("warna", "#E3AA3B")
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", warna):
        gagal('"jenama.warna" mesti bentuk #RRGGBB')
    L.JENAMA["M"], L.JENAMA["M2"] = warna, j.get("warna2", gelap(warna))
    r, g, b = (int(warna[i:i + 2], 16) for i in (1, 3, 5))
    L.JENAMA["tulis"] = j.get("tulis", L.NAVY if 0.299 * r + 0.587 * g + 0.114 * b > 110 else "#FFFFFF")


def muat_logo(P, cfg):
    B.LOGO.clear()
    for nama, v in cfg.get("logo", {}).items():
        v = {"fail": v} if isinstance(v, str) else v
        p = fail_projek(P, v["fail"], f"logo {nama}")
        mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(p.suffix.lower())
        if not mime:
            gagal(f"logo {nama}: guna svg, png, jpg atau webp")
        data = p.read_bytes()
        if v.get("warna") and p.suffix.lower() == ".svg":          # logo satu warna: tukar tintanya
            data = data.replace(b"<svg ", f'<svg fill="{B.esc(v["warna"])}" '.encode(), 1)
        B.LOGO[nama] = (f"data:{mime};base64," + base64.b64encode(data).decode(), v.get("bingkai", True), v.get("latar"))


def clip(cid, a, e, inner, track=1, z=1, extra="scene"):
    return (f'<div id="{cid}" class="clip {extra}" style="z-index:{z}" data-start="{a:.3f}" '
            f'data-duration="{e - a:.3f}" data-track-index="{track}">{inner}</div>')


def svg(inner):
    return f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><g class="cam">{inner}</g></svg>'


def babak_tambahan(P):
    """babak rekaan sendiri: <projek>/babak_tambahan.py yang ada JENIS = {"nama": fungsi(c, a, e)}"""
    path = P / "babak_tambahan.py"
    if not path.exists():
        return
    print(f"memuatkan babak sendiri: {path}")
    spec_ = importlib.util.spec_from_file_location("babak_tambahan", path)
    mod = importlib.util.module_from_spec(spec_)
    sys.modules["babak"] = B
    spec_.loader.exec_module(mod)
    B.JENIS.update(mod.JENIS)


def bina(P):
    babak_tambahan(P)
    cfg = json.loads((P / "projek.json").read_text(encoding="utf-8"))
    if not cfg.get("babak"):
        gagal('projek.json perlukan senarai "babak"')
    for i, bk in enumerate(cfg["babak"], 1):
        if bk.get("jenis") not in B.JENIS:
            gagal(f"babak {i}: jenis {bk.get('jenis')!r} tidak dikenali. Pilihan: {', '.join(B.JENIS)}")
        for line in bk.get("sarikata", []):
            if len(line) > 28:
                gagal(f"babak {i}: baris sari kata terlalu panjang (maks 28 huruf, satu baris): {line!r}")
    vo = fail_projek(P, cfg.get("vo", "vo.mp3"), "voiceover")
    jenama(cfg)
    muat_logo(P, cfg)
    B.PROJEK = P

    H = P / "hf"
    A = H / "assets"
    A.mkdir(parents=True, exist_ok=True)
    shutil.copy(SKILL / "assets" / "gsap.min.js", A / "gsap.min.js")
    faces = ""
    for name, weight in [("Bold", 700), ("ExtraBold", 800), ("Black", 900)]:
        shutil.copy(SKILL / "assets" / "fonts" / f"Poppins-{name}.ttf", A / f"Poppins-{name}.ttf")
        faces += f"@font-face{{font-family:'Poppins';font-weight:{weight};src:url('assets/Poppins-{name}.ttf') format('truetype')}}\n"

    dur, masa, caps, jeda = susun(cfg, transkrip(P, cfg, vo), panjang(vo), jeda_vo(vo))
    clips, scenes, cues, jadual = [], [], [], []
    for n, (bk, (a, e)) in enumerate(zip(cfg["babak"], masa), 1):
        inner, spec, bunyi = B.JENIS[bk["jenis"]](bk, a, e)
        clips.append(clip(f"sc{n}", a, e, svg(inner)))
        scenes.append({"n": n, "a": round(a, 3), "e": round(e, 3), "spec": spec})
        jadual.append((n, bk["jenis"], a, e, " / ".join(bk.get("sarikata", []))))
        cues += [(round(min(t, dur - 0.1), 3), name, (e - a) if name == "clock" else None) for t, name in bunyi]
        if bk["jenis"] == "telefon":
            fail, bahagian = klip(P, n, bk, e - a, A)
            x, y, w, h = B.SCR
            clips.append(f'<video id="klip{n}" data-start="{a:.3f}" data-duration="{e - a:.3f}" data-track-index="2" muted playsinline preload="auto" '
                         f'src="assets/{fail}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:34px;object-fit:cover;z-index:2"></video>')
            for i, (m, (t0, t1)) in enumerate(zip(bk["klip"], bahagian)):
                clips.append(clip(f"fg{n}_{i}", a + t0, min(a + t1, e), svg(B.lapisan_depan(m, a + t0)), track=3, z=3))
                if i:
                    cues.append((a + t0, "chime" if m.get("kilau") else "whoosh", None))
    for i, (a, e, line) in enumerate(caps):
        clips.append(clip(f"cap{i}", a, min(e, dur), f"<span>{tonjol(line, cfg)}</span>", track=4, z=5, extra="cap"))

    campur(P, cfg, A, vo, dur, jeda, cues)
    data = {"dur": dur, "babak": scenes}
    js = (SKILL / "assets" / "rig.js").read_text(encoding="utf-8")
    html = f"""<!doctype html>
<html lang="{cfg.get('bahasa', 'ms')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080, height=1920">
<title>{B.esc(cfg.get('tajuk', P.name))}</title>
<script src="assets/gsap.min.js"></script>
<style>
{faces}*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#fff}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;background:#fff;font-family:'Poppins',sans-serif}}
.scene{{position:absolute;inset:0;overflow:hidden}}
svg{{display:block;font-family:'Poppins',sans-serif}}
.cap{{position:absolute;left:0;top:1520px;width:960px;display:flex;justify-content:center}}
.cap span{{display:block;white-space:nowrap;font-weight:800;font-size:56px;line-height:1.5;color:#161A2A}}
em{{font-style:normal;background:#4FA873;color:#fff;border-radius:12px;padding:0 10px}}em.r{{background:#D9605A}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
<svg width="0" height="0" style="position:absolute">{L.DEFS}</svg>
{chr(10).join(clips)}
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{dur}" data-track-index="9" data-volume="1"></audio>
</div>
<script>
const CFG = {json.dumps(data, ensure_ascii=False).replace("</", "<" + chr(92) + "/")};
{js}
</script>
</body>
</html>
"""
    (H / "index.html").write_text(html, encoding="utf-8")
    (H / "jadual.json").write_text(json.dumps({"dur": dur, "babak": jadual}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{dur:.1f}s, {len(cfg['babak'])} babak")
    for n, jenis, a, e, teks in jadual:
        print(f"  {n:>2}  {jenis:<9} {a:6.2f}-{e:6.2f}  {teks}")
    return H, cfg, dur, jadual


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    P = Path(sys.argv[1]).expanduser().resolve()
    mode = sys.argv[2] if len(sys.argv) > 2 else "semak"
    if mode not in ("semak", "papan", "render"):
        gagal("mod: semak, papan atau render")
    if not (P / "projek.json").exists():
        gagal(f"tiada {P / 'projek.json'}")
    for tool in ("ffmpeg", "ffprobe", "npx"):
        if not shutil.which(tool):
            gagal(f"'{tool}' belum dipasang (lihat bahagian Keperluan dalam SKILL.md)")
    H, cfg, dur, jadual = bina(P)
    run(HF + ["check"], cwd=H)
    if mode == "papan":
        at = ",".join(f"{a + (e - a) * p:.2f}" for _, _, a, e, _ in jadual for p in (0.45, 0.88))
        run(HF + ["snapshot", "--at", at], cwd=H)
        arah = sorted((H / ".hyperframes" / "artifacts" / "snapshots").glob("*/"), key=lambda p: p.stat().st_mtime)
        if arah:
            papan = P / "storyboard"
            shutil.rmtree(papan, ignore_errors=True)
            shutil.copytree(arah[-1], papan)
            print(f"\nstoryboard: {papan} (contact-sheet*.jpg; dua gambar setiap babak ikut turutan, gambar terakhir tambahan)")
    if mode == "render":
        out = P / "output"
        out.mkdir(exist_ok=True)
        nama = re.sub(r"[^a-z0-9]+", "_", cfg.get("tajuk", P.name).lower()).strip("_") or "video"
        v = 1
        while (out / f"{nama}_v{v}.mp4").exists():
            v += 1
        mp4 = out / f"{nama}_v{v}.mp4"
        run(HF + ["render", "--fps", "30", "--quality", "high", "-o", str(mp4)], cwd=H)
        info = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate:format=duration",
                    "-of", "compact=p=0:nk=0", str(mp4)], capture_output=True, text=True).stdout.strip()
        loud, peak = loudness(mp4)
        print(f"\nSIAP: {mp4}\n{info}\naudio {loud:.1f} LUFS, puncak {peak:.1f} dB")


if __name__ == "__main__":
    main()
