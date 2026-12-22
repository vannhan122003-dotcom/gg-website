#!/usr/bin/env python3
"""Website edition of «Food and the Environment»: content.py (lesson) + renderer.html (copy of Lesson Architect v2),
with Vietnamese instructions, the Zalo writing box and the fixes from the 19/12 proofread. Output: lesson.html"""
import os,re,base64,json,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__))
s=open(D+'/content.py',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("W='/private/tmp/claude-501/s/299447562246/scratchpad/web/'","W=%r"%(D+'/'))
rep("H('~/Downloads/GG_Lesson_Architect_v2.html')","W+'renderer.html'")
rep("H('~/Desktop/Food and the Environment - DRAFT.html')","W+'lesson.html'")
for a,b in [
 # explanations
 ("Paragraph A: high yields matter, but natural systems must also be protected.","Đoạn A: năng suất vẫn quan trọng, nhưng còn phải bảo vệ thiên nhiên."),
 ("Paragraph B: the pressure begins on the farm.","Đoạn B: tác hại bắt đầu ngay từ đồng ruộng."),("Paragraph C: emissions and declining biodiversity.","Đoạn C: khí thải và đa dạng sinh học suy giảm."),
 ("Paragraph D: transport, cooling and packaging.","Đoạn D: vận chuyển, giữ lạnh và bao bì."),("Paragraph E: loss and waste.","Đoạn E: thực phẩm bị thất thoát và lãng phí."),
 ("Paragraph F: farming methods, policy and awareness.","Đoạn F: phương pháp canh tác, chính sách và nhận thức."),
 ("Paragraph A: that goal remains important.","Đoạn A: «That goal remains important» – mục tiêu đó vẫn quan trọng."),("'TRUE','Paragraph B.'","'TRUE','Đoạn B: lượng phân bón cây không hấp thụ có thể trôi xuống hồ, suối.'"),
 ("'TRUE','Paragraph C.'","'TRUE','Đoạn C: thịt và sữa thường có dấu chân môi trường lớn hơn ngũ cốc, đậu, rau.'"),
 ("Paragraph D mentions single use but not the material.","Đoạn D nói bao bì dùng một lần, không nói làm bằng chất liệu gì."),
 ("'TRUE','Paragraph E.'","'TRUE','Đoạn E: phần lớn thất thoát xảy ra trước khi thực phẩm đến chợ.'"),
 ("Paragraph F: no single measure can solve them.","Đoạn F: không một biện pháp đơn lẻ nào giải quyết được."),
 ("['Paragraph B','Paragraph B','Paragraph B','Paragraph E','Paragraph F','Paragraph F']","['Đoạn B','Đoạn B','Đoạn B','Đoạn E','Đoạn F','Đoạn F']"),
 ("'a noun is needed after \"of\"'","'cần danh từ sau \"of\"'"),("'an adjective before the noun \"policies\"'","'cần tính từ đứng trước danh từ \"policies\"'"),
 ("'an adverb after the verb'","'cần trạng từ bổ nghĩa cho động từ'"),("'a noun after \"The\"'","'cần danh từ sau \"The\"'"),("'a base verb after \"must not\"'","'sau \"must not\" dùng động từ nguyên mẫu'"),
 ("'a verb is needed'),('Water","'câu cần một động từ'),('Water"),("'an adjective after \"becoming\"'","'cần tính từ sau \"becoming\"'"),
 ("'a verb is needed'),('Goods","'câu cần một động từ'),('Goods"),("'a past participle in the passive'","'câu bị động cần quá khứ phân từ'"),("'an adjective after \"highly\"'","'cần tính từ sau \"highly\"'"),
 ("'leads to = causes'","'leads to = gây ra'"),("'scarce = not enough'","'scarce = khan hiếm, không đủ'"),("'subsidy = government money'","'subsidy = tiền trợ cấp của chính phủ'"),
 ("'discard = throw away'","'discard = vứt bỏ'"),("'mitigate = make less serious'","'mitigate = làm giảm nhẹ'"),("'perishable = decays easily'","'perishable = dễ hư hỏng'"),
 # proofread: distractors that could be argued
 ("'sustainable;scarce;global'","'sustainable;durable;global'")]:
    rep(a,b)
rep("M=lambda w:'%s: %s (%s)'%((w,)+info[w])","M=lambda w:'%s = %s (%s)'%(w,info[w][1],info[w][0])")
rep("data={'lesson_title':","g[0]['instructions']=g[0]['instructions']\ndata={'lesson_title':")
exec(compile(s,'content','exec'),{'__name__':'content','__file__':D+'/content.py'})

h=open(D+'/lesson.html',encoding='utf8').read()
def hr(a,b,n=None):
    global h
    assert a in h,a; h=h.replace(a,b) if n is None else h.replace(a,b,n)
for a,b in [('>Highlight:<','>Tô màu:<'),('>Theme:<','>Giao diện:<'),('>Font:<','>Phông chữ:<'),('✏️ Draw','✏️ Vẽ'),('↶ Undo','↶ Hoàn tác'),('↷ Redo','↷ Làm lại'),('>Clear<','>Xoá nét<'),
 ('>Check answers<','>Chấm điểm<'),("'No questions on this tab'","'Mục này không có câu chấm điểm'"),("'✓':'✗ Answer: '","'✓ Đúng':'✗ Đáp án: '"),('>Show model answer<','>Xem câu mẫu<'),
 ('Write your answer here…','Viết câu của bạn…'),('<th>Word</th>','<th>Từ</th>'),('<th>Meaning</th>','<th>Nghĩa tiếng Anh</th>'),('<th>Vietnamese</th>','<th>Nghĩa tiếng Việt</th>'),('<th>Examples</th>','<th>Ví dụ</th>'),('<th>Collocation</th>','<th>Cụm từ</th>')]:
    hr(a,b)
# the embedded page is already titled by the website; keep the toolbar only
hr('</style>','html .pane{line-height:1.55!important;padding-top:14px!important}@media(max-width:800px){html body{height:auto!important;min-height:0!important}html .page{flex:none!important}html .pane{overflow:visible!important}.gut{display:none}}@media(min-width:801px){html body{height:100vh!important;min-height:0!important;overflow:hidden}html .page{flex:1 1 0!important;min-height:0}html .pane{overflow:auto!important;min-height:0}}.gut{flex:0 0 12px;cursor:col-resize;background:#e2e8f0;border-left:1px solid #cbd5e1;border-right:1px solid #cbd5e1;position:relative;touch-action:none}.gut::after{content:"";position:absolute;top:50%;left:3px;width:4px;height:44px;margin-top:-22px;border-radius:4px;background:#64748b}.gut:hover,.gut.drag{background:#cbd5e1}html body .split .gut~.pane{border-left:0}html .pane h3{float:left;font-size:16px!important;line-height:1.5;margin:8px 10px 8px 0!important}html .pane h3+p{font-size:14px!important;line-height:1.7!important;margin:8px 0!important;padding-top:1px;position:relative;top:4px;color:#475569}html .pane h3+p+*{clear:both}header h1,header .badge{display:none}.sp{display:none}body{min-height:0!important}.send{background:#fff;border:2px solid var(--t);border-radius:12px;padding:16px 18px;margin:18px 0}.send input{width:100%;margin:4px 0 10px}\n</style>',1)
note='<div class="send"><b>Gửi bài viết cho thầy Nhân chấm</b><p>Bài làm được lưu tự động trên máy này. Nhập họ tên và lớp, viết xong các câu bên dưới rồi bấm nút ở cuối bài: bài làm được sao chép và Zalo mở khung chat với thầy Nhân (0984 351 477). Dán bài (Ctrl+V, hoặc nhấn giữ và chọn Dán) rồi gửi.</p><input type="text" id="sname" placeholder="Họ và tên, lớp"></div>'
hr('<h3>Make sentences</h3>',note+'<h3>Make sentences</h3>',1)
k=h.index('<h3>Make sentences</h3>'); e=h.index('</div></div>\n<div class="page',k) if '</div></div>\n<div class="page' in h[k:] else h.index('<script>',k)
e=h.rindex('</div></div></div>',0,h.index('<script>')) 
h=h[:e]+'<div class="send"><button type="button" class="go" id="zs">Sao chép và gửi qua Zalo</button><p id="zm"></p></div>'+h[e:]
js='''(function(){var K='gg_food_env',T=$$('textarea'),N=document.getElementById('sname');
try{var v=JSON.parse(localStorage.getItem(K)||'[]');if(v.length){N.value=v[0]||'';T.forEach(function(t,i){t.value=v[i+1]||''})}}catch(e){}
document.addEventListener('input',function(){try{localStorage.setItem(K,JSON.stringify([N.value].concat(T.map(function(t){return t.value}))))}catch(e){}});
document.getElementById('zs').onclick=function(){var x='Food and the Environment - '+N.value+'\\n'+T.map(function(t,i){return (i+1)+'. '+t.value}).join('\\n'),m=document.getElementById('zm');
 var y=document.createElement('textarea');y.value=x;document.body.appendChild(y);y.select();var ok=document.execCommand('copy');y.remove();
 m.textContent=ok?'✓ Đã sao chép. Zalo đang mở – hãy dán bài và gửi cho thầy Nhân.':'Không sao chép được – hãy tự chọn và sao chép bài làm.';window.open('https://zalo.me/0984351477','_blank')}})();
'''
hr('show(0);\n</script>',js+'show(0);\n</script>')
# "Giao dien" = soft, eye-friendly paper colour for the WHOLE page (website menu and footer included)
PAPER=[('Trắng','#ffffff','#ffffff'),('Kem','#f5efdc','#fbf7ea'),('Xanh lá nhạt','#e3eedd','#eff6eb'),('Xanh dương nhạt','#e3ecf2','#eef4f8'),('Xám nhạt','#e6e5e0','#f0efeb')]
btns=''.join('<button class="th" data-i="%d" title="%s" style="background:%s;border-color:#94a3b8"></button>'%(i,n,b) for i,(n,b,c) in enumerate(PAPER))
h,n1=re.subn(r'(<span class="lbl">Giao diện:</span>)(<button class="th"[^>]*></button>)+',lambda m:m.group(1)+btns,h); assert n1==1
fn="""function theme(b){$$('.th').forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.style.outline=on?'3px solid #14532d':''});var P=%s,p=P[+b.dataset.i]||P[0],bg=p[1],cd=p[2];
var css='html body,html body header,html body nav,html body .pane,html body .split .pane+.pane{background:'+bg+'!important}html body .ex-card,html body .quick-check,html body .send,html body nav button:not(.on),html body .tool,html body select,html body textarea,html body input[type=text]{background-color:'+cd+'!important}';
function put(d,c){var e=d.getElementById('ggpaper');if(!e){e=d.createElement('style');e.id='ggpaper';d.head.appendChild(e)}e.textContent=c}put(document,css);
try{if(window.parent!==window)put(window.parent.document,'html,html body:has(.ggb-site),html body:has(.ggb-site) #page,html body:has(.ggb-site) .site-content,html body:has(.ggb-site) #content,html body:has(.ggb-site) .ast-container,html body:has(.ggb-site) .site-primary-footer-wrap,html body:has(.ggb-site) #colophon,html body:has(.ggb-site) .ggs,html body:has(.ggb-site) .ggfe iframe{background:'+bg+'!important}')}catch(e){}
try{localStorage.setItem('gg_paper',b.dataset.i)}catch(e){}}
"""%json.dumps(PAPER)
h,n2=re.subn(r"function theme\(b\)\{\$\$\('\.th'\).*?catch\(e\)\{\}\}\n",lambda m:fn,h); assert n2==1
a0="t=localStorage.getItem('gg_theme')"; a1="x.dataset.t===t"; assert a0 in h and a1 in h
h=h.replace(a0,"t=localStorage.getItem('gg_paper')").replace(a1,"x.dataset.i===t")
# draggable divider between the passage and the questions
GUT="""$$('.page.split').forEach(function(p){var a=p.querySelectorAll(':scope>.pane');if(a.length!==2)return;var g=document.createElement('div');g.className='gut';g.title='Kéo để đổi độ rộng';p.insertBefore(g,a[1]);
g.onpointerdown=function(e){e.preventDefault();g.setPointerCapture(e.pointerId);g.classList.add('drag')};
g.onpointermove=function(e){if(!g.classList.contains('drag'))return;var r=p.getBoundingClientRect(),x=Math.min(72,Math.max(28,(e.clientX-r.left)/r.width*100));a[0].style.flex='0 0 '+x+'%'};
g.onpointerup=g.onpointercancel=function(){g.classList.remove('drag');window.dispatchEvent(new Event('resize'))}});
"""
h=h.replace('show(0);\n</script>',GUT+'show(0);\n</script>')
h=h.replace("html body .split .pane+.pane{background:","html body .split .pane+.pane,html body .split .gut~.pane{background:")
h=h.replace('.split .pane+.pane{background:#f1f5f9','.split .pane+.pane,.split .gut~.pane{background:#f1f5f9')
# saved progress, score by Zalo, retry, flashcards, leave warning
h=h.replace('show(0);\n</script>','var AUDIO='+open(D+'/audio.json').read()+',VI='+open(D+'/translations.json',encoding='utf8').read()+';\n'+open(D+'/features.js',encoding='utf8').read()+'show(0);\n</script>')
open(D+'/lesson.html','w',encoding='utf8').write(h)
left=re.findall(r'(?:Choose|Complete the|Paragraph [A-F]:|is needed|Answer:)[^<"]{0,40}',re.sub(r'<script.*?</script>','',h,flags=re.S))
print('untranslated:',left[:8])
