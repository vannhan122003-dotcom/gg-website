#!/usr/bin/env python3
"""PRIVATE preview of «The Conclusion · Kết bài» (Vietnamese style, 09/12/2026).
Source: Mr. Nhan's The Concluding Paragraph (Core D 23/01/2026, Core A 28/12/2025): the 2-sentence "evidence-based"
conclusion = restatement of the viewpoints (although Body 1, I believe Body 2) + a final comment (recommendation or
prediction). Mr. Nhan 09/12: the final comment is valuable if it nails everything, a disaster if it starts a new idea
or goes off topic."""
import html, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from conclusion_vi import VI_CO
VI.update(VI_CO)
OUT = os.path.join(D, "preview", "conclusion.html")

def blue(s): return f'<span class="cl ind">{s}</span>'
def orange(s): return f'<span class="cl dep">{s}</span>'
def exv(*items): return '<ul class="ex">' + "".join(f"<li>{i}{tv(i)}</li>" for i in items) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def pair(i, c): return f"<b>Introduction:</b> {i}<br><b>Conclusion:</b> {c}"

S = []
# ---------------- A ----------------
S.append(("A", "Restating the Viewpoints", "Nhắc lại các quan điểm", f"""
<p>Với nhiều học viên, <b>kết bài</b> (<i>conclusion</i>) là phần yếu nhất của bài luận, vì kết bài chỉ là mở bài được viết lại bằng từ khác. Một kết bài tốt không lặp lại mở bài mà <b>nhắc lại các quan điểm</b> dựa trên những gì hai đoạn thân bài đã chứng minh, rồi đưa ra một <b>câu bình luận cuối</b> (<i>final comment</i>) có sức nặng. Kết bài hai câu gồm:</p>
{table(["Sentence · Câu", "Nội dung", "Mẫu câu"], [
 ["1", "Nhắc lại các quan điểm: ý chính của thân bài 1 và thân bài 2, kèm quan điểm của người viết", "In conclusion, although [thân bài 1], I believe that [thân bài 2]."],
 ["2", "Câu bình luận cuối: một đề xuất hoặc dự đoán xuất phát từ cả hai ý trên", "Therefore, … should … so that …"]])}
<p class="legend">{blue("xanh")} = câu nhắc lại quan điểm · {orange("cam")} = câu bình luận cuối</p>
{h3("Sentence 1: although Body 1, I believe Body 2", "Câu 1: thân bài 1 với although, thân bài 2 với I believe")}
<p>Câu đầu tiên của kết bài nêu lại ngắn gọn quan điểm đối lập (thường là nội dung thân bài 1) trong mệnh đề <i>although</i>, sau đó khẳng định quan điểm của người viết (thường là nội dung thân bài 2). <i>In conclusion, To sum up</i> và <i>Overall</i> dùng ở đây, ở đầu đoạn kết, không dùng ở cuối các đoạn thân bài.</p>
{exv(blue("In conclusion, although the high cost of space travel is a concern when many people are in need, I believe that the scientific tools it provides are necessary for modern life."),
     blue("In conclusion, although the development of AI has caused concerns about job losses, I believe that it brings more advantages, such as higher efficiency and economic growth."),
     blue("To sum up, although using land for housing can reduce living costs, parks are still essential for people's health and the environment."))}
{h3("Restate, do not copy", "Nhắc lại, không sao chép")}
<p>Câu nhắc lại không chép nguyên câu luận đề của mở bài. Câu này tóm tắt những gì thân bài đã chứng minh, nên thường cụ thể hơn mở bài.</p>
<p><b>Mở bài:</b> <i>Nevertheless, I believe that working from home is better for most employees.</i></p>
{xo(("In conclusion, I believe that working from home is better for most employees." + lab("chép lại mở bài"), "In conclusion, although offices can help teamwork, I believe that working from home benefits most employees by saving commuting time and reducing stress."),
    ("In conclusion, as I said in the introduction, working from home is better." + lab("không có nội dung thân bài"), "To sum up, although face-to-face meetings are useful, I believe that remote work gives employees a healthier balance between work and family life."),
    ("In conclusion, working from home has advantages and disadvantages." + lab("không có quan điểm"), "Overall, although some teamwork may suffer, I believe that the time and money employees save make working from home the better choice."))}
{h3("Keep the same position", "Giữ nguyên quan điểm")}
<p>Quan điểm trong kết bài phải giống quan điểm trong mở bài và trong cả bài. Nếu kết bài đổi quan điểm hoặc trở nên lưỡng lự, giám khảo sẽ thấy bài viết thiếu nhất quán (<i>Task Response</i>).</p>
<p><b>Mở bài:</b> <i>Nonetheless, I agree with those who believe that social media helps people keep in contact with family and friends.</i></p>
{xo(("In conclusion, although social media helps people keep in contact, I believe that it is destroying real friendships." + lab("đổi quan điểm"), "In conclusion, although social media can reduce face-to-face contact, I believe that it helps people maintain their friendships over long distances."),
    ("In conclusion, it is hard to say whether social media is good or bad." + lab("lưỡng lự"), "To sum up, although some users spend less time meeting friends in person, I believe that social media keeps families and friends connected."),
    ("In conclusion, social media is good for some people and bad for others." + lab("không rõ quan điểm"), "Overall, although social media has some negative effects, I believe that its role in keeping people in contact is more important."))}
"""))

# ---------------- B ----------------
S.append(("B", "The Final Comment", "Câu bình luận cuối", f"""
<p>Câu bình luận cuối là câu cuối cùng giám khảo đọc. Câu này có giá trị khi nó <b>khép lại toàn bộ lập luận</b>: một đề xuất (<i>recommendation</i>) hoặc một dự đoán (<i>prediction</i>) xuất phát trực tiếp từ hai ý đã nhắc lại ở câu 1, và thường giải quyết được cả mối lo của quan điểm đối lập. Ngược lại, câu bình luận cuối sẽ là một thảm họa nếu đưa ra <b>ý mới</b>, <b>lạc đề</b> hoặc <b>phóng đại</b>, vì giám khảo kết thúc bài đọc bằng một ý chưa hề được chứng minh.</p>
{h3("A recommendation", "Một đề xuất")}
<p>Đề xuất thường dùng <i>Therefore, … should …</i> hoặc <i>For this reason, … should …</i>, kèm mục đích hoặc điều kiện (<i>so that, provided that, rather than</i>). Một đề xuất tốt dùng lại chính các ý trong câu 1.</p>
{exv(blue("In conclusion, although the high cost of space travel is a concern when many people are in need, I believe that the scientific tools it provides are necessary for modern life.") + " " + orange("Therefore, governments should invest in this technology, provided that it also helps to solve real problems on Earth."),
     blue("In conclusion, although the development of AI has caused concerns about job losses, I believe that it brings more advantages, such as higher efficiency and economic growth.") + " " + orange("Therefore, schools should teach students useful and flexible skills so that people can adapt to this technology instead of being replaced by it."),
     blue("To sum up, although using land for housing can reduce living costs, parks are still essential for people's health and the environment.") + " " + orange("For this reason, governments should build taller apartment blocks rather than destroy green spaces for housing."))}
<p>Ở cả ba ví dụ, câu bình luận cuối giải quyết mối lo của quan điểm đối lập (chi phí, việc làm, nhà ở) mà vẫn giữ quan điểm của người viết.</p>
{h3("A prediction", "Một dự đoán")}
<p>Dự đoán cho biết điều gì có thể xảy ra nếu đề xuất được thực hiện, hoặc không được thực hiện. Dùng <i>If …, … is likely to …</i> hoặc <i>… will …</i> và giữ giọng thận trọng (<i>likely, may, can</i>).</p>
{exv(blue("In conclusion, although new roads can reduce congestion in the short term, I believe that public transport is a more effective long-term solution.") + " " + orange("If governments invest in fast and affordable buses and trains, fewer people are likely to drive, and traffic jams will become less serious."),
     blue("In conclusion, although too much homework can cause stress, I believe that a small amount helps students review what they have learned.") + " " + orange("If schools set short and regular tasks, students are likely to remember their lessons better without feeling overloaded."),
     blue("To sum up, although tourism can damage local traditions, I believe that the money it brings helps communities protect their heritage.") + " " + orange("If this income is spent on traditional crafts and festivals, tourism may help local cultures survive rather than disappear."))}
{h3("Common mistakes", "Các lỗi thường gặp")}
<p><b>Câu 1:</b> <i>In conclusion, although the high cost of space travel is a concern when many people are in need, I believe that the scientific tools it provides are necessary for modern life.</i></p>
{xo(("Therefore, governments should also spend more money on the army." + lab("ý mới"), "Therefore, governments should continue to fund space research, provided that it also helps to solve real problems on Earth."),
    ("Therefore, more people should visit science museums at the weekend." + lab("lạc đề"), "For this reason, space agencies should share their technology with industries such as medicine and agriculture."),
    ("Therefore, space exploration will solve all of humanity's problems." + lab("phóng đại"), "If space research continues, it is likely to produce more technology that improves everyday life."),
    ("This is a very interesting topic for everyone to think about." + lab("quá chung chung"), "Therefore, governments should balance space spending with the urgent needs of their citizens."))}
{note("Nếu không chắc câu bình luận cuối có khép lại được lập luận, hãy dùng một đề xuất đơn giản dựa trên chính hai ý của câu 1. Một câu đúng và an toàn tốt hơn một câu ấn tượng nhưng lạc đề.")}
"""))

# ---------------- C ----------------
S.append(("C", "Matching the Introduction and the Conclusion", "Mở bài và kết bài tương ứng", f"""
<p>Mở bài và kết bài là hai đầu của cùng một lập luận. Mở bài nêu quan điểm; kết bài nhắc lại quan điểm đó bằng những gì thân bài đã chứng minh, rồi đưa ra câu bình luận cuối. Đọc riêng mở bài và kết bài, giám khảo vẫn phải thấy một quan điểm nhất quán.</p>
{h3("Example pairs", "Các cặp ví dụ")}
{exv(pair("As traffic congestion worsens in many large cities, some people believe that building more roads is the best solution. Nevertheless, I agree with those who believe that investing in public transport is more effective.",
          "In conclusion, although new roads can reduce congestion in the short term, I believe that public transport is a more effective long-term solution. Therefore, governments should invest in fast and affordable bus and train networks so that fewer people need to drive."),
     pair("As information is now available instantly online, some people think that studying history is a waste of time. However, I believe that history is essential for understanding the present.",
          "To sum up, although history may seem less practical in the digital age, it remains essential for understanding today's world. For this reason, schools should continue to teach history and link past events to current issues."),
     pair("Some people believe that children should be taught to be competitive. Nevertheless, I share the view that cooperation is a more important skill for their future.",
          "In conclusion, although competition can motivate children, I believe that cooperation is a more important skill for their future careers. Therefore, schools should use more group projects, while keeping some friendly competitions to motivate students."))}
"""))

# ---------------- PRACTICE ----------------
R1 = [  # stem (Body 1 / Body 2 = your view), correct, reversed position, new idea, no position
 ("online shopping can harm local shops", "online shopping benefits consumers",
  "In conclusion, although online shopping can hurt small local shops, I believe that consumers gain more from it.", "In conclusion, although online shopping benefits consumers, I believe that its harm to local shops is greater.", "In conclusion, I believe that online shopping creates too much packaging waste.", "In conclusion, online shopping has both advantages and disadvantages."),
 ("an office helps teamwork", "working from home is better for most employees",
  "In conclusion, although offices can support teamwork, I believe that most employees are better off working from home.", "In conclusion, although working from home suits most employees, I believe that offices are better because they help teamwork.", "In conclusion, I believe that companies should provide free lunches for their staff.", "In conclusion, there are many different opinions about working from home."),
 ("space exploration is very expensive", "space research brings useful technology",
  "In conclusion, although space exploration is expensive, I believe that the technology it produces makes it worthwhile.", "In conclusion, although space research produces useful technology, I believe that it is too expensive to be worthwhile.", "In conclusion, I believe that more people should become astronauts.", "In conclusion, space exploration is a complicated topic."),
 ("free university education is costly for taxpayers", "free university education gives poor students equal opportunities",
  "In conclusion, although free university education is costly for taxpayers, I believe that the equal opportunities it creates are worth the cost.", "In conclusion, although free university education creates equal opportunities, I believe that it is too costly for taxpayers.", "In conclusion, I believe that university students should live in dormitories.", "In conclusion, university education is important for everyone."),
 ("smartphones can distract children", "smartphones can support learning when their use is limited",
  "In conclusion, although smartphones can be a distraction, I believe that they help children learn if their use is limited.", "In conclusion, although smartphones can support learning, I believe that they distract children too much to be useful.", "In conclusion, I believe that smartphones should be made cheaper.", "In conclusion, smartphones have good and bad points."),
 ("tourism can damage local traditions", "tourism income helps communities protect their heritage",
  "In conclusion, although tourism can threaten local traditions, I believe that the income it brings helps communities preserve their heritage.", "In conclusion, although tourism helps communities protect their heritage, I believe that the damage to local traditions is more serious.", "In conclusion, I believe that airlines should offer cheaper tickets.", "In conclusion, tourism is a very popular activity nowadays."),
 ("new roads reduce congestion in the short term", "public transport is a better long-term solution",
  "In conclusion, although building roads can ease traffic for a while, I believe that public transport offers a better long-term solution.", "In conclusion, although public transport is effective in the long term, I believe that building new roads is the better solution.", "In conclusion, I believe that drivers should take more driving lessons.", "In conclusion, traffic is a problem in many cities."),
 ("too much homework can cause stress", "a small amount of homework helps students review",
  "In conclusion, although heavy homework loads can be stressful, I believe that a little homework helps students review their lessons.", "In conclusion, although homework helps students review their lessons, I believe that it causes too much stress and should be banned.", "In conclusion, I believe that schools should start later in the morning.", "In conclusion, homework is part of school life."),
 ("a tax on unhealthy food is unfair to low-income families", "the tax improves public health",
  "In conclusion, although taxing unhealthy food may hurt low-income families, I believe that the gains for public health matter more.", "In conclusion, although a tax on unhealthy food can improve public health, I believe that it is too unfair to low-income families.", "In conclusion, I believe that restaurants should use less plastic.", "In conclusion, food is necessary for everyone."),
 ("social media can reduce face-to-face contact", "social media helps people keep in contact",
  "In conclusion, although social media may reduce time spent together in person, I believe that it keeps friends connected across long distances.", "In conclusion, although social media helps people keep in contact, I believe that it is destroying real friendships.", "In conclusion, I believe that people should read more printed newspapers.", "In conclusion, social media is used by many people."),
 ("zoos limit animals' freedom", "well-managed zoos protect endangered species",
  "In conclusion, although zoos limit animals' freedom, I believe that well-managed zoos play an important role in protecting endangered species.", "In conclusion, although zoos protect endangered species, I believe that they should be closed because they limit animals' freedom.", "In conclusion, I believe that more people should keep pets at home.", "In conclusion, animals are an important part of nature."),
 ("families understand elderly relatives best", "the state should provide professional care",
  "In conclusion, although families often understand their elderly relatives best, I believe that the state should provide professional care for those who need it.", "In conclusion, although the state can provide professional care, I believe that only families should look after elderly people.", "In conclusion, I believe that young people should exercise more.", "In conclusion, the elderly are an important part of society."),
 ("competition motivates children", "cooperation is more important for their future",
  "In conclusion, although competition can push children to work harder, I believe that cooperation will matter more in their future working lives.", "In conclusion, although cooperation is useful in the workplace, I believe that competition is the more important skill.", "In conclusion, I believe that children should learn to play a musical instrument.", "In conclusion, children learn many skills at school."),
 ("history seems less practical in the digital age", "history helps people understand the present",
  "In conclusion, although history may appear less useful in a digital world, I believe that it remains the key to understanding the present.", "In conclusion, although history helps people understand the present, I believe that it is a waste of time in the digital age.", "In conclusion, I believe that schools should buy more computers.", "In conclusion, history is a subject taught in many schools."),
 ("social media spreads news quickly", "traditional news sources are more reliable",
  "In conclusion, although news travels faster on social media, I believe that newspapers and television remain more trustworthy.", "In conclusion, although traditional news sources are reliable, I believe that social media is the better way to stay informed.", "In conclusion, I believe that television programmes should have fewer advertisements.", "In conclusion, news is important in modern life."),
 ("science and technology lead to well-paid jobs", "students should choose their own subjects",
  "In conclusion, although science and technology can offer well-paid careers, I believe that students learn best when they choose their own subjects.", "In conclusion, although choosing their own subjects can motivate students, I believe that they should only study science and technology.", "In conclusion, I believe that teachers should receive higher salaries.", "In conclusion, every subject has its own value."),
 ("AI may replace some jobs", "AI brings more advantages",
  "In conclusion, although AI could take over some jobs, I believe that its benefits, such as greater efficiency and new kinds of work, are greater.", "In conclusion, although AI can create new kinds of work, I believe that its threat to jobs is more serious.", "In conclusion, I believe that robots should be used to clean houses.", "In conclusion, AI is a very modern technology."),
 ("housing reduces living costs", "parks are essential for health and the environment",
  "In conclusion, although more housing could lower living costs, I believe that green spaces are vital for residents' health and the environment.", "In conclusion, although parks are good for people's health, I believe that land should be used for housing instead.", "In conclusion, I believe that cities should build more shopping malls.", "In conclusion, land in cities is limited."),
 ("individuals can reduce their own plastic use", "only governments can act on a large scale",
  "In conclusion, although individuals can reduce their own plastic use, I believe that only government action can solve the problem on a large scale.", "In conclusion, although governments can act on a large scale, I believe that plastic waste is mainly the responsibility of individuals.", "In conclusion, I believe that people should eat less meat.", "In conclusion, plastic is used all over the world."),
 ("banning dangerous sports could prevent injuries", "adults should be free to choose",
  "In conclusion, although a ban on dangerous sports might prevent some injuries, I believe that adults have the right to choose their own activities.", "In conclusion, although adults value their freedom, I believe that governments should ban all dangerous sports.", "In conclusion, I believe that more stadiums should be built.", "In conclusion, sport is popular around the world."),
]
FC = [  # sentence 1, linked final comment (correct), new idea, off-topic, exaggerated / too general
 ("In conclusion, although too much homework can cause stress, I believe that a small amount helps students review what they have learned.",
  "Therefore, schools should set short, regular tasks rather than banning homework completely.", "Therefore, schools should also provide free lunches for all students.", "Therefore, students should spend their holidays abroad.", "Therefore, homework is the most important part of education."),
 ("In conclusion, although tourism can damage local traditions, I believe that the money it brings helps communities protect their heritage.",
  "Therefore, local authorities should use tourism income to support traditional crafts and festivals.", "Therefore, governments should also invest more in space research.", "Therefore, tourists should learn to swim before going to the beach.", "Therefore, tourism is the only way to save every culture in the world."),
 ("In conclusion, although smartphones can distract children, I believe that they can support learning when parents limit their use.",
  "Therefore, parents should set clear rules about when and for how long their children can use these devices.", "Therefore, governments should also ban fast food advertising.", "Therefore, children should drink more water every day.", "Therefore, smartphones are the best teachers for children."),
 ("In conclusion, although a tax on unhealthy food may seem unfair to low-income families, I believe that its benefits for public health are more important.",
  "Therefore, the money raised by this tax should be used to make fruit and vegetables cheaper for these families.", "Therefore, governments should also make university education free.", "Therefore, people should cook with their friends at the weekend.", "Therefore, all food should be taxed heavily."),
 ("In conclusion, although zoos limit animals' freedom, I believe that well-managed zoos play an important role in protecting endangered species.",
  "Therefore, governments should set strict standards for animal welfare so that zoos focus on conservation rather than entertainment.", "Therefore, schools should also teach students to cook.", "Therefore, families should visit the beach more often.", "Therefore, zoos will save every animal on the planet."),
 ("In conclusion, although social media can reduce face-to-face contact, I believe that it helps people maintain their friendships over long distances.",
  "Therefore, people should use these platforms to stay in touch, while still making time to meet their friends in person.", "Therefore, governments should also invest more in public libraries.", "Therefore, people should buy newer and faster laptops.", "Therefore, social media is the most important invention in history."),
 ("In conclusion, although families often understand their elderly relatives best, I believe that the state should provide professional care for those who need it.",
  "Therefore, governments should fund care services that work together with families rather than replacing them.", "Therefore, governments should also build more sports centres for teenagers.", "Therefore, people should travel more after they retire.", "Therefore, families should never be responsible for anything."),
 ("In conclusion, although history may seem less practical in the digital age, I believe that it is essential for understanding the present.",
  "Therefore, schools should continue to teach history and link past events to current issues.", "Therefore, schools should also replace textbooks with tablets.", "Therefore, people should visit their grandparents more often.", "Therefore, history is the only subject that students need."),
 ("In conclusion, although social media spreads news quickly, I believe that traditional news sources are more reliable.",
  "Therefore, people should check important stories with trusted newspapers or broadcasters before sharing them.", "Therefore, governments should also ban video games.", "Therefore, people should buy larger televisions.", "Therefore, everything on social media is false."),
 ("In conclusion, although individuals can reduce their own plastic use, I believe that only government action can solve the problem on a large scale.",
  "Therefore, governments should tax single-use plastic and support affordable alternatives.", "Therefore, governments should also reduce the working week to four days.", "Therefore, people should go to the beach more often.", "Therefore, all plastic products in the world must disappear immediately."),
 ("In conclusion, although banning dangerous sports could prevent some injuries, I believe that adults should be free to choose their own activities.",
  "Therefore, governments should focus on safety rules and training rather than banning these sports completely.", "Therefore, governments should also make public transport free.", "Therefore, people should watch more sport on television.", "Therefore, governments should never make any rules about sport."),
 ("In conclusion, although free university education is costly for taxpayers, I believe that the equal opportunities it creates are worth the cost.",
  "Therefore, governments should fund university places for students from low-income families first, so that public money is used where it is needed most.", "Therefore, universities should also build larger sports stadiums.", "Therefore, students should travel more during their holidays.", "Therefore, everyone in the world must go to university."),
 ("In conclusion, although online shopping can harm local shops, I believe that its benefits for consumers are greater.",
  "Therefore, local shops should also sell their products online so that they can compete in this market.", "Therefore, governments should also ban cars from city centres.", "Therefore, people should cook more meals at home.", "Therefore, all traditional shops will close in the next few years."),
 ("In conclusion, although offices can help teamwork, I believe that working from home is better for most employees.",
  "Therefore, companies should allow staff to work from home on most days and meet in the office for team projects.", "Therefore, governments should also build more hospitals.", "Therefore, employees should decorate their homes with plants.", "Therefore, all offices should be closed forever."),
 ("In conclusion, although science and technology can lead to well-paid jobs, I believe that students should be free to choose subjects that motivate them.",
  "Therefore, schools should offer a wide range of subjects, while giving students clear information about career prospects.", "Therefore, schools should also ban mobile phones in classrooms.", "Therefore, students should play more video games.", "Therefore, students should never study science."),
 ("In conclusion, although building more prisons may keep criminals off the streets, I believe that education programmes are more effective at reducing crime.",
  "Therefore, governments should fund education and job training in prisons so that fewer prisoners commit crimes again after release.", "Therefore, governments should also lower taxes on cars.", "Therefore, people should lock their doors at night.", "Therefore, crime will completely disappear in the future."),
 ("In conclusion, although printed books are pleasant to read, I believe that e-books are more practical for students.",
  "Therefore, schools should provide digital versions of textbooks, while keeping printed copies for students who prefer them.", "Therefore, schools should also offer more sports lessons.", "Therefore, people should buy bookshelves for their homes.", "Therefore, printed books will disappear completely within a few years."),
 ("In conclusion, although advertising can encourage people to buy things they do not need, I believe that it plays an important role in the economy.",
  "Therefore, governments should regulate misleading advertisements rather than restrict advertising as a whole.", "Therefore, governments should also build more public parks.", "Therefore, people should watch films at the cinema.", "Therefore, all advertisements are good for society."),
 ("In conclusion, although recycling requires effort from households, I believe that it is one of the simplest ways to protect the environment.",
  "Therefore, local councils should provide separate bins for every household so that recycling becomes quick and easy.", "Therefore, governments should also ban private jets.", "Therefore, people should paint their houses in bright colours.", "Therefore, recycling alone will stop climate change."),
 ("In conclusion, although keeping old buildings is expensive, I believe that historic architecture gives cities their identity.",
  "Therefore, governments should restore important historic buildings and use them as museums or public spaces so that they also earn income.", "Therefore, governments should also increase teachers' salaries.", "Therefore, people should take more photos on holiday.", "Therefore, no new buildings should ever be built in cities."),
]
EX = [
 ("Exercise 1", "Chọn câu nhắc lại quan điểm phù hợp nhất. Body 2 là quan điểm của người viết.",
  [(f"Body 1: {b1}. Body 2 (your view): {b2}.", [c, r, n, u], "Câu đúng nêu ý thân bài 1 trong mệnh đề <i>although</i> và khẳng định quan điểm của người viết (thân bài 2). Các câu còn lại đổi quan điểm, đưa ra ý mới, hoặc không nêu quan điểm.") for b1, b2, c, r, n, u in R1]),
 ("Exercise 2", "Chọn câu bình luận cuối phù hợp nhất để hoàn thành kết bài.",
  [(s1 + " ______", [c, n, o, g], "Câu đúng là đề xuất xuất phát trực tiếp từ hai ý trong câu 1. Các câu còn lại đưa ra ý mới, lạc đề, hoặc phóng đại.") for s1, c, n, o, g in FC]),
]
GAPS = ("Exercise 3", "Hoàn thành các cặp mở bài và kết bài bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["although", "as", "before", "believe", "conclusion", "effects", "nevertheless", "should", "so", "therefore"],
  "<b>Introduction:</b> [[As]] many employees feel exhausted by long working hours, some people argue that a four-day working week would harm business productivity. [[Nevertheless]], I share the view that it would benefit both workers and employers.<br>"
  "<b>Conclusion:</b> In [[conclusion]], [[although]] a shorter week may reduce working hours, I [[believe]] that well-rested employees are often more productive. [[Therefore]], companies [[should]] test a four-day week on a small scale [[so]] that they can measure its [[effects]] [[before]] introducing it for all staff."),
 (["as", "discourage", "however", "improve", "pleasant", "rather", "reason", "should", "sum", "while"],
  "<b>Introduction:</b> [[As]] air quality worsens in many city centres, some people believe that banning private cars would harm local businesses. [[However]], I believe that car-free city centres would benefit both residents and shops.<br>"
  "<b>Conclusion:</b> To [[sum]] up, [[while]] a ban on cars may [[discourage]] some shoppers at first, it would make city centres cleaner and more [[pleasant]] for everyone. For this [[reason]], local governments [[should]] introduce car-free zones gradually and [[improve]] public transport at the same time, [[rather]] than closing all roads at once."),
])
Q4 = ["In conclusion, although living in a big city can be expensive, I believe that the career opportunities it offers make it worthwhile.",
      "In conclusion, although video games can be addictive, I believe that some games can improve children's problem-solving skills.",
      "In conclusion, although electric cars are still expensive, I believe that they are essential for reducing carbon emissions.",
      "In conclusion, although exams can cause stress, I believe that they are a fair way to measure students' progress.",
      "In conclusion, although advertising helps businesses sell products, I believe that advertising aimed at children should be strictly limited.",
      "In conclusion, although studying abroad is expensive, I believe that the international experience it provides is worth the cost.",
      "In conclusion, although raising the retirement age may be unpopular, I believe that it is necessary as people live longer.",
      "In conclusion, although air travel supports the tourism industry, I believe that it should be taxed more heavily to protect the environment.",
      "In conclusion, although renting a home offers flexibility, I believe that owning a home provides greater long-term security.",
      "In conclusion, although robots can increase productivity, I believe that workers need support to move into new jobs.",
      "In conclusion, although online learning is convenient, I believe that classroom teaching remains important for young children.",
      "In conclusion, although part-time jobs take time away from studying, I believe that they give students valuable work experience.",
      "In conclusion, although public libraries are expensive to run, I believe that they still provide important services for low-income families.",
      "In conclusion, although cheap fashion makes clothes affordable, I believe that its environmental damage is too serious to ignore.",
      "In conclusion, although grandparents can provide loving childcare, I believe that professional nurseries offer better early education.",
      "In conclusion, although a university degree can lead to a good career, I believe that vocational training is an equally valuable path.",
      "In conclusion, although cycle lanes take space from cars, I believe that they make cities healthier and cleaner.",
      "In conclusion, although learning a foreign language early is useful, I believe that children should first develop strong skills in their native language.",
      "In conclusion, although volunteering takes time, I believe that it helps young people develop practical skills.",
      "In conclusion, although private healthcare reduces waiting times, I believe that governments should provide free basic healthcare for everyone."]

EXS = shuffle(EX, 20261213)
prac = render_mc(*EXS[0]) + render_mc(*EXS[1]) + render_gap(*GAPS)
total = sum(len(e[2]) for e in EXS)
items4 = "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(q)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, q in enumerate(Q4))
wr, wjs = writing("gg_co_", "The Conclusion", "Exercise 4", "Viết câu bình luận cuối", "Exercise 5", "Viết mở bài và kết bài", items4,
  '<p>Mỗi câu dưới đây là câu thứ nhất của một kết bài. Viết câu bình luận cuối: một đề xuất hoặc dự đoán xuất phát từ cả hai ý trong câu, không đưa ra ý mới.</p><div class="note"><p><b>Ví dụ:</b> In conclusion, although using land for housing can reduce living costs, parks are still essential for people\'s health and the environment. → <b>For this reason</b>, governments should build taller apartment blocks rather than destroy green spaces for housing.</p></div>',
  '<p>Viết một mở bài hai câu và một kết bài hai câu cho mỗi đề bài dưới đây. Quan điểm trong mở bài và kết bài phải giống nhau.</p>',
  '<div class="box">1. Some believe that it is important to teach children to be competitive, while others think that cooperation is a more important skill for their future. Discuss both views and give your opinion.<br><br>'
  '2. Some believe that international tourism leads to the loss of local culture, while others think that it is a key driver of economic growth. Discuss both views and give your opinion.<br><br>'
  '3. Some believe that students should choose their own subjects, while others think that they should only study science and technology. Discuss both views and give your opinion.</div>')
prac += wr
lead = ("<b class='k'>Kết bài</b> (<i>conclusion</i>) trong IELTS Writing Task 2 gồm hai câu: câu <b class='k'>nhắc lại các quan điểm</b> dựa trên những gì thân bài đã chứng minh, và một <b class='k'>câu bình luận cuối</b> (<i>final comment</i>). "
        "Câu bình luận cuối có giá trị khi khép lại toàn bộ lập luận, nhưng sẽ làm hỏng bài viết nếu đưa ra ý mới hoặc lạc đề.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("The Conclusion", "Kết bài", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q4), "sentences + 1 paragraph; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
