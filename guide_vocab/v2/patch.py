# builds subs.py and main.swift for this clip from the previous clip's files
old = open('../guide_clip/subs.py', encoding='utf8').read()
body = old[old.index("W={'Reading':2"):]
head = "import json,subprocess,wave,array,re,sys\nfrom lines import LINES\nV=sys.argv[1]\nC=dict(LINES)\n"
body = body.replace("W={'Reading':2,'IELTS':2,'TOEIC':2,'website':2,'60':2,'Video':2}", "W={'Reading':2,'IELTS':2,'website':2,'Exercises':3,'Writing':2}")
open('subs.py', 'w', encoding='utf8').write(head + body)

s = open('../guide_clip/b4/main.swift', encoding='utf8').read()


def cut(a, b, new):
    global s
    i, j = s.index(a), s.index(b)
    s = s[:i] + new + s[j:]


def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


cut('let steps: [String:Int]', 'var imgs: [String:CGImage]', open('scenes.swift', encoding='utf8').read())
rep('let logo = imgs["login"]!.cropping(to: CGRect(x:1370,y:410,width:140,height:145))!\n', '')
rep('(v.k == "outro" ? 0.3 : v.k == "score" ? 0.6 : 0)', '(v.k == "outro" ? 0.3 : v.k == "ontap2" ? 0.6 : 0)')
cut('  if v.k == "intro" || v.k == "outro" {', '  // TikTok-style captions', '''  if v.k == "hook1" || v.k == "hook2" || v.k == "outro" {
    let a = v.k == "hook2" ? 1-ease((f-0.93)/0.07) : v.k == "outro" ? ease(since/0.5) : 1
    ctx.saveGState(); ctx.setAlpha(a); ctx.beginTransparencyLayer(auxiliaryInfo:nil)
    col(0x0E2A50,0.86).setFill(); CGRect(x:0,y:0,width:FW,height:FH).fill()
    let card = CGRect(x:310,y:215,width:1300,height:560); NSColor.white.setFill(); NSBezierPath(roundedRect:card,xRadius:40,yRadius:40).fill()
    let L: [(String,CGFloat,NSFont.Weight,Int,CGFloat)] = v.k == "hook1" ?
      [("Hôm nay: học 20 từ",76,.bold,0x1D4F91,320),("Ngày mai: …?",104,.heavy,0xD9480F,500)] : v.k == "hook2" ?
      [("c o n _ _ _ _ _ _ _ _",96,.bold,0x1D4F91,330),("Nghĩa thì biết… chữ đâu rồi?",60,.semibold,0x222222,540)] :
      [("Mỗi ngày một chủ đề",88,.heavy,0x1D4F91,310),("Bắt đầu ngay hôm nay!",56,.semibold,0x222222,470),("ggacademy.edu.vn",72,.bold,0xD9480F,610)]
    for l in L { text(l.0,l.1,l.2,col(l.3)).draw(in:CGRect(x:card.minX+20,y:l.4,width:card.width-40,height:l.1*1.5)) }
    ctx.endTransparencyLayer(); ctx.restoreGState() }
''')
rep('col(0x12A150).setFill()', 'col(0x2F7DE1).setFill()')
rep('var click = false; var rings: [CGRect] = [] }', 'var click = false; var rings: [CGRect] = []; var pad = 0.0 }')
rep('vh/2),ih-vh/2)', 'vh/2),ih-vh/2+g.pad)')
rep('ctx.saveGState(); ctx.translateBy(x:ox,y:oy+ih*s)', 'NSColor.white.setFill(); CGRect(x:0,y:0,width:FW,height:FH).fill(); ctx.saveGState(); ctx.translateBy(x:ox,y:oy+ih*s)')
# tighter pacing: shorter logo screens and gaps between lines
rep('let HEAD = 1.6, TAIL = 1.8', 'let HEAD = 1.0, TAIL = 1.2')
rep('let PAD = 0.12, GAP = 0.18', 'let PAD = 0.05, GAP = 0.05')
rep('(v.k == "outro" ? 0.3 : v.k == "ontap2" ? 0.6 : 0)', '(v.k == "outro" ? 0.1 : v.k == "ontap2" ? 0.2 : 0)')
open('main.swift', 'w', encoding='utf8').write(s)
