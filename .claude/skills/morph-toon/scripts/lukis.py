"""Lukisan asas Morph Toon: garisan, watak hoodie dan prop. Semua SVG pada kanvas 1080x1920."""
K = "#161A2A"
HAIR, HAIR2 = "#19223F", "#33426F"
GREEN, GREEN_D, GREEN_L = "#4FA873", "#1F6B45", "#8FCB9F"
RED, RED_D, RED_L = "#D9605A", "#8F2F2C", "#F0A39B"
NAVY = "#1F2A4D"
HX, HY, HR = 730, 866, 172
# jenama pada hoodie; bina.py menukar ikut projek.json
JENAMA = {"teks": "VGC", "M": "#E3AA3B", "M2": "#C58C26", "tulis": NAVY}

def P(d, fill="none", stroke=K, w=5, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def F(d, fill, op=1): return f'<path d="{d}" fill="{fill}" opacity="{op}"/>'

def E(x, y, rx, ry, fill, stroke="none", w=0, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'

def R(x, y, w, h, fill, rx=6, stroke=K, sw=5, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

def T(x, y, s, size, fill=K, weight=800):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="middle">{s}</text>'

def G(inner, t): return f'<g transform="{t}">{inner}</g>'

DEFS = """<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F3F3F5"/></linearGradient>
<linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F4F6"/><stop offset="1" stop-color="#E4E5EA"/></linearGradient>
<linearGradient id="lap" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9DCE3"/><stop offset="1" stop-color="#B9BDC8"/></linearGradient>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>
</defs>"""

def room():
    s = '<rect x="-300" y="-300" width="1680" height="2520" fill="url(#wall)"/>'
    # tingkap berbidai
    s += R(-60, 362, 250, 580, "#F7F8FA", 4, "#C6C9D2", 12) + R(-36, 388, 200, 528, "#FFFFFF", 2, "#D9DBE2", 5)
    s += "".join(F(f"M-32 {y}H160v11H-32Z", "#DFE1E7") for y in range(408, 900, 34)) + P("M142 392V820", stroke="#C6C9D2", w=5) + R(136, 815, 12, 34, "#C6C9D2", 5, "none", 0)
    # rak, pasu, buku
    s += F("M722 566H1090v16H722Z", "#000", .07) + R(722, 545, 370, 22, "#E3E5EA", 4, "#B5B9C4", 4)
    s += "".join(P(f"M832 476 Q{832+dx} {476+dy-6} {832+dx*1.7:.0f} {476+dy*1.7:.0f} Q{832+dx*.5} {476+dy*1.5} 832 476Z", "#C9CDD6", "#A3A8B6", 3) for dx, dy in [(-34, -26), (-10, -44), (16, -40), (34, -20)])
    s += P("M798 474H868L858 545H808Z", "#E9EAEE", "#A3A8B6", 4)
    s += R(938, 392, 34, 153, "#232B46", 3, K, 4) + R(975, 404, 26, 141, "#C9CCD6", 3, K, 4) + R(1004, 388, 36, 157, "#D9A63E", 3, K, 4)
    s += P("M944 420h22 M944 432h22 M1010 418h24", stroke="#fff", w=4)
    # poster carta
    s += R(876, 636, 240, 284, "#FFFFFF", 4, "#C6C9D2", 8)
    s += E(962, 728, 50, 50, "#232B46") + F("M962 728V678A50 50 0 0 1 1008 748Z", "#D9A63E")
    s += "".join(F(f"M{x} 882h16v-{h}h-16Z", c) for x, h, c in [(952, 40, "#9CA1AF"), (980, 66, "#9CA1AF"), (1008, 98, "#232B46"), (1036, 78, "#9CA1AF")])
    return s

def chair():
    return (P("M792 1052 Q796 1028 830 1028 L992 1040 Q1030 1046 1030 1086 L1022 1330 L800 1330Z", "#20263F", K, 6)
            + P("M986 1066 Q1006 1072 1004 1100 L996 1300", stroke="#3D4666", w=12))

def desk():
    s = F("M-300 1280 L1080 1441 L813 1568 L-300 1300Z", "#FFFFFF")
    s = P("M-300 1262 L250 1232 L1180 1400 L1180 1420 L813 1570 L-300 1302Z", "#FBFBFD", K, 6)
    s += P("M-300 1302 L813 1570 L813 2300 L-300 2300Z", "url(#face)", K, 6)
    s += P("M813 1570 L1180 1420 L1180 2300 L813 2300Z", "#D9DBE2", K, 6)
    s += P("M-300 1326 L813 1596 L1180 1446", stroke=K, w=5) + F("M-300 1330 L813 1600 L813 1640 L-300 1372Z", "#000", .06)
    return s

def things():
    s = E(320, 1384, 210, 30, "#000", extra='opacity=".14" filter="url(#soft)"')
    s += P("M135 1320 L374 1399 L520 1368 L282 1296Z", "#C6CAD3", K, 6) + P("M135 1320 L374 1399 L374 1412 L135 1332Z", "#9DA2AF", K, 4) + P("M374 1399 L520 1368 L520 1380 L374 1412Z", "#AEB3BF", K, 4)
    s += F("M330 1352 L470 1374 L420 1386 L300 1348Z", "#2B3044") + "".join(P(f"M{x} {y}l16 4", stroke="#D9DCE3", w=4) for x, y in [(352, 1360), (384, 1366), (416, 1372), (400, 1377)])
    s += P("M66 1124 L290 1141 Q300 1142 305 1154 L374 1388 Q376 1399 362 1396 L142 1322 Q134 1319 131 1310 L58 1136 Q54 1122 66 1124Z", "url(#lap)", K, 7)
    s += E(207, 1254, 19, 24, "#232B46")
    # mug
    s += E(610, 1462, 100, 20, "#000", extra='opacity=".16" filter="url(#soft)"')
    s += P("M664 1362 q58 -2 50 44 q-8 38 -52 36", stroke=K, w=26) + P("M664 1362 q58 -2 50 44 q-8 38 -52 36", stroke="#fff", w=14)
    s += P("M530 1344 L538 1440 Q544 1466 602 1466 Q660 1466 664 1440 L674 1344Z", "#FFFFFF", K, 7) + F("M636 1360 L668 1352 L660 1442 Q652 1458 630 1462Z", "#C9CCD6", .5)
    s += E(602, 1344, 72, 20, "#fff", K, 7) + E(602, 1347, 56, 12, "#4A2E22")
    s += P("M588 1312 q-22 -26 0 -50 t0 -48 M626 1314 q-18 -22 0 -44", stroke="#C9CCD6", w=9)
    # buku nota
    s += E(848, 1464, 130, 18, "#000", extra='opacity=".14" filter="url(#soft)"')
    s += P("M724 1430 L866 1462 L962 1412 L962 1428 L866 1482 L724 1448Z", "#fff", K, 5) + P("M724 1430 L826 1384 L962 1412 L866 1462Z", "#232B46", K, 6) + P("M730 1442 L866 1473 L956 1422", stroke="#B9BDC8", w=3)
    return s

def plant():
    s = "".join(G(P("M0 0 Q34 -34 0 -92 Q-34 -34 0 0Z", c, K, 4) + P("M0 -6V-70", stroke=K, w=3), f"translate({x} {y}) rotate({a})") for x, y, a, c in [(14, 1190, -38, "#3E7A57"), (30, 1170, 4, "#4F9A6E"), (40, 1198, 46, "#3E7A57"), (6, 1220, -68, "#4F9A6E")])
    return s + P("M-30 1196 H72 L62 1290 H-20Z", "#232B46", K, 6)

def glove_rest(x, y):
    s = E(x+6, y+28, 78, 16, "#000", extra='opacity=".12" filter="url(#soft)"')
    s += P(f"M{x-58} {y+6} Q{x-64} {y-28} {x-22} {y-34} Q{x+22} {y-44} {x+48} {y-20} Q{x+70} {y} {x+44} {y+10} Q{x+52} {y+30} {x+24} {y+28} Q{x+14} {y+40} {x-6} {y+28} Q{x-30} {y+38} {x-40} {y+20} Q{x-62} {y+24} {x-58} {y+6}Z", "#fff", K, 6)
    return s + P(f"M{x-6} {y+28} q-2 -18 10 -26 M{x+24} {y+28} q-4 -18 4 -28 M{x+44} {y+10} q-14 -4 -22 -16", w=4)

def phone_hand(glow, gd, gl, ikon=""):
    """telefon + tangan yang pegang"""
    s = E(352, 1010, 150, 160, glow, extra='opacity=".28" filter="url(#soft)"') if glow else ""
    ph = R(-74, -136, 148, 272, "#20253A", 26, K, 7) + R(-60, -122, 120, 244, "#F6F7FA" if not glow else gl, 16, "none", 0) + R(-28, -122, 56, 18, "#20253A", 9, "none", 0)
    ph += R(-42, -36, 84, 74, glow or "#C9CCD6", 12, K, 4) + (ikon or P("M-14 -18 L22 1 L-14 20Z", "#fff", "#fff", 5))
    s += G(ph, "translate(346 1002) rotate(-15)")
    s += P("M352 1130 Q392 1150 438 1122 Q452 1096 440 1062 Q432 1030 414 1038 Q400 1048 410 1078 L400 1102 Q376 1100 352 1130Z", "#fff", K, 6)
    for i, (x, y) in enumerate([(292, 1042), (300, 1074), (312, 1104), (328, 1132)]):
        s += G(R(-26, -15, 56, 30, "#fff", 15, K, 6), f"translate({x} {y}) rotate(-12)")
    return s

def twinkle(x, y, r, c=GREEN):
    return F(f"M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z", c)

def note(x, y, w, title, rot=0, c=RED, tail=True):
    """kad notifikasi gaya rujukan"""
    b = P(f"M{-w/2} -52 H{w/2} Q{w/2+18} -52 {w/2+18} -34 V34 Q{w/2+18} 52 {w/2} 52 H{-w/2+70} L{-w/2+26} 92 L{-w/2+34} 52 H{-w/2} Q{-w/2-18} 52 {-w/2-18} 34 V-34 Q{-w/2-18} -52 {-w/2} -52Z", c, "#fff", 6)
    b += E(-w/2+30, 0, 26, 26, "#fff") + F(f"M{-w/2+16} 12 q6 -4 6 -16 q0 -14 8 -14 q8 0 8 14 q0 12 6 16Z", c) + P(f"M{w/2-6} -36l12 12 m0 -12l-12 12", stroke="#fff", w=4)
    saiz = min(40, int((w - 84) / max(len(title), 1) / 0.6))
    b += f'<text x="{-w/2+72}" y="6" font-size="{saiz}" font-weight="800" fill="#fff">{title}</text>' + P(f"M{-w/2+74} 30 H{w/2-30}", stroke="#fff", w=7, extra='opacity=".65"')
    return G(b, f"translate({x} {y}) rotate({rot})")

def mitt(x, y, rot=0, s=1):
    m = P("M-30 32 Q-46 -2 -32 -22 Q-28 -52 -10 -44 Q0 -64 16 -46 Q36 -54 34 -28 Q50 -18 42 6 Q54 14 46 28 Q36 38 26 28 Q18 46 -4 46 Q-24 46 -30 32Z", "#fff", K, 6)
    m += P("M-10 -44 q2 12 -2 22 M16 -46 q-2 12 -8 20 M34 -28 q-8 8 -16 12", w=4)
    return G(m, f"translate({x} {y}) rotate({rot}) scale({s})")

def window_box(x, y, w, h, title, accent=K):
    return (R(x, y, w, h, "#fff", 26, K, 6) + P(f"M{x} {y+70}H{x+w}", w=5) + "".join(E(x+40+i*38, y+36, 11, 11, c, K, 3) for i, c in enumerate([RED, "#E3AA3B", GREEN]))
            + f'<text x="{x+w/2+40}" y="{y+50}" font-size="34" font-weight="800" fill="{accent}" text-anchor="middle">{title}</text>')

def burst(cx, cy, r0, r1, angs, c):
    import math
    return "".join(P(f"M{cx+r0*math.cos(math.radians(a)):.0f} {cy+r0*math.sin(math.radians(a)):.0f} L{cx+r1*math.cos(math.radians(a)):.0f} {cy+r1*math.sin(math.radians(a)):.0f}", stroke=c, w=8) for a in angs)

def desk_far(y=1120):
    return P(f"M-20 {y} L1100 {y-30} L1100 1940 L-20 1940Z", "#FBFBFD", K, 6) + F(f"M-20 {y+22} L1100 {y-8} L1100 {y+30} L-20 {y+60}Z", "#000", .05)

def monitor(content, x=200, y=250, w=790, h=540):
    s = E(x+w/2, y+h+190, w/2+40, 30, "#000", extra='opacity=".12" filter="url(#soft)"')
    s += R(x-22, y-22, w+44, h+44, "#20253A", 30, K, 7) + R(x, y, w, h, "#FDFDFE", 12, "none", 0)
    s += f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{content}</svg>'
    s += P(f"M{x-22} {y+h+22} L{x+w+22} {y+h+22} L{x+w+80} {y+h+170} L{x-80} {y+h+170}Z", "url(#lap)", K, 7)
    for r in range(3):
        yy = y+h+40+r*34; pad = 22+r*18
        s += "".join(R(x-pad+i*((w+2*pad)/11), yy, (w+2*pad)/11-12, 24, "#2B3044", 6, "none", 0) for i in range(11))
    s += R(x+w/2-110, y+h+138, 220, 24, "#C6CAD3", 8, K, 4)
    return s

def torso_back():
    """hoodie sama macam depan, dilihat dari belakang (koordinat rig, tengah x=780)"""
    s = P("M754 1000 L754 1078 L806 1078 L806 1000Z", "#FFFFFF", K, 6)
    s += P("M646 1108 Q664 1060 702 1054 Q780 1046 858 1054 Q896 1060 914 1108 Q932 1210 924 1356 Q922 1380 896 1380 L664 1380 Q638 1380 636 1356 Q628 1210 646 1108Z", JENAMA["M"], K, 6)
    s += F("M862 1070 Q900 1085 912 1112 Q930 1220 922 1362 L872 1376 Q892 1220 862 1070Z", "#000", .13)
    s += P("M700 1054 Q704 1140 780 1152 Q856 1140 860 1054 Q780 1086 700 1054Z", JENAMA["M2"], K, 6)
    return s + cap_dada(780, 1258)

def head_back():
    hx, hy = 780, 866
    h = E(hx, hy, 215, 212, "#FFFFFF", K, 9) + F(f"M{hx+190} {hy-80} C{hx+250} {hy+80} {hx+100} {hy+230} {hx-80} {hy+195} C{hx+90} {hy+185} {hx+200} {hy+60} {hx+190} {hy-80}Z", "#DCDEE5", .7)
    h += P(f"M{hx-200} {hy-70} C{hx-200} {hy-200} {hx-80} {hy-270} {hx+30} {hy-262} L{hx+20} {hy-290} C{hx+90} {hy-288} {hx+130} {hy-260} {hx+142} {hy-228} C{hx+168} {hy-240} {hx+176} {hy-260} {hx+168} {hy-282} C{hx+216} {hy-240} {hx+224} {hy-150} {hx+196} {hy-78} C{hx+150} {hy-130} {hx+80} {hy-92} {hx+30} {hy-108} C{hx-50} {hy-70} {hx-130} {hy-104} {hx-200} {hy-70}Z", HAIR, K, 8)
    h += P(f"M{hx-90} {hy-216} Q{hx+10} {hy-256} {hx+110} {hy-214}", stroke=HAIR2, w=10)
    return G(h, f"translate({hx} {hy}) scale(.8) translate({-hx} {-hy})")

def shoulders():
    s = P("M60 1960 Q90 1770 330 1745 L750 1745 Q990 1770 1020 1960Z", JENAMA["M"], K, 8)
    return s + P("M390 1747 Q420 1850 540 1860 Q660 1850 690 1747 Q540 1800 390 1747Z", JENAMA["M2"], K, 7)

def mitt_point(x, y, rot=0, sc=1):
    """sarung tangan yang sama dengan jari telunjuk dipanjangkan"""
    m = P("M-30 32 Q-46 -2 -32 -22 Q-28 -40 -18 -40 L-18 -92 Q-17 -112 0 -112 Q17 -112 18 -92 L18 -40 Q36 -48 36 -26 Q52 -16 42 6 Q54 14 46 28 Q36 38 26 28 Q18 46 -4 46 Q-24 46 -30 32Z", "#fff", K, 6)
    m += P("M-16 -38 q4 14 -2 26 M18 -40 q-2 14 -10 22 M34 -26 q-8 8 -18 12", w=4)
    return G(m, f"translate({x} {y}) rotate({rot}) scale({sc})")


def cap_dada(x, y):
    teks = JENAMA["teks"]
    saiz = min(68, int(190 / max(len(teks), 1) * 1.45))
    return T(x, y, teks, saiz, JENAMA["tulis"], 900)


def hoodie():
    """badan hoodie watak (tengah x=780, bahu y=1112)"""
    M, M2 = JENAMA["M"], JENAMA["M2"]
    s = P("M706 1008 L712 1076 L752 1076 L752 1010Z", "#FFFFFF", K, 5)
    s += P("M656 1112 Q640 1052 704 1044 Q736 1108 812 1044 Q884 1050 900 1100 Q858 1100 806 1076 L704 1074Z", M2, K, 6)
    s += P("M660 1106 Q678 1062 708 1058 Q742 1118 806 1056 Q862 1064 890 1104 Q914 1200 908 1400 L660 1400 Q668 1240 660 1106Z", M, K, 6)
    s += F("M838 1076 Q878 1090 890 1110 Q912 1200 906 1400 L852 1400 Q870 1230 838 1076Z", "#000", .13)
    s += P("M728 1094 Q724 1104 725 1116", stroke="#fff", w=7) + P("M788 1096 Q790 1104 789 1118", stroke="#fff", w=7)
    s += E(725, 1122, 6, 10, "#fff", K, 3) + E(789, 1124, 6, 10, "#fff", K, 3)
    return f'<g class="badan">{s}{cap_dada(772, 1258)}</g>'


def tengkorak():
    """kepala tanpa muka dan jambul (muka dilukis oleh rig.js)"""
    s = E(HX, HY, HR, HR - 3, "#FFFFFF", K, 7) + F(f"M{HX+158} {HY-52} C{HX+196} {HY+78} {HX+80} {HY+186} {HX-50} {HY+158} C{HX+72} {HY+160} {HX+168} {HY+68} {HX+158} {HY-52}Z", "#DCDEE5", .6)
    j = P(f"M{HX-84} {HY-162} C{HX-60} {HY-196} {HX-36} {HY-214} {HX-4} {HY-216} L{HX-12} {HY-228} C{HX+28} {HY-228} {HX+54} {HY-210} {HX+64} {HY-188} C{HX+76} {HY-196} {HX+80} {HY-210} {HX+74} {HY-226} C{HX+100} {HY-204} {HX+104} {HY-168} {HX+84} {HY-136} C{HX+74} {HY-150} {HX+62} {HY-158} {HX+46} {HY-160} C{HX+4} {HY-176} {HX-40} {HY-172} {HX-84} {HY-162}Z", HAIR, K, 5)
    j += P(f"M{HX-36} {HY-192} Q{HX+4} {HY-212} {HX+44} {HY-194}", stroke=HAIR2, w=5)
    return s, j


def kepala():
    s, j = tengkorak()
    return f'<g class="kepala">{s}<g class="jambul">{j}</g><g class="muka"></g></g>'


def lengan(d, w=20):
    return f'<g class="lengan">{P(d, stroke=K, w=w)}</g>'


def sarung(x, y, rot=0, s=1):
    return f'<g class="gerak">{mitt(x, y, rot, s)}</g>'


def sarung_tunjuk(x, y, rot=0, sc=1):
    return f'<g class="gerak">{mitt_point(x, y, rot, sc)}</g>'
