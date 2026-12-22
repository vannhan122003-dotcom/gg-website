"""Screen pictures of the live pages for the vocabulary guide clip -> shots/<name>.png + .json"""
import json, subprocess

B = 'https://ggacademy.edu.vn/'
LESSON = B + 'vocabulary/food-and-the-environment/?v=clip'
FREEZE = ("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');var st=document.createElement('style');"
          "st.textContent='*{transition:none!important;animation:none!important} #ggLive{display:none!important}';document.head.appendChild(st);")
# inside the lesson frame: never make a sound while photographing
IN = ("var f=document.getElementById('ggfe'),w=f.contentWindow,d=f.contentDocument;w.HTMLMediaElement.prototype.play=function(){return Promise.resolve()};"
      "var st=d.createElement('style');st.textContent='*{transition:none!important;animation:none!important}';d.head.appendChild(st);"
      "var tab=n=>d.querySelectorAll('nav button')[n].click();var zz=()=>new Promise(r=>setTimeout(r,900));")
TOP = "await zz();window.scrollTo(0,f.getBoundingClientRect().top+scrollY-60);await zz();"


def inside(sel):
    return ("(()=>{var f=document.getElementById('ggfe'),e=f.contentDocument.querySelector(%s);if(!e)return null;var a=f.getBoundingClientRect(),b=e.getBoundingClientRect();"
            "return {getBoundingClientRect:()=>({left:a.left+b.left,top:a.top+b.top,width:b.width,height:b.height})}})()" % json.dumps(sel))


def link(text):
    return "[...document.querySelectorAll('a')].find(a=>a.offsetWidth&&a.textContent.replace(/\\s+/g,' ').toUpperCase().includes(%s))" % json.dumps(text)


def lesson(name, js, **rects):
    return dict(name=name, url=LESSON, wait=12, js=FREEZE + IN + js, wait2=2, rects={k: inside(v) for k, v in rects.items()})


C = [
    dict(name='home', url=B, wait=10, js=FREEZE, rects={'vocab': link('HỌC TỪ VỰNG THEO CHỦ ĐỀ')}),
    dict(name='hub', url=B + 'vocabulary/?v=clip', wait=10, js=FREEZE + "var c=document.getElementById('ggcnt');if(c)c.style.visibility='hidden';", rects={'first': "document.querySelector('.ggl a.tp')"}),
    lesson('reading', TOP, speaker='#readbtn', tabs='nav', t1='nav button:nth-of-type(1)', t4='nav button:nth-of-type(4)', tr='.lb.tr', pas='#pas'),
    lesson('aloud', TOP + "d.getElementById('readbtn').click();var s=d.querySelectorAll('#pas .al')[2];s.dispatchEvent(new w.MouseEvent('click',{bubbles:true,clientX:s.getClientRects()[0].left+3,clientY:s.getClientRects()[0].top+8}));await zz();",
           speaker='#readbtn', word='#pas .al:nth-of-type(3)'),
    lesson('translate', TOP + "d.querySelector('.lb.tr').click();await zz();", tr='.lb.tr', vi='.vi'),
    lesson('trbtn', TOP + "d.querySelector('.lb.tr').scrollIntoView({block:'center'});window.scrollTo(0,f.getBoundingClientRect().top+scrollY-60);await zz();", tr='.lb.tr'),
    lesson('words', TOP + "tab(1);await zz();", ot='.lb.ot', hear='.say2', row='.wr'),
    lesson('ontap', TOP + "tab(1);await zz();d.querySelector('.lb.ot').click();await zz();var i=d.querySelector('.li'),p=d.querySelector('.quiz .big').textContent;"
           "var k=Object.keys(w.eval('ITEMS')).find(k=>w.eval('ITEMS')[k].en===p);i.value=k.slice(0,4);i.oninput();", box='.quiz', ear='.quiz .ear', input='.li', check='.quiz .lb.yes'),
    *[lesson('type%d' % n, TOP + "w.Math.random=()=>0.42;tab(1);await zz();d.querySelector('.lb.ot').click();await zz();var i=d.querySelector('.li'),p=d.querySelector('.quiz .big').textContent;"
             "var k=Object.keys(w.eval('ITEMS')).find(k=>w.eval('ITEMS')[k].en===p);i.value=k.slice(0,%d);i.oninput();%s" % (min(n, 40), "w.setTimeout=()=>0;d.querySelector('.quiz .lb.yes').click();await zz();" if n == 99 else ''),
             input='.li', ear='.quiz .ear', box='.quiz') for n in (0, 3, 6, 9, 40, 99)],
    lesson('exercises', TOP + "tab(2);await zz();[...d.querySelectorAll('.page.on [data-q]')].forEach((q,n)=>{var a=q.dataset.answer.split('|')[0];if(n%6===4)return;"
           "if(q.matches('input,select'))q.value=a;else{var x=q.querySelector('input[value=\"'+a+'\"]');if(x)x.checked=true}});", check='#check'),
    lesson('checked', TOP + "tab(2);await zz();[...d.querySelectorAll('.page.on [data-q]')].forEach((q,n)=>{var a=q.dataset.answer.split('|')[0];"
           "if(q.matches('input,select'))q.value=n%6===4?'':a;else{var x=q.querySelector('input[value=\"'+a+'\"]');if(x&&n%6!==4)x.checked=true}});d.getElementById('check').click();await zz();window.scrollTo(0,f.getBoundingClientRect().top+scrollY-60);",
           score='#score'),
    lesson('writing', TOP + "tab(3);await zz();", area='textarea'),
    lesson('mark', TOP + "d.querySelector('a.done').click();await zz();", done='a.done'),
    dict(name='ticks', url=B + 'vocabulary/?v=clip2', wait=10, js=FREEZE + "localStorage.setItem('gg_done',JSON.stringify({'food-and-the-environment':1,'education':1,'technology':1,'health':1}));window.dispatchEvent(new Event('storage'));var c=document.getElementById('ggcnt');c.textContent='Bạn đã học 4 chủ đề';",
         wait2=2, rects={'count': "document.getElementById('ggcnt')", 'first': "document.querySelector('.ggl a.tp')"}),
]
for c in C:
    c.setdefault('wait2', 2)
json.dump(C, open('cfg.json', 'w'))
import sys
if sys.argv[1:]:
    json.dump([c for c in C if c['name'] in sys.argv[1:]], open('cfg.json', 'w'))
subprocess.run(['./shoot', 'cfg.json'], check=True)
