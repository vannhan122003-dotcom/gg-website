#!/usr/bin/env python3
"""PRIVATE preview of «Coherence and Cohesion · Tính mạch lạc và liên kết» (14/12/2026).
Source: Mr. Nhan's COHERENCE COHESION lesson (Pre H 01/07/2026) + Band 6+ ver.1.0 Unit 4 (unity, consistent pronoun, chain).
Linking words are taught in Paragraph Structure / a later Transitions lesson, so here they are only mentioned."""
import html, itertools, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from lesson_kit import _plain
OUT = os.path.join(D, "preview", "coherence-and-cohesion.html")
def blue(s): return f'<span class="cl ind">{s}</span>'
def orange(s): return f'<span class="cl dep">{s}</span>'
def lab(s): return f" <span class='vi'>[{s}]</span>"
def E(*pairs):                       # (English, Vietnamese) examples
    return '<ul class="ex">' + "".join(f'<li>{e}<span class="tv">{v}</span></li>' for e, v in pairs) + "</ul>"
def X(*rows):                        # (wrong, vi, right, vi)
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}<span class="tv">{wv}</span><span class="o">✓</span> {r}<span class="tv">{rv}</span></li>' for w, wv, r, rv in rows) + "</ul>"
B, O = blue, orange
S = []
S.append(("A", "What Are Coherence and Cohesion?", "Coherence và cohesion là gì?", f"""
<p><i>Coherence and Cohesion</i> là một trong bốn tiêu chí chấm điểm IELTS Writing và chiếm 25% số điểm của mỗi bài viết. Hai khái niệm này đi cùng nhau nhưng không giống nhau.</p>
{h3("Coherence", "Tính mạch lạc")}
<p><b>Coherence</b> nói về <b>ý</b>: các ý cùng phục vụ một chủ đề và được sắp xếp theo thứ tự hợp lý, nên người đọc hiểu ngay mà không phải đọc lại. Trong mỗi ví dụ đúng dưới đây, câu sau phát triển ý của câu trước.</p>
{X(("Many people are moving to cities. Pollution is a serious problem. Public transport is used by many commuters.", "Nhiều người đang chuyển đến thành phố. Ô nhiễm là một vấn đề nghiêm trọng. Nhiều người đi làm sử dụng phương tiện công cộng. (ba ý rời rạc)",
    "Many people are moving to cities in search of better jobs. This trend puts more vehicles on the roads and increases air pollution. One solution is to encourage commuters to use public transport.", "Nhiều người đang chuyển đến thành phố để tìm việc làm tốt hơn. Xu hướng này khiến có nhiều xe cộ hơn trên đường và làm tăng ô nhiễm không khí. Một giải pháp là khuyến khích người đi làm sử dụng phương tiện công cộng."),
   ("Fast food is cheap. Fruit contains vitamins. Obesity is common in many countries.", "Đồ ăn nhanh rẻ. Trái cây chứa vitamin. Béo phì phổ biến ở nhiều nước. (ba ý rời rạc)",
    "Fast food is cheap, so many people eat it regularly. This habit increases the risk of obesity.", "Đồ ăn nhanh rẻ nên nhiều người ăn thường xuyên. Thói quen này làm tăng nguy cơ béo phì."),
   ("Online courses are popular. Some teachers are strict. Many students have laptops.", "Các khóa học trực tuyến phổ biến. Một số giáo viên nghiêm khắc. Nhiều sinh viên có máy tính xách tay. (ba ý rời rạc)",
    "Online courses are popular because they are flexible. Students can watch the lessons at any time and study around a full-time job.", "Các khóa học trực tuyến phổ biến vì linh hoạt. Học viên có thể xem bài giảng bất cứ lúc nào và vừa học vừa làm việc toàn thời gian."))}
{h3("Cohesion", "Tính liên kết")}
<p><b>Cohesion</b> nói về <b>ngôn ngữ</b>: các câu được nối với nhau bằng từ vựng và ngữ pháp. Ba công cụ chính là từ nối (<i>linking words</i>), từ thay thế (<i>reference words</i>) như <i>it, they, this, these</i>, và từ đồng nghĩa (<i>synonyms</i>). Trong bài này, phần được nhắc lại có màu {B("xanh")}, từ dùng để nhắc lại có màu {O("cam")}.</p>
{E((f"{B('Electric buses')} produce no exhaust fumes. {O('They')} are also quieter than diesel buses.", "Xe buýt điện không thải khói. Chúng cũng chạy êm hơn xe buýt chạy dầu."),
   (f"{B('The city offers free bus travel to students.')} {O('This policy')} encourages young people to use public transport.", "Thành phố miễn phí xe buýt cho học sinh, sinh viên. Chính sách này khuyến khích người trẻ sử dụng phương tiện công cộng."),
   (f"{B('Elderly people')} often live alone. {O('Older residents')} therefore need community activities.", "Người cao tuổi thường sống một mình. Vì vậy, những cư dân lớn tuổi cần có các hoạt động cộng đồng."))}
{note("Từ nối không thể sửa một đoạn văn có ý rời rạc. Hãy sắp xếp ý trước, sau đó mới dùng từ ngữ để liên kết các câu.")}
{h3("The same paragraph before and after", "Cùng một đoạn văn trước và sau khi sửa")}
<p>Đoạn thứ nhất đúng ngữ pháp nhưng nhảy từ tốc độ sang sự tiện lợi, giá vé rồi đến ứng dụng. Đoạn thứ hai chỉ giữ một ý chính là lợi ích của phương tiện công cộng, và mỗi câu nối tiếp câu trước.</p>
{X(("Public transport is an important part of city life. It helps people go to work or school. Trains are faster than buses. Some people use motorbikes because they are convenient. Ticket prices are sometimes too high. People also use apps to plan their trips.", "Phương tiện công cộng là một phần quan trọng của đời sống đô thị. Nó giúp mọi người đi làm hoặc đi học. Tàu nhanh hơn xe buýt. Một số người đi xe máy vì tiện. Giá vé đôi khi quá cao. Mọi người cũng dùng ứng dụng để lên kế hoạch chuyến đi.",
    f"Public transport benefits both city residents and the environment. {B('Buses and trains')} carry large numbers of passengers at a low cost, so {O('they')} help workers to save money on travel. {O('They')} also reduce {B('the number of private vehicles')} on the roads. {O('This reduction')} leads to lower carbon emissions and cleaner air.", "Phương tiện công cộng mang lại lợi ích cho cả cư dân thành phố và môi trường. Xe buýt và tàu chở được nhiều hành khách với chi phí thấp, nên giúp người lao động tiết kiệm tiền đi lại. Chúng cũng làm giảm số lượng xe cá nhân trên đường. Sự sụt giảm này giúp giảm lượng khí thải carbon và làm không khí sạch hơn."))}
"""))
S.append(("B", "Logical Order", "Trình tự hợp lý", f"""
<p>Một đoạn văn mạch lạc đi theo một trình tự rõ ràng. Ba trình tự dưới đây rất hữu ích trong IELTS Writing Task 2.</p>
{h3("General to specific", "Từ khái quát đến cụ thể")}
<p>Câu đầu nêu ý khái quát. Các câu sau thu hẹp dần: giải thích, rồi đưa ví dụ cụ thể.</p>
{E(("Regular exercise improves physical health. It strengthens the heart and the muscles. For example, thirty minutes of fast walking a day can lower the risk of heart disease.", "Tập thể dục đều đặn cải thiện sức khỏe thể chất. Nó giúp tim và cơ bắp khỏe hơn. Ví dụ, đi bộ nhanh ba mươi phút mỗi ngày có thể làm giảm nguy cơ mắc bệnh tim."),
   ("Tourism supports local economies. Visitors spend money on accommodation, food and transport. In many coastal towns, for instance, hotels and restaurants are the main employers.", "Du lịch hỗ trợ kinh tế địa phương. Du khách chi tiền cho chỗ ở, ăn uống và đi lại. Chẳng hạn, ở nhiều thị trấn ven biển, khách sạn và nhà hàng là nơi tạo ra nhiều việc làm nhất."),
   ("Technology makes learning more flexible. Students can now study outside the classroom. Recorded lessons, for example, allow them to review difficult topics at home.", "Công nghệ giúp việc học linh hoạt hơn. Học sinh, sinh viên giờ đây có thể học ngoài lớp. Ví dụ, các bài giảng ghi sẵn cho phép họ ôn lại những chủ đề khó tại nhà."))}
{h3("Cause to effect", "Từ nguyên nhân đến kết quả")}
<p>Mỗi câu là kết quả của câu trước, giống như các mắt xích của một sợi dây chuyền. Không bỏ qua mắt xích ở giữa. Mắt xích cuối nên chạm tới tiền bạc, sức khỏe, hạnh phúc hoặc phát triển bền vững.</p>
{box("more private cars → heavier traffic → more exhaust fumes → poorer physical health")}
{E(("The number of private cars is rising in many cities. This increase causes heavier traffic and more exhaust fumes. Polluted air then damages residents' lungs.", "Số lượng ô tô cá nhân đang tăng ở nhiều thành phố. Sự gia tăng này khiến giao thông đông đúc hơn và tạo ra nhiều khí thải hơn. Không khí ô nhiễm sau đó gây hại cho phổi của cư dân."),
   ("Many students sleep too little before examinations. Lack of sleep makes it difficult to concentrate. As a result, they often make careless mistakes and receive lower grades.", "Nhiều học sinh, sinh viên ngủ quá ít trước kỳ thi. Thiếu ngủ khiến các em khó tập trung. Vì vậy, các em thường mắc lỗi bất cẩn và bị điểm thấp hơn."),
   ("Working from home removes the daily commute. Employees spend less on fuel and parking. Over a year, these savings can improve their financial situation.", "Làm việc tại nhà giúp nhân viên không phải đi lại hằng ngày. Họ tốn ít tiền xăng và gửi xe hơn. Sau một năm, những khoản tiết kiệm này có thể cải thiện tình hình tài chính của họ."))}
{h3("Problem to solution", "Từ vấn đề đến giải pháp")}
<p>Nêu vấn đề, cho biết vấn đề đó gây hại thế nào, rồi đưa ra giải pháp xử lý <b>đúng</b> vấn đề vừa nêu.</p>
{E(("Plastic waste is a serious threat to sea life. Many fish and birds swallow small pieces of plastic. Governments should therefore limit single-use bags and bottles.", "Rác thải nhựa là mối đe dọa nghiêm trọng đối với sinh vật biển. Nhiều loài cá và chim nuốt phải các mảnh nhựa nhỏ. Vì vậy, chính phủ nên hạn chế túi và chai nhựa dùng một lần."),
   ("Many rural areas do not have enough doctors. Patients often travel long distances for basic treatment. Higher salaries could attract more medical staff to these areas.", "Nhiều vùng nông thôn không có đủ bác sĩ. Bệnh nhân thường phải đi xa để được điều trị cơ bản. Mức lương cao hơn có thể thu hút thêm nhân viên y tế đến những vùng này."),
   ("Some graduates lack practical skills. Employers then have to spend time and money on training. Universities can reduce this problem by offering internships.", "Một số sinh viên tốt nghiệp thiếu kỹ năng thực tế. Khi đó, nhà tuyển dụng phải tốn thời gian và tiền bạc để đào tạo. Các trường đại học có thể giảm vấn đề này bằng cách tổ chức thực tập."))}
"""))
S.append(("C", "Reference Words", "Từ thay thế", f"""
<p><b>Từ thay thế</b> (<i>reference words</i>) nhắc lại một điều đã nêu mà không lặp lại nguyên văn. Đây là cách liên kết câu tự nhiên nhất, và không cần thêm từ nối.</p>
{h3("it, they, them, its and their", "Đại từ và tính từ sở hữu")}
<p>Dùng <i>it, its</i> cho sự vật, tổ chức hoặc khái niệm ở dạng số ít hoặc không đếm được. Dùng <i>they, them, their</i> cho danh từ số nhiều.</p>
{E((f"{B('Solar energy')} is clean, and {O('it')} is becoming cheaper every year.", "Năng lượng mặt trời sạch và đang ngày càng rẻ hơn."),
   (f"{B('Small businesses')} create many jobs, so governments should support {O('them')}.", "Các doanh nghiệp nhỏ tạo ra nhiều việc làm, nên chính phủ cần hỗ trợ họ."),
   (f"{B('A good school')} prepares {O('its')} students for both work and life.", "Một ngôi trường tốt chuẩn bị cho học sinh của mình cả về công việc lẫn cuộc sống."))}
{h3("this / these + noun", "This / these + danh từ")}
<p>Dùng <i>this</i> + danh từ số ít hoặc <i>these</i> + danh từ số nhiều để tóm gọn <b>cả ý</b> của câu trước trong một cụm từ. Danh từ này vừa nhắc lại vừa gọi tên ý đó: một vấn đề, một xu hướng hay một lợi ích. Nhờ vậy, câu văn rõ hơn so với khi chỉ dùng một mình <i>this</i>.</p>
{table(["Ý của câu trước", "Danh từ nên dùng"], [
 ["Điều xấu", "<i>this problem, this difficulty, these drawbacks</i>"],
 ["Điều tốt", "<i>this benefit, these advantages</i>"],
 ["Sự thay đổi", "<i>this increase, this decline, this trend, this change</i>"],
 ["Hành động của chính phủ, công ty", "<i>this policy, this approach, these measures</i>"],
 ["Việc làm lặp lại", "<i>this habit, this practice, this behaviour</i>"],
 ["Ý kiến", "<i>this view, this argument, this belief</i>"]])}
{E((f"{B('The number of elderly people is rising in many countries.')} {O('This trend')} puts pressure on healthcare systems.", "Số người cao tuổi đang tăng ở nhiều nước. Xu hướng này gây áp lực lên hệ thống y tế."),
   (f"{B('Online learning is cheap and flexible.')} {O('These advantages')} attract many working adults.", "Học trực tuyến rẻ và linh hoạt. Những ưu điểm này thu hút nhiều người đi làm."),
   (f"{B('Many factories release untreated waste into rivers.')} {O('This practice')} harms fish and pollutes drinking water.", "Nhiều nhà máy xả chất thải chưa xử lý ra sông. Việc làm này gây hại cho cá và làm ô nhiễm nước uống."))}
{h3("such + noun", "Such + danh từ")}
<p><i>Such</i> có nghĩa là "thuộc loại vừa nêu". Dùng <i>such a / an</i> + danh từ đếm được số ít, và <i>such</i> + danh từ số nhiều hoặc không đếm được.</p>
{E((f"Some companies offer {B('free childcare')}. {O('Such a benefit')} helps parents to return to work.", "Một số công ty hỗ trợ giữ trẻ miễn phí. Một phúc lợi như vậy giúp phụ huynh quay lại làm việc."),
   (f"Many children {B('skip breakfast and go to bed late')}. {O('Such habits')} can affect their performance at school.", "Nhiều trẻ bỏ bữa sáng và đi ngủ muộn. Những thói quen như vậy có thể ảnh hưởng đến kết quả học tập."),
   (f"Some websites publish {B('false health advice')}. {O('Such information')} can be dangerous for patients.", "Một số trang web đăng lời khuyên sai về sức khỏe. Thông tin như vậy có thể nguy hiểm cho bệnh nhân."))}
{h3("Unclear reference", "Từ thay thế không rõ nghĩa")}
<p>Nếu câu trước có hai danh từ mà từ thay thế có thể chỉ cả hai, người đọc sẽ không biết câu đang nói về điều nào. Khi đó, hãy dùng danh từ cụ thể.</p>
{X(("Teachers should talk to parents when they are worried.", "Giáo viên nên nói chuyện với phụ huynh khi họ lo lắng. (<i>they</i> là giáo viên hay phụ huynh?)", "Teachers should talk to parents when a child's progress causes concern.", "Giáo viên nên nói chuyện với phụ huynh khi sự tiến bộ của một em học sinh gây lo ngại."),
   ("Cars are replacing bicycles in many towns, although they are better for the environment.", "Ô tô đang thay thế xe đạp ở nhiều thị trấn, mặc dù chúng tốt hơn cho môi trường. (<i>they</i> là ô tô hay xe đạp?)", "Cars are replacing bicycles in many towns, although bicycles are better for the environment.", "Ô tô đang thay thế xe đạp ở nhiều thị trấn, mặc dù xe đạp tốt hơn cho môi trường."),
   ("Large companies often buy small firms because they need new technology.", "Các công ty lớn thường mua lại các công ty nhỏ vì họ cần công nghệ mới. (<i>they</i> là công ty nào?)", "Large companies often buy small firms in order to obtain new technology.", "Các công ty lớn thường mua lại các công ty nhỏ để có được công nghệ mới."))}
"""))
S.append(("D", "Consistent Pronouns", "Đại từ nhất quán", f"""
<p>Khi đã chọn một chủ ngữ, hãy giữ đúng <b>ngôi</b> và <b>số</b> của chủ ngữ đó trong cả đoạn văn. Đổi đại từ giữa chừng khiến người đọc tưởng rằng câu đang nói về người khác.</p>
{h3("Keep the same person", "Giữ nguyên ngôi")}
<p>Lỗi thường gặp là bắt đầu bằng <i>people</i> hoặc <i>students</i> rồi chuyển sang <i>you</i>. Trong bài luận học thuật, tránh dùng <i>you</i> để chỉ mọi người nói chung.</p>
{X(("Students should plan their week carefully because you have many deadlines.", "Học sinh, sinh viên nên lên kế hoạch tuần cẩn thận vì <b>bạn</b> có nhiều hạn nộp bài.", "Students should plan their week carefully because <b>they</b> have many deadlines.", "Học sinh, sinh viên nên lên kế hoạch tuần cẩn thận vì <b>các em</b> có nhiều hạn nộp bài."),
   ("People who live near airports often sleep badly because the noise wakes you up.", "Những người sống gần sân bay thường ngủ không ngon vì tiếng ồn đánh thức <b>bạn</b>.", "People who live near airports often sleep badly because the noise wakes <b>them</b> up.", "Những người sống gần sân bay thường ngủ không ngon vì tiếng ồn đánh thức <b>họ</b>."),
   ("Workers can save money if you cycle to the office.", "Người lao động có thể tiết kiệm tiền nếu <b>bạn</b> đạp xe đến chỗ làm.", "Workers can save money if <b>they</b> cycle to the office.", "Người lao động có thể tiết kiệm tiền nếu <b>họ</b> đạp xe đến chỗ làm."))}
{h3("Keep the same number", "Giữ nguyên số ít hoặc số nhiều")}
<p>Danh từ số nhiều đi với <i>they, them, their</i>. Cách viết dễ và an toàn nhất khi nói về mọi người nói chung là dùng <b>danh từ số nhiều ngay từ đầu</b>: <i>students</i> thay vì <i>a student</i>. Như vậy, đoạn văn không cần <i>he or she</i>, <i>his or her</i>.</p>
{X(("A student must organise his or her time well. If they plan carefully, he or she can avoid stress.", "Một học sinh phải sắp xếp thời gian tốt. Nếu <b>họ</b> lên kế hoạch cẩn thận, <b>em ấy</b> có thể tránh căng thẳng. (đổi đại từ giữa chừng)", "Students must organise <b>their</b> time well. If <b>they</b> plan carefully, <b>they</b> can avoid stress.", "Học sinh phải sắp xếp thời gian tốt. Nếu lên kế hoạch cẩn thận, <b>các em</b> có thể tránh căng thẳng."),
   ("Smartphones are useful, but it can distract learners.", "Điện thoại thông minh hữu ích, nhưng <b>nó</b> có thể làm người học mất tập trung.", "Smartphones are useful, but <b>they</b> can distract learners.", "Điện thoại thông minh hữu ích, nhưng <b>chúng</b> có thể làm người học mất tập trung."),
   ("Public transport is cheap, and they reduce traffic.", "Phương tiện công cộng rẻ, và <b>chúng</b> làm giảm lưu lượng xe cộ. (<i>transport</i> không đếm được)", "Public transport is cheap, and <b>it</b> reduces traffic.", "Phương tiện công cộng rẻ, và <b>nó</b> làm giảm lưu lượng xe cộ."))}
"""))
S.append(("E", "Avoiding Repetition", "Tránh lặp từ", f"""
<p>Lặp lại cùng một cụm từ ở mọi câu khiến đoạn văn nặng nề. Tuy nhiên, thay đổi từ quá nhiều lại làm người đọc rối. Mục tiêu là lặp lại vừa đủ để giữ chủ đề.</p>
{h3("Use a pronoun or combine the sentences", "Dùng đại từ hoặc gộp câu")}
{X(("Public transport is important. Public transport is cheap. Public transport reduces pollution.", "Phương tiện công cộng quan trọng. Phương tiện công cộng rẻ. Phương tiện công cộng làm giảm ô nhiễm.", "Public transport is important because <b>it</b> is cheap and reduces pollution.", "Phương tiện công cộng quan trọng vì <b>nó</b> rẻ và làm giảm ô nhiễm."),
   ("Museums protect historical objects. Museums also teach visitors about the past.", "Bảo tàng bảo vệ các hiện vật lịch sử. Bảo tàng cũng giúp du khách hiểu về quá khứ.", "Museums protect historical objects. <b>They</b> also teach visitors about the past.", "Bảo tàng bảo vệ các hiện vật lịch sử. <b>Chúng</b> cũng giúp du khách hiểu về quá khứ."),
   ("Wind energy is clean, but wind energy depends on the weather.", "Năng lượng gió sạch, nhưng năng lượng gió phụ thuộc vào thời tiết.", "Wind energy is clean, but <b>it</b> depends on the weather.", "Năng lượng gió sạch, nhưng <b>nó</b> phụ thuộc vào thời tiết."))}
{h3("Use a synonym or a more general noun", "Dùng từ đồng nghĩa hoặc danh từ khái quát hơn")}
{E((f"{B('Teenagers')} spend many hours online. Schools should teach {O('these young people')} to use the internet safely.", "Thanh thiếu niên dành nhiều giờ trên mạng. Trường học nên dạy những người trẻ này sử dụng internet an toàn."),
   (f"{B('Cars and motorbikes')} cause most of the noise in city centres. Some councils ban {O('these vehicles')} at night.", "Ô tô và xe máy gây ra phần lớn tiếng ồn ở trung tâm thành phố. Một số chính quyền địa phương cấm các phương tiện này vào ban đêm."),
   (f"{B('Diabetes')} is becoming more common. A healthy diet can help to prevent {O('some forms of the disease')}.", "Bệnh tiểu đường đang trở nên phổ biến hơn. Một chế độ ăn lành mạnh có thể giúp phòng ngừa một số dạng của bệnh này."))}
{h3("Keep the key term when a synonym changes the meaning", "Giữ từ khóa khi từ đồng nghĩa làm đổi nghĩa")}
<p>Không phải từ nào gần nghĩa cũng thay thế được cho nhau. Nếu không có từ chính xác, lặp lại từ khóa vẫn tốt hơn dùng sai từ.</p>
{X(("Renewable energy is expensive to develop, but green electricity power is necessary.", "Năng lượng tái tạo tốn kém để phát triển, nhưng “điện năng lượng xanh” là cần thiết. (cụm từ không tự nhiên)", "Renewable energy is expensive to develop, but <b>it</b> is necessary.", "Năng lượng tái tạo tốn kém để phát triển, nhưng <b>nó</b> là cần thiết."),
   ("Unemployment is rising. Lazy people need training.", "Tình trạng thất nghiệp đang tăng. Những người lười biếng cần được đào tạo. (<i>lazy</i> không có nghĩa là thất nghiệp)", "Unemployment is rising. <b>People without work</b> need training.", "Tình trạng thất nghiệp đang tăng. <b>Những người không có việc làm</b> cần được đào tạo."),
   ("Primary schools need more funding. These universities are often overcrowded.", "Trường tiểu học cần thêm kinh phí. Những trường đại học này thường quá đông. (hai loại trường khác nhau)", "Primary schools need more funding. <b>These schools</b> are often overcrowded.", "Trường tiểu học cần thêm kinh phí. <b>Những trường này</b> thường quá đông."))}
"""))
def para(t, vn): return f'<li>{t}<span class="tv">{vn}</span></li>'
S.append(("F", "A Complete Paragraph", "Đoạn văn hoàn chỉnh", f"""
<p>Hai đoạn thân bài dưới đây kết hợp tất cả các kỹ năng trên: ý đi theo trình tự hợp lý, đại từ nhất quán, và mỗi câu nhắc lại một phần của câu trước. {O("Màu cam")} là các từ dùng để liên kết.</p>
{h3("Example paragraphs", "Đoạn văn mẫu")}
<ul class="ex">{para(f"Working from home can improve employees' finances and well-being. Remote workers do not travel to an office, so {O('they')} spend less on fuel and parking. Over a year, {O('these savings')} can make a real difference to a family's budget. Working from home also gives employees more free time, since {O('they')} no longer spend hours in traffic. Many of {O('them')} use {O('this extra time')} to exercise or to have dinner with their families. {O('Such activities')} reduce stress and strengthen family relationships.",
 "Làm việc tại nhà có thể cải thiện tài chính và hạnh phúc của nhân viên. Người làm việc từ xa không phải đến văn phòng nên tốn ít tiền xăng và gửi xe hơn. Sau một năm, những khoản tiết kiệm này có thể tạo ra khác biệt thật sự cho ngân sách gia đình. Làm việc tại nhà cũng giúp nhân viên có nhiều thời gian rảnh hơn, vì họ không còn mất hàng giờ kẹt xe. Nhiều người dùng khoảng thời gian thêm này để tập thể dục hoặc ăn tối cùng gia đình. Những hoạt động như vậy giúp giảm căng thẳng và gắn kết gia đình.")}
{para(f"Plastic waste harms both sea life and human health. Every year, large amounts of plastic enter the oceans, where {O('it')} slowly breaks into tiny pieces. Fish often mistake {O('these pieces')} for food and swallow {O('them')}. {O('This problem')} also affects people, because some of the plastic can reach {O('their')} plates when {O('they')} eat seafood. Scientists are still studying the long-term effects, but {O('such pollution')} may pose a risk to human health.",
 "Rác thải nhựa gây hại cho cả sinh vật biển và sức khỏe con người. Mỗi năm, một lượng lớn nhựa trôi ra đại dương và dần vỡ thành những mảnh rất nhỏ. Cá thường nhầm những mảnh này là thức ăn và nuốt chúng. Vấn đề này cũng ảnh hưởng đến con người, vì một phần nhựa có thể có trong bữa ăn khi họ ăn hải sản. Các nhà khoa học vẫn đang nghiên cứu tác động lâu dài, nhưng kiểu ô nhiễm như vậy có thể gây rủi ro cho sức khỏe con người.")}</ul>
"""))
# ---------------- PRACTICE ----------------
EX1 = [
("Some shops sell products with false labels. ______ misleads customers and damages trust.", "This practice", "This benefit", "These solutions", "Such advantages", "Câu trước nêu một việc làm gây hại, động từ <i>misleads</i> ở số ít."),
("Some cities have introduced free bus travel for students. ______ has reduced the number of motorbikes near schools.", "This policy", "This problem", "These drawbacks", "Such difficulties", "Miễn phí xe buýt là một chính sách."),
("More and more people live alone in large cities. ______ increases the demand for small apartments.", "This trend", "This solution", "These benefits", "Such inventions", "Số lượng tăng dần là một xu hướng."),
("Electric bicycles are quiet and cheap to run. ______ attract many commuters.", "These advantages", "This problem", "This drawback", "Such a difficulty", "Hai điểm tốt = <i>these advantages</i>, động từ <i>attract</i> ở số nhiều."),
("Some governments tax sugary drinks and limit junk food advertising. ______ aim to reduce obesity.", "These measures", "This illness", "These diseases", "Such a risk", "Đánh thuế và hạn chế quảng cáo là các biện pháp."),
("A typical smartphone contains metals such as gold and copper. ______ can be recovered and used again.", "These materials", "This habit", "These beliefs", "Such a policy", "Vàng và đồng là vật liệu."),
("Many graduates could not find suitable jobs last year. ______ led some of them to start their own businesses.", "This difficulty", "This success", "These careers", "Such an advantage", "Không tìm được việc là một khó khăn."),
("Solar panels turn sunlight into electricity. ______ produce no smoke when they are in use.", "They", "It", "This", "Them", "<i>Solar panels</i> là danh từ số nhiều và từ cần điền làm chủ ngữ."),
("A university with a strong reputation attracts talented students because ______ graduates often find good jobs.", "its", "it", "it's", "them", "Cần tính từ sở hữu số ít cho <i>a university</i>."),
("Employees often leave a company when managers do not listen to ______.", "them", "they", "their", "it", "Sau giới từ <i>to</i> cần tân ngữ; <i>employees</i> là số nhiều."),
("The council plans to ban cars from the city centre. ______ a plan could improve air quality.", "Such", "This", "These", "It", "Trong bốn lựa chọn, chỉ <i>such</i> đứng được trước <i>a</i> + danh từ."),
("Some drivers use their phones or ignore speed limits. ______ actions can cause serious accidents.", "Such", "This", "That", "It", "<i>Actions</i> là số nhiều nên không dùng <i>this</i> hoặc <i>that</i>."),
("Plastic bags take a very long time to break down. For ______ reason, many supermarkets now charge for bags.", "this", "these", "them", "those", "<i>Reason</i> là danh từ số ít."),
("Some people argue that zoos protect endangered species, while others reject ______ view.", "this", "these", "them", "those", "<i>View</i> là danh từ số ít."),
("Public libraries lend books, run courses and provide internet access. ______ services help low-income families.", "These", "This", "That", "It", "<i>Services</i> là số nhiều."),
("Air travel has become much cheaper in recent decades. ______ change has allowed more people to travel abroad.", "This", "These", "Those", "They", "<i>Change</i> ở đây là danh từ số ít."),
("Team sports teach children to cooperate, and ______ also improve physical fitness.", "they", "it", "them", "this", "<i>Team sports</i> là số nhiều và từ cần điền làm chủ ngữ."),
("Heavy traffic causes long delays and air pollution. To solve ______, cities need better public transport.", "these problems", "this benefit", "these advantages", "this success", "Chậm trễ và ô nhiễm là hai vấn đề."),
("Many families throw away large amounts of food. ______ wastes money and natural resources.", "This behaviour", "This saving", "These products", "Such improvements", "Vứt bỏ thức ăn là một hành vi; động từ <i>wastes</i> ở số ít."),
("Fewer young people read printed newspapers today. ______ is partly a result of the growth of social media.", "This decline", "This increase", "These newspapers", "Such articles", "<i>Fewer</i> cho biết số lượng đang giảm."),
]
EX2 = [
("Many cities are building more cycle lanes.", "These lanes make cycling safer and encourage people to leave their cars at home.", "Cars were invented in the nineteenth century.", "This illness is more common in winter.", "Swimming is also a popular sport.", ),
("Part-time jobs can teach students useful skills.", "For example, students who work in shops learn how to communicate with customers.", "Many shops close at nine o'clock in the evening.", "Such a disease can be very serious.", "University libraries contain thousands of books."),
("The cost of housing is rising in many capital cities.", "As a result, young workers often have to live far from their workplaces.", "Capital cities usually have famous museums.", "These animals need better protection.", "Many houses are painted white."),
("Many teenagers use their phones late at night.", "This habit reduces the amount of sleep they get.", "This solution is very expensive for governments.", "The first mobile phones were large and heavy.", "Some phones are made in Asia."),
("Forests absorb large amounts of carbon dioxide.", "They therefore play an important role in slowing climate change.", "It therefore causes heavy traffic in cities.", "Some forests are popular with photographers.", "Wooden furniture is often expensive."),
("Some employers now offer flexible working hours.", "Such an arrangement helps parents to balance work and family life.", "Such diseases are difficult to treat.", "Many offices have large windows.", "These crops need a lot of water."),
("Bottled water creates a huge amount of plastic waste.", "One way to reduce this waste is to install free drinking fountains in public places.", "One way to improve this skill is to read more books.", "Some people prefer tea to coffee.", "Water covers most of the Earth's surface."),
("Learning a musical instrument requires regular practice.", "Through this process, children develop patience and discipline.", "Through this pollution, rivers become dangerous.", "The piano has eighty-eight keys.", "Some concerts are free of charge."),
("Many small shops are closing because of online competition.", "Their owners lose their income, and town centres become less lively.", "Its exhaust fumes damage the lungs.", "Online games are popular with teenagers.", "Some shops sell fresh flowers."),
("Elderly people who live alone can feel isolated.", "Community centres can help them by organising regular social activities.", "Community centres can help it by building more roads.", "Modern buildings often have lifts.", "Children usually start school at the age of six."),
("Remote villages often have poor internet access.", "This disadvantage prevents many local students from taking online courses.", "This advantage allows local students to take more online courses.", "Villages are usually smaller than towns.", "Some websites use bright colours."),
("Vaccination programmes have saved millions of lives.", "However, they can only succeed when enough people take part.", "However, it can only carry a small number of passengers.", "Hospitals are usually painted in light colours.", "Some programmes are shown on television."),
("Some schools have replaced printed textbooks with tablets.", "Supporters of this change point out that the devices are lighter to carry.", "Supporters of this team often travel to other cities.", "Printed posters can decorate a classroom.", "Schools usually have a playground."),
("Farmers in dry regions depend on rainfall.", "When it does not arrive, their crops fail and their incomes fall.", "When they do not arrive, the passengers have to wait.", "Rain is made of small drops of water.", "Some farmers drive red tractors."),
("Volunteering benefits young people as well as their communities.", "They gain work experience, while local organisations receive free help.", "It gains new customers, while the factory reduces its costs.", "Some communities are located near the coast.", "Many young people like pop music."),
]
EX3 = [
("Students should review their notes regularly because they forget new information quickly.", "Students should review your notes regularly because they forget new information quickly.", "Students should review their notes regularly because you forget new information quickly.", "Students should review their notes regularly because it forgets new information quickly.", "<i>Students</i> đi với <i>their</i> và <i>they</i> trong cả câu."),
("Electric cars are quiet, and they produce no exhaust fumes.", "Electric cars are quiet, and it produces no exhaust fumes.", "Electric cars are quiet, and them produce no exhaust fumes.", "Electric cars are quiet, and electric cars produce no exhaust fumes from electric cars.", "<i>Electric cars</i> là số nhiều, làm chủ ngữ → <i>they</i>."),
("Regular exercise is beneficial because it reduces stress.", "Regular exercise is beneficial because they reduce stress.", "Regular exercise is beneficial because you reduces stress.", "Regular exercise is beneficial because regular exercise reduces the stress that regular exercise reduces.", "<i>Exercise</i> ở đây không đếm được → <i>it</i>."),
("People who work at night often have health problems because their sleep is disturbed.", "People who work at night often have health problems because your sleep is disturbed.", "People who work at night often have health problems because its sleep is disturbed.", "People who work at night often have health problems because them sleep is disturbed.", "<i>People</i> → <i>their</i>."),
("The government raised fuel taxes. This measure encouraged drivers to buy smaller cars.", "The government raised fuel taxes. These measure encouraged drivers to buy smaller cars.", "The government raised fuel taxes. Such measure encouraged drivers to buy smaller cars.", "The government raised fuel taxes. This measures encouraged drivers to buy smaller cars.", "<i>This</i> + danh từ số ít. <i>Such</i> cần <i>a</i> trước danh từ đếm được số ít."),
("Children learn languages quickly, so they should start early.", "Children learn languages quickly, so he should start early.", "Children learn languages quickly, so you should start early.", "Children learn languages quickly, so it should start early.", "<i>Children</i> là số nhiều → <i>they</i>."),
("Many tourists visit the old town. These visitors support local shops.", "Many tourists visit the old town. This visitors support local shops.", "Many tourists visit the old town. These visitor support local shops.", "Many tourists visit the old town. Such a visitors support local shops.", "<i>These</i> + danh từ số nhiều."),
("Parents influence their children more than teachers do.", "Parents influence his or her children more than teachers do.", "Parents influence them children more than teachers do.", "Parents influence its children more than teachers do.", "<i>Parents</i> là số nhiều → <i>their</i>."),
("Coal is cheap, but it causes serious pollution.", "Coal is cheap, but they cause serious pollution.", "Coal is cheap, but its causes serious pollution.", "Coal is cheap, but coal is cheap coal that causes serious pollution.", "<i>Coal</i> không đếm được → <i>it</i>."),
("Some websites spread false news. Such information can mislead readers.", "Some websites spread false news. Such an information can mislead readers.", "Some websites spread false news. These information can mislead readers.", "Some websites spread false news. Such informations can mislead readers.", "<i>Information</i> không đếm được → <i>such information</i>, không dùng <i>an</i> hoặc <i>-s</i>."),
("Doctors must update their knowledge throughout their careers.", "Doctors must update his or her knowledge throughout their careers.", "Doctors must update your knowledge throughout their careers.", "Doctors must update their knowledge throughout its careers.", "<i>Doctors</i> là số nhiều → <i>their</i> ở cả hai chỗ."),
("Rice fields need a lot of water, so dry weather can damage them.", "Rice fields need a lot of water, so dry weather can damage it.", "Rice fields need a lot of water, so dry weather can damage they.", "Rice fields need a lot of water, so dry weather can damage their.", "<i>Rice fields</i> là số nhiều, làm tân ngữ → <i>them</i>."),
("A company that treats its staff well usually keeps them for longer.", "A company that treats it's staff well usually keeps them for longer.", "A company that treats you staff well usually keeps them for longer.", "A company that treats its staff well usually keeps they for longer.", "<i>Its</i> là tính từ sở hữu; <i>it's</i> = <i>it is</i>."),
("Nurses often work long hours. This workload can harm their health.", "Nurses often work long hours. These workload can harm their health.", "Nurses often work long hours. This workload can harm your health.", "Nurses often work long hours. This workload can harm its health.", "<i>This</i> + danh từ số ít, và <i>nurses</i> → <i>their</i>."),
("Museums are expensive to run, but they preserve a country's history.", "Museums are expensive to run, but it preserves a country's history.", "Museums are expensive to run, but them preserve a country's history.", "Museums are expensive to run, but you preserve a country's history.", "<i>Museums</i> là số nhiều, làm chủ ngữ → <i>they</i>."),
]
EX4 = [  # four sentences in the ONLY correct order
("Many coastal cities are now attracting more tourists.", "To welcome these visitors, investors are building new hotels.", "The hotels need receptionists, cooks and cleaners.", "Such jobs give local families a more stable income."),
("Some cities suffer from serious air pollution.", "The main source of this pollution is private vehicles.", "To limit their use, governments can make buses cheaper and faster.", "This approach reduces traffic and protects residents' health."),
("A growing number of people work from home.", "As a result of this trend, fewer employees travel to city centres.", "Cafés there lose customers because of the fall in visitors.", "Some of these businesses eventually have to close."),
("Many students do not get enough sleep.", "One reason for this problem is the use of phones in bed.", "The bright screens make it harder for the brain to relax.", "Doctors therefore recommend turning these devices off an hour before bedtime."),
("Reading to young children has long-term benefits.", "First, this activity introduces them to new words.", "With a wider vocabulary, they understand lessons more easily when they start school.", "This early success often gives them more confidence in later years."),
("Large areas of forest are cut down every year.", "Most of this land is then used for farming.", "Without trees, the soil on these farms is easily washed away by rain.", "The loss of soil eventually reduces the size of the harvest."),
("Some companies now pay for their employees' gym membership.", "This benefit encourages staff to exercise regularly.", "Because of this healthier lifestyle, they take fewer days off sick.", "The reduction in absence saves the companies money."),
("Many rural schools have difficulty finding teachers.", "To solve this problem, some governments offer higher salaries in these areas.", "The extra pay attracts young graduates to village schools.", "Once they arrive, class sizes fall and pupils receive more attention."),
("Supermarkets throw away a large amount of food.", "Much of it is still safe to eat.", "Instead of wasting this edible food, some stores now give it to charities.", "These organisations then deliver it to families in need."),
("Old phones are often thrown away with household rubbish.", "However, they contain metals that can pollute the soil.", "When these substances reach rivers, they also harm fish.", "Special collection points can prevent such damage by keeping old devices out of landfills."),
]
rng = random.Random(1412)
def order_items():
    out = []
    for k, sents in enumerate(EX4):
        perm = [0, 1, 2, 3]
        while perm == [0, 1, 2, 3] or perm[0] == 0: rng.shuffle(perm)      # perm[i] = which sentence is shown as number i+1
        right = [perm.index(j) + 1 for j in range(4)]
        alts = [list(p) for p in itertools.permutations(right) if list(p) != right]
        same = [p for p in alts if p[0] == right[0]]; other = [p for p in alts if p[0] != right[0]]
        wrong = rng.sample(same, 2) + rng.sample(other, 1)
        f = lambda p: " – ".join(map(str, p))
        out.append(("¶".join(f"({i+1}) {sents[perm[i]]}" for i in range(4)), [f(right)] + [f(w) for w in wrong],
                    "Câu mở đầu nêu ý khái quát. Các câu sau nối tiếp nhờ những từ nhắc lại: " + "; ".join(f"<i>{html.escape(x)}</i>" for x in KEYS[k]) + "."))
    return out
KEYS = [("these visitors", "the hotels", "such jobs"), ("this pollution", "their use", "this approach"), ("this trend", "cafés there", "these businesses"), ("this problem", "the bright screens", "these devices"),
        ("this activity", "a wider vocabulary", "this early success"), ("this land", "these farms", "the loss of soil"), ("this benefit", "this healthier lifestyle", "the reduction in absence"), ("this problem", "the extra pay", "once they arrive"),
        ("much of it", "this edible food", "these organisations"), ("they contain", "these substances", "such damage")]
for s, k in zip(EX4, KEYS):
    for a, b in zip(s[1:], k): assert b.lower() in a.lower(), (a, b)
EX = [("Exercise 1", "Chọn từ hoặc cụm từ thay thế đúng.", [(s, [c, a, b, d], w) for s, c, a, b, d, w in EX1]),
      ("Exercise 2", "Chọn câu nối tiếp mạch lạc nhất.", [(s, [c, a, b, d], "Câu đúng phát triển ý của câu trước, và từ nhắc lại (nếu có) chỉ đúng người hoặc vật vừa nêu. Các câu còn lại lạc ý hoặc nhắc tới điều chưa được nêu.") for s, c, a, b, d in EX2]),
      ("Exercise 3", "Chọn câu viết đúng, với đại từ và từ thay thế nhất quán.", [("", [c, a, b, d], w) for c, a, b, d, w in EX3]),
      ("Exercise 4", "Chọn thứ tự đúng để bốn câu tạo thành một đoạn văn mạch lạc.", order_items())]
GAPS = ("Exercise 5", "Hoàn thành mỗi đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["effects", "emissions", "income", "it", "services", "solution", "such", "their", "them", "they"],
  "<b>Cleaner Air in Cities</b><br>Air pollution is a serious concern in many large cities. [[It]] comes mainly from traffic and industry. Thousands of commuters drive to work every day, and [[their]] vehicles release harmful gases. These [[emissions]] can damage the lungs and the heart. The health [[effects]] are especially serious for children because [[they]] breathe faster than adults. Some governments therefore charge drivers a fee to enter the city centre. [[Such]] a policy encourages people to leave the car at home. The [[income]] from the fee can also be spent on public transport. However, charges alone are not a complete [[solution]]. Low-income workers may live far from the centre, and the extra cost can be a heavy burden for [[them]]. Cities should therefore improve bus and train [[services]] at the same time."),
 (["activities", "advantages", "convenience", "fees", "it", "its", "problem", "them", "these", "they"],
  "<b>Learning Online</b><br>Online learning has become popular because [[it]] is easy to access and affordable. Students can watch recorded lessons at any time, so [[they]] can study around a full-time job. This [[convenience]] is especially valuable for working parents. Online courses are also cheaper. A university does not need classrooms for [[its]] online students, so tuition [[fees]] are often lower. Despite these [[advantages]], studying alone can be difficult. Some learners have little contact with teachers, who cannot always give [[them]] immediate support. To solve this [[problem]], many platforms now organise weekly live classes and discussion groups. Such [[activities]] help learners to ask questions and share ideas. As a result of [[these]] improvements, more students complete their courses."),
])
Q6 = ["Solar energy is clean. Solar energy is becoming cheaper.", "Many people buy bottled water. Buying bottled water creates plastic waste.", "Museums protect historical objects. Museums attract tourists.",
 "Some schools ban mobile phones. Banning mobile phones helps students to concentrate.", "Libraries lend books. Libraries provide free internet access.", "The number of private cars is rising. The rising number of private cars causes traffic jams.",
 "Children need regular exercise. Children also need healthy food.", "Online shops deliver goods quickly. Quick delivery attracts many customers.", "Many workers sit at a desk all day. Sitting at a desk all day can cause back pain.",
 "A good company trains the company's employees.", "Trees absorb carbon dioxide. Trees provide shade in summer.", "Some governments build cheap houses. Building cheap houses helps low-income families.",
 "Tourism creates jobs. Tourism can damage the environment.", "Teenagers spend hours on social media. Spending hours on social media can affect sleep.", "Farmers need water. Dry weather is a serious problem for farmers.",
 "The population of many villages is falling. The falling population forces local schools to close.", "Wind farms produce clean electricity. Wind farms can be noisy.", "Some factories recycle waste water. Recycling waste water protects rivers.",
 "Elderly people often live alone. Volunteers can visit elderly people.", "Many cities host music festivals and food fairs. Music festivals and food fairs bring communities together."]
EXS = shuffle(EX, 20261214)
prac = "".join(render_mc(*e) for e in EXS).replace("¶", "<br>") + render_gap(*GAPS)
total = sum(len(e[2]) for e in EXS)
wr, wjs = writing("gg_cc_", "Coherence and Cohesion", "Exercise 6", "Viết lại câu", "Exercise 7", "Viết lại đoạn văn", bad_items(Q6),
 '<p>Viết lại mỗi mục để không lặp từ. Dùng đại từ (<i>it, they, them, its, their</i>), <i>this / these</i> + danh từ, hoặc <i>such</i> + danh từ.</p><div class="note"><p><b>Ví dụ:</b> Many factories release waste into rivers. Releasing waste into rivers harms fish. → Many factories release waste into rivers. <b>This practice</b> harms fish.</p></div>',
 '<p>Đoạn văn dưới đây đúng ngữ pháp nhưng các ý rời rạc. Viết lại thành một đoạn văn mạch lạc dài 100–130 từ: chọn một ý chính, bỏ các câu lạc ý, sắp xếp theo trình tự hợp lý và liên kết các câu.</p>',
 '<div class="box" style="font-weight:400">Online learning has become more popular in recent years. Many students enjoy using mobile apps to review vocabulary. Teachers should check students\' understanding regularly. It is convenient because students can study at home. A quiet place is necessary for better concentration. Some students feel lonely when they study online. There are many platforms that support online classes. Having a timetable helps students to manage their learning.</div>')
prac += wr
lead = ("<b class='k'>Coherence</b> (tính mạch lạc) là các ý được sắp xếp hợp lý và cùng phục vụ một chủ đề. <b class='k'>Cohesion</b> (tính liên kết) là các câu được nối với nhau bằng từ ngữ. "
        "Bài này hướng dẫn cách sắp xếp ý, dùng từ thay thế, giữ đại từ nhất quán và tránh lặp từ trong IELTS Writing.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
page_html = page("Coherence and Cohesion", "Tính mạch lạc và liên kết", crumb, lead, S, prac, mc_js(total) + wjs)
open(OUT, "w").write(page_html)
print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "rewrites + 1 paragraph; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
