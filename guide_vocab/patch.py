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
rep('(v.k == "outro" ? 0.3 : v.k == "score" ? 0.6 : 0)', '(v.k == "outro" ? 0.3 : v.k == "ontap" ? 0.6 : 0)')
rep('col(0x0A3325,0.72)', 'col(0x0E2A50,0.74)')
rep('ctx.saveGState(); ctx.translateBy(x:890,y:265+145); ctx.scaleBy(x:1,y:-1); ctx.draw(logo,in:CGRect(x:0,y:0,width:140,height:145)); ctx.restoreGState()\n', '')
cut('    let L: [(String,CGFloat,NSFont.Weight,Int,CGFloat)]', '    for l in L { text', '''    let L: [(String,CGFloat,NSFont.Weight,Int,CGFloat)] = v.k == "intro" ?
      [("Topic Vocabulary",92,.bold,0x1D4F91,300),("Từ vựng theo chủ đề",52,.semibold,0x222222,450),("Hướng dẫn học",44,.medium,0x1D4F91,550),("ggacademy.edu.vn",40,.semibold,0x666666,660)] :
      [("ggacademy.edu.vn",92,.bold,0x1D4F91,330),("GG Academy",56,.semibold,0x222222,500),("Reading  ·  Learn words  ·  Exercises  ·  Writing",42,.medium,0x1D4F91,620)]
''')
rep('var click = false; var rings: [CGRect] = [] }', 'var click = false; var rings: [CGRect] = []; var pad = 0.0 }')
rep('vh/2),ih-vh/2)', 'vh/2),ih-vh/2+g.pad)')
rep('ctx.saveGState(); ctx.translateBy(x:ox,y:oy+ih*s)', 'NSColor.white.setFill(); CGRect(x:0,y:0,width:FW,height:FH).fill(); ctx.saveGState(); ctx.translateBy(x:ox,y:oy+ih*s)')
# tighter pacing: shorter logo screens and gaps between lines
rep('let HEAD = 1.6, TAIL = 1.8', 'let HEAD = 1.0, TAIL = 1.2')
rep('let PAD = 0.12, GAP = 0.18', 'let PAD = 0.08, GAP = 0.14')
rep('(v.k == "outro" ? 0.3 : v.k == "ontap" ? 0.6 : 0)', '(v.k == "outro" ? 0.1 : v.k == "ontap" ? 0.2 : 0)')
# formal look: one quiet subtitle bar, thin blue highlights, no word-by-word captions
# the earlier captions are back (word by word, highlighted); highlight in the site's blue
rep('col(0x12A150).setFill()', 'col(0x2F7DE1).setFill()')
rep('b.lineWidth = 6; col(0xFFC400,ra)', 'b.lineWidth = 4; col(0x2F7DE1,ra)')
rep('col(0xFF6A00,(1-c)*0.75)', 'col(0x2F7DE1,(1-c)*0.6)')
rep('low = vr*0.16/mr', 'low = vr*0.11/mr')
# smaller captions, sitting lower
rep('NSFont.systemFont(ofSize:76,weight:.black)', 'NSFont.systemFont(ofSize:50,weight:.heavy)')
rep('?? f.fontDescriptor,size:76)', '?? f.fontDescriptor,size:50)')
rep('gap = 24.0', 'gap = 16.0')
rep('y0 = 900.0', 'y0 = 975.0')
rep('y:y0+46); ctx.scaleBy', 'y:y0+31); ctx.scaleBy')
rep('ctx.translateBy(x:-960,y:-(y0+46))', 'ctx.translateBy(x:-960,y:-(y0+31))')
rep('CGRect(x:x-15,y:y0-3,width:ws[q]+30,height:98),xRadius:22,yRadius:22)', 'CGRect(x:x-9,y:y0-2,width:ws[q]+18,height:65),xRadius:14,yRadius:14)')
rep('.strokeWidth:on ? 0 : 22', '.strokeWidth:on ? 0 : 20')
open('main.swift', 'w', encoding='utf8').write(s)
