import os
D=os.path.dirname(os.path.abspath(__file__)); CSS=open(os.path.join(D,"lesson.css")).read()
def page(title, body):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} – PREVIEW</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="pv">BẢN XEM TRƯỚC – CHƯA ĐĂNG · PRIVATE PREVIEW, NOT PUBLISHED</div><main class="ls">{body}</main></body></html>'''
hub = page("Kiến thức Quan trọng", '''<section class="card hub"><h1>Kiến thức Quan trọng<span class="vn">Key Knowledge</span></h1>
<p class="lead">Xem lại các bài học quan trọng của khóa học tại GG Academy. Chọn mảng kiến thức bạn muốn ôn:</p>
<div class="row"><a class="b lf" href="#">Grammar<br><small>Ngữ pháp</small></a><a class="b lp" href="#">Vocabulary<br><small>Từ vựng</small></a>
<a class="b lx" href="#">Pronunciation<br><small>Phát âm</small></a><a class="b lc" href="ielts-structures.html">IELTS Structures<br><small>Cấu trúc IELTS</small></a></div></section>''')
L=[("Four Types of Sentences","Bốn loại câu trong tiếng Anh","four-types-of-sentences.html"),
("Sentence Problems","Các lỗi về câu","sentence-problems.html"),("Hedging","Ngôn ngữ thận trọng","hedging.html"),
("Topic Sentences and Concluding Sentences","Câu chủ đề và câu kết đoạn","topic-sentences.html"),("Paragraph Structure","Cấu trúc đoạn văn","paragraph-structure.html"),
("The Introduction","Mở bài","introduction.html"),("The Conclusion","Kết bài","conclusion.html"),("Writing Task 1: Charts with a Trend","Biểu đồ có xu hướng","task1-trend.html"),
("Writing Task 1: Charts without a Trend","Biểu đồ không có xu hướng",None),("Writing Task 1: Maps and Processes","Bản đồ và quy trình",None),
("Speaking Part 1","Phần thi Nói 1",None),("Speaking Part 3","Phần thi Nói 3",None)]
items="".join(f'<a href="{u}"><b>{e}</b><span>{v}</span></a>' if u else f'<div><b>{e}</b><span>{v}</span></div>' for e,v,u in L)
sec = page("IELTS Structures · Cấu trúc IELTS", f'''<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a></div>
<section class="card"><h1>IELTS Structures<span class="vn">Cấu trúc IELTS</span></h1>
<p class="lead">Sentence structures, paragraphs, introductions, Writing Task 1 and Speaking.<br><span class="vi">(Cấu trúc câu, đoạn văn, mở bài, Writing Task 1 và Speaking.)</span></p><div class="list">{items}</div></section>''')
open(os.path.join(D,"knowledge-hub.html"),"w").write(hub); open(os.path.join(D,"ielts-structures.html"),"w").write(sec)
