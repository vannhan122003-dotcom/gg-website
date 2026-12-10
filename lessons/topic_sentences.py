#!/usr/bin/env python3
"""PRIVATE preview of «Topic Sentences and Concluding Sentences · Câu chủ đề và câu kết đoạn» (Vietnamese style, 09/12/2026).
Source: Mr. Nhan's lessons Writing Focused Topic Sentences (Core D 29/11/2026, Pre M 24/10/2026), Paragraph Structure (Pre M 07/10/2026),
GG Foundation Unit 18 (concluding sentences). No pictures in those lessons."""
import html, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from topic_sentences_vi import VI_TS
VI.update(VI_TS)
OUT = os.path.join(D, "preview", "topic-sentences.html")

def fig(src, alt, cap): return f'<figure style="margin:14px auto 6px;max-width:620px;text-align:center"><img src="{src}" alt="{alt}" style="width:100%;height:auto"><figcaption style="font-size:14.5px;color:#4b5c57;margin-top:6px">{cap}</figcaption></figure>'
def tc(topic, ctrl): return f'<span class="cl ind">{topic}</span> <span class="cl dep">{ctrl}</span>'
def tscs(*pairs):
    return '<ul class="ex">' + "".join(f'<li><b>Topic sentence:</b> {a}{tv(a)}<b>Concluding sentence:</b> {b}{tv(b)}</li>' for a, b in pairs) + "</ul>"
def paras(*ps):
    return '<ul class="ex">' + "".join(f'<li>{tc_ts(ts)} {body}{tv(ts + " " + body)}</li>' for ts, body in ps) + "</ul>"
def exv(*items): return '<ul class="ex">' + "".join(f"<li>{i}{tv(i)}</li>" for i in items) + "</ul>"
def tc_ts(s): return f'<span class="cl ind">{s}</span>'
def tc_cs(s): return f'<span class="cl dep">{s}</span>'

S = []
# ---------------- A ----------------
S.append(("A", "Topic Sentences", "Câu chủ đề", f"""
<p><b>Câu chủ đề</b> (<i>topic sentence</i>) là câu đầu tiên của một đoạn thân bài. Câu chủ đề nêu <b>một ý chính duy nhất</b> của đoạn văn, và mọi câu phía sau đều phải phục vụ ý đó. Nếu xóa hết phần còn lại của đoạn văn, chỉ đọc câu chủ đề, người đọc vẫn phải biết đoạn văn nói về điều gì.</p>
{fig("ts-hamburger.png", "Paragraph structure as a hamburger: topic sentence, supporting sentences, concluding sentence", "Cấu trúc đoạn văn giống một chiếc bánh hamburger: câu chủ đề là lớp bánh trên, các câu triển khai là phần nhân, câu kết đoạn là lớp bánh dưới. Trong IELTS Writing Task 2, lớp bánh dưới của đoạn thân bài có thể bỏ trống (xem Phần C).")}
{h3("Topic and controlling idea", "Chủ đề và ý kiểm soát")}
<p>Một câu chủ đề tốt gồm hai phần: <b>chủ đề</b> (<i>topic</i>), tức là đoạn văn nói về cái gì, và <b>ý kiểm soát</b> (<i>controlling idea</i>), tức là người viết sẽ nói gì về chủ đề đó. Ý kiểm soát quyết định nội dung của các câu triển khai phía sau.</p>
<p class="legend">{tc_ts("xanh")} = chủ đề (<i>topic</i>) · {tc_cs("cam")} = ý kiểm soát (<i>controlling idea</i>)</p>
{exv(tc("Online learning", "offers flexibility and lower costs."), tc("Tourism", "brings both economic and cultural benefits to local communities."), tc("Working from home", "can lead to social isolation and difficulty separating work from family life."), tc("Air pollution in big cities", "is increasing mainly because of heavy traffic and industrial emissions."))}
{h3("Not too general, not too detailed", "Không quá chung chung, không quá chi tiết")}
<p>Câu chủ đề quá chung chung (<i>too general</i>) không cho người đọc biết đoạn văn sẽ triển khai điều gì. Câu chủ đề quá chi tiết (<i>too detailed</i>) đã nói hết những chi tiết lẽ ra phải nằm trong các câu triển khai, nên đoạn văn không còn gì để phát triển.</p>
{xo(("Technology has changed the world. <span class='vi'>(quá chung chung)</span>", "Technology has changed how people communicate and find information."),
    ("Education is important. <span class='vi'>(quá chung chung)</span>", "Education gives students equal chances in life."),
    ("Pollution is a big problem in today's world. <span class='vi'>(quá chung chung)</span>", "Air pollution in urban areas is increasing because of heavy traffic and industrial emissions."),
    ("The government should spend more money on healthcare and education in rural areas because people there often lack proper hospitals, schools and trained professionals. <span class='vi'>(quá chi tiết)</span>", "More government spending can improve hospitals and schools in rural areas."),
    ("Many teenagers today face peer pressure, academic stress and social media addiction, which affect their mental health and personal development. <span class='vi'>(quá chi tiết)</span>", "Many teenagers suffer from mental health problems because of school pressure and social media."))}
{h3("An idea to develop, not a simple fact", "Một ý cần triển khai, không phải một sự thật đơn giản")}
<p>Câu chủ đề nên là một nhận định, quan điểm hoặc đánh giá có thể giải thích bằng lý do và ví dụ. Một sự thật đơn giản (<i>fact</i>) không cần triển khai, nên không thể làm câu chủ đề.</p>
{xo(("Many people keep dogs as pets.", "Although pets can benefit people's health in some ways, they can also spread certain diseases to humans."),
    ("Many cities have metro systems.", "A metro system can reduce traffic congestion in large cities."),
    ("Many students study abroad every year.", "Studying abroad helps students become more independent and improve their language skills."))}
"""))

# ---------------- B ----------------
S.append(("B", "Focused Topic Sentences", "Câu chủ đề có trọng tâm", f"""
<p>Trong IELTS Writing Task 2, câu chủ đề tốt nhất là <b>câu chủ đề có trọng tâm</b> (<i>focused topic sentence</i>): câu nêu rõ hai ý A và B mà đoạn văn sẽ triển khai. Người đọc biết ngay đoạn văn sẽ nói gì, và người viết cũng không bị lạc đề.</p>
{h3("Three levels of focus", "Ba mức độ trọng tâm")}
<p><b>Câu hỏi:</b> <i>Many young people are moving from the countryside to big cities. What are the reasons?</i></p>
{table(["Level · Mức độ", "Topic sentence · Câu chủ đề", "Nhận xét"], [
 ["General · Chung chung", "There are some reasons why young people move to cities.", "Chỉ cho biết mục đích, chưa có ý nào."],
 ["Numbered · Nêu số lượng", "There are two main reasons why young people move to cities.", "Người đọc biết có bao nhiêu ý, nhưng chưa biết đó là những ý gì."],
 ["Focused · Có trọng tâm", "Young people move to cities mainly because of <b>career prospects</b> and <b>educational opportunities</b>.", "Người đọc biết chính xác đoạn văn sẽ triển khai hai ý A và B."]])}
<p>Một số câu chủ đề có trọng tâm khác:</p>
{xo(("There are several reasons why students study abroad.", "Many students study abroad mainly because of <b>better educational opportunities</b> and <b>career prospects</b>."),
    ("Working from home has two main disadvantages.", "Working from home can lead to <b>social isolation</b> and <b>difficulty separating work from family life</b>."),
    ("Cities should create more green spaces for some reasons.", "Green spaces can improve <b>residents' physical health</b> and <b>reduce stress</b>."))}
{h3("Step 1: Find ideas through the final results", "Bước 1: Tìm ý qua kết quả cuối cùng")}
{pic("ts-four-areas.png", "Money, health and education", "Hầu hết các vấn đề cuối cùng đều ảnh hưởng đến một trong bốn lĩnh vực sau. Hãy tự đặt câu hỏi cho từng lĩnh vực để tìm ý, rồi chọn hai lĩnh vực làm ý A và ý B.")}
{table(["Area · Lĩnh vực", "Câu hỏi tự đặt"], [
 ["Money · Tiền bạc", "Vấn đề này có làm tốn tiền, tiết kiệm tiền hay kiếm ra tiền không?"],
 ["Health · Sức khỏe", "Vấn đề này có ảnh hưởng đến cơ thể không?"],
 ["Well-being · Tinh thần", "Vấn đề này có ảnh hưởng đến niềm vui, căng thẳng hay các mối quan hệ không?"],
 ["Sustainable development · Phát triển bền vững", "Vấn đề này có ảnh hưởng đến môi trường hay các thế hệ tương lai không?"]])}
{ex("<b>Why should governments invest in public transport?</b><br>Money: people spend less on fuel and car costs → <b>lower travel costs</b><br>Health: fewer cars mean cleaner air → <b>reduced air pollution</b><br>Well-being: less time stuck in traffic → <b>less stress</b><br>Sustainable development: less petrol is burned → <b>environmental protection</b><br>→ Investing in public transport can bring <b>financial benefits</b> and <b>environmental protection</b>." + tv("Investing in public transport can bring financial benefits and environmental protection."),
    "<b>Why are more people working from home?</b><br>Money: no bus fares or petrol → <b>cost savings</b><br>Well-being: more time with family → <b>a better work-life balance</b><br>→ More people are working from home mainly because of <b>cost savings</b> and <b>a better work-life balance</b>." + tv("More people are working from home mainly because of cost savings and a better work-life balance."),
    "<b>Why should children play sport at school?</b><br>Health: regular exercise keeps the body fit → <b>physical health</b><br>Well-being: playing in teams helps children make friends → <b>social skills</b><br>→ Playing sport can improve children's <b>physical health</b> and <b>social skills</b>." + tv("Playing sport can improve children's physical health and social skills."))}
{h3("Step 2: Turn ideas into noun phrases", "Bước 2: Chuyển ý thành cụm danh từ")}
<p>Người học thường viết ý dưới dạng một mệnh đề đầy đủ. Hãy chuyển mỗi ý thành <b>cụm danh từ</b> (<i>noun phrase</i>), rồi gộp các ý cụ thể vào một cụm danh từ khái quát. Cụm danh từ khái quát được đặt trong câu chủ đề; các ý cụ thể trở thành câu triển khai.</p>
{table(["Idea · Ý", "Specific noun phrase · Cụm danh từ cụ thể", "General noun phrase · Cụm danh từ khái quát"], [
 ["people spend less on petrol", "lower travel costs", "financial benefits"],
 ["people earn more in cities", "higher salaries", "career prospects"],
 ["students sleep too little", "a lack of sleep", "health problems"],
 ["children talk less with their families", "weaker communication skills", "social development"],
 ["there are more universities in cities", "access to universities", "educational opportunities"]])}
<p>Một số cụm danh từ thường dùng theo chủ đề:</p>
{table(["Idea · Ý", "Noun phrase · Cụm danh từ"], [
 ["Many people sit for long hours and rarely exercise.", "a sedentary lifestyle"],
 ["Many people do not get enough sleep.", "a lack of sleep"],
 ["Classes have too many students.", "overcrowded classrooms"],
 ["University fees are very expensive.", "high tuition fees"],
 ["The prices of food, housing and transport keep rising.", "the rising cost of living"],
 ["Machines and robots now do jobs that people used to do.", "automation"],
 ["Parents do not have enough time to care for their children.", "a lack of parental attention"],
 ["False information spreads quickly on the internet.", "the spread of misinformation"],
 ["Roads are full of vehicles, especially at rush hour.", "traffic congestion"],
 ["Forests are cut down for farming and building.", "deforestation"],
 ["Houses and apartments in cities are very expensive.", "high housing prices"],
 ["It helps people get a better job or a promotion.", "career advancement"]])}
"""))

# ---------------- C ----------------
S.append(("C", "Concluding Sentences", "Câu kết đoạn", f"""
<p>Trong văn viết học thuật nói chung, <b>câu kết đoạn</b> (<i>concluding sentence</i>) là câu cuối của đoạn văn, dùng để nhắc lại hoặc tóm tắt ý chính. Tuy nhiên, bài IELTS Writing Task 2 đã có <b>đoạn kết</b> (<i>concluding paragraph</i>) để tóm tắt toàn bài. Vì vậy, đoạn thân bài <b>không bắt buộc</b> phải có câu kết đoạn.</p>
{h3("Do not summarise every body paragraph", "Không tóm tắt mọi đoạn thân bài")}
<p>Nếu đoạn thân bài 1, đoạn thân bài 2 và đoạn kết đều kết thúc bằng một câu tóm tắt như <i>In short, …</i> hoặc <i>Overall, …</i>, bài viết bị lặp ý và lãng phí số từ. Một câu kết đoạn không được phát triển hoặc liên kết tốt còn dễ đưa ra ý mới, hoặc chỉ chép lại câu chủ đề. Cách an toàn là kết thúc đoạn thân bài bằng <b>ý triển khai cuối cùng</b>, được giải thích hoặc minh họa đầy đủ.</p>
{xo(("Recorded lessons allow learners to study at their own pace. Overall, online learning offers flexibility and lower costs.", "Recorded lessons allow learners to study at their own pace, so they can review difficult parts as many times as they need."),
    ("When more people use buses and trains, fewer cars are on the roads. In short, public transport is good.", "When more people use buses and trains, fewer cars are on the roads; consequently, cities produce less air pollution."),
    ("Team sports require children to cooperate with their teammates. Overall, sport improves children's physical health and social skills.", "Team sports require children to cooperate with their teammates, which teaches them how to share responsibility and solve problems together."))}
{h3("If you write a final sentence, link it to the last idea", "Nếu viết câu cuối, hãy nối với ý triển khai cuối")}
<p>Nếu muốn viết thêm một câu cuối, câu đó phải nêu <b>kết quả hoặc hệ quả trực tiếp</b> của ý vừa triển khai, thường bắt đầu bằng <i>As a result, Therefore, Consequently</i> hoặc <i>This means that</i>. Câu cuối không được đưa ra ý mới, không quá chung chung và không chép lại câu chủ đề.</p>
<p><b>Câu chủ đề:</b> <i>Playing sport can improve children's physical health and social skills.</i><br><b>Ý triển khai cuối:</b> <i>In team sports, children must cooperate and communicate with their teammates.</i></p>
{xo(("Sports equipment is becoming more expensive. <span class='vi'>(ý mới)</span>", "As a result, they learn how to work with others, a skill they will need at school and at work."),
    ("Overall, playing sport can improve children's physical health and social skills. <span class='vi'>(chép lại câu chủ đề)</span>", "This means that children who play team sports often find it easier to make friends."),
    ("Sport is very important. <span class='vi'>(quá chung chung)</span>", "Therefore, team sports can help shy children become more confident in groups."))}
{note("<i>In conclusion, Overall</i> và <i>In short</i> nên dành cho đoạn kết của bài luận, không dùng ở cuối mỗi đoạn thân bài.")}
"""))

# ---------------- D ----------------
S.append(("D", "A Complete Body Paragraph", "Đoạn thân bài hoàn chỉnh", f"""
<p>Một đoạn thân bài hoàn chỉnh gồm một câu chủ đề có trọng tâm và các câu triển khai (<i>supporting sentences</i>) giải thích bằng lý do, ví dụ và kết quả. Các đoạn văn mẫu dưới đây không có câu tóm tắt ở cuối: đoạn văn kết thúc bằng ý triển khai cuối cùng, được phát triển đầy đủ.</p>
<p class="legend">{tc_ts("xanh")} = câu chủ đề (<i>topic sentence</i>)</p>
{h3("Example paragraphs", "Đoạn văn mẫu")}
{paras(("Technological advancements have created several problems that should not be ignored.",
        "One major problem is the growing dependence on digital devices, which can harm people's mental health. Moreover, many employees find it hard to switch off from work because they are always connected, and this can lead to stress and burnout. In addition, spending too much time on digital content can reduce face-to-face interaction and weaken relationships, which can leave people feeling lonely even when they are constantly online."),
       ("Investing in public transport can bring financial benefits and environmental protection.",
        "Firstly, cheap and reliable buses and trains allow people to spend less on fuel, parking and car repairs. For example, a monthly bus pass is often much cheaper than running a private car. Secondly, when more people use public transport, fewer cars are on the roads; consequently, cities produce less air pollution and fewer carbon emissions."),
       ("Online learning is becoming popular mainly because of its convenience and affordability.",
        "Students can watch lectures from anywhere, which saves a lot of travel time. Furthermore, recorded lessons allow learners to study at their own pace. In addition, online courses often cost much less than traditional degrees, so higher education becomes easier for low-income families to afford."))}
"""))

# ---------------- PRACTICE ----------------
EX1 = [  # question, focused, general, numbered, too detailed, A, B
 ("Why do many students choose to study abroad?", "Many students choose to study abroad mainly because of better educational opportunities and career prospects.", "Studying abroad is an interesting topic for many people.", "There are two main reasons why students choose to study abroad.", "Some students study abroad because a foreign university offers them a scholarship that pays half of their tuition fees.", "educational opportunities", "career prospects"),
 ("Why are more people working from home?", "More people are working from home mainly because of time savings and a better work-life balance.", "Working from home has become common nowadays.", "There are several reasons why more people work from home.", "Some employees work from home because their office is 20 kilometres away and the bus journey takes more than an hour.", "time savings", "a better work-life balance"),
 ("What are the disadvantages of children using smartphones?", "Using smartphones can lead to sleep problems and weaker communication skills in children.", "Smartphones are an important part of modern life.", "Children using smartphones has some disadvantages.", "Some children play games on their phones until midnight, so they feel tired in class the next morning.", "sleep problems", "weaker communication skills"),
 ("Why should cities create more parks and green spaces?", "Cities should create more green spaces mainly because they improve residents' physical health and reduce stress.", "Parks are places in cities.", "Cities should create more parks for two reasons.", "A new park with a running track and ten tennis courts would encourage residents to exercise every morning.", "physical health", "stress"),
 ("Why do many young people find it difficult to buy a home?", "Many young people cannot afford a home mainly because of high housing prices and low starting salaries.", "Buying a home is a big decision.", "There are a number of reasons why young people struggle to buy a home.", "An apartment in the city centre can cost more than twenty years of a young worker's salary.", "high housing prices", "low starting salaries"),
 ("Why do people move from the countryside to cities?", "People move to cities mainly because of career prospects and educational opportunities.", "Many people live in cities today.", "There are two main reasons why people move to cities.", "Some young people move to the city because a factory there offers them a job with free accommodation.", "career prospects", "educational opportunities"),
 ("What are the benefits of learning a foreign language?", "Learning a foreign language can improve career prospects and help people understand other cultures.", "Foreign languages are taught in many schools.", "Learning a foreign language has several benefits.", "Students who learn Korean can watch Korean films without subtitles and talk to Korean tourists.", "career prospects", "cultural understanding"),
 ("What are the causes of traffic congestion in big cities?", "Traffic congestion in big cities is mainly caused by population growth and a reliance on private vehicles.", "Traffic is a problem in many places.", "There are some causes of traffic congestion.", "During rush hour, thousands of motorbikes fill the main roads, and a five-kilometre journey can take an hour.", "population growth", "a reliance on private vehicles"),
 ("Why should governments invest in public transport?", "Investing in public transport can bring financial benefits and environmental protection.", "Public transport is a topic that many governments discuss.", "Governments should invest in public transport for several reasons.", "A new metro line with fourteen stations could carry thousands of passengers every hour.", "financial benefits", "environmental protection"),
 ("Why do many teenagers feel stressed?", "Many teenagers feel stressed mainly because of academic pressure and the overuse of social media.", "Teenagers have many feelings.", "There are two reasons why teenagers feel stressed.", "Some teenagers attend extra classes until 9 p.m. every day before the national exam.", "academic pressure", "the overuse of social media"),
 ("What are the advantages of online learning?", "Online learning offers flexibility and lower costs.", "Online learning is a modern way of studying.", "Online learning has some advantages.", "Students can watch recorded lectures at 2 a.m. and pause the video whenever they want.", "flexibility", "lower costs"),
 ("Why should children play sport at school?", "Playing sport can improve children's physical health and social skills.", "Sport is popular all over the world.", "Children should play sport at school for two reasons.", "In a football match, children run for an hour and must pass the ball to their teammates.", "physical health", "social skills"),
 ("What are the effects of tourism on local communities?", "Tourism brings both economic and cultural benefits to local communities.", "Tourism is a big industry.", "Tourism has several effects on local communities.", "Tourists who visit Hội An buy lanterns from local shops and take photos of the old houses.", "economic benefits", "cultural benefits"),
 ("Why do many people eat fast food?", "Many people eat fast food mainly because of its low price and convenience.", "Fast food is a type of food.", "There are a few reasons why people eat fast food.", "Some office workers buy a burger at lunch because the shop is next to their office and the food is ready in five minutes.", "low price", "convenience"),
 ("Why should people recycle more?", "Recycling can reduce plastic waste and save natural resources.", "Recycling is something people often talk about.", "People should recycle for several reasons.", "Families can put plastic bottles in a separate bin every morning before work.", "plastic waste", "natural resources"),
 ("Why do many elderly people feel lonely?", "Many elderly people feel lonely mainly because of living alone and limited contact with their families.", "Old age is a stage of life.", "There are some reasons why elderly people feel lonely.", "Some elderly people only see their grandchildren once a year during Tết.", "living alone", "limited contact with their families"),
 ("What are the benefits of reading books?", "Reading books can widen people's vocabulary and improve their concentration.", "Books have existed for a long time.", "Reading books has two main benefits.", "Some students who read novels in English write new words in a small notebook every evening.", "vocabulary", "concentration"),
 ("Why is air pollution increasing in big cities?", "Air pollution in big cities is increasing mainly because of heavy traffic and industrial emissions.", "Pollution is a big problem in today's world.", "Air pollution is increasing for several reasons.", "On some mornings, smoke from factories near the city turns the sky grey.", "heavy traffic", "industrial emissions"),
 ("Why should students have part-time jobs?", "Part-time jobs can give students financial independence and practical work experience.", "Many students have jobs.", "Students should have part-time jobs for a number of reasons.", "Some students work as waiters at weekends and earn enough money to pay their phone bills.", "financial independence", "practical work experience"),
 ("Why are electric vehicles becoming popular?", "Electric vehicles are becoming popular mainly because of lower running costs and environmental concerns.", "Vehicles are important in modern life.", "There are two reasons why electric vehicles are becoming popular.", "Some drivers charge their electric cars at home at night when electricity is cheaper.", "lower running costs", "environmental concerns"),
]
EX2 = [  # specific ideas -> general noun phrase
 ("lower travel costs, cheaper electricity bills", "financial benefits"), ("cleaner air, less plastic waste", "environmental protection"),
 ("higher salaries, faster promotion", "career prospects"), ("tiredness, headaches", "physical health problems"),
 ("less time with family, fewer family meals", "weaker family relationships"), ("learning about other cultures from tourists, foreign festivals", "cultural exchange"),
 ("rising crime rates, unsafe streets at night", "safety concerns"), ("free online courses, scholarships", "affordable education"),
 ("new roads, new hospitals", "infrastructure development"), ("stress from exams, too much homework", "academic pressure"),
 ("sitting for long hours, little exercise", "a sedentary lifestyle"), ("skipping meals, eating junk food", "poor eating habits"),
 ("forty students in one class, not enough desks", "overcrowded classrooms"), ("rising food prices, expensive rent", "the rising cost of living"),
 ("robots in factories, self-service checkouts", "automation"), ("violent videos, unsuitable websites", "exposure to harmful content"),
 ("fake news, false health advice online", "the spread of misinformation"), ("stolen passwords, misused personal data", "privacy concerns"),
 ("burning forests for farmland, illegal logging", "deforestation"), ("light sentences, few police patrols", "weak law enforcement"),
]
EX3 = [  # topic sentence, last supporting sentence, linked final sentence (correct), new idea, too general, contradiction
 ("Online learning offers flexibility and lower costs.", "In addition, online courses often cost much less than traditional degrees.", "As a result, higher education becomes more affordable for students from low-income families.", "Many online teachers also work in traditional schools.", "Education is very important for everyone.", "Therefore, online learning is too expensive for most students."),
 ("Playing sport can improve children's physical health and social skills.", "In team sports, children must cooperate and communicate with their teammates.", "As a result, they learn how to work with others, a skill they will need at school and at work.", "Football is a popular sport in many countries.", "Children are the future of every country.", "As a result, sport makes children lonelier."),
 ("Tourism brings both economic and cultural benefits to local communities.", "Tourists spend money in local shops, restaurants and hotels.", "This income creates jobs for local residents and helps small businesses grow.", "Many tourists prefer to travel by plane.", "Travelling is fun.", "Therefore, tourism harms the local economy."),
 ("Working from home can lead to social isolation and difficulty separating work from family life.", "Many remote workers check emails late at night because their office is also their home.", "Over time, this can leave them little time to rest and increase their stress levels.", "Many companies now use video-calling software.", "Work is a big part of life.", "Therefore, working from home makes it easier to separate work from family life."),
 ("Investing in public transport can bring financial benefits and environmental protection.", "When more people use buses and trains, fewer cars are on the roads.", "Consequently, cities produce less air pollution and fewer carbon emissions.", "Some buses in the city are painted green.", "Transport has changed a lot over time.", "Therefore, air pollution in the city increases."),
 ("Many young people cannot afford a home mainly because of high housing prices and low starting salaries.", "Most graduates earn a modest salary in their first years of work.", "Therefore, saving enough money for a deposit can take many years.", "Some young people prefer to live with their friends.", "Houses come in many different sizes.", "As a result, young people can easily buy a home."),
 ("Cities should create more green spaces mainly because they improve residents' physical health and reduce stress.", "Spending time in a park after work can help people relax.", "This is especially important for office workers who spend most of the day indoors.", "Some parks sell ice cream and drinks.", "Cities are very big places.", "As a result, park visitors feel more stressed."),
 ("Many teenagers feel stressed mainly because of academic pressure and the overuse of social media.", "Many teenagers compare their lives with the perfect images they see online.", "As a result, they may feel that they are never good enough.", "Some teenagers enjoy playing the guitar.", "Life is difficult for everyone.", "Therefore, social media makes teenagers more confident."),
 ("Learning a foreign language can improve career prospects and help people understand other cultures.", "Many international companies prefer to hire staff who speak more than one language.", "Therefore, people who speak a second language often have a wider range of job opportunities.", "English is spoken in many countries.", "Languages are interesting.", "As a result, foreign languages are useless for job seekers."),
 ("Air pollution in big cities is increasing mainly because of heavy traffic and industrial emissions.", "The number of cars and motorbikes on city roads is rising.", "These vehicles release more exhaust fumes, which make the air dirtier.", "Many people enjoy fresh air in the countryside.", "The environment is important.", "Therefore, the air in cities is becoming cleaner."),
 ("Many people eat fast food mainly because of its low price and convenience.", "Busy office workers often have only a short lunch break.", "Fast food is ready in minutes, so it allows them to eat quickly and return to work.", "Some fast food restaurants are open all night.", "Food is necessary for life.", "Therefore, office workers have plenty of time for lunch."),
 ("Recycling can reduce plastic waste and save natural resources.", "When plastic bottles are recycled, they can be made into new products.", "As a result, less plastic ends up in landfills and oceans.", "Some recycling bins are blue.", "The Earth is our home.", "As a result, recycling creates more plastic waste."),
 ("Part-time jobs can give students financial independence and practical work experience.", "Students who work as shop assistants learn how to deal with customers.", "These communication skills can help them in their future careers.", "Some students prefer to study in the library.", "Money is important.", "Therefore, part-time jobs make students more dependent on their parents."),
 ("Reading books can widen people's vocabulary and improve their concentration.", "Following a long story requires readers to focus for a long time.", "Regular readers therefore often find it easier to concentrate on other tasks.", "Some books have beautiful covers.", "Knowledge is power.", "As a result, reading makes it harder to concentrate."),
 ("Electric vehicles are becoming popular mainly because of lower running costs and environmental concerns.", "Charging an electric car usually costs less than filling a car with petrol.", "Over several years, drivers can save a considerable amount of money.", "Some electric cars are red.", "Cars have a long history.", "Therefore, electric vehicles are more expensive to run."),
 ("Many elderly people feel lonely mainly because of living alone and limited contact with their families.", "Many adult children move to big cities for work.", "As a result, their parents may only see them a few times a year.", "Some elderly people enjoy gardening.", "Everyone grows old.", "Therefore, elderly parents see their children every day."),
 ("Many students choose to study abroad mainly because of better educational opportunities and career prospects.", "Employers often value graduates with international experience.", "Therefore, studying abroad can help students find better jobs after graduation.", "Some students find foreign food too spicy.", "Students are young people.", "As a result, studying abroad reduces students' chances of finding good jobs."),
 ("Traffic congestion in big cities is mainly caused by population growth and a reliance on private vehicles.", "Most residents travel by car or motorbike, even for short journeys.", "Consequently, the roads become crowded, especially at rush hour.", "Some drivers listen to music in their cars.", "Roads are everywhere.", "Therefore, the roads are almost empty at rush hour."),
 ("Using smartphones can lead to sleep problems and weaker communication skills in children.", "Many children use their phones in bed late at night.", "The light from the screen can make it harder for them to fall asleep.", "Some smartphones have very large screens.", "Technology is part of modern life.", "Therefore, smartphones help children sleep better."),
 ("More people are working from home mainly because of time savings and a better work-life balance.", "Without a daily commute, employees can save one or two hours every day.", "They can spend this extra time with their families or on their hobbies.", "Some offices have free coffee.", "Work is important.", "Therefore, working from home wastes time."),
]
rng = random.Random(20261210)
gen = [g for _, g in EX2]
ex2 = []
for spec, g in EX2:
    near = [set(x) for x in (("the spread of misinformation", "exposure to harmful content"), ("privacy concerns", "safety concerns"), ("weak law enforcement", "safety concerns"),
            ("a sedentary lifestyle", "physical health problems"), ("poor eating habits", "physical health problems"), ("financial benefits", "affordable education"),
            ("academic pressure", "overcrowded classrooms"), ("environmental protection", "deforestation"))]
    wrong = rng.sample([x for x in gen if x != g and {x, g} not in near], 3)   # no option that could also be right
    ex2.append((f"{spec} → ______", [g] + wrong, f"<i>{g}</i> là cụm danh từ khái quát bao gồm các ý cụ thể: <i>{spec}</i>."))
EX = [
 ("Exercise 1", "Chọn câu chủ đề có trọng tâm nhất cho mỗi câu hỏi.",
  [(q, [f, g, n, d], f"Câu đúng nêu rõ hai ý sẽ được triển khai: <i>{a}</i> và <i>{b}</i>. Các câu còn lại quá chung chung, chỉ nêu số lượng ý, hoặc quá chi tiết.") for q, f, g, n, d, a, b in EX1]),
 ("Exercise 2", "Chọn cụm danh từ khái quát phù hợp với các ý cụ thể.", ex2),
 ("Exercise 3", "Chọn câu phù hợp nhất để kết thúc mỗi đoạn thân bài. Câu được chọn phải nối tiếp ý triển khai cuối cùng.",
  [(f"{t} … {l} ______", [c, n, g, x], "Câu đúng nêu kết quả hoặc giải thích thêm cho ý triển khai cuối cùng. Các câu còn lại đưa ra ý mới, quá chung chung hoặc mâu thuẫn với ý trước đó.") for t, l, c, n, g, x in EX3]),
]
GAPS = ("Exercise 4", "Hoàn thành mỗi đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["mainly", "benefits", "health", "firstly", "example", "secondly", "stress", "important", "result", "future"],
  "<b>Green Spaces in Cities</b><br>Cities should create more green spaces [[mainly]] because of their [[benefits]] for residents' physical and mental [[health]]. [[Firstly]], parks give people a safe place to walk, run and play sport. For [[example]], many residents use local parks for morning exercise. [[Secondly]], spending time in nature can help people relax and reduce [[stress]] after work. This is especially [[important]] for office workers who spend most of the day indoors. Trees also absorb some air pollution; as a [[result]], the air can become cleaner for residents and for [[future]] generations."),
 (["opportunities", "prospects", "addition", "skills", "because", "employers", "instance", "moreover", "which", "careers"],
  "<b>Studying Abroad</b><br>Many students choose to study abroad mainly because of better educational [[opportunities]] and career [[prospects]]. Universities in some countries offer modern facilities and a wide range of courses. In [[addition]], students can improve their language [[skills]] by living in a foreign country. Graduates with international experience often find good jobs [[because]] many [[employers]] value their independence and communication skills. For [[instance]], international companies often look for staff who can work with people from different cultures. [[Moreover]], these graduates have often built a network of international contacts, [[which]] can open doors to new opportunities in their [[careers]]."),
])
Q5 = ["Why do many people shop online?", "What are the benefits of living in the countryside?", "Why should schools teach students how to cook?",
      "What are the disadvantages of living in a big city?", "Why do many people keep pets?", "Why should governments ban single-use plastic?",
      "Why do young people spend a lot of time on social media?", "Why should companies allow flexible working hours?", "What are the effects of video games on children?",
      "Why do some people prefer to rent a home rather than buy one?", "Why should people eat less meat?", "What are the benefits of volunteering?",
      "Why is obesity increasing among children?", "Why should university education be free?", "What are the disadvantages of tourism?",
      "Why do some students drop out of school?", "Why should cities build more cycle lanes?", "What are the advantages of studying in groups?",
      "Why do many people use public transport?", "Why do many young people want to start their own business?"]

EXS = shuffle(EX, 20261210)
prac = render_mc(*EXS[0]) + render_mc(*EXS[1]) + render_mc(*EXS[2]) + render_gap(*GAPS)
total = sum(len(e[2]) for e in EXS)
items5 = "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(q)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, q in enumerate(Q5))
wr, wjs = writing("gg_ts_", "Topic Sentences and Concluding Sentences", "Exercise 5", "Viết câu chủ đề", "Exercise 6", "Viết đoạn văn", items5,
  '<p>Viết một câu chủ đề có trọng tâm cho mỗi câu hỏi dưới đây. Câu chủ đề phải nêu rõ hai ý A và B.</p><div class="note"><p><b>Ví dụ:</b> Why do many people eat fast food? → Many people eat fast food mainly because of <b>its low price</b> and <b>convenience</b>.</p></div>',
  '<p>Viết một đoạn thân bài 120–150 từ trả lời câu hỏi dưới đây. Đoạn văn gồm một câu chủ đề có trọng tâm và các câu triển khai có lý do, ví dụ và kết quả. Không cần câu tóm tắt ở cuối đoạn.</p>',
  '<div class="box">Why are more and more people choosing to work from home?</div>')
prac += wr
lead = ("<b class='k'>Câu chủ đề</b> (<i>topic sentence</i>) là câu mở đầu mỗi đoạn thân bài trong IELTS Writing, cho người đọc biết đoạn văn sẽ triển khai ý gì. "
        "Một câu chủ đề <b class='k'>có trọng tâm</b> (<i>focused</i>) giúp đoạn văn rõ ràng, mạch lạc và bám sát câu hỏi, điều mà tiêu chí <i>Coherence and Cohesion</i> đánh giá cao. "
        "Bài học cũng giải thích khi nào cần và khi nào không cần <b class='k'>câu kết đoạn</b> (<i>concluding sentence</i>) trong một bài luận IELTS.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("Topic Sentences and Concluding Sentences", "Câu chủ đề và câu kết đoạn", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q5), "sentences + 1 paragraph; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
