#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 2: Problem and Solution Essays · Bài luận vấn đề và giải pháp» (24/12/2026)."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from opinion_essay import E, exv, xo2, chain, model
OUT = os.path.join(D, "preview", "problem-essay.html")

S = []
# ---------------- A ----------------
S.append(("A", "What Is a Problem and Solution Essay?", "Dạng bài vấn đề và giải pháp là gì?", f"""
<p><b>Bài luận vấn đề và giải pháp</b> (<i>problem and solution essay</i>) nêu một thực trạng và hỏi về <b>nguyên nhân</b>, <b>hậu quả</b> hoặc <b>cách giải quyết</b>. Đề không hỏi người viết đồng ý hay phản đối. Người viết cần <b>giải thích</b> thực trạng và đề xuất hành động phù hợp.</p>
{h3("Three kinds of question", "Ba kiểu câu hỏi")}
<p>Mỗi đề thường hỏi <b>hai việc</b>, và mỗi việc được trả lời trong một đoạn thân bài. Cần đọc kỹ để không trả lời nhầm, ví dụ đề hỏi hậu quả nhưng bài lại viết về giải pháp.</p>
<p><b>Nguyên nhân và giải pháp</b></p>
{exv(("What are the causes of this problem, and what can be done to solve it?", "Nguyên nhân của vấn đề này là gì, và có thể làm gì để giải quyết?"))}
<p><b>Vấn đề và giải pháp</b></p>
{exv(("What problems does this cause? How can they be solved?", "Điều này gây ra những vấn đề gì? Giải quyết chúng bằng cách nào?"))}
<p><b>Nguyên nhân và hậu quả</b></p>
{exv(("Why is this happening? What effects does it have on society?", "Vì sao điều này xảy ra? Nó ảnh hưởng thế nào đến xã hội?"))}
{h3("Useful language", "Cách diễn đạt cần dùng")}
<p>Bài viết cần cho thấy rõ câu nào nói nguyên nhân, câu nào nói hậu quả và câu nào đề xuất giải pháp.</p>
<p><b>Nguyên nhân</b></p>
{exv(("The main cause of air pollution is the use of private vehicles.", "Nguyên nhân chính của ô nhiễm không khí là việc dùng xe cá nhân."),
     ("This problem is largely due to poor public transport.", "Vấn đề này phần lớn do giao thông công cộng kém."),
     ("One reason for this trend is that food delivery has become cheap.", "Một lý do của xu hướng này là giao đồ ăn đã trở nên rẻ."))}
<p><b>Hậu quả</b></p>
{exv(("Poor air quality can lead to serious lung diseases.", "Không khí kém có thể dẫn đến các bệnh phổi nghiêm trọng."),
     ("As a result, families spend more money on medical treatment.", "Do đó, các gia đình tốn nhiều tiền chữa bệnh hơn."),
     ("This may result in lower productivity at work.", "Điều này có thể làm giảm năng suất lao động."))}
<p><b>Giải pháp</b></p>
{exv(("One effective solution is to improve bus and train services.", "Một giải pháp hiệu quả là cải thiện xe buýt và tàu."),
     ("Governments could tackle this problem by taxing harmful products.", "Chính phủ có thể giải quyết vấn đề bằng cách đánh thuế sản phẩm có hại."),
     ("Schools should also teach children how to sort their waste.", "Trường học cũng nên dạy trẻ cách phân loại rác."))}
{xo2(("Traffic lead to pollution.", "thiếu s", "Traffic leads to pollution.", "Giao thông dẫn đến ô nhiễm."),
     ("This problem is due to people drive too much.", "sau due to là danh từ hoặc V-ing", "This problem is due to people driving too much.", "Vấn đề này do người dân lái xe quá nhiều."),
     ("Governments should to build more parks.", "sau should không có to", "Governments should build more parks.", "Chính phủ nên xây thêm công viên."))}
"""))

# ---------------- B ----------------
S.append(("B", "Planning the Essay", "Lập dàn ý", f"""
<p>Bài viết gồm bốn đoạn. Chỉ cần <b>hai ý cho mỗi đoạn thân bài</b>, nhưng mỗi ý phải được giải thích đến nơi.</p>
{table(["Đoạn", "Nhiệm vụ"], [
 ["<b>Introduction</b> · Mở bài", "Diễn đạt lại thực trạng và cho biết bài viết sẽ bàn hai việc gì"],
 ["<b>Body 1</b> · Thân bài 1", "Trả lời câu hỏi thứ nhất (nguyên nhân hoặc vấn đề)"],
 ["<b>Body 2</b> · Thân bài 2", "Trả lời câu hỏi thứ hai (giải pháp hoặc hậu quả)"],
 ["<b>Conclusion</b> · Kết bài", "Tóm tắt hai phần trả lời bằng từ khác"]])}
{h3("The two-sentence introduction", "Mở bài hai câu")}
<p>Câu thứ nhất diễn đạt lại thực trạng trong đề. Câu thứ hai giới thiệu hai nội dung sẽ bàn, không cần nêu chi tiết.</p>
{exv(("In many cities, the amount of household waste is rising quickly.", "Ở nhiều thành phố, lượng rác sinh hoạt đang tăng nhanh."),
     ("This essay will examine the main causes of this problem and suggest some practical solutions.", "Bài viết sẽ xem xét nguyên nhân chính của vấn đề và đề xuất vài giải pháp thực tế."))}
{exv(("Nowadays, a growing number of children take very little exercise.", "Ngày nay, ngày càng nhiều trẻ em rất ít vận động."),
     ("This trend can cause several serious problems, but there are effective ways to deal with them.", "Xu hướng này có thể gây ra nhiều vấn đề nghiêm trọng, nhưng có những cách hiệu quả để giải quyết."))}
{h3("Matching solutions to causes", "Giải pháp phải khớp nguyên nhân")}
<p>Giải pháp chỉ thuyết phục khi nó xử lý đúng <b>nguyên nhân</b> đã nêu ở đoạn trước. Nêu nguyên nhân là xe buýt chậm thì giải pháp phải làm xe buýt nhanh hơn, không phải trồng thêm cây.</p>
<p><b>Nguyên nhân: xe buýt chậm và không đúng giờ</b></p>
{xo2(("The government should plant more trees.", "không chạm đến nguyên nhân", "The government should create separate lanes for buses.", "Chính phủ nên làm làn riêng cho xe buýt."))}
<p><b>Nguyên nhân: đồ ăn nhanh rẻ hơn thực phẩm lành mạnh</b></p>
{xo2(("Schools should give pupils more homework.", "lạc đề", "The government could reduce taxes on fresh fruit and vegetables.", "Chính phủ có thể giảm thuế rau quả tươi."))}
<p><b>Nguyên nhân: người dân không biết cách phân loại rác</b></p>
{xo2(("People should stop producing any rubbish.", "không khả thi", "Local councils could run short courses on recycling.", "Chính quyền địa phương có thể mở các buổi hướng dẫn tái chế."))}
{h3("Developing an idea", "Triển khai ý")}
<p>Cả nguyên nhân, hậu quả và giải pháp đều được giải thích bằng <b>chuỗi nguyên nhân – kết quả</b>, đi đến một trong bốn yếu tố cuối cùng.</p>
{chain("money",
 ("Traffic", "Congested roads → longer journeys → less working time → lower income", "Đường kẹt → đi lại lâu hơn → mất thời gian làm việc → thu nhập thấp hơn"),
 ("Countryside", "Investment in rural factories → more local jobs → a stable income for families", "Đầu tư nhà máy ở nông thôn → thêm việc làm tại chỗ → gia đình có thu nhập ổn định"))}
{chain("health",
 ("Food", "Cheap fast food → more fat and sugar in daily meals → obesity and heart disease", "Đồ ăn nhanh rẻ → bữa ăn nhiều béo và đường → béo phì và bệnh tim"),
 ("Cities", "More cycle lanes → more people cycle to work → better physical fitness", "Thêm làn xe đạp → nhiều người đạp xe đi làm → thể lực tốt hơn"))}
{chain("well",
 ("Technology", "Phone use late at night → too little sleep → higher stress → poorer mental health", "Dùng điện thoại khuya → ngủ quá ít → căng thẳng hơn → tinh thần kém đi"),
 ("Work", "A limit on overtime → more time for rest and family → a better quality of life", "Giới hạn tăng ca → thêm thời gian nghỉ ngơi và cho gia đình → chất lượng sống cao hơn"))}
{chain("green",
 ("Waste", "Single-use packaging → more plastic in rivers and seas → damaged ecosystems", "Bao bì dùng một lần → nhiều nhựa ở sông biển → hệ sinh thái bị hủy hoại"),
 ("Energy", "Tax relief for solar panels → more clean electricity → lower carbon emissions", "Giảm thuế pin mặt trời → thêm điện sạch → giảm khí thải carbon"))}
"""))

# ---------------- C ----------------
RUR, RUR_N = model("In many countries, young people are leaving the countryside to live in cities. What are the causes of this trend, and what can be done to solve this problem?", [
 ("Introduction", "In many parts of the world, an increasing number of young people are moving from rural villages to large cities. This essay will examine the main causes of this trend and suggest some practical measures to deal with it.",
  "Ở nhiều nơi trên thế giới, ngày càng nhiều người trẻ rời làng quê lên thành phố lớn. Bài viết sẽ xem xét nguyên nhân chính của xu hướng này và đề xuất vài biện pháp thực tế."),
 ("Body 1", "There are two main causes of this movement. The first is the shortage of well-paid work in the countryside. Many villages depend on farming, which often provides a low and uncertain income, especially when the weather is bad. Cities, in contrast, offer jobs in offices, factories and services with regular salaries. For a young person who wants to save money or raise a family, this difference is very important. The second cause is the difference in public services. Rural areas tend to have fewer universities, hospitals and places of entertainment, so young adults move away in search of a better quality of life.",
  "Có hai nguyên nhân chính. Thứ nhất là thiếu việc làm lương tốt ở nông thôn. Nhiều làng sống dựa vào nông nghiệp, vốn thường cho thu nhập thấp và bấp bênh, nhất là khi thời tiết xấu. Ngược lại, thành phố có việc làm ở văn phòng, nhà máy và ngành dịch vụ với lương đều đặn. Với một người trẻ muốn tiết kiệm hay lập gia đình, sự khác biệt này rất quan trọng. Nguyên nhân thứ hai là chênh lệch về dịch vụ công. Nông thôn thường ít đại học, bệnh viện và nơi giải trí hơn, nên người trẻ ra đi để tìm chất lượng sống cao hơn."),
 ("Body 2", "Several steps could be taken to address this problem. Governments could offer tax reductions to companies that build factories or food processing plants in rural regions. This would create local jobs and give young workers a stable income without leaving home. Farmers would also benefit, as nearby processing plants could buy their crops at a more stable price. In addition, more money should be spent on village schools, clinics and internet connections. With reliable internet, people can study online or sell local products to customers across the country, which raises household earnings.",
  "Có thể thực hiện một số bước để giải quyết. Chính phủ có thể giảm thuế cho công ty xây nhà máy hoặc cơ sở chế biến thực phẩm ở nông thôn. Việc này tạo việc làm tại chỗ và cho người lao động trẻ thu nhập ổn định mà không phải xa nhà. Nông dân cũng được lợi, vì nhà máy chế biến gần đó có thể thu mua nông sản với giá ổn định hơn. Ngoài ra, nên chi nhiều hơn cho trường làng, trạm y tế và đường truyền internet. Có internet ổn định, người dân có thể học trực tuyến hoặc bán đặc sản cho khách khắp cả nước, giúp tăng thu nhập gia đình."),
 ("Conclusion", "In conclusion, young people mainly leave the countryside because of limited employment and weak public services. Investment in rural businesses and facilities can give them good reasons to stay and build their futures in their home towns.",
  "Tóm lại, người trẻ rời nông thôn chủ yếu vì thiếu việc làm và dịch vụ công yếu. Đầu tư vào doanh nghiệp và cơ sở vật chất ở nông thôn có thể cho họ lý do chính đáng để ở lại và xây dựng tương lai tại quê hương."),
], "cities")
PLA, PLA_N = model("The amount of plastic waste is increasing around the world. What problems does this cause, and what solutions can you suggest?", [
 ("Introduction", "Across the world, people are throwing away more plastic than ever before. This essay will discuss the serious problems that this waste creates and propose some realistic solutions.",
  "Trên khắp thế giới, người ta đang vứt đi nhiều nhựa hơn bao giờ hết. Bài viết sẽ bàn về những vấn đề nghiêm trọng do loại rác này gây ra và đề xuất vài giải pháp khả thi."),
 ("Body 1", "Plastic waste causes harm in at least two ways. Firstly, it damages the natural environment. A large quantity of bags and bottles ends up in rivers and oceans, where fish, turtles and seabirds may swallow them or become trapped. Others starve because their stomachs fill up with waste instead of food. Because plastic takes hundreds of years to break down, this damage threatens ecosystems for many generations. Secondly, it can affect human health. Large pieces slowly break into tiny particles that enter seafood and drinking water, and scientists are concerned that these may increase the risk of illness.",
  "Rác nhựa gây hại ít nhất theo hai cách. Thứ nhất, nó hủy hoại môi trường tự nhiên. Một lượng lớn túi và chai trôi ra sông biển, nơi cá, rùa và chim biển có thể nuốt phải hoặc bị mắc kẹt. Một số con khác chết đói vì dạ dày đầy rác thay vì thức ăn. Vì nhựa mất hàng trăm năm để phân hủy, tổn hại này đe dọa hệ sinh thái qua nhiều thế hệ. Thứ hai, nó có thể ảnh hưởng đến sức khỏe con người. Mảnh lớn dần vỡ thành hạt li ti lẫn vào hải sản và nước uống, và các nhà khoa học lo ngại chúng có thể làm tăng nguy cơ bệnh tật."),
 ("Body 2", "Both governments and individuals can help to solve these problems. Governments could ban unnecessary single-use items, such as thin shopping bags and plastic straws, or charge a fee for them. A small charge encourages shoppers to bring their own bags, so much less rubbish is produced. The money collected can then be used to clean up polluted rivers and beaches. Individuals, for their part, should reuse containers and separate recyclable materials at home. When more plastic is recycled, less of it is left in the environment, which helps to keep water supplies clean and protect public health.",
  "Cả chính phủ lẫn cá nhân đều có thể góp phần giải quyết. Chính phủ có thể cấm đồ dùng một lần không cần thiết, như túi ni lông mỏng và ống hút nhựa, hoặc thu phí. Một khoản phí nhỏ khuyến khích người mua tự mang túi, nhờ đó rác giảm đi nhiều. Số tiền thu được có thể dùng để làm sạch sông và bãi biển ô nhiễm. Về phần mình, mỗi người nên tái sử dụng hộp đựng và phân loại vật liệu tái chế tại nhà. Khi nhiều nhựa được tái chế hơn, lượng nhựa tồn lại trong môi trường ít đi, giúp giữ nguồn nước sạch và bảo vệ sức khỏe cộng đồng."),
 ("Conclusion", "In conclusion, plastic waste is a threat to both wildlife and people. It can be reduced if governments limit single-use products and ordinary citizens change their daily habits.",
  "Tóm lại, rác nhựa đe dọa cả động vật hoang dã lẫn con người. Có thể giảm rác nhựa nếu chính phủ hạn chế sản phẩm dùng một lần và người dân thay đổi thói quen hằng ngày."),
], "oceans")
SHOP, SHOP_N = model("More and more people are choosing to shop online. What are the causes of this trend, and what effects does it have?", [
 ("Introduction", "In recent years, online shopping has become a normal part of life for millions of people. This essay will explain why this change has occurred and consider its effects on society.",
  "Những năm gần đây, mua sắm trực tuyến đã trở thành một phần bình thường trong đời sống của hàng triệu người. Bài viết sẽ giải thích vì sao có thay đổi này và xem xét ảnh hưởng của nó đến xã hội."),
 ("Body 1", "The popularity of internet shopping has two main causes. The most obvious one is convenience. With a smartphone, customers can order goods at any time of day and have them delivered to their door, which saves hours of travelling and queuing. This is particularly helpful for busy parents, elderly people and those who live far from large stores. Another cause is price. Online sellers often do not need to rent expensive premises in city centres, so they can charge less than traditional shops. Buyers can also compare many offers within minutes and choose the cheapest one, leaving them with more money for other needs.",
  "Sự phổ biến của mua sắm qua mạng có hai nguyên nhân chính. Rõ nhất là sự tiện lợi. Với điện thoại thông minh, khách đặt hàng bất cứ lúc nào và được giao tận cửa, tiết kiệm nhiều giờ đi lại và xếp hàng. Điều này đặc biệt hữu ích cho cha mẹ bận rộn, người cao tuổi và người sống xa cửa hàng lớn. Nguyên nhân khác là giá cả. Người bán trực tuyến thường không phải thuê mặt bằng đắt tiền ở trung tâm, nên có thể bán rẻ hơn cửa hàng truyền thống. Người mua còn so sánh nhiều nơi chỉ trong vài phút và chọn chỗ rẻ nhất, để dành thêm tiền cho nhu cầu khác."),
 ("Body 2", "This trend has both economic and environmental effects. Many small local shops lose customers and may be forced to close, leaving shop assistants without an income. At the same time, new jobs appear in warehouses and delivery companies. However, these positions are not always suitable for the people who have lost their work. The environment is also affected. Each parcel is usually wrapped in layers of cardboard and plastic, and delivery vehicles travel through residential streets all day. The extra waste and exhaust gases make it harder for cities to develop in a sustainable way.",
  "Xu hướng này có ảnh hưởng cả về kinh tế lẫn môi trường. Nhiều cửa hàng nhỏ ở địa phương mất khách và có thể phải đóng cửa, khiến nhân viên bán hàng mất thu nhập. Cùng lúc đó, việc làm mới xuất hiện ở kho hàng và công ty giao nhận. Tuy nhiên, các vị trí này không phải lúc nào cũng phù hợp với người đã mất việc. Môi trường cũng bị ảnh hưởng. Mỗi gói hàng thường được bọc nhiều lớp bìa và nhựa, còn xe giao hàng chạy qua khu dân cư suốt ngày. Rác và khí thải tăng thêm khiến thành phố khó phát triển bền vững hơn."),
 ("Conclusion", "In conclusion, people turn to online shopping mainly because it is convenient and often cheaper. However, it changes the job market and places additional pressure on the environment.",
  "Tóm lại, người ta chuyển sang mua sắm trực tuyến chủ yếu vì tiện và thường rẻ hơn. Tuy nhiên, nó làm thay đổi thị trường việc làm và gây thêm áp lực cho môi trường."),
], "shopping")
S.append(("C", "Writing the Essay", "Viết bài hoàn chỉnh", f"""
<p>Ba bài mẫu dưới đây trả lời ba kiểu câu hỏi khác nhau.</p>
{h3("Causes and solutions", "Bài mẫu: nguyên nhân và giải pháp")}
{RUR}
{h3("Problems and solutions", "Bài mẫu: vấn đề và giải pháp")}
{PLA}
{h3("Causes and effects", "Bài mẫu: nguyên nhân và hậu quả")}
{SHOP}
{h3("Common mistakes", "Lỗi thường gặp")}
<p><b>Đề chỉ hỏi nguyên nhân và giải pháp</b></p>
{xo2(("I completely agree that this is a terrible problem.", "nêu quan điểm khi đề không hỏi", "This essay will examine why this problem occurs and how it can be solved.", "Bài viết sẽ xem xét vì sao vấn đề này xảy ra và giải quyết thế nào."),
     ("The government must do something about it.", "giải pháp quá chung chung", "The government should provide cheaper and more frequent bus services.", "Chính phủ nên cung cấp xe buýt rẻ hơn và chạy thường xuyên hơn."),
     ("There are many causes, such as cars, factories, farms, fires and so on.", "liệt kê mà không giải thích", "The main cause is heavy traffic, which releases harmful gases every day.", "Nguyên nhân chính là xe cộ đông đúc, ngày nào cũng thải khí độc."))}
"""))

# ---------------- PRACTICE ----------------
CS, PS, CE, OP = "causes and solutions", "problems and solutions", "causes and effects", "an opinion"
E1 = [
 ("Why is this happening? What can be done about it?", CS), ("What difficulties does this create, and how can they be overcome?", PS),
 ("What are the reasons for this trend, and how does it affect society?", CE), ("To what extent do you agree or disagree?", OP),
 ("What problems does this cause? What measures could solve them?", PS), ("What has led to this situation, and what are its consequences?", CE),
 ("Do you agree or disagree with this statement?", OP), ("What are the causes of this problem, and how can it be tackled?", CS),
 ("Why do you think this is the case, and what impact does it have?", CE), ("What issues does this raise, and what can governments do to deal with them?", PS),
 ("What factors are responsible for this, and what steps should be taken to stop it?", CS), ("How far do you agree with this view?", OP),
]
WHY1 = "causes / reasons / why / factors: nguyên nhân. problems / difficulties / issues: vấn đề. effects / impact / consequences: hậu quả. solve / tackle / measures / steps: giải pháp."
E2 = [  # cause, matching solution, wrong x3
 ("Many people drive because buses are slow.", "Create separate lanes so that buses can travel faster.", "Build more car parks in the city centre.", "Teach pupils how to recycle paper.", "Lower the price of new cars."),
 ("Children eat junk food because it is sold in school canteens.", "Require school canteens to serve healthy meals instead.", "Give pupils longer summer holidays.", "Open more fast-food shops near schools.", "Build a new library in every school."),
 ("Young people leave villages because there are few jobs.", "Encourage companies to open factories in rural areas.", "Build taller apartment blocks in the capital.", "Ban young people from using smartphones.", "Plant more flowers along village roads."),
 ("Residents throw away recyclable items because they do not know how to sort them.", "Provide clear instructions and colour-coded bins.", "Collect household rubbish only once a month.", "Sell more goods in plastic packaging.", "Reduce the number of recycling centres."),
 ("Students are tired because they use their phones late at night.", "Encourage parents to keep phones out of bedrooms at bedtime.", "Start school lessons one hour earlier.", "Give every student a second phone.", "Add more windows to classrooms."),
 ("Air is polluted because old factories release thick smoke.", "Require factories to install modern filters.", "Move more factories into residential areas.", "Cut down trees around industrial zones.", "Encourage people to open their windows."),
 ("Office workers exercise little because they have no time after work.", "Limit overtime and offer short exercise breaks.", "Make the working day three hours longer.", "Remove sports centres from business districts.", "Provide more comfortable office chairs."),
 ("Energy is wasted because household appliances are old and inefficient.", "Offer discounts to families who buy energy-saving models.", "Make electricity completely free.", "Advise families to leave lights on all night.", "Raise the tax on energy-saving appliances."),
 ("Elderly people find technology difficult because nobody shows them how to use it.", "Run free computer classes for older residents.", "Make government services available only online.", "Sell smartphones with smaller screens.", "Close local help centres."),
 ("Tourists damage historic sites because too many visit at the same time.", "Limit the number of tickets sold each day.", "Reduce ticket prices during busy seasons.", "Advertise the sites more widely.", "Allow visitors to touch ancient walls."),
 ("Food is wasted because shoppers buy more than they need.", "Run campaigns that encourage people to plan their meals.", "Offer bigger discounts for buying in bulk.", "Make shopping trolleys much larger.", "Ask supermarkets to close at weekends."),
 ("Parks are dirty because there are very few rubbish bins.", "Place more bins along paths and near benches.", "Remove the remaining bins to save money.", "Paint the park gates a brighter colour.", "Charge visitors to sit on the grass."),
]
E3 = [  # task, topic sentence, wrong x3
 ("Đề: trẻ em ít vận động. Body 1: nguyên nhân.", "There are several reasons why children today are less active.", "There are several ways to make children more active.", "Children usually start school at the age of six.", "I completely agree that sport is interesting."),
 ("Đề: trẻ em ít vận động. Body 2: giải pháp.", "Schools and parents can take a number of steps to address this problem.", "This lack of exercise has a number of causes.", "Some sports are played with a ball.", "Children become overweight for many reasons."),
 ("Đề: rác nhựa. Body 1: vấn đề gây ra.", "Plastic waste creates serious problems for both nature and people.", "Plastic waste could be reduced in several ways.", "Plastic was invented a long time ago.", "Many shops are open in the evening."),
 ("Đề: rác nhựa. Body 2: giải pháp.", "A number of measures could help to reduce plastic waste.", "Plastic waste harms animals in several ways.", "Bottles are made in different shapes.", "There are many reasons for this increase."),
 ("Đề: mua sắm trực tuyến. Body 1: nguyên nhân.", "Online shopping has grown for two main reasons.", "Online shopping has two important effects.", "Online shopping could be limited in two ways.", "Parcels come in many sizes."),
 ("Đề: mua sắm trực tuyến. Body 2: hậu quả.", "This trend has a significant impact on local businesses.", "This trend is mainly caused by busy lifestyles.", "This trend should be stopped by the government.", "Most websites have a search box."),
 ("Đề: kẹt xe. Body 1: nguyên nhân.", "Traffic congestion is mainly caused by the growth in private car ownership.", "Traffic congestion leads to delays and pollution.", "Traffic congestion can be eased by better public transport.", "Traffic lights have three colours."),
 ("Đề: kẹt xe. Body 2: giải pháp.", "The most effective solution is to invest in public transport.", "The most serious effect is the loss of working time.", "The main cause is the rising number of cars.", "The oldest cars are often the noisiest."),
 ("Đề: dân số già. Body 1: vấn đề gây ra.", "An ageing population puts great pressure on healthcare and pensions.", "Governments can respond to an ageing population in several ways.", "People are living longer thanks to better medicine.", "Grandparents often enjoy gardening."),
 ("Đề: dân số già. Body 2: giải pháp.", "Several policies could help societies to cope with this change.", "An older population causes several financial difficulties.", "Life expectancy has risen for several reasons.", "Retirement parties are often held at work."),
 ("Đề: ngôn ngữ thiểu số mai một. Body 1: nguyên nhân.", "The decline of minority languages can be explained by two main factors.", "The decline of minority languages can be prevented in two ways.", "Losing a language has serious cultural consequences.", "Some languages have very long alphabets."),
 ("Đề: ngôn ngữ thiểu số mai một. Body 2: hậu quả.", "When a language disappears, the consequences for a community are serious.", "Languages disappear because young people move away.", "Schools should teach minority languages.", "A dictionary is a useful book."),
]
E4 = [
 ("Many drivers sit in traffic for an hour every morning.", "They lose working time, which can reduce their income.", "They gain extra hours to finish their work.", "Cars are made in many countries.", "Some roads are named after famous people."),
 ("Fast food contains large amounts of fat and sugar.", "People who eat it often therefore have a higher risk of obesity.", "People who eat it often therefore become much fitter.", "Fast food is usually served in paper boxes.", "Restaurants often play music."),
 ("Factories pour untreated waste into rivers.", "Fish die and the water becomes unsafe, which damages ecosystems.", "The water becomes clean enough to drink.", "Factories usually have tall chimneys.", "Rivers flow from mountains to the sea."),
 ("Teenagers use their phones late into the night.", "They sleep too little, which can harm their mental health.", "They wake up feeling unusually rested.", "Phone cases come in many colours.", "Batteries are charged with cables."),
 ("A city builds safe lanes for cyclists.", "More residents cycle to work, which improves their physical fitness.", "Fewer residents are able to cycle anywhere.", "Bicycles have two wheels.", "Helmets are sold in sports shops."),
 ("Village clinics close because of a lack of money.", "Patients must travel far for treatment, which puts their lives at risk.", "Patients receive treatment more quickly than before.", "Doctors study for many years.", "Clinics often have white walls."),
 ("Shops begin to charge for plastic bags.", "Customers bring their own bags, so less plastic reaches the environment.", "Customers take more free bags than before.", "Shops open early in the morning.", "Bags can have printed logos."),
 ("Companies require staff to work very long hours.", "Employees have little time to rest, so their stress levels rise.", "Employees enjoy far more free time.", "Offices are usually locked at night.", "Company names are written on doors."),
 ("The government invests in wind and solar power.", "Less coal is burned, so carbon emissions fall.", "More coal is burned, so the air becomes dirtier.", "Windmills were used in the past.", "The sun is very far away."),
 ("Many small shops close because customers buy online.", "Shop assistants lose their jobs and therefore their income.", "Shop assistants receive much higher salaries.", "Shop windows are often decorated.", "Websites use bright pictures."),
 ("Young people move away and leave farms without workers.", "Less food is produced, which can raise prices for consumers.", "Food immediately becomes much cheaper.", "Farm animals need names.", "Fields are usually flat."),
 ("Forests are cleared to create farmland.", "Many species lose their homes, which reduces biodiversity.", "Many more species find places to live.", "Paper is made in large mills.", "Trees can be very tall."),
]
EX = [
 ("Exercise 1", "Đề bài yêu cầu viết về điều gì?", [(s, [a] + [x for x in (CS, PS, CE, OP) if x != a], WHY1) for s, a in E1]),
 ("Exercise 2", "Chọn giải pháp xử lý đúng nguyên nhân.",
  [(s, [c, a, b, d], "Giải pháp đúng xử lý trực tiếp nguyên nhân đã nêu. Các câu còn lại không liên quan hoặc làm vấn đề nặng thêm.") for s, c, a, b, d in E2]),
 ("Exercise 3", "Chọn câu chủ đề phù hợp với nhiệm vụ của đoạn.",
  [(s, [c, a, b, d], "Câu chủ đề đúng trả lời đúng câu hỏi của đoạn (nguyên nhân, vấn đề, hậu quả hoặc giải pháp).") for s, c, a, b, d in E3]),
 ("Exercise 4", "Chọn câu tiếp theo để hoàn thành chuỗi ý.",
  [(s, [c, a, b, d], "Câu đúng nối trực tiếp với ý trước và đi đến tiền bạc, sức khỏe, chất lượng sống hoặc phát triển bền vững.") for s, c, a, b, d in E4]),
]
GAPS = ("Exercise 5", "Hoàn thành hai đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["also", "because", "cause", "however", "one", "reason", "result", "should", "solve", "which"],
  "<b>Traffic congestion is getting worse in many cities. What are the causes, and what can be done?</b><br>The growing number of private cars is the main [[cause]] of traffic jams. Many people drive [[because]] buses are slow and crowded. As a [[result]], roads become blocked, [[which]] wastes working time and reduces income. To [[solve]] this problem, governments [[should]] improve public transport. [[One]] other step is to charge drivers who enter the city centre. Such a fee would [[also]] raise money for new bus routes. It is only fair, [[however]], if a good alternative exists, for the [[reason]] that poorer workers still need to travel."),
 (["due", "effective", "furthermore", "lead", "less", "measure", "such", "tackle", "therefore", "unless"],
  "<b>Childhood obesity is increasing. What problems does this cause, and what solutions are there?</b><br>More children are overweight, largely [[due]] to changes in daily life: they eat more fast food and spend [[less]] time playing outside. Extra weight can [[lead]] to diabetes and heart disease. [[Furthermore]], treating these illnesses is expensive for families. One useful [[measure]] would be to ban sugary drinks in schools. Another [[effective]] step is to offer daily activities, [[such]] as football or swimming. These steps may fail, [[unless]] parents also serve healthy meals at home. Schools and families must [[therefore]] [[tackle]] the problem together."),
])
Q6 = ["main cause / pollution / traffic", "problem / due to / poor planning", "smoking / lead to / lung disease", "one solution / improve / public transport",
      "government / should / tax / sugary drinks", "schools / could / teach / recycling", "long working hours / result in / stress", "unless / people / save / water",
      "ageing population / increase / pressure / hospitals", "this trend / affect / small shops", "online courses / help / rural students", "by / planting / trees / cities / reduce / heat"]

if __name__ == "__main__":
    assert min(RUR_N, PLA_N, SHOP_N) >= 250, (RUR_N, PLA_N, SHOP_N)
    EXS = shuffle(EX, 20261226)
    prac = "".join(render_mc(*e) for e in EXS) + render_gap(*GAPS)
    total = sum(len(e[2]) for e in EXS)
    items6 = '<div class="wgrid">' + "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(x)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(x)}"></textarea></div>' for i, x in enumerate(Q6)) + "</div>"
    wr, wjs = writing("gg_t2p_", "Writing Task 2: Problem and Solution Essays", "Exercise 6", "Viết câu nguyên nhân, hậu quả, giải pháp", "Exercise 7", "Viết bài luận hoàn chỉnh", items6,
      '<p>Viết một câu học thuật từ mỗi nhóm từ khóa.</p><div class="note"><p><b>Ví dụ:</b> main cause / floods / heavy rain → <i>The main cause of these floods is heavy rain.</i></p></div>',
      '<p>Viết bài luận cho đề dưới đây, ít nhất 250 từ, theo bố cục bốn đoạn. Trả lời đủ cả hai câu hỏi và để giải pháp khớp với vấn đề đã nêu.</p>',
      '<div class="box" style="font-weight:400"><i>Many young people spend too much time on their smartphones. What problems does this cause, and what solutions can you suggest?</i></div>')
    prac += wr
    lead = ("<b class='k'>Bài luận vấn đề và giải pháp</b> hỏi về <b class='k'>nguyên nhân</b>, <b class='k'>hậu quả</b> hoặc <b class='k'>cách giải quyết</b> một thực trạng. "
            "Mỗi đoạn thân bài trả lời một câu hỏi, và giải pháp phải khớp với vấn đề đã nêu.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 2: Problem and Solution Essays", "Bài luận vấn đề và giải pháp", crumb, lead, S, prac, mc_js(total) + wjs))
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 essay; models", RUR_N, PLA_N, SHOP_N, "words")
