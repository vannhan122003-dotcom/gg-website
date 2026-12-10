#!/usr/bin/env python3
"""PRIVATE preview of «The Introduction · Mở bài» (Vietnamese style, 09/12/2026).
Source: Mr. Nhan's The Introductory Paragraph lessons (Core D 19/01/2026, Core F 06/08/2026, Pre J 19/08/2026,
Core J 06/11/2026): general statement + thesis; full introduction (A, B, C); 2-sentence contextual introduction
(opposing view first, then B + C); real-world anchoring instead of memorised openings."""
import html, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from introduction_vi import VI_IN
VI.update(VI_IN)
OUT = os.path.join(D, "preview", "introduction.html")

def blue(s): return f'<span class="cl ind">{s}</span>'
def orange(s): return f'<span class="cl dep">{s}</span>'
def exv(*items): return '<ul class="ex">' + "".join(f"<li>{i}{tv(i)}</li>" for i in items) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def qx(q, *items):  # a question, then examples
    return f'<p><b>Câu hỏi:</b> <i>{q}</i></p>' + exv(*items)

S = []
# ---------------- A ----------------
S.append(("A", "The Parts of an Introduction", "Các phần của mở bài", f"""
<p>Mở bài giống như một cái bắt tay với giám khảo: phải <b>chắc chắn</b> (nêu rõ quan điểm) và <b>chuyên nghiệp</b> (đặt vấn đề trong bối cảnh). Một đoạn mở bài IELTS Writing Task 2 gồm hai phần: <b>câu dẫn</b> (<i>general statement</i>) và <b>câu luận đề</b> (<i>thesis statement</i>).</p>
{table(["Part · Phần", "Vai trò"], [
 ["General statement · Câu dẫn", "Giới thiệu chủ đề của câu hỏi trong một bối cảnh cụ thể, có thật."],
 ["Thesis statement · Câu luận đề", "Trả lời câu hỏi: nêu rõ quan điểm của người viết hoặc nội dung bài viết sẽ trình bày."]])}
<p class="legend">{blue("xanh")} = câu dẫn · {orange("cam")} = câu luận đề</p>
{h3("The general statement", "Câu dẫn")}
<p>Câu dẫn giới thiệu chủ đề, cho giám khảo biết vì sao vấn đề này đang được bàn luận. Câu dẫn không cần dài và không nêu quan điểm.</p>
{exv(blue("Money plays an important role in people's lives in today's society."),
     blue("Technology plays an increasingly important role in modern education."),
     blue("As more companies allow staff to work remotely, the role of the traditional office is being questioned."))}
{h3("The thesis statement", "Câu luận đề")}
<p>Câu luận đề là câu quan trọng nhất của mở bài. Câu này phải trả lời đúng câu hỏi và nêu rõ quan điểm, để giám khảo biết ngay người viết đứng ở đâu. Thiếu câu luận đề, bài viết dễ bị đánh giá là chưa trả lời đầy đủ câu hỏi (<i>Task Response</i>).</p>
{exv(orange("I believe that people should try to have both enough money and work they enjoy."),
     orange("I believe that technology should be used only when it really helps students learn."),
     orange("I completely agree that working from home is better for most employees."))}
{h3("Avoid memorised openings", "Tránh các câu mở đầu học thuộc")}
<p>Một mở bài điểm cao không dựa vào các câu học thuộc như <i>Nowadays, this is a hot topic.</i> Những câu này dùng được cho mọi đề, nên không nói gì về đề đang viết. Thay vào đó, hãy mở đầu bằng một <b>sự thật hoặc xu hướng cụ thể</b> (<i>real-world anchoring</i>) cho thấy vì sao vấn đề đang được bàn luận, thường với <i>As …</i> hoặc <i>With …</i></p>
{xo(("Education is very important for all people.", "As many jobs today are done by machines, many people say that students should learn practical skills."),
    ("There are many environmental problems today.", "As air pollution has become a serious problem in many large cities, some people believe that private cars should be banned from city centres."),
    ("Technology has changed everything in our lives.", "As computers have changed the way people work, many people worry that some jobs will disappear."))}
"""))

# ---------------- B ----------------
S.append(("B", "The Full Introduction", "Mở bài đầy đủ", f"""
<p>Với dạng đề <i>Discuss both views and give your opinion</i>, mở bài đầy đủ gồm bốn ý theo thứ tự: câu dẫn, quan điểm A, quan điểm B và quan điểm của người viết (quan điểm C). Cách viết này trả lời đủ mọi phần của câu hỏi, nên phù hợp với học viên có vốn từ tốt.</p>
{h3("Four ideas in three sentences", "Bốn ý trong ba câu")}
{table(["Sentence · Câu", "Nội dung", "Mẫu câu"], [
 ["1", "Câu dẫn: giới thiệu chủ đề", "… plays an important role in …"],
 ["2", "Quan điểm A và quan điểm B", "Some people think that A, while others think that B."],
 ["3", "Quan điểm C: quan điểm của người viết", "I believe that C."]])}
<p>Ví dụ:</p>
{exv("Money plays an important role in people's lives in today's society. Some people think that a high salary is the main goal of a job" + lab("A") + ", while others think that enjoying the job is more important" + lab("B") + ". I believe that people should try to have both enough money and work they enjoy" + lab("C") + ".",
     "Technology plays an increasingly important role in modern education. Some people think that schools should use a lot of technology in class" + lab("A") + ", while others think that schools should use very little technology" + lab("B") + ". I believe that technology should be used only when it really helps students learn" + lab("C") + ".",
     "Many cities are facing serious traffic problems. Some people think that building more roads is the best solution" + lab("A") + ", while others think that governments should invest in public transport" + lab("B") + ". I believe that both measures are needed, but public transport should be the priority" + lab("C") + ".")}
{h3("Choosing view C", "Chọn quan điểm C")}
<p>Quan điểm C có thể đồng ý với A, đồng ý với B, đồng ý một phần với cả hai, hoặc đưa ra một quan điểm có điều kiện. Dù chọn cách nào, quan điểm C phải rõ ràng và được giữ nguyên trong cả bài.</p>
<p><b>Câu hỏi:</b> <i>Some people think that children should start school at a very early age, while others believe that they should not begin formal education until they are older. Discuss both views and give your opinion.</i></p>
{exv("I believe that children benefit from starting school early." + lab("đồng ý với A"),
     "I believe that young children learn best through play at home." + lab("đồng ý với B"),
     "I believe that early schooling can be useful if lessons are based on play rather than tests." + lab("có điều kiện"))}
{h3("A common problem with view C", "Một lỗi thường gặp với quan điểm C")}
<p>Trên thực tế, quan điểm C thường trùng với A hoặc B. Nếu không đủ vốn từ để diễn đạt lại, câu cuối chỉ lặp lại ý đã nêu. Ngoài ra, nếu đồng ý với A, nêu B, rồi lại quay về A, mở bài đi theo hướng đồng ý → phản đối → đồng ý, làm giảm tính mạch lạc.</p>
{xo(("Technology plays an important role in modern education. Some people believe that schools should make extensive use of technology in the classroom, while others argue that technology should be kept to a minimum. I believe that schools should widely use technology in classroom teaching." + lab("C lặp lại A"),
     "Technology plays an important role in modern education. Some people argue that technology should be kept to a minimum in the classroom. Nevertheless, I believe that schools should make wide use of technology, because it can make lessons more engaging."),
    ("Working from home has become increasingly common, and many people believe that it offers a better work-life balance. Others argue that it reduces productivity and teamwork. I believe that working from home provides a better balance between work and personal life." + lab("đồng ý → phản đối → đồng ý"),
     "Working from home has become increasingly common, but many people argue that it reduces productivity and teamwork. Nevertheless, I agree with those who believe that it gives employees a better balance between work and personal life."),
    ("Many young people now move to big cities for work. Some people think that this trend is harmful, while others think that it is beneficial. I think that it is beneficial." + lab("C lặp lại B, không có thông tin mới"),
     "Many young people now move to big cities for work, and some people think that this trend harms rural areas. However, I believe that it benefits young people, because cities offer better jobs and higher salaries."))}
"""))

# ---------------- C ----------------
S.append(("C", "The Two-Sentence Introduction", "Mở bài hai câu", f"""
<p>Để vừa trả lời đủ câu hỏi vừa giảm áp lực khi viết, học viên có thể dùng <b>mở bài hai câu</b>. Câu thứ nhất gồm câu dẫn và <b>quan điểm đối lập</b> (quan điểm A, quan điểm người viết không theo). Câu thứ hai dùng một từ nối đối lập để chuyển sang quan điểm B, cũng chính là quan điểm của người viết (B + C). Nhờ vậy, quan điểm của người viết chỉ cần nêu một lần.</p>
{box("Sentence 1: General statement + view A (opposing view)<br>Sentence 2: Contrast marker + view B + C (your view)")}
{h3("Contrast markers and opinion signals", "Từ nối đối lập và cụm nêu quan điểm")}
{table(["Contrast markers · Từ nối đối lập", "Opinion signals · Cụm nêu quan điểm"], [
 ["However, … · Nevertheless, … · Nonetheless, … · That said, … · Even so, … · Despite this, …",
  "I believe that … · I agree with those who believe that … · I share the view that … · I support the idea that …"]])}
<p>Ví dụ:</p>
{exv(blue("Social media has changed the way people communicate, and many people believe that it is damaging real friendships") + lab("A") + ". " + orange("Nonetheless, I agree with those who believe that social media helps people keep in contact with family and friends") + lab("B + C") + ".",
     blue("Some people believe that students should mainly study subjects that help them earn money in the future") + lab("A") + ". " + orange("Nonetheless, I agree that they should also study arts subjects, because these can develop creativity and make their education more balanced") + lab("B + C") + ".",
     blue("Environmental damage is becoming a serious global problem, and many people believe that changes in individual lifestyles are the best solution") + lab("A") + ". " + orange("Nevertheless, I share the view that only strong government action can create the large-scale changes needed to protect the planet") + lab("B + C") + ".")}
{h3("Opposing view first", "Quan điểm đối lập đứng trước")}
<p>Quan điểm đối lập luôn được nêu trước, sau đó mới chuyển sang quan điểm của người viết. Nếu nêu quan điểm của mình trước rồi mới nêu quan điểm đối lập, câu cuối của mở bài sẽ hướng người đọc về ý mà người viết không ủng hộ.</p>
{xo(("I believe that online learning is more effective for adults who work full-time. However, many people argue that students learn better in a classroom." + lab("kết thúc bằng quan điểm đối lập"),
     "Many people argue that students learn better in a classroom. However, I believe that online learning is more effective for adults who work full-time."),
    ("I share the view that tourism can help local communities protect their heritage. Nevertheless, some people believe that it damages traditional cultures." + lab("kết thúc bằng quan điểm đối lập"),
     "Some people believe that tourism damages traditional cultures. Nevertheless, I share the view that it can help local communities protect their heritage."),
    ("I support the idea that a small fare is needed to maintain good public transport. That said, many people believe that public transport should be free." + lab("kết thúc bằng quan điểm đối lập"),
     "Many people believe that public transport should be free. That said, I support the idea that a small fare is needed to maintain good services."))}
{h3("Agree or disagree questions", "Dạng đề đồng ý hay không đồng ý")}
<p>Với dạng đề <i>To what extent do you agree or disagree?</i>, cũng dùng cấu trúc này. Chỉ cần thay cụm <i>I agree with those who believe that …</i> bằng một câu nêu thẳng mức độ đồng ý, như <i>I completely agree</i>, <i>I strongly believe that …</i> hoặc <i>I partly agree</i>.</p>
{exv("Some people believe that students should mainly study subjects that help them earn money in the future. Nonetheless, I strongly believe that they should also study art and music, because these subjects help students become more creative.",
     "Many people argue that the government should not spend money on public libraries in the internet age. However, I completely disagree, because libraries still provide free study spaces and resources for students from low-income families.",
     "Some people claim that zoos are cruel to animals. Even so, I partly disagree, because well-managed zoos can protect endangered species.")}
"""))

# ---------------- PRACTICE ----------------
GEN = [  # question, anchored general statement (correct), memorised, too broad, off-topic
 ("Some people think that artificial intelligence will improve our lives, while others fear that it will lead to mass unemployment. Discuss both views and give your opinion.",
  "As artificial intelligence is now used in many workplaces, people disagree about its effect on jobs.", "Nowadays, this is a hot topic that many people are interested in.", "Technology has changed everything in our lives.", "Many computers are made in Asia."),
 ("Some believe that cheap, mass-produced clothing benefits consumers, while others argue that it is an environmental disaster. Discuss both views and give your opinion.",
  "As cheap clothing has become widely available, its effect on the environment is often debated.", "In today's world, clothes are a very important issue.", "People have always needed clothes.", "Many shops have a sale at the end of the year."),
 ("Some think that working from home is better for employees, while others believe that an office is necessary for teamwork. Discuss both views and give your opinion.",
  "As more companies allow staff to work remotely, the role of the traditional office is being questioned.", "Working is a hot topic nowadays.", "Work is a big part of life.", "Many offices have large meeting rooms."),
 ("Some people believe that spending money on space exploration is a waste of resources. To what extent do you agree or disagree?",
  "As several countries spend billions of dollars on space programmes, many people question whether this money is well spent.", "Space is an interesting topic in the modern world.", "Science is important for everyone.", "The Moon is smaller than the Earth."),
 ("Some people think that university education should be free for all students. To what extent do you agree or disagree?",
  "As the cost of university education rises in many countries, people disagree about who should pay for it.", "Education is very important for all people.", "Students are young people.", "Many universities have large libraries."),
 ("Online shopping is replacing traditional shops. Is this a positive or negative development?",
  "As more people buy goods online, many small local shops are struggling to survive.", "Shopping is a hot topic in today's society.", "People buy many things.", "Some shops are open on Sundays."),
 ("Some people think that children should not be allowed to own smartphones. To what extent do you agree or disagree?",
  "As children receive smartphones at an increasingly early age, many parents worry about the effects on their development.", "Nowadays, technology is a very important issue.", "Children are the future.", "Smartphones come in many colours."),
 ("Some people believe that public transport should be free for everyone. To what extent do you agree or disagree?",
  "As traffic congestion worsens in many large cities, some people believe that free public transport could encourage drivers to leave their cars at home.", "Transport is a hot topic nowadays.", "People travel every day.", "Some buses have air conditioning."),
 ("Some people think that cities should use land for housing, while others believe that it should be used for parks. Discuss both views and give your opinion.",
  "As cities grow, local governments must decide how to use limited land for both housing and parks.", "In the modern world, cities are very important.", "Land is a natural resource.", "Some parks have statues of famous people."),
 ("Some people think that children should start learning a foreign language at primary school. To what extent do you agree or disagree?",
  "As English is increasingly used in international business, many parents want their children to learn it from an early age.", "Languages are a hot topic in today's world.", "Learning is good for everyone.", "Some languages use a different alphabet."),
 ("Some people say that international tourism damages local cultures. To what extent do you agree or disagree?",
  "As international travel becomes cheaper, many popular destinations receive millions of visitors each year.", "Tourism is a very important issue nowadays.", "People like to travel.", "Many tourists take photos."),
 ("Some people believe that single-use plastic should be banned. To what extent do you agree or disagree?",
  "As plastic waste continues to pollute rivers and oceans, many governments are considering bans on single-use plastic.", "The environment is a hot topic in today's society.", "There are many problems in the world.", "Some plastic bottles are blue."),
 ("Some people think that families should take care of elderly relatives, while others believe that this is the government's responsibility. Discuss both views and give your opinion.",
  "As people live longer, more families must decide how to care for elderly relatives.", "Family is very important for all people.", "Everyone grows old.", "Some elderly people enjoy gardening."),
 ("Some people believe that unhealthy food should be taxed more heavily. To what extent do you agree or disagree?",
  "As obesity rates rise in many countries, some people believe that unhealthy food should cost more.", "Food is a hot topic nowadays.", "People need to eat.", "Many restaurants have menus in English."),
 ("Some people think that social media is damaging real friendships. To what extent do you agree or disagree?",
  "As social media has changed the way people communicate, many people worry about its effect on real friendships.", "Social media is a very important issue in our modern life.", "Technology has changed everything.", "Many social media apps are free to download."),
 ("Some people believe that homework should be banned in primary schools. To what extent do you agree or disagree?",
  "As many young students already study for long hours at school, some people question whether homework is necessary.", "Education is a hot topic nowadays.", "Students are important.", "Many schools have a school uniform."),
 ("Some people think that governments should help people buy electric cars. To what extent do you agree or disagree?",
  "As governments try to reduce carbon emissions from transport, many offer financial support to buyers of electric cars.", "Cars are a very important issue in today's world.", "Transport has a long history.", "Electric cars are often white."),
 ("Some people think that museums should be free for everyone. To what extent do you agree or disagree?",
  "As visiting a museum can be expensive for families, some people believe that entry should be free.", "Culture is a hot topic in the modern world.", "History is interesting.", "Some museums have gift shops."),
 ("Many young people are leaving the countryside to live in cities. What are the causes, and what are the effects on rural areas?",
  "As young people move to big cities for work, many rural areas are left with an ageing population.", "Nowadays, this is a hot topic in society.", "Many people live in the countryside.", "Some villages have small markets."),
 ("Some people argue that governments should ban dangerous sports to protect citizens. Discuss both views and give your opinion.",
  "As extreme sports such as rock climbing become more popular, people disagree about how far governments should protect citizens.", "Sports are a hot topic these days.", "Everybody likes sport.", "Many stadiums have thousands of seats."),
]
TWO = [  # sentence 1 (general + opposing view A), A clause, B clause
 ("As artificial intelligence is now used in many workplaces, many people fear that it will lead to mass unemployment.", "AI will lead to mass unemployment", "AI will create new kinds of jobs and improve people's lives"),
 ("As cheap clothing has become widely available, many people argue that it is an environmental disaster.", "cheap clothing is an environmental disaster", "cheap clothing benefits consumers on a low income"),
 ("As more companies allow staff to work remotely, some people believe that an office is necessary for teamwork.", "an office is necessary for teamwork", "working from home is better for most employees"),
 ("As several countries spend billions of dollars on space programmes, many people believe that this money is wasted.", "space exploration is a waste of money", "space research brings important benefits for the future"),
 ("As the cost of university education rises in many countries, some people argue that students should pay their own fees.", "students should pay their own fees", "university education should be free"),
 ("As more people buy goods online, many people believe that this trend is harmful to local communities.", "online shopping is harmful to local communities", "online shopping is a positive development for consumers"),
 ("As children receive smartphones at an increasingly early age, many parents worry that these devices harm their development.", "smartphones harm children's development", "smartphones can help children learn when their use is limited"),
 ("As traffic congestion worsens in many large cities, some people believe that public transport should be free.", "public transport should be free", "a small fare is necessary to maintain good services"),
 ("As English is increasingly used in international business, many people believe that children should start learning it at primary school.", "children should start learning English at primary school", "children should first develop strong skills in their native language"),
 ("As international travel becomes cheaper, some people argue that tourism damages local cultures.", "tourism damages local cultures", "tourism can help protect traditional culture"),
 ("As plastic waste continues to pollute the oceans, some people believe that individuals, not governments, should solve this problem.", "individuals should solve the problem of plastic waste", "only government action can reduce plastic waste on a large scale"),
 ("As people live longer, many people believe that families should take care of their elderly relatives.", "families should take care of elderly relatives", "the state should provide care for the elderly"),
 ("As obesity rates rise in many countries, some people argue that taxing unhealthy food is unfair to consumers.", "taxing unhealthy food is unfair", "a tax on unhealthy food can improve public health"),
 ("As social media has changed the way people communicate, many people believe that it is damaging real friendships.", "social media is damaging real friendships", "social media helps people keep in contact with family and friends"),
 ("As many young students already study for long hours at school, some people believe that homework should be banned.", "homework should be banned", "a small amount of homework helps students review their lessons"),
 ("As governments try to reduce carbon emissions, some people argue that public money should not be spent on electric car subsidies.", "public money should not be spent on electric car subsidies", "subsidies are needed to make electric cars affordable"),
 ("As running a museum is expensive, some people believe that museums should charge entry fees to cover their costs.", "museums should charge entry fees", "museums should be free for everyone"),
 ("As young people move to big cities for work, some people believe that rural areas will continue to decline.", "rural areas will continue to decline", "investment in rural jobs can keep young people in the countryside"),
 ("Some people believe that students should mainly study subjects that help them earn money in the future.", "students should mainly study subjects that help them earn money", "students should also study art and music"),
 ("As extreme sports become more popular, some people argue that governments should ban dangerous activities to protect citizens.", "governments should ban dangerous sports", "adults should be free to choose their own activities"),
]
MK = ["Nevertheless", "However", "Nonetheless", "That said"]
SG = ["I believe that", "I agree with those who believe that", "I share the view that", "I support the idea that"]
ex2 = []
for i, (s1, a, b) in enumerate(TWO):
    m, sg = MK[i % 4], SG[(i // 4) % 4]
    ex2.append((s1 + " ______", [f"{m}, {sg} {b}.", f"Others believe that {b}.", f"{m}, I agree that {a}.", f"For example, I believe that {b}."],
                f"Câu đúng dùng từ nối đối lập <i>{m}</i> để chuyển từ quan điểm đối lập sang quan điểm của người viết. Các câu còn lại không nêu quan điểm, quay lại đồng ý với quan điểm đối lập, hoặc dùng sai từ nối."))
EX = [
 ("Exercise 1", "Chọn câu dẫn tốt nhất cho mỗi đề bài.",
  [(q, [c, m, b, o], "Câu đúng giới thiệu chủ đề bằng một xu hướng cụ thể, có thật. Các câu còn lại là câu học thuộc dùng cho mọi đề, quá chung chung, hoặc không liên quan đến đề bài.") for q, c, m, b, o in GEN]),
 ("Exercise 2", "Chọn câu thứ hai phù hợp nhất để hoàn thành mở bài hai câu.", ex2),
]
GAPS = ("Exercise 3", "Hoàn thành các đoạn mở bài bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["as", "believe", "employees", "helps", "important", "nevertheless", "others", "that", "those", "while"],
  "<b>Discuss both views and give your opinion:</b> Technology plays an increasingly [[important]] role in modern education. Some people think that schools should use a lot of technology in class, [[while]] [[others]] think that schools should use very little. I [[believe]] that technology should be used only when it really [[helps]] students learn.<br><br>"
  "<b>Discuss both views and give your opinion:</b> [[As]] more companies allow staff to work remotely, many people believe that an office is necessary for teamwork. [[Nevertheless]], I agree with [[those]] who believe [[that]] working from home is better for most [[employees]]."),
 (["because", "believe", "both", "contact", "disagree", "however", "role", "some", "whereas", "with"],
  "<b>Discuss both views and give your opinion:</b> Money plays an important [[role]] in people's lives in today's society. [[Some]] people think that a high salary is the main goal of a job, [[whereas]] others think that enjoying the job is more important. I [[believe]] that people should try to have [[both]] enough money and work they enjoy.<br><br>"
  "<b>To what extent do you agree or disagree?</b> [[With]] social media changing the way people communicate, many people believe that it is damaging real friendships. [[However]], I completely [[disagree]], [[because]] these platforms help people keep in [[contact]] with family and friends."),
])
Q4 = ["As more people live alone, some people believe that this trend is harmful to society.",
      "As fast food becomes cheaper and more widely available, many people argue that it should be banned near schools.",
      "As video games become more popular among teenagers, many parents believe that they are a waste of time.",
      "As cities become more crowded, some people think that new residents should be encouraged to live in small towns.",
      "As online news replaces printed newspapers, many people believe that newspapers will soon disappear.",
      "As more students study abroad, some people argue that this experience is too expensive to be worthwhile.",
      "As air travel becomes cheaper, some people believe that it should be taxed more heavily to protect the environment.",
      "As many young people find it hard to buy a home, some people argue that renting is a waste of money.",
      "As the number of cars in cities rises, some people believe that new roads are the best solution to traffic jams.",
      "As technology changes quickly, many people think that older workers cannot keep up with new skills.",
      "As more people shop online, some people believe that city centres will lose their shops.",
      "As schools introduce more tests, some people argue that exams are the best way to measure students' progress.",
      "As more mothers and fathers work full-time, many people believe that young children should be cared for by their grandparents.",
      "As advertising increasingly targets children, some people think that it should be banned completely.",
      "As people spend more time on their phones, many believe that face-to-face communication skills are declining.",
      "As the population ages, some people argue that the retirement age should be raised.",
      "As many animals face extinction, some people believe that zoos are the best way to protect them.",
      "As competition for jobs grows, many people think that a university degree is the only path to a good career.",
      "As more companies use robots, some people believe that governments should limit automation to protect jobs.",
      "As the cost of healthcare rises, some people argue that individuals should pay for their own medical treatment."]

EXS = shuffle(EX, 20261212)
prac = render_mc(*EXS[0]) + render_mc(*EXS[1]) + render_gap(*GAPS)
total = sum(len(e[2]) for e in EXS)
items4 = "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(q)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, q in enumerate(Q4))
wr, wjs = writing("gg_in_", "The Introduction", "Exercise 4", "Viết câu thứ hai", "Exercise 5", "Viết đoạn mở bài", items4,
  '<p>Mỗi câu dưới đây là câu thứ nhất của một mở bài hai câu (câu dẫn và quan điểm đối lập). Viết câu thứ hai: dùng một từ nối đối lập và nêu quan điểm của em.</p><div class="note"><p><b>Ví dụ:</b> As more people work from home, some people believe that offices will soon disappear. → <b>Nevertheless</b>, I believe that offices will remain important for meetings and teamwork.</p></div>',
  '<p>Viết một đoạn mở bài hai câu cho mỗi đề bài dưới đây. Câu thứ nhất gồm câu dẫn cụ thể và quan điểm đối lập. Câu thứ hai dùng từ nối đối lập và nêu quan điểm của em.</p>',
  '<div class="box">1. Some think that artificial intelligence will improve our lives, while others fear that it will lead to mass unemployment. Discuss both views and give your opinion.<br><br>'
  '2. Some believe that cheap, mass-produced clothing benefits consumers, while others argue that it is an environmental disaster. Discuss both views and give your opinion.<br><br>'
  '3. Some think that working from home is better for employees, while others believe that a traditional office is necessary for teamwork. Discuss both views and give your opinion.<br><br>'
  '4. Some people argue that it is the government\'s responsibility to protect its citizens from all harm, for example by banning dangerous sports. Others believe that individuals should have the freedom to choose their own activities, even if they are risky. Discuss both views and give your own opinion.</div>')
prac += wr
lead = ("<b class='k'>Mở bài</b> (<i>introduction</i>) là đoạn đầu tiên giám khảo đọc trong bài IELTS Writing Task 2. Một mở bài tốt giới thiệu chủ đề trong một bối cảnh cụ thể và nêu rõ <b class='k'>quan điểm của người viết</b>. "
        "Bài học trình bày hai cách viết: <b class='k'>mở bài đầy đủ</b> ba câu và <b class='k'>mở bài hai câu</b> nêu quan điểm đối lập trước.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("The Introduction", "Mở bài", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q4), "sentences + 1 paragraph; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
