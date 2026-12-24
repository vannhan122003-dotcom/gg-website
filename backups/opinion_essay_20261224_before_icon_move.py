#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 2: Opinion Essays · Bài luận nêu quan điểm» (24/12/2026)."""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from lesson_kit import _plain
OUT = os.path.join(D, "preview", "opinion-essay.html")

def E(en, vi): VI[_plain(en)] = vi; return en
def exv(*pairs): return '<ul class="ex">' + "".join(f"<li>{E(en, vi)}{tv(en)}</li>" for en, vi in pairs) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def xo2(*rows):
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}{lab(why)}<br><span class="o">✓</span> {E(r, rv)}{tv(r)}</li>' for w, why, r, rv in rows) + "</ul>"
def q(s): return f'<p><b>Đề:</b> <i>{s}</i></p>'

# the four final results, each with its own colour and icon
_L = 'fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
GOALS = {
 "money": ("#c98a00", "Money", "Tiền bạc", f'<circle cx="16" cy="16" r="10" {_L}/><path d="M19 12.5c-.8-1-1.8-1.4-3-1.4-1.7 0-3 .9-3 2.3 0 3.2 6 1.800 6 5 0 1.5-1.300 2.500-3 2.500-1.300 0-2.400-.5-3.200-1.500M16 9v14" {_L}/>'),
 "health": ("#d63b4b", "Health", "Sức khỏe", f'<path d="M16 26S5 19.500 5 12.500C5 9 7.700 7 10.500 7c2.400 0 4.400 1.400 5.500 3.400C17.100 8.400 19.100 7 21.500 7 24.300 7 27 9 27 12.500 27 19.500 16 26 16 26z" {_L}/><path d="M9 16h4l2-3 2.500 6 2-3H23" {_L}/>'),
 "well": ("#7a4fc4", "Well-being", "Chất lượng sống", f'<circle cx="16" cy="16" r="11" {_L}/><path d="M11 18.500c1.300 2 3 3 5 3s3.700-1 5-3M12 12.500v.5M20 12.500v.5" {_L}/>'),
 "green": ("#1f8a4c", "Sustainable development", "Phát triển bền vững", f'<path d="M7 25C6 14 13 7 26 6c0 13-7 20-16 17M7 26c3-6 7-10 13-13" {_L}/>'),
}
def chain(key, *rows):
    col, name, vn, icon = GOALS[key]
    body = "".join(f'<p><em>{topic}</em>{E(en, vi)}{tv(en)}</p>' for topic, en, vi in rows)
    return f'<div class="goal" style="--g:{col}"><div class="gic"><svg viewBox="0 0 32 32" aria-hidden="true">{icon}</svg><b>{name}</b><span>{vn}</span></div><div class="gch">{body}</div></div>'

PT = "Some people believe that governments should spend more money on public transport than on new roads. To what extent do you agree or disagree?"

S = []
# ---------------- A ----------------
S.append(("A", "What Is an Opinion Essay?", "Dạng bài nêu quan điểm là gì?", f"""
<p><b>Bài luận nêu quan điểm</b> (<i>opinion essay</i>) đưa ra một ý kiến và hỏi người viết <b>đồng ý đến mức nào</b>. Giám khảo không chấm quan điểm đúng hay sai. Giám khảo chấm việc quan điểm đó có <b>rõ ràng</b>, <b>được giải thích đầy đủ</b> và <b>giữ nguyên từ đầu đến cuối bài</b> hay không.</p>
{h3("Recognising the question", "Nhận biết đề bài")}
<p>Đề thường có một ý kiến, theo sau là câu hỏi về mức độ đồng ý.</p>
{exv(("To what extent do you agree or disagree?", "Đồng ý hay không đồng ý đến mức nào?"),
     ("Do you agree or disagree?", "Đồng ý hay không đồng ý?"),
     ("To what extent do you agree with this view?", "Đồng ý với quan điểm này đến mức nào?"))}
<p class="pt">Nếu đề yêu cầu <i>Discuss both views and give your opinion</i> thì đó là dạng thảo luận hai quan điểm, không phải dạng trong bài này.</p>
{h3("Three positions", "Ba lập trường có thể chọn")}
<p>Trước khi viết, người viết chọn <b>một</b> trong ba lập trường. Lập trường quyết định nội dung của cả hai đoạn thân bài.</p>
{table(["Lập trường", "Thân bài gồm", "Câu luận đề"], [
 ["<b>Đồng ý hoàn toàn</b>", "Hai lý do ủng hộ", E("I completely agree with this view.", "Tôi hoàn toàn đồng ý với quan điểm này.")],
 ["<b>Không đồng ý hoàn toàn</b>", "Hai lý do phản đối", E("I completely disagree with this view.", "Tôi hoàn toàn không đồng ý với quan điểm này.")],
 ["<b>Đồng ý một phần</b>", "Một đoạn về phần đồng ý, một đoạn về phần không đồng ý", E("I agree with this view to some extent.", "Tôi đồng ý với quan điểm này ở một mức độ nhất định.")]])}
<p>Lập trường một chiều dễ viết mạch lạc hơn, vì cả bài đi về một hướng. Lập trường một phần phù hợp khi người viết nói được <b>điều kiện</b> rõ ràng: đúng ở trường hợp nào và không đúng ở trường hợp nào.</p>
{h3("Keeping one position", "Giữ một lập trường")}
<p>Lỗi nặng nhất của dạng bài này là đổi ý giữa chừng: mở bài đồng ý hoàn toàn, nhưng thân bài lại khen quan điểm đối lập. Khi đó giám khảo không biết người viết đứng ở đâu.</p>
{xo2(("I completely agree. However, building new roads is also the best way to solve traffic problems.", "tự mâu thuẫn",
      "I completely agree, because public transport can move far more people than private cars.", "Tôi hoàn toàn đồng ý, vì giao thông công cộng chở được nhiều người hơn hẳn ô tô riêng."),
     ("This view has both good sides and bad sides.", "không trả lời câu hỏi",
      "I partly agree: public transport should come first in large cities, but rural areas still need better roads.", "Tôi đồng ý một phần: giao thông công cộng nên được ưu tiên ở thành phố lớn, nhưng nông thôn vẫn cần đường tốt hơn."),
     ("Everyone has a different opinion about this.", "né tránh quan điểm",
      "I completely disagree with the idea that new roads deserve more money.", "Tôi hoàn toàn không đồng ý rằng đường mới đáng được đầu tư nhiều hơn."))}
"""))

# ---------------- B ----------------
S.append(("B", "Planning the Essay", "Lập dàn ý", f"""
<p>Một bài nêu quan điểm gồm bốn đoạn. Dành vài phút lập dàn ý giúp mỗi đoạn có đúng một nhiệm vụ.</p>
{table(["Đoạn", "Nhiệm vụ"], [
 ["<b>Introduction</b> · Mở bài", "Giới thiệu chủ đề và nêu lập trường"],
 ["<b>Body 1</b> · Thân bài 1", "Lý do thứ nhất, giải thích đến kết quả cuối cùng"],
 ["<b>Body 2</b> · Thân bài 2", "Lý do thứ hai (hoặc mặt còn lại nếu đồng ý một phần)"],
 ["<b>Conclusion</b> · Kết bài", "Nhắc lại lập trường và hai lý do bằng từ khác"]])}
{h3("The topic sentence", "Câu chủ đề")}
<p>Câu chủ đề cho biết đoạn văn chứng minh <b>lý do nào</b>. Câu tốt nêu rõ chủ đề và ý kiểm soát, để người đọc đoán được nội dung cả đoạn.</p>
{q(PT)}
{exv(("The main reason is that public transport can greatly reduce traffic congestion.", "Lý do chính là giao thông công cộng có thể giảm đáng kể tình trạng kẹt xe."),
     ("Another reason is that buses and trains help to protect the environment.", "Một lý do khác là xe buýt và tàu giúp bảo vệ môi trường."),
     ("Nevertheless, new roads are still necessary in many rural areas.", "Tuy vậy, đường mới vẫn cần thiết ở nhiều vùng nông thôn."))}
{h3("Developing an idea", "Triển khai ý")}
<p>Một lý do chỉ thuyết phục khi được nối thành <b>chuỗi nguyên nhân – kết quả</b>. Chuỗi phải đi đến một trong bốn yếu tố: <b>tiền bạc</b> (<i>money</i>), <b>sức khỏe</b> (<i>health</i>), <b>chất lượng sống</b> (<i>well-being</i>) hoặc <b>phát triển bền vững</b> (<i>sustainable development</i>). Kẹt xe giảm chưa phải điểm cuối; người đọc còn cần biết điều đó mang lại gì.</p>
{chain("money",
 ("Transport", "More buses → fewer cars → shorter journeys → higher productivity → greater income", "Nhiều xe buýt hơn → ít ô tô hơn → đi lại nhanh hơn → năng suất cao hơn → thu nhập cao hơn"),
 ("Education", "Free vocational courses → more practical skills → better jobs → higher salaries", "Khóa học nghề miễn phí → thêm kỹ năng thực tế → việc làm tốt hơn → lương cao hơn"),
 ("Tourism", "More international visitors → more spending at local businesses → more jobs → greater household income", "Nhiều khách quốc tế hơn → chi tiêu nhiều hơn tại địa phương → thêm việc làm → thu nhập hộ gia đình tăng"))}
{chain("health",
 ("Environment", "Stricter limits on factory smoke → cleaner air → fewer breathing diseases", "Siết khí thải nhà máy → không khí sạch hơn → ít bệnh hô hấp hơn"),
 ("Food", "A tax on sugary drinks → lower sugar intake → a lower risk of diabetes", "Đánh thuế đồ uống có đường → ăn ít đường hơn → giảm nguy cơ tiểu đường"),
 ("Cities", "More public parks → more regular exercise → less obesity and heart disease", "Thêm công viên → tập thể dục đều hơn → ít béo phì và bệnh tim hơn"))}
{chain("well",
 ("Work", "Flexible working hours → more time with family → lower stress → better mental health and family life", "Giờ làm linh hoạt → thêm thời gian cho gia đình → bớt căng thẳng → tinh thần và đời sống gia đình tốt hơn"),
 ("Technology", "Limits on phone use in class → better concentration → less pressure before exams → a happier school life", "Hạn chế điện thoại trong lớp → tập trung tốt hơn → bớt áp lực trước kỳ thi → đời sống học đường vui hơn"),
 ("Culture", "Free museum entry → more visits from poorer families → richer cultural life → a better quality of life", "Bảo tàng miễn phí → gia đình thu nhập thấp đến nhiều hơn → đời sống văn hóa phong phú → chất lượng sống cao hơn"))}
{chain("green",
 ("Energy", "Subsidies for solar panels → less coal burned → lower carbon emissions", "Trợ giá pin mặt trời → đốt ít than hơn → giảm khí thải carbon"),
 ("Animals", "Breeding programmes in zoos → more rare animals survive → protected biodiversity for future generations", "Chương trình nhân giống ở vườn thú → nhiều loài quý hiếm sống sót → giữ đa dạng sinh học cho thế hệ sau"),
 ("Waste", "A ban on single-use plastic → less waste in rivers and oceans → healthier ecosystems", "Cấm nhựa dùng một lần → ít rác ở sông và biển → hệ sinh thái khỏe hơn"))}
{h3("Writing the chain as sentences", "Viết chuỗi ý thành câu")}
<p>Mỗi câu nối tiếp ý của câu trước. Các cụm <i>This means that …</i>, <i>As a result, …</i>, <i>which …</i> cho thấy rõ quan hệ nguyên nhân – kết quả.</p>
{exv(("When bus services are frequent and reliable, many drivers leave their cars at home.", "Khi xe buýt chạy thường xuyên và đúng giờ, nhiều người để ô tô ở nhà."),
     ("This means that there are fewer vehicles on the road, so journeys become shorter.", "Điều này nghĩa là xe trên đường ít hơn, nên thời gian đi lại ngắn hơn."),
     ("As a result, employees lose less working time, which raises both their productivity and their income.", "Nhờ đó, người lao động mất ít thời gian làm việc hơn, giúp tăng cả năng suất lẫn thu nhập."))}
{exv(("When students keep their phones away during lessons, they concentrate on the teacher for longer.", "Khi học sinh cất điện thoại trong giờ học, họ tập trung nghe giảng lâu hơn."),
     ("This means that they remember more and achieve better results.", "Điều này nghĩa là họ nhớ nhiều hơn và đạt kết quả tốt hơn."),
     ("As a result, they have a greater chance of finding well-paid work.", "Nhờ đó, họ có nhiều cơ hội tìm được việc lương cao hơn."))}
{exv(("When companies allow remote work, employees no longer travel to the office every day.", "Khi công ty cho làm từ xa, nhân viên không còn phải đến văn phòng mỗi ngày."),
     ("This gives them more time to sleep and exercise.", "Điều này cho họ thêm thời gian ngủ và tập thể dục."),
     ("As a result, both their physical and mental health improve.", "Nhờ đó, cả sức khỏe thể chất lẫn tinh thần đều tốt hơn."))}
{xo2(("Public transport is good. Many people like it. It is very convenient.", "ba ý rời rạc, không có kết quả",
      "Convenient public transport encourages people to drive less, which improves air quality and public health.", "Giao thông công cộng thuận tiện khuyến khích người dân ít lái xe hơn, nhờ đó cải thiện không khí và sức khỏe cộng đồng."),
     ("Fewer cars mean less traffic, and that is the result.", "dừng ở bước giữa",
      "Fewer cars mean less traffic, so workers reach their offices on time and companies lose less money.", "Ít ô tô hơn thì bớt kẹt xe, nên người lao động đến đúng giờ và công ty bớt thất thoát."),
     ("Cleaner air is good for the future and everything.", "mơ hồ",
      "Cleaner air reduces the number of people who suffer from lung diseases.", "Không khí sạch hơn làm giảm số người mắc bệnh phổi."))}
"""))

# ---------------- C ----------------
MODEL = [
 ("Introduction", "As traffic congestion worsens in many large cities, governments must decide how to spend their transport budgets. Some people argue that building new roads is the best use of this money. However, I completely agree that public transport deserves greater investment.",
  "Khi kẹt xe ngày càng nghiêm trọng ở nhiều thành phố lớn, chính phủ phải quyết định cách dùng ngân sách giao thông. Một số người cho rằng làm đường mới là cách dùng tốt nhất. Tuy nhiên, tôi hoàn toàn đồng ý rằng giao thông công cộng đáng được đầu tư nhiều hơn."),
 ("Body 1", "The main reason is that public transport can ease congestion in a lasting way. A single bus can carry as many passengers as dozens of private cars, so a frequent and reliable network removes a large number of vehicles from the streets. This advantage is especially clear during rush hour, when thousands of people travel in the same direction. New roads, by contrast, often attract more drivers and soon become crowded again. When traffic flows more freely, employees spend less time travelling, and businesses deliver goods more cheaply, which raises productivity and income.",
  "Lý do chính là giao thông công cộng giảm kẹt xe một cách lâu dài. Một xe buýt chở được số khách bằng hàng chục ô tô riêng, nên mạng lưới chạy thường xuyên và đúng giờ sẽ giảm rất nhiều xe trên đường. Lợi thế này đặc biệt rõ vào giờ cao điểm, khi hàng nghìn người đi cùng một hướng. Ngược lại, đường mới thường thu hút thêm người lái xe và sớm đông trở lại. Khi giao thông thông suốt hơn, người lao động mất ít thời gian đi lại, doanh nghiệp vận chuyển hàng rẻ hơn, nhờ đó tăng năng suất và thu nhập."),
 ("Body 2", "Another reason is that this investment benefits public health and the environment. Private cars are a major source of polluted air in urban areas. If more people travel by train or electric bus, less fuel is burned and fewer harmful gases are released. The benefit is greatest in crowded districts, where many people live, work and study beside busy streets. Cleaner air means that fewer residents suffer from asthma and other breathing diseases, while lower carbon emissions support the sustainable development of cities.",
  "Một lý do khác là khoản đầu tư này có lợi cho sức khỏe cộng đồng và môi trường. Ô tô riêng là nguồn gây ô nhiễm không khí lớn ở đô thị. Nếu nhiều người đi tàu hoặc xe buýt điện hơn, nhiên liệu tiêu thụ ít hơn và khí độc thải ra ít hơn. Lợi ích này lớn nhất ở những khu đông đúc, nơi nhiều người sống, làm việc và học tập bên các con đường tấp nập. Không khí sạch hơn nghĩa là ít người bị hen và các bệnh hô hấp khác, còn khí thải carbon thấp hơn giúp thành phố phát triển bền vững."),
 ("Conclusion", "In conclusion, I strongly believe that governments should give priority to buses and trains rather than new roads. This policy can reduce traffic jams and, at the same time, create a healthier and more sustainable urban environment. New roads may still be needed in some places, but they should not receive the largest share of the budget.",
  "Tóm lại, tôi tin rằng chính phủ nên ưu tiên xe buýt và tàu hơn là đường mới. Chính sách này vừa giảm kẹt xe, vừa tạo ra môi trường đô thị lành mạnh và bền vững hơn. Một số nơi vẫn cần đường mới, nhưng khoản này không nên chiếm phần lớn nhất của ngân sách."),
]
for _, en, vi in MODEL: E(en, vi)
NW = sum(len(en.split()) for _, en, _ in MODEL)
def model(q_, parts):
    for _, en, vi in parts: E(en, vi)
    n = sum(len(en.split()) for _, en, _ in parts)
    return (f'<div class="box" style="font-weight:400"><i>{q_}</i></div>'
            + "".join(f'<p><span class="cl {"dep" if k.startswith("Body") else "ind"}"><b>{k}</b></span> {en}{tv(en)}</p>' for k, en, _ in parts)
            + f'<p class="legend">{n} words</p>'), n

ZOO, ZOO_N = model("Some people believe that all zoos should be closed because keeping animals in captivity is cruel. To what extent do you agree or disagree?", [
 ("Introduction", "As concern about animal rights grows, the future of zoos is being widely debated. Some people argue that every zoo should be closed because captivity causes animals to suffer. However, I completely disagree, since well-managed zoos bring important benefits to both wildlife and society.",
  "Khi quyền động vật ngày càng được quan tâm, tương lai của vườn thú được tranh luận rộng rãi. Một số người cho rằng mọi vườn thú nên đóng cửa vì nuôi nhốt làm động vật đau khổ. Tuy nhiên, tôi hoàn toàn không đồng ý, vì vườn thú được quản lý tốt mang lại lợi ích quan trọng cho cả động vật hoang dã và xã hội."),
 ("Body 1", "The first reason is that zoos help to save species that are close to extinction. In the wild, many animals are threatened by hunting and the loss of their natural homes. As a result, the numbers of some species have fallen so sharply that they may disappear within a few decades. Zoos can keep these animals safe and organise breeding programmes to increase their numbers. Scientists who work there can also study their health and behaviour, and this knowledge helps experts to treat sick or injured wildlife. Some of the young animals can later be returned to protected areas, which helps to preserve biodiversity for future generations.",
  "Lý do thứ nhất là vườn thú giúp cứu các loài sắp tuyệt chủng. Ngoài tự nhiên, nhiều loài bị đe dọa bởi săn bắn và mất môi trường sống. Vì thế, số lượng một số loài đã giảm mạnh đến mức chúng có thể biến mất chỉ trong vài chục năm. Vườn thú có thể giữ chúng an toàn và tổ chức nhân giống để tăng số lượng. Các nhà khoa học ở đó còn nghiên cứu được sức khỏe và tập tính của chúng, kiến thức này giúp chuyên gia chữa trị cho động vật hoang dã bị bệnh hoặc bị thương. Một số con non sau đó được thả về khu bảo tồn, giúp giữ gìn đa dạng sinh học cho thế hệ sau."),
 ("Body 2", "Another reason is that zoos support local economies. Popular zoos attract large numbers of families and tourists, who pay for tickets, food and accommodation. This is particularly valuable in towns where there are few other large employers. This spending creates jobs not only for animal keepers but also for workers in nearby shops, restaurants and hotels. Consequently, many households in the area enjoy a more stable income.",
  "Một lý do khác là vườn thú hỗ trợ kinh tế địa phương. Vườn thú nổi tiếng thu hút nhiều gia đình và du khách, những người trả tiền vé, ăn uống và lưu trú. Điều này đặc biệt có giá trị ở những thị trấn có ít doanh nghiệp lớn. Khoản chi này tạo việc làm không chỉ cho người chăm sóc thú mà cả nhân viên cửa hàng, nhà hàng và khách sạn lân cận. Nhờ đó, nhiều hộ gia đình trong vùng có thu nhập ổn định hơn."),
 ("Conclusion", "In conclusion, I firmly believe that zoos should not be closed. They protect endangered animals and provide employment for local people. Governments should therefore introduce strict rules on animal care rather than shut these places down. With proper care and enough space, animals can stay healthy while the public learns why they need protection.",
  "Tóm lại, tôi tin chắc rằng không nên đóng cửa vườn thú. Vườn thú bảo vệ động vật nguy cấp và tạo việc làm cho người dân. Vì vậy, chính phủ nên đặt quy định nghiêm ngặt về chăm sóc động vật thay vì đóng cửa. Được chăm sóc đúng cách và đủ không gian, động vật có thể khỏe mạnh, còn công chúng hiểu vì sao chúng cần được bảo vệ."),
])
HOME, HOME_N = model("Some people think that all employees should be allowed to work from home. To what extent do you agree or disagree?", [
 ("Introduction", "As internet technology has improved, working from home has become increasingly common. Some people believe that every employee should have this choice. I partly agree, because remote work suits many office positions but is unsuitable for some other jobs.",
  "Khi công nghệ internet phát triển, làm việc tại nhà ngày càng phổ biến. Một số người cho rằng mọi nhân viên nên được lựa chọn hình thức này. Tôi đồng ý một phần, vì làm từ xa phù hợp với nhiều vị trí văn phòng nhưng không phù hợp với một số công việc khác."),
 ("Body 1", "On the one hand, some occupations simply cannot be done at home. Nurses, factory workers and bus drivers need to be present to care for patients, operate machines or carry passengers. A hospital, for example, cannot treat a seriously injured person through a computer screen. Even in offices, new employees often learn more quickly when experienced colleagues sit beside them. Without this direct support, they may make more mistakes, which can cost their companies money.",
  "Một mặt, một số nghề không thể làm tại nhà. Y tá, công nhân và tài xế xe buýt cần có mặt để chăm sóc bệnh nhân, vận hành máy hoặc chở khách. Chẳng hạn, bệnh viện không thể chữa cho người bị thương nặng qua màn hình máy tính. Ngay cả ở văn phòng, nhân viên mới thường học nhanh hơn khi có đồng nghiệp lâu năm ngồi cạnh. Thiếu sự hỗ trợ trực tiếp này, họ có thể mắc nhiều lỗi hơn, làm công ty tốn kém."),
 ("Body 2", "On the other hand, I believe that staff whose work is mainly done on a computer should be given this option. They can avoid long daily journeys, which saves both time and travel costs. This is especially helpful in large cities, where a return trip to the office can take more than two hours. The extra hours can be spent sleeping, exercising or being with their families. This better balance between work and personal life reduces stress and improves their mental health.",
  "Mặt khác, tôi cho rằng nhân viên làm việc chủ yếu trên máy tính nên được chọn hình thức này. Họ tránh được việc đi lại xa mỗi ngày, tiết kiệm cả thời gian lẫn chi phí. Điều này đặc biệt hữu ích ở thành phố lớn, nơi đi về văn phòng có thể mất hơn hai tiếng. Thời gian dư ra có thể dùng để ngủ, tập thể dục hoặc ở bên gia đình. Sự cân bằng tốt hơn giữa công việc và đời sống giúp giảm căng thẳng và cải thiện sức khỏe tinh thần."),
 ("Conclusion", "In conclusion, I agree with this view only to some extent. Companies should offer remote work where the nature of the job allows it, but they should not expect every role to be performed away from the workplace. For many businesses, a mixture of office and home working may be the most sensible solution, as it keeps teams connected while giving staff greater freedom.",
  "Tóm lại, tôi chỉ đồng ý với quan điểm này ở một mức độ nhất định. Công ty nên cho làm từ xa khi tính chất công việc cho phép, nhưng không nên kỳ vọng mọi vị trí đều làm được ngoài nơi làm việc. Với nhiều doanh nghiệp, kết hợp làm ở văn phòng và ở nhà có lẽ là giải pháp hợp lý nhất, vừa giữ được sự gắn kết, vừa cho nhân viên nhiều tự do hơn."),
])
S.append(("C", "Writing the Essay", "Viết bài hoàn chỉnh", f"""
{h3("A model answer", "Bài mẫu: đồng ý hoàn toàn")}
<div class="box" style="font-weight:400"><i>{PT}</i></div>
{"".join(f'<p><span class="cl {"dep" if k.startswith("Body") else "ind"}"><b>{k}</b></span> {en}{tv(en)}</p>' for k, en, _ in MODEL)}
<p class="legend">{NW} words · mỗi đoạn thân bài có một lý do và kết thúc ở ý cuối được triển khai, không thêm câu tóm tắt.</p>
{h3("Disagreeing completely", "Bài mẫu: không đồng ý hoàn toàn")}
{ZOO}
{h3("Agreeing partly", "Bài mẫu: đồng ý một phần")}
{HOME}
{h3("Planning a partial agreement", "Chia ý khi đồng ý một phần")}
<p>Hai đoạn thân bài phải chia theo <b>điều kiện</b> rõ ràng, ví dụ theo địa điểm, đối tượng hoặc thời gian. Viết quan điểm ít đồng tình trước, quan điểm người viết ủng hộ hơn sau.</p>
{table(["Đoạn", "Nội dung"], [
 ["Thesis", E("I partly agree, because public transport should come first in cities, but roads remain essential in rural areas.", "Tôi đồng ý một phần, vì giao thông công cộng nên được ưu tiên ở thành phố, nhưng đường vẫn thiết yếu ở nông thôn.")],
 ["Body 1", E("In remote regions, good roads allow farmers to sell their products and residents to reach hospitals.", "Ở vùng xa, đường tốt giúp nông dân bán nông sản và người dân đến được bệnh viện.")],
 ["Body 2", E("In crowded cities, however, buses and trains are a far more effective solution to congestion and pollution.", "Tuy nhiên, ở thành phố đông đúc, xe buýt và tàu là giải pháp hiệu quả hơn nhiều cho kẹt xe và ô nhiễm.")]])}
{h3("Common mistakes", "Lỗi thường gặp")}
{xo2(("I am agree with this opinion.", "agree là động từ", "I agree with this opinion.", "Tôi đồng ý với ý kiến này."),
     ("In my opinion, I think that roads are less important.", "lặp ý", "In my opinion, roads are less important.", "Theo tôi, đường sá ít quan trọng hơn."),
     ("In conclusion, governments should also build more airports.", "đưa ý mới vào kết bài", "In conclusion, public transport should be the priority.", "Tóm lại, giao thông công cộng nên được ưu tiên."))}
"""))

# ---------------- PRACTICE ----------------
W1 = "Câu này cho thấy lập trường qua các từ chỉ mức độ: completely, strongly (hoàn toàn); partly, to some extent, although (một phần)."
FULL, NO, PART, NONE = "completely agrees", "completely disagrees", "partly agrees", "gives no clear opinion"
E1 = [
 ("I completely agree that university education should be free.", FULL),
 ("I entirely reject the idea that zoos should be closed.", NO),
 ("I agree with this view to some extent.", PART),
 ("There are many different opinions about this topic.", NONE),
 ("I strongly support the proposal to ban single-use plastic.", FULL),
 ("I cannot agree that money is the only measure of success.", NO),
 ("Although homework has some value, I believe that young children should have very little of it.", PART),
 ("This essay will discuss the issue of space exploration.", NONE),
 ("I am fully convinced that museums should be free.", FULL),
 ("I strongly oppose the view that exams are the best way to assess students.", NO),
 ("While this is true in large cities, it does not apply to rural areas.", PART),
 ("Both sides of this argument have their own reasons.", NONE),
]
E2 = [  # question, position, correct, wrong x3
 ("Some people think that smartphones should be banned in schools.", "đồng ý hoàn toàn", "I completely agree that smartphones should not be allowed in schools.", "I completely disagree with a ban on smartphones in schools.", "Smartphones are very popular among students today.", "There are good and bad points about smartphones."),
 ("Some believe that fast food should be taxed more heavily.", "không đồng ý hoàn toàn", "I strongly disagree that fast food should carry a higher tax.", "I strongly agree that fast food should carry a higher tax.", "Fast food restaurants can be found in every city.", "A tax on fast food is an interesting topic."),
 ("Some people think that all employees should work from home.", "đồng ý một phần", "I agree to some extent, as remote work suits office staff but not every occupation.", "I completely agree that everyone should work from home.", "I totally reject any form of remote work.", "Working from home has become a hot topic."),
 ("Some people believe that zoos should be closed.", "không đồng ý hoàn toàn", "I completely disagree, because well-managed zoos protect endangered species.", "I completely agree, because animals suffer in captivity.", "Zoos attract many visitors every year.", "Some people like zoos, while others do not."),
 ("Some think that governments should pay for university education.", "đồng ý hoàn toàn", "I firmly believe that the state should cover university fees.", "I firmly believe that students should pay their own fees.", "University fees are different in every country.", "This essay will talk about university fees."),
 ("Some people think that advertising aimed at children should be banned.", "đồng ý một phần", "I partly agree: adverts for unhealthy products should be banned, but educational ones can remain.", "I wholly agree that every advert for children should disappear.", "I wholly disagree with any limit on advertising.", "Children watch a lot of advertisements nowadays."),
 ("Some believe that cars should be banned from city centres.", "đồng ý hoàn toàn", "I fully support a ban on private cars in city centres.", "I see no reason to keep private cars out of city centres.", "City centres are usually very busy places.", "Cars have both benefits and drawbacks."),
 ("Some people say that history is less useful than science.", "không đồng ý hoàn toàn", "I do not agree at all that history is less valuable than science.", "I totally agree that science matters far more than history.", "History and science are both school subjects.", "Many people have opinions about history."),
 ("Some think that the retirement age should be raised.", "đồng ý một phần", "I support this idea for office work, but not for physically demanding jobs.", "I support a higher retirement age for every worker.", "I am against any change to the retirement age.", "The population is ageing in many countries."),
 ("Some people believe that tourism harms local cultures.", "không đồng ý hoàn toàn", "I disagree completely, since tourism often helps to preserve local traditions.", "I agree completely, since tourism destroys local traditions.", "Tourism is growing quickly all over the world.", "Local cultures are different from one another."),
 ("Some think that children should start a foreign language at primary school.", "đồng ý hoàn toàn", "I am entirely in favour of teaching foreign languages at primary school.", "I am entirely against teaching foreign languages to young children.", "English is spoken in many parts of the world.", "Language learning has advantages and disadvantages."),
 ("Some people think that robots will harm society.", "đồng ý một phần", "I agree that robots threaten some jobs, although they also make many tasks safer.", "I agree that robots will bring nothing but harm.", "I believe that robots can only benefit society.", "Robots are used in many factories."),
]
E3 = [  # thesis / paragraph idea, correct topic sentence, wrong x3
 ("Đồng ý cấm điện thoại trong trường. Lý do: sự tập trung.", "The main reason is that phones distract students from their lessons.", "Many students own an expensive phone.", "Another reason is that phones are useful for research.", "Phones have changed a great deal over the years."),
 ("Đồng ý miễn phí đại học. Lý do: cơ hội cho người nghèo.", "The main reason is that free tuition gives poorer students a chance to study.", "Universities offer a wide range of courses.", "Tuition fees are different in each country.", "However, free education is too costly for governments."),
 ("Phản đối đóng cửa vườn thú. Lý do: bảo tồn.", "The first reason is that zoos play an important part in protecting rare animals.", "Zoos are popular places for families.", "Animals in zoos often suffer from stress.", "There are many kinds of animals in the world."),
 ("Đồng ý đánh thuế đồ ăn nhanh. Lý do: sức khỏe.", "The main reason is that a higher price would reduce unhealthy eating.", "Fast food is quick and tasty.", "Many young people work in fast-food restaurants.", "A tax would be unfair to poor families."),
 ("Đồng ý làm việc tại nhà. Lý do: tiết kiệm thời gian.", "One clear advantage is that remote staff no longer waste hours commuting.", "Offices are often located in city centres.", "Remote workers may feel isolated from colleagues.", "Computers are necessary for most jobs."),
 ("Phản đối quảng cáo cho trẻ em. Lý do: thói quen tiêu dùng.", "A key reason is that such adverts encourage children to demand unnecessary products.", "Advertising is a very large industry.", "Some advertisements are funny and colourful.", "Adults also see many advertisements every day."),
 ("Đồng ý đầu tư công viên. Lý do: sức khỏe.", "Firstly, public parks encourage city residents to exercise regularly.", "Land is expensive in most large cities.", "Parks usually contain trees and benches.", "Housing is more urgent than green space."),
 ("Đồng ý dạy kỹ năng sống. Lý do: việc làm.", "The main reason is that practical skills prepare students for working life.", "Schools teach many different subjects.", "Exams are stressful for a lot of students.", "Academic subjects should take all the time."),
 ("Phản đối cho rằng du lịch hại văn hóa. Lý do: thu nhập giữ nghề truyền thống.", "The main reason is that money from visitors keeps traditional crafts alive.", "Millions of people travel abroad every year.", "Tourists sometimes behave badly at historic sites.", "Traditional crafts take a long time to learn."),
 ("Đồng ý xe điện được trợ giá. Lý do: môi trường.", "A major reason is that subsidies make cleaner vehicles affordable to more drivers.", "Electric cars are a recent invention.", "Petrol cars are still common in many places.", "Subsidies place a heavy burden on the budget."),
 ("Đồng ý một phần về tăng tuổi hưu. Đoạn về công việc nặng.", "Nevertheless, manual workers should be allowed to retire earlier.", "All employees should therefore work until the age of seventy.", "Office workers usually sit at a desk.", "Pensions are paid by governments or companies."),
 ("Đồng ý thư viện vẫn cần thiết. Lý do: công bằng.", "The main reason is that libraries offer free resources to people on low incomes.", "Most libraries are quiet buildings.", "Information can now be found online.", "Books were invented a very long time ago."),
]
E4 = [  # first link(s), correct next sentence, wrong x3
 ("Public parks give residents a free place to exercise.", "As a result, fewer people develop obesity and heart disease.", "As a result, parks have many trees.", "For this reason, housing has become cheaper.", "In contrast, some people like shopping centres."),
 ("Free tuition allows students from poor families to attend university.", "They can then obtain better jobs and earn higher incomes.", "They can then pay higher tuition fees.", "Universities are usually large institutions.", "However, rich families have large houses."),
 ("A tax on sugary drinks makes them more expensive.", "Consumers therefore buy them less often, which lowers the risk of diabetes.", "Consumers therefore drink more of them every day.", "Sugar is grown in many tropical countries.", "Drinks are sold in bottles and cans."),
 ("Remote work removes the daily journey to the office.", "Employees can use this time to rest, which improves their mental health.", "Employees therefore spend longer in traffic.", "Offices are often built near main roads.", "Trains are sometimes late in winter."),
 ("Subsidies reduce the price of solar panels.", "More households install them, so less coal is burned and emissions fall.", "Fewer households can afford them.", "The sun rises in the east.", "Panels are usually dark blue."),
 ("Smartphones in class constantly interrupt students.", "Their results then suffer, which may limit their future income.", "Their results then improve rapidly.", "Many phones have excellent cameras.", "Classrooms are often painted white."),
 ("Zoos run breeding programmes for rare species.", "Some animals can later return to the wild, which protects biodiversity for the future.", "Some visitors buy souvenirs at the gate.", "Animals therefore disappear more quickly.", "Tickets cost more at weekends."),
 ("Tourists spend money on local handicrafts.", "Craftspeople earn a stable income and continue to pass on their skills.", "Craftspeople therefore stop making traditional goods.", "Aeroplanes can carry hundreds of passengers.", "Handicrafts come in different sizes."),
 ("Learning a language early gives children many years of practice.", "They are later able to apply for better-paid jobs in international companies.", "They later forget their own names.", "Schools open early in the morning.", "Dictionaries can be very heavy."),
 ("Frequent buses encourage drivers to leave their cars at home.", "Streets become less crowded and the air becomes cleaner, which protects public health.", "Streets become more crowded than before.", "Buses have large windows.", "Drivers need a licence to drive."),
 ("Libraries provide free books and internet access.", "Low-income students can study effectively and improve their chances of employment.", "Low-income students must pay for every book.", "Librarians usually work during the day.", "Shelves are often made of wood."),
 ("Very long working hours leave little time for sleep.", "Over time, this damages employees' health and raises medical costs.", "Over time, this makes employees much healthier.", "Clocks show the time in every office.", "Meetings often begin on Monday."),
]
EX = [
 ("Exercise 1", "Câu sau thể hiện lập trường nào?", [(s, [a] + [x for x in (FULL, NO, PART, NONE) if x != a], W1) for s, a in E1]),
 ("Exercise 2", "Chọn câu luận đề đúng với lập trường cho trước.",
  [(f"{qq} ({pos})", [c, a, b, d], "Câu đúng trả lời thẳng câu hỏi theo đúng lập trường. Các câu còn lại sai lập trường hoặc không nêu quan điểm.") for qq, pos, c, a, b, d in E2]),
 ("Exercise 3", "Chọn câu chủ đề phù hợp nhất với lập trường và lý do.",
  [(s, [c, a, b, d], "Câu chủ đề đúng nêu đúng lý do và đi cùng hướng với lập trường. Các câu còn lại là chi tiết phụ, lạc đề hoặc đi ngược lập trường.") for s, c, a, b, d in E3]),
 ("Exercise 4", "Chọn câu tiếp theo để hoàn thành chuỗi ý.",
  [(s, [c, a, b, d], "Câu đúng nối trực tiếp với ý trước và đi đến tiền bạc, sức khỏe, chất lượng sống hoặc phát triển bền vững.") for s, c, a, b, d in E4]),
]
GAPS = ("Exercise 5", "Hoàn thành hai đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["agree", "completely", "conclusion", "however", "main", "means", "result", "so", "which", "while"],
  "<b>Some people believe that smartphones should be banned in schools.</b><br>Smartphones are now common among teenagers, and some parents argue that children need them at school. [[However]], I [[completely]] [[agree]] that these devices should be banned during lessons. The [[main]] reason is that phones distract students. Messages and games interrupt their concentration, [[which]] [[means]] that they remember less of each lesson. As a [[result]], their grades may fall, [[so]] their chances of finding well-paid work become smaller. In [[conclusion]], schools should keep phones out of class, [[while]] allowing their use in real emergencies."),
 (["although", "extent", "essential", "firstly", "income", "moreover", "nevertheless", "reason", "therefore", "unfair"],
  "<b>Some people think that the retirement age should be raised.</b><br>[[Although]] a higher retirement age can help governments, I agree with this idea only to some [[extent]]. [[Firstly]], people now live longer, and many office workers remain healthy at sixty-five. If they continue to work, they keep a regular [[income]] and pay more tax, which is [[essential]] for funding public services. [[Moreover]], companies can benefit from their experience. [[Nevertheless]], the same rule would be [[unfair]] to builders and farm workers. The [[reason]] is that years of heavy labour damage their bodies, and [[therefore]] further work could seriously harm their health."),
])
Q6 = ["governments / invest / public transport", "schools / teach / practical skills", "junk food / should / taxed", "university education / should / free",
      "zoos / protect / endangered species", "remote work / improve / work–life balance", "smartphones / distract / students", "parks / encourage / exercise",
      "tourism / create / jobs", "advertising / influence / children", "libraries / provide / free resources", "electric cars / reduce / emissions"]

# a coloured topic icon beside every exercise item (the Vocabulary icon set)
from icons import svg as icon
KEYS = [("phone|smartphone", "technology"), ("zoo|animal|species", "animals"), ("sugar|fast food|junk|food", "burger"),
        ("advert", "media"), ("tour|craft|handicraft", "tourism"), ("museum", "art"), ("librar|history", "language"), ("language", "language"),
        ("solar|electric", "energy"), ("plastic", "oceans"), ("robot", "science"), ("space", "science"), ("remote|work from home|retire|employee|working hours|manual|office", "work"),
        ("bus|car|transport|road|drivers", "transport"), ("park", "park"), ("universit|tuition|school|student|homework|exam|practical skills|education", "education"),
        ("health|exercise", "health"), ("money|success|income", "business")]
def topic(text):
    for pat, slug in KEYS:
        if re.search(r"\b(?:%s)" % pat, text, re.I): return slug
    return "community"
def with_icons(block, texts):
    parts = block.split('<div class="q" ')
    assert len(parts) - 1 == len(texts)
    return parts[0] + "".join('<div class="q ic" ' + part.replace('<p class="s">', icon(topic(t), 46) + '<p class="s">', 1) for part, t in zip(parts[1:], texts))

if __name__ == "__main__":
    EXS = shuffle(EX, 20261224)
    blocks = [with_icons(render_mc(*e), [f"{st} {o[a]}" for st, o, a, _ in e[2]]) for e in EXS]
    gaps = render_gap(*GAPS)
    for slug, start in (("technology", "<b>Some people believe that smartphones"), ("work", "<b>Some people think that the retirement")):
        assert start in gaps; gaps = gaps.replace(start, '<span class="pic">' + icon(slug, 72) + "</span>" + start, 1)
    prac = "".join(blocks) + gaps
    total = sum(len(e[2]) for e in EXS)
    items6 = '<div class="wgrid">' + "".join(f'<div class="wq ic">{icon(topic(x), 40)}<p class="s">{i+1}. {html.escape(x)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(x)}"></textarea></div>' for i, x in enumerate(Q6)) + '</div>' 
    wr, wjs = writing("gg_t2o_", "Writing Task 2: Opinion Essays", "Exercise 6", "Viết câu chủ đề", "Exercise 7", "Viết bài luận hoàn chỉnh", items6,
      '<p>Viết một câu chủ đề học thuật từ mỗi nhóm từ khóa. Bắt đầu bằng <i>The main reason is that …</i> hoặc <i>Another reason is that …</i></p><div class="note"><p><b>Ví dụ:</b> buses / reduce / congestion → <i>The main reason is that frequent buses can greatly reduce congestion.</i></p></div>',
      '<p>Viết bài luận cho đề dưới đây, ít nhất 250 từ, theo bố cục bốn đoạn. Chọn một lập trường và giữ nguyên trong cả bài.</p>',
      '<div class="box ic" style="font-weight:400">' + icon("burger", 72) + '<i>Some people believe that unhealthy food should be taxed more heavily. To what extent do you agree or disagree?</i></div>')
    prac += wr
    lead = ("<b class='k'>Bài luận nêu quan điểm</b> (<i>opinion essay</i>) hỏi người viết đồng ý hay không đồng ý với một ý kiến. Bài viết cần một <b class='k'>lập trường rõ ràng</b>, "
            "hai đoạn thân bài triển khai ý đến <b class='k'>kết quả cuối cùng</b>, và một kết bài khớp với mở bài.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 2: Opinion Essays", "Bài luận nêu quan điểm", crumb, lead, S, prac, mc_js(total) + wjs))
    assert min(ZOO_N, HOME_N) >= 250, (ZOO_N, HOME_N)
    print(ZOO_N, HOME_N)
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 essay; model", NW, "words")
