#!/usr/bin/env python3
"""printable.py <topic> "<class folder in GG1>" : the STANDARD printable vocabulary handout + teacher key (approved 20/12/2026)."""
import json,re,random,os,copy,sys,time
sys.path.insert(0,os.path.expanduser('~/bin/LessonBuilder')); import nogap
from docx import Document
from docx.shared import Pt,Cm
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
if len(sys.argv)!=3: sys.exit(__doc__)
TD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'topics',sys.argv[1])
t=json.load(open(TD+'/topic.json',encoding='utf8'))
items={x['w']:x for x in t['words']+t['collocations']}; keys=list(items); rnd=random.Random(5)
clean=lambda s: re.sub(r'<[^>]+>|[*~]','',s)
HERE=os.path.dirname(os.path.abspath(__file__))
def el(xml): return parse_xml(re.sub(r'^(<w:\w+)',r'\1 '+nsdecls('w'),xml))
def new(label,topic):
    """Mr. Nhan's own frame (Pre N 14/12 file): header, footer, margins, I. headings"""
    d=Document(HERE+'/printable_base.docx'); body=d.element.body
    for c in list(body):
        if c.tag!=qn('w:sectPr'): body.remove(c)
    for rid,r in list(d.part.rels.items()):
        if r.reltype.endswith('/image'): d.part.drop_rel(rid)
    sec=d.sections[0]
    for h in (sec.header,sec.first_page_header):
        T=list(h._element.iter(qn('w:t')))
        i=next(i for i,x in enumerate(T) if (x.text or '').startswith('PRE IELTS'))
        j=next(j for j,x in enumerate(T) if (x.text or '').startswith('PRONUNCIATION'))
        k=next(k for k,x in enumerate(T) if (x.text or '').startswith('GG Languages'))
        T[i].text=label; T[j].text=topic
        for x in T[i+1:j]+T[j+1:k]: x.text=''
    nb=d.part.numbering_part.element
    ab=el('<w:abstractNum w:abstractNumId="90"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/><w:pPr><w:ind w:left="700" w:hanging="400"/></w:pPr><w:rPr><w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/><w:sz w:val="26"/></w:rPr></w:lvl></w:abstractNum>')
    nb.insert(0,ab)
    d.roman=nb.add_num(6); d.roman.add_lvlOverride(ilvl=0).add_startOverride(1); d.roman=d.roman.numId
    return d
def rich(p,s,bold=False,italic=False,size=13):
    for i,part in enumerate(re.split(r'\*\*',s)):
        r=p.add_run(part); r.bold=bold or i%2==1; r.italic=italic; r.font.size=Pt(size); r.font.name='Cambria'
        r._r.rPr.rFonts.set(qn('w:eastAsia'),'Cambria'); r._r.rPr.rFonts.set(qn('w:cs'),'Cambria')
    return p
def para(d,text='',after=4,before=0,line=1.15,**kw):
    p=d.add_paragraph(); f=p.paragraph_format; f.space_after=Pt(after); f.space_before=Pt(before); f.line_spacing=line
    if text: rich(p,text,**kw)
    return p
def number(p,num):
    n=p._p.get_or_add_pPr().get_or_add_numPr(); n.get_or_add_ilvl().val=0; n.get_or_add_numId().val=num
def head(d,x):
    p=para(d,x,5,12,bold=True,size=14); p.paragraph_format.keep_with_next=True; number(p,d.roman); return p
def numlist(d):
    """a fresh 1. 2. 3. list"""
    n=d.part.numbering_part.element.add_num(90); n.add_lvlOverride(ilvl=0).add_startOverride(1)
    def add(text,dots=False):
        p=para(d,text); number(p,n.numId)
        if dots:
            for x in (8,13,18.4): p.paragraph_format.tab_stops.add_tab_stop(Cm(x),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
            rich(p,' \t\t\t'); p.paragraph_format.line_spacing=1.4
        return p
    return add
def table(d,rows,widths):
    body=d.element.body; W=[int(w*567) for w in widths]
    edges=''.join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="000000"/>'%e for e in ('top','left','bottom','right','insideH','insideV'))
    tb=el('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:tblInd w:w="360" w:type="dxa"/><w:tblBorders>%s</w:tblBorders><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>%s</w:tblGrid></w:tbl>'%(sum(W),edges,''.join('<w:gridCol w:w="%d"/>'%w for w in W)))
    body.insert(len(body)-1,tb)
    for i,row in enumerate(rows):
        tr=el('<w:tr/>'); tb.append(tr)
        for j,v in enumerate(row):
            fill='<w:shd w:val="clear" w:color="auto" w:fill="E7E6E6"/>' if i==0 and len(rows)>1 else ''
            tc=el('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/>%s<w:tcMar><w:top w:w="60" w:type="dxa"/><w:left w:w="120" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tcMar><w:vAlign w:val="center"/></w:tcPr></w:tc>'%(W[j],fill)); tr.append(tc)
            p=para(d,v,0,line=1.0,bold=(i==0 and len(rows)>1)); tc.append(p._p)
gap=' ……………………'
label=re.sub(r'^\d{4} \d\d ','',sys.argv[2]).upper()
d,key=[new(label,'VOCABULARY: '+t['title_en'].upper()) for _ in range(2)]
H=lambda x: head(d,x)
H('Vocabulary')
table(d,[['Word','Meaning','Vietnamese']]+[['**%s**%s'%(k,' (%s)'%items[k]['pos'] if 'pos' in items[k] else ''),items[k]['en'],items[k]['vi']] for k in keys],[4.6,7.4,5.6])
H('Reading'); x=para(d,t['passage_title'].upper(),4,bold=True); x.paragraph_format.keep_with_next=True; x.alignment=WD_ALIGN_PARAGRAPH.CENTER
p=para(d); shape=p.add_run().add_picture(TD+'/'+t['photo'],width=4015105,height=1756410)
rich(p,' '.join(clean(e) for e,v in t['passage'])); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.line_spacing=1.2
# the picture sits on the right with the text wrapped round it, as Mr. Nhan placed it
inl=shape._inline
anc=el('<wp:anchor xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" distT="0" distB="0" distL="114300" distR="114300" simplePos="0" relativeHeight="251658240" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="column"><wp:posOffset>2716987</wp:posOffset></wp:positionH><wp:positionV relativeFrom="paragraph"><wp:posOffset>60397</wp:posOffset></wp:positionV><wp:extent cx="4015105" cy="1756410"/><wp:wrapSquare wrapText="bothSides"/></wp:anchor>')
for c in list(inl):
    if c.tag.split('}')[1] in ('docPr','cNvGraphicFramePr','graphic'): anc.append(c)
inl.getparent().replace(inl,anc)
para(d,'Write TRUE, FALSE or NOT GIVEN.',italic=True)
a=numlist(d); ak=[]
for s,ans,why in t['true_false']: a(clean(s)+gap); ak.append('**%s** – %s'%(ans,clean(why)))
para(d,'Complete the summary. Use ONE word from the passage for each answer.',before=6,italic=True)
gaps=re.findall(r'\[(.+?)\|(.+?)\]',t['summary']); c=iter(range(6,11))
para(d,clean(re.sub(r'\[.+?\|.+?\]',lambda m:'(%d)%s'%(next(c),gap),t['summary']))).paragraph_format.line_spacing=1.4
H('Listen and write')
words=rnd.sample(keys,10); q=[(k,'Word',k) for k in words]+[(k,'Sentence',t['dictation'][k]) for k in words]; rnd.shuffle(q)
a=numlist(d)
for k,kind,text in q: a(kind+':',dots=True)
H('Choose the best answer')
a=numlist(d); mk=[]
for k,others in t['multiple_choice']:
    o=others+[k]; rnd.shuffle(o)
    a(clean(items[k]['cloze']).replace('____','________'))
    p=para(d,'\t'.join('%s. %s'%('ABCD'[i],x) for i,x in enumerate(o))); p.paragraph_format.left_indent=Cm(.7)
    if max(map(len,o))<=17:
        for x in (4.9,9.2,13.5): p.paragraph_format.tab_stops.add_tab_stop(Cm(x))
    else:
        p.paragraph_format.tab_stops.add_tab_stop(Cm(9.2)); [r._r.getparent().remove(r._r) for r in p.runs]
        rich(p,'A. %s\tB. %s\nC. %s\tD. %s'%tuple(o))
    mk.append('%s. %s'%('ABCD'[o.index(k)],k))
H('Complete the passage. Use each word once.')
bank=re.findall(r'{(.+?)}',t['fill']); table(d,[[' · '.join(sorted(bank))]],[18])
c=iter(range(1,20)); fk=[]
p=para(d,clean(re.sub(r'{(.+?)}',lambda m:(fk.append(m[1]),'(%d)%s'%(next(c),gap))[1],t['fill']))); p.paragraph_format.line_spacing=1.5
H('Write one sentence with each pair of words')
wm=t['writing'][:8]; a=numlist(d)
for w,m in wm:   # words and the writing line on one line, as Mr. Nhan formats it
    x=a('**%s**: \t\t'%clean(w)); f=x.paragraph_format; f.line_spacing=1.5; f.space_after=Pt(4)
    f.tab_stops.add_tab_stop(Cm(18.25),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
para(key,'TEACHER KEY',bold=True,size=14)
def sec(h,rows):
    head(key,h); a=numlist(key)
    for r in rows: a(r)
sec('Listen and write (read aloud, twice each)',['%s: **%s**'%(kind,text) for k,kind,text in q])
sec('Reading',ak+['**%s**'%x for x,why in gaps])
sec('Choose the best answer',mk); sec('Complete the passage',fk); sec('Writing: model sentences',[clean(m) for w,m in wm])
base=os.path.expanduser('~/Documents/DATA FROM WINDOWS/GG1/%s/%s %s'%(sys.argv[2],time.strftime('%Y%m%d'),t['title_en'].upper()))
for doc,f in ((d,base+'.docx'),(key,base+' - KEY.docx')):
    if os.path.exists(f):
        bk=os.path.expanduser('~/.lesson_backups'); os.makedirs(bk,exist_ok=True); os.replace(f,bk+'/'+time.strftime('%H%M%S ')+os.path.basename(f))
    doc.save(f); nogap.clean(f); print(f)
