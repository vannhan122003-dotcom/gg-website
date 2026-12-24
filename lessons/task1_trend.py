#!/usr/bin/env python3
"""PRIVATE preview of «Writing Task 1: Charts with a Trend · Biểu đồ có xu hướng» (Vietnamese style, 10/12/2026).
Source: Mr. Nhan's Task 1 handouts (TASK 1 CHART; Core F 16/07/2026 "Task 1 basic – with trend"; Huong 22/10/2025
"Task 1 – Charts"): report structure (introduction / overview / 2 details), trend verbs + adverbs, the music-club
basic → improved sentences, the library model. Core only: no "charts without a trend" (separate lesson).
Charts are drawn here as inline SVG (no picture files)."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import *
OUT = os.path.join(D, "preview", "task1-trend.html")

VI.update({
 'Overall, borrowing rose sharply at first and then fell to its lowest level.': 'Nhìn chung, lượng sách mượn tăng mạnh lúc đầu rồi giảm xuống mức thấp nhất.',
 'Overall, borrowing peaked in 2017 and then fell sharply.': '(sai: có năm cụ thể)',
 'Overall, borrowing peaked in the middle of the period and then fell sharply.': 'Nhìn chung, lượng sách mượn đạt đỉnh vào giữa giai đoạn rồi giảm mạnh.',
 'Overall, car sales fell significantly over the period.': 'Nhìn chung, doanh số ô tô giảm đáng kể trong giai đoạn này.',
 'Overall, e-books had overtaken printed books by the end of the period.': 'Nhìn chung, đến cuối giai đoạn sách điện tử đã vượt sách in.',
 'Overall, the number of books borrowed rose in the first three years and then fell sharply.': 'Nhìn chung, số sách được mượn tăng trong ba năm đầu rồi giảm mạnh.',
 'Overall, August was the wettest month, while January was the driest.': 'Nhìn chung, tháng Tám là tháng mưa nhiều nhất, còn tháng Một là tháng khô nhất.',
 'Overall, July was the hottest month of the year in City G, and January was the coldest.': 'Nhìn chung, tháng Bảy là tháng nóng nhất trong năm ở thành phố G, còn tháng Một là tháng lạnh nhất.',
 'Overall, 2010 had the highest number of students in all three subjects.': 'Nhìn chung, năm 2010 có số học sinh cao nhất ở cả ba môn.',

 'Sales rose to 75,000 in 2019.': 'Doanh số tăng lên 75.000 vào năm 2019.',
 'Sales rose by 15,000 in 2019.': 'Doanh số tăng thêm 15.000 vào năm 2019.',
 'Sales rose from 60,000 to 75,000 in 2019.': 'Doanh số tăng từ 60.000 lên 75.000 vào năm 2019.',
 'Sales stood at 60,000 in 2018.': 'Doanh số ở mức 60.000 vào năm 2018.',
 'Sales rose by 15,000. → There was a rise of 15,000 in sales.': 'Doanh số tăng thêm 15.000. → Doanh số có mức tăng 15.000.',
 'Membership peaked at 75. → Membership reached a peak of 75.': 'Số thành viên đạt đỉnh ở mức 75. → Số thành viên đạt mức đỉnh 75.',
 'There was a sharp fall in the number of visitors in 2020.': 'Số lượng khách tham quan giảm mạnh vào năm 2020.',

 # A a – introductions
 "The line graph illustrates how many books were borrowed from a library between 2015 and 2020.": "Biểu đồ đường minh họa số lượng sách được mượn từ một thư viện trong giai đoạn từ 2015 đến 2020.",
 "The bar chart gives information about how much electricity a city used between 2000 and 2020.": "Biểu đồ cột cung cấp thông tin về lượng điện một thành phố đã sử dụng trong giai đoạn từ 2000 đến 2020.",
 "The line graph compares the proportion of homes with internet access in two countries between 2005 and 2015.": "Biểu đồ đường so sánh tỉ lệ hộ gia đình có kết nối internet ở hai quốc gia trong giai đoạn từ 2005 đến 2015.",
 "The graph shows the number of electricity used in a city.": "(sai: electricity không đếm được)",
 "The graph shows the amount of electricity used in a city.": "Biểu đồ thể hiện lượng điện được sử dụng ở một thành phố.",
 "The chart shows the amount of students who studied abroad.": "(sai: students đếm được)",
 "The chart shows the number of students who studied abroad.": "Biểu đồ thể hiện số lượng sinh viên đi du học.",
 "The graph shows the percentage of households had internet access.": "(sai: hai động từ shows và had trong một mệnh đề)",
 "The graph shows the percentage of households with internet access.": "Biểu đồ thể hiện tỉ lệ phần trăm hộ gia đình có kết nối internet.",
 # A b – overview
 "Overall, the number of books borrowed rose sharply in the first three years before falling dramatically towards the end of the period.": "Nhìn chung, số sách được mượn tăng mạnh trong ba năm đầu trước khi giảm mạnh vào cuối giai đoạn.",
 "Overall, the proportion of homes with internet access increased in both countries, and Country A had higher figures throughout the period.": "Nhìn chung, tỉ lệ hộ gia đình có internet tăng ở cả hai quốc gia, và quốc gia A có số liệu cao hơn trong suốt giai đoạn.",
 "Overall, car sales fell over the period, while the number of electric cars sold grew steadily.": "Nhìn chung, doanh số ô tô giảm trong giai đoạn này, trong khi số ô tô điện bán ra tăng đều.",
 "Overall, the number rose from 4,000 in 2015 to 4,500 in 2016 and 8,000 in 2017, then fell to 5,000 in 2018.": "(quá chi tiết, có số liệu)",
 "Overall, the number of books borrowed rose in the first three years and then fell sharply.": "Nhìn chung, số sách được mượn tăng trong ba năm đầu rồi giảm mạnh.",
 "Overall, the chart shows many changes in the number of books.": "(quá chung chung, không nêu xu hướng)",
 "Overall, borrowing peaked in the middle of the period and ended the period at its lowest level.": "Nhìn chung, lượng sách mượn đạt đỉnh vào giữa giai đoạn và kết thúc giai đoạn ở mức thấp nhất.",
 "In my opinion, fewer people borrow books because they prefer e-books.": "(ý kiến cá nhân và nguyên nhân không có trong biểu đồ)",
 "Overall, the number of books borrowed fell to its lowest level by the end of the period.": "Nhìn chung, số sách được mượn giảm xuống mức thấp nhất vào cuối giai đoạn.",
 # A c – details
 "In 2015, around 4,000 books were borrowed, and this figure rose to a peak of 8,000 in 2017.": "Năm 2015, khoảng 4.000 cuốn sách được mượn, và con số này tăng lên mức đỉnh 8.000 vào năm 2017.",
 "The number then dropped significantly to 5,000 in 2018 and reached a low of 1,000 in 2020.": "Sau đó con số này giảm đáng kể xuống 5.000 vào năm 2018 và chạm mức thấp 1.000 vào năm 2020.",
 "Country A started at 40% in 2005, while Country B began at only 15%.": "Quốc gia A bắt đầu ở mức 40% vào năm 2005, trong khi quốc gia B chỉ bắt đầu ở mức 15%.",
 # B a – verbs
 "The number of visitors was increased in 2018.": "(sai: increase mô tả số liệu không dùng bị động)",
 "The number of visitors increased in 2018.": "Số lượng khách tham quan tăng vào năm 2018.",
 "Car sales were fallen to 20,000 in 2020.": "(sai: fall không dùng bị động)",
 "Car sales fell to 20,000 in 2020.": "Doanh số ô tô giảm xuống 20.000 chiếc vào năm 2020.",
 "The figure was remained stable at 30%.": "(sai: remain không dùng bị động)",
 "The figure remained stable at 30%.": "Con số này giữ ổn định ở mức 30%.",
 "The unemployment rate fluctuated between 5% and 8% from 2012 to 2017.": "Tỉ lệ thất nghiệp dao động trong khoảng 5% đến 8% từ năm 2012 đến 2017.",
 "Membership peaked at 75 in 2003.": "Số thành viên đạt đỉnh 75 người vào năm 2003.",
 "The number of visitors levelled off at around 2 million after 2018.": "Số lượng khách tham quan chững lại ở mức khoảng 2 triệu sau năm 2018.",
 # B b – adverbs and adjectives
 "Car sales fell sharply in 2020.": "Doanh số ô tô giảm mạnh vào năm 2020.",
 "There was a sharp fall in car sales in 2020.": "Đã có một sự sụt giảm mạnh về doanh số ô tô vào năm 2020.",
 "The population grew steadily between 2010 and 2015.": "Dân số tăng đều trong giai đoạn từ 2010 đến 2015.",
 "There was steady growth in the population between 2010 and 2015.": "Dân số có sự tăng trưởng đều trong giai đoạn từ 2010 đến 2015.",
 "The price of tickets rose slightly in 2019.": "Giá vé tăng nhẹ vào năm 2019.",
 "There was a slight rise in the price of tickets in 2019.": "Giá vé có một sự tăng nhẹ vào năm 2019.",
 "There was a sharply rise in car sales.": "(sai: trước danh từ rise cần tính từ sharp)",
 "There was a sharp rise in car sales.": "Doanh số ô tô đã tăng mạnh.",
 "Car sales increased sharp in 2021.": "(sai: sau động từ increased cần trạng từ sharply)",
 "Car sales increased sharply in 2021.": "Doanh số ô tô tăng mạnh vào năm 2021.",
 "There was a significant decrease of visitors in 2020.": "(sai: a decrease in + đối tượng)",
 "There was a significant decrease in visitors in 2020.": "Số lượng khách tham quan giảm đáng kể vào năm 2020.",
 # B c – prepositions
 "Membership rose from 25 to 75 in 2003, an increase of 50.": "Số thành viên tăng từ 25 lên 75 vào năm 2003, tức là tăng thêm 50.",
 "In 2006, membership fell by 40 to 15, its lowest point.": "Năm 2006, số thành viên giảm 40 người, xuống còn 15 – mức thấp nhất.",
 "The figure stood at 50 in 2000.": "Con số này ở mức 50 vào năm 2000.",
 # B d – tenses
 "The number of tourists rose sharply between 2010 and 2020.": "Số lượng khách du lịch tăng mạnh trong giai đoạn từ 2010 đến 2020.",
 "The number of tourists is expected to reach 5 million by 2030.": "Số lượng khách du lịch được dự kiến sẽ đạt 5 triệu vào năm 2030.",
 "Oil consumption is predicted to fall slightly after 2025.": "Lượng tiêu thụ dầu được dự đoán sẽ giảm nhẹ sau năm 2025.",
 # C b – combining
 "Membership fell from 50 to 25 between 2000 and 2002 before rising sharply to 75 in 2003.": "Số thành viên giảm từ 50 xuống 25 trong giai đoạn 2000–2002 trước khi tăng mạnh lên 75 vào năm 2003.",
 "The number then declined for three years, reaching a low of 15 in 2006.": "Sau đó con số này giảm trong ba năm, chạm mức thấp 15 vào năm 2006.",
 "In 2003, membership rose to 75, which was the highest point in the period.": "Năm 2003, số thành viên tăng lên 75, đây là mức cao nhất trong cả giai đoạn.",
})


VI.update({
 "Overall, the number of visitors to the park rose and then levelled off, but it fell sharply towards the end of the period before partly recovering.": "Nhìn chung, số lượng khách tham quan công viên tăng rồi chững lại, nhưng giảm mạnh vào cuối giai đoạn trước khi phục hồi một phần.",
 "Overall, visitor numbers fell sharply towards the end of the period.": "Nhìn chung, số lượng khách tham quan giảm mạnh vào cuối giai đoạn.",
 "The number of visitors increased in 2015.": "Số lượng khách tham quan tăng vào năm 2015.",
 "Visitor numbers remained stable at 2 million.": "Số lượng khách tham quan giữ ổn định ở mức 2 triệu.",
 "The price of coffee fluctuated between $5 and $8 from 2012 to 2017.": "Giá cà phê dao động trong khoảng 5 đến 8 đô la từ năm 2012 đến 2017.",
 "Car sales peaked at 45,000 in 2019.": "Doanh số ô tô đạt đỉnh 45.000 chiếc vào năm 2019.",
 "The number of visitors levelled off at 2 million between 2017 and 2019.": "Số lượng khách tham quan chững lại ở mức 2 triệu trong giai đoạn 2017–2019.",
 "Visitor numbers grew steadily between 2014 and 2017.": "Số lượng khách tham quan tăng đều trong giai đoạn từ 2014 đến 2017.",
 "There was steady growth in visitor numbers between 2014 and 2017.": "Số lượng khách tham quan có sự tăng trưởng đều trong giai đoạn từ 2014 đến 2017.",
 "Car sales rose slightly in 2018.": "Doanh số ô tô tăng nhẹ vào năm 2018.",
 "There was a slight rise in car sales in 2018.": "Doanh số ô tô có một sự tăng nhẹ vào năm 2018.",
 "Car sales peaked at 45,000. → Car sales reached a peak of 45,000.": "Doanh số ô tô đạt đỉnh ở mức 45.000. → Doanh số ô tô đạt mức đỉnh 45.000.",
 "The number of tourists is predicted to grow more slowly after 2020.": "Số lượng khách du lịch được dự đoán sẽ tăng chậm hơn sau năm 2020.",
})
# ---------------- charts (inline SVG) ----------------
COL = ["#1f7a5c", "#E8590C", "#2f6fb3"]
def chart(title, xs, series, ymax, step, fmt=lambda v: f"{v:g}", ylab="", kind="line", w=680, h=330):
    L, R, T, B = 58, 18, 44, 66
    pw, ph = w - L - R, h - T - B
    n = len(xs)
    X = (lambda i: L + pw * (i + .5) / n)
    Y = (lambda v: T + ph * (1 - v / ymax))
    s = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(title)}" style="width:100%;height:auto;max-width:{w}px;display:block;margin:0 auto;font-family:inherit">',
         f'<text x="{w/2}" y="22" text-anchor="middle" font-size="15" font-weight="700" fill="#14231e">{html.escape(title)}</text>']
    v = 0
    while v <= ymax + 1e-9:
        y = Y(v)
        s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{w-R}" y2="{y:.1f}" stroke="#e3e9ef"/><text x="{L-8}" y="{y+4:.1f}" text-anchor="end" font-size="11.5" fill="#4b5c57">{fmt(v)}</text>')
        v += step
    if ylab: s.append(f'<text x="14" y="{T+ph/2}" transform="rotate(-90 14 {T+ph/2})" text-anchor="middle" font-size="11.5" fill="#4b5c57">{html.escape(ylab)}</text>')
    s.append(f'<line x1="{L}" y1="{T+ph}" x2="{w-R}" y2="{T+ph}" stroke="#8a9a95"/>')
    for i, x in enumerate(xs):
        s.append(f'<text x="{X(i):.1f}" y="{T+ph+18}" text-anchor="middle" font-size="12" fill="#14231e">{x}</text>')
    k = len(series)
    for j, (name, vals) in enumerate(series):
        c = COL[j]
        if kind == "bar":
            bw = pw / n * .5 / k
            for i, val in enumerate(vals):
                x0 = X(i) - bw * k / 2 + j * bw
                s.append(f'<rect x="{x0:.1f}" y="{Y(val):.1f}" width="{bw:.1f}" height="{T+ph-Y(val):.1f}" fill="{c}" rx="2"/><text x="{x0+bw/2:.1f}" y="{Y(val)-6:.1f}" text-anchor="middle" font-size="11" font-weight="600" fill="{c}">{fmt(val)}</text>')
        else:
            pts = " ".join(f"{X(i):.1f},{Y(val):.1f}" for i, val in enumerate(vals))
            dash = ' stroke-dasharray="7 5"' if j == 1 else ""
            s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.6"{dash}/>')
            for i, val in enumerate(vals):
                dy = -9
                if k == 1 and 0 < i < n - 1 and val < vals[i-1] and val < vals[i+1]: dy = 17  # low point: label below
                if k == 2:
                    other = series[1 - j][1][i]
                    dy = (-9 if val >= other else 17)
                s.append(f'<circle cx="{X(i):.1f}" cy="{Y(val):.1f}" r="4" fill="#fff" stroke="{c}" stroke-width="2.4"/><text x="{X(i):.1f}" y="{Y(val)+dy:.1f}" text-anchor="middle" font-size="11" font-weight="600" fill="{c}">{fmt(val)}</text>')
    lx = L
    for j, (name, _) in enumerate(series):
        y = h - 16
        s.append(f'<rect x="{lx}" y="{y-9}" width="22" height="4" fill="{COL[j]}" rx="2"/><text x="{lx+28}" y="{y-3}" font-size="12.5" fill="#14231e">{html.escape(name)}</text>')
        lx += 40 + 7.2 * len(name)
    s.append("</svg>")
    return '<figure style="margin:14px 0 18px;padding:12px 8px;border:1px solid #e3e9ef;border-radius:14px;background:#fff">' + "".join(s) + "</figure>"

th = lambda v: f"{v:,.0f}"
CH_LIB = chart("Books borrowed and e-books downloaded from a city library, 2015–2020", list(range(2015, 2021)),
               [("Printed books borrowed", [4000, 4500, 8000, 5000, 3000, 1000]), ("E-books downloaded", [500, 1000, 1500, 3000, 4500, 6000])],
               9000, 1500, th, "Number")
CH_MUSIC = chart("Members of the music club, ABC University, 2000–2010", list(range(2000, 2011)),
                 [("Members", [50, 40, 25, 75, 65, 55, 15, 25, 27, 29, 32])], 80, 10, ylab="Members")
CH_SPORT = chart("Members of the sports club, a London university, 2010–2016", list(range(2010, 2017)),
                 [("Members", [120, 150, 200, 260, 240, 180, 170])], 300, 50, ylab="Members")
CH_NET = chart("Time teenagers spent online each day, 2010–2015", list(range(2010, 2016)),
               [("Hours per day", [1.5, 2, 2.5, 3.5, 3.5, 3.5])], 4, 1, ylab="Hours", kind="bar")
CH_UNEMP = chart("Unemployment rate in Country A and Country B, 2012–2017", list(range(2012, 2018)),
                 [("Country A", [8, 5, 7, 6, 7, 6]), ("Country B", [4, 4, 5, 6, 8, 9])], 10, 2, lambda v: f"{v:g}%", "Unemployment rate")

CH_ELEC = chart("Electricity used in a city, 2000–2020", [2000, 2005, 2010, 2015, 2020],
                [("Electricity (million kWh)", [300, 380, 450, 520, 600])], 700, 100, ylab="Million kWh", kind="bar")
CH_INTERNET = chart("Households with internet access in Country A and Country B, 2005–2015", [2005, 2007, 2009, 2011, 2013, 2015],
                    [("Country A", [40, 50, 62, 72, 80, 88]), ("Country B", [15, 22, 30, 45, 58, 70])], 100, 20, lambda v: f"{v:g}%", "Households (%)")
CH_PARK = chart("Visitors to a national park, 2014–2022", list(range(2014, 2023)),
                [("Visitors (millions)", [1.0, 1.3, 1.7, 2.0, 2.0, 2.0, 0.6, 1.1, 1.6])], 2.5, .5, ylab="Millions")
CH_CARS = chart("Car sales in Country A, 2017–2021", list(range(2017, 2022)),
                [("Cars sold", [40000, 43000, 45000, 20000, 38000])], 50000, 10000, th, "Cars sold")
CH_PRICE = chart("Price of coffee per kilogram, 2012–2017", list(range(2012, 2018)),
                 [("Price (US$)", [5, 8, 6, 7, 5, 8])], 10, 2, lambda v: f"${v:g}", "US$")
CH_SALES = chart("Sales of Company Z, 2016–2019", list(range(2016, 2020)),
                 [("Products sold", [50000, 55000, 60000, 75000])], 80000, 20000, th, "Products sold", kind="bar")
CH_TOUR = chart("Tourists visiting Country T, 2010–2030 (* = predicted)", ["2010", "2015", "2020", "2025*", "2030*"],
                [("Tourists (millions)", [1.0, 2.0, 3.5, 4.3, 5.0])], 6, 1, ylab="Millions")
CH_RAIN = chart("Average monthly rainfall in City R", ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                [("Rainfall (mm)", [20, 30, 45, 70, 110, 150, 180, 210, 160, 90, 50, 25])], 250, 50, ylab="mm", kind="bar")
CH_TEMP = chart("Average monthly temperature in City G", ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                [("Temperature (°C)", [5, 7, 11, 15, 20, 24, 28, 27, 22, 16, 10, 6])], 30, 10, lambda v: f"{v:g}°", "°C")
CH_SUBJ = chart("Students taking three subjects at a school, 1990, 2000 and 2010", ["1990", "2000", "2010"],
                [("Maths", [120, 150, 200]), ("Science", [90, 110, 160]), ("Art", [60, 70, 95])], 250, 50, ylab="Students", kind="bar")
def grid(*figs): return "".join(figs)  # full width, one under another (side by side was too small to read)
def look(s): return f'<p class="legend"><b>Xem biểu đồ:</b> {s}</p>'

def exv(*items): return '<ul class="ex">' + "".join(f"<li>{i}{tv(i)}</li>" for i in items) + "</ul>"
def lab(s): return f" <span class='vi'>[{s}]</span>"
def para(q, a): return f"<li><b>Đề:</b> <i>{q}</i><br>→ {a}{tv(a)}</li>"
def xo2(*pairs):  # ✗/✓ with a reason label after the wrong sentence (label not part of the translation key)
    return '<ul class="ex xo">' + "".join(f'<li><span class="x">✗</span> {w}{lab(why)}<br><span class="o">✓</span> {r}{tv(r)}</li>' for w, why, r in pairs) + "</ul>"

S = []
# ---------------- A ----------------
S.append(("A", "The Structure of a Task 1 Report", "Bố cục bài Task 1", f"""
<p>Trong IELTS Writing Task 1 (Academic), <b>biểu đồ có xu hướng</b> (<i>chart with a trend</i>) là biểu đồ thể hiện số liệu <b>thay đổi theo thời gian</b>: biểu đồ đường, biểu đồ cột hoặc bảng có các mốc năm. Dù ở dạng nào, bài viết đều có cùng một bố cục bốn đoạn, dài ít nhất 150 từ và nên hoàn thành trong khoảng 20 phút.</p>
{table(["Paragraph · Đoạn", "Nội dung", "Độ dài"], [
 ["Introduction", "Viết lại đề bài bằng từ khác (<i>paraphrase</i>): biểu đồ thể hiện gì, ở đâu, trong thời gian nào", "1 câu"],
 ["Overview", "Xu hướng chính và điểm nổi bật nhất, không có số liệu", "1–2 câu"],
 ["Details 1", "Số liệu cụ thể của nhóm hoặc giai đoạn thứ nhất", "3–4 câu"],
 ["Details 2", "Số liệu cụ thể của nhóm hoặc giai đoạn thứ hai", "3–4 câu"]])}
{note("Task 1 chỉ <b>mô tả số liệu</b>: không nêu ý kiến (<i>I think</i>), không dùng <i>I / we / you</i>, không viết tắt (<i>didn't</i> → <i>did not</i>) và không giải thích nguyên nhân mà biểu đồ không cho biết.")}
{h3("The Introduction", "Câu mở bài")}
<p>Câu mở bài viết lại đề bằng cách đổi từ: <i>shows</i> → <i>illustrates / gives information about / compares</i>; <i>from … to …</i> → <i>between … and …</i>. Chọn đúng danh từ: <i>the number of</i> + danh từ đếm được số nhiều, <i>the amount of</i> + danh từ không đếm được, <i>the percentage of / the proportion of</i> + tỉ lệ phần trăm.</p>
{grid(CH_LIB, CH_ELEC, CH_INTERNET)}
{look("ba biểu đồ trên được dùng cho các ví dụ về mở bài, tổng quan và đoạn chi tiết ở phần này.")}
<ul class="ex">{para("The graph below shows the number of books borrowed from a library from 2015 to 2020.", "The line graph illustrates how many books were borrowed from a library between 2015 and 2020.")}
{para("The chart below shows the amount of electricity used in a city from 2000 to 2020.", "The bar chart gives information about how much electricity a city used between 2000 and 2020.")}
{para("The graph below shows the percentage of households with internet access in two countries from 2005 to 2015.", "The line graph compares the proportion of homes with internet access in two countries between 2005 and 2015.")}</ul>
{xo2(("The graph shows the number of electricity used in a city.", "electricity không đếm được", "The graph shows the amount of electricity used in a city."),
     ("The chart shows the amount of students who studied abroad.", "students đếm được", "The chart shows the number of students who studied abroad."),
     ("The graph shows the percentage of households had internet access.", "thừa động từ had", "The graph shows the percentage of households with internet access."))}
{h3("The Overview", "Đoạn tổng quan")}
<p>Đoạn tổng quan (<i>overview</i>) cho người đọc thấy bức tranh chung: <b>xu hướng chính</b> của từng đối tượng (tăng, giảm, ổn định, dao động) và <b>điểm nổi bật nhất</b> (cao nhất, thấp nhất, thay đổi lớn nhất). Đoạn này không có số liệu và thường bắt đầu bằng <i>Overall,</i>. Đây là phần quan trọng nhất của bài: theo tiêu chí chấm, bài không có overview rõ ràng khó đạt band 6 ở tiêu chí <i>Task Achievement</i>.</p>
{CH_PARK}
{exv("Overall, the number of books borrowed rose sharply in the first three years before falling dramatically towards the end of the period.",
     "Overall, the proportion of homes with internet access increased in both countries, and Country A had higher figures throughout the period.",
     "Overall, the number of visitors to the park rose and then levelled off, but it fell sharply towards the end of the period before partly recovering.")}
{xo2(("Overall, the chart shows many changes in the number of books.", "quá chung chung", "Overall, borrowing rose sharply at first and then fell to its lowest level."),
     ("In my opinion, fewer people borrow books because they prefer e-books.", "ý kiến và nguyên nhân", "Overall, the number of books borrowed fell to its lowest level by the end of the period."))}
<p class="pt"><b>No numbers, no dates · Không con số, không mốc thời gian.</b> Tổng quan là bức tranh từ xa: người đọc chỉ cần biết số liệu <b>đi lên hay đi xuống</b> và <b>đối tượng nào nổi bật</b>. Vì vậy đoạn này không có con số (<i>4,000, 25%</i>) và cũng không có năm cụ thể (<i>in 2017, from 2015 to 2018</i>) – những chi tiết đó để dành cho hai đoạn sau. Thay mốc thời gian bằng cách nói chung về giai đoạn:</p>
{table(["Thay vì (năm cụ thể)", "Viết trong tổng quan"], [
 ["in 2015 (năm đầu tiên)", "at the beginning of the period / at first"],
 ["in 2020 (năm cuối cùng)", "at the end of the period / by the end of the period"],
 ["from 2015 to 2017", "in the first three years / in the first half of the period"],
 ["in 2017 (năm ở giữa)", "in the middle of the period"],
 ["from 2015 to 2020 (cả biểu đồ)", "over the period / throughout the period"]])}
{xo2(("Overall, borrowing peaked in 2017 and then fell sharply.", "có năm", "Overall, borrowing peaked in the middle of the period and then fell sharply."),
     ("Overall, visitor numbers fell from 2 million to 0.6 million.", "có con số", "Overall, visitor numbers fell sharply towards the end of the period."),
     ("Overall, e-books had overtaken printed books by 2020.", "có năm", "Overall, e-books had overtaken printed books by the end of the period."),
     ("Overall, the number rose from 4,000 in 2015 to 8,000 in 2017, then fell to 1,000 in 2020.", "có cả năm và con số", "Overall, the number of books borrowed rose in the first three years and then fell sharply."))}
{note("<b>Ngoại lệ: khi thời gian chính là đối tượng được so sánh.</b> Ở biểu đồ thư viện, năm 2017 chỉ là <i>lúc</i> số liệu thay đổi, nên không cần nêu. Nhưng có những biểu đồ mà câu hỏi chính là <b>“tháng nào / năm nào cao nhất?”</b> – ví dụ lượng mưa theo 12 tháng, hay số học sinh của ba năm 1990, 2000 và 2010 đặt cạnh nhau. Khi đó tháng hoặc năm là đặc điểm nổi bật nhất của biểu đồ, nên được nêu trong tổng quan (nhưng vẫn không có con số).")}
{grid(CH_RAIN, CH_TEMP, CH_SUBJ)}
{exv("Overall, August was the wettest month, while January was the driest.",
     "Overall, July was the hottest month of the year in City G, and January was the coldest.",
     "Overall, 2010 had the highest number of students in all three subjects.")}
{h3("The Details", "Hai đoạn chi tiết")}
<p>Hai đoạn chi tiết đưa ra số liệu cụ thể để chứng minh đoạn tổng quan. Không cần nêu mọi con số: chọn các điểm chính – <b>số liệu đầu kỳ, cuối kỳ, điểm cao nhất, điểm thấp nhất và thay đổi lớn nhất</b> – rồi chia thành hai nhóm, theo giai đoạn (tăng / giảm) hoặc theo đối tượng (A / B).</p>
{look("biểu đồ thư viện và biểu đồ internet ở mục a.")}
{exv("In 2015, around 4,000 books were borrowed, and this figure rose to a peak of 8,000 in 2017.",
     "The number then dropped significantly to 5,000 in 2018 and reached a low of 1,000 in 2020.",
     "Country A started at 40% in 2005, while Country B began at only 15%.")}
"""))

# ---------------- B ----------------
S.append(("B", "Trend Language", "Ngôn ngữ mô tả xu hướng", f"""
<p>Bài Task 1 dùng một nhóm động từ, danh từ, trạng từ và giới từ cố định để mô tả xu hướng. Nắm chắc nhóm từ này giúp viết nhanh, đúng và tránh lặp từ.</p>
{h3("Trend verbs", "Động từ chỉ xu hướng")}
{table(["Xu hướng", "Động từ", "Danh từ"], [
 ["Tăng", "rise, increase, grow, climb, go up, surge (tăng vọt)", "a rise, an increase, growth"],
 ["Giảm", "fall, decrease, decline, drop, go down", "a fall, a decrease, a decline, a drop"],
 ["Ổn định", "remain stable, stay the same, level off (chững lại)", "a period of stability"],
 ["Dao động", "fluctuate", "a fluctuation"],
 ["Đạt đỉnh", "peak at, reach a peak of", "a peak"],
 ["Chạm đáy", "hit a low of, fall to a low of", "a low"]])}
<p>Khi mô tả số liệu, các động từ này là <b>nội động từ</b>: số liệu tự tăng, tự giảm, không ai "làm tăng" nó. Vì vậy không dùng thể bị động.</p>
{grid(CH_PARK, CH_CARS, CH_PRICE)}
{xo2(("The number of visitors was increased in 2015.", "bị động", "The number of visitors increased in 2015."),
     ("Car sales were fallen to 20,000 in 2020.", "bị động", "Car sales fell to 20,000 in 2020."),
     ("Visitor numbers were remained stable at 2 million.", "bị động", "Visitor numbers remained stable at 2 million."))}
{exv("The price of coffee fluctuated between $5 and $8 from 2012 to 2017.", "Car sales peaked at 45,000 in 2019.", "The number of visitors levelled off at 2 million between 2017 and 2019.")}
{h3("Adverbs and adjectives", "Trạng từ và tính từ chỉ mức độ")}
<p>Có hai cách viết cùng một ý: <b>động từ + trạng từ</b> (<i>rose sharply</i>) hoặc <b>There was a/an + tính từ + danh từ + in</b> (<i>There was a sharp rise in …</i>). Trạng từ và tính từ cho biết mức độ thay đổi.</p>
{table(["Mức độ", "Trạng từ (sau động từ)", "Tính từ (trước danh từ)"], [
 ["Lớn", "sharply, dramatically, significantly, considerably", "sharp, dramatic, significant, considerable"],
 ["Vừa phải, đều", "steadily, moderately", "steady, moderate"],
 ["Nhỏ", "slightly", "slight"],
 ["Chậm, từ từ qua nhiều năm", "gradually", "gradual"]])}
{look("biểu đồ khách tham quan công viên và doanh số ô tô ở mục a.")}
{exv("Car sales fell sharply in 2020.", "There was a sharp fall in car sales in 2020.",
     "Visitor numbers grew steadily between 2014 and 2017.", "There was steady growth in visitor numbers between 2014 and 2017.",
     "Car sales rose slightly in 2018.", "There was a slight rise in car sales in 2018.")}
{xo2(("There was a sharply rise in car sales.", "trước danh từ dùng tính từ", "There was a sharp rise in car sales."),
     ("Car sales increased sharp in 2021.", "sau động từ dùng trạng từ", "Car sales increased sharply in 2021."),
     ("There was a significant decrease of visitors in 2020.", "a decrease in + đối tượng", "There was a significant decrease in visitors in 2020."))}
{h3("Prepositions with numbers", "Giới từ đi với số liệu")}
<p>Hãy xem một ví dụ: doanh số của một công ty là <b>60.000</b> sản phẩm vào năm 2018 và <b>75.000</b> vào năm 2019. Như vậy có ba con số: <b>mức cũ</b> (60.000), <b>mức mới</b> (75.000) và <b>phần chênh lệch</b> (15.000). Tiếng Việt phân biệt chúng bằng "lên đến", "thêm", "từ"; tiếng Anh phân biệt bằng giới từ. Dùng sai giới từ, người đọc sẽ hiểu sai con số.</p>
{CH_SALES}
<p class="pt"><b>1. to = mức mới, nơi con số "đi đến"</b> – giống <i>go <b>to</b> school</i>: <i>to</i> chỉ điểm đến. <i>Sales rose to 75,000</i> nghĩa là sau khi tăng, doanh số là 75.000.</p>
<p class="pt"><b>2. by = phần chênh lệch, trả lời câu hỏi "tăng / giảm bao nhiêu?"</b> <i>Sales rose by 15,000</i> nghĩa là doanh số tăng <b>thêm</b> 15.000 – không cho biết mức mới là bao nhiêu.</p>
{exv("Sales rose <b>to</b> 75,000 in 2019.", "Sales rose <b>by</b> 15,000 in 2019.", "Sales rose <b>from</b> 60,000 <b>to</b> 75,000 in 2019.")}
{note("Đổi <i>to</i> thành <i>by</i> là đổi cả nghĩa: <i>Sales rose <b>to</b> 15,000</i> nghĩa là sau khi tăng, doanh số là 15.000 – còn thấp hơn mức cũ 60.000, nên câu này sai hoàn toàn so với biểu đồ. Trước khi viết, hãy tự hỏi: con số này là <b>mức mới</b> (to) hay <b>phần tăng thêm</b> (by)?")}
<p class="pt"><b>3. at = đứng yên tại một mức.</b> <i>to</i> và <i>by</i> đi với sự thay đổi (rise, fall). Khi chỉ nói con số <b>đang ở đâu</b> tại một thời điểm, không có chuyển động, ta dùng <i>at</i>: <i>stand at</i> (ở mức), <i>peak at</i> (đạt đỉnh ở mức), <i>remain stable at</i> (giữ nguyên ở mức).</p>
{exv("Sales stood <b>at</b> 60,000 in 2018.", "Car sales peaked <b>at</b> 45,000 in 2019.", "Visitor numbers remained stable <b>at</b> 2 million.")}
<p class="pt"><b>4. Khi dùng danh từ (a rise, a fall, a peak), con số đi với of, đối tượng đi với in.</b> Câu <i>There was a rise … in …</i> trả lời hai câu hỏi: tăng <b>bao nhiêu</b>? → <i>of</i> + con số; tăng <b>cái gì</b>? → <i>in</i> + đối tượng. Như vậy <i>rose <b>by</b> 15,000</i> (động từ) chuyển thành <i>a rise <b>of</b> 15,000</i> (danh từ).</p>
{exv("Sales rose <b>by</b> 15,000. → There was a rise <b>of</b> 15,000 <b>in</b> sales.", "Car sales peaked at 45,000. → Car sales reached a peak <b>of</b> 45,000.", "There was a sharp fall <b>in</b> the number of visitors <b>in</b> 2020.")}
<p>Trong câu cuối có hai chữ <i>in</i> với hai nhiệm vụ khác nhau: <i>a fall <b>in</b> the number of visitors</i> (giảm cái gì) và <i><b>in</b> 2020</i> (giảm khi nào, vì trước năm luôn dùng <i>in</i>).</p>
{h3("Tenses", "Thì của động từ")}
<p>Thì phụ thuộc vào mốc thời gian trên biểu đồ: các năm đã qua dùng <b>quá khứ đơn</b>; số liệu dự đoán cho tương lai dùng <b>is expected / predicted / projected to + động từ nguyên mẫu</b>. Nếu biểu đồ có cả quá khứ và tương lai, bài viết dùng cả hai.</p>
{CH_TOUR}
{exv("The number of tourists rose sharply between 2010 and 2020.", "The number of tourists is expected to reach 5 million by 2030.", "The number of tourists is predicted to grow more slowly after 2020.")}
"""))

# ---------------- C ----------------
MB = ["In 2000, the music club had 50 members.", "In 2001, the number went down to 40.", "In 2002, it fell to 25.", "In 2003, the number went up to 75.",
      "In 2004, it decreased to 65.", "In 2005, the figure dropped to 55.", "In 2006, it fell to 15.", "In 2007, the number increased to 25.",
      "In 2008, it rose to 27.", "In 2009, it went up to 29.", "In 2010, it reached 32."]
MI = ["In 2000, the music club had 50 members.", "<b>After that</b>, in 2001, the number went down to 40.", "<b>In the following year</b>, it fell further to 25.",
      "<b>However</b>, in 2003, the number rose sharply to 75, its highest point.", "<b>Then</b>, in 2004, it decreased to 65.", "<b>One year later</b>, the figure dropped to 55.",
      "In 2006, there was a dramatic fall to 15, the lowest point.", "<b>After this</b>, the number increased to 25 in 2007.", "<b>In the next year</b>, it rose slightly to 27.",
      "<b>Then</b>, in 2009, it went up again to 29.", "<b>Finally</b>, in 2010, the number reached 32."]
MODEL = [("Introduction", "The line graph compares the number of printed books borrowed and the number of e-books downloaded from a city library between 2015 and 2020.",
          "Biểu đồ đường so sánh số sách in được mượn và số sách điện tử được tải xuống từ một thư viện thành phố trong giai đoạn từ 2015 đến 2020."),
         ("Overview", "Overall, borrowing of printed books rose sharply at first but then fell dramatically, while e-book downloads increased steadily throughout the period. By the end of the period, e-books had become far more popular than printed books.",
          "Nhìn chung, lượng sách in được mượn tăng mạnh lúc đầu nhưng sau đó giảm mạnh, trong khi lượt tải sách điện tử tăng đều trong suốt giai đoạn. Đến cuối giai đoạn, sách điện tử đã phổ biến hơn nhiều so với sách in."),
         ("Details 1", "In 2015, around 4,000 printed books were borrowed. This figure rose slightly to 4,500 in 2016 before surging to a peak of 8,000 in 2017. However, it dropped significantly to 5,000 in 2018 and continued to fall, reaching a low of only 1,000 in 2020.",
          "Năm 2015, khoảng 4.000 cuốn sách in được mượn. Con số này tăng nhẹ lên 4.500 vào năm 2016 trước khi tăng vọt lên mức đỉnh 8.000 vào năm 2017. Tuy nhiên, nó giảm đáng kể xuống 5.000 vào năm 2018 và tiếp tục giảm, chạm mức thấp chỉ 1.000 vào năm 2020."),
         ("Details 2", "By contrast, only 500 e-books were downloaded in 2015. The number doubled to 1,000 in 2016 and then increased steadily, reaching 3,000 in 2018. E-book downloads continued to grow over the final two years, ending the period at 6,000, six times the figure for printed books.",
          "Ngược lại, chỉ có 500 cuốn sách điện tử được tải xuống vào năm 2015. Con số này tăng gấp đôi lên 1.000 vào năm 2016 rồi tăng đều, đạt 3.000 vào năm 2018. Lượt tải sách điện tử tiếp tục tăng trong hai năm cuối, kết thúc giai đoạn ở mức 6.000, gấp sáu lần số sách in.")]
for _, en, vn in MODEL: VI[en] = vn
NW = sum(len(en.split()) for _, en, _ in MODEL)
S.append(("C", "Writing the Details", "Viết đoạn chi tiết", f"""
<p>Học viên thường viết đoạn chi tiết thành một chuỗi câu ngắn giống nhau (<i>In 2001… In 2002… In 2003…</i>). Đoạn văn mạch lạc hơn khi dùng <b>từ nối thời gian</b>, <b>thay đổi động từ</b> và <b>nối các câu ngắn</b> lại với nhau.</p>
{h3("From basic to improved sentences", "Từ câu đơn giản đến câu hoàn chỉnh")}
{CH_MUSIC}
{table(["Basic · Câu đơn giản", "Improved · Câu hoàn chỉnh"], [[b, i] for b, i in zip(MB, MI)])}
<div class="box">After that, · Then, · In the following year, · One year later, · However, (đổi chiều) · Finally, (cuối kỳ)</div>
{h3("Combining sentences", "Nối câu")}
<p>Nối hai câu ngắn bằng <b>before + V-ing</b> (thay đổi tiếp theo), <b>, reaching / hitting + số liệu</b> (kết quả của thay đổi) hoặc <b>, which was + the highest / lowest point</b> (điểm nổi bật).</p>
{exv("Membership fell from 50 to 25 between 2000 and 2002 before rising sharply to 75 in 2003.",
     "The number then declined for three years, reaching a low of 15 in 2006.",
     "In 2003, membership rose to 75, which was the highest point in the period.")}
{h3("A model answer", "Bài mẫu")}
<p><b>Đề:</b> <i>The graph below shows the number of printed books borrowed and e-books downloaded from a city library from 2015 to 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></p>
{CH_LIB}
{"".join(f'<p><span class="cl {"ind" if k == "Overview" else "dep" if k.startswith("Details") else ""}"><b>{k}</b></span> {en}{tv(en)}</p>' for k, en, _ in MODEL)}
<p class="legend">{NW} words · tổng quan không có số liệu; mỗi đoạn chi tiết mô tả một đối tượng và chỉ chọn các số liệu chính.</p>
"""))

# ---------------- PRACTICE ----------------
E1 = [  # data, sentence, correct, wrong x3, why
 ("Car sales: 45,000 (2019) → 20,000 (2020).", "Car sales ______ in 2020.", "fell sharply", "rose sharply", "fell slightly", "remained stable", "Giảm hơn một nửa: thay đổi lớn."),
 ("Cinema visitors: 1.20 million (2017) → 1.23 million (2018).", "The number of cinema visitors ______ in 2018.", "rose slightly", "rose dramatically", "fell slightly", "fluctuated", "Chỉ tăng 0,03 triệu: thay đổi nhỏ."),
 ("Unemployment rate: 9% (2015) → 5% (2016).", "The unemployment rate ______ in 2016.", "fell sharply", "rose sharply", "fell slightly", "levelled off", "Giảm gần một nửa trong một năm."),
 ("Students: 800, 860, 920, 980, 1,040 (2016–2020).", "Student numbers ______ between 2016 and 2020.", "increased steadily", "increased dramatically", "fluctuated", "decreased steadily", "Mỗi năm tăng đều 60."),
 ("Ticket price: $15 every year (2015–2020).", "The ticket price ______ at $15.", "remained stable", "rose slightly", "peaked", "fell gradually", "Không thay đổi."),
 ("House prices: $250,000 (2008) → $180,000 (2009).", "House prices ______ in 2009.", "dropped dramatically", "rose dramatically", "dropped slightly", "stayed the same", "Giảm 70.000 đô la trong một năm."),
 ("Rainfall: 120 mm (June) → 118 mm (July).", "Rainfall ______ in July.", "went down slightly", "went down sharply", "went up slightly", "peaked", "Chỉ giảm 2 mm."),
 ("Newspaper sales: 500,000 → 470,000 → 440,000 → 410,000 → 380,000 → 350,000 (2005–2010).", "Newspaper sales ______ between 2005 and 2010.", "declined steadily", "rose steadily", "remained unchanged", "fluctuated wildly", "Mỗi năm giảm đều 30.000."),
 ("Tourists: 2 million (2010) → 5 million (2020).", "The number of tourists ______ over the decade.", "grew significantly", "grew slightly", "fell significantly", "remained stable", "Tăng hơn gấp đôi."),
 ("Temperature: 25°C, 31°C, 24°C, 30°C, 26°C (Monday–Friday).", "The temperature ______ during the week.", "fluctuated", "rose steadily", "fell steadily", "remained unchanged", "Lên xuống liên tục."),
 ("Hospital beds: 5,010, 4,990, 5,000, 5,005 (2017–2020).", "The number of hospital beds ______ at around 5,000.", "remained stable", "increased sharply", "fell dramatically", "peaked", "Gần như không đổi."),
 ("Online shoppers: 40% (2018) → 41% (2019).", "The percentage of online shoppers ______ in 2019.", "rose slightly", "rose sharply", "fell slightly", "fluctuated wildly", "Chỉ tăng 1%."),
 ("Members: 25 (2002) → 75 (2003).", "Membership ______ in 2003.", "rose sharply", "rose slightly", "fell sharply", "fluctuated", "Tăng gấp ba trong một năm."),
 ("Factory output: 900 units (2020) → 300 units (2021).", "Factory output ______ in 2021.", "fell dramatically", "rose dramatically", "fell slightly", "remained stable", "Giảm hai phần ba."),
 ("Mobile users: 40, 45, 50, 55, 60 million (2016–2020).", "The number of mobile users ______ to 60 million.", "increased gradually", "increased dramatically", "decreased gradually", "stayed the same", "Tăng từ từ, mỗi năm 5 triệu."),
 ("Energy use: 400, 424, 448, 472, 496, 520 units (2010–2015).", "Energy use ______ between 2010 and 2015.", "went up steadily", "went down steadily", "remained unchanged", "fluctuated", "Mỗi năm tăng đều 24 đơn vị."),
 ("Sales: 60,000 (2016), 90,000 (2017), 70,000 (2018).", "Sales ______ in 2017.", "peaked at 90,000", "hit a low of 90,000", "remained stable at 90,000", "fell to 90,000", "90.000 là mức cao nhất."),
 ("Profits: $5 million (2010), $2 million (2011), $4 million (2012).", "Profits ______ in 2011.", "hit a low of $2 million", "peaked at $2 million", "rose to $2 million", "remained stable at $2 million", "2 triệu là mức thấp nhất."),
 ("Oil production: 3.2, 3.6, 4.0 million barrels (2014–2016).", "Oil production ______ 4 million barrels in 2016.", "reached", "fell to", "dropped by", "remained stable at", "Tăng dần và đạt 4 triệu."),
 ("Sales: 20,000, 35,000, 50,000, 51,000, 50,000, 51,000 (2015–2020).", "After rising sharply until 2017, sales ______ at around 50,000.", "levelled off", "rose dramatically", "fell sharply", "fluctuated wildly", "Sau khi tăng mạnh, doanh số chững lại quanh 50.000."),
]
E2 = [
 ("Sales rose from 60,000 ______ 75,000.", "to", "by", "at", "of", "to = mức đạt được."),
 ("Sales rose ______ 15,000, from 60,000 to 75,000.", "by", "to", "at", "in", "by = mức chênh lệch."),
 ("In 2018, sales stood ______ 60,000.", "at", "to", "by", "of", "stand at + mức tại một thời điểm."),
 ("There was a rise ______ 15,000 in sales.", "of", "by", "at", "to", "a rise of + con số."),
 ("There was a sharp rise ______ car sales in 2021.", "in", "of", "at", "by", "a rise in + đối tượng."),
 ("Membership peaked ______ 75 in 2003.", "at", "of", "to", "by", "peak at + con số."),
 ("Membership reached a peak ______ 75 in 2003.", "of", "at", "by", "to", "a peak of + con số."),
 ("The unemployment rate fell from 9% ______ 5% in 2016.", "to", "by", "at", "of", "from … to …"),
 ("The unemployment rate fell ______ four percentage points in 2016, from 9% to 5%.", "by", "to", "at", "of", "by = mức chênh lệch."),
 ("The figure remained stable ______ 30% for two years.", "at", "by", "to", "of", "remain stable at + con số."),
 ("Profits hit a low ______ $2 million in 2011.", "of", "at", "by", "in", "a low of + con số."),
 ("Ticket prices rose slightly ______ 2019.", "in", "at", "of", "by", "in + năm."),
 ("House prices dropped ______ $70,000, from $250,000 to $180,000.", "by", "to", "at", "of", "by = mức chênh lệch."),
 ("There was a decrease ______ 20% in the number of visitors.", "of", "in", "by", "at", "a decrease of + con số."),
 ("There was a decrease ______ the number of visitors in 2020.", "in", "of", "at", "by", "a decrease in + đối tượng."),
 ("The number of tourists is expected to reach 5 million ______ 2030.", "by", "at", "of", "from", "by + năm = chậm nhất là vào năm đó."),
 ("Internet usage went up steadily ______ 70% in 2015.", "to", "at", "of", "by", "go up to = tăng lên đến mức."),
 ("The population grew ______ 8 million to 10 million between 2005 and 2015.", "from", "by", "at", "of", "from … to …"),
 ("In 2006, membership fell ______ 40, leaving only 15 members.", "by", "at", "of", "in", "Giảm 40 người: by = mức chênh lệch."),
 ("The proportion of homes with internet access rose ______ 40% in 2005 to 85% in 2015.", "from", "by", "at", "of", "from … to …"),
]
E3 = [
 ("The number of visitors increased in 2018.", "The number of visitors was increased in 2018.", "The number of visitors increasing in 2018.", "The number of visitors has increase in 2018.", "increase mô tả số liệu là nội động từ, chia quá khứ đơn."),
 ("There was a sharp rise in car sales.", "There was a sharply rise in car sales.", "There was a sharp rise of car sales.", "There were a sharp rise in car sales.", "a + tính từ + rise + in + đối tượng; chủ ngữ số ít → was."),
 ("Car sales fell sharply in 2020.", "Car sales fell sharp in 2020.", "Car sales were fallen sharply in 2020.", "Car sales fallen sharply in 2020.", "fell + trạng từ sharply; không bị động."),
 ("The figure remained stable at 30%.", "The figure was remained stable at 30%.", "The figure remained stably at 30%.", "The figure remained stable in 30%.", "remain stable at + con số."),
 ("Membership peaked at 75 in 2003.", "Membership peaked to 75 in 2003.", "Membership was peaked at 75 in 2003.", "Membership peak at 75 in 2003.", "peak at + con số, quá khứ đơn."),
 ("The graph shows the amount of electricity used in a city.", "The graph shows the number of electricity used in a city.", "The graph shows the amount of electricities used in a city.", "The graph show the amount of electricity used in a city.", "electricity không đếm được → the amount of; chủ ngữ số ít → shows."),
 ("The chart shows the number of students who studied abroad.", "The chart shows the amount of students who studied abroad.", "The chart shows the number of student who studied abroad.", "The chart shows a number of students who studied abroad.", "the number of + danh từ đếm được số nhiều; a number of = một vài."),
 ("There was a slight decrease in the unemployment rate.", "There was a slightly decrease in the unemployment rate.", "There was a slight decrease of the unemployment rate.", "There was slight decrease in the unemployment rate.", "a + tính từ + decrease + in."),
 ("The population grew steadily between 2010 and 2015.", "The population grew steady between 2010 and 2015.", "The population was grown steadily between 2010 and 2015.", "The population grew steadily between 2010 to 2015.", "between … and …; động từ + trạng từ."),
 ("The number of tourists is expected to reach 5 million by 2030.", "The number of tourists is expected to reached 5 million by 2030.", "The number of tourists expects to reach 5 million by 2030.", "The number of tourists is expected reaching 5 million by 2030.", "is expected to + động từ nguyên mẫu."),
 ("Overall, the number of books borrowed fell over the period.", "Overall, I think the number of books borrowed fell over the period.", "Overall, the number of books borrowed didn't rise over the period.", "Overall, the number of book borrowed fell over the period.", "Không nêu ý kiến, không viết tắt; the number of + danh từ số nhiều."),
 ("Sales rose by 15,000, from 60,000 to 75,000.", "Sales rose to 15,000, from 60,000 to 75,000.", "Sales rose at 15,000, from 60,000 to 75,000.", "Sales rose of 15,000, from 60,000 to 75,000.", "by = mức chênh lệch."),
 ("There was a rise of 15,000 in sales.", "There was a rise by 15,000 in sales.", "There was a rise of 15,000 of sales.", "There was a rise at 15,000 in sales.", "a rise of + con số + in + đối tượng."),
 ("In 2018, sales stood at 60,000.", "In 2018, sales stood on 60,000.", "In 2018, sales were stood at 60,000.", "In 2018, sales stand at 60,000.", "stand at; năm đã qua → quá khứ đơn."),
 ("The figure fluctuated between 5% and 7%.", "The figure fluctuate between 5% and 7%.", "The figure was fluctuated between 5% and 7%.", "The figure fluctuated from 5% and 7%.", "fluctuate between … and …, quá khứ đơn."),
 ("Membership fell from 50 to 25 before rising sharply to 75.", "Membership fell from 50 to 25 before rise sharply to 75.", "Membership fell from 50 to 25 before rose sharply to 75.", "Membership fell from 50 to 25 before to rise sharply to 75.", "before + V-ing."),
 ("The number declined for three years, reaching a low of 15 in 2006.", "The number declined for three years, reached a low of 15 in 2006.", "The number declined for three years, reach a low of 15 in 2006.", "The number declined for three years, to reaching a low of 15 in 2006.", ", reaching + số liệu = kết quả của thay đổi."),
 ("In 2003, membership rose to 75, which was the highest point.", "In 2003, membership rose to 75, that was the highest point.", "In 2003, membership rose to 75, which were the highest point.", "In 2003, membership rose to 75, what was the highest point.", "Sau dấu phẩy dùng which, không dùng that."),
 ("Oil consumption is predicted to fall slightly after 2025.", "Oil consumption is predicted to falling slightly after 2025.", "Oil consumption predicts to fall slightly after 2025.", "Oil consumption is predicted fall slightly after 2025.", "is predicted to + động từ nguyên mẫu."),
 ("The number of e-books downloaded doubled between 2015 and 2016.", "The number of e-books downloaded was doubled between 2015 and 2016.", "The number of e-books downloaded doubled between 2015 to 2016.", "The amount of e-books downloaded doubled between 2015 and 2016.", "double là nội động từ; between … and …; e-books đếm được."),
]
E4 = [  # data, good overview, too detailed, cause/opinion, wrong trend
 ("Bus users: 30,000 (2000) → 60,000 (2020), rising every year. Car users: 80,000 (2000) → 50,000 (2020), falling every year.",
  "Overall, the number of bus users rose steadily, while the number of car users fell, and buses had overtaken cars by the end of the period.",
  "Overall, bus users rose from 30,000 to 60,000, while car users fell from 80,000 to 50,000.",
  "Overall, more people took the bus because petrol became too expensive.",
  "Overall, both bus users and car users increased over the period."),
 ("Printed books borrowed: 4,000 (2015) → peak of 8,000 (2017) → 1,000 (2020). E-books downloaded: 500 (2015) → 6,000 (2020), rising every year.",
  "Overall, borrowing of printed books rose and then fell sharply, while e-book downloads increased steadily and overtook printed books.",
  "Overall, printed books rose from 4,000 to 8,000 in 2017, and e-books rose from 500 to 6,000.",
  "Overall, people prefer e-books because they are cheaper and more convenient.",
  "Overall, both printed books and e-books became more popular over the period."),
 ("Coffee sales: 200 → 350 cups a day (2010–2020), rising steadily. Tea sales: 300 cups a day every year.",
  "Overall, coffee sales rose steadily, while tea sales remained stable, so coffee overtook tea during the period.",
  "Overall, coffee sales rose from 200 to 350 cups a day, and tea sales stayed at 300 cups.",
  "Overall, young people drink more coffee because they need energy for work.",
  "Overall, tea was more popular than coffee throughout the period."),
 ("Unemployment rate: 8% (2012), then between 5% and 7% every year, 6% (2017).",
  "Overall, the unemployment rate fluctuated during the period but was lower at the end than at the beginning.",
  "Overall, the rate was 8% in 2012, 5% in 2013, 7% in 2014 and 6% in 2017.",
  "Overall, unemployment changed because the economy was unstable.",
  "Overall, the unemployment rate rose steadily throughout the period."),
 ("Daily internet use – teenagers: 1 hour (2010) → 4 hours (2015). Adults: 2 hours (2010) → 3 hours (2015).",
  "Overall, both groups spent more time online, and teenagers overtook adults by the end of the period.",
  "Overall, teenagers' use rose from 1 to 4 hours, while adults' use rose from 2 to 3 hours.",
  "Overall, teenagers spend too much time online, which is bad for their health.",
  "Overall, adults spent more time online than teenagers throughout the period."),
 ("Visitors to Museum X: 50,000 → 20,000 (2000–2020), falling steadily. Museum Y: 30,000 → 70,000 (2000–2020), rising steadily.",
  "Overall, Museum X lost visitors while Museum Y gained them, and Y became the more popular museum.",
  "Overall, Museum X fell from 50,000 to 20,000 visitors, while Museum Y rose from 30,000 to 70,000.",
  "Overall, Museum Y has more interesting exhibitions, so more people visit it.",
  "Overall, both museums attracted more visitors over the period."),
 ("Rice production: 10 → 18 million tonnes (2000–2020), rising steadily. Wheat production: 5 million tonnes every year.",
  "Overall, rice production increased steadily, while wheat production remained unchanged, and rice was the main crop throughout the period.",
  "Overall, rice production rose from 10 to 18 million tonnes, and wheat stayed at 5 million tonnes.",
  "Overall, farmers grew more rice because people eat more rice than bread.",
  "Overall, wheat production rose faster than rice production."),
 ("Households with a car: 40% (1990) → 75% (2020). Households with a bicycle: 60% (1990) → 30% (2020).",
  "Overall, car ownership rose while bicycle ownership fell, and cars replaced bicycles as the more common vehicle.",
  "Overall, car ownership went from 40% to 75%, and bicycle ownership went from 60% to 30%.",
  "Overall, people bought cars because they became richer.",
  "Overall, bicycles were more common than cars throughout the period."),
 ("Average house price: $100,000 (2000) → peak of $250,000 (2008) → $180,000 (2012).",
  "Overall, house prices rose sharply for most of the period and then fell, but they ended the period higher than at the start.",
  "Overall, house prices rose from $100,000 to $250,000 in 2008 and then fell to $180,000 in 2012.",
  "Overall, house prices fell after 2008 because of the global financial crisis.",
  "Overall, house prices rose steadily throughout the period."),
 ("Mobile phone users: 10 million (2000) → 90 million (2020). Landline users: 30 million (2000) → 5 million (2020).",
  "Overall, mobile phone use grew dramatically, while landline use declined, and mobile phones overtook landlines.",
  "Overall, mobile users rose from 10 to 90 million, and landline users fell from 30 to 5 million.",
  "Overall, mobile phones are more useful than landlines, so everyone should have one.",
  "Overall, landlines remained more popular than mobile phones."),
 ("Electricity from coal: 70% (2000) → 40% (2020). Electricity from solar power: 2% (2000) → 25% (2020).",
  "Overall, the share of electricity from coal fell, while solar power grew significantly, although coal remained the larger source.",
  "Overall, coal fell from 70% to 40%, and solar power rose from 2% to 25%.",
  "Overall, the country used less coal because people care more about the environment.",
  "Overall, solar power became the largest source of electricity by 2020."),
 ("International students at a university: 2,000 (2010) → 5,000 (2015) → 3,000 (2020).",
  "Overall, the number of international students rose sharply in the first half of the period and then fell, but it remained higher than at the beginning.",
  "Overall, the number rose from 2,000 in 2010 to 5,000 in 2015 and fell to 3,000 in 2020.",
  "Overall, fewer students came after 2015 because tuition fees were too high.",
  "Overall, the number of international students fell steadily over the period."),
 ("Monthly rainfall in City E: lowest in January (20 mm), rising to a peak in August (300 mm), then falling.",
  "Overall, rainfall was much higher in the summer months, peaking in August, and lowest in January.",
  "Overall, rainfall was 20 mm in January and 300 mm in August.",
  "Overall, summer is not a good time to visit City E.",
  "Overall, rainfall remained stable throughout the year."),
 ("Cinema tickets sold: 5 million (2015), about 5 million every year until 2019, 1 million (2020).",
  "Overall, ticket sales were stable for most of the period before a dramatic fall in the final year.",
  "Overall, ticket sales stayed at about 5 million until 2019 and then fell to 1 million in 2020.",
  "Overall, cinemas lost customers because people preferred watching films at home.",
  "Overall, ticket sales rose steadily throughout the period."),
 ("Recycling rate in Town F: 10% (2005) → 45% (2020), rising every year.",
  "Overall, the proportion of waste recycled in Town F rose steadily over the period.",
  "Overall, the recycling rate went from 10% in 2005 to 45% in 2020.",
  "Overall, Town F should recycle even more waste in the future.",
  "Overall, the recycling rate in Town F fluctuated over the period."),
 ("Share of the workforce – women: 35% (1980) → 48% (2020). Men: 65% (1980) → 52% (2020).",
  "Overall, the gap between men and women in the workforce narrowed significantly, although men still made up the majority.",
  "Overall, women rose from 35% to 48%, while men fell from 65% to 52%.",
  "Overall, more women worked because they wanted to be independent.",
  "Overall, women made up the majority of the workforce by 2020."),
 ("Average temperature in City G: 10°C (January) → 30°C (July) → 12°C (December).",
  "Overall, temperatures rose in the first half of the year, peaked in July and then fell.",
  "Overall, the temperature was 10°C in January, 30°C in July and 12°C in December.",
  "Overall, July is the best month for a beach holiday in City G.",
  "Overall, temperatures fell steadily throughout the year."),
 ("Oil price per barrel: $40 (2000) → $100 (2010) → $60 (2020), with many rises and falls.",
  "Overall, the oil price fluctuated considerably but was higher at the end of the period than at the beginning.",
  "Overall, the price went from $40 in 2000 to $100 in 2010 and $60 in 2020.",
  "Overall, oil prices changed because of wars and political problems.",
  "Overall, the oil price was lower in 2020 than in 2000."),
 ("Online sales as a share of all retail sales: 5% (2010) → 30% (2025, predicted).",
  "Overall, the share of online sales is expected to rise significantly over the period.",
  "Overall, online sales made up 5% in 2010 and are expected to reach 30% in 2025.",
  "Overall, online shopping is more convenient, so traditional shops will close.",
  "Overall, the share of online sales is expected to fall over the period."),
 ("Population of Town H: 50,000 (2000) → 52,000 (2020). Population of Town I: 20,000 (2000) → 60,000 (2020).",
  "Overall, the population of Town I grew dramatically and overtook that of Town H, which hardly changed.",
  "Overall, Town H grew from 50,000 to 52,000, and Town I grew from 20,000 to 60,000.",
  "Overall, people moved to Town I because it had more jobs.",
  "Overall, Town H was larger than Town I throughout the period."),
]
EX = [
 ("Exercise 1", "Xem biểu đồ và chọn cách mô tả đúng.", [(s, [c, w1, w2, w3], why) for d, s, c, w1, w2, w3, why in E1]),
 ("Exercise 2", "Chọn giới từ đúng.", [(s, [c, w1, w2, w3], why) for s, c, w1, w2, w3, why in E2]),
 ("Exercise 3", "Chọn câu đúng.", [("", [c, w1, w2, w3], why) for c, w1, w2, w3, why in E3]),
 ("Exercise 4", "Xem biểu đồ và chọn câu tổng quan (overview) tốt nhất.",
  [("", [g, det, cau, wr], "Câu đúng nêu xu hướng chính và điểm nổi bật, không có con số hay năm cụ thể. Các câu còn lại liệt kê số liệu, nêu ý kiến hoặc nguyên nhân không có trong biểu đồ, hoặc mô tả sai xu hướng.") for d, g, det, cau, wr in E4]),
]
GAPS = ("Exercise 5", "Hoàn thành hai bài mô tả biểu đồ bằng các từ trong khung. Mỗi từ dùng một lần.", [
 (["before", "between", "however", "illustrates", "of", "overall", "reaching", "rose", "sharply", "slightly"],
  CH_SPORT + "The line graph [[illustrates]] the number of members of a university sports club [[between]] 2010 and 2016. [[Overall]], membership rose sharply in the first four years [[before]] falling towards the end of the period. "
  "In 2010, the club had 120 members. This figure [[rose]] to 150 in 2011 and continued to grow, [[reaching]] a peak [[of]] 260 in 2013. [[However]], membership dropped [[slightly]] to 240 in 2014. It then fell [[sharply]] to 180 in 2015 and ended the period at 170."),
 (["at", "gives", "in", "increased", "levelled", "remained", "significant", "steadily", "to", "which"],
  CH_NET + "The bar chart [[gives]] information about how many hours teenagers spent online each day from 2010 [[to]] 2015. Overall, daily internet use [[increased]] over the period and [[levelled]] off in the final three years. "
  "In 2010, teenagers spent 1.5 hours online a day. The figure went up [[steadily]] by half an hour a year, to 2.5 hours in 2012. There was then a [[significant]] rise [[in]] 2013, when usage reached 3.5 hours. After that, it [[remained]] stable [[at]] 3.5 hours, [[which]] was the highest figure in the period."),
])
Q6 = ["Car sales, Country A: 45,000 (2019) → 20,000 (2020)",
      "Price of a cinema ticket: $10 (2015) → $10.50 (2016)",
      "Students at a school: 800 (2016) → 1,040 (2020), rising every year",
      "Unemployment rate: 6% every year (2015–2018)",
      "Visitors to a zoo: 30,000 (2010) → peak of 55,000 (2014) → 40,000 (2018)",
      "Homes with solar panels: 5% (2010) → 20% (2020)",
      "Profits of a company: $5 million (2010) → $2 million (2011), the lowest point",
      "Bus passengers: 2 million (2018) → 2.1 million (2019)",
      "Average house price: $150,000 (2000) → $300,000 (2010)",
      "Number of tourists: 3 million (2020) → 5 million (2030, predicted)",
      "Temperature: 25°C → 31°C → 24°C → 30°C (Monday–Thursday)",
      "Coffee sales: 200 → 350 cups a day (2010–2020)",
      "Adults who read a newspaper: 60% (2000) → 15% (2020)",
      "Rice exports: 4 million tonnes (2015) → 4 million tonnes (2016)",
      "Electric cars sold: 1,000 (2018) → 10,000 (2022)",
      "Members of a club: 50 (2000) → 25 (2002) → 75 (2003)",
      "Water use per person: 150 litres (2010) → 120 litres (2020), falling slowly",
      "Online shoppers: 40% (2018) → 41% (2019)",
      "Oil price per barrel: $40 (2000) → $100 (2010) → $60 (2020)",
      "Mobile phone users: 10 million (2000) → 90 million (2020)"]

# the figures of Exercises 1, 4 and 6 as charts (same numbers as the notes above)
from minichart import mini, data_text
def Y(a, b): return [str(y) for y in range(a, b + 1)]
def one(kind, title, unit, xs, vs): return (kind, title, unit, [str(x) for x in xs], [("", vs)])
def two(kind, title, unit, xs, a, va, b, vb): return (kind, title, unit, [str(x) for x in xs], [(a, va), (b, vb)])
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
C1 = [
 one("bar", "Car sales", "cars", [2019, 2020], [45000, 20000]),
 one("hbar", "Cinema visitors", "million", [2017, 2018], [1.20, 1.23]),
 one("line", "Unemployment rate", "%", [2015, 2016], [9, 5]),
 one("area", "Students", "students", Y(2016, 2020), [800, 860, 920, 980, 1040]),
 one("table", "Ticket price", "US dollars", Y(2015, 2020), [15] * 6),
 one("hbar", "House prices", "US dollars", [2008, 2009], [250000, 180000]),
 one("bar", "Rainfall", "mm", ["June", "July"], [120, 118]),
 one("hbar", "Newspaper sales", "copies", Y(2005, 2010), [500000, 470000, 440000, 410000, 380000, 350000]),
 one("bar", "Tourists", "million", [2010, 2020], [2, 5]),
 one("line", "Temperature", "°C", DAYS, [25, 31, 24, 30, 26]),
 one("table", "Hospital beds", "beds", Y(2017, 2020), [5010, 4990, 5000, 5005]),
 one("donut", "Online shoppers", "percentage", [2018, 2019], [40, 41]),
 one("bar", "Members", "people", [2002, 2003], [25, 75]),
 one("hbar", "Factory output", "units", [2020, 2021], [900, 300]),
 one("area", "Mobile users", "million", Y(2016, 2020), [40, 45, 50, 55, 60]),
 one("bar", "Energy use", "units", Y(2010, 2015), [400, 424, 448, 472, 496, 520]),
 one("line", "Sales", "units", [2016, 2017, 2018], [60000, 90000, 70000]),
 one("bar", "Profits", "$ million", [2010, 2011, 2012], [5, 2, 4]),
 one("area", "Oil production", "million barrels", [2014, 2015, 2016], [3.2, 3.6, 4.0]),
 one("line", "Sales", "units", Y(2015, 2020), [20000, 35000, 50000, 51000, 50000, 51000]),
]
C4 = [
 two("line", "Bus and car users", "thousand", [2000, 2005, 2010, 2015, 2020], "Bus", [30, 38, 45, 52, 60], "Car", [80, 72, 65, 58, 50]),
 two("bar", "Library borrowing", "books", Y(2015, 2020), "Printed", [4000, 6000, 8000, 5000, 2500, 1000], "E-books", [500, 1500, 2500, 3500, 4800, 6000]),
 two("table", "Drink sales", "cups a day", [2010, 2013, 2015, 2018, 2020], "Coffee", [200, 240, 275, 310, 350], "Tea", [300] * 5),
 one("line", "Unemployment rate", "%", Y(2012, 2017), [8, 5, 7, 5.5, 6.5, 6]),
 two("line", "Daily internet use", "hours", Y(2010, 2015), "Teenagers", [1, 1.5, 2, 2.5, 3.5, 4], "Adults", [2, 2.2, 2.4, 2.6, 2.8, 3]),
 two("bar", "Museum visitors", "thousand", [2000, 2005, 2010, 2015, 2020], "Museum X", [50, 42, 35, 27, 20], "Museum Y", [30, 40, 50, 60, 70]),
 two("area", "Crop production", "million tonnes", [2000, 2005, 2010, 2015, 2020], "Rice", [10, 12, 14, 16, 18], "Wheat", [5] * 5),
 two("bar", "Households with…", "%", [1990, 2000, 2010, 2020], "A car", [40, 52, 64, 75], "A bicycle", [60, 50, 40, 30]),
 one("area", "Average house price", "US dollars", [2000, 2002, 2005, 2008, 2010, 2012], [100000, 150000, 200000, 250000, 210000, 180000]),
 two("line", "Phone users", "million", [2000, 2005, 2010, 2015, 2020], "Mobile", [10, 35, 60, 75, 90], "Landline", [30, 24, 18, 11, 5]),
 two("table", "Sources of electricity", "%", [2000, 2005, 2010, 2015, 2020], "Coal", [70, 62, 55, 48, 40], "Solar", [2, 7, 12, 18, 25]),
 one("bar", "International students", "students", [2010, 2012, 2015, 2017, 2020], [2000, 3400, 5000, 4000, 3000]),
 one("bar", "Monthly rainfall, City E", "mm", MONTHS, [20, 35, 60, 100, 160, 220, 270, 300, 220, 140, 70, 35]),
 one("line", "Cinema tickets sold", "million", Y(2015, 2020), [5, 5.1, 4.9, 5, 5, 1]),
 one("donut", "Waste recycled in Town F", "percentage", [2005, 2010, 2015, 2020], [10, 20, 31, 45]),
 two("bar", "Share of the workforce", "%", [1980, 1990, 2000, 2010, 2020], "Women", [35, 39, 42, 45, 48], "Men", [65, 61, 58, 55, 52]),
 one("area", "Temperature, City G", "°C", ["Jan", "Mar", "May", "Jul", "Sep", "Nov", "Dec"], [10, 15, 23, 30, 24, 15, 12]),
 one("line", "Oil price per barrel", "US dollars", [2000, 2003, 2005, 2008, 2010, 2012, 2015, 2018, 2020], [40, 30, 55, 95, 100, 80, 50, 75, 60]),
 one("donut", "Online share of retail sales", "2025 = predicted", [2010, 2015, 2020, 2025], [5, 12, 20, 30]),
 two("table", "Population", "thousand", [2000, 2005, 2010, 2015, 2020], "Town H", [50, 50.5, 51, 51.5, 52], "Town I", [20, 30, 40, 50, 60]),
]
C6 = [
 one("bar", "Car sales, Country A", "cars", [2019, 2020], [45000, 20000]),
 one("hbar", "Price of a cinema ticket", "US dollars", [2015, 2016], [10, 10.5]),
 one("area", "Students at a school", "students", Y(2016, 2020), [800, 860, 920, 980, 1040]),
 one("line", "Unemployment rate", "%", Y(2015, 2018), [6] * 4),
 one("line", "Visitors to a zoo", "visitors", [2010, 2012, 2014, 2016, 2018], [30000, 43000, 55000, 48000, 40000]),
 one("donut", "Homes with solar panels", "percentage", [2010, 2020], [5, 20]),
 one("bar", "Profits of a company", "$ million", [2010, 2011], [5, 2]),
 one("table", "Bus passengers", "million", [2018, 2019], [2, 2.1]),
 one("hbar", "Average house price", "US dollars", [2000, 2010], [150000, 300000]),
 one("bar", "Number of tourists", "million (2030 = predicted)", [2020, 2030], [3, 5]),
 one("line", "Temperature", "°C", DAYS[:4], [25, 31, 24, 30]),
 one("area", "Coffee sales", "cups a day", [2010, 2015, 2020], [200, 270, 350]),
 one("donut", "Adults who read a newspaper", "percentage", [2000, 2020], [60, 15]),
 one("table", "Rice exports", "million tonnes", [2015, 2016], [4, 4]),
 one("line", "Electric cars sold", "cars", Y(2018, 2022), [1000, 2000, 3500, 6000, 10000]),
 one("bar", "Members of a club", "people", [2000, 2002, 2003], [50, 25, 75]),
 one("area", "Water use per person", "litres", [2010, 2012, 2015, 2018, 2020], [150, 143, 136, 126, 120]),
 one("donut", "Online shoppers", "percentage", [2018, 2019], [40, 41]),
 one("line", "Oil price per barrel", "US dollars", [2000, 2010, 2020], [40, 100, 60]),
 one("hbar", "Mobile phone users", "million", [2000, 2020], [10, 90]),
]
def with_charts(block, specs):
    parts = block.split('<div class="q" ')
    assert len(parts) - 1 == len(specs), (len(parts), len(specs))
    out = parts[0]
    for part, sp in zip(parts[1:], specs):
        part = part.replace('<p class="s">', mini(sp) + f'<p class="s"><span hidden>{html.escape(data_text(sp))} </span>', 1)
        out += '<div class="q hc" ' + part
    return out

EXS = shuffle(EX, 20261214)
blocks = [render_mc(*e) for e in EXS]
blocks[0] = with_charts(blocks[0], C1); blocks[3] = with_charts(blocks[3], C4)
prac = "".join(blocks) + render_gap(*GAPS)
total = sum(len(e[2]) for e in EXS)
assert len(C6) == len(Q6)
items6 = '<div class="wgrid">' + "".join(f'<div class="wq hc"><p class="s">{i+1}.</p>{mini(c)}<textarea class="wa" rows="2" data-k="a-{i+1}" data-q="{i+1}. {html.escape(q)}"></textarea></div>' for i, (q, c) in enumerate(zip(Q6, C6))) + '</div>' 
wr, wjs = writing("gg_t1t_", "Writing Task 1: Charts with a Trend", "Exercise 6", "Viết câu mô tả số liệu", "Exercise 7", "Viết bài Task 1 hoàn chỉnh", items6,
  '<p>Viết một câu mô tả số liệu trong mỗi biểu đồ dưới đây. Dùng động từ chỉ xu hướng, trạng từ chỉ mức độ và giới từ đúng.</p><div class="note"><p><b>Ví dụ:</b> Car sales, Country A: 45,000 (2019) → 20,000 (2020) → <i>Car sales in Country A fell sharply from 45,000 in 2019 to 20,000 in 2020.</i></p></div>',
  '<p>Viết bài mô tả biểu đồ dưới đây, ít nhất 150 từ, theo bố cục bốn đoạn: mở bài, tổng quan, hai đoạn chi tiết.</p>',
  '<div class="box" style="font-weight:400"><i>The graph below shows the unemployment rate in Country A and Country B from 2012 to 2017. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</i></div>' + CH_UNEMP)
prac += wr
lead = ("<b class='k'>Biểu đồ có xu hướng</b> (<i>chart with a trend</i>) thể hiện số liệu thay đổi theo thời gian. Bài viết gồm bốn đoạn: <b class='k'>mở bài</b>, <b class='k'>tổng quan</b> và hai <b class='k'>đoạn chi tiết</b>, "
        "dùng động từ, trạng từ và giới từ chỉ xu hướng để mô tả số liệu chính xác.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("Writing Task 1: Charts with a Trend", "Biểu đồ có xu hướng", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", prac.count('class="gi"'), "gaps +", len(Q6), "sentences + 1 report; model", NW, "words; A-D:",
      [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
