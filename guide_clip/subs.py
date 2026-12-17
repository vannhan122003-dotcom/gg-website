import json,subprocess,wave,array,re
import sys; V=sys.argv[1]
C={'intro':'Chào các bạn!|Video này hướng dẫn|các bạn luyện Reading|và ôn tập kiến thức|trên website của trung tâm.',
'click':'Để luyện Reading,|ở trang chủ,|các bạn bấm nút|Thực hành IELTS Reading,|hoặc Thực hành TOEIC Reading.',
'login':'Lần đầu tiên,|các bạn chỉ cần nhập|số điện thoại và mật khẩu.|Hệ thống sẽ tự tạo|tài khoản và ghi nhớ|cho những lần sau.',
'levels':'Tiếp theo,|các bạn chọn trình độ|phù hợp với mình,','list':'rồi chọn một bài để làm.',
'start':'Các bạn có thể làm bài|trong 60 phút,|hoặc không giới hạn|thời gian.','run':'Các bạn đọc bài ở bên trái|và trả lời câu hỏi|ở bên phải.',
'score':'Làm xong,|các bạn nộp bài|để xem điểm|và đáp án ngay.','hub':'Bên cạnh đó,|mục Kiến thức Quan trọng|rất cần thiết cho việc học,|và được cập nhật|thường xuyên.',
'sect':'Các bạn hãy vào đây|để xem lại bài học|và làm bài tập.','word':'Ngoài ra,|mỗi ngày trang chủ|đều có một từ vựng mới,|kèm phiên âm,|nghĩa và ví dụ.',
'outro':'Các bạn hãy vào website|và luyện tập mỗi ngày nhé!'}
W={'Reading':2,'IELTS':2,'TOEIC':2,'website':2,'60':2,'Video':2}
out={}
for x in json.load(open(V+'.json')):
    k=x['k']; assert C[k].replace('|',' ')==x['t'],k
    subprocess.run(['afconvert','-f','WAVE','-d','LEI16@16000','-c','1',f'{V}/{k}.aiff','t.wav'],check=True); w=wave.open('t.wav'); a=array.array('h',w.readframes(w.getnframes()))
    H=160; e=[(sum(v*v for v in a[i:i+H])/H)**.5 for i in range(0,len(a)-H,H)]; th=max(e)*0.03; on=[v>th for v in e]; s=on.index(True); z=len(on)-1-on[::-1].index(True)
    gaps=[];i=s
    while i<z:
        if not on[i]:
            j=i
            while not on[j]: j+=1
            if j-i>=7: gaps.append((i,j))
            i=j
        i+=1
    words=[(w,ci) for ci,c in enumerate(C[k].split('|')) for w in c.split()]
    wt=[W.get(re.sub(r'\W','',w),1) for w,_ in words]; pt=[i for i,(w,_) in enumerate(words[:-1]) if w[-1] in ',.!']
    # match each comma / full stop to the nearest real pause
    tot=sum(wt); anch=[(0,s,s)]; 
    for p in pt:
        ex=s+(z-s)*sum(wt[:p+1])/tot; g=[q for q in gaps if q[0]>anch[-1][2]]
        if g:
            b=min(g,key=lambda q:abs((q[0]+q[1])/2-ex)-1.0*(q[1]-q[0]))
            if abs((b[0]+b[1])/2-ex)<60: anch.append((p+1,b[0],b[1]))
    anch.append((len(words),z,z)); T=[]
    for (i0,_,t0),(i1,t1,_) in zip(anch,anch[1:]):
        n=sum(wt[i0:i1]); c=0
        for i in range(i0,i1): T.append((t0+(t1-t0)*c/n)/100); c+=wt[i]
    ch=[]
    for (w,ci),t in zip(words,T):
        if len(ch)<=ci: ch.append(dict(s=t,w=[]))
        ch[ci]['w'].append(dict(t=w,s=t))
    out[k]=ch; print(k,'pauses',len(gaps),'of',len(pt),'matched',len(anch)-2,[round(c['s'],2) for c in ch])
json.dump(out,open('subs.json','w'),ensure_ascii=False)
