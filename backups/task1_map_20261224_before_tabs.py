#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 1: Map · Bản đồ» (Vietnamese style, 11/12/2026).
Source: Mr. Nhan's WRITING TASK 1 MAP handouts (Core J 04/12/2026, Pre J 02/12/2026): compass, in/on/to the south, location phrases,
passive verbs of change, basic structure, tenses of the three map types. The handout maps are Cambridge / other websites' pictures,
so every map here is an original one drawn as inline SVG (no picture files)."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from lesson_kit import _plain
OUT = os.path.join(D, "preview", "task1-map.html")

def E(en, vi): VI[_plain(en)] = vi; return en
def exv(*pairs): return '<ul class="ex">' + "".join(f"<li>{E(en, vi)}{tv(en)}</li>" for en, vi in pairs) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def xo2(*rows):  # (wrong, why, right, right_vi)
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}{lab(why)}<br><span class="o">✓</span> {E(r, rv)}{tv(r)}</li>' for w, why, r, rv in rows) + "</ul>"
def para(q, a, av): return f"<li><b>Đề:</b> <i>{q}</i><br>→ {E(a, av)}{tv(a)}</li>"
def look(s): return f'<p class="legend"><b>Xem bản đồ:</b> {s}</p>'

# ---------------- maps (viewBox 520 wide so labels stay readable on a phone) ----------------
W, H = 520, 340
def txt(x, y, s, size=15, fill="#14231e", anchor="middle", w=600, rot=None):
    L = s.split("|"); y0 = y - (len(L) - 1) * size * .58 + size * .35
    r = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
    return f'<text x="{x}" y="{y0:.1f}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{fill}"{r}>' + "".join(f'<tspan x="{x}" dy="{0 if i == 0 else size*1.16:.1f}">{html.escape(t)}</tspan>' for i, t in enumerate(L)) + "</text>"
def B(x, y, w, h, s, fill="#fff", stroke="#5b6b66"): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>' + txt(x + w/2, y + h/2, s)
def area(x, y, w, h, s, fill, ly=None): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}"/>' + txt(x + w/2, ly or y + h/2, s)
def bar(x, y, w, h, fill): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'
def road(y, h=16, x=0, w=W): return bar(x, y - h/2, w, h, "#b9bec4") + f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="#fff" stroke-width="2" stroke-dasharray="12 9"/>'
def river(x, w=26, y0=0, y1=H): return bar(x - w/2, y0, w, y1 - y0, "#8ecbee")
def bridge(x, y, w=44, h=24): return f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="#c79a63" stroke="#7a5a30" stroke-width="1.6"/>'
def tree(x, y): return f'<rect x="{x-2}" y="{y+6}" width="4" height="8" fill="#7a5a30"/><circle cx="{x}" cy="{y}" r="9" fill="#3f9a56"/>'
def trees(*pts): return "".join(tree(*p) for p in pts)
def house(x, y): return f'<rect x="{x-8}" y="{y-2}" width="16" height="11" fill="#e9a06b" stroke="#8a5426"/><path d="M{x-11},{y-2} L{x},{y-11} L{x+11},{y-2} Z" fill="#b4552d"/>'
def houses(*pts): return "".join(house(*p) for p in pts)
def compass(x=496, y=26): return f'<path d="M{x},{y-18} L{x+7},{y+4} L{x},{y-1} L{x-7},{y+4} Z" fill="#14231e"/>' + txt(x, y + 14, "N", 13, w=800)
def svg(title, body, north=True, h=H, land="#f1f7e6"):
    return (f'<svg viewBox="0 0 {W} {h+30}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(title)}" style="font-family:inherit">'
            + txt(W/2, 14, title, 16, w=700) + f'<svg x="0" y="30" width="{W}" height="{h}" viewBox="0 0 {W} {h}"><rect x="0" y="0" width="{W}" height="{h}" fill="{land}" stroke="#14231e" stroke-width="2"/>{body}{compass() if north else ""}</svg></svg>')
def fig(*maps): return '<figure class="pf mp" title="Bấm để phóng to · Click to enlarge" onclick="this.classList.toggle(\'big\')">' + "".join(maps) + "</figure>"
def SIDE(f): return f.replace('class="pf mp"', 'class="pf side mp"')
GREEN, FARM, FOREST, FLOW = "#cfe8b4", "#f4e3a1", "#b9dfae", "#f6cfe0"

# compass rose
import math
def rose():
    cx, cy, r = 260, 150, 84; out = []
    for k, (n, main) in enumerate([("North", 1), ("North-east", 0), ("East", 1), ("South-east", 0), ("South", 1), ("South-west", 0), ("West", 1), ("North-west", 0)]):
        a = math.radians(-90 + 45 * k); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{"#1A5BD8" if main else "#7a8a86"}" stroke-width="{3 if main else 2}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{"#1A5BD8" if main else "#7a8a86"}"/>')
        dx = 14 if math.cos(a) > .1 else -14 if math.cos(a) < -.1 else 0; dy = -16 if k in (7, 0, 1) and not dx else 16 if k == 4 else (-6 if k in (1, 7) else 6 if k in (3, 5) else 0)
        out.append(txt(round(x + dx), round(y + dy), n, 16, anchor="start" if dx > 0 else "end" if dx < 0 else "middle", w=700))
    return "".join(out)
M_ROSE = fig(svg("The points of the compass", rose(), north=False, h=300, land="#ffffff"))

# one map: Easton
M_EASTON = fig(svg("Easton (population: 60,000)",
    '<ellipse cx="250" cy="170" rx="150" ry="128" fill="#f3d3b4"/><ellipse cx="250" cy="170" rx="66" ry="46" fill="#ffe27a"/>'
    '<line x1="250" y1="0" x2="250" y2="340" stroke="#7a2f2f" stroke-width="4"/><line x1="250" y1="0" x2="250" y2="340" stroke="#7a2f2f" stroke-width="14" stroke-dasharray="2 10"/>'
    + txt(292, 164, "Town|centre") + txt(190, 80, "Housing|area") + txt(262, 327, "Railway", anchor="start")
    + B(390, 60, 88, 42, "Hospital") + '<ellipse cx="64" cy="292" rx="52" ry="34" fill="#8ecbee"/>' + txt(64, 292, "Lake") + B(10, 140, 84, 48, "Industrial|estate")))

# in / on / to
M_GARDEN = fig(svg("A garden and the area around it",
    bar(130, 30, 260, 210, GREEN) + '<rect x="130" y="30" width="260" height="210" fill="none" stroke="#5b6b66" stroke-width="2"/>' + txt(260, 100, "Garden", 18, w=700)
    + '<ellipse cx="260" cy="190" rx="50" ry="24" fill="#8ecbee"/>' + txt(260, 190, "Pond") + bar(130, 234, 260, 10, "#b4552d") + txt(402, 239, "Wall", anchor="start") + B(205, 274, 110, 44, "Car park")))

# Brookdale 1995 / 2020
BD95 = svg("Brookdale in 1995", river(70) + road(170) + bridge(70, 170) + txt(116, 148, "Bridge") + txt(70, 300, "River", rot=-90) + txt(440, 152, "Main road")
    + B(150, 60, 96, 56, "Primary|school") + area(290, 40, 180, 92, "Farmland", FARM)
    + B(130, 200, 88, 50, "Shops") + B(232, 200, 84, 50, "Post|office") + area(345, 196, 160, 128, "Forest", FOREST) + trees((370, 222), (400, 216), (440, 222), (478, 216), (372, 290), (410, 296), (450, 290), (486, 294)))
BD20 = svg("Brookdale in 2020", river(70) + road(170, 28) + bridge(70, 170, h=36) + txt(116, 142, "Bridge") + txt(70, 300, "River", rot=-90) + txt(440, 146, "Main road")
    + B(134, 46, 130, 78, "Primary|school") + area(290, 40, 180, 88, "Houses", "#f8ead8", 84) + houses((310, 64), (345, 64), (380, 64), (415, 64), (450, 64), (310, 116), (345, 116), (380, 116), (415, 116), (450, 116))
    + B(112, 200, 108, 50, "Supermarket", "#dbeafe") + B(232, 200, 84, 50, "Post|office") + B(232, 276, 84, 46, "Bus|station", "#dbeafe") + B(345, 210, 72, 56, "Hotel", "#dbeafe") + B(430, 210, 76, 56, "Car|park", "#dbeafe"))
M_BD = fig(BD95, BD20)

# Linden Park 2000 / today
def park(title, body):
    return svg(title, bar(24, 20, 452, 262, GREEN) + '<rect x="24" y="20" width="452" height="262" fill="none" stroke="#5b6b66" stroke-width="3"/>' + bar(228, 276, 64, 12, "#f1f7e6") + txt(260, 264, "Entrance") + road(312) + txt(440, 312, "Park Road", 14) + '<ellipse cx="110" cy="84" rx="58" ry="36" fill="#8ecbee"/>' + txt(110, 84, "Lake") + area(336, 196, 124, 66, "Flower|garden", FLOW) + body)
LP00 = park("Linden Park in 2000", B(350, 44, 110, 48, "Playground") + '<circle cx="250" cy="154" r="9" fill="#7a8a86"/>' + txt(250, 178, "Statue") + B(46, 200, 120, 60, "Tennis|courts"))
LPNW = park("Linden Park today", '<ellipse cx="110" cy="84" rx="72" ry="50" fill="none" stroke="#7a5a30" stroke-width="3" stroke-dasharray="7 5"/>' + txt(150, 148, "Footpath", 14) + B(300, 34, 160, 78, "Playground") + B(212, 136, 80, 44, "Café", "#dbeafe") + B(46, 200, 120, 60, "Car park", "#dbeafe") + bar(470, 132, 12, 50, "#f1f7e6") + txt(464, 157, "Entrance", anchor="end"))
M_LP = fig(LP00, LPNW)

# Eastgate campus now / 2035
CNOW = svg("Eastgate campus now", B(30, 40, 92, 62, "Library") + B(360, 40, 108, 62, "Lecture|hall") + B(200, 138, 120, 64, "Car park") + area(30, 222, 160, 94, "Sports|field", GREEN) + B(360, 236, 120, 66, "Dormitory"))
CFUT = svg("Eastgate campus: plan for 2035", B(30, 36, 130, 84, "Library") + B(360, 40, 108, 62, "Lecture|hall") + B(202, 30, 116, 50, "Car park") + area(196, 130, 128, 76, "Garden", FLOW) + B(40, 236, 130, 66, "Sports|centre", "#dbeafe") + B(360, 236, 120, 66, "Student|centre", "#dbeafe"))
M_CP = fig(CNOW, CFUT)

# Greenford (Exercise 1)
M_GF = fig(svg("Greenford", river(400, 24) + road(180) + bridge(400, 180) + txt(446, 202, "Bridge", anchor="start", size=14).replace('x="446"', 'x="426"') + txt(340, 180, "High Street", 13) + txt(400, 300, "River", rot=-90, size=14)
    + area(16, 14, 110, 70, "Park", GREEN) + B(22, 116, 92, 44, "Library") + B(134, 116, 92, 44, "Bank") + B(246, 116, 100, 44, "Hospital")
    + B(22, 200, 92, 44, "School") + B(134, 200, 92, 44, "Cinema") + B(246, 200, 110, 44, "Supermarket")
    + '<ellipse cx="68" cy="298" rx="48" ry="28" fill="#8ecbee"/>' + txt(68, 298, "Lake") + B(140, 276, 80, 44, "Hotel") + B(437, 92, 62, 44, "Factory") + trees((423, 108), (511, 108), (424, 74), (446, 70), (470, 72), (494, 74), (424, 150), (446, 154), (470, 154), (494, 150))))

# Sandy Bay 1985 / 2015 (Exercise 7)
def bay(title, body): return svg(title, bar(0, 286, W, 54, "#8ecbee") + txt(260, 314, "Sea") + bar(180, 262, 340, 24, "#f6dfa0") + txt(350, 274, "Beach") + road(152) + txt(60, 152, "Main road", 13) + B(212, 186, 110, 50, "Primary|school") + body)
SB85 = bay("Sandy Bay in 1985", area(14, 20, 170, 112, "Forest", FOREST) + trees((36, 44), (70, 40), (110, 44), (156, 40), (40, 112), (80, 116), (120, 112), (158, 116)) + houses((216, 60), (256, 60), (216, 100), (256, 100)) + txt(236, 124, "Houses") + area(300, 20, 168, 112, "Farmland", FARM) + B(30, 172, 120, 44, "Fish market") + B(30, 250, 120, 48, "Fishing|port"))
SB15 = bay("Sandy Bay in 2015", area(14, 20, 264, 112, "Houses", "#f8ead8", 76) + houses((36, 48), (76, 48), (116, 48), (176, 48), (216, 48), (256, 48), (36, 112), (76, 112), (116, 112), (176, 112), (216, 112), (256, 112)) + area(300, 20, 100, 112, "Golf|course", GREEN) + B(410, 50, 70, 80, "Hotel", "#dbeafe") + B(30, 172, 120, 44, "Restaurants", "#dbeafe") + B(30, 250, 120, 48, "Marina", "#dbeafe") + B(370, 186, 110, 50, "Car park", "#dbeafe"))
M_SB = fig(SB85, SB15)

# Exercise 6 maps: they show exactly the changes listed in Q6. Four different landscapes, picture buildings.
def P(d, fill="none", stroke="none", w=1, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'
def R(x, y, w, h, fill, stroke="none", rx=2): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
def C(x, y, r, fill, stroke="none"): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
def tag(x, y, s):
    w = len(s) * 7.6 + 12
    return f'<rect x="{x-w/2}" y="{y-10}" width="{w}" height="19" rx="9" fill="#fff" opacity=".93"/>' + txt(x, y, s, 13, w=700)
def win(x, y, cols, rows): return "".join(R(x + 13*i, y + 12*j, 7, 7, "#bfe3fb", "#456", 1) for i in range(cols) for j in range(rows))
def ic(kind, x, y):
    """picture building centred on x, standing on the line y"""
    ink = "#3c4a46"
    if kind in ("school", "bigschool"):
        n = 2 if kind == "school" else 5; w = 24 + 13*n
        return (R(x-w/2, y-34, w, 34, "#f6c667", ink) + P(f"M{x-w/2-5},{y-34} L{x},{y-52} L{x+w/2+5},{y-34} Z", "#c0483a", ink)
                + win(x-w/2+13, y-28, n, 1) + R(x-5, y-13, 10, 13, "#7a4a2a") + P(f"M{x},{y-52} L{x},{y-66} L{x+13},{y-62} L{x},{y-58}", "#1A5BD8", ink))
    if kind == "house":
        return R(x-10, y-13, 20, 13, "#fbe3c2", ink) + P(f"M{x-13},{y-13} L{x},{y-25} L{x+13},{y-13} Z", "#d9653b", ink) + R(x-3, y-8, 6, 8, "#7a4a2a")
    if kind == "hotel":
        return R(x-30, y-66, 60, 66, "#8fb8e8", ink) + R(x-34, y-72, 68, 8, "#2f5f9e") + win(x-22, y-56, 4, 3) + R(x-8, y-14, 16, 14, "#7a4a2a")
    if kind == "cinema":
        return R(x-32, y-40, 64, 40, "#a58ac4", ink) + R(x-38, y-50, 76, 13, "#5b3d85") + "".join(C(x-30+12*i, y-43.5, 2.4, "#ffe066") for i in range(6)) + R(x-8, y-18, 16, 18, "#3b2a57")
    if kind == "market":
        return (R(x-38, y-32, 76, 32, "#fff", ink) + "".join(P(f"M{x-42+14*i},{y-44} h14 v12 a7,7 0 0 1 -14,0 Z", "#e04b3f" if i % 2 == 0 else "#fff", ink) for i in range(6))
                + R(x-28, y-20, 22, 14, "#bfe3fb", ink) + R(x+8, y-20, 14, 20, "#2f8a5b"))
    if kind == "post":
        return R(x-24, y-32, 48, 32, "#e8574a", ink) + P(f"M{x-28},{y-32} L{x},{y-46} L{x+28},{y-32} Z", "#a83228", ink) + R(x-13, y-24, 26, 16, "#fff", ink) + P(f"M{x-13},{y-24} L{x},{y-15} L{x+13},{y-24}", stroke=ink, w=1.4)
    if kind in ("library", "biglibrary", "museum", "bank"):
        n = {"library": 3, "biglibrary": 7, "museum": 5, "bank": 3}[kind]; w = 14*n + 10
        col = {"museum": "#efe3c4", "bank": "#d8e6d0"}.get(kind, "#cfe0f7")
        return (R(x-w/2, y-34, w, 34, col, ink) + P(f"M{x-w/2-6},{y-34} L{x},{y-54} L{x+w/2+6},{y-34} Z", "#8a9bb0", ink)
                + "".join(R(x-w/2+8+14*i, y-30, 7, 26, "#fff", ink, 1) for i in range(n)) + R(x-w/2-4, y-4, w+8, 4, "#8a9bb0")
                + (txt(x, y-41, "$", 12, w=800) if kind == "bank" else ""))
    if kind == "hospital":
        return R(x-34, y-46, 68, 46, "#fff", ink) + R(x-14, y-62, 28, 17, "#fff", ink) + R(x-3, y-59, 6, 12, "#d93a32", rx=0) + R(x-6, y-56, 12, 6, "#d93a32", rx=0) + win(x-26, y-36, 4, 1) + R(x-8, y-15, 16, 15, "#7a4a2a")
    if kind == "warehouse":
        return P(f"M{x-42},{y} V{y-30} Q{x},{y-58} {x+42},{y-30} V{y} Z", "#b9a58c", ink, 1.4) + R(x-20, y-24, 40, 24, "#6f5f4c", ink) + "".join(P(f"M{x-20},{y-18+6*i} h40", stroke="#b9a58c") for i in range(3))
    if kind == "factory":
        return (R(x+14, y-58, 9, 30, "#8c5a4a", ink) + C(x+22, y-66, 7, "#d5d9dd") + C(x+31, y-73, 9, "#d5d9dd")
                + P(f"M{x-30},{y} V{y-30} l15,-10 v10 l15,-10 v10 l15,-10 v10 h15 V{y} Z", "#aab2bd", ink, 1.4) + win(x-22, y-18, 4, 1))
    if kind == "bus":
        return R(x-34, y-28, 62, 22, "#f2b632", ink, 6) + "".join(R(x-29+14*i, y-24, 10, 8, "#bfe3fb", ink, 1) for i in range(4)) + C(x-20, y-5, 5, "#333") + C(x+16, y-5, 5, "#333")
    if kind == "sports":
        return P(f"M{x-48},{y} V{y-24} Q{x},{y-56} {x+48},{y-24} V{y} Z", "#7fc7c0", ink, 1.4) + C(x, y-27, 9, "#f08a2c", ink) + R(x-9, y-14, 18, 14, "#2f5f5b")
    if kind == "tennis":
        return R(x-48, y-52, 96, 52, "#3f9a7a", "#fff") + R(x-40, y-45, 80, 38, "none", "#fff", 0) + P(f"M{x},{y-52} V{y}", stroke="#fff", w=3) + C(x+22, y-30, 4, "#e9f542", ink)
    if kind == "carpark":
        cars = "".join(R(x-38+27*i, y-40+22*j, 18, 13, c, ink, 4) for j, row in enumerate((("#e8574a", "#4a86d9", "#fff"), ("#f2b632", "#7a8a86", "#57a86b"))) for i, c in enumerate(row))
        return R(x-48, y-48, 96, 48, "#c3c8ce", ink) + cars + R(x+40, y-62, 17, 17, "#1A5BD8") + txt(x+48.5, y-53, "P", 12, "#fff", w=800)
    if kind == "statue":
        return R(x-10, y-10, 20, 10, "#9aa3a0", ink) + P(f"M{x-6},{y-10} L{x-4},{y-30} L{x+4},{y-30} L{x+6},{y-10} Z", "#7a8a86", ink) + C(x, y-35, 5.5, "#7a8a86", ink) + P(f"M{x+3},{y-27} L{x+14},{y-38}", stroke="#7a8a86", w=4)
    if kind == "fountain":
        return (P(f"M{x-28},{y-12} Q{x},{y+10} {x+28},{y-12} Z", "#d5d9dd", ink, 1.4) + R(x-3, y-28, 6, 18, "#d5d9dd", ink)
                + "".join(P(f"M{x},{y-28} q{d},-20 {2*d},12", stroke="#3fa0dd", w=2.4) for d in (-13, -7, 7, 13)))
def paved(d, w): return P(d, stroke="#9aa0a8", w=w, extra='stroke-linecap="butt"') + P(d, stroke="#fff", w=2, extra='stroke-dasharray="11 9"')

def W1(t, new):  # river valley
    water = "M70,0 C130,80 20,150 80,230 S60,320 90,340"; road_d = "M0,196 C130,150 230,230 330,188 S470,150 520,168"
    b = P(water, stroke="#8ecbee", w=30) + P("M400,0 q45,30 120,22 V0 Z", "#cfe0a8") + paved(road_d, 30 if new else 15) + txt(472, 188 if new else 180, "Main road", 12) + txt(72, 300, "River", 13, rot=-72)
    if new:
        b += R(14, 160, 96, 34, "#c79a63", "#7a5a30") + P("M14,160 q48,-22 96,0", stroke="#7a5a30", w=4) + tag(62, 135, "Bridge")
        b += ic("bigschool", 175, 104) + tag(175, 118, "School") + "".join(ic("house", x, y) for x in (300, 334, 368, 402) for y in (60, 108)) + tag(350, 124, "Houses")
        b += ic("market", 190, 292) + tag(190, 307, "Supermarket") + ic("post", 312, 292) + tag(312, 307, "Post office") + ic("hotel", 440, 292) + tag(440, 307, "Hotel")
    else:
        b += ic("school", 175, 104) + tag(175, 118, "School")
        b += R(272, 34, 170, 92, "#f4e3a1", "#b89a3c") + "".join(P(f"M{282+18*i},42 v76", stroke="#c9ac4a", w=3) for i in range(9)) + tag(357, 80, "Farmland")
        b += ic("cinema", 190, 292) + tag(190, 307, "Old cinema") + ic("post", 312, 292) + tag(312, 307, "Post office")
        b += P("M378,230 q60,-30 132,4 v90 q-70,18 -132,-4 Z", "#b9dfae") + trees((398, 240), (432, 232), (468, 236), (496, 250), (392, 300), (424, 312), (462, 304), (492, 312), (400, 270), (490, 282)) + tag(445, 270, "Forest")
    return svg(t, b, land="#eef6e2")

def W2(t, new):  # town square with a crossroads and a roundabout
    b = R(0, 0, 520, 340, "#f4efe3") + paved("M0,190 H520", 26) + paved("M260,0 V340", 20) + C(260, 190, 46, "#9aa0a8") + C(260, 190, 30, "#b7dc9b") + txt(64, 190, "Main road", 12)
    b += ic("fountain" if new else "statue", 260, 204) + tag(260, 243, "Fountain" if new else "Statue")
    b += P("M420,0 q10,60 100,66 V0 Z", "#cfe8b4")
    if new:
        b += ic("bus", 130, 78) + tag(130, 95, "Bus station") + ic("carpark", 110, 300) + tag(110, 316, "Car park") + ic("museum", 438, 298) + tag(438, 316, "Museum")
        b += trees(*[(x, 157) for x in (20, 60, 100, 140, 180, 340, 380, 420, 460, 500)])
    else:
        b += ic("tennis", 110, 300) + tag(110, 316, "Tennis courts") + ic("bus", 330, 300) + tag(326, 316, "Bus station") + ic("warehouse", 438, 298) + tag(438, 316, "Warehouse")
    return svg(t, b, land="#f4efe3")

def W3(t, new):  # seaside town
    b = P("M396,0 C366,80 440,130 404,200 S420,300 392,340 H520 V0 Z", "#f6dfa0") + P("M422,0 C394,80 466,130 430,200 S446,300 418,340 H520 V0 Z", "#8ecbee")
    b += "".join(P(f"M{x},{y} q8,-7 16,0 t16,0", stroke="#fff", w=2.4) for x, y in ((462, 70), (466, 150), (470, 230), (456, 300))) + txt(482, 190, "Sea", 15, w=700)
    b += P("M462,262 l34,0 -8,14 -20,0 Z", "#c0483a") + P("M478,262 v-30 l18,26 Z", "#fff", "#3c4a46") + paved("M0,176 C120,140 260,214 392,170", 18) + txt(52, 152, "Main road", 12)
    if new:
        b += ic("biglibrary", 108, 100) + tag(108, 114, "Library") + "".join(ic("house", x, y) for x in (244, 280, 316, 352) for y in (70, 116)) + tag(298, 132, "Houses")
        b += ic("sports", 104, 290) + tag(104, 307, "Sports centre")
    else:
        b += ic("library", 108, 100) + tag(108, 114, "Library") + ic("factory", 254, 110) + ic("factory", 340, 110) + tag(297, 126, "Factories")
        b += R(40, 236, 140, 66, "#cfe8b4", "#8fb873") + tag(110, 269, "Grass")
    return svg(t, b, land="#f1f7e6")

_town = P("M96,128 C130,80 250,104 330,92 S450,130 436,210 S390,330 270,320 S110,330 86,252 S70,164 96,128 Z", "#f7ddc0", "#c99a6b", 2, 'stroke-dasharray="7 5"')
_rail = "M226,0 C200,90 282,170 244,250 S250,320 236,340"
W4 = svg("Oakfield",
    P("M0,0 h150 q-20,66 -150,74 Z", "#cfe0a8") + P("M20,44 l30,-32 30,32 Z", "#a8bf7a") + '<ellipse cx="462" cy="296" rx="44" ry="26" fill="#8ecbee"/>' + _town
    + P(_rail, stroke="#6b4a3a", w=13, extra='stroke-dasharray="3 5"') + P(_rail, stroke="#3c4a46", w=3) + tag(204, 30, "Railway") + tag(130, 152, "Town")
    + paved("M84,240 C180,214 330,262 434,226", 16)
    + ic("library", 290, 84) + tag(290, 97, "Library") + ic("bank", 368, 84) + tag(368, 97, "Bank") + ic("hospital", 452, 84) + tag(452, 97, "Hospital")
    + ic("school", 162, 214) + tag(108, 204, "School") + R(116, 262, 108, 48, "#cfe8b4") + trees((132, 270), (206, 270), (206, 294), (132, 294)) + tag(170, 286, "Park")
    + ic("factory", 356, 186) + trees((306, 152), (306, 190), (340, 208), (380, 208), (408, 186), (406, 148), (330, 122), (372, 112)) + tag(356, 200, "Factory"), land="#eef6e2")
M_Q = (fig(W1("Millford in 1990", False), W1("Millford in 2020", True)), fig(W2("Ashton in 2000", False), W2("Ashton today", True)),
       fig(W3("Redhill now", False), W3("Redhill: plan for 2035", True)), fig(W4))

S = []
# ---------------- A ----------------
S.append(("A", "What Is a Map Task?", "Dạng bài bản đồ là gì?", f"""
<p><b>Dạng bài bản đồ</b> (<i>map</i>) cho một hoặc hai bản đồ của một nơi: một ngôi làng, một thị trấn, một công viên, một khu trường học. Đề thường cho <b>hai bản đồ ở hai thời điểm</b>. Vì không có con số, bài viết trả lời hai câu hỏi: <b>cái gì nằm ở đâu</b> (<i>location</i>) và <b>cái gì đã thay đổi</b> (<i>change</i>).</p>
{table(["", "Charts", "Map"], [
 ["Thông tin", "<b>Biểu đồ:</b> số liệu", "<b>Bản đồ:</b> vị trí và sự thay đổi"],
 ["Câu hỏi chính", "<b>Biểu đồ:</b> Bao nhiêu? Tăng hay giảm? Nhóm nào lớn hơn?", "<b>Bản đồ:</b> Ở đâu? Cái gì mới, cái gì mất đi, cái gì giữ nguyên?"],
 ["Ngôn ngữ", "<b>Biểu đồ:</b> rise, fall, account for, twice as high as", "<b>Bản đồ:</b> to the north of, opposite, was replaced by, was converted into"]])}
{h3("Tenses", "Thì của động từ")}
<p>Trước khi viết, hãy xem <b>mốc thời gian của từng bản đồ</b>, vì mốc thời gian quyết định thì của động từ. Động từ chỉ sự thay đổi thường ở <b>thể bị động</b>, vì bản đồ không cho biết ai đã làm việc đó.</p>
{table(["Hai bản đồ", "Thì", "Ví dụ"], [
 ["Quá khứ và quá khứ (1995 và 2020)", "Quá khứ đơn", E("The farmland <b>was converted</b> into a residential area.", "Đất nông nghiệp được chuyển thành khu dân cư.")],
 ["Quá khứ và hiện tại (2000 và ngày nay)", "Hiện tại hoàn thành", E("The tennis courts <b>have been converted</b> into a car park.", "Sân quần vợt đã được chuyển thành bãi đỗ xe.")],
 ["Hiện tại và tương lai (bây giờ và kế hoạch 2035)", "Hiện tại đơn; tương lai với <i>will be + V3</i>", E("The dormitory <b>will be replaced</b> by a student centre.", "Ký túc xá sẽ được thay bằng một trung tâm sinh viên.")]])}
{M_BD}
{exv(("In 1995, there <b>was</b> a forest in the south-east of Brookdale.", "Năm 1995, có một khu rừng ở phía đông nam Brookdale."),
     ("The shops <b>were replaced</b> by a supermarket.", "Các cửa hàng được thay bằng một siêu thị."),
     ("The main road <b>was widened</b>.", "Đường chính được mở rộng."))}
<p class="pt"><b>By + năm.</b> Khi câu bắt đầu bằng <i>By 2020</i> (tính đến năm 2020), các thay đổi đã hoàn tất trước thời điểm đó, nên dùng <b>quá khứ hoàn thành</b>: <i>had been + V3</i>.</p>
{exv(("By 2020, the shops <b>had been replaced</b> by a supermarket.", "Đến năm 2020, các cửa hàng đã được thay bằng một siêu thị."),
     ("By 2020, the forest <b>had been cut down</b>.", "Đến năm 2020, khu rừng đã bị chặt."),
     ("By 2020, the farmland <b>had disappeared</b>.", "Đến năm 2020, đất nông nghiệp đã biến mất."))}
{xo2(("The shops replaced by a supermarket.", "thiếu động từ be", "The shops were replaced by a supermarket.", "Các cửa hàng được thay bằng một siêu thị."),
     ("The farmland was disappeared.", "disappear không dùng bị động", "The farmland disappeared.", "Đất nông nghiệp biến mất."),
     ("A student centre will built in the south-east.", "thiếu be", "A student centre will be built in the south-east.", "Một trung tâm sinh viên sẽ được xây ở phía đông nam."))}
{h3("The Introduction", "Câu mở bài")}
<p>Câu mở bài viết lại đề bằng từ khác. Với hai bản đồ, dùng <b><i>how … changed / has changed / will change</i></b> hoặc <b><i>the changes in …</i></b>; động từ chia theo mốc thời gian của đề.</p>
<ul class="ex">{para("The maps below show the village of Brookdale in 1995 and 2020.", "The maps illustrate how the village of Brookdale changed between 1995 and 2020.", "Các bản đồ minh họa ngôi làng Brookdale đã thay đổi như thế nào từ năm 1995 đến năm 2020.")}
{para("The plans below show Linden Park in 2000 and today.", "The plans illustrate how Linden Park has changed since 2000.", "Các sơ đồ minh họa công viên Linden đã thay đổi như thế nào kể từ năm 2000.")}
{para("The maps below show Eastgate campus now and a plan for its development by 2035.", "The maps compare the present layout of Eastgate campus with a plan for 2035.", "Các bản đồ so sánh cách bố trí hiện tại của khu trường Eastgate với kế hoạch cho năm 2035.")}</ul>
{xo2(("The maps illustrate how did Brookdale change between 1995 and 2020.", "câu hỏi gián tiếp không đảo ngữ", "The maps illustrate how Brookdale changed between 1995 and 2020.", "Các bản đồ minh họa Brookdale đã thay đổi như thế nào từ năm 1995 đến năm 2020."),
     ("The maps show the changes in Brookdale between 1995 to 2020.", "between … and …", "The maps show the changes in Brookdale between 1995 and 2020.", "Các bản đồ thể hiện những thay đổi ở Brookdale từ năm 1995 đến năm 2020."))}
{h3("The Overview", "Đoạn tổng quan")}
<p>Đoạn tổng quan trả lời hai câu hỏi: <b>nhìn chung nơi này thay đổi ra sao</b> (đông đúc hơn, hiện đại hơn, có thêm nhiều tiện ích) và <b>điều gì vẫn giữ nguyên</b>. Hai ý này thường được nối bằng <i>while</i> hoặc <i>However</i>. Không kể từng tòa nhà, vì đó là việc của đoạn chi tiết.</p>
{M_LP}
{exv(("Overall, the park now has more facilities for visitors, <b>while</b> the lake and the flower garden <b>have remained unchanged</b>.", "Nhìn chung, công viên hiện có nhiều tiện ích hơn cho du khách, trong khi hồ nước và vườn hoa vẫn giữ nguyên."),
     ("Overall, Linden Park <b>has become</b> more modern and easier to enter.", "Nhìn chung, công viên Linden đã trở nên hiện đại hơn và dễ vào hơn."),
     ("Overall, several facilities have been added, <b>but</b> the natural features of the park <b>have not changed</b>.", "Nhìn chung, một số tiện ích đã được thêm vào, nhưng cảnh quan tự nhiên của công viên không thay đổi."))}
{xo2(("Overall, the statue was replaced by a café, the tennis courts became a car park, and a footpath was built.", "kể chi tiết từng thay đổi", "Overall, the park now has more facilities for visitors, while its natural features have not changed.", "Nhìn chung, công viên hiện có nhiều tiện ích hơn cho du khách, trong khi cảnh quan tự nhiên không thay đổi."),
     ("Overall, the park is better because people need more parking spaces.", "ý kiến và nguyên nhân không có trong bản đồ", "Overall, the park has become more modern since 2000.", "Nhìn chung, công viên đã trở nên hiện đại hơn kể từ năm 2000."))}
{h3("Grouping the details", "Chia nhóm cho hai đoạn chi tiết")}
<p>Có hai cách chia. Cách thứ nhất dễ dùng hơn; cách thứ hai phù hợp khi bản đồ có nhiều thay đổi.</p>
{table(["Cách chia", "Details 1", "Details 2"], [
 ["Theo thời gian", "<b>Đoạn 1:</b> mô tả bản đồ thứ nhất", "<b>Đoạn 2:</b> mô tả bản đồ thứ hai, so sánh với bản đồ thứ nhất"],
 ["Theo khu vực", "<b>Đoạn 1:</b> thay đổi ở phía bắc (hoặc phía tây)", "<b>Đoạn 2:</b> thay đổi ở phía nam (hoặc phía đông)"]])}
{look("công viên Linden ở mục c.")}
{exv(("In 2000, there was a lake in the north-west of the park and a playground in the north-east.", "Năm 2000, có một hồ nước ở phía tây bắc công viên và một sân chơi ở phía đông bắc."),
     ("Today, the playground is larger, and there is a café in the centre.", "Ngày nay, sân chơi rộng hơn và có một quán cà phê ở trung tâm."),
     ("In the south of the park, the tennis courts have been converted into a car park.", "Ở phía nam công viên, sân quần vợt đã được chuyển thành bãi đỗ xe."))}
"""))

# ---------------- B ----------------
S.append(("B", "Language for Maps", "Ngôn ngữ mô tả bản đồ", f"""
<p>Bài bản đồ cần hai nhóm từ: từ chỉ <b>vị trí</b> (mục a đến c) và từ chỉ <b>sự thay đổi</b> (mục d đến f).</p>
{h3("Compass points", "Các hướng trên bản đồ")}
<p>Bản đồ thường có mũi tên chữ <b>N</b> chỉ hướng bắc. Bốn hướng chính là <i>north, east, south, west</i>; bốn hướng phụ ghép từ hai hướng chính, trong đó <i>north</i> và <i>south</i> luôn đứng trước: <i>north-east</i>, không viết <i>east-north</i>.</p>
{SIDE(M_ROSE)}
{note("<b>Cách viết:</b> tiếng Anh – Anh dùng dấu gạch nối (<i>north-west</i>), tiếng Anh – Mỹ viết liền (<i>northwest</i>). Các hướng <b>không viết hoa</b>, trừ khi là tên riêng của một vùng (<i>the Northwest</i> là một vùng của nước Mỹ).")}
{h3("in, on and to", "Phân biệt in, on và to")}
<p>Ba giới từ này cho biết vật ở <b>bên trong</b>, <b>ở cạnh</b> hay <b>bên ngoài</b> một khu vực. <b>in the south of</b>: nằm bên trong, ở phần phía nam. <b>on the south side of</b>: nằm ở cạnh phía nam. <b>to the south of</b>: nằm bên ngoài, về phía nam.</p>
{SIDE(M_GARDEN)}
{exv(("There is a pond <b>in the south of</b> the garden.", "Có một cái ao ở phía nam khu vườn (bên trong vườn)."),
     ("There is a wall <b>on the south side of</b> the garden.", "Có một bức tường ở cạnh phía nam của khu vườn."),
     ("There is a car park <b>to the south of</b> the garden.", "Có một bãi đỗ xe về phía nam khu vườn (bên ngoài vườn)."))}
{h3("Describing locations", "Mô tả vị trí")}
<p>Để nói vật gì nằm ở đâu, dùng <b>is located / is situated / lies</b> + vị trí, hoặc <b>There is / There are</b> + vật + vị trí. Đường sá, sông và đường sắt dùng <b>run</b>: <i>run through</i> (chạy xuyên qua), <i>run from … to …</i> (chạy từ … đến …).</p>
{SIDE(M_EASTON)}
{exv(("The hospital <b>is located to the north-east of</b> Easton.", "Bệnh viện nằm về phía đông bắc của Easton."),
     ("A lake <b>lies</b> to the south-west of the town.", "Một hồ nước nằm về phía tây nam của thị trấn."),
     ("A railway <b>runs through</b> the town <b>from north to south</b>.", "Một tuyến đường sắt chạy xuyên qua thị trấn từ bắc xuống nam."),
     ("Easton, <b>which has a population of 60,000</b>, has a railway <b>running through it</b>.", "Easton, có dân số 60.000 người, có một tuyến đường sắt chạy xuyên qua."))}
{table(["Cụm từ", "Nghĩa", "Ví dụ"], [
 ["next to", "ngay cạnh", E("The post office is <b>next to</b> the shops.", "Bưu điện ở ngay cạnh các cửa hàng.")],
 ["opposite", "đối diện", E("The school is <b>opposite</b> the shops.", "Trường học ở đối diện các cửa hàng.")],
 ["between A and B", "ở giữa hai vật", E("The shops are <b>between</b> the river <b>and</b> the post office.", "Các cửa hàng nằm giữa con sông và bưu điện.")],
 ["close to", "gần", E("The shops are <b>close to</b> the river.", "Các cửa hàng ở gần con sông.")],
 ["surrounded by", "được bao quanh bởi", E("The town centre is <b>surrounded by</b> housing.", "Trung tâm thị trấn được bao quanh bởi nhà ở.")],
 ["just outside", "ngay bên ngoài", E("The hospital is <b>just outside</b> the town.", "Bệnh viện ở ngay bên ngoài thị trấn.")],
 ["across", "bắc qua, bên kia", E("There is a bridge <b>across</b> the river.", "Có một cây cầu bắc qua sông.")],
 ["separate A from B", "ngăn cách A với B", E("The main road <b>separates</b> the school <b>from</b> the post office.", "Đường chính ngăn cách trường học với bưu điện.")]])}
{look("làng Brookdale năm 1995 (phần A, mục a) và thị trấn Easton ở trên.")}
{xo2(("The hospital locates to the north-east of the town.", "dùng is located", "The hospital is located to the north-east of the town.", "Bệnh viện nằm về phía đông bắc của thị trấn."),
     ("The town has a railway runs through it.", "hai động từ has và runs", "The town has a railway running through it.", "Thị trấn có một tuyến đường sắt chạy xuyên qua."),
     ("The school is opposite of the shops.", "opposite không đi với of", "The school is opposite the shops.", "Trường học ở đối diện các cửa hàng."))}
{h3("New and lost features", "Thêm mới và mất đi")}
<p>Khi một vật <b>chỉ có ở bản đồ thứ hai</b>, nó được xây mới. Khi một vật <b>chỉ có ở bản đồ thứ nhất</b>, nó bị phá bỏ hoặc được thay thế. Cụm <b>to make way for</b> (để nhường chỗ cho) nối hai việc này trong một câu.</p>
{M_BD}
{table(["Đối tượng", "Động từ", "Nghĩa"], [
 ["Tòa nhà, cầu, đường", "was built / constructed / erected", "được xây"],
 ["Tòa nhà", "was demolished / knocked down", "bị phá bỏ"],
 ["Cây, rừng", "was cut down / chopped down / cleared", "bị chặt, bị dọn đi"],
 ["Cây", "were planted", "được trồng"],
 ["Tiện ích (cửa hàng, rạp phim, trung tâm)", "was opened / set up", "được mở, được lập ra"],
 ["Mọi đối tượng", "was replaced by", "được thay bằng"]])}
{exv(("A bus station <b>was built</b> to the south of the post office.", "Một bến xe buýt được xây ở phía nam bưu điện."),
     ("The shops <b>were demolished and replaced by</b> a supermarket.", "Các cửa hàng bị phá bỏ và được thay bằng một siêu thị."),
     ("The forest <b>was cut down to make way for</b> a hotel and a car park.", "Khu rừng bị chặt để nhường chỗ cho một khách sạn và một bãi đỗ xe."))}
{xo2(("The forest was cut down to make way a hotel.", "make way for", "The forest was cut down to make way for a hotel.", "Khu rừng bị chặt để nhường chỗ cho một khách sạn."),
     ("The shops were replaced to a supermarket.", "replaced by", "The shops were replaced by a supermarket.", "Các cửa hàng được thay bằng một siêu thị."))}
{h3("Changed features", "Thay đổi về kích thước, vị trí và công dụng")}
<p>Khi một vật <b>có ở cả hai bản đồ nhưng khác đi</b>, hãy xem nó khác ở điểm nào: lớn hơn, chuyển chỗ, hay được dùng vào việc khác.</p>
{M_CP}
{table(["Thay đổi", "Động từ", "Nghĩa"], [
 ["Kích thước", "was extended / expanded", "được mở rộng (tòa nhà, khu vực)"],
 ["Độ rộng của đường", "was widened / narrowed", "được mở rộng / bị thu hẹp"],
 ["Vị trí", "was moved / relocated to", "được chuyển đến"],
 ["Công dụng", "was converted / turned into", "được chuyển thành"],
 ["Tình trạng", "was renovated / modernised", "được tu sửa / hiện đại hóa"],
 ["Hoạt động trở lại", "was reopened", "được mở lại (tuyến đường sắt, rạp hát)"]])}
{exv(("The library <b>will be extended</b>.", "Thư viện sẽ được mở rộng."),
     ("The car park <b>will be relocated to</b> the north of the campus.", "Bãi đỗ xe sẽ được chuyển đến phía bắc khu trường."),
     ("The centre of the campus <b>will be turned into</b> a garden.", "Khu trung tâm của trường sẽ được chuyển thành một khu vườn."))}
{note("<b>Phân biệt replaced by và converted into:</b> <i>replaced by</i> là vật cũ <b>không còn</b>, vật khác thế chỗ (<i>The statue has been replaced by a café</i>). <i>converted into</i> là vật cũ <b>vẫn còn</b> nhưng đổi công dụng (<i>The warehouse was converted into a museum</i>: vẫn tòa nhà đó).")}
{h3("No change", "Không thay đổi")}
<p>Những gì giữ nguyên cũng là thông tin quan trọng. Dùng <b>remain unchanged, stay the same</b> hoặc <b>There were no changes to …</b>. <i>Remain</i> và <i>stay</i> không dùng bị động.</p>
{look("làng Brookdale ở mục d.")}
{exv(("The post office <b>remained unchanged</b>.", "Bưu điện vẫn giữ nguyên."),
     ("The river <b>stayed the same</b>.", "Con sông vẫn như cũ."),
     ("<b>There were no changes to</b> the river or the post office.", "Con sông và bưu điện không có thay đổi nào."))}
{xo2(("The post office was remained unchanged.", "remain không dùng bị động", "The post office remained unchanged.", "Bưu điện vẫn giữ nguyên."),
     ("The river stayed same.", "thiếu the", "The river stayed the same.", "Con sông vẫn như cũ."))}
"""))

# ---------------- C ----------------
BASIC = [("The shops were demolished. A supermarket was built.", "The shops were demolished to make way for a supermarket.", "Các cửa hàng bị phá bỏ để nhường chỗ cho một siêu thị."),
         ("There was a school. It was in the north. There was farmland. It was east of the school.", "There was a school in the north, with a large area of farmland to the east of it.", "Có một trường học ở phía bắc, với một khu đất nông nghiệp rộng ở phía đông của trường."),
         ("The primary school was extended. The post office did not change.", "The primary school was extended, while the post office remained unchanged.", "Trường tiểu học được mở rộng, trong khi bưu điện vẫn giữ nguyên.")]
MODEL = [("Introduction", "The maps illustrate how the village of Brookdale changed between 1995 and 2020.",
          "Các bản đồ minh họa ngôi làng Brookdale đã thay đổi như thế nào từ năm 1995 đến năm 2020."),
         ("Overview", "Overall, the village became much more developed, as its farmland and forest disappeared and several new facilities were built. However, the river and the post office remained unchanged.",
          "Nhìn chung, ngôi làng trở nên phát triển hơn nhiều, khi đất nông nghiệp và rừng biến mất và một số tiện ích mới được xây dựng. Tuy nhiên, con sông và bưu điện vẫn giữ nguyên."),
         ("Details 1", "In 1995, Brookdale was a small village with a river on its west side and a main road running through it from west to east. To the north of the road, there was a primary school, with a large area of farmland to the east of it. On the south side of the road, there were some shops and a post office, and a forest covered the south-east of the village.",
          "Năm 1995, Brookdale là một ngôi làng nhỏ có con sông ở phía tây và một con đường chính chạy xuyên qua từ tây sang đông. Ở phía bắc con đường có một trường tiểu học, với một khu đất nông nghiệp rộng ở phía đông của trường. Ở phía nam con đường có vài cửa hàng và một bưu điện, và một khu rừng bao phủ phía đông nam ngôi làng."),
         ("Details 2", "By 2020, the main road had been widened, and the area to the north of it had changed considerably. The primary school had been extended, and the farmland had been converted into a residential area. To the south, the shops had been replaced by a supermarket, and a bus station had been built next to the post office. Finally, the forest had been cut down to make way for a hotel and a car park.",
          "Đến năm 2020, đường chính đã được mở rộng, và khu vực phía bắc con đường đã thay đổi đáng kể. Trường tiểu học đã được mở rộng, và đất nông nghiệp đã được chuyển thành khu dân cư. Ở phía nam, các cửa hàng đã được thay bằng một siêu thị, và một bến xe buýt đã được xây bên cạnh bưu điện. Cuối cùng, khu rừng đã bị chặt để nhường chỗ cho một khách sạn và một bãi đỗ xe.")]
for _, en, vn in MODEL: VI[en] = vn
NW = sum(len(en.split()) for _, en, _ in MODEL)
S.append(("C", "Writing the Report", "Viết bài hoàn chỉnh", f"""
{h3("From basic to improved sentences", "Từ câu đơn giản đến câu hoàn chỉnh")}
<div class="box" style="font-weight:400"><i>The maps below show the village of Brookdale in 1995 and 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></div>
{M_BD}
<p>Nhiều câu ngắn kiểu <i>"There was … It was …"</i> đúng ngữ pháp nhưng rời rạc. Câu tốt <b>gộp</b> vị trí và sự thay đổi lại với nhau bằng <i>to make way for</i>, <i>with</i> + danh từ, hoặc <i>while</i>.</p>
<ul class="ex xo">{"".join(f'<li><span class="x">✗</span> {b}<br><span class="o">✓</span> {E(i, v)}{tv(i)}</li>' for b, i, v in BASIC)}</ul>
{h3("A model answer", "Bài mẫu")}
{"".join(f'<p><span class="cl {"ind" if k == "Overview" else "dep" if k.startswith("Details") else ""}"><b>{k}</b></span> {en}{tv(en)}</p>' for k, en, _ in MODEL)}
<p class="legend">{NW} words · tổng quan nêu thay đổi chung và điều giữ nguyên; đoạn chi tiết thứ nhất mô tả bản đồ 1995 bằng quá khứ đơn, đoạn thứ hai mô tả các thay đổi bằng quá khứ hoàn thành vì bắt đầu với <i>By 2020</i>.</p>
"""))

# ---------------- PRACTICE ----------------
E1 = [
 ("The park is in the ______ of Greenford.", "north-west", "north-east", "south-west", "south-east", "Công viên ở góc trên bên trái = tây bắc."),
 ("The lake is in the ______ of Greenford.", "south-west", "south-east", "north-west", "north-east", "Hồ ở góc dưới bên trái = tây nam."),
 ("The bank is ______ the library and the hospital.", "between", "opposite", "among", "across", "between A and B = ở giữa hai vật."),
 ("The cinema is ______ the bank.", "opposite", "between", "surrounded by", "to the north of", "Hai tòa nhà đối diện nhau qua đường High Street."),
 ("The school is directly opposite the ______.", "library", "bank", "hotel", "hospital", "Trường học và thư viện đối diện nhau qua đường."),
 ("The park is located ______ the library.", "to the north of", "to the south of", "to the east of", "to the west of", "Công viên ở phía trên thư viện = phía bắc."),
 ("High Street runs through the town from ______.", "west to east", "north to south", "south to north", "north-west to south-east", "Đường chạy ngang = từ tây sang đông."),
 ("The river runs through Greenford from ______.", "north to south", "west to east", "east to west", "south-west to north-east", "Con sông chạy dọc = từ bắc xuống nam."),
 ("The factory is ______ by trees.", "surrounded", "surrounding", "surrounds", "surround", "be surrounded by = được bao quanh bởi."),
 ("The river ______ the factory from the rest of the town.", "separates", "replaces", "locates", "relocates", "separate A from B = ngăn cách A với B."),
 ("There is a bridge ______ the river.", "across", "among", "opposite", "between", "a bridge across the river = cây cầu bắc qua sông."),
 ("The factory is on the ______ side of the river.", "east", "west", "south", "north", "Nhà máy ở bên phải con sông = phía đông."),
 ("The supermarket is on the ______ side of High Street.", "south", "north", "east", "west", "Siêu thị ở phía dưới con đường = phía nam."),
 ("The hospital is ______ the bank.", "next to", "opposite", "surrounded by", "to the west of", "Bệnh viện ở ngay cạnh ngân hàng."),
 ("The library, the bank and the hospital are ______ the north side of High Street.", "on", "in", "to", "at", "on the north side of."),
 ("The hospital is to the ______ of the library.", "east", "west", "north", "south", "Bệnh viện ở bên phải thư viện = phía đông."),
 ("The hotel is to the ______ of the cinema.", "south", "north", "east", "west", "Khách sạn ở phía dưới rạp chiếu phim = phía nam."),
 ("The lake is to the ______ of the hotel.", "west", "east", "north", "south", "Hồ ở bên trái khách sạn = phía tây."),
 ("The cinema is between the school and the ______.", "supermarket", "library", "bank", "hospital", "Ba tòa nhà phía nam đường: school – cinema – supermarket."),
 ("The supermarket is ______ the river than the school is.", "closer to", "close to", "closer", "closest to", "so sánh hơn: closer to … than."),
]
E2 = [
 ("The farmland was converted ______ a residential area.", "into", "by", "for", "of", "be converted into = được chuyển thành."),
 ("The old shops were replaced ______ a supermarket.", "by", "to", "into", "for", "be replaced by = được thay bằng."),
 ("The trees were cut ______ to make way for a hotel.", "down", "on", "for", "to", "cut down = chặt (cây)."),
 ("The forest was cleared to make way ______ a car park.", "for", "to", "of", "into", "make way for = nhường chỗ cho."),
 ("The bus station was relocated ______ the north of the town.", "to", "into", "by", "of", "be relocated to = được chuyển đến."),
 ("The old factory was knocked ______ in 2010.", "down", "on", "to", "for", "knock down = phá bỏ."),
 ("The school was extended, so it became ______.", "larger", "narrower", "smaller", "the same", "extend = mở rộng → lớn hơn."),
 ("A new bridge was ______ across the river.", "built", "planted", "cut down", "cleared", "Cầu được xây: be built."),
 ("Rows of trees were ______ along the main road.", "planted", "constructed", "renovated", "knocked down", "Cây được trồng: be planted."),
 ("The road was too narrow, so it was ______.", "widened", "narrowed", "planted", "converted", "widen = làm rộng ra."),
 ("The disused railway line was ______ in 2015, and trains now run on it again.", "reopened", "demolished", "planted", "cleared", "reopen = mở lại."),
 ("The old cinema was ______, and a hotel was built in its place.", "demolished", "extended", "renovated", "reopened", "demolish = phá bỏ; in its place = thế vào chỗ đó."),
 ("The post office ______ unchanged.", "remained", "was remained", "remaining", "has been remained", "remain không dùng bị động."),
 ("There ______ no changes to the river between 1990 and 2020.", "were", "was", "have", "had", "There were + danh từ số nhiều."),
 ("The warehouse has been turned ______ a museum.", "into", "by", "of", "with", "be turned into = được chuyển thành."),
 ("A railway runs ______ the town from north to south.", "through", "between", "among", "opposite", "run through = chạy xuyên qua."),
 ("The hotel is surrounded ______ gardens.", "by", "of", "to", "from", "be surrounded by."),
 ("The airport is located just ______ the town.", "outside", "surrounded", "next", "away", "just outside = ngay bên ngoài."),
 ("The village has a main road ______ through it.", "running", "runs", "ran", "is running", "has + danh từ + V-ing."),
 ("______ 2020, the forest had been cut down.", "By", "Since", "Between", "From", "By + năm + quá khứ hoàn thành."),
]
E3 = [
 ("The old market was replaced by a supermarket.", "The old market replaced by a supermarket.", "The old market was replaced a supermarket.", "The old market was replace by a supermarket.", "bị động: was + V3 + by."),
 ("The trees were cut down to make way for a car park.", "The trees cut down to make way for a car park.", "The trees were cut down to make way a car park.", "The trees was cut down to make way for a car park.", "were cut down … to make way for."),
 ("The hospital is located to the north-east of the town.", "The hospital locates to the north-east of the town.", "The hospital is locating to the north-east of the town.", "The hospital located to the north-east of the town.", "be located (bị động)."),
 ("The town has changed a lot since 2000.", "The town has change a lot since 2000.", "The town is changing a lot since 2000.", "The town have changed a lot since 2000.", "since + mốc thời gian → has + V3."),
 ("A new sports centre will be built in the south-west.", "A new sports centre will build in the south-west.", "A new sports centre will be build in the south-west.", "A new sports centre will built in the south-west.", "will be + V3."),
 ("In 1990, there was a school in the north of the village.", "In 1990, there is a school in the north of the village.", "In 1990, there were a school in the north of the village.", "In 1990, there has been a school in the north of the village.", "Năm đã qua, danh từ số ít → there was."),
 ("The village has a railway running through it.", "The village has a railway runs through it.", "The village has a railway which running through it.", "The village has a railway run through it.", "has + danh từ + V-ing."),
 ("The post office remained unchanged.", "The post office was remained unchanged.", "The post office remained unchange.", "The post office remaining unchanged.", "remain không dùng bị động; unchanged là tính từ."),
 ("The maps illustrate how the village changed between 1995 and 2020.", "The maps illustrate how did the village change between 1995 and 2020.", "The maps illustrate how the village changed between 1995 to 2020.", "The maps illustrates how the village changed between 1995 and 2020.", "Câu hỏi gián tiếp không đảo ngữ; between … and."),
 ("The bank is situated between the library and the hospital.", "The bank is situated between the library to the hospital.", "The bank situates between the library and the hospital.", "The bank is situated among the library and the hospital.", "be situated between A and B."),
 ("The cinema was knocked down, and a hotel was built in its place.", "The cinema knocked down, and a hotel built in its place.", "The cinema was knock down, and a hotel was build in its place.", "The cinema was knocked down, and a hotel was built in it place.", "was + V3; in its place."),
 ("The main road runs from north to south.", "The main road is run from north to south.", "The main road run from north to south.", "The main road running from north to south.", "run ở thể chủ động, chủ ngữ số ít → runs."),
 ("The playground has been extended since 2000.", "The playground has been extend since 2000.", "The playground was been extended since 2000.", "The playground have been extended since 2000.", "has been + V3."),
 ("There are now two hotels near the beach.", "There is now two hotels near the beach.", "There now two hotels near the beach.", "There have now two hotels near the beach.", "there are + danh từ số nhiều."),
 ("The farmland to the east of the river disappeared.", "The farmland to the east of the river was disappeared.", "The farmland to the east of the river disappearing.", "The farmland to the east of the river were disappeared.", "disappear không dùng bị động."),
 ("The school is opposite the park.", "The school is opposite of the park.", "The school opposites the park.", "The school opposite the park.", "be opposite + danh từ."),
 ("Most of the farmland became a residential area.", "Most of the farmland was became a residential area.", "Most of the farmland has became a residential area.", "Most of the farmland becoming a residential area.", "become không dùng bị động; quá khứ: became."),
 ("The school in the south has not changed.", "The school in the south has not change.", "The school in the south did not changed.", "The school in the south have not changed.", "has not + V3."),
 ("The old station was relocated to the city centre.", "The old station was relocated the city centre.", "The old station was relocate to the city centre.", "The old station relocated was to the city centre.", "be relocated to."),
 ("By 2020, the shops had been replaced by a supermarket.", "By 2020, the shops had replaced by a supermarket.", "By 2020, the shops had been replace by a supermarket.", "By 2020, the shops has been replaced by a supermarket.", "By + năm: had been + V3."),
]
E4 = [  # notes, good, too detailed, opinion/cause, wrong
 ("Village, 1990 → 2020: farmland → houses; forest → houses; small shop → shopping centre; river and church: no change.",
  "Overall, the village became much more built-up, while the river and the church stayed the same.",
  "Overall, the farmland became houses, the forest became houses and the small shop became a shopping centre.",
  "Overall, the village grew because people wanted to live near the river.",
  "Overall, the village lost many of its houses, but the farmland remained unchanged."),
 ("Park, 2000 → today: pond → swimming pool; flower beds → café; new playground; trees: no change.",
  "Overall, the park has gained several new facilities, but its trees have not changed.",
  "Overall, the pond has become a swimming pool, the flower beds have become a café and there is a new playground.",
  "Overall, the park is now a better place for families to spend their free time.",
  "Overall, the park has lost all of its trees and has fewer facilities."),
 ("Campus, now → 2035: car park → garden; new sports centre; new student centre; library: no change.",
  "Overall, the campus will become greener and gain new facilities, while the library will remain unchanged.",
  "Overall, the car park will become a garden, and a sports centre and a student centre will be built.",
  "Overall, the university should spend more money on its library.",
  "Overall, the campus will lose its garden and most of its facilities."),
 ("Coastal town, 1985 → 2015: fishing port → marina; fish market → restaurants; farmland → hotel; beach: no change.",
  "Overall, the town changed from a fishing town into a tourist resort, while the beach stayed the same.",
  "Overall, the port became a marina, the fish market became restaurants and the farmland became a hotel.",
  "Overall, tourism made the people in the town richer and happier.",
  "Overall, the town became an important fishing centre between 1985 and 2015."),
 ("Industrial area, now → plan: factories → houses; new school; new medical centre; river: no change.",
  "Overall, the industrial area will be turned into a residential area, although the river will not change.",
  "Overall, the factories will become houses, and a school and a medical centre will be built.",
  "Overall, the factories must be removed because they pollute the river.",
  "Overall, the residential area will be turned into an industrial area."),
 ("City centre, 2000 → today: main road → pedestrian street; car park → square with trees; market and town hall: no change.",
  "Overall, the city centre has become more suitable for pedestrians, while the market and the town hall have remained the same.",
  "Overall, the main road is now a pedestrian street, and the car park is now a square with trees.",
  "Overall, the city centre is cleaner because fewer people drive nowadays.",
  "Overall, the city centre now has more space for cars than it did in 2000."),
 ("Island, before → after tourism: new hotel, new pier, new airport; beach and forest: no change.",
  "Overall, the island was developed for tourism, but its beach and forest were kept.",
  "Overall, a hotel, a pier and an airport were built on the island.",
  "Overall, tourists prefer islands that have an airport and a good hotel.",
  "Overall, the natural areas of the island were destroyed to build an airport."),
 ("School, 1990 → 2010: classrooms: 10 → 20; playground: much smaller; new computer room; gate: no change.",
  "Overall, the school buildings expanded, but the playground became smaller.",
  "Overall, the number of classrooms rose from 10 to 20, and a computer room was added.",
  "Overall, the school needed more classrooms because the population was growing.",
  "Overall, the school became smaller, while the playground was extended."),
 ("Hospital site, 2005 → today: one building → three buildings; garden → car park; new road; lake: no change.",
  "Overall, the hospital has been greatly expanded, while the lake has stayed the same.",
  "Overall, there are now three buildings, a car park and a new road.",
  "Overall, the hospital can now treat more patients than before.",
  "Overall, the hospital site has changed very little since 2005."),
 ("Library, 2010 → 2020: bookshelves: fewer; new computer area; new café; entrance: no change.",
  "Overall, the library became more modern, although it had less space for books.",
  "Overall, some bookshelves were removed, and a computer area and a café were added.",
  "Overall, students no longer enjoyed reading printed books.",
  "Overall, the library gained more space for books and lost its modern facilities."),
 ("Village, 1980 → 2020: new railway station; new bus station; wider main road; school and houses: no change.",
  "Overall, transport in the village improved, while the school and the houses remained unchanged.",
  "Overall, a railway station and a bus station were built, and the main road was widened.",
  "Overall, better transport helped people in the village to find work.",
  "Overall, the houses were replaced by new transport facilities."),
 ("Town, 1960 → 2000: park → offices; cinema → offices; old houses → tall buildings; bridge: no change.",
  "Overall, the town turned into a modern business area, and only the bridge remained the same.",
  "Overall, the park and the cinema became offices, and the old houses became tall buildings.",
  "Overall, the town lost its beauty because the park was removed.",
  "Overall, the town became greener and more people went to the cinema."),
]
EX = [
 ("Exercise 1", "Xem bản đồ Greenford và chọn đáp án đúng.", [(s, [c, w1, w2, w3], why) for s, c, w1, w2, w3, why in E1]),
 ("Exercise 2", "Chọn từ đúng.", [(s, [c, w1, w2, w3], why) for s, c, w1, w2, w3, why in E2]),
 ("Exercise 3", "Chọn câu đúng.", [("", [c, w1, w2, w3], why) for c, w1, w2, w3, why in E3]),
 ("Exercise 4", "Đọc ghi chú về các thay đổi và chọn câu tổng quan (overview) tốt nhất.",
  [(d, [g, det, cau, wr], "Câu đúng nêu thay đổi chung và điều giữ nguyên. Các câu còn lại kể chi tiết từng thay đổi, nêu ý kiến hoặc nguyên nhân không có trong bản đồ, hoặc mô tả sai.") for d, g, det, cau, wr in E4]),
]
GAPS = ("Exercise 5", "Xem bản đồ và hoàn thành hai bài mô tả bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["around", "east", "extended", "into", "located", "overall", "remained", "replaced", "south", "was"],
  SIDE(M_LP) + "The plans illustrate how Linden Park has changed since 2000. [[Overall]], the park now has more facilities for visitors, while the lake and the flower garden have [[remained]] unchanged. "
  "In 2000, there [[was]] a lake in the north-west of the park and a playground in the north-east. A statue stood in the centre, and the tennis courts were [[located]] in the south-west. Visitors could enter the park only from Park Road, which runs along the [[south]] side of the park. "
  "Today, the statue has been [[replaced]] by a café, and the tennis courts have been converted [[into]] a car park. The playground has been [[extended]], and a footpath has been built [[around]] the lake. A second entrance has also been added on the [[east]] side of the park."),
 (["are", "built", "corner", "down", "enlarged", "lies", "place", "to", "way", "whereas"],
  SIDE(M_CP) + "The maps compare the present layout of Eastgate campus with a plan for 2035. Overall, the campus will gain several new facilities, [[whereas]] the lecture hall will not change. "
  "At present, the library is in the north-west [[corner]] of the campus, and the lecture hall is in the north-east. A car park [[lies]] in the centre, while a sports field and a dormitory [[are]] in the south. "
  "According to the plan, the library will be [[enlarged]], and a sports centre will be [[built]] on the sports field. The dormitory will be knocked [[down]] to make [[way]] for a student centre. The car park will be relocated [[to]] the north of the campus, and a garden will take its [[place]]."),
])
Q6 = ["1990–2020: farmland → houses",
      "1990–2020: forest → hotel",
      "1990–2020: old cinema → supermarket",
      "1990–2020: school: larger",
      "1990–2020: post office: no change",
      "1990–2020: main road: wider",
      "1990–2020: new bridge (river)",
      "2000–today: tennis courts → car park",
      "2000–today: statue → fountain",
      "2000–today: bus station: moved to the north of the town",
      "2000–today: new trees along the main road",
      "2000–today: warehouse → museum (the same building)",
      "Plan for 2035: factories → houses",
      "Plan for 2035: new sports centre (south-west)",
      "Plan for 2035: library: larger",
      "One map: hospital – just outside the town, north-east",
      "One map: railway – through the town, north to south",
      "One map: bank – library and hospital on its two sides",
      "One map: factory – trees all around it",
      "One map: school – park on the other side of the road"]

if __name__ == "__main__":
    EXS = shuffle(EX, 20261216)
    first = render_mc(*EXS[0])
    k = first.index("</h3>") + 5
    prac = first[:k] + M_GF + first[k:] + "".join(render_mc(*e) for e in EXS[1:]) + render_gap(*GAPS)
    total = sum(len(e[2]) for e in EXS)
    qs = [f'<div class="wq"><p class="s">{i+1}. {html.escape(q)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, q in enumerate(Q6)]
    items6 = "".join(f'<div class="wg">{m}<div>{"".join(qs[x:y])}</div></div>' for m, (x, y) in zip(M_Q, ((0, 7), (7, 12), (12, 15), (15, 20))))
    wr, wjs = writing("gg_t1m_", "Writing Task 1: Map", "Exercise 6", "Viết câu mô tả bản đồ", "Exercise 7", "Viết bài Task 1 hoàn chỉnh", items6,
      '<p>Viết một câu hoàn chỉnh cho mỗi ghi chú dưới đây. Câu 1–7 dùng quá khứ đơn, câu 8–12 dùng hiện tại hoàn thành, câu 13–15 dùng <i>will be + V3</i>, câu 16–20 dùng hiện tại đơn để mô tả vị trí. Nhìn bản đồ bên cạnh mỗi nhóm câu.</p><div class="note"><p><b>Ví dụ:</b> 1990–2020: old market → car park → <i>The old market was converted into a car park between 1990 and 2020.</i></p></div>',
      '<p>Viết bài mô tả hai bản đồ dưới đây, ít nhất 150 từ, theo bố cục bốn đoạn: mở bài, tổng quan, hai đoạn chi tiết.</p>',
      '<div class="box" style="font-weight:400"><i>The maps below show the village of Sandy Bay in 1985 and 2015. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></div>' + M_SB)
    prac += wr
    lead = ("<b class='k'>Dạng bài bản đồ</b> (<i>map</i>) mô tả <b class='k'>vị trí</b> của các địa điểm và <b class='k'>sự thay đổi</b> của một nơi giữa hai thời điểm, "
            "dùng từ chỉ phương hướng, cụm từ chỉ vị trí và động từ ở thể bị động.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 1: Map", "Bản đồ", crumb, lead, S, prac, mc_js(total) + wjs))
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 report; model", NW, "words; A-D:",
          [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
