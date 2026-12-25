"""Campuran audio 3D Storyteller: VO (tak diproses) + lagu + kesan bunyi.
SFX: fail sfx/<nama>.wav|mp3 dalam projek didahulukan; kalau tiada, bunyi disintesis di sini (tiada lesen diperlukan)."""
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 48000
db = lambda d: 10 ** (d / 20)


def muat(f):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if r.returncode or not r.stdout:
        raise SystemExit(f"RALAT: tak dapat baca audio {f}: {r.stderr.decode()[-200:]}")
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(np.float64)


def simpan(f, x):
    i = (np.clip(x, -1, 1) * 8388607).astype("<i4")
    with wave.open(str(f), "wb") as w:
        w.setnchannels(2); w.setsampwidth(3); w.setframerate(SR)
        w.writeframes(i.reshape(-1, 1).view(np.uint8).reshape(-1, 4)[:, :3].tobytes())


def lp(x, fc, o=1):
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR); H = 1 / np.sqrt(1 + (f / fc) ** (4 * o))
    return np.fft.irfft((X.T * H).T, len(x), axis=0)


hp = lambda x, fc: x - lp(x, fc)


def env(n, a, r):
    e = np.ones(n); A = min(int(a * SR), n); B = min(int(r * SR), n)
    if A: e[:A] *= np.linspace(0, 1, A) ** 1.5
    if B: e[n - B:] *= np.linspace(1, 0, B) ** 1.5
    return e


# ---------- bunyi sintesis ----------
def _t(d): return np.arange(int(d * SR)) / SR
def _r(d, s=1): return np.random.default_rng(s).normal(size=int(d * SR))
def _nada(t, f, k): return np.sin(2 * np.pi * f * t) * np.exp(-t * k)
def _taruh(y, x, t, g=1.0):
    i = int(t * SR); n = min(len(x), len(y) - i)
    if n > 0: y[i:i + n] += x[:n] * g


def whoosh():
    t = _t(.6); u = t / .6; x = _r(.6, 7); y = lp(x, 900) * (1 - u) + lp(x, 3800) * u
    return hp(y, 180) * np.sin(np.pi * u) ** 2


def boom():
    t = _t(1.5); ph = np.cumsum(48 * (1 + 2.6 * np.exp(-t * 30))) / SR
    return np.tanh(1.6 * (np.sin(2 * np.pi * ph) * np.exp(-t * 3.4) + .5 * lp(_r(1.5, 2), 900) * np.exp(-t * 26)))


def pop():
    t = _t(.16); return np.sin(2 * np.pi * np.cumsum(240 + 520 * np.minimum(t / .05, 1)) / SR) * np.exp(-t * 26)


def klik():
    t = _t(.06); return _nada(t, 1700, 130) + .6 * hp(_r(.06, 3), 2500) * np.exp(-t * 260)


def kilau():
    y = np.zeros(int(1.7 * SR))
    for i, f in enumerate([1319, 1760, 2093, 2637, 3520]):
        t = _t(1.2); _taruh(y, _nada(t, f, 4) + .3 * _nada(t, f * 2.01, 7), i * .07, .7)
    return y


def kayu():
    t = _t(.3); return _nada(t, 210, 28) + .6 * _nada(t, 520, 45) + .5 * lp(_r(.3, 5), 2600) * np.exp(-t * 70)


def pecah():
    y = np.zeros(int(1.4 * SR)); r = np.random.default_rng(9)
    for i in range(26):
        t = _t(.16); _taruh(y, _nada(t, r.uniform(160, 900), 35) + hp(_r(.16, 40 + i), 700) * np.exp(-t * 60), r.uniform(0, .8) ** 1.6, r.uniform(.3, 1))
    return y


def guruh():
    t = _t(3.4); g = np.interp(t, np.linspace(0, 3.4, 40), np.random.default_rng(4).uniform(.35, 1, 40))
    return lp(_r(3.4, 6), 170) * 6 * g * np.exp(-t * 1.1) + hp(lp(_r(3.4, 8), 2400), 300) * np.exp(-t * 9) * .9


def ombak():
    t = _t(8); return hp(lp(_r(8, 11), 1500), 120) * (.35 + .65 * np.sin(np.pi * t / 4) ** 2)


def angin():
    t = _t(8); return hp(lp(_r(8, 12), 620), 90) * (.6 + .4 * np.sin(2 * np.pi * t / 4 + 1))


def hujan(): return hp(lp(_r(8, 13), 7000), 900)


def api():
    y = lp(_r(6, 14), 420) * 1.2; r = np.random.default_rng(15)
    for i in range(150):
        t = _t(.02); _taruh(y, hp(_r(.02, 100 + i), 1500) * np.exp(-t * 300), r.uniform(0, 5.9), r.uniform(.2, 1.2))
    return y


def burung():
    y = np.zeros(8 * SR); r = np.random.default_rng(16)
    for a in np.arange(.2, 7.4, .55):
        f0 = r.uniform(2300, 4200)
        for k in range(r.integers(2, 6)):
            t = _t(.09); _taruh(y, np.sin(2 * np.pi * np.cumsum(f0 + 900 * np.sin(np.pi * t / .09)) / SR) * np.sin(np.pi * t / .09) ** 2, a + r.uniform(0, .2) + k * .11, r.uniform(.2, .8))
    return y


def sayap():
    y = np.zeros(int(2 * SR))
    for i in range(3): t = _t(.5); _taruh(y, lp(_r(.5, 20 + i), 480) * np.sin(np.pi * t / .5) ** 3, i * .62)
    return y


SINTESIS = {f.__name__: f for f in (whoosh, boom, pop, klik, kilau, kayu, pecah, guruh, ombak, angin, hujan, api, burung, sayap)}
LATAR = {"ombak", "angin", "hujan", "api", "burung"}   # bunyi latar: diulang ikut "tempoh"


def ambil_sfx(P, nama):
    for e in (".wav", ".mp3", ".m4a"):
        if (P / "sfx" / (nama + e)).exists():
            return muat(P / "sfx" / (nama + e))
    if nama not in SINTESIS:
        raise SystemExit(f"RALAT: SFX '{nama}' tiada. Letak sfx/{nama}.wav, atau guna: {', '.join(SINTESIS)}")
    x = SINTESIS[nama](); x = x / np.abs(x).max() * .7
    return np.stack([x, x], 1)


def gema(x):
    n = int(1.8 * SR); t = np.arange(n) / SR; h = np.random.default_rng(3).normal(size=(n, 2)) * np.exp(-6.9 * t / 1.8)[:, None]
    h = lp(h, 4200); h /= np.sqrt((h ** 2).sum(0)); N = len(x) + n
    return np.fft.irfft(np.fft.rfft(x, N, axis=0) * np.fft.rfft(h, N, axis=0), N, axis=0)[:len(x)]


def rms_db(x, m): return 10 * np.log10((x[m] ** 2).mean() + 1e-12)


def campur(P, cfg, tempoh, out):
    """out/mix.wav. Pulangkan ringkasan paras (dB)."""
    N = int(round(tempoh * SR)); v = np.zeros((N, 2)); info = {}
    vos = cfg.get("vo") or []; vos = [vos] if isinstance(vos, str) else vos       # "vo.mp3" atau [["vo.mp3", mula, dB], ...]
    for q in vos:
        f, mula, g = (q, 0, 0) if isinstance(q, str) else (list(q) + [0, 0])[:3]
        x = muat(P / f) * db(g); i = int(mula * SR); n = min(len(x), N - i); v[i:i + n] += x[:n]
    # di mana orang bercakap (0..1, licin)
    e = np.sqrt(np.convolve((v ** 2).mean(1)[::48], np.ones(120) / 120, "same")); had = max(e.max() * .08, 1e-4); k = np.clip(e / had, 0, 1) if vos else np.zeros(len(e))
    w = np.hanning(300); k = np.convolve(k, w / w.sum(), "same"); k = np.interp(np.arange(N), np.arange(len(k)) * 48, k); cakap = k > .6
    fin = np.ones(N); f_ = int(min(.7, tempoh / 4) * SR); fin[-f_:] = np.linspace(1, 0, f_)
    # lagu: "bahagian" = [[dari, hingga, mula_dalam_lagu, dB], ...]
    m = np.zeros((N, 2)); L = cfg.get("lagu")
    if L:
        L = {"fail": L} if isinstance(L, str) else L; lagu = muat(P / L["fail"]); X = .03
        for q in L.get("bahagian") or [[0, tempoh, L.get("mula", 0), 0]]:
            a, z, m0, g = (list(q) + [0])[:4]; p = X if a > X and m0 > X else 0; i = int((a - p) * SR); n = min(int((z - a + p + X) * SR), N - i); x = lagu[int((m0 - p) * SR):][:n]
            if len(x) < n * .98: print(f"AMARAN: lagu habis awal pada bahagian {q} (panjang lagu {len(lagu) / SR:.1f}s)")
            m[i:i + len(x)] += x * env(len(x), X if a else .01, X)[:, None] * db(g)
        bawah = float(L.get("bawah_db", 14)); jeda = float(L.get("naik_masa_senyap_db", 4))
        aktif = np.abs(m).max(1) > 1e-4
        if cakap.any(): g = rms_db(v, cakap) - bawah - rms_db(m, cakap & aktif if (cakap & aktif).any() else aktif)
        else: g = -20 - rms_db(m, aktif)
        m *= (db(g + jeda * (1 - k) * (1 if cakap.any() else 0)) * fin)[:, None]
    # SFX: [nama, masa, dB, {"tempoh":, "mula":, "laju":, "pan":, "gema":}]
    s = np.zeros((N + 4 * SR, 2)); basah = np.zeros_like(s); C = {}
    for q in cfg.get("sfx", []):
        nama, t = q[:2]; g = q[2] if len(q) > 2 else -14; o = q[3] if len(q) > 3 else {}
        if nama not in C: C[nama] = ambil_sfx(P, nama)
        x = C[nama][int(o.get("mula", 0) * SR):]; sp = o.get("laju", 1)
        if sp != 1: i = np.arange(0, len(x) - 1, sp); x = np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
        d = o.get("tempoh"); lat = nama in LATAR or bool(d and d > 2)
        if d: x = np.tile(x, (int(np.ceil(d * SR / len(x))), 1))[:int(d * SR)]
        x = x * env(len(x), .3 if lat else .005, .3 if lat else .05)[:, None] * db(g); pan = o.get("pan", 0); x = x * np.array([1 - max(0, pan), 1 + min(0, pan)])
        i = int(t * SR)
        if i < 0: x = x[-i:]; i = 0
        n = min(len(x), len(s) - i)
        if n > 0: s[i:i + n] += x[:n]; basah[i:i + n] += x[:n] * o.get("gema", 0)
    if basah.any(): s += gema(basah)
    s = s[:N] * ((1 - .38 * k) * fin)[:, None]
    # had lembut pada lagu + SFX sahaja; VO tak disentuh
    bed = m + s; room = .89 - np.abs(v).max(1); need = np.minimum(1, np.maximum(room, .05) / (np.abs(bed).max(1) + 1e-9)); q = 240
    r = need[:N // q * q].reshape(-1, q).min(1); r = np.array([r[max(0, i - 3):i + 4].min() for i in range(len(r))]); h = np.hanning(9)[1:-1]
    r = np.convolve(np.pad(r, 3, "edge"), h / h.sum(), "valid"); bed = bed * np.interp(np.arange(N), np.arange(len(r)) * q + q / 2, r)[:, None]
    mix = v + bed; pk = np.abs(mix).max()
    if pk > 0: mix = mix * min(db(-1.3) / pk, db(12))
    Path(out).mkdir(parents=True, exist_ok=True); simpan(Path(out) / "mix.wav", mix)
    if cakap.any():
        if L: info["lagu_bawah_vo_db"] = round(float(rms_db(v, cakap) - rms_db(m, cakap)), 1)
        if cfg.get("sfx"): info["sfx_bawah_vo_db"] = round(float(rms_db(v, cakap) - rms_db(s, cakap)), 1)
    return info
