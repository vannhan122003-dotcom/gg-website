#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 2: Advantages and Disadvantages Essays · Bài luận ưu điểm và nhược điểm» (24/12/2026)."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from opinion_essay import E, exv, xo2, chain, model
OUT = os.path.join(D, "preview", "advantages-essay.html")
ALT = {'home-pro': 'A home office by a window', 'home-con': 'A laptop on a dark desk late at night', 'abroad-pro': 'A university campus in Europe', 'abroad-con': 'A small rented room with a suitcase, bills and coins', 'cash-pro': 'Paying by phone at a card machine', 'cash-con': 'A market stall with a box of cash', 'eating': 'A restaurant table with several dishes', 'museum': 'A spacious art gallery'}
def fig(cap, *names):
    imgs = "".join(f'<img src="ad-{n}.jpg" alt="{ALT[n]}" loading="lazy">' for n in names)
    return f'<figure class="tfig">{imgs}<figcaption>{cap}</figcaption></figure>'
def with_photos(essay, fg):      # photos sit beside the essay, under the question box
    i = essay.index('<p><span class="cl ')
    return essay[:i] + fg + essay[i:]

S = []
S.append(("A", "What Is an Advantages and Disadvantages Essay?", "Dạng bài ưu điểm và nhược điểm là gì?", f"""
<p><b>Bài luận ưu điểm và nhược điểm</b> (<i>advantages and disadvantages essay</i>) nêu một xu hướng hoặc một việc làm và yêu cầu xem xét mặt lợi và mặt hại của nó. Trước khi viết, cần đọc kỹ xem đề <b>có hỏi quan điểm hay không</b>.</p>
{h3("Three kinds of question", "Ba kiểu câu hỏi")}
<p><b>Chỉ bàn hai mặt.</b> Đề không hỏi quan điểm, nên bài viết trình bày lợi và hại một cách cân bằng.</p>
{exv(("What are the advantages and disadvantages of this trend?", "Xu hướng này có những ưu điểm và nhược điểm gì?"))}
<p><b>Mặt nào lớn hơn.</b> Đề hỏi ưu điểm có lớn hơn nhược điểm không (<i>outweigh</i>: nặng hơn, lớn hơn). Người viết <b>phải chọn một bên</b> và giữ nguyên đến cuối bài.</p>
{exv(("Do the advantages outweigh the disadvantages?", "Ưu điểm có lớn hơn nhược điểm không?"))}
<p><b>Tích cực hay tiêu cực.</b> Đề hỏi đây là thay đổi tốt hay xấu. Đây cũng là câu hỏi về quan điểm.</p>
{exv(("Is this a positive or negative development?", "Đây là sự phát triển tích cực hay tiêu cực?"))}
{h3("Useful language", "Cách diễn đạt cần dùng")}
<p>Thay đổi từ ngữ để bài không lặp <i>advantage</i> và <i>disadvantage</i> ở mọi câu.</p>
<p><b>Nói về mặt lợi</b></p>
{exv(("One major benefit of online banking is that it saves time.", "Một lợi ích lớn của ngân hàng trực tuyến là tiết kiệm thời gian."),
     ("The main advantage of city life is the wide choice of jobs.", "Ưu điểm chính của đời sống thành thị là có nhiều việc làm để chọn."),
     ("Another positive aspect of tourism is that it creates employment.", "Một mặt tích cực khác của du lịch là tạo ra việc làm."))}
<p><b>Nói về mặt hại</b></p>
{exv(("One serious drawback of private cars is air pollution.", "Một hạn chế nghiêm trọng của ô tô cá nhân là ô nhiễm không khí."),
     ("The main disadvantage of this policy is its high cost.", "Nhược điểm chính của chính sách này là chi phí cao."),
     ("A further problem with online study is the lack of direct contact.", "Một vấn đề nữa của học trực tuyến là thiếu tiếp xúc trực tiếp."))}
<p><b>So sánh hai mặt</b></p>
{exv(("I believe that the benefits clearly outweigh the drawbacks.", "Tôi tin rằng lợi ích rõ ràng lớn hơn hạn chế."),
     ("Although this trend has some drawbacks, its benefits are far more significant.", "Dù xu hướng này có vài hạn chế, lợi ích của nó quan trọng hơn nhiều."),
     ("In my view, this is largely a negative development.", "Theo tôi, đây phần lớn là một thay đổi tiêu cực."))}
{xo2(("This trend has many advantage.", "many đi với danh từ số nhiều", "This trend has many advantages.", "Xu hướng này có nhiều ưu điểm."),
     ("The benefits outweigh than the drawbacks.", "outweigh không đi với than", "The benefits outweigh the drawbacks.", "Lợi ích lớn hơn hạn chế."),
     ("There are a benefit of cycling.", "danh từ số ít dùng there is", "There is one clear benefit of cycling.", "Đạp xe có một lợi ích rõ ràng."))}
"""))

S.append(("B", "Planning the Essay", "Lập dàn ý", f"""
<p>Bài viết gồm bốn đoạn. Mỗi đoạn thân bài chỉ cần <b>hai ý</b>, nhưng mỗi ý phải được giải thích đến nơi.</p>
{table(["Đoạn", "Nhiệm vụ"], [
 ["<b>Introduction</b> · Mở bài", "Diễn đạt lại đề; nêu bài sẽ bàn hai mặt hoặc nêu quan điểm"],
 ["<b>Body 1</b> · Thân bài 1", "Một mặt (nếu có quan điểm: mặt mà người viết <b>không</b> chọn)"],
 ["<b>Body 2</b> · Thân bài 2", "Mặt còn lại (mặt người viết chọn, giải thích kỹ hơn)"],
 ["<b>Conclusion</b> · Kết bài", "Tóm tắt hai mặt; nhắc lại quan điểm nếu đề hỏi"]])}
{h3("The two-sentence introduction", "Mở bài hai câu")}
<p>Câu thứ nhất diễn đạt lại đề. Câu thứ hai phụ thuộc vào câu hỏi.</p>
{fig("Eating out instead of cooking at home", "eating")}
<p><b>Đề không hỏi quan điểm:</b> giới thiệu hai mặt.</p>
{exv(("Nowadays, more and more families are eating out instead of cooking at home.", "Ngày nay, ngày càng nhiều gia đình ăn ngoài thay vì nấu ở nhà."),
     ("This essay will examine both the benefits and the drawbacks of this habit.", "Bài viết sẽ xem xét cả lợi ích lẫn hạn chế của thói quen này."))}
<p><b>Đề hỏi mặt nào lớn hơn:</b> nêu quan điểm ngay.</p>
{exv(("In many countries, people now have children later in life.", "Ở nhiều nước, người ta hiện sinh con muộn hơn."),
     ("Although this choice brings some benefits, I believe that its drawbacks are greater.", "Dù lựa chọn này có vài lợi ích, tôi tin rằng hạn chế của nó lớn hơn."))}
<p><b>Đề hỏi tích cực hay tiêu cực:</b> trả lời thẳng.</p>
{fig("A museum with free entry", "museum")}
{exv(("A growing number of museums are offering free entry.", "Ngày càng nhiều bảo tàng mở cửa miễn phí."),
     ("In my opinion, this is a very positive development.", "Theo tôi, đây là một thay đổi rất tích cực."))}
{h3("Choosing your side", "Chọn bên")}
<p>Không có bên nào đúng hay sai. Hãy chọn bên mà người viết giải thích được rõ hơn. Mặt được chọn phải có ý <b>quan trọng hơn</b>, thường vì ảnh hưởng đến nhiều người hơn hoặc kéo dài lâu hơn.</p>
{exv(("Free museums cost the government money, but they give every child the chance to learn.", "Bảo tàng miễn phí làm chính phủ tốn tiền, nhưng cho mọi trẻ em cơ hội học hỏi."),
     ("Eating out saves time; however, doing so every day can seriously damage health.", "Ăn ngoài tiết kiệm thời gian; tuy nhiên, ăn mỗi ngày có thể hại sức khỏe nghiêm trọng."),
     ("Tourism may disturb residents, yet it provides an income for thousands of families.", "Du lịch có thể làm phiền cư dân, nhưng tạo thu nhập cho hàng nghìn gia đình."))}
{h3("Developing an idea", "Triển khai ý")}
<p>Mỗi lợi ích hay hạn chế được giải thích bằng <b>chuỗi nguyên nhân – kết quả</b>, đi đến một trong bốn yếu tố cuối cùng.</p>
{chain("money",
 ("Advantage", "Online shops pay less rent → lower prices → families save money", "Cửa hàng trực tuyến trả ít tiền thuê → giá thấp hơn → gia đình tiết kiệm tiền"),
 ("Disadvantage", "Small shops lose customers → closures → sellers lose their income", "Cửa hàng nhỏ mất khách → đóng cửa → người bán mất thu nhập"))}
{chain("health",
 ("Advantage", "More people cycle → regular exercise → a lower risk of heart disease", "Nhiều người đạp xe hơn → vận động đều → giảm nguy cơ bệnh tim"),
 ("Disadvantage", "More screen time → less physical activity → a higher risk of obesity", "Dùng màn hình nhiều hơn → ít vận động → tăng nguy cơ béo phì"))}
{chain("well",
 ("Advantage", "No daily commute → more free time → less stress", "Không phải đi lại hằng ngày → thêm thời gian rảnh → bớt căng thẳng"),
 ("Disadvantage", "Very long working hours → little time with family → a poorer quality of life", "Làm việc quá nhiều giờ → ít thời gian cho gia đình → chất lượng sống giảm"))}
{chain("green",
 ("Advantage", "More people take the bus → fewer cars → lower carbon emissions", "Nhiều người đi xe buýt → ít ô tô → giảm khí thải carbon"),
 ("Disadvantage", "Cheap flights → more air travel → more greenhouse gases", "Vé máy bay rẻ → đi máy bay nhiều hơn → thêm khí nhà kính"))}
"""))

HOME, HOME_N = model("In many countries, more and more employees are working from home. What are the advantages and disadvantages of this trend?", [
 ("Introduction", "In many parts of the world, a growing number of people now do their jobs from home instead of travelling to an office. This essay will examine both the benefits and the drawbacks of this change.",
  "Ở nhiều nơi trên thế giới, ngày càng nhiều người làm việc tại nhà thay vì đến văn phòng. Bài viết sẽ xem xét cả lợi ích lẫn hạn chế của thay đổi này."),
 ("Body 1", "Working from home has two clear advantages. The first is that it saves a great deal of time and money. Employees no longer have to sit in traffic or pay for fuel, parking and lunches in the city. Over a year, these savings can make a real difference to a family budget. The second advantage concerns the environment. When fewer people drive to work every morning, the roads become less crowded and vehicles release less exhaust gas. As a result, the air in large cities is likely to become cleaner, which supports sustainable development.",
  "Làm việc tại nhà có hai ưu điểm rõ ràng. Thứ nhất, nó tiết kiệm rất nhiều thời gian và tiền bạc. Nhân viên không còn phải kẹt xe hay trả tiền xăng, gửi xe và ăn trưa ở trung tâm. Sau một năm, khoản tiết kiệm này tạo khác biệt thật sự cho ngân sách gia đình. Ưu điểm thứ hai liên quan đến môi trường. Khi ít người lái xe đi làm mỗi sáng, đường bớt đông và xe cộ thải ít khí hơn. Nhờ đó, không khí ở các thành phố lớn có thể sạch hơn, góp phần phát triển bền vững."),
 ("Body 2", "However, there are also serious disadvantages. One of them is that staff have far less contact with their colleagues. Spending the whole week alone in the same room can make people feel isolated, and this may gradually harm their mental health. It is also more difficult for new workers to learn skills when they cannot watch experienced people. Another drawback is that the line between work and private life becomes unclear. Many employees answer messages late at night because their computer is always nearby. This habit reduces the time available for rest and family and raises their level of stress.",
  "Tuy nhiên, cũng có những nhược điểm nghiêm trọng. Một trong số đó là nhân viên ít tiếp xúc với đồng nghiệp hơn nhiều. Ở một mình trong cùng một căn phòng suốt tuần có thể khiến người ta thấy cô lập, dần dần ảnh hưởng đến sức khỏe tinh thần. Người mới cũng khó học kỹ năng khi không được quan sát người có kinh nghiệm. Hạn chế khác là ranh giới giữa công việc và đời tư trở nên mờ nhạt. Nhiều người trả lời tin nhắn đến khuya vì máy tính luôn ở cạnh. Thói quen này giảm thời gian nghỉ ngơi và cho gia đình, làm tăng căng thẳng."),
 ("Conclusion", "In conclusion, home working can lower costs and reduce pollution, but it may also leave people isolated and unable to switch off. Employers can limit these problems by asking staff to meet in the office on some days.",
  "Tóm lại, làm việc tại nhà có thể giảm chi phí và ô nhiễm, nhưng cũng có thể khiến người ta cô lập và khó dứt khỏi công việc. Người sử dụng lao động có thể hạn chế những vấn đề này bằng cách yêu cầu nhân viên gặp nhau tại văn phòng vào một số ngày."),
], "work")
ABROAD, ABROAD_N = model("An increasing number of students are choosing to study in another country. Do the advantages of this trend outweigh the disadvantages?", [
 ("Introduction", "These days, more young people than ever are leaving their home countries to attend university abroad. Although this choice has some disadvantages, I believe that its benefits are far greater.",
  "Ngày nay, hơn bao giờ hết, nhiều người trẻ rời quê hương để học đại học ở nước ngoài. Dù lựa chọn này có vài hạn chế, tôi tin rằng lợi ích của nó lớn hơn nhiều."),
 ("Body 1", "Admittedly, studying overseas can be difficult. The most obvious problem is the cost, since tuition fees and rent in another country are often very high. Some families have to borrow money or spend savings that were collected over many years. In addition, students may struggle with a new language and unfamiliar customs. Those who find it hard to make friends can suffer from stress, especially during their first few months. Being far from relatives also means that there is nobody nearby to help when they are ill or worried, which adds to their anxiety.",
  "Phải thừa nhận rằng du học có thể khó khăn. Vấn đề rõ nhất là chi phí, vì học phí và tiền thuê nhà ở nước ngoài thường rất cao. Một số gia đình phải vay mượn hoặc dùng khoản tiết kiệm tích góp nhiều năm. Ngoài ra, sinh viên có thể gặp khó với ngôn ngữ mới và phong tục lạ. Người khó kết bạn có thể bị căng thẳng, nhất là trong vài tháng đầu. Sống xa người thân cũng có nghĩa là không có ai ở gần giúp đỡ khi ốm đau hay lo lắng, khiến họ càng bất an hơn."),
 ("Body 2", "Nevertheless, I think that the advantages are more important because they last much longer. Firstly, students can gain access to courses, equipment and teaching methods that may not be available at home. A qualification from a respected university often helps graduates to find better jobs and earn higher salaries, so the money spent can be recovered over their careers. Secondly, living abroad makes young people more independent. They must manage their own budget, solve daily problems and communicate with people from different cultures. These skills increase their confidence and remain useful throughout their adult lives. Many graduates also return home with new knowledge, which can help their own country to develop. For example, a doctor trained overseas may introduce better treatments, which improves public health.",
  "Tuy vậy, tôi cho rằng ưu điểm quan trọng hơn vì chúng kéo dài lâu hơn nhiều. Thứ nhất, sinh viên được tiếp cận chương trình, thiết bị và phương pháp giảng dạy mà trong nước có thể chưa có. Bằng cấp từ một đại học uy tín thường giúp người tốt nghiệp tìm việc tốt hơn và lương cao hơn, nên tiền đã chi có thể được thu lại trong sự nghiệp. Thứ hai, sống ở nước ngoài giúp người trẻ tự lập hơn. Họ phải tự quản lý chi tiêu, giải quyết chuyện hằng ngày và giao tiếp với người thuộc nhiều nền văn hóa. Những kỹ năng này làm tăng sự tự tin và còn hữu ích suốt đời. Nhiều người cũng trở về với kiến thức mới, giúp đất nước phát triển. Ví dụ, một bác sĩ được đào tạo ở nước ngoài có thể đưa về phương pháp điều trị tốt hơn, giúp cải thiện sức khỏe cộng đồng."),
 ("Conclusion", "In conclusion, although overseas study is expensive and sometimes stressful, I am convinced that better career prospects and greater independence make it worthwhile.",
  "Tóm lại, dù du học tốn kém và đôi khi căng thẳng, tôi tin rằng triển vọng nghề nghiệp tốt hơn và sự tự lập khiến nó đáng giá."),
], "education")
CASH, CASH_N = model("In many places, people are paying by card or phone instead of using cash. Is this a positive or negative development?", [
 ("Introduction", "In recent years, digital payments have rapidly replaced notes and coins in shops, markets and cafés. In my opinion, this is mainly a positive development, even though it creates difficulties for some people.",
  "Những năm gần đây, thanh toán điện tử nhanh chóng thay thế tiền giấy và tiền xu ở cửa hàng, chợ và quán cà phê. Theo tôi, đây chủ yếu là một thay đổi tích cực, dù gây khó khăn cho một số người."),
 ("Body 1", "On the one hand, a society without cash can exclude certain groups. Many elderly people are not familiar with smartphones and may feel anxious when a shop refuses their money. People in remote areas can also face problems if the internet connection is weak. Furthermore, when payment takes only one touch, some shoppers spend more than they intend to and later find that they are in debt. Small traders may also have to pay bank fees, which reduces their already limited profits.",
  "Một mặt, xã hội không tiền mặt có thể loại trừ một số nhóm người. Nhiều người cao tuổi không quen dùng điện thoại thông minh và có thể lo lắng khi cửa hàng từ chối tiền mặt. Người ở vùng xa cũng gặp khó nếu mạng yếu. Hơn nữa, khi trả tiền chỉ cần một chạm, một số người mua sắm chi nhiều hơn dự định và sau đó mắc nợ. Người buôn bán nhỏ còn có thể phải trả phí ngân hàng, làm giảm khoản lãi vốn đã ít ỏi."),
 ("Body 2", "On the other hand, I believe that the benefits are more significant. The first is safety. People who carry little money are less attractive to thieves, and a lost card can be blocked within minutes, whereas stolen cash is rarely recovered. Shop owners are also less likely to be robbed. The second benefit is convenience. Customers can pay in a few seconds without counting change, which shortens queues. Every payment is recorded automatically, so families can check where their money goes and plan their spending more carefully. Businesses can use the same records to manage their accounts, saving hours of work each week and reducing costly mistakes. This allows owners to spend more time serving their customers, which can raise their income.",
  "Mặt khác, tôi tin rằng lợi ích đáng kể hơn. Thứ nhất là an toàn. Người mang ít tiền mặt ít bị kẻ trộm nhắm đến, thẻ mất có thể khóa trong vài phút, còn tiền mặt bị trộm hiếm khi lấy lại được. Chủ cửa hàng cũng ít bị cướp hơn. Thứ hai là sự tiện lợi. Khách trả tiền trong vài giây mà không phải đếm tiền thối, giúp bớt xếp hàng. Mọi giao dịch được ghi lại tự động, nên gia đình biết tiền đi đâu và chi tiêu cẩn thận hơn. Doanh nghiệp dùng chính các ghi chép đó để quản lý sổ sách, tiết kiệm nhiều giờ mỗi tuần và giảm sai sót tốn kém. Nhờ đó, chủ cửa hàng có thêm thời gian phục vụ khách và có thể tăng thu nhập."),
 ("Conclusion", "In conclusion, I consider the move away from cash to be largely beneficial because it makes payment safer and easier. However, shops should still accept notes and coins until everyone is able to pay digitally.",
  "Tóm lại, tôi cho rằng việc bỏ dần tiền mặt phần lớn có lợi vì giúp thanh toán an toàn và dễ dàng hơn. Tuy nhiên, cửa hàng vẫn nên nhận tiền mặt cho đến khi mọi người đều trả điện tử được."),
], "money")
S.append(("C", "Writing the Essay", "Viết bài hoàn chỉnh", f"""
<p>Ba bài mẫu dưới đây trả lời ba kiểu câu hỏi. Chú ý: bài thứ nhất không nêu quan điểm, hai bài sau nêu quan điểm ngay ở mở bài.</p>
{h3("Advantages and disadvantages", "Bài mẫu: bàn hai mặt")}
{with_photos(HOME, fig("<b>Benefit:</b> no daily journey to work.<br><b>Drawback:</b> work follows people into the night.", "home-pro", "home-con"))}
{h3("Do the advantages outweigh?", "Bài mẫu: mặt nào lớn hơn")}
{with_photos(ABROAD, fig("<b>Benefit:</b> access to good universities.<br><b>Drawback:</b> high living costs.", "abroad-pro", "abroad-con"))}
{h3("Positive or negative?", "Bài mẫu: tích cực hay tiêu cực")}
{with_photos(CASH, fig("<b>Benefit:</b> quick and safe payment.<br><b>Drawback:</b> small traders may depend on cash.", "cash-pro", "cash-con"))}
{h3("Common mistakes", "Lỗi thường gặp")}
{xo2(("This essay will look at both sides.", "đề hỏi outweigh mà không nêu quan điểm", "I believe that the advantages outweigh the disadvantages.", "Tôi tin rằng ưu điểm lớn hơn nhược điểm."),
     ("In my opinion, this is a bad trend.", "đề chỉ hỏi ưu và nhược điểm", "This essay will examine the benefits and drawbacks of this trend.", "Bài viết sẽ xem xét lợi ích và hạn chế của xu hướng này."),
     ("There are many advantages, such as cheap, fast, easy and fun.", "liệt kê mà không giải thích", "The main advantage is the low cost, which allows students to save money.", "Ưu điểm chính là chi phí thấp, giúp sinh viên tiết kiệm tiền."))}
"""))

# ---------------- PRACTICE ----------------
BS, OW, PN, AG = "Bàn hai mặt, không nêu quan điểm", "Nêu mặt nào lớn hơn", "Nêu đây là thay đổi tích cực hay tiêu cực", "Nêu mức độ đồng ý với một ý kiến"
E1 = [("What are the advantages and disadvantages of this?", BS), ("Do the benefits outweigh the drawbacks?", OW),
      ("Is this a positive or a negative trend?", PN), ("To what extent do you agree or disagree?", AG),
      ("What are the benefits and drawbacks of living in a large city?", BS), ("Do the disadvantages of this outweigh the advantages?", OW),
      ("Do you think this is a good or a bad development?", PN), ("Do you agree or disagree with this view?", AG),
      ("What are the pros and cons of this policy?", BS), ("Are there more benefits than problems?", OW),
      ("Is this change beneficial or harmful for society?", PN), ("How far do you agree with this statement?", AG)]
W1 = "Từ chỉ dạng đề: <i>advantages and disadvantages</i> (bàn hai mặt), <i>outweigh</i> và <i>more ... than</i> (so sánh hai mặt), <i>positive or negative</i> (đánh giá), <i>agree or disagree</i> (đồng ý hay không)."
ADV = "Đáp án đúng là một lợi ích thật sự của việc được nêu. Các câu còn lại là hạn chế hoặc không liên quan."
DIS = "Đáp án đúng là một hạn chế thật sự của việc được nêu. Các câu còn lại là lợi ích hoặc không liên quan."
E2 = [  # question, correct, wrong x3, why
 ("Một lợi ích của việc đạp xe đi làm:", "It provides regular exercise.", "Riders get wet when it rains.", "Cycling is slow over long distances.", "Cyclists may arrive sweaty on hot days.", ADV),
 ("Một hạn chế của việc đạp xe đi làm:", "Cyclists are exposed to bad weather.", "It costs very little.", "It produces no exhaust fumes.", "It reduces traffic in city centres.", DIS),
 ("Một lợi ích của học trực tuyến:", "Students can study at any time.", "Learners have little contact with classmates.", "A weak connection interrupts lessons.", "Some families cannot afford a computer.", ADV),
 ("Một hạn chế của học trực tuyến:", "Some learners find it hard to concentrate.", "No travel to school is needed.", "Recorded lessons can be watched again.", "Courses are often cheaper than classroom ones.", DIS),
 ("Một lợi ích của du lịch quốc tế đối với nước đón khách:", "It creates jobs for local people.", "Famous sites become overcrowded.", "Rents rise for residents.", "Litter increases on popular beaches.", ADV),
 ("Một hạn chế của du lịch quốc tế đối với nước đón khách:", "Natural areas can be damaged by crowds.", "Hotels employ many workers.", "Visitors spend money in local shops.", "Local crafts find new buyers.", DIS),
 ("Một lợi ích của đồ ăn nhanh:", "Busy people can eat quickly.", "It often contains too much salt.", "It produces a lot of packaging.", "Many meals lack fresh vegetables.", ADV),
 ("Một hạn chế của đồ ăn nhanh:", "Eating it often can lead to weight gain.", "It is usually cheap.", "Meals are ready within minutes.", "It is convenient for travellers.", DIS),
 ("Một lợi ích của việc sống ở thành phố:", "There are more job opportunities.", "Housing is very expensive.", "Traffic is often heavy.", "Green spaces are often limited.", ADV),
 ("Một hạn chế của việc sống ở thành phố:", "Air pollution is often worse.", "Hospitals are close by.", "Public transport is frequent.", "There is a wide range of entertainment.", DIS),
 ("Một lợi ích của mạng xã hội:", "People can keep in touch across long distances.", "False information spreads quickly.", "Users may lose sleep.", "Online bullying can affect teenagers.", ADV),
 ("Một hạn chế của mạng xã hội:", "Private information may be misused.", "Messages arrive instantly.", "Small businesses can advertise cheaply.", "Urgent news can reach people quickly.", DIS),
]
E3 = [  # question (Đề + đoạn), correct thesis / topic sentence, wrong x3
 ("Đề: What are the advantages and disadvantages of zoos? Chọn câu luận đề.", "This essay will examine both the benefits and the drawbacks of zoos.", "I completely agree that zoos should be closed.", "Zoos play an important role in protecting rare animals.", "This essay will suggest ways to improve zoos."),
 ("Đề: Do the advantages of tourism outweigh the disadvantages? Chọn câu luận đề.", "I believe that the benefits of tourism are greater than its drawbacks.", "This essay will look at some facts about tourism.", "Tourism has both advantages and disadvantages.", "Governments should build more hotels for tourists."),
 ("Đề: Is online shopping a positive or negative development? Chọn câu luận đề.", "In my opinion, this is largely a positive development.", "Online shopping has grown rapidly in recent years.", "This essay will explain why people shop online.", "Online shopping has both good and bad points."),
 ("Đề: Do the disadvantages of car ownership outweigh the advantages? Chọn câu luận đề.", "I believe that the problems caused by private cars are greater than their benefits.", "Private cars have become more common in recent decades.", "This essay will suggest ways to reduce traffic.", "Private cars have both advantages and disadvantages."),
 ("Đề: Is living alone a positive or negative trend? Chọn câu luận đề.", "I consider this to be mainly a negative trend.", "More and more people are living alone.", "This essay will explain why people live alone.", "Living alone has both good and bad points."),
 ("Đề: tiền mặt và thanh toán điện tử. Chọn câu chủ đề cho đoạn thân bài về mặt lợi.", "Digital payment offers two important benefits.", "Digital payment has several drawbacks.", "Digital payment began to spread some years ago.", "Governments should control banks more strictly."),
 ("Đề: tiền mặt và thanh toán điện tử. Chọn câu chủ đề cho đoạn thân bài về mặt hại.", "Nevertheless, a society without cash can cause difficulties.", "Card payment is both quick and safe.", "This essay has now discussed both sides.", "There are several reasons why people use cards."),
 ("Đề: du học. Chọn câu chủ đề cho đoạn thân bài về mặt lợi.", "Studying abroad can bring long-term advantages.", "Studying abroad places a heavy burden on some families.", "The number of overseas students has increased.", "Universities should lower their tuition fees."),
 ("Đề: du học. Chọn câu chủ đề cho đoạn thân bài về mặt hại.", "On the other hand, overseas study has some drawbacks.", "Overseas study opens the door to better careers.", "There are several reasons why students go abroad.", "Governments should offer more scholarships."),
 ("Đề: làm việc tại nhà. Chọn câu chủ đề cho đoạn thân bài về mặt lợi.", "Working from home has clear benefits for employees.", "Working from home can leave employees isolated.", "Employers should install better office equipment.", "The number of home workers is rising."),
]
E4 = [  # first link, correct next link, wrong x3
 ("Employees do not need to travel to an office.", "They save money on fuel, which helps their family budget.", "They must spend more money on train tickets.", "They arrive at the office more tired than before.", "Employers therefore open larger office buildings."),
 ("Cheap flights allow more people to travel by air.", "Planes release more greenhouse gases, which harms the environment.", "Fewer planes are needed, so the air becomes cleaner.", "Travellers lose interest in visiting other countries.", "Air travel therefore has no effect on the climate."),
 ("Many children play video games for several hours a day.", "They do little exercise, which increases their risk of obesity.", "They therefore spend much more time playing sport outdoors.", "Their physical fitness improves rapidly.", "They consequently spend more time reading books."),
 ("A city offers free entry to its museums.", "Low-income families can visit, which improves their quality of life.", "Fewer families are able to afford a visit.", "Museums become places that only wealthy people visit.", "Schools therefore stop teaching history."),
 ("Online shops do not pay for expensive premises.", "They can charge lower prices, so buyers save money.", "They must charge much higher prices than city stores.", "Customers have to travel further to buy goods.", "This makes prices much harder to compare."),
 ("Staff work alone at home all week.", "They may feel isolated, which can harm their mental health.", "They meet many more colleagues face to face.", "Teamwork in the office becomes much stronger.", "Their employers therefore rent more office space."),
 ("More commuters choose to travel by bus.", "There are fewer cars on the road, so emissions fall.", "There are many more private cars, so the air improves.", "Traffic jams become far worse than before.", "Fuel consumption in the city rises sharply."),
 ("Students live in another country for several years.", "They learn to manage daily life, which makes them more confident.", "They never need to make any decisions themselves.", "They remain completely dependent on their parents.", "Their ability to communicate becomes weaker."),
 ("Shoppers can pay with a single touch of a phone.", "Some spend more than they planned and fall into debt.", "It becomes impossible for them to buy anything.", "Their savings grow much faster as a result.", "Shops therefore stop selling expensive goods."),
 ("Factories replace many workers with machines.", "Some employees lose their jobs and therefore their income.", "Every worker immediately receives a higher salary.", "Unemployment in the area disappears completely.", "Every family earns more from factory work."),
 ("Tourists arrive in a small town in large numbers.", "Local restaurants earn more, so residents' incomes rise.", "Restaurants lose all their customers.", "Residents find it harder to earn any money.", "Hotels therefore close because of low demand."),
 ("People check work messages late at night.", "They have less time to rest, which raises their stress levels.", "They sleep longer and feel unusually relaxed.", "Their family life becomes much richer.", "Their working day becomes noticeably shorter."),
]
EX = [
 ("Exercise 1", "Đề bài yêu cầu làm gì?", [(s, [a] + [x for x in (BS, OW, PN, AG) if x != a], W1) for s, a in E1]),
 ("Exercise 2", "Chọn đúng lợi ích hoặc hạn chế.", [(s, [c, a, b, d], w) for s, c, a, b, d, w in E2]),
 ("Exercise 3", "Chọn câu luận đề hoặc câu chủ đề phù hợp.",
  [(s, [c, a, b, d], "Câu đúng trả lời đúng điều đề bài hoặc đoạn văn yêu cầu.") for s, c, a, b, d in E3]),
 ("Exercise 4", "Chọn câu tiếp theo để hoàn thành chuỗi ý.",
  [(s, [c, a, b, d], "Câu đúng nối trực tiếp với ý trước và đi đến tiền bạc, sức khỏe, chất lượng sống hoặc phát triển bền vững.") for s, c, a, b, d in E4]),
]
GAPS = ("Exercise 5", "Hoàn thành hai đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["because", "benefit", "drawback", "however", "lead", "outweigh", "result", "such", "therefore", "which"],
  "<b>More people are choosing to live in city centres. Do the advantages outweigh the disadvantages?</b><br>Living in a city centre has one clear [[benefit]]: residents are close to their work. They can [[therefore]] walk or cycle, [[which]] improves their health. Services [[such]] as hospitals and schools are also nearby. The main [[drawback]] is the high cost of housing. Many people pay a large part of their salary in rent [[because]] space is limited. As a [[result]], they save very little. Heavy traffic can also [[lead]] to noise and dirty air. In my view, [[however]], the advantages [[outweigh]] the disadvantages."),
 (["addition", "admittedly", "contrast", "due", "negative", "nevertheless", "offer", "positive", "reduce", "spend"],
  "<b>Children now use tablets at school. Is this a positive or negative development?</b><br>[[Admittedly]], tablets have some weak points. Pupils may [[spend]] lesson time on games, and tired eyes are common [[due]] to long hours in front of a screen. In [[addition]], the devices are expensive to repair. [[Nevertheless]], I believe that this is mainly a [[positive]] change. Tablets [[offer]] videos and exercises that make difficult subjects clearer. In [[contrast]] to printed books, their content can be updated quickly. They also [[reduce]] the weight of school bags. The [[negative]] effects can be limited if teachers set clear rules."),
])
Q6 = ["main advantage / online banking / save time", "one drawback / car ownership / pollution", "benefits / outweigh / drawbacks", "although / flights / cheap / harm / environment",
      "working from home / allow / employees / save money", "tourism / lead to / crowded / sites", "positive development / because / museums / free", "one problem / social media / false information",
      "not only / cycling / cheap / healthy", "despite / high cost / studying abroad / popular", "whereas / cities / jobs / villages / quiet", "this trend / result in / isolation"]

if __name__ == "__main__":
    assert min(HOME_N, ABROAD_N, CASH_N) >= 250, (HOME_N, ABROAD_N, CASH_N)
    EXS = shuffle(EX, 20261227)
    prac = "".join(render_mc(*e) for e in EXS) + render_gap(*GAPS)
    total = sum(len(e[2]) for e in EXS)
    items6 = '<div class="wgrid">' + "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(x)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(x)}"></textarea></div>' for i, x in enumerate(Q6)) + "</div>"
    wr, wjs = writing("gg_t2a_", "Writing Task 2: Advantages and Disadvantages Essays", "Exercise 6", "Viết câu nêu lợi ích và hạn chế", "Exercise 7", "Viết bài luận hoàn chỉnh", items6,
      '<p>Viết một câu học thuật từ mỗi nhóm từ khóa.</p><div class="note"><p><b>Ví dụ:</b> main advantage / cycling / low cost → <i>The main advantage of cycling is its low cost.</i></p></div>',
      '<p>Viết bài luận cho đề dưới đây, ít nhất 250 từ, theo bố cục bốn đoạn. Đề có hỏi quan điểm, nên hãy nêu rõ ở mở bài và giữ nguyên đến kết bài.</p>',
      '<div class="box" style="font-weight:400"><i>In many countries, people are living longer than ever before. Do the advantages of this trend outweigh the disadvantages?</i></div>')
    prac += wr
    lead = ("<b class='k'>Bài luận ưu điểm và nhược điểm</b> yêu cầu xem xét <b class='k'>mặt lợi</b> và <b class='k'>mặt hại</b> của một xu hướng. "
            "Một số đề còn hỏi mặt nào lớn hơn, và khi đó người viết phải nêu rõ quan điểm.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 2: Advantages and Disadvantages Essays", "Bài luận ưu điểm và nhược điểm", crumb, lead, S, prac, mc_js(total) + wjs))
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 essay; models", HOME_N, ABROAD_N, CASH_N, "words")
