import re,json,subprocess,os
E='https://script.google.com/macros/s/AKfycbypw38guyi5BVzsMVd0xc_QFUDY-pzXvGLwGS2bZN47-yMHdILNZaQfcswZa0_jD6xG3Q/exec'
for n,q in (('levels',''),('list','?level=pre')):
    t=subprocess.run(['curl','-sL','-m','60',E+q],capture_output=True,text=True).stdout
    a=t.index('\\x22userHtml\\x22:\\x22')+len('\\x22userHtml\\x22:'); 
    s=re.sub(r'\\x([0-9a-fA-F]{2})|\\u([0-9a-fA-F]{4})|\\(.)',lambda m: chr(int(m[1] or m[2],16)) if (m[1] or m[2]) else m[3], t[a:a+400000])
    h=json.JSONDecoder().raw_decode(s)[0]
    h=h.replace('<base target="_top">','')
    open(n+'.html','w').write(h); print(n,len(h),h.count('class="card"'))
js=open(os.path.expanduser('~/Documents/GG website/backups/reading_20261210_before_wrapper/ielts/Code.js')).read()
f=js[js.index('function bandNoteHtml'):]; f=f[:f.index('\n}')+2]
open('bn.js','w').write(f+"\nbandNoteHtml('ielts')")
w=subprocess.run(['osascript','-l','JavaScript','bn.js'],capture_output=True,text=True).stdout
t=open('../tests/Reading Test 05.html').read(); t=t.replace('</body>',w+'</body>')
open('test.html','w').write(t)
B='https://ggacademy.edu.vn/'; P=os.getcwd()+'/'
frz="document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');var st=document.createElement('style');st.textContent='*{transition:none!important} .mq__t{animation:none!important} #ggLive{display:none!important}';document.head.appendChild(st);"
show="var g=document.getElementById('ggGate');if(g)g.style.display='none';"
L="(t)=>[...document.querySelectorAll('a')].find(a=>a.offsetWidth&&a.textContent.replace(/\\s+/g,' ').toUpperCase().includes(t))"
A="var A=%s;var put=(i,v)=>{var els=document.querySelectorAll('[name=\"'+i+'\"]');if(!els.length)return;if(els[0].type==='radio'||els[0].type==='checkbox'){els.forEach(e=>{if(e.value===v)e.checked=true})}else{els[0].value=v}els.forEach(e=>e.dispatchEvent(new Event('change',{bubbles:true})))};"%json.dumps({})
ans="var put=(i,v)=>{var els=[...document.querySelectorAll('[name=\"'+i+'\"]')];if(!els.length)return;if(els[0].type==='radio'||els[0].type==='checkbox'){els.forEach(e=>{if(e.value===v)e.checked=true})}else els[0].value=v;els[0].dispatchEvent(new Event('input',{bubbles:true}));els[0].dispatchEvent(new Event('change',{bubbles:true}))};"
some="[['q1','TRUE'],['q2','FALSE'],['q3','TRUE'],['q4','NOT GIVEN'],['q5','NOT GIVEN'],['q6','FALSE'],['q7','TRUE'],['q8','cattle'],['q9','wind']].forEach(x=>put(x[0],x[1]));"
# a believable student: everything right except every 4th question
allq="Object.keys(ANSWERS).forEach((k,i)=>{ if(i%4!==2) put(k,ANSWERS[k][0]); });"
IS=B+'kien-thuc-quan-trong/ielts-structures/'
C=[
 dict(name='home',url=B,wait=9,js=frz,rects={'ielts':f"({L})('THỰC HÀNH IELTS READING')",'toeic':f"({L})('THỰC HÀNH TOEIC READING')",'kt':f"({L})('KIẾN THỨC QUAN TRỌNG')"}),
 dict(name='login',url=P+'levels.html',wait=5,js=frz+"if(window.ggShowForm)ggShowForm();",rects={'phone':"document.getElementById('ggPhone')",'pass':"document.getElementById('ggPass')",'btn':"document.getElementById('ggBtn')"}),
 dict(name='levels',url=P+'levels.html',wait=5,js=frz+show,rects={'pre':"document.querySelectorAll('.level')[0]",'fund':"document.querySelectorAll('.level')[1]",'core':"document.querySelectorAll('.level')[2]"}),
 dict(name='list',url=P+'list.html',wait=5,js=frz+show,rects={'c5':"document.querySelectorAll('#grid .card')[4]",'q':"document.getElementById('q')"}),
 dict(name='start',url=P+'test.html',wait=6,js=frz,rects={'free':"[...document.querySelectorAll('#startOverlay [onclick]')].pop()",'timed':"document.querySelector('#startOverlay [onclick]')"}),
 dict(name='run0',url=P+'test.html',wait=6,js=frz+"startTest('timed');",rects={'q1':"document.querySelector('[name=q1]')",'btn':"document.getElementById('btnSubmit')",'clock':"document.getElementById('clock')"}),
 dict(name='run1',url=P+'test.html',wait=6,js=frz+"startTest('timed');"+ans+some,rects={'btn':"document.getElementById('btnSubmit')"}),
 dict(name='score',url=P+'test.html',wait=6,js=frz+"startTest('timed');"+ans+allq+"submitAnswers(false);",rects={'score':"document.getElementById('scoreBox')",'exp':"document.getElementById('btnExplain')",'warn':"document.querySelector('.gg-bandwarn')"}),
 dict(name='hub',url=B+'kien-thuc-quan-trong/',wait=9,js=frz,rects={'is':f"({L})('CẤU TRÚC IELTS')"}),
 dict(name='sect',url=IS,h=1250,wait=9,js=frz,rects={'l1':f"({L})('FOUR TYPES')",'last':f"({L})('TASK 1: MAP')"}),
 dict(name='lesson',url=IS+'four-types-of-sentences/',h=3000,wait=9,js=frz,rects={}),
 dict(name='quiz0',url=IS+'four-types-of-sentences/',wait=9,js=frz+"var q=document.querySelectorAll('.q')[0];window.scrollTo(0,q.getBoundingClientRect().top+scrollY-260);",rects={'ok':"(()=>{var q=document.querySelectorAll('.q')[0];return q.querySelector('.opts').children[+q.dataset.a]})()"}),
 dict(name='quiz1',url=IS+'four-types-of-sentences/',wait=9,js=frz+"var q=document.querySelectorAll('.q')[0];window.scrollTo(0,q.getBoundingClientRect().top+scrollY-260);q.querySelector('.opts').children[+q.dataset.a].click();",rects={'fb':"document.querySelector('.q .fb')"}),
 dict(name='zalo',url=IS+'four-types-of-sentences/',wait=9,js=frz+"var z=document.getElementById('zs');window.scrollTo(0,z.getBoundingClientRect().top+scrollY-560);",rects={'zs':"document.getElementById('zs')"}),
]
json.dump(C,open('cfg.json','w'))
