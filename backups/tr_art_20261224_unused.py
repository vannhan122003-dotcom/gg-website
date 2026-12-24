"""Own drawings for the Transitions section: one different scene per relationship."""
def t(x, y, s, size=13, fill="#16302a", w=700, a="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{s}</text>'
def box(x, y, w, h, fill, rx=8, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'
def arrow(x1, y1, x2, y2, c="#56708a", w=4):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p = lambda d, o: f"{x2 - d*math.cos(a) + o*math.sin(a):.1f},{y2 - d*math.sin(a) - o*math.cos(a):.1f}"
    return f'<path d="M{x1} {y1}L{p(8,0)}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2},{y2} {p(12,7)} {p(12,-7)}" fill="{c}"/>'
def fig(body, label, h=210):
    return f'<svg class="tfig" viewBox="0 0 320 {h}" role="img" aria-label="{label}" font-family="inherit">{box(0,0,320,h,"#f5f9fd",16)}{body}</svg>'

def joining():        # three tools: a full stop and new block / a link / a bracket before a noun
    b = ""
    for i, (word, kind, col) in enumerate((("however", "trạng từ: câu mới", "#3b6fd4"), ("but", "liên từ: nối 2 mệnh đề", "#2e9e5b"), ("despite", "giới từ: + danh từ", "#d9480f"))):
        y = 16 + i*64
        b += box(14, y+8, 74, 34, "#dbe7f7") + box(232, y+8, 74, 34, "#e3ecdd" if i < 2 else "#fbe3d3")
        b += t(51, y+30, "Ý 1", 13) + t(269, y+30, "Ý 2" if i < 2 else "danh từ", 13)
        if i == 0: b += f'<circle cx="99" cy="{y+36}" r="5" fill="{col}"/>'
        if i == 1: b += f'<path d="M88 {y+25}H232" stroke="{col}" stroke-width="5"/>'
        if i == 2: b += arrow(98, y+25, 230, y+25, col)
        b += box(112, y+11, 96, 28, col, 14) + t(160, y+30, word, 14, "#fff") + t(160, y+55, kind, 11, "#5b6b66", 500)
    return fig(b, "Ba cách nối ý")

def addition():       # a tower that grows block by block
    b = box(30, 182, 260, 8, "#8a6542", 3)
    b += box(70, 130, 180, 50, "#2e9e5b") + t(160, 160, "keeps people fit", 14, "#fff")
    b += box(84, 76, 152, 50, "#46b374") + t(160, 106, "costs very little", 14, "#fff")
    b += box(98, 22, 124, 46, "none", 8, 'stroke="#2e9e5b" stroke-width="2.5" stroke-dasharray="6 5"') + t(160, 50, "one more point", 12, "#2e9e5b")
    b += '<circle cx="42" cy="101" r="20" fill="#e0a100"/>' + t(42, 110, "+", 28, "#fff") + '<circle cx="278" cy="101" r="20" fill="#e0a100"/>' + t(278, 110, "+", 28, "#fff")
    return fig(b, "Bổ sung: xếp thêm ý cùng hướng")

def contrast():       # a balance scale tipping two ways
    b = '<path d="M160 52V178M112 182H208" stroke="#56708a" stroke-width="8" stroke-linecap="round"/>'
    b += '<path d="M55 78L265 40" stroke="#56708a" stroke-width="7" stroke-linecap="round"/><circle cx="160" cy="59" r="9" fill="#e0455a"/>'
    for x, y, col, a, c2 in ((55, 78, "#3b6fd4", "convenient", "tiện lợi"), (265, 40, "#e0455a", "more waste", "nhiều rác")):
        b += f'<path d="M{x} {y}L{x-36} {y+58}M{x} {y}L{x+36} {y+58}" stroke="#90a4b8" stroke-width="2"/>'
        b += f'<path d="M{x-46} {y+58}H{x+46}Q{x} {y+92} {x-46} {y+58}Z" fill="{col}"/>' + t(x, y+97, a, 13, col) + t(x, y+112, c2, 11, "#5b6b66", 500)
    b += box(112, 12, 96, 28, "#7a4bb0", 14) + t(160, 31, "However", 14, "#fff")
    return fig(b, "Tương phản: cán cân hai phía")

def cause():          # falling dominoes
    b = box(14, 170, 292, 6, "#8a6542", 3)
    for x, ang, col in ((52, 34, "#d9480f"), (128, 22, "#e8862c"), (204, 0, "#e0a100")):
        b += f'<g transform="rotate({ang} {x+28} 170)">' + box(x, 72, 28, 98, col, 5) + f'<circle cx="{x+14}" cy="98" r="5" fill="#fff"/><circle cx="{x+14}" cy="140" r="5" fill="#fff"/></g>'
    b += '<path d="M14 62Q34 44 54 66" fill="none" stroke="#e0455a" stroke-width="4" stroke-linecap="round"/>' + arrow(46, 56, 60, 76, "#e0455a")
    b += t(58, 30, "fuel prices rise", 12, "#d9480f") + t(58, 44, "nguyên nhân", 11, "#5b6b66", 500)
    b += t(256, 30, "bus fares rise", 12, "#a86f00") + t(256, 44, "kết quả", 11, "#5b6b66", 500)
    b += t(160, 198, "because → ● → as a result", 13)
    return fig(b, "Nguyên nhân và kết quả: quân domino")

def example():        # a magnifying glass picking one out of a group
    b = t(84, 30, "Many countries recycle", 12, "#0b7285")
    for i in range(12):
        x, y = 30 + (i % 4)*36, 62 + (i//4)*42
        b += f'<circle cx="{x}" cy="{y}" r="14" fill="{"#d63b4b" if i == 6 else "#9fc9d4"}"/>'
    b += '<path d="M118 108L212 72M118 108L214 150" stroke="#56708a" stroke-width="1.5" stroke-dasharray="4 4"/>'
    b += '<circle cx="244" cy="108" r="54" fill="#fff" stroke="#343a40" stroke-width="7"/><path d="M281 147L305 177" stroke="#8a6542" stroke-width="13" stroke-linecap="round"/>'
    b += '<circle cx="244" cy="98" r="24" fill="#fff" stroke="#c8d3de" stroke-width="2"/><circle cx="244" cy="98" r="11" fill="#d63b4b"/>' + t(244, 145, "Japan", 14)
    b += box(52, 180, 136, 24, "#0b7285", 12) + t(120, 197, "For example", 13, "#fff")
    return fig(b, "Ví dụ: kính lúp soi một trường hợp")

def sequence():       # stairs with a walker's flag at the top
    b = ""
    for i, (w, vi, col) in enumerate((("Firstly", "trước hết", "#4f83e0"), ("Next", "tiếp theo", "#3b6fd4"), ("After that", "sau đó", "#2b55ad"), ("Finally", "cuối cùng", "#1d3f86"))):
        x, y = 12 + i*76, 150 - i*30
        b += box(x, y, 72, 196-y, col, 6) + t(x+36, y+22, w, 12, "#fff") + t(x+36, y+38, vi, 10, "#dbe7f7", 500)
        b += f'<circle cx="{x+36}" cy="{y-16}" r="11" fill="#e0a100"/>' + t(x+36, y-11.5, str(i+1), 13, "#fff")
    b += '<path d="M296 34V6" stroke="#343a40" stroke-width="3"/><path d="M296 7L270 14L296 22Z" fill="#e0455a"/>'
    return fig(b, "Trình tự: các bậc thang")

def conclusion():     # ideas poured through a funnel into one answer
    b = ""
    for x, y, col, s in ((80, 30, "#3b6fd4", "reason 1"), (240, 30, "#2e9e5b", "reason 2")):
        b += f'<ellipse cx="{x}" cy="{y}" rx="52" ry="20" fill="{col}"/>' + t(x, y+5, s, 13, "#fff") + arrow(x, y+24, 160 + (x-160)*0.45, 82, col, 3)
    b += '<path d="M62 86H258L182 140V166H138V140Z" fill="#c3d4ea" stroke="#56708a" stroke-width="3" stroke-linejoin="round"/>' + t(160, 112, "In conclusion", 15)
    b += arrow(160, 168, 160, 180, "#7a4bb0") + box(62, 181, 196, 24, "#7a4bb0", 12) + t(160, 198, "one clear position", 13, "#fff")
    return fig(b, "Kết luận: gom các ý thành một")

def paragraphs():     # four pages joined by links
    b = ""
    for i, (name, vi, link, col) in enumerate((("Introduction", "mở bài", "", "#7a4bb0"), ("Body 1", "lý do chính", "The main reason", "#3b6fd4"), ("Body 2", "lý do khác", "Another reason", "#2e9e5b"), ("Conclusion", "kết bài", "In conclusion", "#d9480f"))):
        y = 8 + i*52
        b += box(150, y, 156, 40, "#fff", 8, f'stroke="{col}" stroke-width="2.5"') + box(150, y, 10, 40, col, 4)
        b += t(234, y+18, name, 13, col) + t(234, y+33, vi, 11, "#5b6b66", 500)
        if link:
            b += f'<path d="M150 {y-32}Q128 {y-12} 150 {y+12}" fill="none" stroke="{col}" stroke-width="3"/>' + arrow(138, y+2, 151, y+14, col, 3)
            b += box(10, y-24, 116, 26, col, 13) + t(68, y-6.5, link, 12, "#fff")
    return fig(b, "Nối bốn đoạn văn", 214)

def mistakes():       # a traffic sign: check the comma and the logic
    b = '<path d="M84 22L156 148H12Z" fill="#ffd43b" stroke="#e8590c" stroke-width="7" stroke-linejoin="round"/>' + t(84, 128, "!", 74, "#16302a")
    for i, (s, col) in enumerate((("Dấu câu đúng?", "#3b6fd4"), ("Đúng quan hệ ý?", "#2e9e5b"), ("Có lặp từ nối?", "#7a4bb0"))):
        y = 26 + i*48
        b += box(172, y, 136, 36, col, 10) + t(240, y+23, s, 13, "#fff")
    b += t(160, 190, "Kiểm tra ba điều trước khi nộp", 13)
    return fig(b, "Ba điều cần kiểm tra")
