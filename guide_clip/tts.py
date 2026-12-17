import asyncio,edge_tts,json,subprocess,re
L=[
('intro','Chào các bạn! Video này hướng dẫn các bạn luyện Reading và ôn tập kiến thức trên website của trung tâm.'),
('click','Để luyện Reading, ở trang chủ, các bạn bấm nút Thực hành IELTS Reading, hoặc Thực hành TOEIC Reading.'),
('login','Lần đầu tiên, các bạn chỉ cần nhập số điện thoại và mật khẩu. Hệ thống sẽ tự tạo tài khoản và ghi nhớ cho những lần sau.'),
('levels','Tiếp theo, các bạn chọn trình độ phù hợp với mình,'),
('list','rồi chọn một bài để làm.'),
('start','Các bạn có thể làm bài trong 60 phút, hoặc không giới hạn thời gian.'),
('run','Các bạn đọc bài ở bên trái và trả lời câu hỏi ở bên phải.'),
('score','Làm xong, các bạn nộp bài để xem điểm và đáp án ngay.'),
('hub','Bên cạnh đó, mục Kiến thức Quan trọng rất cần thiết cho việc học, và được cập nhật thường xuyên.'),
('sect','Các bạn hãy vào đây để xem lại bài học và làm bài tập.'),
('word','Ngoài ra, mỗi ngày trang chủ đều có một từ vựng mới, kèm phiên âm, nghĩa và ví dụ.'),
('outro','Các bạn hãy vào website và luyện tập mỗi ngày nhé!'),
]
async def main():
    out=[]
    for k,t in L:
        for n in range(10):
            try: await edge_tts.Communicate(t,'vi-VN-HoaiMyNeural',rate='-3%').save(f'voice/{k}.mp3'); break
            except Exception as e: print(k,e); await asyncio.sleep(3)
        i=subprocess.run(['afinfo',f'voice/{k}.mp3'],capture_output=True,text=True).stdout
        d=float(re.search(r'estimated duration: ([\d.]+)',i)[1]); out.append(dict(k=k,t=t,d=d)); print(k,d)
    json.dump(out,open('voice.json','w'),ensure_ascii=False); print('total',sum(x['d'] for x in out))
asyncio.run(main())
