"""Jenis-jenis babak Morph Toon. Setiap fungsi terima (c, a, e) = konfigurasi, masa mula, masa tamat
dan pulangkan (svg, spec, bunyi). Masa dalam spec ialah masa mutlak video (saat)."""
import base64, mimetypes
from pathlib import Path

import lukis as L
from lukis import K, HAIR, GREEN, GREEN_D, GREEN_L, RED, RED_D, RED_L, HX, HY, P, F, E, R, T, G

PROJEK = Path(".")          # ditetapkan oleh bina.py
LOGO = {}                   # nama -> (data URI, bingkai, warna latar), ditetapkan oleh bina.py
PLAIN = '<rect x="-600" y="-600" width="2400" height="3200" fill="url(#wall)"/>'

WARNA = {"merah": (RED, RED_D, RED_L), "hijau": (GREEN, GREEN_D, GREEN_L), "kuning": ("#E3AA3B", "#8A6416", "#F6D48B"),
         "biru": ("#5B8FD9", "#2F4F7A", "#BFD9F2"), "kelabu": ("#C9CCD6", "#232B46", "#FFFFFF")}


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lebar_teks(s, saiz):
    return len(s) * saiz * 0.56


def muat(s, saiz, maks):
    """kecilkan saiz huruf supaya muat dalam lebar maks"""
    return int(min(saiz, maks / max(lebar_teks(s, 1), 0.01)))


# ---------- logo ----------
def logo(nama, cx, cy, size, bingkai=True):
    if not nama:
        return ""
    if nama not in LOGO:
        raise SystemExit(f"logo '{nama}' tiada dalam bahagian \"logo\" projek.json")
    uri, sendiri, latar = LOGO[nama]
    bingkai = bingkai and sendiri
    isi = size * .7 if latar else size
    s = R(cx - size / 2, cy - size / 2, size, size, latar, size * .2, "none", 0) if latar else ""
    s += f'<image href="{uri}" x="{cx - isi / 2}" y="{cy - isi / 2}" width="{isi}" height="{isi}" preserveAspectRatio="xMidYMid meet"/>'
    return s + (R(cx - size / 2, cy - size / 2, size, size, "none", size * .2, K, max(size * .045, 4)) if bingkai else "")


# ---------- kad ----------
def ikon(nama, warna):
    main, dark, light = WARNA[warna]
    if nama == "main":
        return E(0, 0, 31, 31, dark) + P("M-9 -15 L17 0 L-9 15Z", light, light, 5)
    bulat = E(0, 0, 36, 36, dark)
    bentuk = {
        "betul": P("M-17 1 L-5 14 L18 -12", stroke=light, w=10),
        "pangkah": P("M-13 -13 L13 13 M13 -13 L-13 13", stroke=light, w=10),
        "hati": P("M0 17 C-30 -2 -18 -24 0 -9 C18 -24 30 -2 0 17Z", light, light, 4),
        "loceng": P("M-17 12 q7 -5 7 -17 q0 -14 10 -14 q10 0 10 14 q0 12 7 17Z M-5 19 q5 6 10 0", light, light, 4),
        "naik": P("M-18 12 L-4 -2 L5 7 L18 -10 M6 -12 H19 V1", stroke=light, w=8),
        "turun": P("M-18 -12 L-4 2 L5 -7 L18 10 M6 12 H19 V-1", stroke=light, w=8),
    }
    if nama in bentuk:
        return bulat + bentuk[nama]
    teks = esc("RM" if nama == "rm" else "?" if nama == "tanya" else nama)
    return bulat + T(0, 13, teks, muat(teks, 38, 58), light, 900)


WANG = ("main", "rm")       # kad video dan duit; ikon lain dilukis sebagai kad notifikasi


def muka_kad(nama, warna):
    """isi kad tanpa latar (latar dilukis semula oleh rig.js supaya boleh melentur)"""
    main, dark, light = WARNA[warna]
    if nama in WANG:
        return ikon(nama, warna) + E(-54, 0, 8, 8, dark) + E(54, 0, 8, 8, dark)
    return G(ikon(nama, warna), "translate(-44 0)") + P("M6 -13 H66 M6 15 H46", stroke=light, w=10)


def kad(x, y, s=1, rot=0, warna="merah", nama="main"):
    main, dark, light = WARNA[warna]
    if nama in WANG:
        b = P("M-92 -54 Q-30 -54 30 -54 T92 -54 L92 54 Q30 54 -30 54 T-92 54Z", main, dark, 6)
        b += P("M-76 -40 Q-30 -40 30 -40 T76 -40 L76 40 Q30 40 -30 40 T-76 40Z", stroke=light, w=4)
    else:
        b = R(-92, -50, 184, 100, main, 24, dark, 6)
    b += muka_kad(nama, warna)
    return G(b, f"translate({x} {y}) rotate({rot}) scale({s})")


def anim(inner, jenis, t, ox=0, oy=0, **k):
    extra = "".join(f' data-{n}="{v}"' for n, v in k.items())
    return f'<g data-anim="{jenis}" data-t="{t:.3f}" data-o="{ox} {oy}"{extra}>{inner}</g>'


def spec(mula="senyum", act=(), blink=(), tilt=None, dy=None, **k):
    return {"muka": {"mula": mula, "act": [list(x) for x in act], "blink": list(blink)},
            "tilt": tilt or [[0, 0]], "dy": dy or [[0, 0]], **k}


def cam(z0=1.0, z1=1.06, ox=540, oy=1470):
    return {"z": [z0, z1], "o": [ox, oy]}


def ubah_muka(c, a, e, asal):
    """projek.json boleh ganti lakonan: "muka": [[saat_dari_mula_babak, "pose"], ...]"""
    if "muka" not in c:
        return asal
    return [[a + s, min(a + s + 0.28, e), pose] for s, pose in c["muka"]]


# mood pembuka -> (ekspresi kedua, ketiga, akhir)
MOOD_MEJA = {"gembira": ("suka", "suka", "gelak"), "risau": ("risauKiri", "risauKanan", "malu"), "jijik": ("suka", "gelak", "sampah")}


# ---------- 1. meja: pembuka, watak di meja pegang telefon, kad meletup keluar ----------
def meja(c, a, e):
    warna, nama = c.get("warna_kad", "merah"), c.get("ikon_kad", "main")
    main, dark, light = WARNA[warna]
    skull, hair = L.tengkorak()
    things = L.things()
    steam = P("M588 1312 q-22 -26 0 -50 t0 -48 M626 1314 q-18 -22 0 -44", stroke="#C9CCD6", w=9)
    lid = E(207, 1254, 19, 24, "#232B46")
    assert steam in things and lid in things
    things = things.replace(steam, "")
    if c.get("logo"):
        things = things.replace(lid, logo(c["logo"], 207, 1254, 54, bingkai=False))
    gambar = "" if nama == "main" or c.get("logo") else G(ikon(nama, warna), "translate(0 1) scale(.92)")
    phone = L.phone_hand(main, dark, "#F6F7FA", gambar)
    skrin = logo(c["logo"], 2, -2, 96) if c.get("logo") else ""
    phone += G(skrin, "translate(346 1002) rotate(-15)")
    arm = lambda cls: f'<path class="{cls}" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'
    s = ('<g transform="translate(0 -120)">' + L.room() + L.chair() + '<g class="kadBelakang"></g>'
         + f'<g class="h-torso">{L.hoodie()}</g>' + L.desk() + L.plant() + things
         + '<path class="h-wap" fill="none" stroke="#C9CCD6" stroke-width="9" stroke-linecap="round"/>' + arm("h-armR") + arm("h-armL")
         + f'<g class="h-phone">{phone}</g>' + f'<g class="h-head">{skull}<g class="h-tuft">{hair}</g><g class="muka"></g></g>'
         + L.glove_rest(742, 1342) + '<g class="kadDepan"></g><g class="h-fx"></g></g>')
    mood = c.get("mood", "gembira")
    if mood not in MOOD_MEJA:
        raise SystemExit(f"meja: mood mesti salah satu {', '.join(MOOD_MEJA)}")
    tengah_1, tengah_2, akhir = MOOD_MEJA[mood]
    lakon = [[0.40, 0.70, "wow"], [0.96, 1.26, tengah_1], [1.42, 1.70, tengah_2], [1.98, 2.36, c.get("reaksi_akhir", akhir)]]
    sp = {"jenis": "meja", "skala": min(1, (e - a) / 2.72), "lakon": lakon,
          "kad": {"warna": [main, dark, light], "isi": muka_kad(nama, warna), "wang": nama in WANG}, "cam": cam(1.0, 1.25, 690, 1500)}
    if "muka" in c:
        sp["muka"] = {"mula": "tengok", "blink": [a + 0.2, a + 1.1], "act": ubah_muka(c, a, e, [])}
    bunyi = [(0.03, "whoosh"), (0.12, "pop"), (0.36, "pop")]
    return s, sp, [(a + t, n) for t, n in bunyi]


# ---------- dada ke atas, di belakang meja ----------
DESK_Y = 1425


def bust(cx, cy, k, kiri=True, kanan=True):
    def pt(x, y):
        return (cx + (x - HX) * k, cy + (y - HY) * k)
    s = PLAIN + G(L.hoodie() + L.kepala(), f"translate({cx} {cy}) scale({k}) translate({-HX} {-HY})") + L.desk_far(DESK_Y)
    hy = DESK_Y + 16
    for on, sx, out, hx, flip in [(kanan, 892, 1, 930, 1), (kiri, 668, -1, 640, -1)]:
        if not on:
            continue
        x0, y0 = pt(sx, 1112)
        x1, _ = pt(hx, 0)
        s += L.lengan(f"M{x0:.0f} {y0:.0f} C{x0 + out * 120 * k:.0f} {y0 + 110 * k:.0f} {x1 + out * 90 * k:.0f} {hy - 30} {x1:.0f} {hy}", round(20 * k))
        s += G(L.sarung(0, 0, 78, .95 * k), f"translate({x1:.0f} {hy}) scale({flip} 1)")
    return s


# ---------- 2. komen: close-up muka, kad komen/notifikasi turun keliling ----------
def komen(c, a, e):
    teks = [esc(t) for t in c.get("komen", [])][:4]
    mood, warna = c.get("mood", "risau"), c.get("warna", "merah")
    d = e - a
    s = bust(520, 845, 1.35)
    tempat = [(270, 290, -7), (755, 262, 8), (240, 500, 5), (815, 492, -9)]
    jarak = min(0.38, (d - 0.6) / max(len(teks), 1))
    bunyi = []
    for i, t in enumerate(teks):
        x, y, r = tempat[i]
        w = max(230, min(400, int(len(t) * 24) + 90))
        x = min(max(x, w / 2 + 70), 1010 - w / 2)
        note = L.note(x, y, w, t, r, WARNA[warna][0])
        s += anim(note, "jatuh", a + 0.1 + i * jarak, x, y)
        bunyi.append((a + 0.1 + i * jarak, "notif"))
    s += "".join(P(f"M{x} {y}v{h}", stroke="#C9CCD6", w=8) for x, y, h in [(520, 230, 110), (80, 720, 90), (960, 720, 110)])
    if mood == "risau":
        act = [[a + 0.1, a + 0.36, "risauKiri"], [a + 0.1 + jarak, a + 0.36 + jarak, "risauKanan"], [a + d * 0.55, a + d * 0.55 + 0.36, "malu"]]
        sp = spec("risau", ubah_muka(c, a, e, act), [a + d * 0.45], [[a, 0], [a + .4, -6], [a + d * .4, 5], [a + d * .7, -4]],
                  [[a, -6], [a + d * .5, -4], [a + d * .75, 14]], peluh=a + 0.35)
    elif mood == "terkejut":
        sp = spec("senyum", ubah_muka(c, a, e, [[a + 0.15, a + 0.4, "terkejut"]]), [a + d * 0.7], [[a, 0], [a + .4, 5], [e, 2]], [[a, 6], [a + .45, -14], [e, -6]])
    else:
        act = [[a + 0.3, a + 0.6, "suka"], [a + d * 0.55, a + d * 0.55 + 0.28, "gelak"]]
        sp = spec("senyum", ubah_muka(c, a, e, act), [a + 0.2], [[a, 0], [a + d * .4, -5], [a + d * .65, 6], [e, 3]], [[a, 4], [a + .5, -8], [e, 0]])
    sp.update(jenis="komen", cam=cam(1.0, 1.06, 540, 1470))
    return s, sp, bunyi


# ---------- 3. cakap: watak bercakap, gelembung tunjuk apa dia cakap ----------
def cakap(c, a, e):
    g = c.get("gelembung", {"jenis": "kad"})
    s = bust(610, 895, 1.22, kiri=False)
    s += P("M110 210 H830 Q890 210 890 270 V450 Q890 510 830 510 H600 L580 610 L480 510 H110 Q50 510 50 450 V270 Q50 210 110 210Z", "#fff", K, 8)
    if g["jenis"] == "teks":
        baris = [esc(x) for x in g["teks"]][:2]
        for i, t in enumerate(baris):
            y = 385 if len(baris) == 1 else 335 + i * 100
            s += anim(T(470, y, t, muat(t, 76, 740)), "pop", a + 0.2 + i * 0.3, 470, y - 20)
    elif g["jenis"] == "logo":
        s += anim(logo(g["logo"], 470, 360, 200), "pop", a + 0.2, 470, 360)
    else:
        warna, nama = g.get("warna", "merah"), g.get("ikon", "main")
        s += anim(kad(250, 362, 1.1, -8, warna, nama) + kad(283, 340, 1.1, -8, warna, nama), "pop", a + 0.15, 266, 350)
        s += anim(f'<path pathLength="1" d="M470 415 L535 300 L585 415 L655 262 L715 370 L805 300" fill="none" stroke="{WARNA[warna][0]}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>', "lukis", a + 0.45, d=0.8)
    s += L.lengan("M534 1197 C420 1265 300 1295 250 1165", 24) + L.sarung(244, 1125, -22, 1.25)
    for i, d in enumerate((0, 50, 100)):
        s += anim(P(f"M{300 - d} {790 - d * .5:.0f} q-36 {44 + d * .5:.0f} 0 {88 + d:.0f}", stroke=GREEN, w=12), "kelip", a + i * 0.09)
    act, t, i = [], a + 0.08, 0
    while t < e - 0.45:
        act.append([t, t + 0.22, "cakapA" if i % 2 else "cakapB"])
        t, i = t + 0.3, i + 1
    act.append([t, t + 0.25, "yakin"])
    sp = spec("senyum", ubah_muka(c, a, e, act), [a + (e - a) * 0.5], [[a, 0], [a + .4, -4], [a + 1, 3], [a + 1.6, -3], [e, 1]],
              [[a, 6], [a + .3, -6], [a + .7, 0], [a + 1.2, -8], [e, 0]], jenis="cakap", tangan={"jenis": "cakap", "t": a}, cam=cam(1.0, 1.07, 560, 1470))
    return s, sp, [(a + 0.1, "bubble")]


# ---------- 4. tanya: watak tunjuk penonton / ajak komen ----------
def tanya(c, a, e):
    d = e - a
    s = bust(580, 855, 1.3, kiri=False)
    w1, w2 = c.get("warna_kad", ["merah", "biru"])
    i1, i2 = c.get("ikon_kad", ["main", "main"])
    hp = R(-105, -185, 210, 370, "#20253A", 34, K, 7) + R(-90, -170, 180, 340, "#fff", 22, "none", 0)
    hp += logo(c["logo"], 0, 0, 140) if c.get("logo") else kad(0, -60, .75, 0, w1, i1) + kad(0, 70, .75, 0, w2, i2)
    s += anim(anim(G(hp, "translate(180 440) rotate(-9)"), "apung", a + 0.4, amp=-16), "pop", a + 0.08, 180, 440)
    tanda = esc(c.get("tanda", "?"))
    saiz = muat(tanda, 116, 125)
    q = R(-95, -80, 190, 160, "#fff", 46, K, 7) + P("M-46 74 l-30 62 l84 -60", "#fff", K, 6) + T(0, round(saiz * 0.345), tanda, saiz, GREEN)
    s += anim(G(q, "translate(890 400) rotate(8)"), "pop", a + 0.5, 890, 400)
    s += L.lengan("M499 1175 C350 1215 170 1120 204 880", 26) + L.sarung_tunjuk(204, 842, -6, 1.35)
    act = [[a + 0.22, a + 0.52, "tanya"], [a + d * 0.45, a + d * 0.45 + 0.35, "pandang"], [a + d * 0.65, a + d * 0.65 + 0.3, "tanya"]]
    sp = spec("senyum", ubah_muka(c, a, e, act), [a + d * 0.35, a + d * 0.85], [[a, -2], [a + .5, 3], [a + d * .45, 2], [a + d * .6, 9], [e, 5]],
              [[a, 8], [a + .5, -10], [a + 1, -2], [e, -4]], jenis="tanya", tangan={"jenis": "tunjuk", "t": [a + 0.25, a + d * 0.55]}, cam=cam(1.0, 1.07, 540, 1470))
    return s, sp, [(a + 0.08, "pop"), (a + 0.5, "bubble")]


# ---------- 5. penat: pandangan sisi, warna pudar ("cara lama") ----------
def penat(c, a, e):
    d = e - a
    tajuk = esc(c.get("tajuk_tetingkap", "Kerja manual"))
    s = PLAIN
    s += R(868, 850, 86, 490, "#20263F", 40, K, 7) + P("M650 1384 H950 V1412 H650Z", "#20263F", K, 6) + P("M800 1412V1448 M720 1456H880", stroke=K, w=22)
    s += L.hoodie() + L.kepala()
    s += P("M60 1330 H860 V1368 H60Z", "#FBFBFD", K, 6) + P("M110 1368V1460 M790 1368V1460", stroke=K, w=26) + P("M110 1368V1460 M790 1368V1460", stroke="#E4E5EA", w=14)
    s += P("M200 1308 H430 L430 1330 H200Z", "#C6CAD3", K, 6) + P("M204 1308 L140 1078 L166 1070 L236 1304Z", "url(#lap)", K, 6)
    s += R(486, 1244, 82, 86, "#fff", 16, K, 6) + P("M568 1264q34 4 26 32q-6 18 -30 18", w=8)
    s += L.lengan("M890 1122 C962 1240 870 1318 700 1312 C580 1304 470 1300 420 1296") + L.sarung(394, 1290, -95, .9)
    s += L.lengan("M668 1112 C590 1210 540 1150 596 1062") + L.sarung(614, 1030, 14, 1.0)
    tl = L.window_box(70, 330, 900, 190, tajuk)
    cols = ["#B9BDC8", "#8B90A0", "#D9DBE2"]
    for i in range(4):
        for j in range(4):
            x = 100 + ((i * 97 + j * 233) % 720)
            tl += R(x, 414 + i * 24, min(80 + ((i * 53 + j * 71) % 110), 940 - x), 15, cols[(i + j) % 3], 6, "none", 0)
    jam = E(210, 660, 90, 90, "#fff", K, 7) + anim(P("M210 660V604 M210 660L254 682", w=10), "putar", a, 210, 660, laju=290)
    jam += L.burst(210, 660, 108, 142, [-160, -125, -90, -55, -20, 160, 200], "#8B90A0")
    s += tl + anim(P("M590 402V512", stroke=RED, w=6), "sapu", a, dari=-420, ke=330, d=1.2) + jam
    s += anim(T(440, 660, "zzz", 70, "#8B90A0"), "apung", a + 0.4, amp=-28)
    s = f'<g style="filter:grayscale(.85) brightness(.97)">{s}</g>'
    if c.get("logo"):                       # logo kekal berwarna, di luar tapisan kelabu
        lebar = lebar_teks(tajuk, 34)
        s += logo(c["logo"], 560 - lebar / 2 - 40, 364, 48) + anim(logo(c["logo"], 540, 262, 136), "pop", a + min(1.0, d * 0.25), 540, 262)
    act = [[a + d * .30, a + d * .30 + .6, "mengantuk"], [a + d * .56, a + d * .56 + .45, "kuap"], [a + d * .83, a + d * .83 + .4, "penat"]]
    sp = spec("penat", ubah_muka(c, a, e, act), [a + d * .15], [[a, 2], [a + d * .47, 6], [a + d * .56, 5], [a + d * .7, -7], [e, 4]],
              [[a, 0], [a + d * .56, 0], [a + d * .7, -10], [e, 4]], jenis="penat", tangan={"jenis": "taip_penat"}, cam=cam(1.0, 1.04, 480, 1460))
    return s, sp, [(a + .05, "clock")]


# ---------- 6. bahu: di meja, angkat bahu; perkataan susah terapung dan dipotong ----------
def bahu(c, a, e):
    d = e - a
    kata = [esc(t) for t in c.get("cip", [])][:5]
    potong = c.get("potong", True)
    tempat = {1: [(440, 430, -5)], 2: [(300, 470, -8), (720, 420, 6)]}.get(
        len(kata), [(230, 450, -8), (600, 400, 6), (420, 590, -2), (860, 520, 8), (190, 760, -10)])
    back, bunyi = "", []
    for i, t in enumerate(kata):
        x, y, r = tempat[i]
        w = max(220, min(350, int(lebar_teks(t, 40)) + 70))
        chip = R(-w / 2, -44, w, 88, "#fff", 22, "#A3A8B6", 5) + T(0, 14, t, muat(t, 40, w - 40), "#8B90A0")
        if potong:
            st = a + d * 0.35 + i * 0.22
            chip += anim(f'<path pathLength="1" d="M{-w / 2 + 20} 6 L{w / 2 - 20} -10" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', "lukis", st, d=0.2)
            bunyi.append((st, "pencil"))
        back += anim(G(chip, f"translate({x} {y}) rotate({r})"), "pop", a + 0.1 + i * 0.12, x, y)
    things = L.things()
    if c.get("logo"):
        things = things.replace(E(207, 1254, 19, 24, "#232B46"), logo(c["logo"], 207, 1254, 54, bingkai=False))
    s = L.room() + L.chair() + back + L.hoodie() + L.desk() + L.plant() + things
    s += L.lengan("M668 1112 C610 1190 520 1180 480 1100 C460 1060 440 1030 410 1010") + L.lengan("M880 1112 C925 1190 1000 1170 1010 1090 C1012 1060 1010 1040 1000 1020")
    s += L.kepala() + L.sarung(392, 985, -40) + L.sarung(998, 992, 30)
    if not potong:
        s += anim(T(350, 900, "?", 100, "#A3A8B6"), "apung", a + .9, amp=-20) + anim(T(525, 770, "?", 76, "#A3A8B6"), "apung", a + 1.1, amp=-20)
    s = f'<g transform="translate(0 -120)">{s}</g>'
    act = [[a + d * .32, a + d * .32 + .26, "yakin"], [a + d * .56, a + d * .56 + .28, "lega"], [a + d * .87, a + d * .87 + .26, "yakin"]]
    mula = "senyum"
    if not potong:                  # tak tahu / blur: muka risau, bukan yakin
        mula, act = "risau", [[a + d * .32, a + d * .32 + .3, "risauKiri"], [a + d * .56, a + d * .56 + .3, "risauKanan"], [a + d * .82, a + d * .82 + .3, "malu"]]
    sp = spec(mula, ubah_muka(c, a, e, act), [a + d * .18], [[a, -2], [a + d * .32, -2], [a + d * .45, 4], [a + d * .66, -7], [a + d * .85, -6], [e, 2]],
              [[a, 6], [a + d * .25, 0], [a + d * .55, 8], [a + d * .68, -12], [e, -6]], jenis="bahu", tangan={"jenis": "bahu", "t": [a, a + d * .52]}, cam=cam(1.0, 1.07, 600, 1450))
    return s, sp, bunyi


# ---------- kandungan skrin (kanvas 790x540) ----------
def kepala_app(sk):
    s = R(0, 0, 790, 80, "#F1F2F5", 0, "none", 0) + "".join(E(36 + i * 38, 40, 12, 12, col, K, 3) for i, col in enumerate([RED, "#E3AA3B", GREEN]))
    t = esc(sk.get("app", ""))
    if sk.get("logo"):
        lebar = lebar_teks(t, 42)
        s += logo(sk["logo"], 395 - lebar / 2 - 20, 40, 54, bingkai=False)
        return s + T(395 + 34, 55, t, 42)
    return s + T(395, 55, t, 40, GREEN)


def skrin(sk, a, e):
    """pulangkan (svg, bunyi) untuk sk = {"jenis": ..., ...}"""
    j, d = sk.get("jenis", "lancar"), e - a
    bunyi = []
    if j == "lancar":
        warna, nama = sk.get("warna", "hijau"), sk.get("ikon", "main")
        col, light = WARNA[warna][0], WARNA[warna][2]
        s = R(0, 0, 790, 540, "#171B2B", 0, "none", 0) + R(30, 30, 730, 320, "#FDFDFE", 14, "none", 0)
        s += P("M40 280 C180 60 320 330 450 170 S660 90 750 150", stroke=col, w=12)
        for i, (x, y, k, r) in enumerate([(150, 190, .8, -18), (390, 215, .9, -14), (630, 130, .8, 6)]):
            s += anim(kad(x, y, k, r, warna, nama), "masuk", a + 0.1 + i * 0.3, dari="-190 40", d=0.9)
        s += "".join(R(30 + i * 148, 380, 136, 54, cc, 10, "none", 0) for i, cc in enumerate([col, light, col, light, col]))
        s += P("M40 480 C250 440 500 520 750 470", stroke=light, w=8) + anim(P("M330 365V520", stroke="#fff", w=6), "sapu", a, dari=-270, ke=390, d=d)
    elif j == "proses":
        s = kepala_app(sk) + T(395, 200, esc(sk.get("tajuk", "Tengah proses…")), muat(sk.get("tajuk", "Tengah proses…"), 58, 700))
        s += R(120, 250, 550, 46, "#fff", 23, K, 5)
        s += anim(R(120, 250, 46, 46, GREEN, 23, K, 5), "lebar", a + 0.1, dari=46, ke=550, d=d * 0.65)
        siap = a + d * 0.68
        s += anim(kad(395, 420, 1.0, -6, "hijau", sk.get("ikon", "main")), "pop", siap, 395, 420)
        s += "".join(anim(L.twinkle(x, y, r), "pop", siap + .1 + i * .09, x, y) for i, (x, y, r) in enumerate([(170, 400, 34), (610, 380, 28), (650, 480, 18), (130, 490, 20)]))
        bunyi.append((siap, "chime"))
    elif j == "chat":
        s = kepala_app(sk) + R(45, 150, 700, 230, "#E9F6EE", 44, K, 5)
        baris = [esc(x) for x in sk.get("teks", [])][:2]
        lama = min(0.7, (d * 0.65) / max(len(baris), 1))
        for i, t in enumerate(baris):
            y = 285 if len(baris) == 1 else 248 + i * 74
            s += anim(T(395, y, t, muat(t, 52, 640)), "taip", a + 0.1 + i * lama, d=lama)
        hantar = a + d * 0.75
        s += R(45, 420, 700, 90, "#fff", 45, "#C9CCD6", 5) + anim(E(690, 465, 34, 34, GREEN, K, 4) + P("M690 482V450 M676 463L690 449L704 463", stroke="#fff", w=8), "tekan", hantar, 690, 465)
        bunyi += [(a + 0.05, "typing"), (hantar, "click")]
    elif j == "senarai":
        s = R(0, 0, 790, 540, "#FDFDFE", 0, "none", 0) + kepala_app(sk)
        item = [esc(x) for x in sk.get("item", [])][:4]
        for i, t in enumerate(item):
            y, st = 155 + i * 98, a + 0.2 + i * (d * 0.6 / max(len(item), 1))
            baris = R(70, y - 36, 68, 68, "#fff", 16, K, 6) + f'<text x="170" y="{y + 16}" font-size="{muat(t, 48, 550)}" font-weight="800" fill="{K}">{t}</text>'
            s += anim(baris, "pop", a + 0.08 + i * 0.1, 104, y)
            if sk.get("tanda", "betul") == "pangkah":
                s += anim(f'<path pathLength="1" d="M84 {y - 20} L124 {y + 20} M124 {y - 20} L84 {y + 20}" fill="none" stroke="{RED}" stroke-width="13" stroke-linecap="round"/>', "lukis", st, d=0.2)
            else:
                s += anim(f'<path pathLength="1" d="M82 {y} L100 {y + 18} L132 {y - 22}" fill="none" stroke="{GREEN}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>', "lukis", st, d=0.2)
            bunyi.append((st, "pop"))
    elif j == "graf":
        naik = sk.get("arah", "naik") == "naik"
        col = GREEN if naik else RED
        s = R(0, 0, 790, 540, "#FDFDFE", 0, "none", 0) + T(395, 80, esc(sk.get("tajuk", "")), muat(sk.get("tajuk", " "), 54, 720))
        tinggi = [90, 150, 205, 280, 360] if naik else [360, 280, 205, 150, 90]
        s += P("M50 480 H750", stroke=K, w=6)
        for i, h in enumerate(tinggi):
            x = 90 + i * 132
            s += anim(R(x, 480 - h, 88, h, col, 10, K, 5), "tumbuh", a + 0.15 + i * 0.16, x + 44, 480)
            bunyi.append((a + 0.15 + i * 0.16, "pop"))
    elif j == "rosak":
        s = R(0, 0, 790, 540, "#171B2B", 0, "none", 0)
        s += P("M-10 370 L100 236 L185 392 L320 142 L395 336 L538 117 L640 305 L808 101", stroke=RED, w=16)
        for i, (x, y, k, r) in enumerate([(170, 205, 1.15, -14), (430, 300, 1.45, 8), (655, 195, 1.05, -8)]):
            st = kad(x - 28, y + 16, k, r, "kuning") + kad(x + 28, y - 14, k, r, "biru") + kad(x, y, k, r, "merah")
            s += anim(st, "goyang", a + 0.15, fasa=i)
        s += "".join(anim(F(f"M{x} {y}h{w}v{h}h-{w}Z", col, .9), "goyang", a + 0.15, fasa=i + 3) for i, (x, y, w, h, col) in
                     enumerate([(0, 274, 353, 20, RED), (470, 337, 320, 14, "#4BB6E8"), (76, 391, 219, 11, "#4BB6E8"), (353, 149, 252, 16, RED), (546, 423, 244, 23, "#fff")]))
        s += "".join(R(25 + i * 126, 485, 114, 55, RED if i == 2 else "#4A5270", 10, "none", 0) for i in range(6))
        bunyi += [(a + 0.2, "glitch"), (a + d * 0.6, "glitch")]
    elif j == "teks":
        baris = [esc(x) for x in sk.get("teks", [])][:3]
        s = R(0, 0, 790, 540, sk.get("latar", "#FDFDFE"), 0, "none", 0)
        for i, t in enumerate(baris):
            y = 310 - (len(baris) - 1) * 65 + i * 130
            s += anim(T(395, y, t, muat(t, 110, 720), WARNA[sk["warna"]][0] if i == len(baris) - 1 and "warna" in sk else K, 900), "pop", a + 0.2 + i * 0.35, 395, y - 35)
            bunyi.append((a + 0.2 + i * 0.35, "pop"))
    else:
        raise SystemExit(f"jenis skrin tidak dikenali: {j}")
    return s, bunyi


def dalam(content, w, h):
    return f'<svg viewBox="0 0 790 540" width="{w}" height="{h}" preserveAspectRatio="none">{content}</svg>'


# ---------- 7. belakang: atas bahu watak, skrin laptop ----------
def belakang(c, a, e):
    content, bunyi = skrin(c.get("skrin", {}), a, e)
    j = c.get("skrin", {}).get("jenis", "lancar")
    hand = (710, 894) if j == "chat" else (660, 892)
    s = f'<g transform="translate(540 760) translate(-540 -900)">{L.room()}</g>' + L.desk_far(1120) + L.monitor(dalam(content, 790, 540))
    cx, cy, k = 320, 950, 1.05
    s += E(cx, 1500, 175, 22, "#000", extra='opacity=".14" filter="url(#soft)"') + R(cx - 130, 1470, 260, 36, "#20263F", 18, K, 6)
    s += L.lengan(f"M{cx + 110} 1215 C{cx + 300} 1220 {hand[0] + 90} 1090 {hand[0] + 6} {hand[1] + 30}", 22) + L.sarung(hand[0], hand[1], 16, 1.05)
    s += G(f'<g class="badan">{L.torso_back()}</g><g class="kepala">{L.head_back()}</g>', f"translate({cx} {cy}) scale({k}) translate(-780 -866)")
    tangan = {"jenis": "hantar", "t": a + (e - a) * 0.75} if j == "chat" else {"jenis": "seret"}
    sp = {"jenis": "belakang", "tangan": tangan, "cam": cam(1.0, 1.08, 560, 1480)}
    return s, sp, bunyi


# ---------- 8. skrin: dekat pada skrin, jari tunjuk ----------
def skrin_dekat(c, a, e):
    content, bunyi = skrin(c.get("skrin", {"jenis": "rosak"}), a, e)
    d = e - a
    s = f'<g transform="translate(540 760) translate(-540 -900)">{L.room()}</g>' + L.desk_far(1330) + L.monitor(dalam(content, 940, 690), 70, 390, 940, 690)
    if c.get("label"):
        t = esc(c["label"])
        w = max(260, min(440, int(len(t) * 24) + 90))
        s += anim(L.note(540, 250, w, t, -5, WARNA[c.get("warna", "merah")][0]), "pop", a + min(0.45, d * .2), 540, 250)
    if c.get("tunjuk", True):
        jari = L.lengan("M1200 1800 C1120 1500 1010 1280 900 1120", 30) + L.sarung_tunjuk(880, 1075, -35, 1.6)
        s += anim(jari, "masuk", a + d * 0.3, dari="190 330", d=0.55)
    sp = {"jenis": "skrin", "cam": cam(1.0, 1.1, 540, 760)}
    return s, sp, bunyi


# ---------- 9. atas: pandangan atas meja, benda masuk ke dalam laptop ----------
def atas(c, a, e):
    label = esc(c.get("label", "RAW"))
    d = e - a
    s = '<rect width="1080" height="1920" fill="#F6F6F8"/>' + R(-40, -40, 1160, 2000, "#FDFDFF", 0, K, 0)
    s += E(1012, 1110, 66, 66, "#fff", K, 7) + E(1012, 1110, 44, 44, "#4A2E22", K, 5)
    s += G(R(-58, -100, 116, 200, "#232B46", 14, K, 7) + P("M-36 -100V100", stroke="#fff", w=5), "translate(70 1110) rotate(-8)")
    s += R(200, 560, 680, 400, "#20253A", 26, K, 7) + R(224, 584, 632, 352, "#E9F6EE", 14, "none", 0)
    s += P("M180 970 H900 L930 1360 H150Z", "url(#lap)", K, 7)
    s += "".join(R(222 + i * 59 - r * 5, 1006 + r * 56, 49, 42, "#2B3044", 8, "none", 0) for r in range(4) for i in range(11))
    s += R(420, 1240, 240, 92, "#C6CAD3", 14, K, 4)
    s += E(540, 760, 130, 130, GREEN, extra='opacity=".28" filter="url(#soft)"')
    if c.get("logo"):
        s += logo(c["logo"], 540, 760, 200)
    s += P("M110 250 C300 330 240 560 520 740", stroke=GREEN, w=9, extra='stroke-dasharray="4 30"') + P("M990 270 C820 420 860 600 570 750", stroke=GREEN, w=9, extra='stroke-dasharray="4 30"')
    main, dark, light = WARNA["kelabu"]
    for i, (x, y, k, r) in enumerate([(175, 300, 1.25, -18), (330, 480, .95, 22), (455, 660, .7, 40), (890, 330, 1.2, 16), (755, 520, .9, -24), (625, 690, .62, -40)]):
        b = P("M-92 -54 Q-30 -66 30 -54 T92 -54 L92 54 Q30 42 -30 54 T-92 54Z", main, dark, 6) + P("M-76 -40 Q-30 -50 30 -40 T76 -40 L76 40 Q30 30 -30 40 T-76 40Z", stroke=light, w=4)
        item = G(b + T(0, 18, label, muat(label, 50, 130), dark), f"translate({x} {y}) rotate({r}) scale({k})")
        item = anim(item, "sedut", a + d * 0.38 + i * 0.12, x, y, ke=f"{540 - x} {760 - y}")
        s += anim(item, "turun", a + 0.05 + i * 0.07)
    s += "".join(anim(L.twinkle(x, y, r), "pop", a + d * 0.65 + i * .08, x, y) for i, (x, y, r) in enumerate([(520, 620, 26), (400, 800, 20), (700, 830, 24), (545, 880, 16)]))
    s += L.lengan("M150 1820 C20 1620 110 1432 338 1262", 34) + L.lengan("M930 1820 C1060 1620 970 1432 742 1262", 34) + L.shoulders()
    s += L.sarung(350, 1215, 24, 1.7) + G(L.sarung(0, 0, 24, 1.7), "translate(730 1215) scale(-1 1)")
    sp = {"jenis": "atas", "tangan": {"jenis": "taip2"}, "cam": cam(1.0, 1.06, 540, 900)}
    return s, sp, [(a + 0.02, "whoosh")]


# ---------- 10. telefon: POV pegang telefon, footage sebenar (contoh: sebelum/selepas) ----------
SCR = (243, 236, 594, 1056)


def telefon(c, a, e):
    """latar sahaja; footage dan lapisan depan dibina oleh bina.py"""
    x, y, w, h = SCR
    s = PLAIN + L.desk_far(1360)
    s += L.lengan("M150 1820 C20 1620 110 1366 214 1196", 34) + L.lengan("M930 1820 C1060 1620 970 1366 866 1196", 34) + L.shoulders()
    s += R(x - 24, y - 24, w + 48, h + 48, "#20253A", 56, K, 8) + R(x, y, w, h, "#000", 34, "none", 0)
    return s, {"jenis": "telefon", "cam": cam(1.0, 1.0)}, [(a, "whoosh")]


def lapisan_depan(m, a):
    x, y, w, h = SCR
    s = L.mitt(226, 1165, 40, 1.45) + G(L.mitt(0, 0, 40, 1.45), "translate(854 1165) scale(-1 1)")
    if m.get("lencana"):
        t = esc(m["lencana"])
        col = WARNA[m.get("warna", "merah")][0]
        badge = R(x + w / 2 - 170, y + 22, 340, 84, col, 42, "#fff", 6) + T(x + w / 2, y + 80, t, muat(t, 46, 300), "#fff", 900)
        s += anim(badge, "pop", a, x + w / 2, y + 64)
    if m.get("perlahan"):
        s += R(x + w - 220, y + h - 110, 190, 76, K, 38, "#fff", 5) + T(x + w - 125, y + h - 58, f'{m["perlahan"]}×', 42, "#fff", 900)
    if m.get("kilau"):
        s += "".join(anim(L.twinkle(p, q, r), "pop", a + .1 + i * .1, p, q) for i, (p, q, r) in enumerate([(150, 330, 34), (930, 520, 30), (140, 760, 24), (935, 900, 36)]))
    return s


JENIS = {"meja": meja, "komen": komen, "cakap": cakap, "tanya": tanya, "penat": penat, "bahu": bahu,
         "belakang": belakang, "skrin": skrin_dekat, "atas": atas, "telefon": telefon}
