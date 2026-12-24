#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 2: Two-Part Question Essays · Bài luận hai câu hỏi» (24/12/2026)."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from opinion_essay import E, exv, xo2, chain, model
OUT = os.path.join(D, "preview", "two-part-essay.html")
ALT = {'job-why': 'A modern co-working office with laptops', 'job-judge': 'A tidy desk with a notebook and a small plant beside a packed box',
       'buy-why': 'A shop window display with a big sale of goods', 'buy-effect': 'A crowded wardrobe full of clothes',
       'culture-why': 'A smartphone and headphones on a desk', 'culture-fix': 'Lanterns at a traditional Vietnamese festival street'}
def fig(cap, *names):
    imgs = "".join(f'<img src="tp-{n}.jpg" alt="{ALT[n]}" loading="lazy">' for n in names)
    return f'<figure class="tfig">{imgs}<figcaption>{cap}</figcaption></figure>'
def with_photos(essay, fg):
    i = essay.index('<p><span class="cl ')
    return essay[:i] + fg + essay[i:]

S = []
S.append(("A", "What Is a Two-Part Question Essay?", "Dạng bài hai câu hỏi là gì?", f"""
<p><b>Bài luận hai câu hỏi</b> (<i>two-part question essay</i>) nêu một thực trạng rồi đặt <b>hai câu hỏi riêng</b> về thực trạng đó. Bài viết phải trả lời <b>cả hai</b>, mỗi câu trong một đoạn thân bài. Chỉ trả lời một câu, hoặc trả lời một câu quá sơ sài, sẽ bị trừ điểm nặng ở tiêu chí <i>Task Response</i>.</p>
{h3("Common pairs of questions", "Các cặp câu hỏi thường gặp")}
<p><b>Lý do và đánh giá.</b> Câu thứ hai hỏi quan điểm, nên người viết phải chọn tốt hay xấu.</p>
{exv(("Why is this happening? Is it a positive or negative development?", "Vì sao điều này xảy ra? Đây là thay đổi tích cực hay tiêu cực?"))}
<p><b>Lý do và giải pháp.</b></p>
{exv(("What are the reasons for this? What can be done to encourage people to change?", "Lý do là gì? Có thể làm gì để khuyến khích mọi người thay đổi?"))}
<p><b>Lý do và ảnh hưởng.</b></p>
{exv(("Why do you think this is the case? What effects does it have on society?", "Theo bạn vì sao như vậy? Điều này ảnh hưởng gì đến xã hội?"))}
<p><b>Tầm quan trọng và cách thực hiện.</b></p>
{exv(("Why is it important for children to read? How can parents encourage this habit?", "Vì sao trẻ đọc sách là quan trọng? Phụ huynh có thể khuyến khích thói quen này thế nào?"))}
{h3("Useful language", "Cách diễn đạt cần dùng")}
<p><b>Trả lời câu hỏi “vì sao”</b></p>
{exv(("The main reason for this is that living costs have risen.", "Lý do chính là chi phí sinh hoạt đã tăng."),
     ("Another factor is the influence of advertising.", "Một yếu tố khác là ảnh hưởng của quảng cáo."),
     ("This is largely because people now work longer hours.", "Điều này phần lớn là vì hiện nay người ta làm việc nhiều giờ hơn."))}
<p><b>Trả lời câu hỏi đánh giá</b></p>
{exv(("In my view, this is a positive development for two reasons.", "Theo tôi, đây là thay đổi tích cực vì hai lý do."),
     ("I believe that this trend does more harm than good.", "Tôi tin rằng xu hướng này hại nhiều hơn lợi."),
     ("Personally, I consider it a welcome change.", "Cá nhân tôi cho đó là một thay đổi đáng mừng."))}
<p><b>Trả lời câu hỏi “làm thế nào”</b></p>
{exv(("One practical solution is to offer free classes.", "Một giải pháp thực tế là mở lớp miễn phí."),
     ("Parents can help by reading with their children every evening.", "Phụ huynh có thể giúp bằng cách đọc sách cùng con mỗi tối."),
     ("The government could also fund local libraries.", "Chính phủ cũng có thể cấp kinh phí cho thư viện địa phương."))}
"""))

S.append(("B", "Planning the Essay", "Lập dàn ý", f"""
<p>Đọc đề, gạch chân <b>từ để hỏi</b> ở mỗi câu, rồi ghi hai ý cho mỗi câu trước khi viết.</p>
{table(["Đoạn", "Nhiệm vụ"], [
 ["<b>Introduction</b> · Mở bài", "Diễn đạt lại thực trạng; trả lời ngắn cả hai câu hỏi"],
 ["<b>Body 1</b> · Thân bài 1", "Trả lời đầy đủ câu hỏi thứ nhất"],
 ["<b>Body 2</b> · Thân bài 2", "Trả lời đầy đủ câu hỏi thứ hai"],
 ["<b>Conclusion</b> · Kết bài", "Nhắc lại hai câu trả lời bằng từ khác"]])}
{h3("The two-sentence introduction", "Mở bài hai câu")}
<p>Câu thứ nhất diễn đạt lại thực trạng. Câu thứ hai cho người đọc biết ngay câu trả lời, nhất là quan điểm nếu đề hỏi.</p>
{exv(("These days, many people choose to shop late at night.", "Ngày nay, nhiều người chọn mua sắm vào đêm khuya."),
     ("This is mainly due to long working hours, and I believe it is a harmful habit.", "Nguyên nhân chủ yếu là giờ làm việc dài, và tôi tin đây là một thói quen có hại."))}
{exv(("In many countries, fewer adults are taking regular exercise.", "Ở nhiều nước, ngày càng ít người lớn tập thể dục đều đặn."),
     ("There are clear reasons for this, but several steps could reverse the trend.", "Có những lý do rõ ràng, nhưng một số biện pháp có thể đảo ngược xu hướng này."))}
{h3("Giving equal weight", "Trả lời cân bằng")}
<p>Hai đoạn thân bài nên dài tương đương nhau. Không viết một đoạn thật dài cho câu hỏi dễ rồi chỉ viết hai câu cho câu hỏi khó.</p>
{xo2(("This is good. I like it.", "câu hỏi thứ hai bị trả lời quá sơ sài", "This is a positive change because it saves families both time and money.", "Đây là thay đổi tích cực vì giúp các gia đình tiết kiệm cả thời gian lẫn tiền bạc."),
     ("There are many reasons for this.", "chưa nêu lý do nào", "The main reason for this is that public transport has become more expensive.", "Lý do chính là phương tiện công cộng đã đắt hơn."),
     ("In this essay, I will discuss both views.", "đề không đưa ra hai quan điểm", "This essay will explain why this happens and what can be done.", "Bài viết sẽ giải thích vì sao điều này xảy ra và có thể làm gì."))}
{h3("Developing an idea", "Triển khai ý")}
<p>Mỗi câu trả lời cần một <b>chuỗi nguyên nhân – kết quả</b> đi đến một trong bốn yếu tố cuối cùng.</p>
{chain("money",
 ("Reason", "Higher rents → less money at the end of the month → a second job to cover costs", "Tiền thuê nhà tăng → cuối tháng còn ít tiền → làm thêm việc để đủ chi"),
 ("Solution", "Free training courses → better skills → higher salaries", "Khóa đào tạo miễn phí → kỹ năng tốt hơn → lương cao hơn"))}
{chain("health",
 ("Effect", "Late-night shopping → less sleep → a weaker immune system", "Mua sắm khuya → ngủ ít → sức đề kháng kém"),
 ("Solution", "Sports areas near homes → regular exercise → a lower risk of obesity", "Khu thể thao gần nhà → tập đều đặn → giảm nguy cơ béo phì"))}
{chain("well",
 ("Reason", "Long working hours → tiredness → little energy for family life → a poorer quality of life", "Làm việc dài giờ → mệt mỏi → ít sức lực cho gia đình → chất lượng sống giảm"),
 ("Importance", "Regular reading → a richer vocabulary → more confidence at school", "Đọc đều đặn → vốn từ phong phú → tự tin hơn ở trường"))}
{chain("green",
 ("Effect", "Buying more than necessary → more rubbish → polluted land and water", "Mua nhiều hơn cần thiết → nhiều rác → đất và nước ô nhiễm"),
 ("Solution", "Repair services → longer use of products → less waste", "Dịch vụ sửa chữa → đồ dùng được lâu hơn → ít rác hơn"))}
"""))

JOB, JOB_N = model("Nowadays, many people change their jobs several times during their working lives. Why is this the case? Is this a positive or negative development?", [
 ("Introduction", "In the past, it was common for employees to stay with one company until they retired, but today many workers move from one job to another. There are two main reasons for this, and I believe that it is largely a positive development.",
  "Trước đây, người lao động thường gắn bó với một công ty đến khi nghỉ hưu, nhưng ngày nay nhiều người chuyển từ việc này sang việc khác. Có hai lý do chính, và tôi tin đây phần lớn là thay đổi tích cực."),
 ("Body 1", "One reason is that the economy changes much faster than before. New technology removes some positions and creates others, so employees are often forced to look for different work. Someone who used to type documents, for instance, may now need to learn how to manage a website. Another reason is that people expect more from their careers. Younger workers in particular are willing to leave a company if the salary is low or there is little chance of promotion, because moving elsewhere is often the quickest way to increase their income.",
  "Một lý do là nền kinh tế thay đổi nhanh hơn trước nhiều. Công nghệ mới xóa bỏ một số vị trí và tạo ra vị trí khác, nên người lao động thường buộc phải tìm việc khác. Chẳng hạn, người trước đây đánh máy văn bản nay có thể phải học quản lý trang web. Lý do khác là người ta kỳ vọng nhiều hơn vào sự nghiệp. Đặc biệt, người trẻ sẵn sàng rời công ty nếu lương thấp hoặc ít cơ hội thăng tiến, vì chuyển chỗ thường là cách nhanh nhất để tăng thu nhập."),
 ("Body 2", "Although frequent changes can bring some uncertainty, I consider the trend beneficial. Each new workplace teaches employees different skills and introduces them to new colleagues, which makes them more valuable and helps them to earn higher salaries. It can also improve their well-being. A person who is bored or badly treated does not have to suffer for decades but can search for a role that suits their interests. People who enjoy their work are generally less stressed and have more energy for their families. Companies benefit too, since new staff often bring fresh ideas that make businesses more productive and profitable.",
  "Dù thay đổi thường xuyên có thể gây bấp bênh, tôi cho rằng xu hướng này có lợi. Mỗi nơi làm mới dạy người lao động kỹ năng khác và giúp họ quen đồng nghiệp mới, khiến họ có giá trị hơn và có lương cao hơn. Nó cũng có thể cải thiện chất lượng sống. Người chán việc hoặc bị đối xử tệ không phải chịu đựng hàng chục năm mà có thể tìm vị trí hợp sở thích. Người yêu công việc thường ít căng thẳng hơn và có nhiều năng lượng cho gia đình. Doanh nghiệp cũng được lợi, vì nhân viên mới thường mang ý tưởng mới giúp việc kinh doanh hiệu quả và có lãi hơn."),
 ("Conclusion", "In conclusion, people change jobs more often because the labour market is evolving and their expectations have risen. In my opinion, this flexibility is good for both workers and employers.",
  "Tóm lại, người ta đổi việc nhiều hơn vì thị trường lao động biến đổi và kỳ vọng của họ cao hơn. Theo tôi, sự linh hoạt này tốt cho cả người lao động lẫn người sử dụng lao động."),
], "work")
BUY, BUY_N = model("In many societies, people are buying far more things than they really need. Why do you think this happens? What effects does it have?", [
 ("Introduction", "Today, it is normal for households to own many items that they rarely use. This habit is mainly caused by advertising and easy payment, and it has harmful effects on both family finances and the environment.",
  "Ngày nay, các gia đình thường có nhiều món đồ hiếm khi dùng đến. Thói quen này chủ yếu do quảng cáo và việc thanh toán dễ dàng, và nó gây hại cho cả tài chính gia đình lẫn môi trường."),
 ("Body 1", "The first cause of this behaviour is the power of advertising. Companies use social media, famous faces and limited-time discounts to persuade shoppers that a product will make their lives better. Many people therefore buy a new phone or coat although the old one still works well. They also worry about looking out of date if their friends already own the latest version. The second cause is that spending has become extremely easy. With online shops and digital payment, an order can be placed in a few seconds from bed. Because customers do not hand over any notes, they may hardly notice how much money is leaving their accounts until the monthly bill arrives.",
  "Nguyên nhân đầu tiên là sức mạnh của quảng cáo. Các công ty dùng mạng xã hội, người nổi tiếng và giảm giá có thời hạn để thuyết phục người mua rằng sản phẩm sẽ làm cuộc sống tốt hơn. Vì thế nhiều người mua điện thoại hay áo khoác mới dù cái cũ còn dùng tốt. Họ cũng lo bị xem là lạc hậu nếu bạn bè đã có phiên bản mới nhất. Nguyên nhân thứ hai là chi tiêu đã trở nên cực kỳ dễ dàng. Với cửa hàng trực tuyến và thanh toán điện tử, có thể đặt hàng trong vài giây ngay trên giường. Vì không phải đưa tờ tiền nào, khách hàng có thể hầu như không nhận ra bao nhiêu tiền đang rời tài khoản cho đến khi nhận hóa đơn hằng tháng."),
 ("Body 2", "This pattern of consumption has serious consequences. Families that spend heavily on unnecessary goods save less, so they may struggle to pay for medical treatment or education when an emergency arises. Some even borrow money, and the worry about repaying it can damage their mental health. The environment suffers as well. Factories consume energy and raw materials to make each product, and many unwanted items are soon thrown away. The growing piles of rubbish pollute the soil and water, which makes it harder to protect nature for future generations.",
  "Kiểu tiêu dùng này gây hậu quả nghiêm trọng. Gia đình chi nhiều cho đồ không cần thiết sẽ tiết kiệm ít hơn, nên có thể khó trả tiền chữa bệnh hay học hành khi có việc khẩn cấp. Một số người còn vay tiền, và nỗi lo trả nợ có thể hại sức khỏe tinh thần. Môi trường cũng chịu thiệt. Nhà máy tiêu tốn năng lượng và nguyên liệu để làm ra từng sản phẩm, và nhiều món không còn được thích sớm bị vứt đi. Những đống rác ngày càng lớn làm ô nhiễm đất và nước, khiến việc bảo vệ thiên nhiên cho thế hệ sau khó khăn hơn."),
 ("Conclusion", "In conclusion, persuasive marketing and effortless payment encourage people to purchase more than they require. The results are weaker household budgets, greater anxiety and more waste.",
  "Tóm lại, tiếp thị hấp dẫn và thanh toán dễ dàng khiến người ta mua nhiều hơn mức cần. Kết quả là ngân sách gia đình yếu đi, lo âu nhiều hơn và rác thải tăng."),
], "shopping")
CUL, CUL_N = model("In many countries, young people are showing less interest in traditional culture. What are the reasons for this? What can be done to change the situation?", [
 ("Introduction", "Traditional music, crafts and festivals seem to attract fewer young people than they did in the past. This is largely the result of modern entertainment and limited education about culture, but schools and governments can take action.",
  "Âm nhạc, nghề thủ công và lễ hội truyền thống dường như thu hút ít người trẻ hơn trước. Điều này phần lớn do giải trí hiện đại và việc giáo dục văn hóa còn hạn chế, nhưng nhà trường và chính phủ có thể hành động."),
 ("Body 1", "There are two clear reasons for this decline. First, young people now have access to an enormous amount of international entertainment. Films, games and short videos are available on their phones at any hour, so traditional performances may seem slow in comparison. Secondly, many teenagers know very little about their own heritage. Busy parents have less time to pass on stories and customs, while schools often concentrate on subjects that appear in examinations. It is difficult for children to value something that has never been explained to them, and they may grow up without a strong sense of belonging.",
  "Có hai lý do rõ ràng. Thứ nhất, người trẻ hiện tiếp cận được vô số hình thức giải trí quốc tế. Phim, trò chơi và video ngắn có sẵn trên điện thoại mọi lúc, nên các buổi diễn truyền thống có vẻ chậm rãi hơn. Thứ hai, nhiều thanh thiếu niên biết rất ít về di sản của mình. Cha mẹ bận rộn có ít thời gian truyền lại chuyện kể và phong tục, còn trường học thường tập trung vào các môn thi. Trẻ khó trân trọng điều chưa bao giờ được giải thích, và có thể lớn lên mà thiếu cảm giác gắn bó."),
 ("Body 2", "Several measures could revive their interest. Schools could invite local artists to teach traditional dances or handicrafts and take pupils to museums and historic villages. Learning by doing is far more enjoyable than memorising dates, and it gives students pride in their identity. In addition, governments could fund festivals that combine old customs with modern music and digital media. Such events would draw young visitors and create income for craftspeople, who would then have a good reason to train the next generation and keep these traditions alive for the future.",
  "Một số biện pháp có thể khơi lại hứng thú. Trường học có thể mời nghệ nhân địa phương dạy múa hoặc nghề thủ công truyền thống và đưa học sinh đến bảo tàng, làng cổ. Học qua thực hành thú vị hơn nhiều so với học thuộc ngày tháng, và giúp học sinh tự hào về bản sắc của mình. Ngoài ra, chính phủ có thể tài trợ lễ hội kết hợp phong tục xưa với âm nhạc hiện đại và truyền thông số. Những sự kiện này sẽ thu hút khách trẻ và tạo thu nhập cho thợ thủ công, từ đó họ có lý do chính đáng để dạy thế hệ kế tiếp và giữ các truyền thống này cho tương lai."),
 ("Conclusion", "In conclusion, foreign entertainment and a lack of cultural education explain why many young people are losing interest in traditions. Practical lessons and attractive festivals could help to bring these customs back into their lives.",
  "Tóm lại, giải trí nước ngoài và việc thiếu giáo dục văn hóa lý giải vì sao nhiều người trẻ dần mất hứng thú với truyền thống. Những bài học thực hành và lễ hội hấp dẫn có thể đưa các phong tục này trở lại đời sống của họ."),
], "art")
S.append(("C", "Writing the Essay", "Viết bài hoàn chỉnh", f"""
<p>Ba bài mẫu dưới đây trả lời ba cặp câu hỏi khác nhau. Mỗi bài trả lời cả hai câu ngay từ mở bài.</p>
{h3("Reasons and judgement", "Bài mẫu: lý do và đánh giá")}
{with_photos(JOB, fig("<b>Why:</b> the world of work is changing.<br><b>Judgement:</b> a new job can bring a fresh start.", "job-why", "job-judge"))}
{h3("Reasons and effects", "Bài mẫu: lý do và ảnh hưởng")}
{with_photos(BUY, fig("<b>Why:</b> attractive offers in shops.<br><b>Effect:</b> things that are rarely used.", "buy-why", "buy-effect"))}
{h3("Reasons and solutions", "Bài mẫu: lý do và giải pháp")}
{with_photos(CUL, fig("<b>Why:</b> entertainment on phones.<br><b>Solution:</b> lively traditional festivals.", "culture-why", "culture-fix"))}
"""))

# ---------------- PRACTICE ----------------
RJ, RS, RE, IH = "Lý do + đánh giá tích cực hay tiêu cực", "Lý do + giải pháp", "Lý do + ảnh hưởng", "Tầm quan trọng + cách thực hiện"
E1 = [("Why is this so? Is it a good or a bad thing?", RJ), ("What are the causes of this? How can it be solved?", RS),
      ("Why has this happened? What impact does it have on families?", RE), ("Why is sport important for children? How can schools promote it?", IH),
      ("What are the reasons for this trend? Do you think it is positive or negative?", RJ), ("Why do people do this? What could encourage them to stop?", RS),
      ("What has caused this change? How does it affect the environment?", RE), ("Why should people learn a foreign language? What is the best way to do it?", IH),
      ("Why is this becoming popular? Is this a welcome development?", RJ), ("What explains this problem? What measures should governments take?", RS),
      ("What are the reasons for this? What are the consequences for society?", RE), ("Why is it essential to protect old buildings? How can this be done?", IH)]
W1 = "Đọc từ để hỏi ở từng câu: <i>why</i> và <i>what causes</i> hỏi lý do; <i>positive or negative</i> hỏi đánh giá; <i>how</i> và <i>what measures</i> hỏi cách làm; <i>effects</i> và <i>consequences</i> hỏi ảnh hưởng."
E2 = [  # question, introduction answering BOTH, wrong x3
 ("Why do many people work from home? Is this good or bad?", "This is mainly due to better technology, and I believe it is a good change.", "This is mainly due to better technology.", "In my view, offices should be redesigned.", "This is mainly due to better technology, which now lets staff connect from anywhere."),
 ("Why is obesity increasing? How can it be reduced?", "Poor diets are the main cause, but schools and families can take action.", "Poor diets are the main cause, and busy parents often rely on fast food.", "Poor diets are the main cause of this problem.", "Schools should sell healthier food."),
 ("Why do young people move to cities? What effects does this have?", "They move mainly for work, and this puts pressure on both cities and villages.", "They move mainly to find better jobs.", "They move mainly for work, since villages offer very few well-paid jobs.", "The government should build more houses."),
 ("Why is reading important? How can children be encouraged to read?", "Reading develops language skills, and parents can build this habit at home.", "Reading develops language and thinking skills.", "Reading develops language skills, and it also greatly improves concentration.", "Libraries should open for longer hours."),
 ("Why are fewer people writing letters? Is this a negative development?", "Digital messages are faster, and I do not regard this change as negative.", "Digital messages are much faster than letters.", "Letters were once the main means of communication.", "Digital messages are much faster, and they cost almost nothing to send."),
 ("Why are cities becoming noisier? What can be done about it?", "Heavy traffic is largely responsible, but stricter rules could help.", "Noise can damage people's hearing and sleep.", "Heavy traffic is largely responsible for the noise.", "Heavy traffic is largely responsible, and building work adds to the noise."),
 ("Why do people buy imported food? Is this a positive trend?", "Greater choice explains this, although I think the trend is mostly harmful.", "Supermarkets offer a greater choice than before.", "Imported food travels a long distance.", "Greater choice explains this, and lower prices also attract many shoppers."),
 ("Why are some languages disappearing? Does this matter?", "Young speakers are moving away, and this loss matters a great deal.", "Young speakers are moving away from their villages.", "Young speakers are moving away, and many prefer to use a national language.", "Schools teach English from an early age."),
 ("Why do adults return to study? How does this benefit society?", "Many want better careers, and their new skills strengthen the economy.", "Many adults want to improve their careers.", "Evening classes are offered in many towns.", "Many want better careers, and some also wish to enter a new profession."),
 ("Why is tourism growing? Is it good for local people?", "Cheaper travel drives this growth, which in my view helps most residents.", "Cheaper flights have made travel possible for many.", "Tourists usually visit famous places.", "Cheaper travel drives this growth, and social media makes places famous."),
]
E3 = [  # question, sentence that answers it, wrong x3
 ("Why do people shop online?", "They can compare prices quickly and save money.", "Parcels sometimes arrive damaged.", "Governments should tax online sellers.", "Small shops may have to close."),
 ("What effect does heavy traffic have on health?", "Exhaust fumes can cause breathing problems.", "More families now own two cars.", "Wider roads could be built.", "Fuel has become more expensive."),
 ("How can cities encourage cycling?", "They can build safe lanes separated from cars.", "Many people cycle to stay fit.", "Cycling produces no pollution.", "Cars have become cheaper to buy."),
 ("Why are children less active today?", "They spend much of their free time in front of screens.", "Inactivity can lead to weight gain.", "Schools could offer more sports lessons.", "Exercise improves concentration."),
 ("Why is it important to protect forests?", "They provide homes for thousands of species.", "Trees are often cut down for farmland.", "Laws against illegal logging could be stricter.", "Demand for wood is rising."),
 ("How can food waste be reduced?", "Shoppers can plan their meals before buying food.", "Wasted food costs families money.", "Supermarkets often sell large packs.", "Rotting food releases harmful gases."),
 ("Why do people change careers?", "They want a higher salary or a more satisfying role.", "A new career may require further training.", "Employers could offer flexible hours.", "Some people feel nervous on their first day."),
 ("What effect does advertising have on children?", "It can make them demand things that they do not need.", "Companies spend large sums on it.", "Parents could limit screen time.", "Children often watch videos after school."),
 ("Why are house prices rising in big cities?", "The number of people seeking homes is growing faster than supply.", "Young couples have to delay having children.", "The government could build cheaper flats.", "Many families rent small rooms."),
 ("How can elderly people be helped to feel less lonely?", "Community centres can organise regular social activities.", "Many older people live far from their children.", "Loneliness can harm mental health.", "People are living longer than before."),
 ("Why do students study abroad?", "They hope to gain a respected qualification.", "Living costs can be a heavy burden.", "Universities could offer more scholarships.", "Some students miss their families."),
 ("What effect does plastic have on the oceans?", "Sea animals may swallow it and die.", "Shops give out many plastic bags.", "Recycling bins could be placed on beaches.", "Plastic is cheap to produce."),
]
E4 = [  # first link, correct next link, wrong x3
 ("Technology removes some traditional jobs.", "Workers have to learn new skills to keep earning an income.", "Workers no longer need any skills at all.", "Every employee therefore keeps the same position for life.", "Companies stop using computers."),
 ("Advertisements make new products look essential.", "Shoppers buy items they do not need and save less money.", "Shoppers spend much less than they used to.", "People repair their old items more often.", "Household waste falls sharply."),
 ("Young people spend their evenings watching foreign videos.", "They have less time for local customs, which weakens their sense of identity.", "They become experts in traditional music.", "They join more village festivals than before.", "Local artists receive far more students."),
 ("Parents read with their children every night.", "The children learn new words and feel more confident at school.", "The children lose the ability to concentrate.", "The children understand fewer words.", "Schools have to close their libraries."),
 ("Rents rise much faster than wages.", "Families have little money left for their basic needs.", "Families can save far more every month.", "Homes become affordable to everyone.", "Fewer people need to work."),
 ("A city opens free sports grounds in every district.", "More residents exercise regularly and enjoy better health.", "Residents become much less active.", "Hospitals immediately receive many more patients with obesity.", "People travel further to find a park."),
 ("Factories produce large quantities of cheap goods.", "More items are thrown away, which pollutes land and water.", "The amount of rubbish drops quickly.", "Natural resources increase every year.", "Rivers become cleaner."),
 ("Employees can work at a time that suits them.", "They manage family duties more easily and feel less stressed.", "They have to spend longer in traffic jams.", "Their family life becomes harder to organise.", "Their stress levels rise because they have more freedom to rest."),
 ("Craftspeople earn a good income from festivals.", "They are willing to train young people, so traditional skills survive.", "They abandon their craft as soon as possible.", "Young people are prevented from learning the skills.", "Traditional products disappear from the market."),
 ("Schools invite local artists to teach pupils.", "Pupils discover their heritage and feel proud of it.", "Pupils forget that their town has any traditions.", "Artists lose all contact with young people.", "Examinations are cancelled across the country."),
]
EX = [
 ("Exercise 1", "Hai câu hỏi yêu cầu viết về điều gì?", [(s, [a] + [x for x in (RJ, RS, RE, IH) if x != a], W1) for s, a in E1]),
 ("Exercise 2", "Chọn câu mở bài trả lời được cả hai câu hỏi.",
  [(s, [c, a, b, d], "Câu đúng trả lời cả hai câu hỏi. Các câu còn lại chỉ trả lời một câu hoặc không trả lời câu nào.") for s, c, a, b, d in E2]),
 ("Exercise 3", "Chọn câu trả lời đúng vào câu hỏi.",
  [(s, [c, a, b, d], "Câu đúng trả lời đúng từ để hỏi (lý do, ảnh hưởng hay cách làm). Các câu còn lại nói cùng chủ đề nhưng trả lời một câu hỏi khác.") for s, c, a, b, d in E3]),
 ("Exercise 4", "Chọn câu tiếp theo để hoàn thành chuỗi ý.",
  [(s, [c, a, b, d], "Câu đúng nối trực tiếp với ý trước và đi đến tiền bạc, sức khỏe, chất lượng sống hoặc phát triển bền vững.") for s, c, a, b, d in E4]),
]
GAPS = ("Exercise 5", "Hoàn thành hai đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["because", "convenient", "factor", "however", "mainly", "positive", "reason", "result", "therefore", "which"],
  "<b>More people are using public libraries again. Why is this? Is it a positive development?</b><br>The main [[reason]] is that books have become expensive. Families [[therefore]] borrow instead of buying, [[which]] saves money. Another [[factor]] is that modern libraries offer quiet desks and free internet. They are [[convenient]] places for students who live in noisy homes. In my view, this is a [[positive]] trend, [[because]] it gives poorer children the chance to learn. Some people argue, [[however]], that libraries cost too much to run. I disagree, [[mainly]] because educated citizens earn more, and as a [[result]] the whole economy benefits."),
 (["affect", "also", "another", "due", "effective", "encourage", "lead", "measures", "such", "tackle"],
  "<b>Many adults do not get enough sleep. Why does this happen, and what can be done?</b><br>Poor sleep is often [[due]] to long working hours. [[Another]] cause is the habit of using phones in bed. Too little rest can [[lead]] to serious illness and may [[affect]] concentration at work. Several [[measures]] could help. Companies could limit overtime to [[tackle]] the first cause. Doctors could [[also]] run campaigns that [[encourage]] people to switch off their screens early. An [[effective]] message would explain simple habits, [[such]] as going to bed at the same time every night."),
])
Q6 = ["main reason / obesity / poor diet", "another factor / advertising / children", "this / largely / because / long working hours", "in my view / positive development / two reasons",
      "trend / do / more harm / good", "one solution / offer / free classes", "parents / can / help / by / read", "government / could / fund / libraries",
      "important / children / learn / swim", "this / lead to / less sleep", "not only / festivals / entertain / but also / create jobs", "unless / schools / teach / traditions / forgotten"]

if __name__ == "__main__":
    print("models", JOB_N, BUY_N, CUL_N)
    assert min(JOB_N, BUY_N, CUL_N) >= 250
    EXS = shuffle(EX, 20261228)
    prac = "".join(render_mc(*e) for e in EXS) + render_gap(*GAPS)
    total = sum(len(e[2]) for e in EXS)
    items6 = '<div class="wgrid">' + "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(x)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(x)}"></textarea></div>' for i, x in enumerate(Q6)) + "</div>"
    wr, wjs = writing("gg_t2q_", "Writing Task 2: Two-Part Question Essays", "Exercise 6", "Viết câu trả lời", "Exercise 7", "Viết bài luận hoàn chỉnh", items6,
      '<p>Viết một câu học thuật từ mỗi nhóm từ khóa.</p><div class="note"><p><b>Ví dụ:</b> main reason / traffic jams / private cars → <i>The main reason for traffic jams is the growing number of private cars.</i></p></div>',
      '<p>Viết bài luận cho đề dưới đây, ít nhất 250 từ, theo bố cục bốn đoạn. Trả lời đầy đủ cả hai câu hỏi.</p>',
      '<div class="box" style="font-weight:400"><i>Many people today spend very little time outdoors in nature. Why is this? What effects does it have?</i></div>')
    prac += wr
    lead = ("<b class='k'>Bài luận hai câu hỏi</b> nêu một thực trạng và đặt <b class='k'>hai câu hỏi riêng</b> về nó. "
            "Bài viết phải trả lời đầy đủ cả hai, mỗi câu trong một đoạn thân bài.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 2: Two-Part Question Essays", "Bài luận hai câu hỏi", crumb, lead, S, prac, mc_js(total) + wjs))
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps")
