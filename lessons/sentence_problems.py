#!/usr/bin/env python3
"""Builds the PRIVATE preview of «Sentence Problems · Các lỗi về câu» (static HTML).
Source: Mr. Nhan's older lessons (3 SENTENCE PROBLEMS; Pre J 13/07/2026; Pre M 10/10/2026), rewritten and checked.
Pictures from those lessons: sp-choppy.png (chopping), sp-stringy.png (tangled string), sp-fragment.jpg (missing puzzle piece)."""
import html, os, random, re
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "preview", "sentence-problems.html")
import sys; sys.path.insert(0, D)
from lesson_kit import tv, VI, shuffle, render_mc, render_gap, mc_js, writing, bad_items, page
from sp_vi import VI_SP, WHY_SP
VI.update(VI_SP)   # Vietnamese line under each CORRECT example (rule 09/12/2026); exercises stay English

def vi(t): return f' <span class="vi">({t})</span>'
def ind(t): return f'<span class="cl ind">{t}</span>'
def ex(*items):   # translate correct sentences; a line that only shows an error (✗, no →) is not translated
    return '<ul class="ex">' + "".join(f"<li>{i}{'' if i.startswith(chr(60) + 'span class=' + chr(39) + 'x' + chr(39)) and '→' not in i else tv(i)}</li>" for i in items) + "</ul>"
def xo(*pairs):
    """pairs of (wrong, right). Right may contain <b> around the fix."""
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}<br><span class="o">✓</span> {r}{tv(r)}</li>' for w, r in pairs) + "</ul>"
def box(t): return f'<div class="box">{t}</div>'
def note(t, items=None): return f'<div class="note"><p>{t}</p>{ex(*items) if items else ""}</div>'
def pic(src, alt, text): return f'<div class="ev sp"><img src="{src}" alt="{alt}"><p>{text}</p></div>'
MISS = '<span class="r">‸</span>'; RC = '<span class="r">,</span>'

S = []
# ---------------- A. FRAGMENTS ----------------
S.append(("A", "Sentence Fragments", "Câu thiếu thành phần", f"""
{pic("sp-fragment.jpg", "A missing puzzle piece", "Một câu hoàn chỉnh cần có <b>chủ ngữ</b> (<i>subject</i>), <b>động từ đầy đủ</b> (<i>full verb</i>) và <b>một ý trọn vẹn</b>. <b>Câu thiếu thành phần</b> (<i>sentence fragment</i>) chỉ là một phần của câu nhưng lại được viết hoa đầu câu và kết thúc bằng dấu chấm như một câu hoàn chỉnh. Giống như bức tranh ghép thiếu một mảnh, nó khiến người đọc phải chờ phần còn lại.")}
<h3>Missing subject <span class="vi">· Thiếu chủ ngữ</span></h3>
<p>Câu có động từ nhưng không có người hoặc vật thực hiện hành động. Cần thêm chủ ngữ.</p>
{xo(("Increases the risk of heart disease.", "<b>Fast food</b> increases the risk of heart disease."),
    ("Provides free meals for all students.", "<b>The school</b> provides free meals for all students."),
    ("Was built to reduce traffic in the city centre.", "<b>The new bridge</b> was built to reduce traffic in the city centre."))}
<h3>Missing verb <span class="vi">· Thiếu động từ</span></h3>
<p>Câu có chủ ngữ nhưng không có động từ đầy đủ. Dạng <i>V-ing</i> đứng một mình không phải là động từ đầy đủ. Cần thêm động từ hoặc hoàn chỉnh động từ.</p>
{xo(("Many young people moving to big cities.", "Many young people <b>are moving</b> to big cities."),
    ("Doing exercise regularly and having a balanced diet.", "Doing exercise regularly and having a balanced diet <b>are</b> essential for good health."),
    ("The rapid growth of online shopping in recent years.", "The rapid growth of online shopping in recent years <b>has changed</b> the way people buy goods."))}
<h3>A dependent clause standing alone <span class="vi">· Mệnh đề phụ thuộc đứng một mình</span></h3>
<p>Mệnh đề bắt đầu bằng các từ như <i>because, although, when, who</i> hoặc <i>which</i> không thể đứng một mình, dù có chủ ngữ và động từ. Cần nối nó với một mệnh đề độc lập (<i>independent clause</i>).</p>
{xo(("Because some students work part-time while studying full-time.", "<b>Because</b> some students work part-time while studying full-time, they often feel tired in class."),
    ("Although many people want to protect the environment.", "<b>Although</b> many people want to protect the environment, they do not always change their daily habits."),
    ("Students who did not have the opportunity to go to university.", "Students <b>who</b> did not have the opportunity to go to university can still learn new skills online."),
    ("Many teenagers spend hours on their phones. Which affects their sleep.", "Many teenagers spend hours on their phones<b>, which</b> affects their sleep."))}
"""))

# ---------------- B. RUN-ONS + COMMA SPLICES ----------------
fix = [
 ("dùng dấu chấm tách thành hai câu", ["Many students live far from school<b>. They</b> travel by bus every day.", "Fuel prices are rising<b>. More</b> people are switching to public transport.", "The population is growing quickly<b>. The</b> demand for housing is rising."]),
 ("dấu phẩy + liên từ kết hợp", ["Many students live far from school<b>, so</b> they travel by bus every day.", "Fuel prices are rising<b>, so</b> more people are switching to public transport.", "The population is growing quickly<b>, and</b> the demand for housing is rising."]),
 ("dấu chấm phẩy", ["Many students live far from school<b>;</b> they travel by bus every day.", "Fuel prices are rising<b>;</b> more people are switching to public transport.", "The population is growing quickly<b>;</b> the demand for housing is rising."]),
 ("dấu chấm phẩy + trạng từ liên kết + dấu phẩy", ["Many students live far from school<b>; therefore,</b> they travel by bus every day.", "Fuel prices are rising<b>; as a result,</b> more people are switching to public transport.", "The population is growing quickly<b>; consequently,</b> the demand for housing is rising."]),
 ("liên từ phụ thuộc, tạo câu phức", ["<b>Because</b> many students live far from school, they travel by bus every day.", "<b>As</b> fuel prices are rising, more people are switching to public transport.", "<b>Because</b> the population is growing quickly, the demand for housing is rising."]),
]
fixrows = "".join(f"<tr><td>{m}</td><td>{ex(*e)}</td></tr>" for m, e in fix)
S.append(("B", "Run-on Sentences and Comma Splices", "Câu dính liền và lỗi nối câu bằng dấu phẩy", f"""
<p>Cả hai lỗi xảy ra khi người viết nối <b class="k">hai mệnh đề độc lập</b> (<i>independent clauses</i>) sai cách. Mỗi mệnh đề độc lập có thể tự đứng thành một câu, vì vậy hai mệnh đề cần được nối đúng cách.</p>
<h3>Run-on sentences <span class="vi">· Câu dính liền</span></h3>
<p><b>Câu dính liền</b> (<i>run-on sentence</i>) đặt hai mệnh đề độc lập cạnh nhau mà <b>không có dấu câu và không có từ nối</b>.</p>
{ex("<span class='x'>✗</span> " + ind("Many students live far from school") + MISS + " " + ind("they travel by bus every day."),
    "<span class='x'>✗</span> " + ind("Fuel prices are rising") + MISS + " " + ind("more people are switching to public transport."),
    "<span class='x'>✗</span> " + ind("The population is growing quickly") + MISS + " " + ind("the demand for housing is rising."))}
<h3>Comma splices <span class="vi">· Lỗi nối câu bằng dấu phẩy</span></h3>
<p><b>Lỗi nối câu bằng dấu phẩy</b> (<i>comma splice</i>) là nối hai mệnh đề độc lập <b>chỉ bằng một dấu phẩy</b>. Riêng dấu phẩy không đủ mạnh để nối hai mệnh đề độc lập.</p>
{ex("<span class='x'>✗</span> " + ind("Many students live far from school") + RC + " " + ind("they travel by bus every day."),
    "<span class='x'>✗</span> " + ind("Fuel prices are rising") + RC + " " + ind("more people are switching to public transport."),
    "<span class='x'>✗</span> " + ind("The population is growing quickly") + RC + " " + ind("the demand for housing is rising."))}
{note("Các từ như <i>however, therefore</i> và <i>as a result</i> là trạng từ liên kết (<i>conjunctive adverbs</i>), không phải liên từ kết hợp (<i>coordinators</i>). Nếu chỉ có dấu phẩy đứng trước, câu vẫn mắc lỗi nối câu bằng dấu phẩy. Hãy dùng dấu chấm phẩy hoặc dấu chấm trước chúng.",
      ["<span class='x'>✗</span> Online shopping is convenient<span class='r'>,</span> however, it can lead to overspending. → <span class='o'>✓</span> Online shopping is convenient<b>; however,</b> it can lead to overspending.",
       "<span class='x'>✗</span> Fuel costs are high<span class='r'>,</span> therefore, many people use public transport. → <span class='o'>✓</span> Fuel costs are high<b>; therefore,</b> many people use public transport.",
       "<span class='x'>✗</span> The factory polluted the river<span class='r'>,</span> as a result, many fish died. → <span class='o'>✓</span> The factory polluted the river<b>. As a result,</b> many fish died."])}
<h3>Five ways to fix them <span class="vi">· Năm cách sửa lỗi</span></h3>
<p>Mỗi cách dưới đây sửa cùng ba câu trên. Hãy chọn cách thể hiện rõ nhất mối quan hệ giữa các ý.</p>
<table><tr><th>Cách sửa</th><th>Ví dụ</th></tr>{fixrows}</table>
{note("Dấu chấm là cách sửa đơn giản nhất, nhưng dùng quá nhiều dấu chấm sẽ khiến đoạn văn bị vụn (xem Phần A). Trong văn học thuật, từ nối thể hiện mối quan hệ giữa các ý thường là lựa chọn tốt hơn.")}
"""))

# ---------------- C. PARALLELISM ----------------
S.append(("C", "Faulty Parallelism", "Lỗi cấu trúc song song", f"""
<p><b>Cấu trúc song song</b> (<i>parallelism</i>) nghĩa là dùng <b class="k">cùng một dạng ngữ pháp</b> cho các ý có vai trò ngang nhau: danh từ với danh từ, động từ với động từ, tính từ với tính từ, <i>V-ing</i> với <i>V-ing</i>. Khi một thành phần có dạng khác, câu mắc lỗi cấu trúc song song.</p>
<h3>Items in a list <span class="vi">· Các thành phần trong một chuỗi liệt kê</span></h3>
{xo(("The government should focus on improving access to education, reducing dropout rates and to provide resources for teachers.", "The government should focus on improving access to education, reducing dropout rates and <b>providing</b> resources for teachers."),
    ("Cycling is cheap, healthy and it does not pollute the air.", "Cycling is cheap, healthy and <b>clean</b>."),
    ("The job requires patience, creativity and to work hard.", "The job requires patience, creativity and <b>hard work</b>."))}
<h3>Two items joined by <i>and</i>, <i>or</i> or <i>but</i> <span class="vi">· Hai thành phần nối bằng <i>and</i>, <i>or</i> hoặc <i>but</i></span></h3>
{xo(("Avoiding junk food and to exercise regularly are important habits.", "Avoiding junk food and <b>exercising</b> regularly are important habits."),
    ("Students can study at home or going to the library.", "Students can study at home or <b>go</b> to the library."),
    ("The new policy is not only expensive but also it is ineffective.", "The new policy is not only expensive but also <b>ineffective</b>."))}
<h3>Comparisons <span class="vi">· So sánh</span></h3>
<p>So sánh những sự vật cùng loại và cùng dạng ngữ pháp.</p>
{xo(("Travelling by train is safer than to travel by car.", "Travelling by train is safer than <b>travelling</b> by car."),
    ("Reading books is more useful than to watch television.", "Reading books is more useful than <b>watching</b> television."),
    ("Living in the city is more expensive than the countryside.", "Living in the city is more expensive than <b>living in</b> the countryside."))}
"""))

# ---------------- D. CHOPPY ----------------
S.append(("D", "Choppy Sentences", "Câu vụn", f"""
{pic("sp-choppy.png", "Chopping vegetables into small pieces", "<b>Lối viết vụn</b> (<i>choppy writing</i>) dùng <b>nhiều câu đơn ngắn liên tiếp</b>. Mỗi câu có thể đúng, nhưng các ý bị cắt thành từng mẩu nhỏ và người đọc không thấy chúng liên quan với nhau thế nào. Hãy kết hợp các câu có liên quan thành câu ghép (<i>compound sentence</i>) hoặc câu phức (<i>complex sentence</i>).")}
{note("Một câu ngắn có thể hiệu quả khi người viết muốn nhấn mạnh một ý. Vấn đề là một chuỗi dài các câu ngắn.", ["Despite countless warnings from doctors, news stories and magazine articles about the importance of a balanced diet, many people resist developing healthy eating habits. <b>Some people simply like junk food.</b>"])}
<h3>Combine with a coordinator or a conjunctive adverb <span class="vi">· Kết hợp bằng liên từ kết hợp hoặc trạng từ liên kết</span></h3>
{xo(("Cities offer many jobs. Housing there is expensive.", "Cities offer many jobs<b>, but</b> housing there is expensive."),
    ("Public transport is cheap. It reduces traffic.", "Public transport is cheap<b>; moreover,</b> it reduces traffic."),
    ("Fuel prices rose sharply. Many people started cycling to work.", "Fuel prices rose sharply<b>; as a result,</b> many people started cycling to work."))}
<h3>Combine with a subordinator or a relative pronoun <span class="vi">· Kết hợp bằng liên từ phụ thuộc hoặc đại từ quan hệ</span></h3>
<p>Đặt ý ít quan trọng hơn vào mệnh đề phụ thuộc (<i>dependent clause</i>).</p>
{xo(("Some students work part-time. They have less time to study.", "<b>Because</b> some students work part-time, they have less time to study."),
    ("Online courses are cheap. Many learners still prefer classroom lessons.", "<b>Although</b> online courses are cheap, many learners still prefer classroom lessons."),
    ("Many people live in cities. Cities are crowded and noisy.", "Many people live in cities<b>, which</b> are crowded and noisy."))}
<h3>Combine the shared parts <span class="vi">· Gộp các thành phần giống nhau</span></h3>
<p>Khi hai câu lặp lại cùng chủ ngữ, động từ hoặc tân ngữ, hãy viết thành một câu đơn có hai chủ ngữ, hai động từ hoặc hai tân ngữ.</p>
{xo(("Pollution harms wild animals. Climate change also harms them.", "Pollution <b>and</b> climate change harm wild animals."),
    ("Smartphones help students find information. They also help students communicate with teachers.", "Smartphones help students find information <b>and</b> communicate with teachers."),
    ("The city has many parks. It also has many museums.", "The city has many parks <b>and</b> museums."))}
<h3>A choppy paragraph and its revision <span class="vi">· Một đoạn văn vụn và bản sửa</span></h3>
{xo(("Wild animals are in danger. People cut down forests. Animals lose their homes. Some animals are hunted. Pollution harms them. Climate change also affects them. Governments must act. They can protect natural habitats. They can make stricter laws.",
     "Wild animals are in danger. <b>As</b> people cut down forests, many animals lose their homes. Some species are also hunted<b>, and</b> pollution <b>and</b> climate change harm them further. <b>Therefore,</b> governments must act by protecting natural habitats <b>and</b> introducing stricter laws."),
    ("Many people live in cities. Cities are crowded. They are noisy. Traffic is a big problem. The air is polluted. There are few green spaces. People feel stressed.",
     "Many people live in cities<b>, which</b> are crowded <b>and</b> noisy. Traffic is a big problem<b>, and</b> the air is polluted. <b>Because</b> there are few green spaces, many people feel stressed."),
    ("Education starts early. Children go to kindergarten. They learn basic skills. Then they go to primary school. They learn to read. They learn to write. Subjects get harder in secondary school.",
     "Education starts early<b>, when</b> children go to kindergarten to learn basic skills. In primary school, they learn to read <b>and</b> write. Subjects become harder in secondary school."))}
"""))

# ---------------- E. STRINGY ----------------
S.append(("E", "Stringy Sentences", "Câu dài lê thê", f"""
{pic("sp-stringy.png", "A tangled string", "<b>Câu dài lê thê</b> (<i>stringy sentence</i>) nối <b>quá nhiều mệnh đề bằng <i>and, but, so</i> hoặc <i>because</i></b>. Lỗi này thường xảy ra khi người viết viết như nói: câu cứ kéo dài như một sợi dây và ý chính bị lạc mất. Để sửa, hãy chia thành các câu ngắn hơn, hoặc dùng mệnh đề phụ thuộc (<i>subordination</i>) để cho thấy ý nào quan trọng nhất.")}
<h3>Divide the sentence <span class="vi">· Chia câu</span></h3>
{xo(("Tourism brings money to local communities, and it creates jobs, but it also damages natural areas, and it increases the cost of living, so some residents do not welcome tourists.",
     "Tourism brings money to local communities <b>and</b> creates jobs. <b>However,</b> it also damages natural areas <b>and</b> increases the cost of living. <b>As a result,</b> some residents do not welcome tourists."),
    ("The new metro line cost a lot of money, but many people use it every day, so there is less traffic in the city centre, and the air is cleaner, and people save time.",
     "The new metro line cost a lot of money<b>, but</b> many people use it every day. <b>As a result,</b> there is less traffic in the city centre. The air is <b>also</b> cleaner<b>, and</b> people save time."),
    ("Smartphones are useful, and students can find information quickly, but they also distract students, and many students check social media in class, so some schools ban them.",
     "Smartphones are useful <b>because</b> students can find information quickly. <b>However,</b> they also distract students, <b>and</b> many students check social media in class. <b>For this reason,</b> some schools ban them."))}
<h3>Use subordination <span class="vi">· Dùng mệnh đề phụ thuộc</span></h3>
{xo(("Many students attend classes all morning, and then they work all afternoon, and they also have to study at night, so they are usually exhausted by the weekend.",
     "<b>Because</b> many students attend classes all morning, work all afternoon <b>and</b> study at night, they are usually exhausted by the weekend."),
    ("Some people work from home, and they do not have to travel, so they save time and money, but they often feel lonely, and they miss their colleagues.",
     "People <b>who</b> work from home do not have to travel<b>, so</b> they save time and money. <b>However,</b> they often feel lonely <b>because</b> they miss their colleagues."),
    ("It rained heavily for three days, and the river rose quickly, and many houses were flooded, so thousands of families had to leave their homes.",
     "<b>When</b> the river rose after three days of heavy rain, it flooded many houses. <b>As a result,</b> thousands of families had to leave their homes."))}
"""))

# ---------------- PRACTICE (correct option listed FIRST; shuffled below) ----------------
EX = [
 ("Exercise 1", "Choose the correct sentence.", "Chọn câu đúng.", [
  ("", ["Because many students work part-time, they have less time to study.", "Because many students work part-time. They have less time to study.", "Many students work part-time, they have less time to study.", "Many students work part-time they have less time to study."], "A dependent clause + comma + independent clause. The others are a fragment, a comma splice and a run-on."),
  ("", ["Online shopping is convenient; however, it can lead to overspending.", "Online shopping is convenient, however, it can lead to overspending.", "Online shopping is convenient however it can lead to overspending.", "Online shopping is convenient. However, leading to overspending."], "Semicolon before <i>however</i>, comma after it. “However, leading to overspending.” is a fragment: it has no subject and no full verb."),
  ("", ["Doing exercise regularly is good for mental health.", "Doing exercise regularly and having a balanced diet.", "Doing exercise regularly, it is good for mental health.", "Doing exercise regularly is good for mental health, it reduces stress."], "The <i>-ing</i> phrase is the subject; <i>is</i> is the verb. The others are a fragment, a double subject and a comma splice."),
  ("", ["The new park is large, clean and safe.", "The new park is large, clean and it is safe.", "The new park is large, clean and safety.", "The new park is large, it is clean and safe."], "Three adjectives in parallel form."),
  ("", ["Many young people move to cities because they want better jobs.", "Many young people move to cities. Because they want better jobs.", "Many young people move to cities, they want better jobs.", "Many young people move to cities they want better jobs."], "The <i>because</i>-clause is joined to the independent clause."),
  ("", ["Teachers who give too much homework may cause stress for students.", "Teachers who give too much homework.", "Teachers give too much homework, students feel stressed.", "Teachers who give too much homework, they may cause stress for students."], "The relative clause describes <i>teachers</i>, and <i>may cause</i> is the main verb."),
  ("", ["Travelling by train is cheaper than travelling by plane.", "Travelling by train is cheaper than to travel by plane.", "To travel by train is cheaper than travelling by plane.", "Travelling by train. It is cheaper than travelling by plane."], "Both items in the comparison are <i>-ing</i> forms."),
  ("", ["The library opens early, so students often study there before class.", "The library opens early so, students often study there before class.", "The library opens early, students often study there before class.", "The library opens early students often study there before class."], "The comma comes before <i>so</i>, not after it."),
  ("", ["Plastic waste, which pollutes rivers and oceans, is a serious problem.", "Plastic waste, which pollutes rivers and oceans.", "Plastic waste pollutes rivers and oceans, it is a serious problem.", "Plastic waste which pollutes rivers and oceans, it is a serious problem."], "The <i>which</i>-clause is extra information, and <i>is</i> is the main verb."),
  ("", ["The government should build more schools and train more teachers.", "The government should build more schools and training more teachers.", "The government should build more schools, it should train more teachers.", "The government should build more schools. And training more teachers."], "Two base verbs after <i>should</i>: build … and train …"),
  ("", ["Although fast food is cheap, it is often unhealthy.", "Although fast food is cheap. It is often unhealthy.", "Although fast food is cheap, but it is often unhealthy.", "Fast food is cheap, it is often unhealthy."], "Use <i>although</i> or <i>but</i>, not both."),
  ("", ["Air pollution harms people's health; as a result, many cities now limit car use.", "Air pollution harms people's health, as a result, many cities now limit car use.", "Air pollution harms people's health as a result many cities now limit car use.", "Air pollution harms people's health; as a result, many cities now limiting car use."], "Semicolon before <i>as a result</i>, comma after it, and a full verb (<i>limit</i>) in the second clause."),
  ("", ["Smartphones help students find information and communicate with teachers.", "Smartphones help students find information and communicating with teachers.", "Smartphones help students find information, they help them communicate with teachers.", "Smartphones, which help students find information and communicate with teachers."], "Two parallel base verbs after <i>help students</i>."),
  ("", ["When the rainy season begins, many roads in the city flood.", "When the rainy season begins. Many roads in the city flood.", "The rainy season begins, many roads in the city flood.", "The rainy season begins many roads in the city flood."], "The <i>when</i>-clause comes first, so a comma follows it."),
  ("", ["Learning a foreign language improves memory and opens up job opportunities.", "Learning a foreign language improves memory, and opening up job opportunities.", "Learning a foreign language improves memory, it also opens up job opportunities.", "Learning a foreign language, which improves memory and opens up job opportunities."], "Two parallel verbs: improves … and opens …"),
  ("", ["Many people want to protect the environment, yet they do not always change their daily habits.", "Many people want to protect the environment, they do not always change their daily habits.", "Although many people want to protect the environment.", "Many people want to protect the environment they do not always change their daily habits."], "Comma + <i>yet</i> joins the two independent clauses."),
  ("", ["Cities need more green spaces; otherwise, air quality will continue to fall.", "Cities need more green spaces, otherwise, air quality will continue to fall.", "Cities need more green spaces otherwise air quality will continue to fall.", "Cities need more green spaces. Otherwise, air quality continuing to fall."], "Semicolon before <i>otherwise</i>, comma after it."),
  ("", ["The course is short, practical and affordable.", "The course is short, practical and it does not cost much.", "The course is short, practical and affordability.", "The course is short, it is practical and affordable."], "Three adjectives in parallel form."),
  ("", ["Students who sleep well concentrate better in class.", "Students who sleep well.", "Students who sleep well, they concentrate better in class.", "Students sleep well, they concentrate better in class."], "The subject is <i>students who sleep well</i>; the verb is <i>concentrate</i>."),
  ("", ["Reading books is more useful than watching television.", "Reading books is more useful than to watch television.", "To read books is more useful than watching television.", "Reading books, it is more useful than watching television."], "Both items in the comparison are <i>-ing</i> forms."),
 ]),
 ("Exercise 2", "Each sentence has a problem. Choose the best correction.", "Mỗi câu có một lỗi. Chọn cách sửa tốt nhất.", [
  ("Many families cannot afford healthy food, they buy cheap processed food instead.", ["Many families cannot afford healthy food, so they buy cheap processed food instead.", "Many families cannot afford healthy food, however, they buy cheap processed food instead.", "Many families cannot afford healthy food they buy cheap processed food instead.", "Because many families cannot afford healthy food, so they buy cheap processed food instead."], "Comma + <i>so</i> shows the result. Do not use <i>because</i> and <i>so</i> together."),
  ("Deforestation is a serious threat to wildlife it destroys natural habitats.", ["Deforestation is a serious threat to wildlife because it destroys natural habitats.", "Deforestation is a serious threat to wildlife, it destroys natural habitats.", "Deforestation is a serious threat to wildlife. Because it destroys natural habitats.", "Deforestation is a serious threat to wildlife, because of it destroys natural habitats."], "<i>Because</i> + clause joins the reason to the main idea. <i>Because of</i> is followed by a noun, not a clause."),
  ("Early childhood education programmes. They are essential for children's development.", ["Early childhood education programmes are essential for children's development.", "Early childhood education programmes, they are essential for children's development.", "Early childhood education programmes, which are essential for children's development.", "Early childhood education programmes being essential for children's development."], "The fragment becomes the subject, and <i>are</i> is the verb."),
  ("The council wants to reduce traffic, improve air quality and building more cycle lanes.", ["The council wants to reduce traffic, improve air quality and build more cycle lanes.", "The council wants reducing traffic, improve air quality and build more cycle lanes.", "The council wants to reduce traffic, improve air quality, it wants to build more cycle lanes.", "The council wants to reduce traffic, improving air quality and building more cycle lanes."], "Three base verbs after <i>wants to</i>: reduce, improve and build."),
  ("Homelessness is increasing, shelters are overcrowded.", ["Homelessness is increasing; as a result, shelters are overcrowded.", "Homelessness is increasing, as a result shelters are overcrowded.", "Homelessness is increasing as a result, shelters are overcrowded.", "Homelessness is increasing. As a result, shelters overcrowded."], "Semicolon + <i>as a result</i> + comma. “As a result, shelters overcrowded.” has no verb."),
  ("Cyberbullying on social media platforms. It causes serious psychological harm.", ["Cyberbullying on social media platforms causes serious psychological harm.", "Cyberbullying on social media platforms, it causes serious psychological harm.", "Cyberbullying, which happens on social media platforms.", "Cyberbullying on social media platforms causing serious psychological harm."], "One subject and one full verb: <i>causes</i>."),
  ("Climate change is a global problem it requires urgent international action.", ["Climate change is a global problem, so it requires urgent international action.", "Climate change is a global problem, it requires urgent international action.", "Climate change is a global problem. Requires urgent international action.", "Climate change is a global problem, therefore, it requires urgent international action."], "Comma + <i>so</i>. <i>Therefore</i> needs a semicolon or a full stop before it."),
  ("Although the city has a modern metro system. Traffic congestion remains severe.", ["Although the city has a modern metro system, traffic congestion remains severe.", "Although the city has a modern metro system, but traffic congestion remains severe.", "The city has a modern metro system, traffic congestion remains severe.", "Although the city has a modern metro system; traffic congestion remains severe."], "The <i>although</i>-clause comes first, so a comma (not a semicolon) follows it."),
  ("Regular exercise strengthens the heart, it also reduces stress.", ["Regular exercise strengthens the heart; it also reduces stress.", "Regular exercise strengthens the heart it also reduces stress.", "Regular exercise strengthens the heart, also it reduces stress.", "Regular exercise strengthens the heart. And also reducing stress."], "A semicolon can join two closely related independent clauses."),
  ("Students can borrow books from the library or buying them online.", ["Students can borrow books from the library or buy them online.", "Students can borrow books from the library or they buying them online.", "Students can borrow books from the library, they can buy them online.", "Students can borrow books from the library or to buying them online."], "Two base verbs after <i>can</i>: borrow … or buy …"),
  ("Many workers live in the suburbs. Because rents in the city centre are high.", ["Many workers live in the suburbs because rents in the city centre are high.", "Many workers live in the suburbs, rents in the city centre are high.", "Because rents in the city centre are high, so many workers live in the suburbs.", "Many workers live in the suburbs; because rents in the city centre are high."], "Join the <i>because</i>-clause to the independent clause. A semicolon cannot come before a dependent clause."),
  ("Tourism creates jobs, however, it can damage the environment.", ["Tourism creates jobs; however, it can damage the environment.", "Tourism creates jobs however it can damage the environment.", "Tourism creates jobs, however it can damage the environment.", "Although tourism creates jobs, however, it can damage the environment."], "Semicolon before <i>however</i>, comma after it."),
  ("The scientists who won the award. They have published many studies.", ["The scientists who won the award have published many studies.", "The scientists who won the award, they have published many studies.", "The scientists won the award, they have published many studies.", "The scientists, who won the award and have published many studies."], "The relative clause stays inside the subject; <i>have published</i> is the main verb."),
  ("Fast food is cheap and convenient, many people eat it every day.", ["Because fast food is cheap and convenient, many people eat it every day.", "Fast food is cheap and convenient many people eat it every day.", "Fast food is cheap and convenient, therefore many people eat it every day.", "Because fast food is cheap and convenient. Many people eat it every day."], "A <i>because</i>-clause + comma + independent clause."),
  ("Living in a big city is more exciting than the countryside.", ["Living in a big city is more exciting than living in the countryside.", "Living in a big city is more exciting than to live in the countryside.", "Living in a big city is more exciting, the countryside is quieter.", "To live in a big city is more exciting than living in the countryside."], "Compare an activity with an activity: living … than living …"),
  ("Online learning saves time, students do not need to travel to class.", ["Online learning saves time because students do not need to travel to class.", "Online learning saves time students do not need to travel to class.", "Online learning saves time, so students do not need to travel to class.", "Online learning saves time. Because students do not need to travel to class."], "Not travelling is the <b>reason</b>, so use <i>because</i>. <i>So</i> would show a result, which reverses the logic."),
  ("Governments should invest in public transport, it reduces traffic and pollution.", ["Governments should invest in public transport, which reduces traffic and pollution.", "Governments should invest in public transport it reduces traffic and pollution.", "Governments should invest in public transport, that reduces traffic and pollution.", "Governments should invest in public transport. Which reduces traffic and pollution."], "<i>Which</i> (not <i>that</i>) is used after a comma."),
  ("The report was clear, detailed and it was useful.", ["The report was clear, detailed and useful.", "The report was clear, detailed and usefulness.", "The report was clear, detailed, it was useful.", "The report was clear, detail and useful."], "Three adjectives: clear, detailed and useful."),
  ("Prices are rising quickly families struggle to pay their bills.", ["Prices are rising quickly, so families struggle to pay their bills.", "Prices are rising quickly, families struggle to pay their bills.", "Prices are rising quickly so, families struggle to pay their bills.", "As prices are rising quickly, so families struggle to pay their bills."], "Comma + <i>so</i>. Do not use <i>as</i> and <i>so</i> together."),
  ("When students sleep well. They concentrate better in class.", ["When students sleep well, they concentrate better in class.", "When students sleep well they concentrate, better in class.", "Students sleep well, they concentrate better in class.", "When students sleep well; they concentrate better in class."], "The <i>when</i>-clause + comma + independent clause."),
 ]),
 ("Exercise 3", "Choose the best way to combine or improve the sentences.", "Chọn cách kết hợp hoặc sửa câu tốt nhất.", [
  ("Some students work part-time. They have less time to study.", ["Because some students work part-time, they have less time to study.", "Although some students work part-time, they have less time to study.", "Some students work part-time, they have less time to study.", "Some students work part-time, so that they have less time to study."], "Working part-time is the reason. <i>Although</i> shows contrast, and <i>so that</i> shows purpose."),
  ("Online courses are cheap. Many learners still prefer classroom lessons.", ["Although online courses are cheap, many learners still prefer classroom lessons.", "Because online courses are cheap, many learners still prefer classroom lessons.", "Online courses are cheap, so many learners still prefer classroom lessons.", "Online courses are cheap; therefore, many learners still prefer classroom lessons."], "The second idea is unexpected (<i>still</i>), so it needs a contrast word."),
  ("Many people live in cities. Cities are crowded and noisy.", ["Many people live in cities, which are crowded and noisy.", "Many people live in cities, who are crowded and noisy.", "Many people live in cities, they are crowded and noisy.", "Many people live in cities which, are crowded and noisy."], "<i>Which</i> refers to things (cities); <i>who</i> refers to people."),
  ("Pollution harms wild animals. Climate change harms wild animals.", ["Pollution and climate change harm wild animals.", "Pollution and climate change harms wild animals.", "Pollution harms wild animals, climate change harms them.", "Pollution, which harms wild animals and climate change."], "Two subjects need a plural verb: <i>harm</i>."),
  ("Fuel prices rose sharply. Many people started cycling to work.", ["Fuel prices rose sharply; as a result, many people started cycling to work.", "Fuel prices rose sharply; however, many people started cycling to work.", "Fuel prices rose sharply; for example, many people started cycling to work.", "Fuel prices rose sharply, as a result, many people started cycling to work."], "Cycling to work is a result of high fuel prices."),
  ("The city has many parks. It also has many museums.", ["The city has many parks and museums.", "The city has many parks, it also has many museums.", "The city has many parks but museums.", "The city, which has many parks and museums."], "Two objects of <i>has</i>: parks and museums."),
  ("Cities offer many jobs. Housing there is expensive.", ["Cities offer many jobs, but housing there is expensive.", "Cities offer many jobs, or housing there is expensive.", "Cities offer many jobs, housing there is expensive.", "Because cities offer many jobs, but housing there is expensive."], "A good point and a bad point: comma + <i>but</i>."),
  ("Smartphones help students find information. They also help students communicate with teachers.", ["Smartphones help students find information and communicate with teachers.", "Smartphones help students find information and communicating with teachers.", "Smartphones help students find information, they also help students communicate with teachers.", "Smartphones help students find information or communicate with teachers."], "Both ideas are true, so use <i>and</i> with two base verbs. <i>Or</i> changes the meaning."),
  ("Students should start revising early. They may fail the exam.", ["Students should start revising early; otherwise, they may fail the exam.", "Students should start revising early; therefore, they may fail the exam.", "Students should start revising early; moreover, they may fail the exam.", "Students should start revising early, otherwise, they may fail the exam."], "<i>Otherwise</i> = if they do not start revising early."),
  ("The new bridge was opened last year. It has reduced travel time.", ["The new bridge, which was opened last year, has reduced travel time.", "The new bridge, that was opened last year, has reduced travel time.", "The new bridge was opened last year, it has reduced travel time.", "The new bridge which was opened last year, has reduced travel time."], "Extra information goes between two commas, with <i>which</i>."),
  ("Many students attend classes all morning, and they work all afternoon, and they study at night, so they are exhausted by the weekend.", ["Because many students attend classes all morning, work all afternoon and study at night, they are exhausted by the weekend.", "Many students attend classes all morning, work all afternoon and studying at night, so they are exhausted by the weekend.", "Although many students attend classes all morning, work all afternoon and study at night, they are exhausted by the weekend.", "Many students attend classes all morning, they work all afternoon, they study at night, they are exhausted by the weekend."], "One <i>because</i>-clause with three parallel verbs gives the reason; the main clause gives the result."),
  ("Tourism brings money to local communities, and it creates jobs, but it also damages natural areas, and it increases the cost of living.", ["Tourism brings money to local communities and creates jobs. However, it also damages natural areas and increases the cost of living.", "Tourism brings money to local communities and creates jobs; therefore, it also damages natural areas and increases the cost of living.", "Tourism brings money to local communities and creates jobs, however, it also damages natural areas and increases the cost of living.", "Tourism brings money to local communities and creating jobs. However, it also damages natural areas and increases the cost of living."], "Two sentences: benefits, then <i>However,</i> + problems."),
  ("Some people work from home, and they do not have to travel, so they save time, but they often feel lonely.", ["People who work from home do not have to travel, so they save time. However, they often feel lonely.", "People who work from home do not have to travel, so they save time, they often feel lonely.", "People who work from home do not have to travel; as a result, they save time; for example, they often feel lonely.", "People who work from home. They do not have to travel, so they save time; however, they often feel lonely."], "The others contain a comma splice, a wrong connector (<i>for example</i>) and a fragment."),
  ("The river rose quickly, and many houses were flooded, so many families had to leave their homes, and they stayed in schools.", ["When the river rose quickly, many houses were flooded. As a result, many families had to leave their homes and stay in schools.", "Although the river rose quickly, many houses were flooded. As a result, many families had to leave their homes and stay in schools.", "When the river rose quickly, many houses were flooded, many families had to leave their homes and stay in schools.", "When the river rose quickly. Many houses were flooded, so many families had to leave their homes and stay in schools."], "The others contain a wrong connector (<i>although</i>), a comma splice and a fragment."),
  ("Smartphones are useful, and students can find information quickly, but they distract students, so some schools ban them.", ["Smartphones are useful because students can find information quickly. However, they also distract students; for this reason, some schools ban them.", "Smartphones are useful because students can find information quickly, however, they also distract students; for this reason, some schools ban them.", "Smartphones are useful although students can find information quickly. However, they also distract students; for this reason, some schools ban them.", "Smartphones are useful because students can find information quickly. However, they also distract students; for example, some schools ban them."], "Banning phones is a result, so use <i>for this reason</i>, not <i>for example</i>."),
  ("Air pollution is a serious problem in many cities. It causes breathing problems.", ["Air pollution, which causes breathing problems, is a serious problem in many cities.", "Air pollution, who causes breathing problems, is a serious problem in many cities.", "Air pollution is a serious problem in many cities, it causes breathing problems.", "Air pollution which causes breathing problems. It is a serious problem in many cities."], "<i>Which</i> for things; the clause sits between two commas."),
  ("Some people prefer to live in the city. Others prefer to live in the countryside.", ["While some people prefer to live in the city, others prefer to live in the countryside.", "Because some people prefer to live in the city, others prefer to live in the countryside.", "Some people prefer to live in the city, others prefer to live in the countryside.", "Some people prefer to live in the city, so others prefer to live in the countryside."], "<i>While</i> compares two different groups."),
  ("The government raised taxes on cigarettes. It wanted fewer people to smoke.", ["The government raised taxes on cigarettes so that fewer people would smoke.", "The government raised taxes on cigarettes although it wanted fewer people to smoke.", "The government raised taxes on cigarettes, it wanted fewer people to smoke.", "The government raised taxes on cigarettes. So that fewer people would smoke."], "<i>So that</i> shows the purpose of the action."),
  ("Electric cars are quiet. They do not produce exhaust fumes.", ["Electric cars are quiet, and they do not produce exhaust fumes.", "Electric cars are quiet, but they do not produce exhaust fumes.", "Electric cars are quiet, they do not produce exhaust fumes.", "Electric cars are quiet, or they do not produce exhaust fumes."], "Two advantages: comma + <i>and</i>. There is no contrast, so <i>but</i> is wrong."),
  ("Doctors work long hours. Nurses work long hours.", ["Doctors and nurses work long hours.", "Doctors and nurses works long hours.", "Doctors work long hours, nurses work long hours.", "Doctors, who work long hours and nurses."], "Two subjects need a plural verb: <i>work</i>."),
 ]),
]
GAPS = [
 ("Exercise 4", "Complete each passage with the words in the box. Use each word once.", "Hoàn thành mỗi đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
  (["because", "where", "who", "and", "although", "for example", "therefore", "however", "if", "otherwise"],
   "<b>Community Gardens</b><br>Many cities are building community gardens [[because]] residents want more green space. A community garden is a shared piece of land [[where]] local people grow vegetables and flowers. People [[who]] take part often meet new neighbours [[and]] learn useful skills. [[Although]] the gardens are small, they can produce a surprising amount of fresh food. They also help the environment; [[for example]], plants absorb carbon dioxide and provide homes for insects. Community gardens need regular care; [[therefore]], most of them depend on volunteers. Some gardens close in winter; [[however]], others grow vegetables all year. [[If]] a garden is well organised, it can last for many years. City councils should support these projects; [[otherwise]], many of them may disappear."),
  (["so", "but", "which", "because", "although", "as a result", "in addition", "who", "while", "unless"],
   "<b>Plastic Waste</b><br>Plastic is cheap and light, [[so]] manufacturers use it to package many products. Most plastic is not biodegradable, [[but]] people often throw it away after one use. Much of this waste ends up in rivers, [[which]] carry it to the sea. Sea animals are at risk [[because]] they often mistake plastic for food. [[Although]] plastic is useful, it causes serious harm to the environment. Many countries now charge customers for plastic bags; [[as a result]], people use fewer of them. Some companies are developing new packaging materials; [[in addition]], scientists are studying better ways to recycle plastic. Shoppers [[who]] bring their own bags help to reduce waste. Individuals can carry reusable bags and bottles, [[while]] governments can support recycling programmes. Plastic pollution will continue to grow [[unless]] everyone takes action."),
 ]),
]

# section order (Mr. Nhan 09/12): choppy, stringy, run-on + comma splice, fragment, parallelism
ORDER = ["Choppy Sentences", "Stringy Sentences", "Run-on Sentences and Comma Splices", "Sentence Fragments", "Faulty Parallelism"]
S = [("ABCDE"[i],) + next(x for x in S if x[1] == n)[1:] for i, n in enumerate(ORDER)]
# ---------------- PRACTICE: shared kit (Vietnamese instructions + answer notes) ----------------
EXS = shuffle([(t, vn, [(st, o, WHY_SP[w]) for st, o, w in items]) for t, en, vn, items in EX], 20261209)
prac = "".join(render_mc(*e, stem_bad=True) for e in EXS) + "".join(render_gap(t, vn, ps) for t, en, vn, ps in GAPS)
total = sum(len(e[2]) for e in EXS)
ngaps = prac.count('class="gi"')

# ---------------- FREE WRITING (sent to Mr. Nhân via Zalo; keys kept so saved drafts survive) ----------------
FIX = [
 "Poverty remains a serious problem, many families struggle to make ends meet.",
 "Deforestation threatens biodiversity it destroys habitats and disrupts ecosystems.",
 "Free health check-ups for elderly people. They help doctors detect diseases early.",
 "The school wants to reduce class sizes, hire more teachers and improving its facilities.",
 "Because many young people cannot find jobs in rural areas.",
 "Social media connects people, it also spreads false information quickly.",
 "Many people know that exercise is important they still do not exercise regularly.",
 "Online shopping is convenient, however, it reduces sales in local shops.",
 "Students who use their phones in class.",
 "Cycling to work is healthier than to drive.",
 "Although the government built new roads. Traffic congestion is still a problem.",
 "The city is crowded. The city is noisy. The air is polluted.",
 "Water is a limited resource, people should not waste it.",
 "Many tourists visit the area every year, and they spend a lot of money, and local businesses grow, but the beaches become dirty.",
 "The new hospital, which opened last year.",
 "Renewable energy is clean, it is also becoming cheaper.",
 "Teenagers spend hours on social media this can affect their sleep.",
 "Parents should limit screen time, encourage outdoor play and reading books with their children.",
 "Air pollution is a serious problem. It harms people's health. It damages buildings.",
 "Learning a second language is difficult, it brings many benefits.",
]
PARA = ("Many people move to cities. They want better jobs. They want a good education. Cities are big they have more services. "
        "Some people like city life, others do not. Because it is busy and noisy. Life in the city moves fast, and people work long hours, "
        "and they rarely rest, so many of them feel stressed, but they stay because the pay is better.")
wr, wjs = writing("gg_sp_", "Sentence Problems", "Exercise 5", "Sửa câu", "Exercise 6", "Viết lại đoạn văn", bad_items(FIX, "ex5-"),
  '<p>Mỗi câu dưới đây có một lỗi: câu vụn, câu dài lê thê, câu dính liền, lỗi nối câu bằng dấu phẩy, câu thiếu thành phần hoặc lỗi cấu trúc song song. Hãy viết lại cho đúng.</p><div class="note"><p><b>Ví dụ:</b> <span class="bad">Fuel prices are high, many people use public transport.</span> → <b>Because</b> fuel prices are high, many people use public transport.</p></div>',
  '<p>Viết lại đoạn văn dưới đây. Sửa mọi lỗi về câu và kết hợp các câu ngắn để các ý liên kết rõ ràng.</p>',
  f'<div class="box bad">{PARA}</div>', kb="ex6")
prac += wr
lead = ("Năm lỗi thường làm câu văn học thuật kém đi: <b class='k'>câu vụn</b> (<i>choppy sentences</i>), <b class='k'>câu dài lê thê</b> (<i>stringy sentences</i>), "
        "<b class='k'>câu dính liền và lỗi nối câu bằng dấu phẩy</b> (<i>run-on sentences and comma splices</i>), <b class='k'>câu thiếu thành phần</b> (<i>sentence fragments</i>) "
        "và <b class='k'>lỗi cấu trúc song song</b> (<i>faulty parallelism</i>). Hai lỗi đầu là lỗi văn phong; ba lỗi sau là lỗi ngữ pháp. Trong IELTS Writing, các lỗi này "
        "có thể làm giảm điểm tiêu chí <i>Grammatical Range and Accuracy</i> và khiến ý khó theo dõi hơn.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("Sentence Problems", "Các lỗi về câu", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", ngaps, "gaps +", len(FIX), "sentences + 1 paragraph; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
