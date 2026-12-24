#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 2: Discussion Essays · Bài luận thảo luận hai quan điểm» (24/12/2026)."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from opinion_essay import E, exv, xo2, q, chain, model
OUT = os.path.join(D, "preview", "discussion-essay.html")

S = []
# ---------------- A ----------------
S.append(("A", "What Is a Discussion Essay?", "Dạng bài thảo luận là gì?", f"""
<p><b>Bài luận thảo luận</b> (<i>discussion essay</i>) đưa ra <b>hai quan điểm trái nhau</b> về cùng một vấn đề. Người viết phải bàn luận <b>cả hai</b> và nêu <b>quan điểm của mình</b>. Thiếu một trong ba phần này, bài viết bị xem là chưa trả lời đủ câu hỏi (<i>Task Response</i>).</p>
{h3("Recognising the question", "Nhận biết đề bài")}
<p>Đề thường giới thiệu hai nhóm người với hai ý kiến khác nhau, theo sau là yêu cầu thảo luận.</p>
{exv(("Discuss both views and give your opinion.", "Thảo luận cả hai quan điểm và nêu ý kiến của người viết."),
     ("Discuss both these views and give your own opinion.", "Thảo luận hai quan điểm này và nêu ý kiến riêng."),
     ("Some people think that A, while others believe that B. Discuss both views and give your opinion.", "Một số người nghĩ A, số khác tin B. Thảo luận cả hai quan điểm và nêu ý kiến."))}
<p class="pt">Đề chỉ hỏi <i>To what extent do you agree or disagree?</i> là dạng nêu quan điểm, không phải dạng thảo luận.</p>
{h3("Reporting a view and giving an opinion", "Thuật lại quan điểm và nêu ý kiến")}
<p>Đây là kỹ năng quan trọng nhất của dạng bài này. Người đọc phải luôn biết một câu là ý của <b>người khác</b> hay của <b>người viết</b>.</p>
<p><b>Thuật lại quan điểm của người khác</b></p>
{exv(("Some people argue that …", "Một số người cho rằng …"), ("Supporters of this view claim that …", "Những người ủng hộ quan điểm này khẳng định …"), ("Others point out that …", "Những người khác chỉ ra rằng …"))}
<p><b>Nêu quan điểm của người viết</b></p>
{exv(("I believe that …", "Tôi tin rằng …"), ("In my view, …", "Theo tôi, …"), ("I agree with those who think that …", "Tôi đồng ý với những người cho rằng …"))}
{xo2(("Arts subjects are a waste of time. However, I think they are useful.", "ý của người khác bị viết như sự thật",
      "Some people argue that arts subjects are a waste of time. However, I believe that they are useful.", "Một số người cho rằng các môn nghệ thuật phí thời gian. Tuy nhiên, tôi tin rằng chúng có ích."),
     ("According to my opinion, technology helps students.", "according to không dùng với my opinion",
      "In my opinion, technology helps students.", "Theo tôi, công nghệ giúp ích cho học sinh."),
     ("Some people are argue that cities are too crowded.", "argue là động từ",
      "Some people argue that cities are too crowded.", "Một số người cho rằng thành phố quá đông đúc."))}
"""))

# ---------------- B ----------------
S.append(("B", "Planning the Essay", "Lập dàn ý", f"""
<p>Bài thảo luận cũng gồm bốn đoạn. Quan điểm người viết <b>không</b> ủng hộ được bàn trước, quan điểm người viết ủng hộ được bàn sau. Nhờ vậy, bài viết đi thẳng đến kết bài mà không phải quay đầu.</p>
{table(["Đoạn", "Nhiệm vụ"], [
 ["<b>Introduction</b> · Mở bài", "Nêu quan điểm đối lập, rồi nêu quan điểm của người viết"],
 ["<b>Body 1</b> · Thân bài 1", "Giải thích vì sao một số người giữ quan điểm đối lập"],
 ["<b>Body 2</b> · Thân bài 2", "Giải thích quan điểm người viết ủng hộ, với lý do mạnh hơn"],
 ["<b>Conclusion</b> · Kết bài", "Nhắc lại cả hai quan điểm và khẳng định lựa chọn"]])}
{h3("The two-sentence introduction", "Mở bài hai câu")}
<p>Câu thứ nhất đặt bối cảnh và nêu quan điểm đối lập. Câu thứ hai dùng một từ nối đối lập để chuyển sang quan điểm của người viết.</p>
{exv(("As university fees rise, many people argue that students should only choose subjects that lead to well-paid jobs.", "Khi học phí đại học tăng, nhiều người cho rằng sinh viên chỉ nên chọn ngành dẫn đến việc làm lương cao."),
     ("Nevertheless, I agree with those who believe that students should be free to study what interests them.", "Tuy vậy, tôi đồng ý với những người cho rằng sinh viên nên được tự do học ngành mình quan tâm."))}
{exv(("As pollution becomes more serious, some people believe that individuals can solve this problem by changing their habits.", "Khi ô nhiễm ngày càng nghiêm trọng, một số người tin rằng cá nhân có thể giải quyết bằng cách thay đổi thói quen."),
     ("However, I believe that only government action can bring about large-scale change.", "Tuy nhiên, tôi tin rằng chỉ có hành động của chính phủ mới tạo được thay đổi quy mô lớn."))}
{h3("Topic sentences for both views", "Câu chủ đề cho hai quan điểm")}
<p>Câu chủ đề của Body 1 thuật lại quan điểm của người khác. Câu chủ đề của Body 2 cho thấy rõ người viết đứng về phía nào.</p>
{exv(("On the one hand, there are good reasons why some people favour job-related subjects.", "Một mặt, có những lý do chính đáng khiến một số người ủng hộ các ngành gắn với việc làm."),
     ("On the other hand, I believe that personal interest should guide this choice.", "Mặt khác, tôi tin rằng sở thích cá nhân nên định hướng lựa chọn này."),
     ("Despite these arguments, I consider government action far more effective.", "Dù có những lập luận đó, tôi cho rằng hành động của chính phủ hiệu quả hơn nhiều."))}
{h3("Developing each view", "Triển khai từng quan điểm")}
<p>Cả hai quan điểm đều cần được giải thích bằng <b>chuỗi nguyên nhân – kết quả</b>, đi đến một trong bốn yếu tố cuối cùng.</p>
{chain("money",
 ("Education", "A degree in engineering → technical skills → a well-paid job → a higher income", "Bằng kỹ sư → kỹ năng kỹ thuật → việc làm lương cao → thu nhập cao hơn"),
 ("Technology", "Robots in factories → faster production → lower costs → greater profits", "Robot trong nhà máy → sản xuất nhanh hơn → chi phí thấp hơn → lợi nhuận cao hơn"))}
{chain("health",
 ("Sport", "Compulsory PE lessons → regular exercise → a lower risk of obesity", "Giờ thể dục bắt buộc → vận động đều đặn → giảm nguy cơ béo phì"),
 ("Food", "Warning labels on sweets → fewer sugary snacks → fewer dental problems", "Nhãn cảnh báo trên bánh kẹo → ít đồ ngọt hơn → ít vấn đề răng miệng hơn"))}
{chain("well",
 ("Family", "Care at home for elderly people → daily emotional support → a lower risk of depression → better mental health", "Chăm sóc người già tại nhà → được quan tâm hằng ngày → giảm nguy cơ trầm cảm → sức khỏe tinh thần tốt hơn"),
 ("Cities", "Life in the countryside → less noise and traffic → more restful days → a better quality of life", "Sống ở nông thôn → ít ồn và kẹt xe → ngày sống thư thái hơn → chất lượng sống cao hơn"))}
{chain("green",
 ("Environment", "Fines for dumping waste → cleaner rivers → healthier ecosystems", "Phạt đổ rác bừa bãi → sông sạch hơn → hệ sinh thái khỏe hơn"),
 ("Energy", "Government investment in wind farms → less coal burned → lower carbon emissions", "Chính phủ đầu tư điện gió → đốt ít than hơn → giảm khí thải carbon"))}
"""))

# ---------------- C ----------------
EDU, EDU_N = model("Some people think that university students should only study subjects that lead to well-paid jobs, while others believe that they should be free to choose any subject. Discuss both views and give your opinion.", [
 ("Introduction", "As university fees rise in many countries, some people argue that students should only study subjects that lead to well-paid careers. However, I agree with those who believe that young people should be free to follow their interests.",
  "Khi học phí đại học tăng ở nhiều nước, một số người cho rằng sinh viên chỉ nên học các ngành dẫn đến nghề lương cao. Tuy nhiên, tôi đồng ý với những người cho rằng người trẻ nên được tự do theo sở thích."),
 ("Body 1", "On the one hand, there are good reasons for favouring job-related subjects. University education is expensive, and many families make great sacrifices to pay for it. Degrees in fields such as medicine or computer science usually provide skills that employers need. Students who choose them can often see a clear path from the classroom to a particular profession. Graduates in these areas are therefore more likely to find work quickly, repay their loans and support their families. The economy also benefits when there are enough doctors and engineers.",
  "Một mặt, có những lý do chính đáng để ưu tiên các ngành gắn với việc làm. Học đại học tốn kém, và nhiều gia đình phải hy sinh lớn để chi trả. Các ngành như y khoa hay khoa học máy tính thường cung cấp kỹ năng mà nhà tuyển dụng cần. Sinh viên chọn các ngành này thường thấy rõ con đường từ giảng đường đến một nghề cụ thể. Vì vậy, sinh viên tốt nghiệp các ngành này dễ tìm việc nhanh, trả được nợ và nuôi gia đình. Nền kinh tế cũng được lợi khi có đủ bác sĩ và kỹ sư."),
 ("Body 2", "On the other hand, I believe that personal interest should guide this decision. Students who enjoy their course tend to work harder and are less likely to give up halfway. Their enthusiasm helps them to master the subject, and employers often value people who show real commitment to their field. Many careers in design, education or social work can also offer a comfortable living to those who are good at them. In addition, a career that matches personal strengths causes less stress over many years, which protects mental health.",
  "Mặt khác, tôi tin rằng sở thích cá nhân nên định hướng quyết định này. Sinh viên yêu thích ngành học thường chăm chỉ hơn và ít bỏ dở giữa chừng. Sự say mê giúp họ nắm vững chuyên môn, và nhà tuyển dụng thường đánh giá cao người thật sự gắn bó với lĩnh vực của mình. Nhiều nghề trong thiết kế, giáo dục hay công tác xã hội cũng có thể mang lại cuộc sống đầy đủ cho người làm giỏi. Ngoài ra, nghề phù hợp với thế mạnh cá nhân gây ít căng thẳng hơn trong nhiều năm, nhờ đó bảo vệ sức khỏe tinh thần."),
 ("Conclusion", "In conclusion, although practical degrees can offer financial security, I believe that students should be allowed to choose their own subjects. Universities and schools should provide clear information about careers so that this choice is well informed. In this way, young people can follow their interests while still planning realistically for their future.",
  "Tóm lại, dù các ngành thực dụng mang lại sự ổn định tài chính, tôi tin sinh viên nên được tự chọn ngành. Trường đại học và phổ thông nên cung cấp thông tin nghề nghiệp rõ ràng để lựa chọn này có cơ sở. Nhờ đó, người trẻ vừa theo được sở thích, vừa lên kế hoạch thực tế cho tương lai."),
], "education")
AI, AI_N = model("Some people think that artificial intelligence will improve our lives, while others fear that it will lead to mass unemployment. Discuss both views and give your opinion.", [
 ("Introduction", "As artificial intelligence is now used in many workplaces, some people fear that it will leave millions of employees without jobs. Nevertheless, I believe that this technology will improve people's lives if workers receive proper training.",
  "Khi trí tuệ nhân tạo đang được dùng ở nhiều nơi làm việc, một số người lo ngại nó sẽ khiến hàng triệu người mất việc. Tuy vậy, tôi tin công nghệ này sẽ cải thiện cuộc sống nếu người lao động được đào tạo đúng cách."),
 ("Body 1", "On the one hand, the fear of unemployment is understandable. Computer programs can already answer customers' questions, translate documents and check accounts. Similar machines are also replacing many workers on factory production lines, and this trend is likely to spread quickly. Because these systems work all day without a salary, some companies may choose to employ fewer people. Older workers, who often find it harder to learn new skills, could lose their income and struggle to support their families.",
  "Một mặt, nỗi lo thất nghiệp là dễ hiểu. Phần mềm máy tính đã có thể trả lời khách hàng, dịch tài liệu và kiểm tra sổ sách. Những máy móc tương tự cũng đang thay thế nhiều công nhân trên dây chuyền sản xuất, và xu hướng này có thể lan rất nhanh. Vì các hệ thống này làm việc cả ngày mà không cần lương, một số công ty có thể thuê ít người hơn. Người lao động lớn tuổi, vốn khó học kỹ năng mới hơn, có thể mất thu nhập và chật vật nuôi gia đình."),
 ("Body 2", "On the other hand, I believe that the benefits are greater. Artificial intelligence can take over dull and dangerous tasks, leaving people with safer and more creative work. It can also help doctors to detect diseases at an early stage, when treatment is more likely to succeed. In daily life, it can save people hours by planning routes or organising information. Furthermore, new positions are created to design and manage these systems. With suitable training courses, many employees can move into such roles and even earn higher salaries.",
  "Mặt khác, tôi tin lợi ích lớn hơn. Trí tuệ nhân tạo có thể làm thay những việc nhàm chán và nguy hiểm, để con người làm việc an toàn và sáng tạo hơn. Nó còn giúp bác sĩ phát hiện bệnh sớm, khi việc điều trị dễ thành công hơn. Trong đời sống, nó giúp tiết kiệm nhiều giờ nhờ lập lộ trình hay sắp xếp thông tin. Hơn nữa, nhiều vị trí mới ra đời để thiết kế và quản lý các hệ thống này. Với các khóa đào tạo phù hợp, nhiều người lao động có thể chuyển sang những vị trí đó và thậm chí được lương cao hơn."),
 ("Conclusion", "In conclusion, while artificial intelligence may replace certain jobs, I am convinced that it can make life healthier and work more rewarding. Governments and employers should therefore invest in retraining programmes for those who are affected. If this support is provided, society as a whole is likely to gain far more than it loses.",
  "Tóm lại, dù trí tuệ nhân tạo có thể thay thế một số công việc, tôi tin nó giúp cuộc sống khỏe mạnh hơn và công việc đáng làm hơn. Vì vậy, chính phủ và doanh nghiệp nên đầu tư đào tạo lại cho người bị ảnh hưởng. Nếu có sự hỗ trợ này, xã hội nói chung sẽ được nhiều hơn mất rất xa."),
], "technology")
ENV, ENV_N = model("Some people believe that individuals can do little to protect the environment and that only governments can make a difference. Others think that individual action is essential. Discuss both views and give your opinion.", [
 ("Introduction", "As pollution and climate change become more serious, some people argue that the actions of one person are too small to matter. However, I believe that individuals play an essential part, although they need the support of their governments.",
  "Khi ô nhiễm và biến đổi khí hậu ngày càng nghiêm trọng, một số người cho rằng hành động của một cá nhân quá nhỏ để tạo khác biệt. Tuy nhiên, tôi tin cá nhân đóng vai trò thiết yếu, dù họ cần chính phủ hỗ trợ."),
 ("Body 1", "On the one hand, it is true that governments have powers that ordinary people do not. They can pass laws that limit harmful gases from factories and punish companies that pour waste into rivers. Such rules apply to everyone, including those who have little interest in protecting nature, which makes them very powerful. They can also spend large sums on wind farms and railway networks. A single national policy of this kind can cut carbon emissions far more than the efforts of one household.",
  "Một mặt, đúng là chính phủ có những quyền mà người dân thường không có. Chính phủ có thể ban hành luật giới hạn khí độc từ nhà máy và phạt công ty xả thải ra sông. Những quy định này áp dụng cho mọi người, kể cả người không mấy quan tâm đến việc bảo vệ thiên nhiên, nên chúng rất có sức mạnh. Họ cũng có thể chi số tiền lớn cho điện gió và mạng lưới đường sắt. Một chính sách quốc gia như vậy giảm khí thải carbon nhiều hơn hẳn nỗ lực của một hộ gia đình."),
 ("Body 2", "On the other hand, I believe that such policies succeed only when individuals cooperate. New railways reduce pollution only if people choose to travel by train instead of driving. An expensive new line with empty carriages brings little benefit to the environment. Similarly, recycling systems are useless when residents do not separate their waste. When millions of households save electricity and avoid single-use plastic, less coal is burned and less rubbish reaches the ocean, which protects ecosystems for future generations.",
  "Mặt khác, tôi tin các chính sách đó chỉ thành công khi người dân hợp tác. Đường sắt mới chỉ giảm ô nhiễm nếu người dân chọn đi tàu thay vì lái xe. Một tuyến đường mới tốn kém mà toa tàu vắng khách thì mang lại rất ít lợi ích cho môi trường. Tương tự, hệ thống tái chế vô dụng khi cư dân không phân loại rác. Khi hàng triệu hộ tiết kiệm điện và tránh nhựa dùng một lần, than bị đốt ít hơn và rác ra biển ít hơn, giúp bảo vệ hệ sinh thái cho thế hệ sau."),
 ("Conclusion", "In conclusion, although governments can act on a much larger scale, I believe that the daily choices of individuals are equally necessary. The best results will be achieved when public policies make environmentally friendly behaviour easy and affordable. Neither side can solve such a serious problem without the help of the other.",
  "Tóm lại, dù chính phủ có thể hành động ở quy mô lớn hơn nhiều, tôi tin lựa chọn hằng ngày của mỗi người cũng cần thiết không kém. Kết quả tốt nhất đạt được khi chính sách công giúp lối sống thân thiện môi trường trở nên dễ dàng và vừa túi tiền. Không bên nào giải quyết được một vấn đề nghiêm trọng như vậy nếu thiếu bên kia."),
], "climate")
S.append(("C", "Writing the Essay", "Viết bài hoàn chỉnh", f"""
<p>Ba bài mẫu dưới đây đều bàn quan điểm đối lập ở Body 1 và quan điểm người viết ủng hộ ở Body 2.</p>
{h3("Education", "Bài mẫu: giáo dục")}
{EDU}
{h3("Technology", "Bài mẫu: công nghệ")}
{AI}
{h3("The environment", "Bài mẫu: môi trường")}
{ENV}
{h3("Common mistakes", "Lỗi thường gặp")}
{xo2(("Both views have their own reasons, so it is hard to say.", "không nêu ý kiến", "Although both views have merit, I support the second one.", "Dù cả hai quan điểm đều có lý, tôi ủng hộ quan điểm thứ hai."),
     ("On the other hand side, cities offer more jobs.", "sai cụm từ", "On the other hand, cities offer more jobs.", "Mặt khác, thành phố có nhiều việc làm hơn."),
     ("Despite of these benefits, zoos remain controversial.", "despite không đi với of", "Despite these benefits, zoos remain controversial.", "Dù có những lợi ích này, vườn thú vẫn gây tranh cãi."))}
"""))

# ---------------- PRACTICE ----------------
REP, OWN, BOTH, NONE = "reports another view", "gives the writer's opinion", "names both views", "gives no view"
E1 = [
 ("Some people argue that homework should be banned.", REP), ("In my view, museums should be free.", OWN),
 ("While some favour city life, others prefer the countryside.", BOTH), ("Homework is a familiar part of school.", NONE),
 ("Supporters of this idea claim that zoos protect rare animals.", REP), ("I am convinced that public transport deserves more money.", OWN),
 ("Some think that exams are fair, whereas others see them as harmful.", BOTH), ("Many cities have at least one museum.", NONE),
 ("Critics point out that online courses can be lonely.", REP), ("I firmly believe that children should learn to cook.", OWN),
 ("Opinions are divided between those who support a ban and those who oppose it.", BOTH), ("Smartphones come in many different sizes.", NONE),
]
WHY1 = "Some people argue, critics point out, supporters claim: ý của người khác. I believe, in my view: ý người viết. While / whereas / between … and …: nhắc cả hai."
E2 = [  # sentence 1 (opposing view), correct sentence 2, wrong x3
 ("Many people believe that zoos are cruel and should be closed.", "However, I agree with those who think that good zoos help to save rare species.", "Therefore, I agree that all zoos are cruel to animals.", "For example, many cities have large zoos.", "Others say different things about zoos."),
 ("Some people argue that students learn more from books than from computers.", "Nevertheless, I believe that computers give students access to far more information.", "Moreover, I believe that computers give students access to far more information.", "Books can be bought in many shops.", "This essay will talk about books and computers."),
 ("Many parents think that children should concentrate on academic subjects.", "However, I share the view that sport and art are just as important for their development.", "For instance, mathematics is an academic subject.", "Likewise, academic subjects should take all their time.", "Parents have many different ideas."),
 ("Some people feel that the elderly should be cared for in nursing homes.", "That said, I believe that living with family is usually better for their mental health.", "As a result, I believe that living with family is usually better for their mental health.", "Nursing homes are buildings for old people.", "Some elderly people are over eighty."),
 ("Some claim that working from home makes employees lazy.", "Nevertheless, I agree with those who say that it can make staff more productive.", "Consequently, staff become lazy and careless.", "Many employees own a laptop.", "There are two sides to this question."),
 ("Many people think that building more roads will solve traffic problems.", "However, I believe that better public transport is a more lasting solution.", "In addition, more roads are clearly the only solution.", "Roads are made of different materials.", "Traffic is discussed very often."),
 ("Some believe that the news media should only report positive stories.", "Nonetheless, I hold that people need to know about serious problems too.", "Furthermore, people need to know about serious problems too.", "Newspapers are printed every morning.", "News is an interesting subject."),
 ("Some argue that money spent on space research is wasted.", "However, I support the view that this research produces useful technology.", "Therefore, this money is clearly wasted.", "Space is very far from the Earth.", "Some rockets are extremely large."),
 ("Many people believe that fast food companies are responsible for obesity.", "Nevertheless, I think that individuals must take responsibility for what they eat.", "For this reason, the companies alone should be blamed.", "Fast food is served very quickly.", "People disagree about many things."),
 ("Some think that foreign tourists damage local traditions.", "That said, I believe that their spending often helps to keep these traditions alive.", "Similarly, their spending often helps to keep these traditions alive.", "Tourists usually carry cameras.", "Every country has some traditions."),
 ("Some people say that competition at school is good for children.", "However, I agree with those who believe that cooperation teaches more useful skills.", "Thus, competition is obviously good for every child.", "Schools organise sports days each year.", "Competition is a common word."),
 ("Many believe that criminals should receive longer prison sentences.", "Nevertheless, I believe that education in prison is more likely to prevent further crime.", "Besides, longer sentences are the only answer to crime.", "Prisons are usually surrounded by walls.", "Crime is reported on television."),
]
E3 = [  # task, correct topic sentence, wrong x3
 ("Zoos. Body 1: quan điểm phản đối vườn thú.", "On the one hand, there are understandable reasons why some people oppose zoos.", "On the one hand, I am sure that every zoo must stay open.", "Zoos usually open at nine o'clock.", "Finally, zoos should receive more money."),
 ("Zoos. Body 2: người viết ủng hộ vườn thú.", "On the other hand, I believe that well-run zoos bring important benefits.", "On the other hand, animals suffer greatly in every zoo.", "Lions are popular with young visitors.", "Some people dislike zoos for several reasons."),
 ("AI. Body 1: nỗi lo mất việc.", "It is easy to see why some people fear that machines will take their jobs.", "Artificial intelligence will certainly make everyone richer.", "Computers were much larger in the past.", "I believe that training can solve every problem."),
 ("Làm việc tại nhà. Body 2: người viết ủng hộ.", "Despite this, I consider remote work beneficial for most office staff.", "Despite this, offices are the only suitable place to work.", "Many office workers drink coffee.", "Some managers prefer to see their teams."),
 ("Đại học. Body 1: chọn ngành dễ xin việc.", "There are strong arguments for choosing a subject that leads to a good job.", "Students should never think about money.", "Universities usually have several faculties.", "In my view, interest is the only thing that matters."),
 ("Nông thôn hay thành phố. Body 2: người viết chọn nông thôn.", "Nevertheless, I believe that life in the countryside is healthier.", "Nevertheless, cities are clearly the best places to live.", "Farmers often get up early.", "Many people move to cities for work."),
 ("Môi trường. Body 1: chỉ chính phủ làm được.", "Some people stress that governments have far greater power than individuals.", "Individuals are the only people who can protect nature.", "The environment includes forests and rivers.", "Recycling bins come in several colours."),
 ("Người già. Body 1: ủng hộ viện dưỡng lão.", "On the one hand, nursing homes can provide professional medical care.", "On the one hand, nursing homes are never suitable.", "Grandchildren enjoy visiting at weekends.", "I strongly believe that families are best."),
 ("Bài tập về nhà. Body 2: người viết ủng hộ có bài tập.", "However, I believe that a moderate amount of homework is valuable.", "However, homework should be completely abolished.", "Teachers mark homework with a red pen.", "Some children find homework tiring."),
 ("Du lịch. Body 1: lo ngại du lịch hại văn hóa.", "Those who criticise tourism worry that local customs may disappear.", "Tourism always protects every local custom.", "Summer is the busiest season for travel.", "In my opinion, visitors are very welcome."),
 ("Đường sá. Body 2: người viết ủng hộ giao thông công cộng.", "In my view, however, investing in public transport is far more effective.", "In my view, however, more roads are the best answer.", "Buses in some cities are painted green.", "Many drivers complain about traffic."),
 ("Quảng cáo. Body 1: quảng cáo có ích.", "Supporters of advertising argue that it helps consumers to compare products.", "Advertising has no benefit for anyone.", "Some advertisements last thirty seconds.", "I am convinced that adverts should be banned."),
]
E4 = [
 ("Medical degrees teach skills that hospitals urgently need.", "Graduates therefore find work easily and earn a stable income.", "Graduates therefore remain without work for many years.", "Hospitals are often painted white.", "Some textbooks are very thick."),
 ("Students who enjoy their course are more motivated.", "As a result, they study harder and have better career prospects.", "As a result, they usually leave university early.", "Lectures often begin in the morning.", "However, fees differ between countries."),
 ("Programs can now do many routine office tasks.", "Some companies may therefore employ fewer clerks, who then lose their income.", "Some companies may therefore need many more clerks.", "Offices have desks and chairs.", "Keyboards have many keys."),
 ("Computers can detect some diseases very early.", "Patients can then be treated sooner, which saves many lives.", "Patients can then wait longer for treatment.", "Doctors often wear white coats.", "Screens use electricity."),
 ("Governments can fine factories that release harmful gases.", "Companies then install filters, so the air becomes cleaner and safer to breathe.", "Companies then produce more smoke than before.", "Factories employ security guards.", "Fines are paid at a bank."),
 ("Households that separate their waste help recycling centres.", "Less rubbish is then buried or burned, which reduces pollution.", "More rubbish is then thrown into rivers.", "Bins are usually made of plastic.", "Lorries are very noisy."),
 ("Elderly people who live with their families have daily company.", "They receive emotional support, which lowers their risk of depression.", "They receive less attention than before.", "Houses have several rooms.", "Many old people like tea."),
 ("Nursing homes employ trained nurses day and night.", "Residents can receive quick treatment in an emergency, which protects their lives.", "Residents must wait days for any help.", "Nurses usually wear uniforms.", "Gardens need regular watering."),
 ("Rural areas have less traffic than large cities.", "Residents breathe cleaner air and suffer from fewer lung diseases.", "Residents spend hours in traffic jams.", "Villages often have a small market.", "Tractors are used on farms."),
 ("Cities offer a wide range of employers.", "Young people can therefore find better-paid work and raise their living standards.", "Young people therefore find it impossible to get any job.", "Cities have many tall buildings.", "Street lights come on at night."),
 ("Team projects require pupils to cooperate.", "They learn to communicate, a skill that later helps them in their careers.", "They learn to avoid speaking to anyone.", "Classrooms have large windows.", "Projects are often printed on paper."),
 ("Prisoners who learn a trade have new skills when they are released.", "They are more likely to earn an honest living instead of returning to crime.", "They are more likely to commit the same crime again.", "Prison doors are made of steel.", "Visitors must show identification."),
]
EX = [
 ("Exercise 1", "Câu sau làm nhiệm vụ gì?", [(s, [a] + [x for x in (REP, OWN, BOTH, NONE) if x != a], WHY1) for s, a in E1]),
 ("Exercise 2", "Chọn câu thứ hai để hoàn thành mở bài hai câu.",
  [(s, [c, a, b, d], "Câu đúng dùng từ nối đối lập và nêu rõ quan điểm của người viết. Các câu còn lại dùng sai từ nối, quay lại ý đối lập hoặc không nêu quan điểm.") for s, c, a, b, d in E2]),
 ("Exercise 3", "Chọn câu chủ đề phù hợp với nhiệm vụ của đoạn.",
  [(s, [c, a, b, d], "Câu chủ đề đúng nêu đúng phía của đoạn văn. Các câu còn lại đi ngược hướng, là chi tiết phụ hoặc lạc đề.") for s, c, a, b, d in E3]),
 ("Exercise 4", "Chọn câu tiếp theo để hoàn thành chuỗi ý.",
  [(s, [c, a, b, d], "Câu đúng nối trực tiếp với ý trước và đi đến tiền bạc, sức khỏe, chất lượng sống hoặc phát triển bền vững.") for s, c, a, b, d in E4]),
]
GAPS = ("Exercise 5", "Hoàn thành hai đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["although", "argue", "because", "believe", "conclusion", "hand", "however", "therefore", "those", "which"],
  "<b>Some think that children should begin school very early, while others believe they should start later. Discuss both views and give your opinion.</b><br>Some people [[argue]] that an early start gives children an advantage. [[However]], I agree with [[those]] who think that formal lessons can wait. On the one [[hand]], early schooling helps parents [[because]] they can return to work and earn money. On the other, young children learn a great deal through play, [[which]] develops their imagination. Pressure at an early age may [[therefore]] harm their well-being. In [[conclusion]], [[although]] an early start is convenient for families, I [[believe]] that play should come first."),
 (["but", "claim", "despite", "essential", "instead", "other", "reason", "result", "view", "while"],
  "<b>Some believe that newspapers will soon disappear, while others think they will survive. Discuss both views and give your opinion.</b><br>[[While]] supporters of printed newspapers [[claim]] that they will survive, I take the [[view]] that most will move online. One [[reason]] for their confidence is that many older readers prefer paper, [[but]] younger people read on their phones. On the [[other]] hand, online news is free or cheap and can be updated every minute. As a [[result]], fewer people buy a printed copy. [[Despite]] this change, journalists will remain [[essential]], because society needs reliable information. Newspapers are likely to appear on screens [[instead]] of on paper."),
])
Q6 = ["some people / argue / zoos / cruel", "I / believe / libraries / essential", "supporters / claim / exams / fair", "critics / point out / advertising / harmful",
      "on the one hand / cities / offer / jobs", "on the other hand / countryside / healthier", "although / technology / useful / teachers / necessary", "despite / cost / space research / valuable",
      "while / some / prefer / online shopping / others / shops", "I / agree / children / should / learn / cooking", "opinions / divided / retirement age", "in my view / government action / effective"]

if __name__ == "__main__":
    assert min(EDU_N, AI_N, ENV_N) >= 250, (EDU_N, AI_N, ENV_N)
    EXS = shuffle(EX, 20261225)
    prac = "".join(render_mc(*e) for e in EXS) + render_gap(*GAPS)
    total = sum(len(e[2]) for e in EXS)
    items6 = "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(x)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(x)}"></textarea></div>' for i, x in enumerate(Q6))
    items6 = '<div class="wgrid">' + items6 + "</div>"
    wr, wjs = writing("gg_t2d_", "Writing Task 2: Discussion Essays", "Exercise 6", "Viết câu nêu quan điểm", "Exercise 7", "Viết bài luận hoàn chỉnh", items6,
      '<p>Viết một câu học thuật từ mỗi nhóm từ khóa.</p><div class="note"><p><b>Ví dụ:</b> others / think / tourism / harmful → <i>Others think that tourism is harmful to local cultures.</i></p></div>',
      '<p>Viết bài luận cho đề dưới đây, ít nhất 250 từ, theo bố cục bốn đoạn. Bàn cả hai quan điểm và nêu rõ quan điểm của người viết.</p>',
      '<div class="box" style="font-weight:400"><i>Some people believe that elderly people should be cared for by their families, while others think that nursing homes are a better choice. Discuss both views and give your opinion.</i></div>')
    prac += wr
    lead = ("<b class='k'>Bài luận thảo luận</b> (<i>discussion essay</i>) yêu cầu bàn <b class='k'>cả hai quan điểm</b> và nêu <b class='k'>ý kiến của người viết</b>. "
            "Bài viết bàn quan điểm đối lập trước, quan điểm được ủng hộ sau, và kết bài khẳng định lại lựa chọn.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 2: Discussion Essays", "Bài luận thảo luận hai quan điểm", crumb, lead, S, prac, mc_js(total) + wjs))
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 essay; models", EDU_N, AI_N, ENV_N, "words")
