"""Small exercise charts for the trend lesson. Spec: (type, title, unit, x labels, [(series name, values), ...])
types: line, area, bar (grouped when 2 series), hbar, table, donut (percentages)."""
import html, math
COL = ["#1a5bd8", "#e8711c"]
W, H = 340, 200
def num(v): return f"{v:,.2f}".rstrip("0").rstrip(".") if v != round(v) else f"{int(v):,}"
def T(x, y, s, size=11.5, a="middle", w=600, fill="#1d2b28"): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{a}" font-weight="{w}" fill="{fill}">{html.escape(str(s))}</text>'

def data_text(spec):
    kind, title, unit, xs, series = spec
    return f"{title} ({unit}). " + " ".join((f"{n}: " if n else "") + ", ".join(f"{x} {num(v)}" for x, v in zip(xs, vs)) + "." for n, vs in series)

def mini(spec):
    kind, title, unit, xs, series = spec
    two = len(series) > 1; n = len(xs); top = max(max(v) for _, v in series) * 1.18
    b = T(W/2, 14, title, 12.5, w=800) + T(W/2, 28, unit, 10.5, fill="#5b6b66")
    if two and kind != "table":
        for i, (name, _) in enumerate(series):
            x = 70 + 130*i; b += f'<rect x="{x}" y="34" width="10" height="10" fill="{COL[i]}"/>' + T(x+15, 43, name, 11, "start")
    y0, y1 = H - 22, 52 if two else 40
    Y = lambda v: y0 - (y0 - y1) * v / top
    every = 1 if n <= 7 else 2
    if kind in ("line", "area", "bar"):
        b += f'<line x1="22" y1="{y0}" x2="{W-12}" y2="{y0}" stroke="#8b9a96"/>'
        step = (W - 44) / n
        X = lambda i: 26 + step * (i + .5)
        for i, x in enumerate(xs):
            if i % every == 0: b += T(X(i), y0 + 15, x, 10.5)
        small = 9.5 if (two or n > 7) else 11
        if kind == "bar":
            bw = min(34, step * .78 / len(series))
            for s, (_, vs) in enumerate(series):
                for i, v in enumerate(vs):
                    bx = X(i) - bw*len(series)/2 + bw*s
                    b += f'<rect x="{bx:.1f}" y="{Y(v):.1f}" width="{bw-1:.1f}" height="{y0-Y(v):.1f}" fill="{COL[s]}"/>'
                    if not (two and n > 4 and str(xs[0]).isdigit()): b += T(bx + bw/2, Y(v) - 4, num(v), small)
                    elif i in (0, n-1) or v == max(vs): b += T(bx + bw/2, Y(v) - 4, num(v), 9)
        else:
            for s, (_, vs) in enumerate(series):
                pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vs))
                if kind == "area": b += f'<polygon points="{X(0):.1f},{y0} {pts} {X(n-1):.1f},{y0}" fill="{COL[s]}" opacity=".22"/>'
                b += f'<polyline points="{pts}" fill="none" stroke="{COL[s]}" stroke-width="2.6"/>'
                other = series[1-s][1] if two else None
                for i, v in enumerate(vs):
                    b += f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3.2" fill="{COL[s]}"/>'
                    if n <= 6 or i in (0, n-1) or v in (max(vs), min(vs)):
                        below = two and (v < other[i] or (v == other[i] and s))
                        b += T(X(i), Y(v) + (14 if below else -7), num(v), small, fill=COL[s] if two else "#1d2b28")
    elif kind == "hbar":
        rh = (H - 40) / n
        for i, (x, v) in enumerate(zip(xs, series[0][1])):
            y = 38 + rh*i; bh = min(24, rh*.7); lw = max(60, 8 + 6.4*max(len(str(t)) for t in xs)); wv = (270 - lw) * v / max(series[0][1])
            b += T(lw - 6, y + bh*.7, x, 11, "end") + f'<rect x="{lw}" y="{y:.1f}" width="{wv:.1f}" height="{bh:.1f}" fill="{COL[0]}"/>' + T(lw + 5 + wv, y + bh*.7, num(v), 11, "start")
    elif kind == "table":
        cols = 1 + len(series); cw = (W - 40) / cols; rh = min(24, (H - 40) / (n + 1))
        rows = [["Year" if str(xs[0]).isdigit() else ""] + [name or ("US$" if unit.startswith("US") else unit.split()[0].title()) for name, _ in series]] + [[x] + [num(vs[i]) for _, vs in series] for i, x in enumerate(xs)]
        for r, row in enumerate(rows):
            y = 38 + rh*r
            for c, cell in enumerate(row):
                b += f'<rect x="{20+cw*c:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{rh:.1f}" fill="{"#dce8fb" if not r else "#fff"}" stroke="#8b9a96"/>' + T(20 + cw*c + cw/2, y + rh*.68, cell, 11.5, w=800 if not r else 600)
    elif kind == "pie":
        cols = ["#1a5bd8", "#e8711c", "#2e9650", "#8c5abf", "#d4a10a", "#8a9ba8"]
        vals = series[0][1]; total = sum(vals); cx, cy, r = 92, 116, 74; a = -math.pi/2
        for i, (x, v) in enumerate(zip(xs, vals)):
            e = a + 2*math.pi*v/total
            b += f'<path d="M{cx},{cy} L{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f} A{r},{r} 0 {int(e-a > math.pi)} 1 {cx+r*math.cos(e):.1f},{cy+r*math.sin(e):.1f} Z" fill="{cols[i]}" stroke="#fff" stroke-width="1.5"/>'
            y = 116 - len(vals)*11 + 22*i
            b += f'<rect x="178" y="{y}" width="11" height="11" fill="{cols[i]}"/>' + T(194, y + 10, f"{x}: {num(v)}%", 11.5, "start")
            a = e
    elif kind == "donut":
        step = W / n
        for i, (x, v) in enumerate(zip(xs, series[0][1])):
            cx, cy, r = step*(i+.5), 112, min(46, step/2 - 12); c = 2*math.pi*r; sw = 22 if r > 40 else 13
            b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#dbe3ea" stroke-width="{sw}"/>'
                  f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{COL[0]}" stroke-width="{sw}" stroke-dasharray="{c*v/100:.1f} {c:.1f}" transform="rotate(-90 {cx} {cy})"/>'
                  + T(cx, cy + 5, f"{num(v)}%", 14 if r > 40 else 12, w=800) + T(cx, 190, x, 12))
    return (f'<figure class="mc"><svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(data_text(spec))}" style="font-family:inherit">{b}</svg></figure>')
