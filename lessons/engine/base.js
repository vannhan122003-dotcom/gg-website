
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))},t=0,color='yellow',pen=false,size=15;
setInterval(function(){t++;document.getElementById('clock').textContent=Math.floor(t/60)+':'+('0'+t%60).slice(-2)},1000);
function show(i){$$('nav button').forEach(function(b,k){b.classList.toggle('on',k===i)});$$('.page').forEach(function(p,k){p.classList.toggle('on',k===i)});document.getElementById('score').textContent='';fit()}
$$('nav button').forEach(function(b,i){b.onclick=function(){show(i)}});
function say(w){speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(w);u.lang='en-GB';u.rate=.85;speechSynthesis.speak(u)}
$$('.say').forEach(function(b){b.onclick=function(){say(b.dataset.w)}});
function toggleModel(b){b.closest('.ex-content').querySelector('.ex-model').classList.toggle('show')}
function checkAnswer(b,ok){$$('.qc-opt',b.parentNode).forEach(function(x){x.classList.remove('ok','no')});b.classList.add(ok?'ok':'no')}
function setImgSize(){}
function updateWordCount(a){var n=(a.value.trim().match(/\S+/g)||[]).length,c=a.parentNode.querySelector('.word-count');c.textContent=n+' words (min '+c.dataset.min+')'}
function norm(s){return String(s).trim().toLowerCase().replace(/\.$/,'').replace(/\s+/g,' ').replace(/^(a|an|the) /,'')}
document.getElementById('check').onclick=function(){var page=document.querySelector('.page.on'),n=0,ok=0;
 $$('[data-q]',page).forEach(function(q){var f=q.matches('input,select')?q:null,v=f?f.value:((q.querySelector('input:checked')||{}).value||''),good=String(q.dataset.answer).split('|').some(function(a){return norm(a)===norm(v)});
  n++;if(good)ok++;q.classList.remove('ok','no');q.classList.add(good?'ok':'no');var old=q.nextElementSibling;if(old&&old.classList.contains('why'))old.remove();
  var w=document.createElement('span');w.className='why';w.textContent=(good?'✓ Đúng':'✗ Đáp án: '+q.dataset.show)+(q.dataset.why?' — '+q.dataset.why:'');q.after(w)});
 document.getElementById('score').textContent=n?ok+' / '+n:'Mục này không có đáp án'};
$$('.sw').forEach(function(s){s.onclick=function(){color=s.dataset.c;$$('.sw').forEach(function(x){x.classList.toggle('on',x===s)})}});
$$('.pane').forEach(function(p){p.addEventListener('mouseup',function(){var s=getSelection();if(pen||!s.rangeCount||s.isCollapsed)return;var m=document.createElement('span');m.className='hl-'+color;try{s.getRangeAt(0).surroundContents(m);s.removeAllRanges()}catch(e){}});
 p.addEventListener('click',function(e){var m=e.target;if(typeof m.className==='string'&&m.className.indexOf('hl-')===0){while(m.firstChild)m.parentNode.insertBefore(m.firstChild,m);m.remove()}});
 var c=document.createElement('canvas');p.appendChild(c);var on=false;
 c.done=[];c.undone=[];function at(e){var r=c.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]}
 c.onpointerdown=function(e){on=true;c.setPointerCapture(e.pointerId);c.done.push([at(e)]);c.undone=[];hist.push(c);redos=[];paint(c)};
 c.onpointermove=function(e){if(!on)return;c.done[c.done.length-1].push(at(e));paint(c)};c.onpointerup=c.onpointercancel=function(){on=false}});
var hist=[],redos=[];
function paint(c){var x=c.getContext('2d');x.clearRect(0,0,c.width,c.height);x.strokeStyle='#dc2626';x.lineWidth=3;x.lineCap=x.lineJoin='round';c.done.forEach(function(s){x.beginPath();x.moveTo(s[0][0],s[0][1]);(s.length>1?s.slice(1):s).forEach(function(a){x.lineTo(a[0],a[1])});x.stroke()})}
function step(back){var page=document.querySelector('.page.on'),from=back?hist:redos,to=back?redos:hist;
 for(var i=from.length-1;i>=0;i--){var e=from[i],list=e.length?e:[e];if(!page.contains(list[0].c||list[0]))continue;from.splice(i,1);to.push(e);
  list.forEach(function(o){var c=o.c||o;if(o.c){c.done=back?o.strokes.slice():[]}else if(back){c.undone.push(c.done.pop())}else{c.done.push(c.undone.pop())}paint(c)});return}}
document.getElementById('undo').onclick=function(){step(true)};document.getElementById('redo').onclick=function(){step(false)};
document.addEventListener('keydown',function(e){if(!(e.metaKey||e.ctrlKey)||/INPUT|TEXTAREA/.test(e.target.tagName))return;var k=e.key.toLowerCase();if(k==='z'){e.preventDefault();step(!e.shiftKey)}else if(k==='y'){e.preventDefault();step(false)}});
function fit(){$$('.page.on .pane').forEach(function(p){var c=p.querySelector(':scope>canvas'),w=p.clientWidth,h=Math.max(p.scrollHeight,p.clientHeight);if(c.width!==w||c.height<h){c.width=w;c.height=h;paint(c)}})}
document.getElementById('pen').onclick=function(){pen=!pen;document.body.classList.toggle('draw',pen);this.classList.toggle('on',pen);fit()};
document.getElementById('wipe').onclick=function(){var cs=$$('.page.on canvas').filter(function(c){return c.done.length});if(!cs.length)return;hist.push(cs.map(function(c){return{c:c,strokes:c.done.slice()}}));redos=[];cs.forEach(function(c){c.done=[];paint(c)})};
function zoom(d){size=Math.min(30,Math.max(14,size+d));document.body.style.setProperty('--fs',size+'px');fit()}
document.getElementById('plus').onclick=function(){zoom(2)};document.getElementById('minus').onclick=function(){zoom(-2)};
function theme(b){$$('.th').forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.style.outline=on?'3px solid #14532d':''});var P=[["Tr\u1eafng", "#ffffff", "#ffffff"], ["Kem", "#f5efdc", "#fbf7ea"], ["Xanh l\u00e1 nh\u1ea1t", "#e3eedd", "#eff6eb"], ["Xanh d\u01b0\u01a1ng nh\u1ea1t", "#e3ecf2", "#eef4f8"], ["X\u00e1m nh\u1ea1t", "#e6e5e0", "#f0efeb"]],p=P[+b.dataset.i]||P[0],bg=p[1],cd=p[2];
var css='html body,html body header,html body nav,html body .pane,html body .split .pane+.pane,html body .split .gut~.pane{background:'+bg+'!important}html body .ex-card,html body .quick-check,html body .send,html body nav button:not(.on),html body .tool,html body select,html body textarea,html body input[type=text]{background-color:'+cd+'!important}';
function put(d,c){var e=d.getElementById('ggpaper');if(!e){e=d.createElement('style');e.id='ggpaper';d.head.appendChild(e)}e.textContent=c}put(document,css);
try{if(window.parent!==window)put(window.parent.document,'html,html body:has(.ggb-site),html body:has(.ggb-site) #page,html body:has(.ggb-site) .site-content,html body:has(.ggb-site) #content,html body:has(.ggb-site) .ast-container,html body:has(.ggb-site) .site-primary-footer-wrap,html body:has(.ggb-site) #colophon,html body:has(.ggb-site) .ggs,html body:has(.ggb-site) .ggfe iframe{background:'+bg+'!important}')}catch(e){}
try{localStorage.setItem('gg_paper2',b.dataset.i)}catch(e){}}
$$('.th').forEach(function(b){b.onclick=function(){theme(b)}});
var fs=document.getElementById('font');fs.onchange=function(){document.body.style.setProperty('--font',fs.value);try{localStorage.setItem('gg_font',fs.value)}catch(e){}fit()};
(function(){var t,f;try{t=localStorage.getItem('gg_paper2');f=localStorage.getItem('gg_font')}catch(e){}theme($$('.th').filter(function(x){return x.dataset.i===t})[0]||$$('.th')[1]);if(f){fs.value=f;document.body.style.setProperty('--font',f)}})();
(function(){var K='gg_food_w2',T=$$('textarea');try{var v=JSON.parse(localStorage.getItem(K)||'[]');T.forEach(function(a,i){a.value=v[i]||''})}catch(e){}document.addEventListener('input',function(){try{localStorage.setItem(K,JSON.stringify(T.map(function(a){return a.value})))}catch(e){}})})();
$$('.page.split').forEach(function(p){var a=p.querySelectorAll(':scope>.pane');if(a.length!==2)return;var g=document.createElement('div');g.className='gut';g.title='Kéo để đổi độ rộng';p.insertBefore(g,a[1]);
g.onpointerdown=function(e){e.preventDefault();g.setPointerCapture(e.pointerId);g.classList.add('drag')};
g.onpointermove=function(e){if(!g.classList.contains('drag'))return;var r=p.getBoundingClientRect(),x=Math.min(72,Math.max(28,(e.clientX-r.left)/r.width*100));a[0].style.flex='0 0 '+x+'%'};
g.onpointerup=g.onpointercancel=function(){g.classList.remove('drag');window.dispatchEvent(new Event('resize'))}});
