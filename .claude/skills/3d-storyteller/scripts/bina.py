#!/usr/bin/env python3
"""3D Storyteller: bina video kartun 3D daripada satu folder projek (projek.json + babak.js).

  bina.py semak                      semak komputer (sekali sahaja, sebelum projek pertama)
  bina.py <projek> baru              buat folder projek baru daripada template
  bina.py <projek> transkrip         VO -> words.json + masa setiap ayat
  bina.py <projek> lihat 3 5:1.2     gambar pantas babak 3 (tengah) dan babak 5 pada 1.2 s  [--w 432]
  bina.py <projek> papan [--only 3]  storyboard: satu gambar setiap babak + sari kata -> storyboard/
  bina.py <projek> uji [3 5]         ujian gerakan: 6 gambar setiap babak, saiz kecil
  bina.py <projek> render [3 5]      semua frame 1080x1920 (boleh sambung semula)  [--semula 3,5|semua] [--kekal]
  bina.py <projek> bunyi             campur VO + lagu + SFX sahaja
  bina.py <projek> siap              cantum frame + sari kata + bunyi -> output/, dan semak hasilnya
"""
import argparse, concurrent.futures as cf, difflib, hashlib, html as H_, importlib.util, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
VER = os.environ.get("HF_VERSION", "0.10.68")
HF = [shutil.which("npx") or "npx", "--yes", f"hyperframes@{VER}"]
FPS = 30


def gagal(m): raise SystemExit("RALAT: " + m)
def run(c, **k): return subprocess.run([str(x) for x in c], **k)
def teks(c, **k): return run(c, capture_output=True, text=True, **k)
def panjang(f): return float(teks(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout.strip() or 0)


# ---------- projek ----------
class Projek:
    def __init__(s, P):
        s.P = P; j = P / "projek.json"
        if not j.exists(): gagal(f"tiada {j}. Mula dengan: bina.py {P} baru")
        try: s.cfg = json.loads(j.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e: gagal(f"projek.json rosak: {e}")
        c = s.cfg; vos = c.get("vo") or []; s.vos = [[vos, 0, 0]] if isinstance(vos, str) else [(list(q) + [0, 0])[:3] if isinstance(q, list) else [q, 0, 0] for q in vos]
        for f, *_ in s.vos:
            if not (P / f).exists(): gagal(f"voiceover tiada: {P / f}")
        s.babak = c.get("babak") or gagal("projek.json perlukan senarai babak")
        hujung = max([b[1] + panjang(P / b[0]) for b in s.vos], default=0)
        s.tempoh = float(c.get("tempoh") or (hujung + float(c.get("ekor", .6)) if hujung else 0))
        if not s.tempoh: gagal('tiada VO: letak "tempoh" (saat) dalam projek.json')
        m = [float(b["mula"]) for b in s.babak]; ids = [b["id"] for b in s.babak]
        if m[0] != 0 or any(b <= a for a, b in zip(m, m[1:])): gagal('"mula" babak mesti bermula 0 dan menaik')
        if len(set(ids)) != len(ids): gagal('"id" babak mesti unik')
        if m[-1] >= s.tempoh: gagal(f"babak terakhir bermula {m[-1]}s tapi video cuma {s.tempoh:.2f}s")
        for b, a, z in zip(s.babak, m, m[1:] + [s.tempoh]):
            b["a"], b["z"], b["D"], b["N"] = a, z, z - a, round(z * FPS) - round(a * FPS)
        s.n = {b["id"]: b for b in s.babak}; s.total = sum(b["N"] for b in s.babak)
        s.C = Path.home() / ".cache/3d-storyteller" / (re.sub(r"[^\w-]", "_", P.name) + "_" + hashlib.md5(str(P).encode()).hexdigest()[:6])

    def pilih(s, ids):
        o = [int(i) for i in ids] or [b["id"] for b in s.babak]
        for i in o:
            if i not in s.n: gagal(f"babak {i} tiada dalam projek.json")
        return o

    def kod(s):  # cap jari kod: berubah bila babak.js, kit atau gambar berubah
        h = hashlib.md5()
        for f in sorted([*s.P.glob("*.js"), *(s.P / "kit").glob("*.js"), *(s.P / "gambar").glob("*")]):
            if f.is_file(): h.update(f.name.encode()); h.update(f.read_bytes())
        return h.hexdigest()[:12]


def film(p, out, had, **o):
    r = run(["node", SKILL / "scripts/film.mjs", p.P, out, json.dumps(o)], capture_output=True, text=True, env={**os.environ, "MAX": str(had)})
    return r.returncode, (r.stdout + r.stderr).strip()


def ringkas(t): return "\n".join("   " + l[:300] for l in t.splitlines()[-8:])


def selari(kerja, n=2):
    """jalankan n render serentak (2 paling sesuai; lebih dari itu GPU berebut)"""
    ok = True
    with cf.ThreadPoolExecutor(n) as ex:
        for nama, (kod, log) in zip([k[0] for k in kerja], ex.map(lambda k: k[1](), kerja)):
            print(f"babak {nama}: {'ok' if not kod else 'GAGAL'}\n{ringkas(log)}" if kod else f"babak {nama}: ok {log.splitlines()[-1] if log else ''}", flush=True); ok &= not kod
    return ok


# ---------- sari kata ----------
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())


def transkrip(p, paksa=False):
    f = p.P / "words.json"
    if f.exists() and not paksa: return json.loads(f.read_text(encoding="utf-8"))
    if not p.vos: return []
    out = []; bahasa = p.cfg.get("bahasa", "ms")
    for nama, mula, _ in p.vos:
        W = None; hub = Path.home() / ".cache/huggingface/hub"
        model = p.cfg.get("model") or next((m for m in ("large-v3", "medium") if (hub / f"models--Systran--faster-whisper-{m}").exists()), None)
        if importlib.util.find_spec("faster_whisper") and model:
            import numpy as np
            from faster_whisper import WhisperModel
            a = np.frombuffer(run(["ffmpeg", "-loglevel", "error", "-i", p.P / nama, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
            print(f"transkrip {nama} dengan {model}...", flush=True)
            seg, _ = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=8).transcribe(a, language=bahasa, word_timestamps=True, vad_filter=False)
            W = [[w.start, w.end, w.word.strip()] for s in seg for w in s.words]
        else:
            d = p.C / "transkrip"; d.mkdir(parents=True, exist_ok=True); run(HF + ["transcribe", p.P / nama, "--dir", d, "--model", model or "small", "--language", bahasa], check=True)
            j = json.loads((d / "transcript.json").read_text(encoding="utf-8")); W = [[w["start"], w["end"], w.get("text", w.get("word", ""))] for w in (j["words"] if isinstance(j, dict) else j)]
        out += [[round(a + mula, 2), round(b + mula, 2), t] for a, b, t in W if norm(t)]
    f.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8"); return out


def sarikata(p):
    """[(mula, tamat, teks, y)]. Baris tanpa masa dipadankan dengan perkataan VO ikut turutan."""
    B = [({"teks": x} if isinstance(x, str) else {"mula": x[0], "tamat": x[1], "teks": x[2]} if isinstance(x, list) else dict(x)) for x in p.cfg.get("sarikata", [])]
    cari = [b for b in B if "mula" not in b]
    if cari:
        tr = [(norm(t), a, b) for a, b, t in transkrip(p)]
        if not tr: gagal("sari kata tanpa masa perlukan VO (atau tulis [mula, tamat, \"teks\"])")
        W = [(norm(w), i) for i, b in enumerate(cari) for w in b["teks"].replace("*", "").split() if norm(w)]; M = [None] * len(W); sama = 0
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [w for w, _ in W], [t[0] for t in tr], autojunk=False).get_opcodes():
            if tag == "equal":
                for k in range(i2 - i1): M[i1 + k] = tr[j1 + k][1:]
                sama += i2 - i1
            elif tag == "replace":
                a, b = tr[j1][1], tr[j2 - 1][2]; d = (b - a) / (i2 - i1)
                for k in range(i2 - i1): M[i1 + k] = (a + k * d, a + (k + 1) * d)
        for i, m in enumerate(M):
            if m is None: a = next((M[k][1] for k in range(i - 1, -1, -1) if M[k]), 0); M[i] = (a, a + .25)
        if sama < .5 * len(W): gagal(f"cuma {sama}/{len(W)} perkataan sari kata padan dengan VO. Sari kata mesti ikut ayat sebenar dalam VO, ikut turutan.")
        for i, b in enumerate(cari):
            k = [M[n] for n, (_, q) in enumerate(W) if q == i]
            if not k: gagal(f"baris sari kata kosong: {b}")
            b["mula"], b["tamat"] = k[0][0], k[-1][1]
    B.sort(key=lambda b: b["mula"]); o = []
    for i, b in enumerate(B):
        nx = B[i + 1]["mula"] if i + 1 < len(B) else p.tempoh; z = nx if nx - b["tamat"] < .7 else b["tamat"] + .3
        if len(b["teks"].replace("*", "")) > 34: print(f"AMARAN: sari kata panjang, pecahkan: {b['teks']}")
        o.append((round(b["mula"], 2), round(min(z, p.tempoh), 2), b["teks"], b.get("y")))
    return o


def halaman(p, dst, media, audio):
    caps = sarikata(p); D = round(p.tempoh, 3); w = p.cfg.get("sarikata_warna", "#ffd23f")
    hl = lambda s: "".join(f"<mark>{H_.escape(x)}</mark>" if i % 2 else H_.escape(x) for i, x in enumerate(s.split("*")))
    els = "".join(f'<div class="clip cap" id="c{i}" data-start="{a}" data-duration="{max(z - a, .1):.2f}" data-track-index="3"' + (f' style="top:{y}px"' if y else "") + f'><span>{hl(t)}</span></div>\n' for i, (a, z, t, y) in enumerate(caps))
    au = f'<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="0"></audio>' if audio else ""
    (dst / "assets").mkdir(parents=True, exist_ok=True); shutil.copy(p.P / "kit/Montserrat-Black.ttf", dst / "assets/Montserrat-Black.ttf")
    (dst / "index.html").write_text(f"""<!doctype html>
<html lang="{p.cfg.get('bahasa', 'ms')}"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:'Montserrat';font-weight:900;src:url('assets/Montserrat-Black.ttf') format('truetype')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0b1030}}
#root{{position:relative;width:1080px;height:1920px;font-family:Montserrat,sans-serif;color:#fff}}
.shot{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.cap{{position:absolute;left:0;width:1080px;text-align:center;top:{p.cfg.get('sarikata_y', 1330)}px;padding:0 90px}}
.cap span{{display:inline-block;text-wrap:balance;font-size:66px;font-weight:900;line-height:1.16;paint-order:stroke fill;-webkit-text-stroke:12px #10142c;text-shadow:0 8px 18px rgba(0,0,0,.5)}}
mark{{color:{w};background:none;white-space:nowrap}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{media}{els}{au}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{json.dumps([c[0] for c in caps])}.forEach((t, i) => tl.fromTo("#c" + i + " span", {{ scale: 0.82, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.14, ease: "back.out(2)", immediateRender: false }}, t));
tl.set({{}}, {{}}, {D});
window.__timelines["main"] = tl;
</script>
</body></html>""", encoding="utf-8")


# ---------- arahan ----------
def semak():
    ok = True
    def t(n, b, cara=""):
        nonlocal ok; ok &= bool(b); print(("ada   " if b else "TIADA ") + n + ("" if b else f"  -> {cara}"))
    v = teks(["node", "--version"]).stdout.strip() if shutil.which("node") else ""; t(f"Node.js 22+ ({v})", v and int(v[1:].split(".")[0]) >= 22, "pasang Node 22 atau lebih baru")
    for x in ("ffmpeg", "ffprobe", "npx"): t(x, shutil.which(x), "pasang ffmpeg" if x != "npx" else "ikut sekali dengan Node")
    for m in ("numpy", "PIL"): t("Python " + m, importlib.util.find_spec(m), f"{sys.executable} -m pip install {'pillow' if m == 'PIL' else m}")
    t("faster-whisper (pilihan, untuk sari kata BM)", True if importlib.util.find_spec("faster_whisper") else True)
    if not ok: gagal("pasang yang TIADA dulu")
    run(HF + ["--version"], check=True); run(HF + ["browser", "ensure"], check=True)
    d = Path.home() / ".cache/3d-storyteller/semak"; shutil.rmtree(d, ignore_errors=True); shutil.copytree(SKILL / "template", d)
    class S: P = d
    a = time.time(); k, log = film(S, d / "out", 180, id=1, dur=2, w=432, frames=[0, 1, 2]); print(ringkas(log))
    if k: gagal("render ujian gagal. Style ini perlukan komputer dengan GPU; sesi cloud atau phone tak boleh render. Kalau ini laptop kau, lihat references/masalah.md")
    print(f"SEDIA. Gambar ujian: {d / 'out/s01_0000.jpg'} ({time.time() - a:.0f}s)")


def baru(P):
    if (P / "projek.json").exists() or (P / "kit").exists(): gagal(f"{P} sudah ada projek; tak diusik")
    P.mkdir(parents=True, exist_ok=True); shutil.copytree(SKILL / "template", P, dirs_exist_ok=True)
    for d in ("gambar", "sfx", "output"): (P / d).mkdir(exist_ok=True)
    print(f"projek baru: {P}\nLetak vo.mp3 (dan lagu.mp3), lepas tu isi projek.json dan babak.js")


def frame_tunjuk(b, t=None):
    t = b["D"] * .55 if t is None and b.get("tunjuk") is None else float(b["tunjuk"] if t is None else t); return max(0, min(b["N"] - 1, round(t * FPS)))


def lihat(p, ids, w):
    d = p.C / "lihat"; d.mkdir(parents=True, exist_ok=True); K, F = [], []
    for x in ids or [str(b["id"]) for b in p.babak]:
        i, _, t = x.partition(":"); i = p.pilih([i])[0]; b = p.n[i]; f = frame_tunjuk(b, t or None); F.append((i, d / f"s{i:02d}_{f:04d}.jpg", f))
        K.append((x, lambda i=i, b=b, f=f: film(p, d, 120, id=i, dur=b["D"], w=w, samples=16, frames=[f])))
    for _, f, _ in F: f.unlink(missing_ok=True)
    ok = selari(K); helai([(f"babak {i}  {n / FPS:.1f}s", [f]) for i, f, n in F if f.exists()], p.P / "semak_lihat.jpg", baris=False)
    if not ok: raise SystemExit(1)


def helai(R, out, baris=True, W=270):
    """kepingan gambar: satu baris setiap babak (uji), atau grid (lihat)"""
    from PIL import Image, ImageDraw
    if not R: gagal("tiada gambar dihasilkan")
    H = W * 16 // 9; L = [(n, f) for n, fs in R for f in fs]; c = max(len(fs) for _, fs in R) if baris else min(6, len(L)); r = len(R) if baris else -(-len(L) // c)
    im = Image.new("RGB", (c * W, r * (H + 22)), "white"); d = ImageDraw.Draw(im); q = 0
    for y, (n, fs) in enumerate(R):
        for x, f in enumerate(fs):
            X, Y = (x, y) if baris else (q % c, q // c); q += 1
            im.paste(Image.open(f).convert("RGB").resize((W, H)), (X * W, Y * (H + 22) + 22)); d.text((X * W + 6, Y * (H + 22) + 5), n if baris is False or x == 0 else "", fill="black")
    im.save(out, quality=88); print(out)


def uji(p, ids):
    d = p.C / "uji"; d.mkdir(parents=True, exist_ok=True); K, R = [], []
    for i in p.pilih(ids):
        b = p.n[i]; F = sorted({round(k * (b["N"] - 1) / 5) for k in range(6)}); R.append((f"babak {i} ({b['D']:.1f}s)", [d / f"s{i:02d}_{f:04d}.jpg" for f in F])); [f.unlink(missing_ok=True) for f in R[-1][1]]
        K.append((i, lambda i=i, b=b, F=F: film(p, d, 160, id=i, dur=b["D"], w=360, samples=12, frames=F)))
    ok = selari(K); helai([(n, [f for f in fs if f.exists()]) for n, fs in R if any(f.exists() for f in fs)], p.P / "semak_uji.jpg", W=200)
    if not ok: raise SystemExit(1)


def papan(p, only):
    d = p.C / "papan"; d.mkdir(parents=True, exist_ok=True); D = p.P / "papan"; A = D / "assets"; A.mkdir(parents=True, exist_ok=True)
    pilih = p.pilih(only); baki = [b["id"] for b in p.babak if b["id"] in pilih or not (A / f"b{b['id']}.jpg").exists()]
    K = [(i, lambda i=i: film(p, d, 160, id=i, dur=p.n[i]["D"], w=720, samples=24, frames=[frame_tunjuk(p.n[i])])) for i in baki]
    if not selari(K): raise SystemExit(1)
    for i in baki: shutil.copy(d / f"s{i:02d}_{frame_tunjuk(p.n[i]):04d}.jpg", A / f"b{i}.jpg")
    halaman(p, D, "".join(f'<img class="clip shot" id="s{b["id"]}" src="assets/b{b["id"]}.jpg" data-start="{b["a"]}" data-duration="{b["D"]:.3f}" data-track-index="1" alt=""/>\n' for b in p.babak), False)
    caps = sarikata(p); lama = p.P / "papan/storyboard/storyboard.json"; v = json.loads(lama.read_text())["version"] + 1 if lama.exists() else 1; fr = []
    for n, b in enumerate(p.babak, 1):
        t = min(b["a"] + frame_tunjuk(b) / FPS, b["z"] - .05); c = next((x for x in caps if x[0] + .15 <= t < x[1]), None)
        if not c: c = next((x for x in caps if b["a"] <= x[0] < b["z"] - .3), None); t = min(c[0] + .3, b["z"] - .05) if c else t   # tunjuk babak bersama sari katanya
        fr.append({"n": n, "t": round(t, 3), "line": " ".join(x[2].replace("*", "") for x in caps if b["a"] - .1 <= x[0] < b["z"] - .1), "visual": f"[babak {b['id']}] {b.get('visual', '')}", "changed": bool(only) and b["id"] in baki})
    lama.parent.mkdir(exist_ok=True); lama.write_text(json.dumps({"title": p.cfg.get("tajuk", p.P.name), "version": v, "frames": fr}, ensure_ascii=False, indent=1), encoding="utf-8")
    run([sys.executable, SKILL / "scripts/papan.py", D], check=True, env={**os.environ, "HF": " ".join(["npx", "--yes", f"hyperframes@{VER}"])})
    S = p.P / "storyboard"; S.mkdir(exist_ok=True)
    for f in [*(D / "storyboard").glob(f"storyboard_v{v}_*.jpg"), D / "storyboard/STORYBOARD.md"]: shutil.copy(f, S / f.name); print(S / f.name)


def render(p, ids, semula, kekal):
    d = p.C / "final"; d.mkdir(parents=True, exist_ok=True); kod = p.kod(); mf = d / "kod.json"; M = json.loads(mf.read_text()) if mf.exists() else {}; pilih = p.pilih(ids)
    buang = [str(b["id"]) for b in p.babak] if semula == "semua" else [x for x in (semula or "").split(",") if x]
    for i in p.pilih(buang) if buang else []: [f.unlink() for f in d.glob(f"s{i:02d}_*.jpg")]; M.pop(str(i), None)
    f = lambda i, n: d / f"s{i:02d}_{n:04d}.jpg"; tanda = lambda i: [kod, p.n[i]["N"]]
    ada = [i for i in pilih if any(d.glob(f"s{i:02d}_*.jpg"))]; tempoh = [i for i in ada if M.get(str(i), tanda(i))[1] != p.n[i]["N"]]
    if tempoh: gagal(f"tempoh babak {tempoh} berubah sejak frame dibuat. Jalankan semula dengan --semula {','.join(map(str, tempoh))}")
    beza = [i for i in ada if M.get(str(i), tanda(i))[0] != kod]
    if beza and not kekal: gagal(f"kod berubah sejak frame babak {beza} dibuat. --semula 3,5 untuk babak yang memang berubah, tambah --kekal untuk guna frame lama babak lain")
    for i in pilih: M[str(i)] = tanda(i)
    mf.write_text(json.dumps(M)); belum = lambda i: [n for n in range(p.n[i]["N"]) if not (f(i, n).exists() and f(i, n).stat().st_size > 9000)]
    baki = {i: belum(i) for i in pilih}; n = sum(map(len, baki.values())); t0 = time.time(); print(f"{n} frame perlu dirender ({len(pilih)} babak)", flush=True)
    def satu(i):
        log = ""
        for _ in range(3):
            m = belum(i)
            if not m: return 0, log
            _, log = film(p, d, 90 + len(m) * 10, id=i, dur=p.n[i]["D"], w=1080, samples=14, frames=m)
        return (1 if belum(i) else 0), log
    if n: sarikata(p); bunyi(p, p.C / "bunyi")   # kesan salah tulis sebelum render yang lama
    ok = selari([(i, lambda i=i: satu(i)) for i in sorted(pilih, key=lambda i: -len(baki[i])) if baki[i]]); t = time.time() - t0
    print(f"{'SEMUA FRAME SIAP' if ok else 'ADA YANG GAGAL'}: {n} frame, {t / 60:.1f} minit" + (f", {t / n:.2f}s setiap frame" if n else ""))
    if not ok: raise SystemExit(1)


def bunyi(p, dst):
    import bunyi as Y
    if p.vos or p.cfg.get("lagu") or p.cfg.get("sfx"): print("bunyi:", Y.campur(p.P, p.cfg, p.tempoh, dst)); return True
    return False


def siap(p):
    d = p.C / "final"; D = p.P / "akhir"; A = D / "assets"; A.mkdir(parents=True, exist_ok=True); L = []; hilang = 0; lembut = []
    for b in p.babak:
        if b.get("lembut") and L: lembut.append((len(L), L[-1]))
        for n in range(b["N"]): f = d / f"s{b['id']:02d}_{n:04d}.jpg"; hilang += not f.exists(); L.append(f)
    if hilang: gagal(f"{hilang} frame belum ada. Jalankan render dulu")
    kod = p.kod(); lain = [i for i, (k, _) in json.loads((d / "kod.json").read_text()).items() if k != kod and int(i) in p.n]
    if lain: print(f"NOTA: frame babak {lain} dibuat dengan kod terdahulu (--kekal)")
    S = d / "seq"; shutil.rmtree(S, ignore_errors=True); S.mkdir()
    for i, f in enumerate(L): os.symlink(f, S / f"{i:05d}.jpg")
    if lembut:
        from PIL import Image
        for i0, f0 in lembut:
            X = Image.open(f0).convert("RGB")
            for k in range(7): q = S / f"{i0 + k:05d}.jpg"; u = (k + 1) / 8; Y = Image.open(L[i0 + k]).convert("RGB"); q.unlink(); Image.blend(X, Y, u * u * (3 - 2 * u)).save(q, quality=97)
    def video(): run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", FPS, "-i", S / "%05d.jpg", "-vf", "scale=1080:1920:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "13", "-g", FPS, "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", A / "film.mp4"], check=True)
    with cf.ThreadPoolExecutor(2) as ex: a = ex.submit(video); b = ex.submit(bunyi, p, A); a.result(); au = b.result()
    halaman(p, D, f'<video class="clip shot" id="film" src="assets/film.mp4" data-start="0" data-duration="{len(L) / FPS:.3f}" data-track-index="1" muted playsinline></video>\n', au)
    r = teks(HF + ["lint"], cwd=D); print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:])
    nama = re.sub(r"[^a-z0-9]+", "_", p.cfg.get("tajuk", p.P.name).lower()).strip("_") or "video"; O = p.P / "output"; O.mkdir(exist_ok=True); v = 1
    while (O / f"{nama}_v{v}.mp4").exists(): v += 1
    out = O / f"{nama}_v{v}.mp4"; run(HF + ["render", "-o", out, "-f", FPS, "--crf", "17", "-w", "4", "--quiet"], cwd=D, check=True)
    br = int(min(4600, 26.5 * 8192 / p.tempoh)); tel = O / f"{nama}_v{v}_telefon.mp4"
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", out, "-c:v", "libx264", "-preset", "medium", "-b:v", f"{br}k", "-maxrate", f"{int(br * 1.5)}k", "-bufsize", f"{br * 2}k", "-c:a", "copy", "-movflags", "+faststart", tel], check=True)
    # semakan
    i = json.loads(teks(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,nb_frames,duration", "-of", "json", out]).stdout)["streams"]; V = next(s for s in i if s["codec_type"] == "video")
    lg = teks(["ffmpeg", "-hide_banner", "-i", out, "-vf", "scale=270:-2,blackdetect=d=0.1:pix_th=0.08,freezedetect=n=-60dB:d=0.4", *(["-af", "ebur128=peak=true"] if au else []), "-f", "null", "-"]).stderr
    masalah = []; beza = abs(int(V["nb_frames"]) - len(L))
    if beza > 1: masalah.append(f"jumlah frame {V['nb_frames']}, sepatutnya {len(L)}")
    if (V["width"], V["height"]) != (1080, 1920): masalah.append("saiz bukan 1080x1920")
    masalah += [f"gambar hitam pada {x}s" for x in re.findall(r"black_start:([\d.]+)", lg)] + [f"gambar beku pada {x}s" for x in re.findall(r"freeze_start: ([\d.]+)", lg)]
    if au and "Summary:" in lg: s = lg[lg.rindex("Summary:"):]; print("kekuatan bunyi", re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1), "LUFS, puncak", re.search(r"Peak:\s+(-?[\d.]+)", s).group(1), "dB")
    T = [p.tempoh * (k + .5) / 18 for k in range(18)]; q = p.C / "akhir"; shutil.rmtree(q, ignore_errors=True); q.mkdir()
    for k, t in enumerate(T): run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", out, "-frames:v", "1", "-vf", "scale=540:-2", "-update", "1", q / f"{k:02d}.jpg"])
    helai([(f"{t:.1f}s", [q / f"{k:02d}.jpg"]) for k, t in enumerate(T) if (q / f"{k:02d}.jpg").exists()], p.P / "semak_akhir.jpg", baris=False)
    print("SEMAKAN: " + ("; ".join(masalah) if masalah else "tiada frame hitam atau beku, saiz dan jumlah frame betul")); print(f"{out}  ({out.stat().st_size / 1e6:.0f} MB, {p.tempoh:.1f}s)\n{tel}  ({tel.stat().st_size / 1e6:.0f} MB)")
    if masalah: raise SystemExit(1)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"): return print(__doc__)
    if sys.argv[1] == "semak": return semak()
    a = argparse.ArgumentParser(usage=__doc__); a.add_argument("projek"); a.add_argument("arahan", choices=["baru", "transkrip", "lihat", "papan", "uji", "render", "bunyi", "siap"]); a.add_argument("ids", nargs="*"); a.add_argument("--w", type=int, default=432); a.add_argument("--only"); a.add_argument("--semula"); a.add_argument("--kekal", action="store_true")
    o = a.parse_args(); P = Path(o.projek).expanduser().resolve()
    if o.arahan == "baru": return baru(P)
    p = Projek(P)
    if o.arahan == "transkrip":
        for w in transkrip(p, True): print(f"{w[0]:7.2f} {w[1]:7.2f}  {w[2]}")
    elif o.arahan == "lihat": lihat(p, o.ids, o.w)
    elif o.arahan == "papan": papan(p, [x for x in (o.only or "").split(",") if x] or o.ids)
    elif o.arahan == "uji": uji(p, o.ids)
    elif o.arahan == "render": render(p, o.ids, o.semula, o.kekal)
    elif o.arahan == "bunyi": bunyi(p, p.P / "akhir/assets")
    else: siap(p)


if __name__ == "__main__": main()
