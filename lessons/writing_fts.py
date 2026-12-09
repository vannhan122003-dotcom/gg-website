# ---------------- FREE WRITING (sent to Mr. Nhân via Zalo) ----------------
PHONE = "0984 351 477"; ZALO = "https://zalo.me/0984351477"; LESSON = "Four Types of Sentences"
MAKE = [
 ("air pollution / harm", "two verbs"), ("doctors and nurses / work", "two subjects"), ("online learning / save", "two objects"), ("governments / support", "two objects"),
 ("public transport / reduce", "moreover"), ("social media / connect", "but"), ("tourism / create", "however"), ("fast food / contain", "so"),
 ("the new law / not reduce", "nor"), ("smartphones / help", "yet"), ("cities / need", "otherwise"), ("renewable energy / become", "as a result"),
 ("housing prices / rise", "because"), ("students / study", "although"), ("governments / ban", "if"), ("workers / live", "who"),
 ("research / show", "that"), ("schools / provide", "so that"), ("remote work / increase", "when … , but …"), ("electric cars / become", "although … ; therefore, …"),
]
mk = "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(p)} <span class="tag">({html.escape(t)})</span></p><textarea class="wa" rows="2" data-k="ex6-{i+1}" data-q="{i+1}. {html.escape(p)} ({html.escape(t)})"></textarea></div>' for i, (p, t) in enumerate(MAKE))
WR = f'''<div class="send"><h3>Free writing: send to Mr. Nhân <span class="vi">· Bài viết tự do: gửi thầy Nhân chấm</span></h3>
<p>Your answers are saved on this device while you write. Enter your name and class here. When you finish Exercises 6 and 7, press the button at the end: your writing is copied, and Zalo opens a chat with Mr. Nhân ({PHONE}). Paste it (Ctrl+V or hold and Paste) and send.{vi("Bài làm được lưu tự động trên máy này. Nhập họ tên và lớp tại đây. Làm xong Bài 6 và Bài 7, bấm nút ở cuối bài: bài viết được sao chép và Zalo mở khung chat với thầy Nhân (" + PHONE + "). Dán bài (Ctrl+V hoặc nhấn giữ và chọn Dán) rồi gửi.")}</p>
<div class="sf"><input id="sn" placeholder="Họ và tên · Full name"><input id="sc" placeholder="Lớp · Class"></div>
</div><h3 class="exh">Exercise 6 <span class="vi">· Viết câu theo gợi ý</span></h3>
<p>Write a sentence for each prompt. Use the subject and verb given, and the structure or connector in brackets.{vi("Viết một câu cho mỗi gợi ý, dùng chủ ngữ và động từ cho sẵn cùng cấu trúc hoặc từ nối trong ngoặc.")}</p>
<div class="note"><p><b>Example:</b> tuition fees / rise <span class="tag">(therefore)</span> → Tuition fees rise every year<b>; therefore,</b> many students apply for scholarships.</p></div>
{mk}
<h3 class="exh">Exercise 7 <span class="vi">· Viết đoạn văn</span></h3>
<p>Write one paragraph of 120–150 words to answer the question below. Use all four types of sentences: simple, compound, complex and compound-complex.{vi("Viết một đoạn văn 120–150 từ trả lời câu hỏi dưới đây. Sử dụng cả bốn loại câu: câu đơn, câu ghép, câu phức và câu ghép phức.")}</p>
<div class="box">Many cities suffer from serious traffic congestion. What are the main causes of this problem, and what measures can governments take to solve it?</div>
<div class="wq"><textarea class="wa big" rows="9" data-k="ex7" data-q="Exercise 7 – Paragraph"></textarea><p class="wc" id="wc">0 words</p></div>
<div class="sendbtn"><button class="chk" id="zs">Copy &amp; send via Zalo · Sao chép và gửi qua Zalo</button><p class="gs" id="zm"></p></div>'''
prac += WR
JS += """<script>(function(){var K='gg_fts_',A=document.querySelectorAll('.wa'),wc=document.getElementById('wc');
function cnt(){var t=document.querySelector('[data-k=ex7]').value.trim();wc.textContent=(t?t.split(/\\s+/).length:0)+' words'}
A.forEach(function(a){a.value=localStorage.getItem(K+a.dataset.k)||'';a.addEventListener('input',function(){localStorage.setItem(K+a.dataset.k,a.value);cnt()})});cnt();
['sn','sc'].forEach(function(id){var e=document.getElementById(id);e.value=localStorage.getItem(K+id)||'';e.oninput=function(){localStorage.setItem(K+id,e.value)}});
function copy(t){if(navigator.clipboard&&window.isSecureContext)return navigator.clipboard.writeText(t);var x=document.createElement('textarea');x.value=t;document.body.appendChild(x);x.select();document.execCommand('copy');x.remove();return Promise.resolve()}
document.getElementById('zs').onclick=function(){var n=document.getElementById('sn').value.trim(),c=document.getElementById('sc').value.trim(),m=document.getElementById('zm');
if(!n){m.textContent='Please enter your full name. · Vui lòng nhập họ và tên.';return}
var t='GG Academy – %s\\nHọ tên: '+n+'\\nLớp: '+(c||'-')+'\\n\\nExercise 6\\n',done=0;
A.forEach(function(a){var v=a.value.trim();if(a.dataset.k==='ex7')t+='\\nExercise 7 – Paragraph ('+(v?v.split(/\\s+/).length:0)+' words)\\n'+(v||'(chưa làm)')+'\\n';else t+=a.dataset.q+'\\n→ '+(v||'(chưa làm)')+'\\n';if(v)done++});
if(!done){m.textContent='Your answers are empty. · Bạn chưa làm bài.';return}
copy(t).then(function(){m.textContent='✓ Copied. Zalo is opening – paste and send to Mr. Nhân. · Đã sao chép, hãy dán vào Zalo và gửi.';window.open('%s','_blank')},function(){m.textContent='Copy failed – please select your answers and copy them manually.'})};})();</script>""" % (LESSON, ZALO)
