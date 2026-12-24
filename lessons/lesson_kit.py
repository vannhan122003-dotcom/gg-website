"""Shared parts for VIETNAMESE-EXPLANATION lessons (from Hedging, 09/12/2026).
Explanations / instructions / answer notes: Vietnamese only. Examples, exercises, options: English.
Terms: English with Vietnamese beside them. Titles: English first, then Vietnamese."""
import html, os, random, re
D = os.path.dirname(os.path.abspath(__file__))
PHONE = "0984 351 477"; ZALO = "https://zalo.me/0984351477"

def t(en): return f"<i>{en}</i>"                       # an English term inside Vietnamese text
VI = {}   # English example sentence -> Vietnamese translation (shown under the example)
def _plain(s): return " ".join(re.sub(r"<[^>]+>", "", re.sub(r"<span class='vi'>.*?</span>", "", s)).split())
COLLECT = os.environ.get("TVCOLLECT")   # debugging aid: list the sentences that need a translation
def _tv(s):
    if COLLECT:
        open(COLLECT, "a").write(_plain(s) + "\n"); return ""
    if not VI: return ""
    k = _plain(s)
    if k not in VI: raise KeyError("no Vietnamese for: " + k)
    return f'<span class="tv">{VI[k]}</span>'
tv = _tv
def ex(*items): return '<ul class="ex">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def xo(*pairs):
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}{_tv(w)}<span class="o">✓</span> {r}{_tv(r)}</li>' for w, r in pairs) + "</ul>"
def box(s): return f'<div class="box">{s}</div>'
def note(s, items=None): return f'<div class="note"><p>{s}</p>{ex(*items) if items else ""}</div>'
def pic(src, alt, s): return f'<div class="ev sp"><img src="{src}" alt="{alt}"><p>{s}</p></div>'
def h3(en, vn): return f'<h3>{en} <span class="vi">· {vn}</span></h3>'
def table(head, rows): return "<table><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}{_tv(c) if VI and _plain(c) in VI else ''}</td>" for c in r) + "</tr>" for r in rows) + "</table>"

def shuffle(EX, seed):
    """Correct option is listed FIRST in the source; spread answers evenly over A-D."""
    rng = random.Random(seed); out_all = []
    for title, vn, items in EX:
        pos = ([0, 1, 2, 3] * ((len(items) + 3) // 4))[:len(items)]
        rng.shuffle(pos); out = []
        for (stem, opts, why), p in zip(items, pos):
            assert len(set(opts)) == 4, opts
            wrong = opts[1:]; rng.shuffle(wrong)
            out.append((stem, wrong[:p] + [opts[0]] + wrong[p:], p, why))
        out_all.append((title, vn, out))
    return out_all

def render_mc(title, vn, items, stem_bad=False):
    h = f'<h3 class="exh">{title} <span class="vi">· {vn}</span></h3>'
    for i, (stem, opts, ans, why) in enumerate(items):
        one = " one" if max(len(o) for o in opts) > 28 else ""
        bt = "".join(f'<button data-j="{j}">{"ABCD"[j]}. {html.escape(o)}</button>' for j, o in enumerate(opts))
        s = html.escape(stem).replace("______", "<span class=gap>______</span>")
        st = f"{i+1}." if not stem else f'{i+1}. <span class="bad">{s}</span>' if stem_bad else f"{i+1}. {s}"
        h += f'<div class="q" data-a="{ans}" data-w="{html.escape(why)}"><p class="s">{st}</p><div class="opts{one}">{bt}</div><div class="fb"></div></div>'
    return h

GAPRE = re.compile(r"\[\[(.+?)\]\]")
def render_gap(title, vn, passages, start=1):
    n = [start - 1]
    def rep(m):
        n[0] += 1
        return f'<span class="gn">({n[0]})</span><input class="gi" data-a="{html.escape(m.group(1).lower())}" aria-label="gap {n[0]}" autocomplete="off" spellcheck="false">'
    h = f'<h3 class="exh">{title} <span class="vi">· {vn}</span></h3>'
    for words, text in passages:
        ans = GAPRE.findall(text)
        assert sorted(w.lower() for w in words) == sorted(a.lower() for a in ans), (words, ans)
        h += f'<div class="gset"><div class="wbox">{"".join(f"<span>{w}</span>" for w in words)}</div><div class="passage">{GAPRE.sub(rep, text)}</div><button class="chk">Kiểm tra đáp án</button><p class="gs"></p></div>'
    return h

def bad_items(prompts, ka="a-"):
    """Sentences to rewrite (each one has a problem)."""
    return "".join(f'<div class="wq"><p class="s">{i+1}. <span class="bad">{html.escape(s)}</span></p><textarea class="wa" rows="2" data-k="{ka}{i+1}" data-q="{i+1}. {html.escape(s)}"></textarea></div>' for i, s in enumerate(prompts))

def writing(key, lesson, ex_a, ex_a_vn, ex_b, ex_b_vn, fx, prompt_note, para_task, para_box, kb="b"):
    """Free writing sent to Mr. Nhân via Zalo. fx = the writing items (bad_items(...) or own); kb = paragraph key."""
    h = f'''<div class="send"><h3>Free Writing · Bài viết gửi thầy Nhân chấm</h3>
<p>Bài viết được lưu tự động trên máy này. Nhập họ tên và lớp tại đây. Làm xong bài, bấm <b>Xuất file Word</b> ở cuối bài, rồi gửi file cho thầy Nhân qua Zalo ({PHONE}).</p>
<div class="sf"><input id="sn" placeholder="Họ và tên · Full name"><input id="sc" placeholder="Lớp · Class"></div></div>
<h3 class="exh">{ex_a} <span class="vi">· {ex_a_vn}</span></h3>{prompt_note}{fx}
<h3 class="exh">{ex_b} <span class="vi">· {ex_b_vn}</span></h3>{para_task}{para_box}
<div class="wq"><textarea class="wa big" rows="9" data-k="{kb}" data-q="{ex_b}"></textarea><p class="wc" id="wc">0 words</p></div>
<div class="sendbtn"><button class="chk" id="word" type="button">Xuất file Word (.docx)</button><p class="gs" id="zm"></p></div>'''
    js = """<script>(function(){var K='%s',A=document.querySelectorAll('.wa'),wc=document.getElementById('wc');
function cnt(){var x=document.querySelector('[data-k=%s]').value.trim();wc.textContent=(x?x.split(/\\s+/).length:0)+' words'}
A.forEach(function(a){a.value=localStorage.getItem(K+a.dataset.k)||'';a.addEventListener('input',function(){localStorage.setItem(K+a.dataset.k,a.value);cnt()})});cnt();
['sn','sc'].forEach(function(id){var e=document.getElementById(id);e.value=localStorage.getItem('gg_fts_'+id)||'';e.oninput=function(){localStorage.setItem('gg_fts_'+id,e.value)}});
})();</script>""" % (key, kb)
    return h, js

def mc_js(total):
    # answers stay hidden until the whole exercise is done and the student presses the check button
    return """<script>(function(){var tot=%d,sc=document.getElementById('score'),done=0,right=0,groups=[],g=null;
document.querySelectorAll('h3.exh, .q').forEach(function(e){if(e.tagName==='H3'){g=[];groups.push(g)}else if(g)g.push(e)});
document.querySelectorAll('.q').forEach(function(q){var o=q.querySelector('.opts');
o.querySelectorAll('button').forEach(function(b){b.onclick=function(){if(q.dataset.checked)return;o.querySelectorAll('button').forEach(function(x){x.classList.toggle('sel',x===b)})}})});
groups.filter(function(g){return g.length}).forEach(function(g){var d=document.createElement('div');d.className='exck';d.innerHTML='<button type="button" class="chk">Kiểm tra đáp án</button><p class="gs"></p>';g[g.length-1].after(d);
var b=d.firstChild,m=d.lastChild;b.onclick=function(){var r=0;g.forEach(function(q){var a=+q.dataset.a,o=q.querySelector('.opts'),p=o.querySelector('button.sel'),j=p?+p.dataset.j:-1,fb=q.querySelector('.fb');q.dataset.checked=1;if(p)p.classList.remove('sel');else q.dataset.blank=1;
if(j===a){p.classList.add('ok');r++}else{if(p)p.classList.add('no');o.children[a].classList.add('ok')}
fb.innerHTML=(j===a?'✓ Đúng. ':(p?'✗ ':'Chưa làm. ')+'Đáp án: '+'ABCD'[a]+'. ')+q.dataset.w;fb.classList.add('show')});
done+=g.length;right+=r;b.remove();m.textContent=r+' / '+g.length+' câu đúng.';sc.textContent='Trắc nghiệm: '+right+' / '+done+' câu đúng (còn '+(tot-done)+' câu)';}});
document.querySelectorAll('.gset').forEach(function(s){s.querySelector('.chk').onclick=function(){var r=0,g=[].slice.call(s.querySelectorAll('.gi'));
s.classList.add('ckd');g.forEach(function(i){var v=i.value.trim().toLowerCase().replace(/\\s+/g,' ');var ok=v===i.dataset.a;i.classList.toggle('ok',ok);i.classList.toggle('no',!ok);i.readOnly=true;if(ok)r++;
if(!ok){var e=document.createElement('span');e.className='ga';e.textContent=i.dataset.a;i.after(e)}});
s.querySelector('.chk').remove();s.querySelector('.gs').textContent=r+' / '+g.length+' câu đúng'+(r<g.length?' — đáp án đúng hiện bên cạnh ô màu đỏ.':'.');};});})();</script>""" % total

# two tabs like the Vocabulary pages: the lesson, and the whole Practice part
TABS_JS = """<script>(function(){var P=document.getElementById('practice'),M=P.parentNode,L=[].filter.call(M.querySelectorAll('section.card'),function(c){return c!==P&&!c.classList.contains('head')}),bar=document.createElement('div'),btn=[];
bar.className='lt';M.insertBefore(bar,L[0]);
function show(i,jump){L.forEach(function(c){c.style.display=i?'none':''});P.style.display=i?'':'none';btn.forEach(function(b,k){b.classList.toggle('on',k===i)});if(jump&&bar.getBoundingClientRect().top<=70)scrollTo(0,scrollY+L[0].parentNode.getBoundingClientRect().top)}
[['Lesson','Bài học','#1d4ed8'],['Practice','Luyện tập','#0f766e']].forEach(function(x,i){var b=document.createElement('button');b.type='button';b.style.setProperty('--c',x[2]);b.innerHTML='<b>'+(i+1)+'</b>'+x[0]+' <span>· '+x[1]+'</span>';b.onclick=function(){show(i,true)};bar.appendChild(b);btn.push(b)});
show(0)})();</script>"""

# one button for the whole Practice part: all answers in a Word file
EXPORT_JS = "<script>" + '(function(){var P=document.getElementById(\'practice\'),b=document.getElementById(\'word\');if(!b)return;\nvar name=document.getElementById(\'sn\'),cls=document.getElementById(\'sc\'),msg=document.getElementById(\'zm\');\nfunction T(e){return e?e.textContent.replace(/\\s+/g,\' \').trim():\'\'}\n  function x(s) { return String(s).replace(/[^\\t\\n\\x20-\\uD7FF\\uD800-\\uDFFF\\uE000-\\uFFFD]/g, \'\').replace(/&/g, \'&amp;\').replace(/</g, \'&lt;\').replace(/>/g, \'&gt;\'); }\n  function run(text, bold) {\n    return \'<w:r>\' + (bold ? \'<w:rPr><w:b/></w:rPr>\' : \'\') + String(text).split(\'\\n\').map(function (l) { return \'<w:t xml:space="preserve">\' + x(l) + \'</w:t>\'; }).join(\'<w:br/>\') + \'</w:r>\';\n  }\n  function para(runs, style) { return \'<w:p>\' + (style ? \'<w:pPr><w:pStyle w:val="\' + style + \'"/></w:pPr>\' : \'\') + runs + \'</w:p>\'; }\n\n  /* a .docx is a zip of XML files; stored without compression */\n  var CRC = []; for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; CRC[n] = c >>> 0; }\n  function zip(files) {\n    var enc = new TextEncoder(), parts = [], dir = [], at = 0;\n    function le(a) { var o = []; a.forEach(function (p) { for (var i = 0; i < p[1]; i++) o.push((p[0] >>> (8 * i)) & 255); }); return new Uint8Array(o); }\n    files.forEach(function (f) {\n      var nm = enc.encode(f[0]), d = enc.encode(f[1]), c = 0xFFFFFFFF;\n      for (var i = 0; i < d.length; i++) c = CRC[(c ^ d[i]) & 255] ^ (c >>> 8);\n      c = (c ^ 0xFFFFFFFF) >>> 0;\n      var common = [[20, 2], [0x800, 2], [0, 2], [0, 2], [0x21, 2], [c, 4], [d.length, 4], [d.length, 4], [nm.length, 2], [0, 2]];\n      parts.push(le([[0x04034b50, 4]].concat(common)), nm, d);\n      dir.push(le([[0x02014b50, 4], [20, 2]].concat(common, [[0, 2], [0, 2], [0, 2], [0, 4], [at, 4]])), nm);\n      at += 30 + nm.length + d.length;\n    });\n    var size = dir.reduce(function (s, p) { return s + p.length; }, 0);\n    return new Blob(parts.concat(dir, [le([[0x06054b50, 4], [0, 2], [0, 2], [files.length, 2], [files.length, 2], [size, 4], [at, 4], [0, 2]])]), { type: \'application/vnd.openxmlformats-officedocument.wordprocessingml.document\' });\n  }\n\n  function docx() {\n    var W = \'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"\', head = \'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\';\n    var title = document.querySelector(\'h1\'), lesson = title ? T(title.firstChild) : document.title;\n    var total = P.querySelectorAll(\'.q\').length, done = 0, right = 0, body = \'\';\n    P.querySelectorAll(\'h3.exh, .q, .passage, textarea.wa\').forEach(function (e) {\n      if (e.matches(\'h3\')) body += para(run(T(e), true), \'Item\');\n      else if (e.matches(\'.q\')) {\n        var wrong = e.querySelector(\'.opts button.no\'), good = e.querySelector(\'.opts button.ok\'), pick = e.dataset.blank ? null : wrong || good || e.querySelector(\'.opts button.sel\');\n        if (pick) done++; if (pick && good && !wrong) right++;\n        body += para(run(T(e.querySelector(\'.s\')))) + para(run(pick ? T(pick) + (wrong ? \'   ✗ (đáp án: \' + T(good) + \')\' : good ? \'   ✓\' : \'   (chưa kiểm tra)\') : \'(chưa làm)\'), \'Answer\');\n      } else if (e.matches(\'.passage\')) {\n        var runs = \'\';\n        (function walk(n) {\n          n.childNodes.forEach(function (c) {\n            if (c.nodeType === 3) { runs += run(c.textContent.replace(/\\s+/g, \' \')); return; }\n            if (c.matches(\'.ga, figure, svg\')) return;\n            if (c.matches(\'input.gi\')) { var v = c.value.trim(), ok = v.toLowerCase().replace(/\\s+/g, \' \') === c.dataset.a; runs += run(v ? \' \' + v + (c.closest(\'.ckd\') ? (ok ? \' ✓\' : \' ✗\') : \'\') : \' ______\', true); return; }\n            walk(c);\n          });\n        })(e);\n        body += para(runs);\n      } else {\n        if (e.dataset.q && !/^Exercise/.test(e.dataset.q)) body += para(run(e.dataset.q));\n        body += para(run(e.value.trim() || \'(chưa làm)\'), \'Answer\');\n      }\n    });\n    body = para(run(lesson), \'Title\') + para(run(\'Họ và tên: \', true) + run(name.value.trim())) + para(run(\'Lớp: \', true) + run(cls.value.trim())) +\n      para(run(\'Ngày: \', true) + run(new Date().toLocaleDateString(\'en-GB\'))) + para(run(\'Trắc nghiệm: \', true) + run(right + \' / \' + total + \' câu đúng (đã làm \' + done + \')\')) + body;\n    var style = function (id, ppr, rpr) { return \'<w:style w:type="paragraph" w:styleId="\' + id + \'"><w:name w:val="\' + id + \'"/><w:pPr>\' + ppr + \'</w:pPr><w:rPr>\' + rpr + \'</w:rPr></w:style>\'; };\n    var rel = function (list) { return head + \'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\' + list.map(function (r, i) { return \'<Relationship Id="rId\' + (i + 1) + \'" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/\' + r[0] + \'" Target="\' + r[1] + \'"/>\'; }).join(\'\') + \'</Relationships>\'; };\n    var type = function (p, t) { return \'<Override PartName="/word/\' + p + \'.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.\' + t + \'+xml"/>\'; };\n    return zip([\n      [\'[Content_Types].xml\', head + \'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>\' + type(\'document\', \'document.main\') + type(\'styles\', \'styles\') + type(\'numbering\', \'numbering\') + \'</Types>\'],\n      [\'_rels/.rels\', rel([[\'officeDocument\', \'word/document.xml\']])],\n      [\'word/_rels/document.xml.rels\', rel([[\'styles\', \'styles.xml\'], [\'numbering\', \'numbering.xml\']])],\n      [\'word/styles.xml\', head + \'<w:styles \' + W + \'><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="26"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="80"/></w:pPr></w:pPrDefault></w:docDefaults>\' +\n        style(\'Title\', \'<w:jc w:val="center"/>\', \'<w:b/><w:sz w:val="28"/>\') + style(\'Item\', \'<w:keepNext/>\', \'\') + style(\'Answer\', \'<w:spacing w:after="200"/><w:ind w:left="720"/>\', \'\') + \'</w:styles>\'],\n      [\'word/numbering.xml\', head + \'<w:numbering \' + W + \'><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>\'],\n      [\'word/document.xml\', head + \'<w:document \' + W + \'><w:body>\' + body + \'<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr></w:body></w:document>\']\n    ]);\n  }\n\nb.onclick=function(){\nif(!name.value.trim()){msg.textContent=\'Vui lòng nhập họ và tên (ở đầu phần Free Writing).\';name.scrollIntoView({block:\'center\'});name.focus();return}\nvar a=document.createElement(\'a\'),t=document.querySelector(\'h1\');a.href=URL.createObjectURL(docx());\na.download=[t?T(t.firstChild):document.title,name.value.trim(),cls.value.trim()].filter(Boolean).join(\' - \').replace(/[\\\\\\/:*?"<>|]/g,\' \')+\'.docx\';\ndocument.body.appendChild(a);a.click();a.remove();msg.textContent=\'✓ Đã tải file Word. Hãy gửi file này cho thầy Nhân qua Zalo.\'};})();' + "</script>"

# warn before an accidental close, reload or Back while there is work that has not been exported
LEAVE_JS = """<script>(function(){var P=document.getElementById('practice'),busy=false,trap=false;
function start(){busy=true;if(!trap){history.pushState({gg:1},'');trap=true}}
P.addEventListener('input',function(e){if(e.target.id!=='sn'&&e.target.id!=='sc')start()});
P.addEventListener('click',function(e){if(e.target.closest('.opts button'))start();if(e.target.id==='word'&&document.getElementById('sn').value.trim())busy=false});
window.addEventListener('beforeunload',function(e){if(busy){e.preventDefault();e.returnValue=''}});
window.addEventListener('popstate',function(){if(!trap)return;if(!busy){trap=false;history.back();return}
if(confirm('Bạn có muốn thoát bài không? Đáp án trắc nghiệm và điền từ sẽ mất nếu chưa xuất file Word.')){busy=false;trap=false;history.back()}else history.pushState({gg:1},'')});})();</script>"""

def page(title_en, title_vn, crumb_html, lead, sections, practice, js):
    css = open(os.path.join(D, "lesson.css")).read()
    def letter(body):
        n = iter("abcdefghij")
        return re.sub(r"<h3>", lambda m: f"<h3>{next(n)}. ", body)
    sections = [(L, en, vn, letter(body)) for L, en, vn, body in sections]
    secs = "".join(f'<section class="card"><h2><span class="n">{L}</span><span>{en} <span class="vn">· {vn}</span></span></h2>{body}</section>' for L, en, vn, body in sections)
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title_en} · {title_vn} – PREVIEW</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="elce.css"><style>{css}</style></head><body>
<div class="pv">BẢN XEM TRƯỚC – CHƯA ĐĂNG · PRIVATE PREVIEW, NOT PUBLISHED</div>
<main class="ls">
{crumb_html}
<section class="card head"><figure class="au"><img src="nhan_avatar.jpg" alt="Mr. Phạm Văn Nhân"><figcaption>Mr. Phạm Văn Nhân<a href="{ZALO}" target="_blank" rel="noopener">{PHONE}</a></figcaption></figure><h1>{title_en}<span class="vn">{title_vn}</span></h1>
<p class="lead">{lead}</p></section>
{secs}
<section class="card" id="practice"><h2><span class="n p">✓</span><span>Practice <span class="vn">· Luyện tập</span></span></h2>{practice}<p class="score" id="score"></p></section>
</main><div class="wp-elce" style="right:0;left:unset;transform:scale(.72);transform-origin:bottom right"><div id="elce-zalo" class="elce-contact"><div class="elce-phone"><div class="elce-phone-circle-fill"></div><div class="elce-phone-img-circle"><a target="_blank" rel="noopener" href="{ZALO}"><img src="https://ggacademy.edu.vn/wp-content/plugins/yivic-easy-live-chat-express/assets/src/images/zalo.png" alt="Zalo thầy Nhân {PHONE}"></a></div></div><a class="zlab" target="_blank" rel="noopener" href="{ZALO}">Gởi thầy Nhân chấm</a></div></div>{js}{TABS_JS}{EXPORT_JS}{LEAVE_JS}</body></html>"""
