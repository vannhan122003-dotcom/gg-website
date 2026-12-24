#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 1: Charts without a Trend · Biểu đồ không có xu hướng» (Vietnamese style, 10/12/2026).
Source: Mr. Nhan's "Charts without a Developing Trend" handout (Pre M 28/11/2026 = Pre textbook Unit 8): account for / make up /
represent / constitute, comparison, largest / smallest share, similarities, "in terms of", the primary-teacher and
French / American / Italian student sentence patterns. Same lesson design as task1_trend.py (inline SVG charts, no picture files)."""
import html, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from lesson_kit import _plain
from task1_trend import chart, COL  # same chart look as the Trend lesson (importing also rebuilds that preview)
OUT = os.path.join(D, "preview", "task1-no-trend.html")

def E(en, vi): VI[_plain(en)] = vi; return en
def exv(*pairs): return '<ul class="ex">' + "".join(f"<li>{E(en, vi)}{tv(en)}</li>" for en, vi in pairs) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def xo2(*rows):  # (wrong, why, right, right_vi)
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}{lab(why)}<br><span class="o">✓</span> {E(r, rv)}{tv(r)}</li>' for w, why, r, rv in rows) + "</ul>"
def para(q, a, av): return f"<li><b>Đề:</b> <i>{q}</i><br>→ {E(a, av)}{tv(a)}</li>"

# ---------------- charts ----------------
PAL = ["#1f7a5c", "#E8590C", "#2f6fb3", "#c9a227", "#8e5bb5", "#7a8a86"]
def pie(title, parts, w=680, h=330):
    cx, cy, r = 190, 182, 122
    s = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(title)}" style="width:100%;height:auto;max-width:{w}px;display:block;margin:0 auto;font-family:inherit">',
         f'<text x="{w/2}" y="22" text-anchor="middle" font-size="15" font-weight="700" fill="#14231e">{html.escape(title)}</text>']
    assert sum(v for _, v in parts) == 100, parts
    a0 = -math.pi / 2
    for i, (name, v) in enumerate(parts):
        a1 = a0 + 2 * math.pi * v / 100
        x0, y0, x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
        s.append(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if v > 50 else 0} 1 {x1:.1f},{y1:.1f} Z" fill="{PAL[i]}" stroke="#fff" stroke-width="2"/>')
        am = (a0 + a1) / 2; rr = r * .66 if v >= 8 else r + 16
        s.append(f'<text x="{cx + rr*math.cos(am):.1f}" y="{cy + rr*math.sin(am) + 5:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="{"#fff" if v >= 8 else PAL[i]}">{v}%</text>')
        ly = 84 + i * 30
        s.append(f'<rect x="370" y="{ly-12}" width="16" height="16" rx="3" fill="{PAL[i]}"/><text x="394" y="{ly+1}" font-size="13.5" fill="#14231e">{html.escape(name)} ({v}%)</text>')
        a0 = a1
    s.append("</svg>")
    return '<figure style="margin:14px 0 18px;padding:12px 8px;border:1px solid #e3e9ef;border-radius:14px;background:#fff">' + "".join(s) + "</figure>"

def dtable(title, head, rows):
    return (f'<figure style="margin:14px 0 18px;padding:12px 14px;border:1px solid #e3e9ef;border-radius:14px;background:#fff"><p style="text-align:center;font-weight:700;margin:4px 0 10px">{html.escape(title)}</p>'
            + table(head, rows) + "</figure>")

pct = lambda v: f"{v:g}%"
SPEND = [("Housing", 34), ("Food", 25), ("Transport", 15), ("Leisure", 11), ("Clothing", 8), ("Education", 7)]
CH_SPEND = pie("Household spending in Country X, 2020", SPEND)
CH_ENERGY = pie("Sources of electricity in Country Z, 2022", [("Coal", 40), ("Natural gas", 25), ("Hydropower", 20), ("Solar power", 10), ("Wind power", 5)])
CH_TEACH = chart("Percentage of male and female teachers in Country Y, 2021", ["Primary", "Secondary", "University"],
                 [("Female", [91, 58, 42]), ("Male", [9, 42, 58])], 100, 20, pct, "Teachers (%)", kind="bar")
CH_REASON = dtable("Main reasons for choosing a university (percentage of students), 2023", ["Reason", "Students (%)"],
                   [["Quality of the course", "38%"], ["Location", "22%"], ["Cost", "20%"], ["Reputation", "15%"], ["Friends' advice", "5%"]])
CH_TRAVEL = chart("Main way of travelling to work in City Y, by gender, 2023", ["Car", "Bus", "Motorbike", "Bicycle", "Walking"],
                  [("Men", [35, 20, 20, 15, 10]), ("Women", [28, 27, 20, 10, 15])], 40, 10, pct, "Workers (%)", kind="bar")

CH_INCOME = pie("National income of Country Q by sector, 2015", [("Services", 48), ("Industry", 30), ("Agriculture", 12), ("Tourism", 10)])
CH_EMPLOY = chart("Employment rate of men and women in three countries, 2021", ["Country A", "Country B", "Country C"],
                  [("Men", [78, 70, 82]), ("Women", [65, 68, 52])], 100, 20, pct, "Employment rate (%)", kind="bar")
CH_NATION = pie("International students at ABC University by nationality, 2020", [("French", 62), ("American", 30), ("Italian", 8)])
CH_UNEMP = chart("Unemployment rate in four countries, 2021", ["Canada", "Australia", "France", "Germany"],
                 [("Unemployment rate", [4.2, 4.2, 7.5, 7.3])], 10, 2, pct, "Unemployment rate (%)", kind="bar")
CH_BATTERY = pie("Materials in the Model B smartphone battery", [("Graphite", 40), ("Cobalt", 25), ("Lithium", 15), ("Copper", 12), ("Other", 8)])
def grid(*figs): return "".join(figs)  # full width, one under another (side by side was too small to read)
def look(s): return f'<p class="legend"><b>Xem biểu đồ:</b> {s}</p>'

S = []
# ---------------- A ----------------
S.append(("A", "What Is a Chart without a Trend?", "Biểu đồ không có xu hướng là gì?", f"""
<p><b>Biểu đồ không có xu hướng</b> (<i>chart without a trend</i>) thể hiện số liệu <b>tại một thời điểm</b> hoặc không có mốc thời gian: biểu đồ tròn (<i>pie chart</i>) của một năm, biểu đồ cột của một năm, hoặc bảng số liệu so sánh các nhóm. Vì số liệu không thay đổi theo thời gian, bài viết không mô tả tăng – giảm mà <b>so sánh</b>: nhóm nào lớn nhất, nhỏ nhất, chênh lệch bao nhiêu, nhóm nào gần bằng nhau.</p>
{table(["", "Biểu đồ có xu hướng", "Biểu đồ không có xu hướng"], [
 ["Trục thời gian", "Nhiều mốc (2015, 2016, …, 2020)", "Một mốc (2020) hoặc không có"],
 ["Câu hỏi chính", "Số liệu thay đổi thế nào?", "Nhóm nào lớn hơn, nhỏ hơn, bằng nhau?"],
 ["Ngôn ngữ", "rise, fall, peak, remain stable", "account for, make up, while, the largest, twice as high as"],
 ["Đoạn chi tiết", "Chia theo giai đoạn hoặc theo đối tượng", "Chia theo nhóm lớn / nhóm nhỏ hoặc theo đối tượng"]])}
{h3("Choosing the right language", "Chọn đúng ngôn ngữ")}
<p>Lỗi thường gặp nhất ở dạng bài này là dùng động từ chỉ xu hướng (<i>rise, increase, fall</i>) khi biểu đồ chỉ có một năm. Trong một năm không có gì "tăng" hay "giảm": các con số chỉ <b>lớn hơn</b> hay <b>nhỏ hơn</b> nhau. Từ nhóm này sang nhóm khác cũng không phải là "tăng".</p>
{CH_TEACH}
{xo2(("Female teachers decreased from 91% at primary level to 42% at university.", "so sánh ba cấp học, không phải thay đổi", "Female teachers made up 91% of staff at primary level, compared with only 42% at university.", "Giáo viên nữ chiếm 91% đội ngũ ở cấp tiểu học, so với chỉ 42% ở bậc đại học."),
     ("The proportion of male teachers increased from primary to university level.", "ba cấp học là ba nhóm, không phải ba thời điểm", "Male teachers were far more common at university than at primary level.", "Giáo viên nam phổ biến hơn nhiều ở bậc đại học so với cấp tiểu học."),
     ("Female teachers fell to 42% at university in 2021.", "chỉ có một năm, không có gì giảm", "Female teachers accounted for 42% of university staff in 2021.", "Giáo viên nữ chiếm 42% đội ngũ giảng viên đại học vào năm 2021."))}
{note("<b>Lưu ý:</b> nếu đề có <b>hai biểu đồ tròn của hai năm khác nhau</b> (ví dụ 2000 và 2020), số liệu có thay đổi theo thời gian, nên dùng cả ngôn ngữ so sánh của bài này và ngôn ngữ xu hướng của bài <i>Charts with a Trend</i>.")}
{h3("Tenses", "Thì của động từ")}
<p>Nếu biểu đồ có một năm đã qua, dùng <b>quá khứ đơn</b> (<i>accounted for, made up, was</i>). Nếu biểu đồ không có mốc thời gian, dùng <b>hiện tại đơn</b>. Không dùng thì hiện tại hoàn thành, vì không có quá trình thay đổi nào để mô tả.</p>
{grid(CH_SPEND, CH_BATTERY)}
{exv(("In 2020, housing accounted for 34% of household spending.", "Năm 2020, nhà ở chiếm 34% chi tiêu của hộ gia đình."),
     ("Education was the smallest category of spending in 2020.", "Giáo dục là hạng mục chi tiêu nhỏ nhất vào năm 2020."),
     ("Graphite makes up 40% of the Model B battery.", "Than chì chiếm 40% viên pin Model B."),
     ("Cobalt is the second largest material, at 25%.", "Coban là vật liệu lớn thứ hai, ở mức 25%."))}
{h3("The Introduction", "Câu mở bài")}
{grid(CH_SPEND, CH_TEACH, CH_REASON)}
{look("ba biểu đồ trên được dùng cho các ví dụ về mở bài, tổng quan và chia nhóm ở phần này.")}
<p>Câu mở bài viết lại đề bằng từ khác, giống như ở biểu đồ có xu hướng, nhưng thời gian chỉ là <b>một năm</b> (<i>in 2020</i>), không phải một giai đoạn. Cụm <i>how … divided</i> và <i>the proportion of … that …</i> rất hữu ích cho biểu đồ tròn.</p>
<ul class="ex">{para("The pie chart below shows household spending in Country X in 2020.", "The pie chart illustrates how households in Country X divided their spending among six categories in 2020.", "Biểu đồ tròn minh họa cách các hộ gia đình ở quốc gia X phân chia chi tiêu cho sáu hạng mục vào năm 2020.")}
{para("The chart below shows the percentage of male and female teachers in Country Y in 2021.", "The bar chart compares the proportions of male and female teachers at three levels of education in Country Y in 2021.", "Biểu đồ cột so sánh tỉ lệ giáo viên nam và nữ ở ba cấp học tại quốc gia Y vào năm 2021.")}
{para("The table below shows the main reasons students gave for choosing a university in 2023.", "The table gives information about why students chose their university in 2023.", "Bảng cung cấp thông tin về lý do sinh viên chọn trường đại học của mình vào năm 2023.")}</ul>
{xo2(("The pie chart shows the information of household spending.", "information about, không dùng of", "The pie chart gives information about household spending.", "Biểu đồ tròn cung cấp thông tin về chi tiêu của hộ gia đình."),
     ("The bar chart shows the number of water used in five countries.", "water không đếm được", "The bar chart shows the amount of water used in five countries.", "Biểu đồ cột thể hiện lượng nước được sử dụng ở năm quốc gia."))}
{h3("The Overview", "Đoạn tổng quan")}
<p>Biểu đồ không có xu hướng thì đoạn tổng quan nêu <b>những điểm so sánh nổi bật nhất</b>: nhóm lớn nhất và nhỏ nhất, chênh lệch rõ nhất, hoặc một nhóm chiếm đa số. Giống như ở bài trước, đoạn này <b>không có con số</b> và thường bắt đầu bằng <i>Overall,</i>.</p>
{exv(("Overall, housing and food made up the majority of household spending, while education accounted for the smallest share.", "Nhìn chung, nhà ở và thực phẩm chiếm phần lớn chi tiêu của hộ gia đình, trong khi giáo dục chiếm tỉ lệ nhỏ nhất."),
     ("Overall, women dominated teaching at the lower levels of education, whereas men were more common at university.", "Nhìn chung, nữ giới chiếm ưu thế trong nghề dạy học ở các cấp thấp, trong khi nam giới phổ biến hơn ở bậc đại học."),
     ("Overall, the quality of the course was the most important reason for choosing a university, while friends' advice was the least important.", "Nhìn chung, chất lượng khóa học là lý do quan trọng nhất khi chọn trường đại học, còn lời khuyên của bạn bè là lý do ít quan trọng nhất."))}
{xo2(("Overall, housing accounted for 34%, food 25%, transport 15%, leisure 11%, clothing 8% and education 7%.", "liệt kê toàn bộ số liệu", "Overall, the two largest categories were housing and food, which together made up more than half of all spending.", "Nhìn chung, hai hạng mục lớn nhất là nhà ở và thực phẩm, cộng lại chiếm hơn một nửa tổng chi tiêu."),
     ("Overall, people spent a lot on housing because rents are very high.", "nguyên nhân không có trong biểu đồ", "Overall, housing was by far the largest category of household spending.", "Nhìn chung, nhà ở là hạng mục chi tiêu lớn nhất, vượt xa các hạng mục khác."))}
{h3("Grouping the details", "Chia nhóm cho hai đoạn chi tiết")}
<p>Không có giai đoạn để chia, nên hai đoạn chi tiết được chia theo <b>nhóm số liệu</b>. Chọn cách chia giúp người đọc so sánh dễ nhất:</p>
{table(["Dạng biểu đồ", "Details 1", "Details 2"], [
 ["Biểu đồ tròn, một năm", "Các hạng mục lớn", "Các hạng mục nhỏ"],
 ["Biểu đồ cột hai đối tượng (nam / nữ)", "Những nhóm mà đối tượng A cao hơn", "Những nhóm mà đối tượng B cao hơn hoặc bằng nhau"],
 ["Bảng nhiều quốc gia", "Các quốc gia có số liệu cao", "Các quốc gia có số liệu thấp"]])}
{exv(("Housing was by far the largest category, accounting for 34% of total spending.", "Nhà ở là hạng mục lớn nhất, vượt xa các hạng mục khác, chiếm 34% tổng chi tiêu."),
     ("At primary level, 91% of teachers were female, compared with only 9% who were male.", "Ở cấp tiểu học, 91% giáo viên là nữ, so với chỉ 9% là nam."),
     ("The figures for location and cost were almost the same, at 22% and 20% respectively.", "Số liệu của vị trí và chi phí gần như bằng nhau, lần lượt là 22% và 20%."))}
"""))

# ---------------- B ----------------
S.append(("B", "Language for Comparison", "Ngôn ngữ so sánh", f"""
<p>Bài Task 1 không có xu hướng dùng một nhóm cấu trúc cố định để nói về <b>tỉ lệ</b>, <b>so sánh hai số liệu</b>, <b>cao nhất – thấp nhất</b>, <b>số lần – phân số</b> và <b>sự giống nhau</b>. Dùng luân phiên các cấu trúc này giúp bài viết đa dạng và tránh lặp từ.</p>
{h3("Describing proportions", "Diễn đạt tỉ lệ")}
<p>Bốn động từ dưới đây đều có nghĩa "chiếm (bao nhiêu phần trăm của tổng thể)". Cấu trúc chung: <b>đối tượng + động từ + con số + of + tổng thể</b>.</p>
{CH_INCOME}
{table(["Động từ", "Ví dụ"], [
 ["account for", E("In 2015, services accounted for 48% of Country Q's national income.", "Năm 2015, dịch vụ chiếm 48% thu nhập quốc dân của quốc gia Q.")],
 ["make up", E("Industry made up 30% of national income.", "Công nghiệp chiếm 30% thu nhập quốc dân.")],
 ["represent", E("Agriculture represented 12% of the total.", "Nông nghiệp chiếm 12% tổng thu nhập.")],
 ["constitute", E("Tourism constituted the remaining 10%.", "Du lịch chiếm 10% còn lại.")]])}
{xo2(("Services were accounted for 48% of national income.", "không dùng bị động", "Services accounted for 48% of national income.", "Dịch vụ chiếm 48% thu nhập quốc dân."),
     ("Industry accounted 30% of national income.", "thiếu for", "Industry accounted for 30% of national income.", "Công nghiệp chiếm 30% thu nhập quốc dân."),
     ("Tourism made 10% of national income.", "thiếu up", "Tourism made up 10% of national income.", "Du lịch chiếm 10% thu nhập quốc dân."))}
{note("Cũng có thể đưa con số lên đầu câu: <i>Almost half of national income came from services.</i> Khi đó động từ chia theo danh từ sau <i>of</i>: <i>48% of income <b>was</b></i> (không đếm được), nhưng <i>91% of primary teachers <b>were</b></i> (số nhiều).")}
{h3("Comparing two figures", "So sánh hai số liệu")}
<p>Để đặt hai số liệu cạnh nhau trong một câu, dùng <b>while / whereas</b> (trong khi) giữa hai mệnh đề, hoặc <b>compared with / in comparison with / as opposed to</b> + con số ở cuối câu.</p>
{CH_EMPLOY}
{exv(("In Country A, male employment was 78%, while female employment stood at 65%.", "Ở quốc gia A, tỉ lệ có việc làm của nam là 78%, trong khi của nữ ở mức 65%."),
     ("In Country C, 82% of men had a job, whereas the figure for women was only 52%.", "Ở quốc gia C, 82% nam giới có việc làm, trong khi con số của nữ giới chỉ là 52%."),
     ("Female employment in Country B reached 68%, compared with 52% in Country C.", "Tỉ lệ có việc làm của nữ ở quốc gia B đạt 68%, so với 52% ở quốc gia C."),
     ("Male employment in Country C was 82%, as opposed to 70% in Country B.", "Tỉ lệ có việc làm của nam ở quốc gia C là 82%, trái ngược với 70% ở quốc gia B."))}
<p class="pt"><b>So sánh đúng đối tượng: the figure for / that of.</b> Khi so sánh, hai vế phải cùng loại: <b>tỉ lệ</b> so với <b>tỉ lệ</b>, không phải tỉ lệ so với con người. Để khỏi lặp lại danh từ, dùng <i>the figure for</i> + nhóm, hoặc <i>that of</i> (số ít) / <i>those of</i> (số nhiều).</p>
{xo2(("In Country A, the employment rate of men was higher than women.", "so sánh tỉ lệ với phụ nữ", "In Country A, the employment rate of men was higher than that of women.", "Ở quốc gia A, tỉ lệ có việc làm của nam cao hơn tỉ lệ của nữ."),
     ("In Country C, the employment rate for men was 82%, while women were only 52%.", "phụ nữ không 'là 52%'", "In Country C, the employment rate for men was 82%, while the figure for women was only 52%.", "Ở quốc gia C, tỉ lệ có việc làm của nam là 82%, trong khi con số của nữ chỉ là 52%."))}
{h3("The largest and the smallest", "Lớn nhất và nhỏ nhất")}
<p>Số liệu cao nhất và thấp nhất là điểm quan trọng nhất của bài, nên luôn được nêu. Dùng <b>the largest / the biggest proportion, the highest figure</b> cho số lớn nhất và <b>the smallest proportion, the lowest figure</b> cho số nhỏ nhất. Thêm <b>by far</b> khi nhóm lớn nhất vượt xa các nhóm khác, và <b>came second / third</b> để xếp thứ tự.</p>
{CH_SPEND}
{exv(("Housing took the largest proportion, at 34% of total spending.", "Nhà ở chiếm tỉ lệ lớn nhất, ở mức 34% tổng chi tiêu."),
     ("Education accounted for the smallest proportion, at 7% of expenditure.", "Giáo dục chiếm tỉ lệ nhỏ nhất, ở mức 7% chi tiêu."),
     ("Housing was by far the largest category, and food came second at 25%.", "Nhà ở là hạng mục lớn nhất, vượt xa các hạng mục khác, và thực phẩm đứng thứ hai với 25%."),
     ("Clothing showed the second lowest figure, with 8% of the budget.", "Quần áo có con số thấp thứ hai, với 8% ngân sách."))}
{h3("Fractions and multiples", "Phân số và số lần")}
<p>Thay vì lặp lại phần trăm, có thể đổi sang <b>phân số</b> hoặc <b>số lần</b>. Cách này vừa tránh lặp, vừa cho thấy người viết hiểu số liệu. Khi con số không tròn, thêm <i>just over</i> (hơn một chút), <i>just under / nearly / almost</i> (gần, chưa tới) hoặc <i>around / roughly</i> (khoảng).</p>
{table(["Số liệu", "Cách viết khác"], [
 ["10%", "one in ten"], ["20%", "a fifth"], ["25%", "a quarter"], ["33%", "a third"], ["50%", "half"], ["52%", "just over half"],
 ["65%", "nearly two thirds"], ["75%", "three quarters"], ["trên 50%", "the majority (đa số)"], ["dưới 10%", "a small minority (thiểu số nhỏ)"]])}
<p>Để so sánh số lần, dùng <b>twice / three times as + tính từ + as</b> hoặc <b>half / a third of</b> + danh từ.</p>
{CH_NATION}
{exv(("French students made up nearly two thirds of all international students.", "Sinh viên Pháp chiếm gần hai phần ba tổng số sinh viên quốc tế."),
     ("At 62%, the proportion of French students was about twice as high as that of American students.", "Ở mức 62%, tỉ lệ sinh viên Pháp cao gấp khoảng hai lần tỉ lệ sinh viên Mỹ."),
     ("The proportion of American students was about half that of French students, at 30% compared with 62%.", "Tỉ lệ sinh viên Mỹ chỉ bằng khoảng một nửa tỉ lệ sinh viên Pháp, 30% so với 62%."),
     ("Italian students were a small minority, at only 8%.", "Sinh viên Ý là một thiểu số nhỏ, chỉ 8%."))}
{xo2(("The figure for French students was two times as high as that for American students.", "hai lần = twice", "The figure for French students was about twice as high as that for American students.", "Con số của sinh viên Pháp cao gấp khoảng hai lần con số của sinh viên Mỹ."),
     ("French students were eight times more many than Italian students.", "more many là sai", "There were nearly eight times as many French students as Italian students.", "Số sinh viên Pháp nhiều gấp gần tám lần số sinh viên Ý."))}
{h3("Similarities", "Sự giống nhau")}
<p>Khi hai số liệu bằng hoặc gần bằng nhau, đây cũng là một điểm đáng nêu. Dùng <b>roughly equal, almost the same, similar to</b>, <b>as + tính từ + as</b>, hoặc <b>Both A and B</b>.</p>
{CH_UNEMP}
{exv(("The unemployment rate in Canada was as low as that in Australia, at 4.2%.", "Tỉ lệ thất nghiệp ở Canada thấp ngang với ở Úc, 4,2%."),
     ("Both Canada and Australia had the same unemployment rate in 2021.", "Cả Canada và Úc đều có cùng tỉ lệ thất nghiệp vào năm 2021."),
     ("The rates in France and Germany were roughly equal, at 7.5% and 7.3%.", "Tỉ lệ ở Pháp và Đức gần như bằng nhau, ở mức 7,5% và 7,3%."),
     ("Unemployment in Germany, at 7.3%, was similar to that in France.", "Tỉ lệ thất nghiệp ở Đức, 7,3%, tương đương với ở Pháp."))}
{h3("Respectively and in terms of", "Respectively và in terms of")}
<p><b>respectively</b> (lần lượt) đặt ở cuối câu, giúp nêu hai hoặc ba số liệu cùng lúc: con số thứ nhất thuộc về đối tượng thứ nhất, con số thứ hai thuộc về đối tượng thứ hai. <b>In terms of / With regard to / As for</b> + danh từ dùng ở đầu câu để chuyển sang một nhóm số liệu mới.</p>
{look("biểu đồ chi tiêu của hộ gia đình ở mục c.")}
{exv(("Transport and leisure accounted for 15% and 11% of spending respectively.", "Giao thông và giải trí lần lượt chiếm 15% và 11% chi tiêu."),
     ("In terms of basic needs, housing and food made up 34% and 25% respectively.", "Về các nhu cầu cơ bản, nhà ở và thực phẩm lần lượt chiếm 34% và 25%."),
     ("As for education, it represented only 7% of the budget.", "Về giáo dục, hạng mục này chỉ chiếm 7% ngân sách."))}
{xo2(("Clothing and education made up 8% and 7% respectively of spending.", "respectively đặt cuối câu", "Clothing and education made up 8% and 7% of spending respectively.", "Quần áo và giáo dục lần lượt chiếm 8% và 7% chi tiêu."))}
"""))

# ---------------- C ----------------
BASIC = [("Housing was 34%. Food was 25%.", "Housing was the largest category at 34%, while food came second at 25%.", "Nhà ở là hạng mục lớn nhất với 34%, trong khi thực phẩm đứng thứ hai với 25%."),
         ("Clothing was 8%. Education was 7%.", "The figures for clothing and education were almost the same, at 8% and 7% respectively.", "Số liệu của quần áo và giáo dục gần như bằng nhau, lần lượt là 8% và 7%."),
         ("Transport was 15%. Housing was 34%.", "Transport accounted for 15% of spending, less than half the figure for housing.", "Giao thông chiếm 15% chi tiêu, chưa bằng một nửa con số của nhà ở.")]
MODEL = [("Introduction", "The pie chart illustrates how households in Country X divided their spending among six categories in 2020.",
          "Biểu đồ tròn minh họa cách các hộ gia đình ở quốc gia X phân chia chi tiêu cho sáu hạng mục vào năm 2020."),
         ("Overview", "Overall, housing and food made up the majority of household spending, while clothing and education accounted for the smallest shares of the budget.",
          "Nhìn chung, nhà ở và thực phẩm chiếm phần lớn chi tiêu của hộ gia đình, trong khi quần áo và giáo dục chiếm tỉ lệ nhỏ nhất trong ngân sách."),
         ("Details 1", "Housing was by far the largest category, accounting for just over a third of total spending, at 34%. Food came second at 25%, so these two basic needs together represented almost 60% of the budget. Transport constituted a further 15%, which was less than half the figure for housing but still higher than any of the remaining categories.",
          "Nhà ở là hạng mục lớn nhất, vượt xa các hạng mục khác, chiếm hơn một phần ba tổng chi tiêu một chút, ở mức 34%. Thực phẩm đứng thứ hai với 25%, nên hai nhu cầu cơ bản này cộng lại chiếm gần 60% ngân sách. Giao thông chiếm thêm 15%, chưa bằng một nửa con số của nhà ở nhưng vẫn cao hơn bất kỳ hạng mục nào còn lại."),
         ("Details 2", "By contrast, the remaining three categories each made up a much smaller share. Households spent 11% of their budget on leisure activities, slightly more than the 8% that they spent on clothing. Education represented the smallest proportion, at only 7%, which was almost the same as the figure for clothing and roughly a fifth of that for housing.",
          "Ngược lại, ba hạng mục còn lại mỗi hạng mục chỉ chiếm một tỉ lệ nhỏ hơn nhiều. Các hộ gia đình dành 11% ngân sách cho các hoạt động giải trí, nhiều hơn một chút so với 8% chi cho quần áo. Giáo dục chiếm tỉ lệ nhỏ nhất, chỉ 7%, gần bằng con số của quần áo và bằng khoảng một phần năm con số của nhà ở.")]
for _, en, vn in MODEL: VI[en] = vn
NW = sum(len(en.split()) for _, en, _ in MODEL)
S.append(("C", "Writing the Report", "Viết bài hoàn chỉnh", f"""
{h3("From basic to improved sentences", "Từ câu đơn giản đến câu hoàn chỉnh")}
<div class="box" style="font-weight:400"><i>The pie chart below shows household spending in Country X in 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></div>
{CH_SPEND}
<p>Câu kiểu <i>"A was 34%. B was 25%."</i> đúng ngữ pháp nhưng chỉ đọc lại số liệu. Câu tốt <b>so sánh</b> các số liệu với nhau: nhóm nào lớn hơn, đứng thứ mấy, gấp bao nhiêu lần, có gần bằng nhau không.</p>
<ul class="ex xo">{"".join(f'<li><span class="x">✗</span> {b}<br><span class="o">✓</span> {E(i, v)}{tv(i)}</li>' for b, i, v in BASIC)}</ul>
{h3("A model answer", "Bài mẫu")}
{"".join(f'<p><span class="cl {"ind" if k == "Overview" else "dep" if k.startswith("Details") else ""}"><b>{k}</b></span> {en}{tv(en)}</p>' for k, en, _ in MODEL)}
<p class="legend">{NW} words · tổng quan không có số liệu; đoạn chi tiết thứ nhất mô tả ba hạng mục lớn, đoạn thứ hai mô tả ba hạng mục nhỏ, và mỗi câu đều so sánh chứ không chỉ liệt kê.</p>
"""))

# ---------------- PRACTICE ----------------
E1 = [  # data, sentence, correct, wrong x3, why
 ("Women: 52%, men: 48% of the students.", "Women made up ______ of the students.", "just over half", "just under half", "a third", "the vast majority", "52% hơn 50% một chút."),
 ("Housing: 34%, food: 25%, transport: 15%.", "Housing accounted for the ______ proportion of spending.", "largest", "smallest", "lower", "most", "34% là số lớn nhất."),
 ("Coal: 40%, wind power: 5%.", "Wind power was the ______ source of electricity.", "smallest", "largest", "less", "most small", "5% là số nhỏ nhất."),
 ("Country A: 62%, Country B: 31%.", "The figure for Country A was ______ that for Country B.", "twice as high as", "three times as high as", "half", "the same as", "62 = 2 × 31."),
 ("Country A: 30%, Country B: 60%.", "The figure for Country A was ______ that for Country B.", "half", "twice", "a quarter of", "as high as", "30 bằng một nửa 60."),
 ("Location: 22%, cost: 20%.", "The figures for location and cost were ______.", "almost the same", "very different", "exactly the same", "the highest", "22% và 20% gần bằng nhau."),
 ("Students who walk to school: 25%.", "______ of students walked to school.", "A quarter", "A third", "Half", "Three quarters", "25% = một phần tư."),
 ("Adults with a smartphone: 76%.", "______ of adults owned a smartphone.", "Around three quarters", "Around a quarter", "Just over half", "A small minority", "76% ≈ 75% = ba phần tư."),
 ("Visitors from Asia: 9%.", "Visitors from Asia made up ______ of the total.", "a small minority", "the majority", "half", "the largest share", "9% là một phần rất nhỏ."),
 ("Food: 45%, the highest of all categories.", "Food took the largest proportion, ______ 45% of total spending.", "at", "on", "by", "to", "Nêu con số đi kèm: at + con số."),
 ("Female primary teachers: 91%, male: 9%.", "The figure for female teachers was about ______ that for males.", "ten times as high as", "twice as high as", "half", "as low as", "91 ≈ 10 × 9."),
 ("Workers who cycle: 33%.", "About ______ of workers cycled to work.", "a third", "a quarter", "a fifth", "half", "33% ≈ một phần ba."),
 ("Students who chose a university because of friends' advice: 5%, the lowest figure.", "Friends' advice was the ______ important reason.", "least", "less", "most", "lowest", "least important = ít quan trọng nhất (so sánh nhất)."),
 ("Housing: 34%, the next category: 25%.", "Housing was ______ the largest category.", "by far", "by", "far from", "so far", "by far + so sánh nhất = vượt xa."),
 ("Country A: 4.2%, Country B: 4.2%.", "The unemployment rate in Country A was ______ that in Country B.", "the same as", "higher than", "twice as high as", "lower than", "Hai số liệu bằng nhau."),
 ("Rice: 38%, wheat: 37%.", "The proportions of rice and wheat were ______.", "roughly equal", "very different", "the lowest", "a small minority", "38% và 37% gần bằng nhau."),
 ("Homes with a car: 64%.", "______ two thirds of homes had a car.", "Nearly", "Just over", "Exactly", "More than", "64% hơi ít hơn 66,7% (hai phần ba)."),
 ("Bus: 27%, car: 28%, motorbike: 20%.", "The bus ______ second, just behind the car.", "came", "went", "made", "took", "come second = đứng thứ hai."),
 ("Online sales: 52% of revenue, shop sales: 48%.", "Online sales held the ______ share of revenue.", "biggest", "smallest", "most", "least", "52% lớn hơn 48%."),
 ("Workers in services: 70%, in industry: 20%, in agriculture: 10%.", "Agriculture accounted for only ______ of jobs.", "one in ten", "one in five", "a third", "half", "10% = một trên mười."),
]
E2 = [
 ("Housing accounted ______ 34% of household spending.", "for", "of", "to", "in", "account for + con số."),
 ("Females made ______ 60% of the students.", "up", "for", "of", "out", "make up + con số."),
 ("Women made up 60% ______ the workforce.", "of", "in", "for", "from", "con số + of + tổng thể."),
 ("Male employment was 78%, compared ______ 65% for females.", "with", "than", "of", "for", "compared with/to + con số."),
 ("Car ownership reached 80%, in comparison ______ 50% for motorbikes.", "with", "of", "than", "from", "in comparison with/to."),
 ("The percentage of French students was higher than ______ of American students.", "that", "this", "those", "it", "that of = the percentage of (số ít)."),
 ("The prices in Japan were higher than ______ in Vietnam.", "those", "that", "them", "this", "those = the prices (số nhiều)."),
 ("Females accounted for 91%, while the figure ______ males was only 9%.", "for", "of", "to", "by", "the figure for + nhóm."),
 ("Solar and wind power produced 10% and 5% of the electricity ______.", "respectively", "relatively", "repeatedly", "responsibly", "respectively = lần lượt."),
 ("The proportion was twice as high ______ that of Italy.", "as", "than", "to", "like", "twice as … as."),
 ("The French figure was eight times higher ______ the Italian figure.", "than", "as", "to", "from", "so sánh hơn: higher than."),
 ("______ terms of spending, housing was the largest category.", "In", "On", "At", "By", "in terms of."),
 ("With regard ______ energy, coal was the main source.", "to", "for", "of", "with", "with regard to."),
 ("Food took the largest proportion, ______ 45% of total spending.", "at", "in", "on", "with", "at + con số."),
 ("Clothing showed the lowest figure, ______ only 3% of the budget.", "with", "by", "for", "of", "with + con số."),
 ("Car sales were the highest ______ all vehicle types.", "among", "between", "from", "over", "among + nhiều nhóm."),
 ("There was no difference in smartphone ownership ______ the US and Canada.", "between", "among", "from", "with", "between A and B (hai đối tượng)."),
 ("The majority ______ students chose a course because of its quality.", "of", "in", "from", "for", "the majority of + danh từ."),
 ("A quarter ______ the budget was spent on food.", "of", "in", "from", "at", "phân số + of."),
 ("The share of transport was similar ______ that of food.", "to", "with", "as", "than", "similar to."),
]
E3 = [
 ("Housing accounted for 34% of spending.", "Housing was accounted for 34% of spending.", "Housing accounted 34% of spending.", "Housing accounting for 34% of spending.", "account for không dùng bị động và cần for."),
 ("Females made up 60% of the students.", "Females made 60% of the students.", "Females were made up 60% of the students.", "Females made up of 60% the students.", "make up + con số + of + tổng thể."),
 ("Coal was the largest source of electricity in 2022.", "Coal rose to the largest source of electricity in 2022.", "Coal was the most large source of electricity in 2022.", "Coal was the larger source of electricity in 2022.", "Một năm: không dùng rise; so sánh nhất của large là the largest."),
 ("The percentage of French students was higher than that of American students.", "The percentage of French students was higher than American students.", "The percentage of French students was more high than that of American students.", "The percentage of French students was higher that of American students.", "So sánh tỉ lệ với tỉ lệ: than that of."),
 ("The figure for Country A was twice as high as that for Country B.", "The figure for Country A was two times as high as that for Country B.", "The figure for Country A was twice higher as that for Country B.", "The figure for Country A was twice as high than that for Country B.", "twice as + tính từ + as."),
 ("Over 90% of primary teachers were female.", "Over 90% of primary teachers was female.", "Over 90% primary teachers were female.", "Over 90% of primary teachers female.", "90% of teachers → động từ số nhiều were."),
 ("34% of household spending was on housing.", "34% of household spending were on housing.", "34% household spending was on housing.", "34% of household spending on housing.", "spending không đếm được → was."),
 ("Solar and wind power produced 10% and 5% of the electricity respectively.", "Solar and wind power produced respectively of the electricity 10% and 5%.", "Solar and wind power produced 10% and 5% of the electricity respectly.", "Solar and wind power respectively produced of the electricity 10% and 5%.", "respectively đặt cuối câu."),
 ("Male employment was 78%, while female employment stood at 65%.", "Male employment was 78%, while female employment stood on 65%.", "Male employment was 78%, while female employment standing at 65%.", "Male employment was 78% while, female employment stood at 65%.", "stand at + con số; dấu phẩy trước while."),
 ("Education accounted for the smallest proportion of spending.", "Education accounted for the most small proportion of spending.", "Education accounted for the smaller proportion of spending.", "Education accounted for smallest proportion of spending.", "the smallest (cần the)."),
 ("The shares of transport and food were roughly equal.", "The shares of transport and food were roughly equally.", "The shares of transport and food was roughly equal.", "The share of transport and food were roughly equal to.", "were + tính từ equal; chủ ngữ số nhiều."),
 ("Housing was by far the largest category.", "Housing was by far the larger category.", "Housing was far by the largest category.", "Housing was by far largest category.", "by far + the + so sánh nhất."),
 ("The unemployment rate in Canada was as low as that in Australia.", "The unemployment rate in Canada was as low than that in Australia.", "The unemployment rate in Canada was as lower as that in Australia.", "The unemployment rate in Canada was so low as Australia.", "as + tính từ nguyên mẫu + as."),
 ("There were three times as many French students as Italian students.", "There were three times more many French students than Italian students.", "There were three times as much French students as Italian students.", "There was three times as many French students as Italian students.", "students đếm được → as many … as; there were."),
 ("The pie chart illustrates how households divided their spending in 2020.", "The pie chart illustrates how did households divide their spending in 2020.", "The pie chart illustrates how households divided their spending from 2020.", "The pie chart is illustrated how households divided their spending in 2020.", "Câu hỏi gián tiếp: how + chủ ngữ + động từ; in + năm."),
 ("The bar chart compares the proportions of male and female teachers in 2021.", "The bar chart compares the proportions of male and female teachers from 2021.", "The bar chart compare the proportions of male and female teachers in 2021.", "The bar chart compares the proportion of males and females teachers in 2021.", "Chủ ngữ số ít → compares; female không thêm s."),
 ("February saw the lowest number of visitors.", "February was seen the lowest number of visitors.", "February saw the most low number of visitors.", "February saw the lower number of visitors.", "thời gian + saw + so sánh nhất."),
 ("Both France and Germany had the same birth rate.", "Both France and Germany had same birth rate.", "Both France and Germany has the same birth rate.", "Both France or Germany had the same birth rate.", "Both A and B + the same + danh từ."),
 ("In 2021, female teachers made up 42% of university staff.", "In 2021, female teachers have made up 42% of university staff.", "In 2021, female teachers make up 42% of university staff.", "In 2021, female teachers were made up 42% of university staff.", "Năm đã qua → quá khứ đơn."),
 ("Medicine had more students than Law.", "The number of students increased from Law to Medicine.", "Medicine had more students as Law.", "Medicine had much students than Law.", "Hai ngành là hai nhóm, không phải thay đổi: so sánh more … than."),
]
E4 = [  # data, good overview, too detailed, cause/opinion, wrong feature
 ("Household spending, 2020: housing 34%, food 25%, transport 15%, leisure 11%, clothing 8%, education 7%.",
  "Overall, housing and food made up most of household spending, while education accounted for the smallest share.",
  "Overall, housing was 34%, food was 25%, transport was 15% and education was 7%.",
  "Overall, families spent a lot on housing because houses are expensive.",
  "Overall, education was the largest category of household spending."),
 ("Electricity sources, 2022: coal 40%, natural gas 25%, hydropower 20%, solar 10%, wind 5%.",
  "Overall, fossil fuels produced most of the electricity, and wind power was the smallest source.",
  "Overall, coal produced 40% and gas produced 25%, while wind produced 5%.",
  "Overall, the country should use more solar and wind power to protect the environment.",
  "Overall, electricity production from coal rose sharply in 2022."),
 ("Teachers, 2021: primary 91% female / 9% male; secondary 58% / 42%; university 42% / 58%.",
  "Overall, women made up most of the teachers at the lower levels, whereas men were more common at university.",
  "Overall, 91% of primary teachers, 58% of secondary teachers and 42% of university teachers were female.",
  "Overall, women prefer to teach young children because they are more patient.",
  "Overall, there were more female teachers than male teachers at all three levels."),
 ("Reasons for choosing a university, 2023: course quality 38%, location 22%, cost 20%, reputation 15%, friends' advice 5%.",
  "Overall, the quality of the course was the main reason for choosing a university, while friends' advice was the least important.",
  "Overall, 38% chose the course, 22% chose the location and only 5% listened to their friends.",
  "Overall, students should think carefully before they choose a university.",
  "Overall, cost was the most important reason for most students."),
 ("Travel to work, 2023 (men / women): car 35% / 28%, bus 20% / 27%, motorbike 20% / 20%, bicycle 15% / 10%, walking 10% / 15%.",
  "Overall, the car was the most popular way to travel to work for both genders, although women were more likely than men to take the bus or walk.",
  "Overall, 35% of men and 28% of women drove, and 20% of both groups rode a motorbike.",
  "Overall, women take the bus more often because they do not like driving.",
  "Overall, more men than women used every type of transport."),
 ("Students at a university, by faculty: Business 3,000, Engineering 2,500, Medicine 1,200, Law 800, Arts 500.",
  "Overall, Business and Engineering had by far the most students, while the Arts faculty was the smallest.",
  "Overall, Business had 3,000 students, Engineering 2,500 and Arts only 500.",
  "Overall, young people choose Business because it leads to well-paid jobs.",
  "Overall, the number of students increased from Arts to Business."),
 ("Water use in a city, 2022: industry 55%, homes 30%, farming 10%, other 5%.",
  "Overall, industry used more water than all the other sectors combined.",
  "Overall, industry used 55%, homes 30%, farming 10% and other uses 5%.",
  "Overall, factories waste a lot of water, so the government must control them.",
  "Overall, homes were the largest users of water in the city."),
 ("Weekly hours of TV by age group, 2023: 16–30: 6 hours, 31–50: 9 hours, over 50: 18 hours.",
  "Overall, older people watched much more television than younger people.",
  "Overall, people aged 16–30 watched 6 hours, those aged 31–50 watched 9 hours and the over-50s watched 18 hours.",
  "Overall, young people watch less TV because they spend more time on social media.",
  "Overall, all three age groups watched roughly the same amount of television."),
 ("Waste in a city, 2021: food 40%, paper 25%, plastic 20%, glass 10%, metal 5%.",
  "Overall, food waste was the largest category, while metal made up the smallest proportion.",
  "Overall, food was 40%, paper was 25%, plastic was 20%, glass was 10% and metal was 5%.",
  "Overall, people should recycle more plastic to protect the oceans.",
  "Overall, plastic was the main type of waste in the city."),
 ("Smartphone ownership by age, 2022: 18–29: 96%, 30–49: 92%, 50–64: 79%, 65+: 61%.",
  "Overall, smartphone ownership was high in all age groups, but it was lower among older people.",
  "Overall, ownership was 96%, 92%, 79% and 61% in the four age groups.",
  "Overall, older people find smartphones too difficult to use.",
  "Overall, smartphone ownership rose sharply with age."),
 ("Visitors to a museum by country, 2023: home country 60%, Asia 15%, Europe 12%, America 9%, other 4%.",
  "Overall, the majority of visitors came from the museum's home country, while visitors from other regions made up much smaller shares.",
  "Overall, 60% came from the home country, 15% from Asia and 12% from Europe.",
  "Overall, the museum should advertise more abroad to attract foreign visitors.",
  "Overall, most visitors came from Asia and Europe."),
 ("Employment by sector, Country P, 2020: services 70%, industry 20%, agriculture 10%.",
  "Overall, the service sector was by far the largest employer, and agriculture provided the fewest jobs.",
  "Overall, services employed 70% of workers, industry 20% and agriculture 10%.",
  "Overall, young people leave farms because city jobs pay better.",
  "Overall, the three sectors employed roughly equal numbers of workers."),
 ("Average monthly rent in four cities, 2022: City A $1,800, City B $1,750, City C $900, City D $600.",
  "Overall, rents in Cities A and B were similar and much higher than those in the other two cities.",
  "Overall, rent was $1,800 in City A, $1,750 in City B, $900 in City C and $600 in City D.",
  "Overall, City D is the best place to live because it is the cheapest.",
  "Overall, rent in City D was the highest of the four cities."),
 ("Reasons for using the internet, 2023: social media 35%, study 25%, shopping 20%, news 15%, other 5%.",
  "Overall, social media was the most common reason for using the internet, while news and other purposes were the least common.",
  "Overall, 35% used social media, 25% studied and 20% went shopping online.",
  "Overall, people spend too much time on social media and should study more.",
  "Overall, the internet was mainly used for reading the news."),
 ("Sources of a university's income, 2022: tuition fees 55%, government 30%, research 10%, donations 5%.",
  "Overall, more than half of the university's income came from tuition fees, while donations were the smallest source.",
  "Overall, tuition fees were 55%, the government gave 30%, research 10% and donations 5%.",
  "Overall, tuition fees are too high and the government should pay more.",
  "Overall, the government was the main source of the university's income."),
]
EX = [
 ("Exercise 1", "Xem biểu đồ và chọn cách diễn đạt đúng.", [(s, [c, w1, w2, w3], why) for d, s, c, w1, w2, w3, why in E1]),
 ("Exercise 2", "Chọn từ đúng.", [(s, [c, w1, w2, w3], why) for s, c, w1, w2, w3, why in E2]),
 ("Exercise 3", "Chọn câu đúng.", [("", [c, w1, w2, w3], why) for c, w1, w2, w3, why in E3]),
 ("Exercise 4", "Xem biểu đồ và chọn câu tổng quan (overview) tốt nhất.",
  [("", [g, det, cau, wr], "Câu đúng nêu điểm so sánh nổi bật nhất, không có con số. Các câu còn lại liệt kê số liệu, nêu ý kiến hoặc nguyên nhân không có trong biểu đồ, hoặc mô tả sai biểu đồ (ví dụ dùng ngôn ngữ xu hướng cho biểu đồ một năm).") for d, g, det, cau, wr in E4]),
]
GAPS = ("Exercise 5", "Hoàn thành hai bài mô tả biểu đồ bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["accounted", "illustrates", "largest", "made", "only", "overall", "respectively", "smallest", "twice", "whereas"],
  CH_ENERGY + "The pie chart [[illustrates]] the proportions of electricity produced from five different sources in Country Z in 2022. [[Overall]], fossil fuels generated most of the country's electricity, [[whereas]] renewable sources played a smaller role. "
  "Coal was the [[largest]] source, as it [[accounted]] for 40% of the total. Natural gas came second at 25%, so these two fuels together [[made]] up nearly two thirds of all electricity. "
  "Hydropower provided 20%, which was [[twice]] the figure for solar power. Solar and wind power produced 10% and 5% of the electricity [[respectively]], and wind power was the [[smallest]] source, at [[only]] 5%."),
 (["almost", "by", "compared", "figure", "gives", "least", "most", "quarter", "than", "that"],
  CH_REASON + "The table [[gives]] information about why students chose their university in 2023. Overall, the quality of the course was the [[most]] important reason, while friends' advice was the [[least]] important. "
  "Course quality was [[by]] far the most common reason, chosen by 38% of students, [[compared]] with 22% for location. The figures for location and cost were [[almost]] the same, at 22% and 20%. "
  "Reputation was mentioned by 15% of students, which was higher [[than]] the [[figure]] for friends' advice. At only 5%, the proportion for friends' advice was about a [[quarter]] of [[that]] for cost."),
])
Q6 = ["Housing: 34% of household spending (2020)",
      "Women: 60% of a university's students; men: 40%",
      "Coal: 40% of electricity; wind power: 5% (2022)",
      "Female primary teachers: 91%; male primary teachers: 9%",
      "Location: 22%; cost: 20% (reasons for choosing a university)",
      "Country A: 62% of adults exercise weekly; Country B: 31%",
      "Students who walk to school: 25%",
      "Food: the largest category of spending at 45%",
      "Education: the smallest category of spending at 7%",
      "Solar power: 10%; wind power: 5% of electricity",
      "Visitors from Asia: 9% of all museum visitors",
      "Rent: City A $1,800; City B $1,750",
      "Business: 3,000 students; Arts: 500 students",
      "Smartphone owners aged 65+: 61%; aged 18–29: 96%",
      "Water used by industry: 55%; by homes: 30%",
      "Unemployment: Country A 4.2%; Country B 4.2%",
      "Services: 70% of jobs; agriculture: 10%",
      "TV per week: over-50s 18 hours; 16–30s 6 hours",
      "Online sales: 52% of revenue; shop sales: 48%",
      "Tuition fees: 55% of a university's income"]

from minichart import mini, data_text

if __name__ == "__main__":
    # the figures of Exercises 1, 4 and 6 as charts
    def one(kind, title, unit, xs, vs): return (kind, title, unit, [str(x) for x in xs], [("", vs)])
    def pc(title, names, vs): return one("pie", title, "%", names, vs)
    def two(kind, title, unit, xs, a, va, b, vb): return (kind, title, unit, xs, [(a, va), (b, vb)])
    AB = ["Country A", "Country B"]; WM = ["Women", "Men"]
    REASONS = ["Quality", "Location", "Cost", "Reputation", "Friends"]; RV = [38, 22, 20, 15, 5]
    TRAVEL = ["Car", "Bus", "Motorbike", "Bicycle", "Walking"]
    C1 = [
     pc("Students by gender", WM, [52, 48]),
     pc("Household spending", ["Housing", "Food", "Transport", "Other"], [34, 25, 15, 26]),
     one("bar", "Sources of electricity", "%", ["Coal", "Gas", "Hydro", "Solar", "Wind"], [40, 25, 20, 10, 5]),
     one("hbar", "Figure by country", "%", AB, [62, 31]),
     one("bar", "Figure by country", "%", AB, [30, 60]),
     one("hbar", "Reasons for a choice", "%", ["Location", "Cost"], [22, 20]),
     one("donut", "Students who walk to school", "percentage", ["Walk"], [25]),
     one("donut", "Adults who own a smartphone", "percentage", ["Adults"], [76]),
     pc("Visitors to a museum", ["Home country", "Europe", "America", "Asia"], [67, 14, 10, 9]),
     pc("Total spending", ["Food", "Housing", "Transport", "Other"], [45, 25, 20, 10]),
     pc("Primary school teachers", ["Female", "Male"], [91, 9]),
     one("donut", "Workers who cycle to work", "percentage", ["Workers"], [33]),
     one("hbar", "Reasons for choosing a university", "%", REASONS, RV),
     one("hbar", "Household spending", "%", ["Housing", "Food", "Transport", "Leisure"], [34, 25, 15, 11]),
     one("table", "Unemployment rate", "%", AB, [4.2, 4.2]),
     one("bar", "Share of crops", "%", ["Rice", "Wheat", "Maize"], [38, 37, 25]),
     one("donut", "Homes with a car", "percentage", ["Homes"], [64]),
     one("bar", "Way of travelling", "%", ["Car", "Bus", "Motorbike"], [28, 27, 20]),
     pc("Revenue", ["Online sales", "Shop sales"], [52, 48]),
     pc("Jobs by sector", ["Services", "Industry", "Agriculture"], [70, 20, 10]),
    ]
    C4 = [
     pc("Household spending, 2020", ["Housing", "Food", "Transport", "Leisure", "Clothing", "Education"], [34, 25, 15, 11, 8, 7]),
     pc("Electricity sources, 2022", ["Coal", "Natural gas", "Hydropower", "Solar", "Wind"], [40, 25, 20, 10, 5]),
     two("bar", "Teachers, 2021", "%", ["Primary", "Secondary", "University"], "Female", [91, 58, 42], "Male", [9, 42, 58]),
     one("hbar", "Reasons for choosing a university, 2023", "%", REASONS, RV),
     two("bar", "Travel to work, 2023", "%", TRAVEL, "Men", [35, 20, 20, 15, 10], "Women", [28, 27, 20, 10, 15]),
     one("hbar", "Students by faculty", "students", ["Business", "Engineering", "Medicine", "Law", "Arts"], [3000, 2500, 1200, 800, 500]),
     pc("Water use in a city, 2022", ["Industry", "Homes", "Farming", "Other"], [55, 30, 10, 5]),
     one("bar", "Weekly hours of TV, 2023", "hours", ["16–30", "31–50", "Over 50"], [6, 9, 18]),
     pc("Waste in a city, 2021", ["Food", "Paper", "Plastic", "Glass", "Metal"], [40, 25, 20, 10, 5]),
     one("bar", "Smartphone ownership by age, 2022", "%", ["18–29", "30–49", "50–64", "65+"], [96, 92, 79, 61]),
     pc("Museum visitors, 2023", ["Home country", "Asia", "Europe", "America", "Other"], [60, 15, 12, 9, 4]),
     pc("Employment in Country P, 2020", ["Services", "Industry", "Agriculture"], [70, 20, 10]),
     one("table", "Average monthly rent, 2022", "US dollars", ["City A", "City B", "City C", "City D"], [1800, 1750, 900, 600]),
     one("hbar", "Reasons for using the internet, 2023", "%", ["Social media", "Study", "Shopping", "News", "Other"], [35, 25, 20, 15, 5]),
     pc("University income, 2022", ["Tuition fees", "Government", "Research", "Donations"], [55, 30, 10, 5]),
    ]
    C6 = [
     pc("Household spending, 2020", ["Housing", "Other"], [34, 66]),
     pc("Students at a university", WM, [60, 40]),
     one("bar", "Sources of electricity, 2022", "%", ["Coal", "Wind"], [40, 5]),
     two("bar", "Primary school teachers", "%", ["Teachers"], "Female", [91], "Male", [9]),
     one("hbar", "Reasons for choosing a university", "%", ["Location", "Cost"], [22, 20]),
     one("bar", "Adults who exercise weekly", "%", AB, [62, 31]),
     one("donut", "Students who walk to school", "percentage", ["Walk"], [25]),
     pc("Spending by category", ["Food", "Housing", "Transport", "Other"], [45, 25, 20, 10]),
     one("hbar", "Spending by category", "%", ["Housing", "Food", "Education"], [34, 25, 7]),
     one("table", "Electricity", "%", ["Solar", "Wind"], [10, 5]),
     one("donut", "Museum visitors from Asia", "percentage", ["Asia"], [9]),
     one("table", "Rent", "US dollars", ["City A", "City B"], [1800, 1750]),
     one("bar", "Students by faculty", "students", ["Business", "Arts"], [3000, 500]),
     one("hbar", "Smartphone owners by age", "%", ["18–29", "65+"], [96, 61]),
     pc("Water use", ["Industry", "Homes", "Other"], [55, 30, 15]),
     one("table", "Unemployment rate", "%", AB, [4.2, 4.2]),
     pc("Jobs by sector", ["Services", "Industry", "Agriculture"], [70, 20, 10]),
     one("bar", "TV per week", "hours", ["16–30", "Over 50"], [6, 18]),
     pc("Revenue", ["Online sales", "Shop sales"], [52, 48]),
     pc("University income", ["Tuition fees", "Other sources"], [55, 45]),
    ]
    def with_charts(block, specs):
        parts = block.split('<div class="q" ')
        assert len(parts) - 1 == len(specs), (len(parts), len(specs))
        out = parts[0]
        for part, sp in zip(parts[1:], specs):
            out += '<div class="q hc" ' + part.replace('<p class="s">', mini(sp) + f'<p class="s"><span hidden>{html.escape(data_text(sp))} </span>', 1)
        return out
    EXS = shuffle(EX, 20261215)
    blocks = [render_mc(*e) for e in EXS]
    blocks[0] = with_charts(blocks[0], C1); blocks[3] = with_charts(blocks[3], C4)
    prac = "".join(blocks) + render_gap(*GAPS)
    total = sum(len(e[2]) for e in EXS)
    assert len(C6) == len(Q6)
    items6 = '<div class="wgrid">' + "".join(f'<div class="wq hc"><p class="s">{i+1}.</p>{mini(c)}<textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, (q, c) in enumerate(zip(Q6, C6))) + '</div>' 
    wr, wjs = writing("gg_t1n_", "Writing Task 1: Charts without a Trend", "Exercise 6", "Viết câu so sánh số liệu", "Exercise 7", "Viết bài Task 1 hoàn chỉnh", items6,
      '<p>Viết một câu mô tả số liệu trong mỗi biểu đồ dưới đây. Dùng động từ chỉ tỉ lệ, cấu trúc so sánh, phân số hoặc số lần.</p><div class="note"><p><b>Ví dụ:</b> Housing: 34%; food: 25% → <i>Housing accounted for 34% of spending, while food came second at 25%.</i></p></div>',
      '<p>Viết bài mô tả biểu đồ dưới đây, ít nhất 150 từ, theo bố cục bốn đoạn: mở bài, tổng quan, hai đoạn chi tiết.</p>',
      '<div class="box" style="font-weight:400"><i>The chart below shows the main ways in which men and women travelled to work in City Y in 2023. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></div>' + CH_TRAVEL)
    prac += wr
    lead = ("<b class='k'>Biểu đồ không có xu hướng</b> (<i>chart without a trend</i>) thể hiện số liệu tại một thời điểm, nên bài viết <b class='k'>so sánh</b> các nhóm thay vì mô tả tăng – giảm, "
            "dùng động từ chỉ tỉ lệ, cấu trúc so sánh, phân số và số lần.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 1: Charts without a Trend", "Biểu đồ không có xu hướng", crumb, lead, S, prac, mc_js(total) + wjs))
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 report; model", NW, "words; A-D:",
          [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
