#!/usr/bin/env python3
"""PRIVATE preview of «Paragraph Structure · Cấu trúc đoạn văn» (Vietnamese style, 09/12/2026).
Source: Mr. Nhan's Paragraph Structure lessons (Pre M 07/10/2026, Core F 30/06/2026): topic sentence → support
(explain / expand / example) → cohesive devices. Topic sentences and concluding sentences are taught in their own
lesson, so here they are only recapped. Body paragraphs end on the last developed point (no summary sentence)."""
import html, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from paragraph_structure_vi import VI_PS
VI.update(VI_PS)
OUT = os.path.join(D, "preview", "paragraph-structure.html")

def fig(src, alt, cap): return f'<figure style="margin:14px auto 6px;max-width:620px;text-align:center"><img src="{src}" alt="{alt}" style="width:100%;height:auto"><figcaption style="font-size:14.5px;color:#4b5c57;margin-top:6px">{cap}</figcaption></figure>'
def blue(s): return f'<span class="cl ind">{s}</span>'
def orange(s): return f'<span class="cl dep">{s}</span>'
def exv(*items): return '<ul class="ex">' + "".join(f"<li>{i}{tv(i)}</li>" for i in items) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def expect(*pairs):   # topic sentence → what the reader expects (Vietnamese)
    return '<ul class="ex">' + "".join(f'<li>{blue(a)}{tv(a)}<span class="tv" style="font-style:normal">→ {b}</span></li>' for a, b in pairs) + "</ul>"
def labelled(*paras):  # each paragraph: list of (sentence, label); first sentence = topic sentence
    out = []
    for p in paras:
        body = " ".join((blue(s) if i == 0 else s) + lab(l) for i, (s, l) in enumerate(p))
        out.append(f"<li>{body}{tv(body)}</li>")
    return '<ul class="ex">' + "".join(out) + "</ul>"

S = []
# ---------------- A ----------------
S.append(("A", "The Parts of a Body Paragraph", "Các phần của đoạn thân bài", f"""
<p>Một đoạn thân bài trong IELTS Writing Task 2 gồm <b>câu chủ đề</b> (<i>topic sentence</i>) nêu ý chính, sau đó là các <b>câu triển khai</b> (<i>supporting sentences</i>) giải thích, mở rộng và đưa ví dụ cho ý chính đó. Cách viết câu chủ đề và câu kết đoạn đã được trình bày trong bài <i>Topic Sentences and Concluding Sentences</i>. Bài này tập trung vào cách sắp xếp và triển khai ý trong đoạn văn.</p>
{fig("ts-hamburger.png", "Paragraph structure as a hamburger: topic sentence, supporting sentences, concluding sentence", "Câu chủ đề là lớp bánh trên, các câu triển khai là phần nhân. Trong IELTS Writing Task 2, đoạn thân bài thường kết thúc bằng ý triển khai cuối cùng, không cần câu tóm tắt.")}
{table(["Part · Phần", "Vai trò"], [
 ["Topic sentence · Câu chủ đề", "Nêu ý chính của đoạn văn, thường gồm hai ý A và B."],
 ["Supporting sentences · Câu triển khai", "Giải thích, mở rộng và đưa ví dụ cho ý A, sau đó cho ý B."],
 ["Concluding sentence · Câu kết đoạn", "Không bắt buộc trong đoạn thân bài IELTS. Nếu có, câu này phải nêu kết quả trực tiếp của ý triển khai cuối cùng."]])}
{h3("The topic sentence guides the paragraph", "Câu chủ đề định hướng đoạn văn")}
<p>Chỉ cần đọc câu chủ đề, người đọc đã đoán được đoạn văn sẽ triển khai những ý gì. Vì vậy, mọi câu triển khai phải đúng với những gì câu chủ đề đã hứa.</p>
{expect(("Technological advancements have created several problems that should not be ignored.", "Đoạn văn sẽ nói về <b>các vấn đề</b> của công nghệ, có thể hai, ba vấn đề hoặc nhiều hơn."),
        ("Many people prefer to live in big cities mainly because of better job opportunities and access to high-quality services.", "Đoạn văn sẽ triển khai hai ý theo thứ tự: <b>cơ hội việc làm</b>, rồi <b>dịch vụ chất lượng cao</b>."),
        ("Cycling to work can improve people's physical health and reduce carbon emissions.", "Đoạn văn sẽ nói về <b>sức khỏe thể chất</b>, rồi <b>lượng khí thải carbon</b>."))}
{h3("One paragraph, one main idea", "Mỗi đoạn văn chỉ một ý chính")}
<p>Mọi câu trong đoạn văn phải phục vụ ý chính của câu chủ đề. Một câu lạc ý (<i>irrelevant sentence</i>), dù đúng về nội dung, vẫn làm đoạn văn kém mạch lạc và bị trừ điểm ở tiêu chí <i>Coherence and Cohesion</i>.</p>
<p><b>Câu chủ đề:</b> <i>Cycling to work can improve people's physical health and reduce carbon emissions.</i></p>
{xo(("Bicycles were invented in the nineteenth century." + lab("lạc ý: lịch sử xe đạp"), "Cycling for thirty minutes a day can strengthen the heart and help people control their weight."),
    ("Many cyclists like to buy expensive helmets." + lab("lạc ý: mua sắm"), "Regular exercise of this kind can also reduce the risk of heart disease."),
    ("Some cities have beautiful parks for walking." + lab("lạc ý: công viên"), "Unlike cars, bicycles produce no exhaust fumes, so they do not add to air pollution."))}
{h3("Develop idea A, then idea B", "Triển khai ý A trước, rồi đến ý B")}
<p>Các ý được triển khai theo đúng thứ tự trong câu chủ đề. Triển khai xong ý A (giải thích, ví dụ, kết quả) rồi mới chuyển sang ý B, thường bằng <i>Firstly, … Secondly, …</i> hoặc <i>In addition, …</i>. Không nhảy qua lại giữa hai ý.</p>
{exv("Firstly, cities offer a wider range of well-paid jobs. … Secondly, residents have easier access to good hospitals and universities.",
     "Firstly, fast food is often high in salt, sugar and fat. … In addition, buying takeaway meals every day can be expensive.",
     "Firstly, cycling is a form of regular exercise. … Secondly, bicycles do not burn fuel.")}
"""))

# ---------------- B ----------------
S.append(("B", "Supporting Sentences", "Câu triển khai", f"""
<p>Mỗi ý A hoặc B cần được phát triển đầy đủ, thường theo ba bước: <b>giải thích</b> (<i>explain</i>) vì sao hoặc bằng cách nào, đưa <b>ví dụ</b> (<i>example</i>), và nêu <b>kết quả</b> (<i>result</i>). Kết quả cuối cùng nên chạm tới một trong bốn lĩnh vực: tiền bạc, sức khỏe, hạnh phúc hoặc phát triển bền vững. Một ý chỉ được nêu ra mà không triển khai sẽ khiến đoạn văn giống một danh sách và khó đạt điểm cao ở tiêu chí <i>Task Response</i>.</p>
{h3("Explain the idea", "Giải thích ý")}
<p>Câu giải thích trả lời câu hỏi <i>Why?</i> hoặc <i>How?</i> cho ý vừa nêu. Câu này thường dùng <i>because, since, which</i> hoặc <i>This is because …</i></p>
{exv("Firstly, cities offer a wider range of well-paid jobs. " + orange("This is because most large companies and international businesses are based in urban areas."),
     "Fast food is often unhealthy " + orange("because it is high in salt, sugar and fat."),
     "Cycling is a convenient form of exercise, " + orange("since people can do it on their way to work without going to a gym."))}
{h3("Give an example", "Đưa ví dụ")}
<p>Ví dụ làm ý trở nên cụ thể và thuyết phục. Trong bài luận học thuật, ví dụ nên là một tình huống phổ biến, khách quan, bắt đầu bằng <i>For example, For instance</i> hoặc dùng <i>such as</i> + danh từ. Không dùng câu chuyện cá nhân hoặc số liệu tự nghĩ ra.</p>
{exv("Most large companies are based in urban areas. " + orange("For example, banks, technology firms and international corporations usually have their head offices in capital cities."),
     "Fast food is high in salt, sugar and fat. " + orange("For instance, a typical burger meal with fries and a soft drink can contain more than half of an adult's daily calories."),
     "Big cities have better public services, " + orange("such as specialist hospitals, international schools and leading universities."))}
<p>Lưu ý: <i>For example</i> và <i>For instance</i> đứng đầu câu, theo sau là dấu phẩy và một mệnh đề đầy đủ. <i>Such as</i> đi với danh từ, không đứng đầu câu.</p>
{h3("Show the result", "Nêu kết quả")}
<p>Câu kết quả cho biết ý đó dẫn tới điều gì, thường bắt đầu bằng <i>As a result, Therefore, Consequently</i> hoặc dùng <i>which</i>, <i>so</i>. Hãy đẩy kết quả tới bước cuối cùng: tiền bạc, sức khỏe, hạnh phúc hoặc phát triển bền vững.</p>
{exv("Banks and technology firms are based in capital cities. " + orange("As a result, young graduates who move there can earn higher salaries and improve their standard of living."),
     "Fast food is high in salt, sugar and fat. " + orange("Consequently, people who eat it regularly have a higher risk of obesity and heart disease."),
     "Bicycles do not burn fuel, " + orange("so a city where many people cycle produces lower carbon emissions."))}
{note("Một ý được phát triển đầy đủ thường dài hơn một ý được nêu ra rồi bỏ đó. Với đoạn thân bài 120–150 từ, hai ý A và B, mỗi ý khoảng ba câu triển khai, là vừa đủ.")}
"""))

# ---------------- C ----------------
S.append(("C", "Cohesive Devices", "Từ nối", f"""
<p><b>Từ nối</b> (<i>cohesive devices</i> hoặc <i>linking words</i>) cho người đọc biết quan hệ giữa các câu: thêm ý, đưa ví dụ, nêu kết quả hay đối lập. Dùng đúng từ nối giúp đoạn văn mạch lạc. Dùng sai nghĩa, hoặc đặt từ nối ở đầu mọi câu, đều làm giảm điểm <i>Coherence and Cohesion</i>. Những từ nối viết kèm dấu phẩy trong khung (ví dụ <i>However, …</i>) thường đứng đầu câu và có dấu phẩy theo sau.</p>
{h3("Adding ideas", "Thêm ý")}
{box("Firstly, … · Secondly, … · In addition, … · Moreover, … · Furthermore, … · Also, …")}
{exv("<b>Firstly</b>, online shopping saves time because customers do not need to travel to a store.",
     "Online stores often offer lower prices. <b>In addition</b>, customers can compare prices on different websites in a few minutes.",
     "Public libraries provide free books for students. <b>Moreover</b>, they offer a quiet place to study.")}
{h3("Giving examples", "Đưa ví dụ")}
{box("For example, … · For instance, … · In particular, … · such as + noun")}
{exv("Many jobs can now be done remotely. <b>For example</b>, software developers and translators often work from home.",
     "Air pollution can cause serious illnesses. <b>For instance</b>, long-term exposure to polluted air can lead to asthma and lung disease.",
     "Some industries depend heavily on tourism, <b>such as</b> hotels, restaurants and transport services.")}
{h3("Showing results", "Nêu kết quả")}
{box("Therefore, … · As a result, … · Consequently, … · This means that … · As a result of + noun")}
{exv("Many graduates cannot find suitable jobs in rural areas. <b>Therefore</b>, they move to big cities.",
     "Factories release large amounts of waste into rivers. <b>As a result</b>, fish die and local people lose an important source of food.",
     "<b>As a result of</b> heavy traffic, many workers spend over an hour commuting every day.")}
{h3("Showing contrast", "Nêu ý đối lập")}
{box("However, … · Nevertheless, … · In contrast, … · On the other hand, … · Although + clause")}
{exv("Electric cars produce no exhaust fumes. <b>However</b>, they are still more expensive than petrol cars in many countries.",
     "Living in the countryside is quiet and peaceful. <b>On the other hand</b>, job opportunities there are often limited.",
     "<b>Although</b> online courses are cheaper, some students find it hard to stay motivated without a teacher in the room.")}
{note("<i>As a result</i> đi với một mệnh đề đầy đủ, còn <i>As a result of</i> đi với một danh từ hoặc cụm danh từ. <i>In conclusion, To sum up</i> và <i>Overall</i> dành cho đoạn kết của bài luận, không dùng trong đoạn thân bài.")}
"""))

# ---------------- D ----------------
S.append(("D", "A Complete Body Paragraph", "Đoạn thân bài hoàn chỉnh", f"""
<p>Các đoạn văn mẫu dưới đây có đủ câu chủ đề và các câu triển khai. Vai trò của từng câu được ghi trong ngoặc vuông. Đoạn văn kết thúc bằng kết quả của ý B, không cần câu tóm tắt.</p>
<p class="legend">{blue("xanh")} = câu chủ đề (<i>topic sentence</i>)</p>
{h3("Example paragraphs", "Đoạn văn mẫu")}
{labelled([("Many people prefer to live in big cities mainly because of better job opportunities and access to high-quality services.", "câu chủ đề"),
           ("Firstly, cities offer a wider range of well-paid jobs, since most large companies are based in urban areas.", "ý A + giải thích"),
           ("For example, banks and technology firms usually have their head offices in capital cities.", "ví dụ"),
           ("As a result, young graduates who move there can earn higher salaries.", "kết quả"),
           ("Secondly, residents of big cities have easier access to specialist hospitals and good universities.", "ý B"),
           ("This means that serious illnesses can be treated quickly and young people can receive a better education close to home.", "kết quả")],
          [("Eating fast food regularly can harm people's physical health and their finances.", "câu chủ đề"),
           ("Firstly, fast food is often high in salt, sugar and fat.", "ý A"),
           ("For instance, a typical burger meal with fries and a soft drink can contain more than half of an adult's daily calories.", "ví dụ"),
           ("Consequently, people who eat it regularly have a higher risk of obesity and heart disease.", "kết quả"),
           ("In addition, although one takeaway meal seems cheap, buying fast food every day costs much more than cooking at home.", "ý B + giải thích"),
           ("Over a year, this habit can take a large share of a family's budget.", "kết quả")],
          [("Cycling to work can improve people's physical health and reduce carbon emissions.", "câu chủ đề"),
           ("Firstly, cycling is a form of regular exercise that people can do on their way to work without going to a gym.", "ý A + giải thích"),
           ("Cycling for thirty minutes a day can strengthen the heart and help people control their weight, which reduces the risk of heart disease.", "kết quả"),
           ("Secondly, unlike cars and motorbikes, bicycles do not burn fuel.", "ý B"),
           ("Therefore, if more commuters cycled, cities would produce lower carbon emissions and cleaner air.", "kết quả")])}
"""))

# ---------------- PRACTICE ----------------
EX1 = [  # topic sentence, OFF-TOPIC sentence (correct), three relevant supporting sentences
 ("Online shopping is popular mainly because of its convenience and lower prices.", "Many shopping malls have large car parks.", "Customers can order products at any time of the day.", "Online stores often sell products more cheaply than traditional shops.", "Goods are delivered directly to customers' homes."),
 ("Working from home can save employees time and money.", "Some offices have modern furniture.", "Employees do not need to spend hours commuting.", "They can save money on petrol and bus fares.", "Workers can use the time saved to rest or exercise."),
 ("Learning a foreign language can improve career prospects.", "Some languages have very difficult grammar.", "Many international companies prefer staff who speak more than one language.", "Bilingual employees can work with customers from other countries.", "Speaking a second language can lead to promotion in global firms."),
 ("Fast food can harm people's physical health.", "Many fast food restaurants offer free Wi-Fi.", "Fast food is often high in salt, sugar and fat.", "Eating it regularly can lead to obesity.", "A diet high in fat increases the risk of heart disease."),
 ("Public transport can reduce traffic congestion in big cities.", "Train tickets can be bought online.", "One bus can carry as many people as forty cars.", "When more people use the metro, fewer cars are on the roads.", "Dedicated bus lanes help buses move quickly during rush hour."),
 ("Social media can harm teenagers' mental health.", "Social media companies earn money from advertising.", "Many teenagers compare their lives with the perfect images they see online.", "Online bullying can make young users feel anxious.", "Spending hours on social media can reduce the time teenagers sleep."),
 ("Tourism can bring economic benefits to local communities.", "Many tourists take photos of famous buildings.", "Tourists spend money in local shops and restaurants.", "The tourism industry creates jobs for local residents.", "Taxes from tourism can be used to improve local roads and schools."),
 ("Regular exercise can improve people's mental health.", "Many gyms are open twenty-four hours a day.", "Exercise can reduce stress and anxiety.", "Physical activity can help people sleep better.", "Team sports allow people to make friends and feel less isolated."),
 ("Recycling can protect the environment.", "Recycling bins come in different colours.", "Recycling reduces the amount of waste sent to landfills.", "Making products from recycled materials uses less energy.", "Recycling paper means fewer trees are cut down."),
 ("Studying abroad helps students become more independent.", "Some universities abroad have famous sports teams.", "Students who live abroad must manage their own money.", "They have to cook, clean and solve problems without their parents' help.", "Living alone in a new country teaches them to make their own decisions."),
 ("Air pollution can cause serious health problems.", "Many cities have tall buildings.", "Polluted air can damage people's lungs.", "Long-term exposure to air pollution can lead to asthma.", "Children and elderly people are especially at risk of breathing problems."),
 ("Electric cars can help protect the environment.", "Electric cars are available in many colours.", "Electric cars produce no exhaust fumes.", "They can reduce air pollution in city centres.", "If they are charged with clean energy, they can lower carbon emissions."),
 ("Part-time jobs can give students useful work experience.", "Some students prefer to study in the library.", "Students who work in shops learn how to deal with customers.", "Part-time work teaches young people to manage their time.", "Work experience can make a graduate's CV more attractive to employers."),
 ("Smartphones can distract students from their studies.", "Smartphones are becoming more expensive every year.", "Notifications from social media can interrupt students while they study.", "Many students check their phones during lessons.", "Playing mobile games late at night can leave students tired in class."),
 ("Green spaces can improve city residents' physical health.", "Some parks charge an entrance fee for concerts.", "Parks give people a safe place to walk and run.", "Children can play sport in open green areas.", "Trees in parks can absorb some air pollution."),
 ("Reading books can widen people's vocabulary.", "Some bookshops also sell coffee.", "Readers often meet new words in different contexts.", "Books use a wider range of vocabulary than everyday conversation.", "Regular readers can guess the meaning of unfamiliar words more easily."),
 ("Online learning can reduce the cost of education.", "Some online teachers record their lessons at night.", "Students do not need to pay for travel or accommodation.", "Online courses usually cost less than traditional degrees.", "Digital materials are often cheaper than printed textbooks."),
 ("Volunteering can help young people develop practical skills.", "Some charities were founded many years ago.", "Volunteers often learn how to work in a team.", "Organising events teaches young people to plan and manage time.", "Helping people in need can improve volunteers' communication skills."),
 ("Living in the countryside can be good for people's health.", "Many villages have small markets.", "The air in the countryside is usually cleaner than in cities.", "Rural areas are quieter, which can reduce stress.", "People in the countryside often eat fresh, locally grown food."),
 ("Video games can improve some cognitive skills in children.", "Video game consoles can be expensive to buy.", "Some games require players to solve complex problems.", "Action games can improve hand-eye coordination.", "Strategy games teach players to plan several steps ahead."),
]
EX2 = [  # sentence pair with gap, correct, three wrong (from other groups)
 ("Many young people cannot find jobs in rural areas. ______, they move to big cities.", "Therefore", "For example", "However", "In contrast"),
 ("Electric cars produce no exhaust fumes. ______, they are still expensive in many countries.", "However", "Therefore", "For instance", "In addition"),
 ("Fast food is often high in fat. ______, a single burger can contain over 30 grams of fat.", "For example", "However", "Therefore", "In contrast"),
 ("Online courses are cheaper than traditional degrees. ______, students can study at their own pace.", "In addition", "For instance", "Consequently", "However"),
 ("Heavy traffic increases air pollution. ______, many residents suffer from breathing problems.", "As a result", "For example", "However", "Moreover"),
 ("Cycling is good for people's health. ______, it does not produce any carbon emissions.", "Moreover", "For instance", "Therefore", "In contrast"),
 ("Living in the countryside is peaceful. ______, job opportunities there are often limited.", "On the other hand", "As a result", "For example", "Furthermore"),
 ("Many jobs can now be done remotely. ______, translators often work from home.", "For instance", "However", "Consequently", "In contrast"),
 ("Factories release waste into rivers. ______, fish die and local people lose an important source of food.", "Consequently", "For example", "Nevertheless", "In addition"),
 ("Smartphones help people stay in touch. ______, using them too much can harm sleep.", "However", "For example", "Therefore", "Furthermore"),
 ("Public libraries provide free books. ______, they offer a quiet place to study.", "Furthermore", "For instance", "However", "As a result"),
 ("Tourism creates jobs for local people. ______, hotels and restaurants hire many local workers.", "For example", "However", "Consequently", "In contrast"),
 ("Many students work part-time to pay their fees. ______, they have less time to study.", "As a result", "For instance", "However", "Moreover"),
 ("Most graduates earn a modest salary. ______, saving for a home can take many years.", "Therefore", "For example", "In contrast", "In addition"),
 ("City life is expensive. ______, rent in the city centre can take half of a worker's salary.", "For instance", "Therefore", "However", "In addition"),
 ("Team sports teach children to cooperate. ______, they help children make friends.", "In addition", "For example", "However", "Consequently"),
 ("Plastic bags are cheap and convenient. ______, they cause serious pollution in the oceans.", "Nevertheless", "Therefore", "For instance", "Moreover"),
 ("Some people live far from their workplace. ______, they spend hours commuting every day.", "Consequently", "For example", "However", "Furthermore"),
 ("Reading improves vocabulary. ______, it can help people concentrate for longer.", "Moreover", "For instance", "However", "As a result"),
 ("Young people in cities have many entertainment options. ______, young people in rural areas often have few places to go.", "In contrast", "Therefore", "For example", "In addition"),
]
EX3 = [  # idea sentence, best example (correct), off-topic, contradicts, too general
 ("Online shopping saves customers time.", "For example, people can order groceries in a few minutes instead of spending an hour at a supermarket.", "For example, many online stores use red and white logos.", "For example, customers often wait in long queues at online stores.", "For example, shopping is something everyone does."),
 ("Big cities offer more job opportunities.", "For example, banks and technology firms usually have their head offices in capital cities.", "For example, big cities have tall buildings and busy streets.", "For example, most large companies are based in small villages.", "For example, jobs are important for everyone."),
 ("Fast food is often unhealthy.", "For instance, a typical burger meal can contain more than half of an adult's daily calories.", "For instance, many fast food restaurants have bright lights.", "For instance, fast food is usually low in salt and fat.", "For instance, food is necessary for life."),
 ("Air pollution can damage people's health.", "For instance, long-term exposure to polluted air can lead to asthma and lung disease.", "For instance, some cities have more cars than others.", "For instance, polluted air helps people breathe more easily.", "For instance, health is very important."),
 ("Learning a foreign language can improve career prospects.", "For example, international companies often prefer to hire staff who speak English.", "For example, French is spoken in many African countries.", "For example, employers rarely care about language skills.", "For example, careers are a big part of life."),
 ("Social media can harm teenagers' mental health.", "For example, constantly comparing themselves with influencers can make teenagers feel inadequate.", "For example, many social media apps were created in the United States.", "For example, social media always makes teenagers feel confident.", "For example, mental health is a serious issue."),
 ("Working from home can save employees money.", "For example, remote workers do not need to pay for petrol or bus fares.", "For example, many people work in offices with large windows.", "For example, remote workers spend more on travel than office workers.", "For example, money is useful."),
 ("Tourism can help protect local culture.", "For example, income from tourists can pay for the repair of historic temples.", "For example, many tourists travel by plane.", "For example, tourists usually destroy all historic sites.", "For example, culture is different in every country."),
 ("Public transport can reduce traffic congestion.", "For example, one bus can carry as many passengers as forty cars.", "For example, some buses have air conditioning.", "For example, more buses always cause more traffic jams.", "For example, transport is part of modern life."),
 ("Regular exercise can reduce stress.", "For instance, a short run after work can help people relax and sleep better.", "For instance, running shoes come in many sizes.", "For instance, exercise always makes people more anxious.", "For instance, stress is common."),
 ("Recycling can save natural resources.", "For example, recycling paper means that fewer trees need to be cut down.", "For example, recycling bins are often blue or green.", "For example, recycling uses more trees than making new paper.", "For example, nature is beautiful."),
 ("Part-time jobs can teach students useful skills.", "For example, students who work in cafés learn how to communicate with customers.", "For example, many cafés sell cakes and sandwiches.", "For example, part-time jobs never teach students anything.", "For example, skills are useful."),
 ("Smartphones can distract students in class.", "For example, students may check social media notifications instead of listening to the teacher.", "For example, smartphones have become thinner in recent years.", "For example, smartphones help students focus on every lesson.", "For example, students are young people."),
 ("Studying abroad can make students more independent.", "For example, students living abroad must manage their own budget and cook their own meals.", "For example, many foreign universities have beautiful campuses.", "For example, students abroad rely on their parents for everything.", "For example, independence is a good quality."),
 ("Green spaces can improve residents' physical health.", "For example, parks give people a safe place to walk, run and play sport.", "For example, some parks have statues of famous people.", "For example, parks make it harder for people to exercise.", "For example, health matters to everyone."),
 ("Electric cars can reduce air pollution in cities.", "For example, unlike petrol cars, they release no exhaust fumes on city streets.", "For example, electric cars are often sold online.", "For example, electric cars produce more exhaust fumes than petrol cars.", "For example, cars are everywhere."),
 ("Online learning can reduce the cost of education.", "For example, students do not need to pay for travel or accommodation near a university.", "For example, many online teachers use headphones.", "For example, online students must pay extra for daily travel to campus.", "For example, education is valuable."),
 ("Volunteering can help young people build their CV.", "For example, organising a charity event shows employers that a candidate can plan and lead a team.", "For example, many charities have colourful logos.", "For example, employers usually ignore volunteer experience.", "For example, young people are the future."),
 ("Living in the countryside can reduce stress.", "For example, rural areas are quieter, with less traffic noise than city centres.", "For example, many villages have small markets on Sundays.", "For example, rural areas are much noisier than city centres.", "For example, stress is part of life."),
 ("Reading books can widen people's vocabulary.", "For example, readers often meet new words and learn their meaning from the context.", "For example, some books have beautiful covers.", "For example, books use fewer words than everyday conversation.", "For example, books are popular."),
]
EX = [
 ("Exercise 1", "Chọn câu lạc ý, không phục vụ câu chủ đề.",
  [(t, [x, a, b, c], f"<i>{x}</i> không liên quan đến ý chính của câu chủ đề. Ba câu còn lại đều triển khai đúng ý đó.") for t, x, a, b, c in EX1]),
 ("Exercise 2", "Chọn từ nối phù hợp nhất cho mỗi chỗ trống.",
  [(s, [c, w1, w2, w3], f"<i>{c}</i> thể hiện đúng quan hệ giữa hai câu: " + ("kết quả" if c in ("Therefore", "As a result", "Consequently") else "đối lập" if c in ("However", "Nevertheless", "On the other hand", "In contrast") else "ví dụ" if c in ("For example", "For instance") else "thêm ý") + ".") for s, c, w1, w2, w3 in EX2]),
 ("Exercise 3", "Chọn ví dụ phù hợp nhất cho mỗi ý.",
  [(i, [c, o, x, g], "Ví dụ đúng là một tình huống cụ thể chứng minh cho ý. Các câu còn lại lạc ý, mâu thuẫn với ý, hoặc quá chung chung.") for i, c, o, x, g in EX3]),
]
GAPS = ("Exercise 4", "Hoàn thành mỗi đoạn văn bằng các từ nối trong khung. Mỗi từ dùng một lần.", [
 (["although", "consequently", "example", "firstly", "however", "instance", "means", "result", "secondly", "such"],
  "<b>The Benefits of Public Libraries</b><br>Public libraries can support students' education and reduce their study costs. [[Firstly]], libraries provide a quiet place to study, which is important for students who live in small, crowded homes. For [[example]], many students prepare for exams in local libraries in the evenings. As a [[result]], they can concentrate better and achieve higher grades. [[Secondly]], libraries lend books and digital resources free of charge. Textbooks can be expensive; [[however]], library members can borrow them without paying anything. Libraries also offer free services, [[such]] as internet access and printing. This [[means]] that students from low-income families do not need to buy their own computers. [[Although]] some people believe that libraries are less useful in the internet age, many students still depend on them. For [[instance]], students without home Wi-Fi often use library computers to complete online assignments; [[consequently]], they do not fall behind their classmates."),
 (["addition", "because", "contrast", "firstly", "instance", "moreover", "result", "therefore", "which", "while"],
  "<b>Buying Second-hand Goods</b><br>Many people choose to buy second-hand goods mainly because of the lower cost and the benefits for the environment. [[Firstly]], used products are usually much cheaper than new ones. For [[instance]], a second-hand laptop can cost half the price of a new model. [[Therefore]], families on a limited budget can still buy the items they need. In [[addition]], buying used goods reduces waste. When people buy a second-hand sofa, the old one does not end up in a landfill. [[Moreover]], fewer new products need to be manufactured, [[which]] saves energy and raw materials. In [[contrast]], making new furniture requires cutting down trees and transporting materials over long distances. [[While]] some buyers worry about the quality of used items, many online platforms now protect them [[because]] they offer refunds for faulty products. As a [[result]], second-hand shopping has become safer and more popular."),
])
Q5 = ["Firstly, online shopping saves customers time.", "Firstly, big cities offer more job opportunities.", "Fast food is often unhealthy.",
      "Secondly, working from home can save employees money.", "Learning a foreign language can improve career prospects.", "Firstly, public transport can reduce traffic congestion.",
      "Social media can harm teenagers' mental health.", "Secondly, tourism can help protect local culture.", "Regular exercise can reduce stress.",
      "Recycling can save natural resources.", "Part-time jobs can teach students useful skills.", "Smartphones can distract students in class.",
      "Studying abroad can make students more independent.", "Green spaces can improve residents' physical health.", "Electric cars can reduce air pollution in cities.",
      "Online learning can reduce the cost of education.", "Volunteering can help young people build their CV.", "Living in the countryside can reduce stress.",
      "Reading books can widen people's vocabulary.", "Secondly, cycling to work can reduce carbon emissions."]

EXS = shuffle(EX, 20261211)
prac = render_mc(*EXS[0]) + render_mc(*EXS[1]) + render_mc(*EXS[2]) + render_gap(*GAPS)
total = sum(len(e[2]) for e in EXS)
items5 = "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(q)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, q in enumerate(Q5))
wr, wjs = writing("gg_ps_", "Paragraph Structure", "Exercise 5", "Triển khai ý", "Exercise 6", "Viết đoạn văn", items5,
  '<p>Viết hai câu triển khai cho mỗi ý dưới đây: một câu giải thích hoặc đưa ví dụ, và một câu nêu kết quả. Dùng từ nối phù hợp.</p><div class="note"><p><b>Ví dụ:</b> Cycling is a form of regular exercise. → <b>For example</b>, cycling for thirty minutes a day can strengthen the heart. <b>As a result</b>, regular cyclists have a lower risk of heart disease.</p></div>',
  '<p>Viết một đoạn thân bài 120–150 từ trả lời câu hỏi dưới đây. Đoạn văn gồm một câu chủ đề có trọng tâm nêu hai ý A và B. Mỗi ý được giải thích, có ví dụ và kết quả. Dùng từ nối phù hợp. Không cần câu tóm tắt ở cuối đoạn.</p>',
  '<div class="box">Why do many people choose to live in the countryside rather than in big cities?</div>')
prac += wr
lead = ("Một <b class='k'>đoạn thân bài</b> (<i>body paragraph</i>) tốt trong IELTS Writing Task 2 bắt đầu bằng câu chủ đề, sau đó triển khai từng ý bằng <b class='k'>giải thích</b>, <b class='k'>ví dụ</b> và <b class='k'>kết quả</b>, "
        "với các <b class='k'>từ nối</b> (<i>cohesive devices</i>) phù hợp. Cấu trúc này giúp đoạn văn mạch lạc và đầy đủ, điều mà hai tiêu chí <i>Task Response</i> và <i>Coherence and Cohesion</i> đánh giá cao.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("Paragraph Structure", "Cấu trúc đoạn văn", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q5), "sentences + 1 paragraph; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
