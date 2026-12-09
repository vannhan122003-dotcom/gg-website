#!/usr/bin/env python3
"""PRIVATE preview of «Hedging · Ngôn ngữ thận trọng». Vietnamese explanations, English examples (rule 09/12/2026).
Source: Mr. Nhan's Hedging lessons (Pre M 17/10/2026, Pre J 22/07/2026, Pre D 02/11/2025 – fish-story cartoon)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
OUT = os.path.join(D, "preview", "hedging.html")
from hedging_vi import VI_HEDGING
VI.update(VI_HEDGING)   # Vietnamese line under every teaching example (exercises stay English)

S = []
# ---------------- A ----------------
S.append(("A", "What Is Hedging?", "Hedging là gì?", f"""
{pic("hd-exaggeration.jpg", "A man exaggerating the size of a fish", f"<b>Hedging</b> (ngôn ngữ thận trọng) là cách dùng từ ngữ để làm nhẹ mức độ khẳng định, cho thấy một nhận định có thể có ngoại lệ. Khi nói chuyện hằng ngày, người ta thường nói quá ({t('exaggeration')}), giống như người câu cá kể con cá to gấp nhiều lần thực tế, và người nghe không để ý. Trong văn học thuật, nói quá khiến bài viết thiếu chính xác và kém thuyết phục, vì rất ít nhận định đúng với mọi người, ở mọi nơi và vào mọi lúc.")}
{h3("Everyday speech and academic writing", "Lời nói hằng ngày và văn viết học thuật")}
<p>Trong mỗi cặp câu dưới đây, câu thứ nhất phù hợp khi nói chuyện, câu thứ hai phù hợp với bài viết học thuật.</p>
{table(["Everyday speech · Lời nói hằng ngày", "Academic writing · Văn viết học thuật"], [
 ["Everyone loves money!", "<b>Most</b> people value financial security."],
 ["Young people are always on their phones.", "<b>Many</b> young people spend a large amount of time on their phones."],
 ["Fast food makes people fat.", "Eating fast food regularly <b>may</b> lead to weight gain."],
 ["Medical students always study hard.", "<b>Many</b> medical students study hard."]])}
{h3("When to hedge", "Khi nào cần dùng hedging")}
<p>Dùng hedging khi khái quát về một nhóm người, khi dự đoán tương lai, khi nêu nguyên nhân và kết quả, và khi trình bày kết quả nghiên cứu.</p>
{xo(("Students who live in dormitories make more friends.", "Students who live in dormitories <b>tend to</b> make more friends. <span class='vi'>(khái quát · generalisation)</span>"),
    ("Self-driving cars will replace taxis.", "Self-driving cars <b>could</b> replace many taxis in the future. <span class='vi'>(dự đoán · prediction)</span>"),
    ("Long working hours cause stress.", "Long working hours <b>can contribute to</b> stress. <span class='vi'>(nguyên nhân · cause)</span>"),
    ("The study proves that music improves memory.", "The study <b>suggests</b> that music <b>may</b> improve memory. <span class='vi'>(nghiên cứu · research)</span>"))}
{h3("Do not over-hedge", "Không lạm dụng hedging")}
<p>Sự thật đã được kiểm chứng thì không cần hedging. Dùng quá nhiều từ thận trọng trong một câu khiến câu yếu và mơ hồ. Trong IELTS Writing Task 2, quan điểm của người viết ({t('opinion')}) vẫn phải rõ ràng; hedging dùng cho các nhận định khái quát, không dùng để làm mờ quan điểm.</p>
{xo(("It seems that the Earth possibly orbits the Sun.", "The Earth orbits the Sun. <span class='vi'>(sự thật · fact)</span>"),
    ("It might possibly be true that some students may perhaps benefit from online courses.", "Some students <b>may</b> benefit from online courses. <span class='vi'>(một từ thận trọng là đủ)</span>"),
    ("It could perhaps be argued that governments might possibly need to invest more in public transport.", "I believe that governments should invest more in public transport, as it <b>can</b> reduce traffic congestion. <span class='vi'>(quan điểm rõ ràng)</span>"))}
"""))

# ---------------- B ----------------
S.append(("B", "Hedging with Adverbs", "Hedging bằng trạng từ", f"""
{h3("Adverbs of frequency", "Trạng từ chỉ tần suất")}
<p>Thay {t('always')} và {t('never')} bằng các trạng từ chỉ tần suất ở mức vừa phải.</p>
{box("always, never ✗ &nbsp;→&nbsp; usually, often, frequently, sometimes, occasionally, rarely, seldom, almost always, hardly ever ✓")}
{xo(("Teenagers always ignore their parents' advice.", "Teenagers <b>sometimes</b> ignore their parents' advice."),
    ("Buses in big cities are never on time.", "Buses in big cities are <b>often</b> late during rush hour."),
    ("Students never read the instructions carefully.", "Students <b>do not always</b> read the instructions carefully."))}
{h3("Adverbs of certainty and degree", "Trạng từ chỉ mức độ chắc chắn")}
<p>Thay các trạng từ tuyệt đối như {t('definitely, certainly, completely, totally, obviously')} bằng các trạng từ thận trọng hơn.</p>
{box("definitely, certainly, completely, totally, obviously ✗ &nbsp;→&nbsp; probably, possibly, perhaps, generally, largely, mainly, partly, to some extent ✓")}
{xo(("Online learning will definitely replace traditional schools.", "Online learning will <b>probably</b> become more common in schools."),
    ("Social media has completely changed the way people communicate.", "Social media has <b>largely</b> changed the way people communicate."),
    ("Traffic jams are totally caused by private cars.", "Traffic jams are <b>partly</b> caused by the growing number of private cars."))}
"""))

# ---------------- C ----------------
S.append(("C", "Hedging with Quantifiers", "Hedging bằng lượng từ", f"""
{h3("Replacing all, every and everyone", "Thay all, every và everyone")}
{box("all, every, everyone, everybody ✗ &nbsp;→&nbsp; most, many, a large number of, a majority of, some, several, a few ✓")}
{xo(("All students hate exams.", "<b>Many</b> students feel nervous before exams."),
    ("Everyone wants to live in a big city.", "<b>A large number of</b> young people want to live in big cities."),
    ("Everybody uses social media nowadays.", "<b>A majority of</b> young people use social media every day."))}
{h3("Replacing no, nobody and none", "Thay no, nobody và none")}
{box("no, nobody, none ✗ &nbsp;→&nbsp; few, not many, not all, a small number of, only a minority of ✓")}
{xo(("Nobody reads newspapers anymore.", "<b>Fewer</b> people read printed newspapers than in the past."),
    ("No students enjoy homework.", "<b>Not all</b> students enjoy homework."),
    ("None of the elderly can use smartphones.", "<b>Some</b> elderly people find smartphones difficult to use."))}
"""))

# ---------------- D ----------------
S.append(("D", "Hedging with Modal Verbs", "Hedging bằng động từ khuyết thiếu", f"""
<p>Động từ khuyết thiếu ({t('modal verbs')}) luôn đi với động từ nguyên mẫu không <i>to</i>: <i>may increase</i>, không viết <i>may increases</i> hay <i>may to increase</i>.</p>
{h3("may, might and could", "Diễn đạt khả năng có thể xảy ra")}
<p>Thay {t('will')} hoặc thì hiện tại đơn mang nghĩa chắc chắn bằng {t('may, might, could')}.</p>
{xo(("Artificial intelligence will take all office jobs.", "Artificial intelligence <b>might</b> take over some office tasks."),
    ("Higher fuel taxes will reduce traffic.", "Higher fuel taxes <b>could</b> reduce traffic in city centres."),
    ("Eating too much sugar causes diabetes.", "Eating too much sugar <b>may</b> increase the risk of diabetes."))}
{h3("can", "Diễn đạt điều có thể xảy ra trong một số trường hợp")}
<p>{t('can')} cho thấy một điều có thể xảy ra, nhưng không phải lúc nào cũng xảy ra.</p>
{xo(("Tourism damages the environment.", "Tourism <b>can</b> damage the environment."),
    ("Living alone makes elderly people lonely.", "Living alone <b>can</b> make elderly people feel lonely."),
    ("Part-time jobs harm students' studies.", "Part-time jobs <b>can</b> affect students' studies."))}
{h3("should instead of must", "Đưa ra lời khuyên thay vì bắt buộc")}
<p>Khi đề xuất giải pháp, {t('should')} thường phù hợp hơn {t('must')}, vì đây là ý kiến của người viết, không phải quy định.</p>
{xo(("Governments must ban all cars from city centres.", "Governments <b>should</b> limit the number of cars in city centres."),
    ("Parents must stop their children from playing video games.", "Parents <b>should</b> limit the time their children spend on video games."),
    ("Every student must learn a foreign language.", "Students <b>should</b> learn at least one foreign language."))}
"""))

# ---------------- E ----------------
S.append(("E", "Hedging with Verbs and Phrases", "Hedging bằng động từ và cụm từ", f"""
{h3("tend to and be likely to", "Diễn đạt xu hướng")}
<p>Cấu trúc: <i>tend to + V</i> và <i>be likely to + V</i>.</p>
{xo(("Wealthy people live longer.", "Wealthy people <b>tend to</b> live longer."),
    ("Children who read every day do better at school.", "Children who read every day <b>are likely to</b> do better at school."),
    ("Prices rise before Tết.", "Prices <b>tend to</b> rise before Tết."))}
{h3("seem and appear", "Diễn đạt điều có vẻ đúng")}
<p>Cấu trúc: <i>seem / appear to + V</i>, <i>seem / appear to have + V3</i> (cho sự việc đã xảy ra), hoặc <i>It seems / appears that + mệnh đề</i>.</p>
{xo(("The new metro line has solved the traffic problem.", "The new metro line <b>appears to have</b> reduced traffic."),
    ("Young people read fewer printed books than older people.", "Young people <b>seem to</b> read fewer printed books than older people."),
    ("The new policy is successful.", "<b>It seems that</b> the new policy is successful."))}
{h3("suggest and indicate", "Trình bày kết quả nghiên cứu")}
<p>Thay {t('prove')} hoặc {t('show clearly')} bằng {t('suggest')} hoặc {t('indicate')}, vì một nghiên cứu hiếm khi chứng minh được điều gì một cách tuyệt đối.</p>
{xo(("This study proves that coffee is good for health.", "This study <b>suggests</b> that drinking coffee in moderation <b>may</b> benefit health."),
    ("The data proves that online courses are better than classroom courses.", "The data <b>indicates</b> that online courses <b>can</b> be effective for some learners."),
    ("Research shows that all teenagers are addicted to their phones.", "Research <b>indicates</b> that <b>many</b> teenagers spend several hours a day on their phones."))}
{h3("It is possible / likely that … and There is a possibility / tendency …", "Hedging bằng tính từ và danh từ")}
<p>Thay {t('It is certain / clear that …')} và {t('It is a fact that …')} bằng các tính từ và danh từ thận trọng: {t('possible, likely, a possibility, a tendency')}.</p>
{xo(("It is certain that house prices will rise.", "<b>It is likely that</b> house prices will rise."),
    ("It is a fact that city life is more stressful than country life.", "<b>It is possible that</b> city life is more stressful than country life."),
    ("It is clear that robots will replace teachers.", "<b>There is a possibility that</b> robots will support teachers in the classroom."),
    ("People always spend more money at weekends.", "<b>There is a tendency for</b> people to spend more money at weekends."))}
"""))

# ---------------- F ----------------
S.append(("F", "Hedging in a Paragraph", "Hedging trong đoạn văn", f"""
<p>Trong một đoạn văn, hãy kết hợp nhiều cách hedging khác nhau thay vì lặp lại một từ.</p>
{h3("Sentences", "Câu")}
{xo(("Technology is completely changing every aspect of our lives. People use it all the time in every situation.", "Technology <b>appears to be</b> changing <b>many</b> aspects of our lives. People <b>tend to</b> use it <b>frequently</b> in a wide range of situations."),
    ("Everyone agrees that university education is the only way to become successful.", "University education is <b>often considered</b> one of the most effective ways to achieve success."),
    ("Climate change will definitely destroy the planet if governments do not act immediately.", "Climate change <b>could</b> cause severe problems in the future if governments fail to respond effectively."))}
{h3("Paragraphs", "Đoạn văn")}
{xo(("Smartphones have completely destroyed family life. Every teenager spends all day on the phone, and parents never talk to their children. Experts have proved that phones make all young people unhappy. In the future, families will stop talking to each other.",
     "Smartphones <b>appear to have</b> changed family life in <b>many</b> homes. <b>Many</b> teenagers spend several hours a day on their phones, and <b>some</b> parents talk to their children <b>less often</b> than in the past. Research <b>suggests</b> that heavy phone use <b>may</b> affect young people's well-being. If this trend continues, family members <b>could</b> spend less time talking to each other."),
    ("Online learning is the best way to study. Every student learns faster online, and teachers are no longer necessary. Studies prove that classroom lessons are a waste of time. Soon, all schools will close.",
     "Online learning <b>can</b> be an effective way to study. <b>Many</b> students learn at their own pace online, although teachers <b>appear to</b> play an important role. Research <b>suggests</b> that online courses <b>can</b> be as effective as classroom lessons for <b>some</b> subjects. In the future, schools <b>may</b> combine online and classroom learning."),
    ("Tourism always destroys local culture. Every tourist behaves badly, and local people never benefit from tourism. It is a fact that tourism will ruin every beautiful place in the world.",
     "Mass tourism <b>can</b> damage local culture in <b>some</b> places. <b>A small number of</b> tourists behave badly, and local people do <b>not always</b> benefit from tourism. Uncontrolled tourism <b>could</b> harm <b>many</b> beautiful places in the future."))}
"""))

# ---------------- PRACTICE (correct option FIRST) ----------------
EX = [
 ("Exercise 1", "Chọn câu viết theo phong cách học thuật, có hedging phù hợp và đúng ngữ pháp.", [
  ("Social media makes all teenagers unhappy.", ["Social media may make some teenagers unhappy.", "Social media always makes teenagers unhappy.", "Social media may makes some teenagers unhappy.", "Social media makes every teenager unhappy."], "Sau <i>may</i> là động từ nguyên mẫu (<i>make</i>). <i>always</i> và <i>every</i> vẫn tuyệt đối."),
  ("Fast food causes obesity.", ["Eating fast food regularly can contribute to obesity.", "Fast food definitely causes obesity.", "Eating fast food regularly can contributes to obesity.", "Fast food is the only cause of obesity."], "Sau <i>can</i> là động từ nguyên mẫu (<i>contribute</i>)."),
  ("Students who study abroad find better jobs.", ["Students who study abroad tend to find better jobs.", "Students who study abroad always find better jobs.", "Students who study abroad tend find better jobs.", "Every student who studies abroad finds a better job."], "Cấu trúc đúng: <i>tend to + V</i>."),
  ("Robots will replace human workers.", ["Robots are likely to replace some human workers.", "Robots will certainly replace all human workers.", "Robots are likely replace some human workers.", "Robots will replace every human worker."], "Cấu trúc đúng: <i>be likely to + V</i>."),
  ("Exercise prevents depression.", ["Regular exercise may help to reduce the risk of depression.", "Exercise completely prevents depression.", "Regular exercise may helps to reduce the risk of depression.", "Exercise always prevents depression."], "Sau <i>may</i> là động từ nguyên mẫu (<i>help</i>)."),
  ("Older people cannot use technology.", ["Some older people find new technology difficult to use.", "No older people can use technology.", "Some older people finds new technology difficult to use.", "Older people can never use technology."], "<i>people</i> là danh từ số nhiều nên động từ là <i>find</i>."),
  ("Tourism destroys local culture.", ["Mass tourism can damage local culture in some places.", "Tourism destroys local culture everywhere.", "Mass tourism can damages local culture in some places.", "Tourism always destroys local culture."], "Sau <i>can</i> là động từ nguyên mẫu (<i>damage</i>)."),
  ("Online learning is better than classroom learning.", ["For some learners, online learning appears to be more effective than classroom learning.", "Online learning is always better than classroom learning.", "For some learners, online learning appears be more effective than classroom learning.", "Online learning is better than classroom learning for everyone."], "Cấu trúc đúng: <i>appear to + V</i>."),
  ("Bilingual people are smarter.", ["Research suggests that speaking two languages may improve certain thinking skills.", "Research proves that all bilingual people are smarter.", "Research suggest that speaking two languages may improve certain thinking skills.", "Bilingual people are definitely smarter than everyone else."], "<i>Research</i> là danh từ không đếm được nên động từ là <i>suggests</i>."),
  ("Living in a city makes people stressed.", ["Living in a large city can increase stress levels for many people.", "Living in a city makes everyone stressed.", "Living in a large city can increases stress levels for many people.", "City life always makes people stressed."], "Sau <i>can</i> là động từ nguyên mẫu (<i>increase</i>)."),
  ("Homework improves students' results.", ["Homework generally helps students to improve their results.", "Homework always improves every student's results.", "Homework general helps students to improve their results.", "Homework improves all students' results."], "Trước động từ cần trạng từ <i>generally</i>, không dùng tính từ <i>general</i>."),
  ("Reading books improves vocabulary.", ["People who read regularly are likely to have a wider vocabulary.", "People who read regularly certainly have a wider vocabulary.", "People who read regularly are likely having a wider vocabulary.", "All readers have a perfect vocabulary."], "Cấu trúc đúng: <i>be likely to + V</i>."),
  ("Public transport solves traffic problems.", ["Better public transport could reduce traffic congestion in large cities.", "Public transport completely solves traffic problems.", "Better public transport could reduces traffic congestion in large cities.", "Public transport always solves traffic problems."], "Sau <i>could</i> là động từ nguyên mẫu (<i>reduce</i>)."),
  ("Eating breakfast guarantees success at school.", ["Eating breakfast seems to help students concentrate in the morning.", "Eating breakfast always leads to success at school.", "Eating breakfast seems help students concentrate in the morning.", "Every student who eats breakfast succeeds at school."], "Cấu trúc đúng: <i>seem to + V</i>."),
  ("Renewable energy will solve the energy crisis.", ["Renewable energy could help to solve the energy crisis.", "Renewable energy will definitely solve the energy crisis forever.", "Renewable energy could helps to solve the energy crisis.", "Renewable energy is the only solution to the energy crisis."], "Sau <i>could</i> là động từ nguyên mẫu (<i>help</i>)."),
  ("Children learn languages faster than adults.", ["Young children often learn to pronounce a new language more easily than adults.", "Children always learn languages faster than adults.", "Young children often learns to pronounce a new language more easily than adults.", "All children learn languages faster than all adults."], "<i>children</i> là danh từ số nhiều nên động từ là <i>learn</i>."),
  ("Working from home increases productivity.", ["Working from home may increase productivity for some employees.", "Working from home increases every employee's productivity.", "Working from home may increasing productivity for some employees.", "Working from home always increases productivity."], "Sau <i>may</i> là động từ nguyên mẫu (<i>increase</i>)."),
  ("Smartphones distract students.", ["Smartphones can distract students during lessons.", "Smartphones distract all students all the time.", "Smartphones can distracts students during lessons.", "Smartphones always distract every student."], "Sau <i>can</i> là động từ nguyên mẫu (<i>distract</i>)."),
  ("Higher taxes on cigarettes stop people from smoking.", ["Higher taxes on cigarettes tend to reduce smoking rates.", "Higher taxes on cigarettes stop everyone from smoking.", "Higher taxes on cigarettes tend reduce smoking rates.", "Higher taxes on cigarettes always end smoking."], "Cấu trúc đúng: <i>tend to + V</i>."),
  ("Volunteering makes people happier.", ["Volunteering appears to improve many people's well-being.", "Volunteering makes everybody happier.", "Volunteering appear to improve many people's well-being.", "Volunteering always makes people happier."], "<i>Volunteering</i> là chủ ngữ số ít nên động từ là <i>appears</i>."),
 ]),
 ("Exercise 2", "Chọn từ hoặc cụm từ giúp câu thận trọng hơn.", [
  ("______ students find grammar difficult at first.", ["Many", "All", "Every", "No"], "<i>Many</i> không tuyệt đối. <i>Every</i> đi với danh từ số ít."),
  ("Regular exercise ______ reduce the risk of heart disease.", ["can", "will definitely", "will always", "is sure to"], "<i>can</i> cho thấy khả năng, không khẳng định chắc chắn."),
  ("Online shopping ______ leads people to spend more than they planned.", ["often", "always", "completely", "certainly"], "<i>often</i> là trạng từ tần suất ở mức vừa phải."),
  ("It is ______ that prices will rise next year.", ["likely", "certain", "clear", "obvious"], "<i>It is likely that</i> là một dự đoán thận trọng."),
  ("The results ______ that the new teaching method is effective.", ["suggest", "prove", "confirm", "guarantee"], "Kết quả nghiên cứu nên được trình bày bằng <i>suggest</i>."),
  ("Young people ______ to spend more time online than older people.", ["tend", "always", "must", "certainly"], "Cấu trúc <i>tend to + V</i> diễn đạt xu hướng."),
  ("Online shopping has changed the way people shop ______.", ["to some extent", "completely", "forever", "in every way"], "<i>to some extent</i> giới hạn mức độ của nhận định."),
  ("There is a ______ that the new law will reduce crime.", ["possibility", "certainty", "proof", "guarantee"], "<i>There is a possibility that</i> chỉ một khả năng."),
  ("Teenagers who sleep late ______ to perform worse at school.", ["are likely", "always", "must", "are certain"], "Cấu trúc <i>be likely to + V</i>."),
  ("Electric cars ______ become cheaper in the future.", ["may", "will definitely", "must", "are sure to"], "<i>may</i> phù hợp cho một dự đoán về tương lai."),
  ("______, people who exercise regularly live longer.", ["In general", "Always", "Without exception", "Undoubtedly"], "<i>In general</i> cho thấy đây là xu hướng chung, có thể có ngoại lệ."),
  ("Tourism ______ damages the natural environment.", ["sometimes", "always", "inevitably", "completely"], "<i>sometimes</i> không tuyệt đối."),
  ("______ people enjoy listening to music.", ["Most", "All", "Every", "Without exception,"], "<i>Most</i> không tuyệt đối. <i>Every</i> đi với danh từ số ít."),
  ("The new policy ______ have a positive effect on the economy.", ["could", "will certainly", "must", "is guaranteed to"], "<i>could</i> chỉ một khả năng."),
  ("It ______ that more young people are choosing to live alone.", ["seems", "is certain", "is a fact", "is obvious"], "<i>It seems that</i> trình bày nhận định một cách thận trọng."),
  ("Children who grow up with pets are ______ more responsible.", ["often", "always", "definitely", "certainly"], "<i>often</i> là trạng từ tần suất ở mức vừa phải."),
  ("Social media ______ influences young people's opinions.", ["probably", "certainly", "completely", "always"], "<i>probably</i> thể hiện mức độ chắc chắn vừa phải."),
  ("Working long hours ______ lead to health problems.", ["can", "will always", "must", "will definitely"], "<i>can</i> cho thấy điều có thể xảy ra trong một số trường hợp."),
  ("There is ______ evidence that green spaces improve mental health.", ["some", "complete", "absolute", "total"], "<i>some evidence</i> không khẳng định tuyệt đối."),
  ("Prices in big cities ______ to be higher than in rural areas.", ["appear", "are proven", "must", "are certain"], "Cấu trúc <i>appear to + V</i>."),
 ]),
 ("Exercise 3", "Chọn dạng đúng để hoàn thành câu.", [
  ("Air pollution may ______ to breathing problems.", ["contribute", "contributes", "contributing", "to contribute"], "Sau <i>may</i> là động từ nguyên mẫu không <i>to</i>."),
  ("Young people tend ______ more time online.", ["to spend", "spend", "spending", "spends"], "<i>tend to + V</i>."),
  ("Students who sleep well are likely ______ better results.", ["to get", "get", "getting", "got"], "<i>be likely to + V</i>."),
  ("The new law appears ______ effective.", ["to be", "be", "being", "is"], "<i>appear to + V</i>."),
  ("It ______ that the city needs more green spaces.", ["seems", "seem", "seeming", "is seem"], "Chủ ngữ <i>It</i> đi với <i>seems</i>."),
  ("Research ______ that diet affects mood.", ["suggests", "suggest", "suggesting", "is suggest"], "<i>Research</i> không đếm được nên động từ là <i>suggests</i>."),
  ("There is a ______ that prices will rise.", ["possibility", "possible", "possibly", "possibilities"], "Sau <i>a</i> cần một danh từ số ít."),
  ("It is ______ that more people will work from home.", ["likely", "likelihood", "like", "likeliness"], "Cấu trúc <i>It is likely that …</i> (tính từ)."),
  ("Online learning could ______ more popular.", ["become", "becomes", "becoming", "to become"], "Sau <i>could</i> là động từ nguyên mẫu không <i>to</i>."),
  ("Many experts ______ that the population will continue to grow.", ["believe", "believes", "believing", "are believe"], "<i>experts</i> số nhiều nên động từ là <i>believe</i>."),
  ("Older people sometimes ______ new technology difficult.", ["find", "finds", "finding", "to find"], "<i>people</i> số nhiều nên động từ là <i>find</i>."),
  ("There is a ______ for people to spend more money at weekends.", ["tendency", "tend", "tending", "tended"], "Sau <i>a</i> cần một danh từ: <i>a tendency</i>."),
  ("Fast food is ______ unhealthy if people eat it every day.", ["probably", "probable", "probability", "probabilities"], "Trước tính từ <i>unhealthy</i> cần trạng từ <i>probably</i>."),
  ("Exercise seems ______ stress.", ["to reduce", "reduce", "reducing", "reduces"], "<i>seem to + V</i>."),
  ("These results ______ that the plan was successful.", ["suggest", "suggests", "suggestion", "suggesting"], "<i>results</i> số nhiều nên động từ là <i>suggest</i>."),
  ("It is ______ that the city will build a new airport.", ["possible", "possibly", "possibility", "possibilities"], "Cấu trúc <i>It is possible that …</i> (tính từ)."),
  ("Smartphones might ______ students in class.", ["distract", "distracts", "distracting", "to distract"], "Sau <i>might</i> là động từ nguyên mẫu không <i>to</i>."),
  ("Prices tend ______ before holidays.", ["to rise", "rise", "rising", "rises"], "<i>tend to + V</i>."),
  ("The results ______ to show a link between sleep and memory.", ["appear", "appears", "appearing", "are appear"], "<i>results</i> số nhiều: <i>appear to + V</i>."),
  ("Children ______ learn better when they are interested in the topic.", ["generally", "general", "generalise", "generality"], "Trước động từ <i>learn</i> cần trạng từ <i>generally</i>."),
 ]),
]
GAPS = ("Exercise 4", "Hoàn thành mỗi đoạn văn bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["suggests", "tend", "many", "likely", "may", "all", "possible", "generally", "tendency", "extent"],
  "<b>Screen Time and Children</b><br>Research [[suggests]] that children who spend long hours in front of screens [[tend]] to sleep less. [[Many]] parents worry about this problem. Children who use screens late at night are [[likely]] to feel tired the next day, and too much screen time [[may]] also affect their eyesight. However, not [[all]] screen time is harmful. Well-designed educational programmes can help young children learn new words. It is [[possible]] for parents to reduce the risks by setting clear rules. Experts [[generally]] recommend short periods of screen time for young children. There is also a [[tendency]] for children to copy their parents' habits, so children's screen habits depend, to some [[extent]], on their parents."),
 (["number", "indicate", "some", "might", "likely", "seems", "tend", "possibility", "degree", "assume"],
  "<b>Online Learning</b><br>In recent years, a growing [[number]] of students have taken online courses. Studies [[indicate]] that online courses can be as effective as classroom lessons for some subjects. However, [[some]] students find it difficult to stay motivated at home. Students who study alone [[might]] feel isolated, and they are more [[likely]] to give up a course early. It [[seems]] that regular contact with teachers is important. Learners who are well organised [[tend]] to benefit most from online courses. There is also a [[possibility]] that internet problems will interrupt lessons. Overall, the success of online learning depends, to a large [[degree]], on the learner. It is reasonable to [[assume]] that online learning will continue to grow."),
])
FIX = [
 "Working from home makes every employee far more productive.",
 "Government control always keeps the economy stable.",
 "Children who grow up in the countryside are always healthier than city children.",
 "Robots will take every human job within ten years.",
 "Eating organic food stops people from getting sick.",
 "People who speak two languages are always smarter than people who speak only one.",
 "Students at private schools always do better than students at public schools.",
 "Social media is the only reason young people cannot concentrate.",
 "Anyone who reads books will definitely become a brilliant thinker.",
 "Solar and wind power will end all energy problems forever.",
 "A country's economy can only grow through new technology.",
 "Homework always makes children worse at school.",
 "Living in a big city makes everyone unhappy.",
 "Smartphones have completely destroyed family life.",
 "Exercising for ten minutes a day guarantees a long and healthy life.",
 "Tourism always ruins the culture of every place it reaches.",
 "Online courses are totally useless compared to face-to-face classes.",
 "Older people can never learn new technology.",
 "A tax on sugary drinks will end obesity in every country.",
 "Children who play sports never have problems with their behaviour.",
]
EXS = shuffle(EX, 20261210)
prac = render_mc(*EXS[0], stem_bad=True) + render_mc(*EXS[1]) + render_mc(*EXS[2]) + render_gap(*GAPS)
total = sum(len(e[2]) for e in EXS)
wr, wjs = writing("gg_hd_", "Hedging", "Exercise 5", "Viết lại câu", "Exercise 6", "Viết đoạn văn", bad_items(FIX),
  '<p>Mỗi câu dưới đây khái quát quá mức. Hãy viết lại câu bằng hedging.</p><div class="note"><p><b>Ví dụ:</b> <span class="bad">Fast food causes obesity.</span> → Eating fast food regularly <b>can contribute to</b> obesity.</p></div>',
  '<p>Viết một đoạn văn 120–150 từ trả lời câu hỏi dưới đây. Nêu quan điểm rõ ràng và dùng ít nhất năm cách hedging khác nhau.</p>',
  '<div class="box">In the near future, technology will completely replace traditional methods of communication. To what extent do you agree or disagree?</div>')
prac += wr
lead = (f"<b>Hedging</b> (ngôn ngữ thận trọng) là cách dùng từ ngữ để tránh những khẳng định tuyệt đối. Có năm công cụ chính: "
        f"<b class='k'>trạng từ</b> ({t('adverbs')}), <b class='k'>lượng từ</b> ({t('quantifiers')}), <b class='k'>động từ khuyết thiếu</b> ({t('modal verbs')}), "
        f"<b class='k'>động từ và cụm từ</b> ({t('verbs and phrases')}) và <b class='k'>tính từ, danh từ</b> ({t('adjectives and nouns')}). "
        "Trong IELTS Writing, hedging giúp các nhận định chính xác và thuyết phục hơn, vì rất ít nhận định đúng với mọi người, ở mọi nơi và vào mọi lúc.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("Hedging", "Ngôn ngữ thận trọng", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(FIX), "sentences + 1 paragraph; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
