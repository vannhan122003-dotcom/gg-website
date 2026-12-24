#!/usr/bin/env python3
"""«Writing Task 1: Process · Quy trình» (Vietnamese style, 23/12/2026).
Source: Mr. Nhan's TASK 1 PROCESS handouts (Core B 06/06/2025 and 2021-06): basic structure, present simple passive, sequencing
language, before/after/once, cycles, orange juice sample. Diagrams = the handout ones, coloured (process_art/colour.py)."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
from lesson_kit import _plain
OUT = os.path.join(D, "preview", "task1-process.html")

def E(en, vi): VI[_plain(en)] = vi; return en
def exv(*pairs): return '<ul class="ex">' + "".join(f"<li>{E(en, vi)}{tv(en)}</li>" for en, vi in pairs) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def xo2(*rows):
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}{lab(why)}<br><span class="o">✓</span> {E(r, rv)}{tv(r)}</li>' for w, why, r, rv in rows) + "</ul>"
def para(q, a, av): return f"<li><b>Đề:</b> <i>{q}</i><br>→ {E(a, av)}{tv(a)}</li>"

# ---------------- diagrams (Mr. Nhan's handout diagrams, coloured: process_art/colour.py) ----------------
def fig(name, alt, side=False): return f'<figure class="pf{" side" if side else ""}" title="Bấm để phóng to · Click to enlarge" onclick="this.classList.toggle(\'big\')"><img src="pd-{name}.jpg" alt="{alt}"></figure>'
def row(*figs): return '<div class="pfrow">' + "".join(figs) + "</div>"
M_OJ = fig("oj", "How orange juice is produced")
M_BRICK = fig("brick", "How bricks are made")
M_SUGAR = fig("sugar", "How sugar is produced from sugar cane")
M_NOODLE = fig("noodles", "How instant noodles are made")
M_MOSQ = fig("mosquito", "The life cycle of a mosquito")
M_PLASTIC = fig("plastic", "How plastic bottles are recycled")

def SIDE(f): return f.replace('class="pf"', 'class="pf side"')
S = []
# ---------------- A ----------------
S.append(("A", "What Is a Process Task?", "Dạng bài quy trình là gì?", f"""
<p><b>Dạng bài quy trình</b> (<i>process</i>) cho một sơ đồ gồm nhiều bước diễn ra theo thứ tự. Bài viết cho biết <b>sơ đồ nói về điều gì, có bao nhiêu bước, bắt đầu và kết thúc ở đâu</b>, rồi mô tả <b>từng bước</b>. Không nêu ý kiến và không thêm thông tin ngoài sơ đồ.</p>
{table(["Loại quy trình", "Đặc điểm", "Ví dụ"], [
 ["<b>Nhân tạo</b> (<i>man-made</i>)", "Con người hoặc máy móc làm ra sản phẩm. Thường dùng <b>bị động</b>.", E("The oranges <b>are washed</b>.", "Cam được rửa.")],
 ["<b>Tự nhiên</b> (<i>natural</i>)", "Sự việc tự xảy ra. Thường dùng <b>chủ động</b>.", E("The egg <b>hatches</b>.", "Trứng nở.")]])}
<p><b>Đường thẳng</b> (<i>linear</i>) có điểm đầu và điểm cuối. <b>Vòng tròn</b> (<i>cycle</i>) lặp lại, bước cuối dẫn về bước đầu.</p>
{row(M_OJ, M_MOSQ)}
{h3("Tenses", "Thì của động từ")}
<p>Quy trình mô tả việc <b>lặp đi lặp lại theo cùng một cách</b>, nên dùng <b>hiện tại đơn</b>. Bị động: <i>am / is / are + V3</i>. Danh từ số ít và không đếm được dùng <i>is</i>; danh từ số nhiều dùng <i>are</i>.</p>
{exv(("The juice <b>is packaged</b>.", "Nước ép được đóng gói."),
     ("The oranges <b>are transported</b> to a factory.", "Cam được chở đến nhà máy."),
     ("The adult mosquito <b>lays</b> eggs on water.", "Muỗi trưởng thành đẻ trứng trên mặt nước."))}
<p class="pt">Các động từ như <i>hatch, develop, emerge, grow, evaporate</i> <b>không dùng bị động</b> khi sự việc tự xảy ra.</p>
{xo2(("The egg is hatched into a larva.", "trứng tự nở", "The egg hatches into a larva.", "Trứng nở thành ấu trùng."),
     ("The oranges is washed.", "chủ ngữ số nhiều", "The oranges are washed.", "Cam được rửa."),
     ("The juice packaged.", "thiếu be", "The juice is packaged.", "Nước ép được đóng gói."))}
{h3("The Introduction", "Câu mở bài")}
<p>Viết lại đề bằng từ khác. Dùng <b><i>how + chủ ngữ + động từ</i></b> hoặc <b><i>the process of + V-ing</i></b>.</p>
<ul class="ex">{para("The diagram below shows how orange juice is produced.", "The diagram illustrates the process of producing orange juice.", "Sơ đồ minh họa quy trình sản xuất nước cam.")}
{para("The diagram below shows the process for recycling plastic bottles.", "The diagram illustrates how used plastic bottles are recycled.", "Sơ đồ minh họa chai nhựa đã qua sử dụng được tái chế như thế nào.")}
{para("The diagram below shows the life cycle of a mosquito.", "The diagram illustrates how a mosquito develops from an egg into an adult.", "Sơ đồ minh họa muỗi phát triển từ trứng thành con trưởng thành như thế nào.")}</ul>
{xo2(("The diagram illustrates how is orange juice produced.", "câu hỏi gián tiếp không đảo ngữ", "The diagram illustrates how orange juice is produced.", "Sơ đồ minh họa nước cam được sản xuất như thế nào."),
     ("The diagram illustrates the process of produce orange juice.", "of + V-ing", "The diagram illustrates the process of producing orange juice.", "Sơ đồ minh họa quy trình sản xuất nước cam."))}
{h3("The Overview", "Đoạn tổng quan")}
<p>Đoạn tổng quan nêu <b>số bước chính</b>, <b>bước đầu</b> và <b>bước cuối</b>. Với vòng tròn, nói rằng quy trình <b>lặp lại</b>. Không kể chi tiết các bước ở giữa.</p>
{SIDE(M_PLASTIC)}
{exv(("Overall, there are nine stages in the process, <b>beginning with</b> the collection of used bottles and <b>ending with</b> the production of new items.", "Nhìn chung, quy trình có chín bước, bắt đầu bằng việc thu gom chai đã dùng và kết thúc bằng việc sản xuất đồ mới."),
     ("Overall, plastic recycling is a man-made cycle, from throwing bottles into a bin to making new products.", "Nhìn chung, tái chế nhựa là một vòng quy trình nhân tạo, từ việc bỏ chai vào thùng đến việc làm ra sản phẩm mới."),
     ("Overall, the life cycle of a mosquito is a natural process with four main stages, and it repeats itself continuously.", "Nhìn chung, vòng đời của muỗi là một quy trình tự nhiên gồm bốn giai đoạn chính và lặp lại liên tục."))}
{h3("Grouping the details", "Chia nhóm cho hai đoạn chi tiết")}
<p>Chia quy trình ở chỗ có <b>sự chuyển đổi rõ ràng</b>: đổi địa điểm, đổi hình dạng nguyên liệu, hoặc khoảng giữa quy trình. Mọi bước đều phải được nhắc đến.</p>
{table(["Quy trình", "Details 1", "Details 2"], [
 ["Nước cam", "Từ lúc chở cam đến lúc ép", "Hai hướng xử lý nước ép"],
 ["Tái chế chai nhựa", "Bước 1–5: từ thu gom đến nghiền và rửa", "Bước 6–9: từ hạt nhựa đến sản phẩm mới"],
 ["Vòng đời muỗi", "Trứng và ấu trùng", "Nhộng và muỗi trưởng thành"]])}
"""))

# ---------------- B ----------------
S.append(("B", "Language for Processes", "Ngôn ngữ mô tả quy trình", f"""
<p>Người đọc phải thấy rõ bước nào đến trước, bước nào đến sau.</p>
{h3("Sequencing words", "Từ chỉ thứ tự")}
{table(["Vị trí", "Từ và cụm từ"], [
 ["Bước đầu", "<i>First, Firstly, To begin with, At the first stage</i>"],
 ["Bước giữa", "<i>Next, Then, After that, Following this, Subsequently, At the following stage</i>"],
 ["Cùng lúc", "<i>At the same time, Meanwhile</i>"],
 ["Bước cuối", "<i>Finally, At the final stage</i>"]])}
<p><b>Then</b> có thể đứng đầu câu hoặc sau <i>be</i> (<i>is then washed</i>). Không nối hai câu chỉ bằng dấu phẩy và <i>then</i>; dùng <i>and then</i> hoặc tách thành hai câu.</p>
{SIDE(M_PLASTIC)}
{exv(("<b>First</b>, used bottles are thrown into a recycling bin.", "Đầu tiên, chai đã dùng được bỏ vào thùng tái chế."),
     ("<b>After that</b>, they are collected by a truck.", "Sau đó, chúng được xe tải thu gom."),
     ("<b>Finally</b>, the raw material is used to make new products.", "Cuối cùng, nguyên liệu thô được dùng để làm sản phẩm mới."))}
{xo2(("The bottles are sorted, then they are compressed.", "nối câu bằng dấu phẩy", "The bottles are sorted, and then they are compressed.", "Chai được phân loại, rồi được ép khối."),
     ("After that the bottles are sorted, they are compressed.", "after that đứng một mình, không nối hai mệnh đề", "After the bottles are sorted, they are compressed.", "Sau khi được phân loại, chai được ép khối."))}
{h3("After, before, once", "Nối hai bước trong một câu")}
<p><b>After / Before / Once</b> + mệnh đề. Khi hai vế cùng chủ ngữ, có thể rút gọn: <b><i>After being + V3</i></b>, <b><i>Before being + V3</i></b>, <b><i>Having been + V3</i></b>. Chủ ngữ của vế chính phải là vật được nói đến ở cụm rút gọn.</p>
{exv(("<b>Once</b> the bottles have been sorted, they are compressed into blocks.", "Sau khi chai đã được phân loại, chúng được ép thành khối."),
     ("<b>After being</b> crushed, the plastic is washed.", "Sau khi được nghiền, nhựa được rửa."),
     ("<b>Before being</b> crushed, the bottles are compressed.", "Trước khi được nghiền, chai được ép khối."),
     ("<b>Having been</b> collected, the bottles are taken to a recycling centre.", "Sau khi được thu gom, chai được đưa đến trung tâm tái chế."))}
{xo2(("After being sorted, workers compress the bottles.", "người thợ không phải là vật được phân loại", "After being sorted, the bottles are compressed.", "Sau khi được phân loại, chai được ép khối."),
     ("After sorted, the bottles are compressed.", "thiếu being", "After being sorted, the bottles are compressed.", "Sau khi được phân loại, chai được ép khối."))}
{h3("Linking with which and where", "Nối bằng which và where")}
<p><b>, which is then + V3</b> nói tiếp về sản phẩm vừa nhắc. <b>, where + mệnh đề</b> nói tiếp về một nơi. <b>, after which + mệnh đề</b> nghĩa là "sau đó". <b>, resulting in / forming</b> + danh từ nêu kết quả.</p>
{SIDE(M_SUGAR)}
{exv(("The canes are crushed to produce juice, <b>which is then</b> purified.", "Mía được ép để lấy nước, rồi nước này được lọc sạch."),
     ("The juice is moved to an evaporator, <b>where</b> it becomes syrup.", "Nước mía được chuyển đến máy bốc hơi, tại đó nó thành si-rô."),
     ("The crystals are separated from the syrup, <b>after which</b> they are dried and cooled.", "Tinh thể được tách khỏi si-rô, sau đó được sấy khô và làm nguội."),
     ("The juice is heated, <b>forming</b> a thick syrup.", "Nước mía được đun nóng, tạo thành si-rô đặc."))}
{h3("Cycles and life cycles", "Vòng tròn và vòng đời")}
<p>Ở bước cuối của vòng tròn, cho biết quy trình quay lại từ đầu: <i>the cycle then begins again</i>, <i>the process repeats itself</i>. Vòng đời thường dùng <i>hatch into</i> (nở thành), <i>develop into</i> (phát triển thành), <i>emerge from</i> (chui ra từ).</p>
{SIDE(M_MOSQ)}
{exv(("The egg <b>hatches into</b> a larva.", "Trứng nở thành ấu trùng."),
     ("The larva <b>develops into</b> a pupa.", "Ấu trùng phát triển thành nhộng."),
     ("An adult mosquito <b>emerges from</b> the pupa, and <b>the cycle begins again</b> when it lays eggs.", "Muỗi trưởng thành chui ra từ nhộng, và vòng đời bắt đầu lại khi muỗi đẻ trứng."))}
"""))

# ---------------- C ----------------
BASIC = [
 ("The oranges are transported to a factory. The oranges are washed.", "After being transported to a factory, the oranges are washed.", "Sau khi được chở đến nhà máy, cam được rửa."),
 ("The bricks are shaped. They are dried. They are fired.", "The bricks are shaped and dried before being fired.", "Gạch được tạo hình và làm khô trước khi được nung."),
 ("The canes are harvested. Then the canes are crushed.", "The canes are harvested, after which they are crushed.", "Mía được thu hoạch, sau đó được ép."),
]
MODEL = [
 ("Introduction", "The diagram illustrates the various stages involved in producing sugar from sugar cane.", "Sơ đồ minh họa các bước sản xuất đường từ cây mía."),
 ("Overview", "Overall, there are seven stages in the process, beginning with the growing of the canes and ending with the drying and cooling of the sugar. The canes are first grown and harvested and then processed by several machines.",
  "Nhìn chung, quy trình có bảy bước, bắt đầu bằng việc trồng mía và kết thúc bằng việc sấy khô, làm nguội đường. Mía trước hết được trồng và thu hoạch, sau đó được chế biến qua nhiều loại máy."),
 ("Details 1", "At the first stage, sugar canes are grown for between 12 and 18 months. After that, they are harvested either by a machine or by hand. Once they have been collected, the canes are crushed in order to produce juice, which is needed for the following stages.",
  "Ở bước đầu tiên, mía được trồng từ 12 đến 18 tháng. Sau đó, mía được thu hoạch bằng máy hoặc bằng tay. Sau khi được thu gom, mía được ép để lấy nước, phần nước này được dùng cho các bước tiếp theo."),
 ("Details 2", "The juice is then purified by passing through a limestone filter. Following this, it is heated in an evaporator, where it becomes syrup. At the next stage, a centrifuge is used to separate the sugar crystals from the syrup. Finally, the crystals are dried and cooled, and the sugar is ready for use.",
  "Tiếp theo, nước mía được lọc sạch qua bộ lọc đá vôi. Sau đó, nước được đun trong máy bốc hơi, tại đó nó thành si-rô. Ở bước kế tiếp, máy ly tâm được dùng để tách tinh thể đường khỏi si-rô. Cuối cùng, tinh thể được sấy khô và làm nguội, và đường sẵn sàng để dùng."),
]
for _, en, vi in MODEL: E(en, vi)
NW = sum(len(en.split()) for _, en, _ in MODEL)
S.append(("C", "Writing the Report", "Viết bài hoàn chỉnh", f"""
{h3("From basic to improved sentences", "Từ câu đơn giản đến câu hoàn chỉnh")}
<p>Nhiều câu ngắn lặp lại chủ ngữ làm bài rời rạc. Câu tốt <b>gộp</b> các bước liên quan.</p>
{row(M_OJ, M_BRICK, M_SUGAR)}
<ul class="ex xo">{"".join(f'<li><span class="x">✗</span> {b}<br><span class="o">✓</span> {E(i, v)}{tv(i)}</li>' for b, i, v in BASIC)}</ul>
<p class="legend">Câu có dấu ✗ đúng ngữ pháp nhưng lặp và rời rạc.</p>
{h3("A model answer", "Bài mẫu")}
<div class="box" style="font-weight:400"><i>The diagram below shows how sugar is produced from sugar cane. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></div>
{SIDE(M_SUGAR)}
{"".join(f'<p><span class="cl {"ind" if k == "Overview" else "dep" if k.startswith("Details") else ""}"><b>{k}</b></span> {en}{tv(en)}</p>' for k, en, _ in MODEL)}
<p class="legend">{NW} words · tổng quan nêu số bước, bước đầu và bước cuối; đoạn chi tiết thứ nhất mô tả việc trồng, thu hoạch và ép mía, đoạn thứ hai mô tả các bước chế biến nước mía.</p>
"""))

# ---------------- PRACTICE (correct option first) ----------------
E1 = [
 ("The diagram shows ______ bricks are made.", "how", "how do", "that how", "how are", "how + chủ ngữ + động từ."),
 ("The process begins when clay ______ by a digger.", "is dug", "digs", "is digging", "are dug", "clay không đếm được, bị động: is + V3."),
 ("The clay is put through a metal ______.", "grid", "kiln", "mould", "oven", "metal grid = lưới kim loại."),
 ("Next, the clay is mixed ______ sand and water.", "with", "to", "at", "of", "mix … with …"),
 ("The bricks are shaped in a mould or cut with a wire ______.", "cutter", "roller", "digger", "grid", "wire cutter = dụng cụ cắt bằng dây."),
 ("Before being fired, the bricks are ______ in an oven.", "dried", "cooled", "packaged", "delivered", "Vào lò sấy (drying oven) trước khi nung."),
 ("The bricks stay in the drying oven for 24 to 48 ______.", "hours", "days", "minutes", "weeks", "24 - 48 hrs."),
 ("The bricks are fired in a ______.", "kiln", "grid", "mould", "digger", "kiln = lò nung."),
 ("First, the bricks are fired at a ______ temperature.", "moderate", "high", "low", "cool", "Nung lần đầu: moderate (200–980°C)."),
 ("After being fired twice, the bricks are placed in a cooling ______.", "chamber", "cutter", "grid", "roller", "cooling chamber = buồng làm nguội."),
 ("The final stage of the process is the ______ of the bricks.", "delivery", "deliver", "delivered", "delivering", "the + danh từ + of."),
 ("The bricks ______ before they are delivered.", "are packaged", "package", "are packaging", "is packaged", "chủ ngữ số nhiều, bị động."),
 ("The process begins with the digging of clay and ______ with the delivery of the bricks.", "ends", "end", "ending", "is ended", "chủ ngữ the process + ends."),
 ("The clay is mixed with sand and water, ______ it is shaped into bricks.", "after which", "which after", "after that which", "after", "after which + mệnh đề."),
 ("The bricks are taken to a kiln, ______ they are fired.", "where", "which", "what", "there", "where + mệnh đề, nói về nơi."),
 ("The bricks are dried ______ they are fired.", "before", "after", "once", "since", "Sấy trước khi nung."),
 ("______ been cooled, the bricks are packaged.", "Having", "Have", "Had", "Has", "Having been + V3."),
 ("This is a ______ process.", "man-made", "natural", "life-cycle", "cyclical", "Con người và máy móc làm gạch, có điểm đầu và điểm cuối."),
]
E2 = [
 ("The adult mosquito ______ eggs on water.", "lays", "is laid", "lay", "laying", "chủ ngữ số ít, chủ động."),
 ("Each egg ______ into a larva.", "hatches", "is hatched", "hatch", "hatching", "trứng tự nở."),
 ("The larvae ______ through an air tube.", "breathe", "are breathed", "breathes", "breathing", "larvae là số nhiều của larva."),
 ("A larva ______ into a pupa.", "develops", "is developed", "develop", "developing", "develop into, chủ ngữ số ít."),
 ("The adult mosquito emerges ______ the pupa.", "from", "into", "with", "of", "emerge from."),
 ("Finally, the adult lays eggs, and the cycle ______ again.", "begins", "is begun", "begin", "beginning", "the cycle + begins."),
 ("The canes ______ for 12 to 18 months.", "are grown", "is grown", "grow them", "are growing them", "số nhiều, bị động."),
 ("The juice ______ through a limestone filter.", "is passed", "are passed", "passes it", "is passing it", "juice không đếm được, bị động."),
 ("After ______ crushed, the plastic is washed.", "being", "be", "is", "been", "After being + V3."),
 ("Before ______ crushed, the bottles are compressed.", "being", "been", "to be", "are", "Before being + V3."),
 ("The canes are crushed to produce juice, which is ______ purified.", "then", "than", "when", "that", "which is then + V3."),
 ("The diagram illustrates the process of ______ plastic bottles.", "recycling", "recycle", "recycled", "recycles", "of + V-ing."),
 ("The oranges are washed. ______ that, the juice is extracted.", "After", "Once", "Since", "Until", "After that = sau đó."),
 ("______ the oranges have been washed, the juice is extracted.", "Once", "Following this", "Then", "After that", "Once + mệnh đề."),
 ("The life cycle of a mosquito is a ______ process.", "natural", "nature", "naturally", "man-made", "tính từ, và muỗi tự phát triển."),
 ("The new products are used and thrown away, and the process ______ itself.", "repeats", "repeat", "is repeated", "repeating", "repeats itself = lặp lại."),
 ("The bottles are ______ into blocks.", "compressed", "compress", "compressing", "compression", "be + V3."),
 ("The waste from the oranges is used ______ animal feed.", "as", "like to", "for to", "of", "be used as = được dùng làm."),
]
E3 = [
 ("The canes are crushed in a machine.", "The canes are crush in a machine.", "The canes crushed in a machine.", "The canes is crushed in a machine.", "are + V3."),
 ("The egg hatches into a larva.", "The egg hatch into a larva.", "The egg is hatched to a larva.", "The egg hatching into a larva.", "hatch into, số ít."),
 ("The diagram illustrates how noodles are made.", "The diagram illustrates how are noodles made.", "The diagram illustrates how do noodles make.", "The diagram illustrates how noodles is made.", "không đảo ngữ; noodles số nhiều."),
 ("After being mixed, the dough is rolled into sheets.", "After mixed, the dough is rolled into sheets.", "After being mix, the dough is rolled into sheets.", "After be mixed, the dough is rolled into sheets.", "After being + V3."),
 ("The dough is taken to a machine, where it is cut into strips.", "The dough is taken to a machine, which it is cut into strips.", "The dough is taken to a machine, where is cut into strips.", "The dough is take to a machine, where it is cut into strips.", "where + chủ ngữ + động từ."),
 ("The noodles are cooked, and then they are dried.", "The noodles are cooked, then they are dried.", "The noodles are cooked, after that they are dried.", "The noodles are cooked, next they are dried.", "cần liên từ and; dấu phẩy không đủ."),
 ("There are eight stages in the process.", "There is eight stages in the process.", "There have eight stages in the process.", "It has eight stage in the process.", "There are + số nhiều."),
 ("Overall, the process consists of eight stages.", "Overall, the process is consisted of eight stages.", "Overall, the process consists eight stages.", "Overall, the process consisting of eight stages.", "consist of, không dùng bị động."),
 ("Before being sealed, the cups are filled with vegetables and spices.", "Before being sealed, workers fill the cups with vegetables and spices.", "Before sealed, the cups are filled with vegetables and spices.", "Before being sealed, the cups filling with vegetables and spices.", "chủ ngữ phải là vật được dán kín."),
 ("The process begins with the storage of flour.", "The process begins by the storage of flour.", "The process is begun with store flour.", "The process begins with store the flour.", "begin with + danh từ."),
 ("The flour is mixed before it is rolled into sheets.", "The flour is mix before it is rolled into sheets.", "The flour is mixed before is rolled into sheets.", "The flour is mixed before it rolling into sheets.", "bị động đủ be + V3 ở cả hai vế."),
 ("Once the cups have been filled, they are labelled.", "Once the cups have been filling, they are labelled.", "Once the cups have been fill, they are labelled.", "Once the cups been filled, they are labelled.", "have been + V3."),
 ("The flour is stored in silos.", "The flour are stored in silos.", "The flour is store in silos.", "The flour storing in silos.", "flour không đếm được: is + V3."),
 ("The dough is rolled and then cut into strips.", "The dough is rolled and then cuts into strips.", "The dough is rolled and then cutted into strips.", "The dough rolled and then is cut into strips.", "cut là V3 của cut."),
 ("Subsequently, the noodles are placed in cups.", "Subsequent, the noodles are placed in cups.", "Subsequence, the noodles are placed in cups.", "In subsequently, the noodles are placed in cups.", "trạng từ Subsequently đứng đầu câu."),
 ("The noodles are formed into discs.", "The noodles are formed into disc.", "The noodles are form into discs.", "The noodles is formed into discs.", "into discs; are + V3."),
 ("At the final stage, the cups are sealed.", "In the final stage, the cups seals.", "At final the stage, the cups are sealed.", "At the final stage, the cups are seal.", "bị động are sealed."),
 ("The diagram illustrates the process of making instant noodles.", "The diagram illustrates the process of make instant noodles.", "The diagram illustrates the process to making instant noodles.", "The diagram illustrate the process of making instant noodles.", "of + V-ing; The diagram illustrates."),
]
EX = [("Exercise 1", "Xem sơ đồ làm gạch và chọn đáp án đúng", E1), ("Exercise 2", "Động từ và cụm từ trong quy trình", E2), ("Exercise 3", "Chọn câu viết đúng", [("", [a, b, c, d], w) for a, b, c, d, w in E3])]
EX = [(t_, v_, [(q[0], list(q[1:5]) if len(q) == 6 else q[1], q[-1]) for q in items]) for t_, v_, items in EX]
GAPS = ("Exercise 4", "Xem sơ đồ và hoàn thành hai bài mô tả bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["beginning", "being", "Finally", "how", "into", "stages", "turned", "where", "which", "with"],
  SIDE(M_PLASTIC) + "The diagram illustrates [[how]] plastic bottles are recycled. Overall, there are nine [[stages]] in the process, [[beginning]] with the throwing away of used bottles and ending [[with]] the production of new items. "
  "First, the bottles are collected by a truck and taken to a recycling centre, [[where]] they are sorted. After [[being]] compressed [[into]] blocks, they are crushed and washed. The plastic is then [[turned]] into pellets, [[which]] are heated to form raw material. "
  "[[Finally]], this material is used to make new products."),
 (["after", "are", "cycle", "develops", "emerges", "hatches", "is", "natural", "Once", "which"],
  SIDE(M_MOSQ) + "The diagram shows the life [[cycle]] of a mosquito. It is a [[natural]] process with four main stages. First, eggs [[are]] laid on water by an adult mosquito. Each egg then [[hatches]] into a larva, [[which]] breathes through an air tube. "
  "Later, the larva [[develops]] into a pupa. [[Once]] the change inside is complete, an adult mosquito [[emerges]], [[after]] which the whole process [[is]] repeated."),
])
Q6 = ["Orange juice: oranges – transport – factory", "Orange juice: oranges – wash", "Orange juice: after washing → extract juice (After being …)", "Orange juice: waste – use – animal feed", "Orange juice: fresh juice – package, then take to shops",
      "Bricks: clay – dig (begin)", "Bricks: clay – mix with sand and water", "Bricks: dry → before firing (before being …)", "Bricks: kiln – fire (… where …)", "Bricks: cool, then package and deliver",
      "Plastic: bottles – collect – truck", "Plastic: bottles – sort – recycling centre", "Plastic: compress → blocks, then crush (…, after which …)", "Plastic: pellets – heat – form raw material (…, forming …)", "Plastic: end products – make (final stage)",
      "Mosquito: adult – lay eggs – water", "Mosquito: egg – hatch into – larva", "Mosquito: larva – develop into – pupa", "Mosquito: adult – emerge from – pupa", "Mosquito: cycle – repeat"]

if __name__ == "__main__":
    EXS = shuffle(EX, 20261223)
    first = render_mc(*EXS[0]); k = first.index("</h3>") + 5
    prac = first[:k] + M_BRICK + first[k:] + "".join(render_mc(*e) for e in EXS[1:]) + render_gap(*GAPS)
    total = sum(len(e[2]) for e in EXS)
    qs = [f'<div class="wq"><p class="s">{i+1}. {html.escape(q)}</p><textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, q in enumerate(Q6)]
    items6 = "".join(f'<div class="wg">{m}<div>{"".join(qs[n*5:n*5+5])}</div></div>' for n, m in enumerate((M_OJ, M_BRICK, M_PLASTIC, M_MOSQ)))
    wr, wjs = writing("gg_t1p_", "Writing Task 1: Process", "Exercise 5", "Viết câu mô tả quy trình", "Exercise 6", "Viết bài Task 1 hoàn chỉnh", items6,
      '<p>Viết một câu hoàn chỉnh cho mỗi ghi chú dưới đây, dùng thì hiện tại đơn. Chọn chủ động hoặc bị động cho phù hợp. Nhìn sơ đồ bên cạnh mỗi nhóm câu.</p><div class="note"><p><b>Ví dụ:</b> Plastic: used bottles – throw into bin (first) → <i>First, used bottles are thrown into a bin.</i></p></div>',
      '<p>Viết bài mô tả sơ đồ dưới đây, ít nhất 150 từ, theo bố cục bốn đoạn: mở bài, tổng quan, hai đoạn chi tiết.</p>',
      '<div class="box" style="font-weight:400"><i>The diagram below shows how instant noodles are made. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></div>' + M_NOODLE)
    prac += wr
    lead = ("<b class='k'>Dạng bài quy trình</b> (<i>process</i>) mô tả <b class='k'>các bước</b> để làm ra một sản phẩm hoặc một hiện tượng tự nhiên, "
            "dùng thì hiện tại đơn, thể bị động và từ chỉ thứ tự.")
    crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
    open(OUT, "w").write(page("Writing Task 1: Process", "Quy trình", crumb, lead, S, prac, mc_js(total) + wjs))
    print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 report; model", NW, "words; A-D:",
          [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
