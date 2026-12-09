#!/usr/bin/env python3
"""Builds the PRIVATE preview of «Four Types of Sentences · Bốn loại câu» (static HTML)."""
import json, html, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview", "four-types-of-sentences.html")
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_kit import tv, VI, shuffle, render_mc, render_gap, mc_js, writing, page
from fts_vi import VI_FTS, WHY_FTS
VI.update(VI_FTS)   # Vietnamese line under every example (rule 09/12/2026); exercises stay English

def dg(spec):
    """'Researchers/S conduct/V experiments./O' — tokens with /LABEL are marked; others plain. Use _ for spaces inside a token."""
    out = []
    for tok in spec.split():
        if "/" in tok:
            w, lab = tok.rsplit("/", 1)
            cls = "v" if lab.startswith("V") else "o" if lab.startswith("O") else "s"
            out.append(f'<span class="{cls}"><u>{w.replace("_", " ")}</u><i>{lab}</i></span>')
        else:
            out.append(f"<em>{tok.replace('_', ' ')}</em>")
    plain = " ".join(t.rsplit("/", 1)[0] if "/" in t else t for t in spec.split()).replace("_", " ")
    return '<div class="dg">' + "".join(out) + "</div>" + tv(plain)

import re as _re
CADV = "moreover|furthermore|in addition|however|nevertheless|nonetheless|in contrast|on the other hand|otherwise|therefore|consequently|as a result|for example|for instance"
def boldc(t):
    """Bold the connector in an example sentence (FANBOYS after a comma, conjunctive adverbs after ; or .)."""
    t = _re.sub(r"(,\s)(for|and|nor|but|or|yet|so)(\s)", r"\1<b>\2</b>\3", t)
    t = _re.sub(r"(;\s|\.\s|<b>\.\s)(" + CADV + r")(,)", r"\1<b>\2</b>\3", t, flags=_re.I)
    return t
def ex(*items):
    return '<ul class="ex">' + "".join(f"<li>{boldc(i)}{tv(i)}</li>" for i in items) + "</ul>"

def vi(t): return f' <span class="vi">({t})</span>'
def ind(t): return f'<span class="cl ind">{t}</span>'
SUB = r"(even though|so that|because|since|as|although|while|if|unless|when|before|after|who|which|where|whose|what|whether|that|how)"
def dep(t): return '<span class="cl dep">' + _re.sub(r"^" + SUB + r"\b", r"<b>\1</b>", t, flags=_re.I) + '</span>'


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    body = ""
    for r in rows:
        cells = []
        for k, c in enumerate(r):
            if isinstance(c, (list, tuple)):
                c = ex(*c)
            cells.append(f'<td class="w">{c}</td>' if (k == 1 and len(r) == 3) else f"<td>{c}</td>")
        body += "<tr>" + "".join(cells) + "</tr>"
    return f"<table><tr>{h}</tr>{body}</table>"

def box(t): return f'<div class="box">{t}</div>'
def note(t, items=None): return f'<div class="note"><p>{t}</p>{ex(*items) if items else ""}</div>'
R = '<span class="r">,</span>'; SC = '<span class="r">;</span>'

S = []  # sections
# ---------------- A. CLAUSES ----------------
S.append(("A", "Clauses", "Mệnh đề", f"""
<p><b>Mệnh đề</b> (<i>clause</i>) là một nhóm từ có chủ ngữ (<i>subject</i>) và động từ (<i>verb</i>). Mỗi câu có ít nhất một mệnh đề, và loại câu phụ thuộc vào các mệnh đề trong câu.</p>
<h3>Independent clauses <span class="vi">· Mệnh đề độc lập</span></h3>
<p><b>Mệnh đề độc lập</b> (<i>independent clause</i>) diễn đạt một ý trọn vẹn, nên có thể đứng một mình thành một câu.</p>
{ex(ind("Public transport reduces traffic."), ind("Many universities offer online courses."), ind("Air pollution damages human health."))}
<h3>Dependent clauses <span class="vi">· Mệnh đề phụ thuộc</span></h3>
<p><b>Mệnh đề phụ thuộc</b> (<i>dependent clause</i>) cũng có chủ ngữ và động từ nhưng chưa diễn đạt một ý trọn vẹn. Nó bắt đầu bằng các từ như <i>because, although, if, when, who</i> hoặc <i>that</i>, và phải đi kèm một mệnh đề độc lập.</p>
{ex(dep("Because public transport reduces traffic") + ", …", dep("Although many universities offer online courses") + ", …", dep("If air pollution continues to rise") + ", …")}
<h3>The four types at a glance <span class="vi">· Tổng quan bốn loại câu</span></h3>
<div class="types">
<div><b>Simple sentence</b><small>Câu đơn · một mệnh đề độc lập</small>{ind("Public transport reduces traffic.")}{tv("Public transport reduces traffic.")}</div>
<div><b>Compound sentence</b><small>Câu ghép · hai mệnh đề độc lập trở lên</small>{ind("Public transport is cheap")}, <b>and</b> {ind("it reduces traffic.")}{tv("Public transport is cheap, and it reduces traffic.")}</div>
<div><b>Complex sentence</b><small>Câu phức · một mệnh đề độc lập + một hoặc nhiều mệnh đề phụ thuộc</small>{dep("Because public transport is cheap")}, {ind("many students use it.")}{tv("Because public transport is cheap, many students use it.")}</div>
<div><b>Compound-complex sentence</b><small>Câu ghép phức · hai mệnh đề độc lập trở lên + một hoặc nhiều mệnh đề phụ thuộc</small>{dep("Because public transport is cheap")}, {ind("many students use it")}, <b>but</b> {ind("most workers still drive.")}{tv("Because public transport is cheap, many students use it, but most workers still drive.")}</div>
</div>
<p class="legend">{ind("xanh")} = mệnh đề độc lập (<i>independent clause</i>) · {dep("cam")} = mệnh đề phụ thuộc (<i>dependent clause</i>)</p>
"""))

# ---------------- B. SIMPLE ----------------
S.append(("B", "Simple Sentences", "Câu đơn", f"""
<p>Câu đơn có <b class="k">một mệnh đề độc lập</b>. Câu đơn có thể có thành phần kép như hai chủ ngữ, hai động từ hoặc hai tân ngữ (<i>object</i>), nhưng vẫn chỉ diễn đạt một ý chính.</p>
<p class="legend"><span class="cl" style="background:#1A5BD8;color:#fff">S</span> chủ ngữ · <i>subject</i> &nbsp; <span class="cl" style="background:#E8335E;color:#fff">V</span> động từ · <i>verb</i> &nbsp; <span class="cl" style="background:#1f7a5c;color:#fff">O</span> tân ngữ · <i>object</i></p>
<h3>One subject and one verb <span class="vi">· Một chủ ngữ, một động từ</span></h3>
{dg("Researchers/S conduct/V experiments./O")}{dg("Tourism/S creates/V jobs/O in_rural_areas.")}{dg("Housing_prices/S rise/V every_year.")}
<h3>Two subjects <span class="vi">· Hai chủ ngữ</span></h3>
{dg("Scientists/S1 and engineers/S2 work/V together.")}{dg("Air_pollution/S1 and water_pollution/S2 threaten/V public_health./O")}{dg("Healthy_diets/S1 and regular_exercise/S2 reduce/V the_risk_of_heart_disease./O")}
<h3>Two verbs <span class="vi">· Hai động từ</span></h3>
{dg("Many_cities/S build/V1 cycle_lanes/O1 and improve/V2 bus_services./O2")}{dg("Social_media/S connects/V1 people/O1 and spreads/V2 information/O2 quickly.")}{dg("Air_pollution/S harms/V1 human_health/O1 and damages/V2 the_environment./O2")}
<h3>Two objects <span class="vi">· Hai tân ngữ</span></h3>
{dg("Electric_vehicles/S reduce/V air_pollution/O1 and noise./O2")}{dg("Governments/S offer/V financial_support/O1 and tax_cuts./O2")}{dg("Online_learning/S saves/V time/O1 and money./O2")}
<h3>Simple sentences in a paragraph <span class="vi">· Câu đơn trong đoạn văn</span></h3>
<div class="ev"><img src="ev.png" alt="Electric car">
<p>Electric vehicles run on electricity. They do not use petrol or diesel. EVs are quiet and clean. They reduce air pollution and noise. Drivers charge their cars at home or at public stations. Governments offer support and tax cuts. The number of EVs grows every year.{tv("EV paragraph")}</p></div>
{note("Mọi câu trong đoạn văn trên đều đúng, nhưng một đoạn văn chỉ gồm câu đơn nghe ngắn và rời rạc. Người viết tốt kết hợp các ý bằng câu ghép và câu phức.")}
"""))

# ---------------- C. COMPOUND ----------------
fan = [
 ("diễn đạt nguyên nhân", "for", ["Many people buy electric cars, for they are better for the environment.", "Many students choose public universities, for the tuition fees are lower.", "Governments invest in vaccines, for prevention costs less than treatment."]),
 ("bổ sung ý tương đồng", "and", ["Electric cars are quiet, and they do not produce exhaust fumes.", "The city builds new parks, and it plants trees along the main roads.", "Online courses are flexible, and they are often cheaper than classroom courses."]),
 ("bổ sung ý phủ định", "nor", ["The new law does not reduce traffic, nor does it improve air quality.", "Many rural schools do not have libraries, nor do they have computers.", "Most plastic bags are not biodegradable, nor are they easy to recycle."]),
 ("diễn đạt ý đối lập", "but", ["Electric cars are good for the planet, but they are often expensive.", "Some students prefer science, but others prefer the arts.", "Tourism brings money to local communities, but it also damages natural areas."]),
 ("đưa ra lựa chọn khác", "or", ["Drivers can charge an EV at home, or they can use a public station.", "Students can live on campus, or they can rent a flat in the city.", "Patients can visit a clinic, or they can book an online consultation."]),
 ("diễn đạt ý trái với mong đợi", "yet", ["Smoking causes serious diseases, yet millions of people still smoke.", "Many people know the benefits of exercise, yet many do not exercise regularly.", "The city has a modern metro system, yet traffic congestion remains severe."]),
 ("diễn đạt kết quả", "so", ["Fuel prices are high, so many drivers choose electric cars.", "The library opens early, so many students study there before class.", "Rents in the city centre are high, so many young workers live in the suburbs."]),
]
cadv = [
 ("bổ sung ý tương đồng", "moreover<br>furthermore<br>in addition", ["Cycling is cheap; moreover, it keeps people healthy.", "Online courses are flexible; furthermore, they allow students to study at their own pace.", "The new airport creates jobs; in addition, it attracts more tourists."]),
 ("diễn đạt ý trái với mong đợi", "however<br>nevertheless<br>nonetheless", ["Petrol cars are widely used; however, they pollute the environment.", "The course is expensive; nevertheless, many students join it.", "Smartphones are useful learning tools; nonetheless, they often distract students in class."]),
 ("so sánh hai sự việc đối lập", "in contrast<br>on the other hand", ["Electric vehicles run quietly; in contrast, petrol engines are noisy.", "Rural areas are quiet at night; in contrast, cities are noisy all day.", "Private cars are convenient; on the other hand, public transport is cheaper."]),
 ("nêu hệ quả nếu điều trước không xảy ra", "otherwise", ["Drivers must charge their EVs overnight; otherwise, the battery may run out the next day.", "Students should start revising early; otherwise, they may fail the exam.", "Cities need more green space; otherwise, air quality will continue to fall."]),
 ("diễn đạt kết quả", "therefore<br>consequently<br>as a result", ["Electric vehicles produce no exhaust fumes; therefore, they help to improve air quality in cities.", "Fuel costs are high; consequently, many drivers choose public transport.", "The factory pollutes the river; as a result, many fish die."]),
 ("đưa ra ví dụ", "for example<br>for instance", ["Petrol engines cause pollution; for example, they release carbon monoxide.", "Many jobs can be done from home; for instance, designers and writers often work online.", "Many everyday products contain hidden sugar; for example, fruit juices and flavoured yoghurts often have high sugar levels."]),
]
S.append(("C", "Compound Sentences", "Câu ghép", f"""
<p>Câu ghép nối <b class="k">hai hoặc nhiều mệnh đề độc lập</b> có vai trò ngang nhau. Có ba cách nối: dùng liên từ kết hợp (<i>coordinator</i>), trạng từ liên kết (<i>conjunctive adverb</i>) hoặc dấu chấm phẩy (<i>semicolon</i>).</p>
<h3>Coordinators (FANBOYS) <span class="vi">· Liên từ kết hợp</span></h3>
<p>Có bảy liên từ kết hợp, dễ nhớ qua từ FANBOYS: <b>F</b>or, <b>A</b>nd, <b>N</b>or, <b>B</b>ut, <b>O</b>r, <b>Y</b>et, <b>S</b>o. Khi liên từ nối hai mệnh đề độc lập, đặt dấu phẩy trước liên từ.</p>
{box(f"Independent clause{R} + for / and / nor / but / or / yet / so + independent clause")}
{table(["Ý nghĩa", "Liên từ", "Ví dụ"], fan)}
{note("<i>nor</i> nghĩa là “và cũng không”. <i>Nor</i> đứng sau một mệnh đề phủ định, và sau <i>nor</i> trợ động từ đứng trước chủ ngữ, giống câu hỏi.", ["Many young people do not save money, <b>nor do they</b> plan for retirement.", "The old buses are not comfortable, <b>nor are they</b> reliable.", "The factory does not treat its waste, <b>nor does it</b> pay environmental fines."])}
{note("<i>but</i> và <i>yet</i> đều giới thiệu ý đối lập. <i>But</i> thể hiện sự đối lập trực tiếp; <i>yet</i> cho thấy ý thứ hai gây bất ngờ sau ý thứ nhất.", ["Cities offer many jobs, but villages offer a quieter life. <span class='vi'>(đối lập trực tiếp)</span>", "Some employees prefer offices, but others prefer working from home. <span class='vi'>(đối lập trực tiếp)</span>", "The online courses are free, yet few students complete them. <span class='vi'>(bất ngờ)</span>", "Electric cars have low running costs, yet many drivers still choose petrol cars. <span class='vi'>(bất ngờ)</span>"])}
<h3>Conjunctive adverbs and phrases <span class="vi">· Trạng từ và cụm từ liên kết</span></h3>
<p>Trạng từ và cụm từ liên kết (<i>conjunctive adverbs and phrases</i>) trang trọng hơn FANBOYS nên rất phổ biến trong văn học thuật. Khi nối hai mệnh đề độc lập, đặt dấu chấm phẩy trước và dấu phẩy sau từ liên kết.</p>
{box(f"Independent clause{SC} + conjunctive adverb{R} + independent clause")}
{table(["Ý nghĩa", "Trạng từ / cụm từ liên kết", "Ví dụ"], cadv)}
{note("Trước trạng từ liên kết cũng có thể dùng dấu chấm. Khi đó mệnh đề thứ hai bắt đầu một câu mới và viết hoa chữ cái đầu.", ["Petrol cars are widely used<b>. However,</b> they pollute the environment.", "Fuel costs are high<b>. Consequently,</b> many drivers choose public transport.", "Cycling is cheap<b>. Moreover,</b> it keeps people healthy."])}
<h3>Semicolons <span class="vi">· Dấu chấm phẩy</span></h3>
<p>Chỉ một dấu chấm phẩy cũng có thể nối hai mệnh đề độc lập có liên quan chặt chẽ.</p>
{box(f"Independent clause{SC} + independent clause")}
{ex("The engine fails<b class='r'>;</b> the car stops immediately.", "The population grows<b class='r'>;</b> the demand for housing increases.", "Some students study in groups<b class='r'>;</b> others study alone.")}
{note("Cấu trúc này đúng ngữ pháp nhưng không thể hiện quan hệ giữa hai ý (đối lập, nguyên nhân hay kết quả), vì vậy ít hữu ích trong văn học thuật.")}
"""))

# ---------------- D. COMPLEX ----------------
adv = [
 ("diễn đạt nguyên nhân", "because<br>since<br>as", [dep("Because owning a car is expensive") + ", many people rely on buses.", dep("Since online courses are flexible") + ", many working adults choose them.", "Many families move to the suburbs " + dep("as housing in the city centre is expensive") + "."]),
 ("diễn đạt sự tương phản", "although<br>even though<br>while", [dep("Although public transport is slower") + ", it is more environmentally friendly.", dep("Even though fast food is unhealthy") + ", it remains popular among teenagers.", dep("While some people enjoy city life") + ", others prefer the countryside."]),
 ("diễn đạt điều kiện", "if<br>unless", [dep("If fuel prices keep rising") + ", more people will use the metro.", dep("Unless governments act quickly") + ", many species will disappear.", dep("If students sleep well") + ", they concentrate better in class."]),
 ("diễn đạt thời gian", "when<br>before<br>after", [dep("When traffic is heavy") + ", the metro is faster than a car.", "Students take an entrance exam " + dep("before they enter university") + ".", dep("After patients leave hospital") + ", they often need several weeks of rest."]),
 ("diễn đạt mục đích", "so that", ["Many cities improve bus services " + dep("so that residents drive less") + ".", "Many schools provide free meals " + dep("so that all children receive proper nutrition") + ".", "Many governments raise taxes on tobacco " + dep("so that fewer people smoke") + "."]),
]
S.append(("D", "Complex Sentences", "Câu phức", f"""
<p>Câu phức gồm <b class="k">một mệnh đề độc lập và một hoặc nhiều mệnh đề phụ thuộc</b>. Ý quan trọng hơn nằm trong mệnh đề độc lập. Có ba loại mệnh đề phụ thuộc: mệnh đề trạng ngữ (<i>adverb clause</i>), mệnh đề tính ngữ (<i>adjective clause</i>) và mệnh đề danh ngữ (<i>noun clause</i>).</p>
<h3>Adverb clauses <span class="vi">· Mệnh đề trạng ngữ</span></h3>
<p>Mệnh đề trạng ngữ có thể chỉ lý do, sự tương phản, điều kiện, thời gian hoặc mục đích của ý chính.</p>
{table(["Ý nghĩa", "Liên từ phụ thuộc", "Ví dụ"], adv)}
{note("Khi mệnh đề trạng ngữ đứng đầu câu, đặt dấu phẩy sau nó. Khi đứng cuối câu, thường không cần dấu phẩy.", [dep("Because owning a car is expensive") + "<b>,</b> many people rely on buses. → Many people rely on buses " + dep("because owning a car is expensive") + ".", dep("When traffic is heavy") + "<b>,</b> the metro is faster than a car. → The metro is faster than a car " + dep("when traffic is heavy") + ".", dep("If students sleep well") + "<b>,</b> they concentrate better. → Students concentrate better " + dep("if they sleep well") + "."])}
<h3>Adjective clauses (relative clauses) <span class="vi">· Mệnh đề tính ngữ (mệnh đề quan hệ)</span></h3>
<p>Mệnh đề tính ngữ bổ sung thông tin cho một danh từ, thường bắt đầu bằng <i>who, which, that, where, when</i> hoặc <i>whose</i>.</p>
{ex("Commuters " + dep("who live far from the city centre") + " usually drive to work.", "The station " + dep("where most passengers change trains") + " is always crowded.", "Children " + dep("whose parents read to them") + " often develop strong language skills.", "Rush hour is the time " + dep("when traffic is heaviest") + ".")}
{note("Khi mệnh đề chỉ bổ sung thông tin cho một danh từ đã rõ nghĩa, đặt dấu phẩy trước và sau mệnh đề, và dùng <i>who</i> hoặc <i>which</i>, không dùng <i>that</i>.", ["Plastic" + "<b>,</b> " + dep("which takes hundreds of years to break down") + "<b>,</b> pollutes the oceans.", "The Mekong River" + "<b>,</b> " + dep("which flows through six countries") + "<b>,</b> supports the lives of millions of people.", "Hanoi" + "<b>,</b> " + dep("which is the capital of Vietnam") + "<b>,</b> attracts millions of visitors every year."])}
<h3>Noun clauses <span class="vi">· Mệnh đề danh ngữ</span></h3>
<p>Mệnh đề danh ngữ đóng vai trò chủ ngữ hoặc tân ngữ trong câu, thường bắt đầu bằng <i>that, what, how</i> hoặc <i>whether</i>.</p>
{ex(dep("What matters most") + " is the reduction of carbon emissions. <span class='vi'>(chủ ngữ)</span>", dep("Whether online learning is effective") + " depends on the learner. <span class='vi'>(chủ ngữ)</span>", "Research shows " + dep("that efficient rail networks can reduce urban congestion") + ". <span class='vi'>(tân ngữ)</span>", "Many experts believe " + dep("that remote work can improve productivity") + ". <span class='vi'>(tân ngữ)</span>")}
"""))

# ---------------- E. COMPOUND-COMPLEX ----------------
S.append(("E", "Compound-Complex Sentences", "Câu ghép phức", f"""
<p>Câu ghép phức có <b class="k">ít nhất hai mệnh đề độc lập và ít nhất một mệnh đề phụ thuộc</b>. Loại câu này diễn đạt nhiều ý có liên quan trong cùng một câu.</p>
{box("Independent clause + independent clause + dependent clause <span class='vi'>(thứ tự tùy ý)</span>")}
{ex(dep("Although electric cars are expensive") + ", " + ind("many drivers choose them") + ", and " + ind("many governments offer tax cuts") + ".",
    ind("Many students want to study abroad") + " " + dep("after they graduate") + "; however, " + ind("the cost is too high for most families") + ".",
    dep("When fuel prices rise") + ", " + ind("many people use public transport") + ", but " + ind("others continue to drive") + " " + dep("because they need flexibility") + ".",
    ind("Cities") + " " + dep("that invest in public transport") + " " + ind("often have cleaner air") + ", and " + ind("their residents spend less time in traffic") + ".")}
{note("Câu dài không phải lúc nào cũng tốt hơn. Mục tiêu là kết hợp rõ ràng cả bốn loại câu, và mỗi câu đều dễ hiểu.")}
"""))

# ---------------- PRACTICE ----------------
import random
EX = [
 ("Exercise 1", "Choose the correct word or phrase to complete each sentence.", "Chọn từ hoặc cụm từ đúng để hoàn thành mỗi câu.", [
  ("Rents in the city centre rose sharply last year; ______, many young people moved to the suburbs.", ["therefore", "moreover", "however", "for example"], "The second idea is an expected result."),
  ("The new policy did not reduce waste, ______ did it protect local rivers.", ["nor", "and", "but", "so"], "A second negative idea, with the auxiliary before the subject (<i>did it</i>)."),
  ("Fast food is cheap and convenient, ______ it is often unhealthy.", ["but", "so", "or", "for"], "An opposite idea."),
  ("Exercise improves physical health; ______, it reduces stress.", ["in addition", "nevertheless", "as a result", "for instance"], "A similar, additional idea."),
  ("Many people know that smoking is harmful; ______, they continue to smoke.", ["nevertheless", "therefore", "furthermore", "for example"], "A surprising continuation."),
  ("Some countries have very cold winters; ______, temperatures in Canada can fall below −30°C.", ["for example", "however", "thus", "moreover"], "The second clause gives an example."),
  ("Students can submit their essays online, ______ they can hand them in at the office.", ["or", "so", "yet", "nor"], "An alternative."),
  ("The museum offers free entry on Sundays, ______ it is always crowded on that day.", ["so", "but", "or", "nor"], "An expected result."),
  ("Village life is peaceful; ______, city life is fast and stressful.", ["in contrast", "therefore", "in addition", "for instance"], "A complete contrast between two things."),
  ("Many farmers left the countryside, ______ there was little work there.", ["for", "so", "yet", "or"], "The second clause gives the reason."),
  ("The city has invested heavily in public transport, ______ traffic congestion remains a serious problem.", ["yet", "so", "for", "nor"], "A surprising continuation."),
  ("Students must register before Friday; ______, they cannot take the exam.", ["otherwise", "moreover", "therefore", "in contrast"], "<i>otherwise</i> = if not."),
  ("Online banking is convenient; ______, it carries a risk of fraud.", ["however", "therefore", "for instance", "in addition"], "A contrasting idea."),
  ("The government did not raise taxes, ______ did it cut public spending.", ["nor", "or", "yet", "for"], "A second negative idea with inversion (<i>did it</i>)."),
  ("Many cities lack affordable housing; ______, young workers often share flats.", ["as a result", "in contrast", "otherwise", "nevertheless"], "An expected result."),
  ("Plastic waste harms marine life; ______, sea turtles often mistake plastic bags for food.", ["for instance", "nevertheless", "consequently", "otherwise"], "The second clause gives an example."),
  ("The hospital hired more doctors, ______ waiting times remained long.", ["yet", "so", "for", "or"], "A surprising continuation."),
  ("Governments must invest in renewable energy; ______, carbon emissions will continue to rise.", ["otherwise", "moreover", "therefore", "for example"], "<i>otherwise</i> = if governments do not invest."),
  ("Public libraries offer free internet access, ______ they run evening classes for adults.", ["and", "but", "or", "so"], "A similar, additional idea."),
  ("Rural areas have cleaner air; ______, urban areas offer better job opportunities.", ["on the other hand", "therefore", "for example", "in addition"], "A complete contrast between two places."),
 ]),
 ("Exercise 2", "Choose the correctly punctuated sentence.", "Chọn câu có dấu câu đúng.", [
  ("", ["Cycling is cheap; moreover, it keeps people healthy.", "Cycling is cheap, moreover, it keeps people healthy.", "Cycling is cheap moreover it keeps people healthy.", "Cycling is cheap moreover, it keeps people healthy."], "Semicolon before the conjunctive adverb, comma after it."),
  ("", ["The plan is good; however, it is too expensive.", "The plan is good, however, it is too expensive.", "The plan is good however it is too expensive.", "The plan is good however, it is too expensive."], "Semicolon before <i>however</i>, comma after it."),
  ("", ["Because the roads are flooded, the schools close early.", "Because the roads are flooded, the schools, close early.", "Because the roads are flooded; the schools close early.", "Because, the roads are flooded the schools close early."], "The adverb clause comes first, so a comma follows it."),
  ("", ["Prices are rising, so families spend less.", "Prices are rising so; families spend less.", "Prices are rising; so families spend less.", "Prices are rising, so, families spend less."], "A comma comes before the coordinator <i>so</i>."),
  ("", ["Many people rely on buses because owning a car is expensive.", "Many people rely on buses because, owning a car is expensive.", "Many people rely on buses; because owning a car is expensive.", "Many people rely on buses. Because owning a car is expensive."], "The adverb clause comes at the end, so no comma is needed."),
  ("", ["The engine fails; the car stops immediately.", "The engine fails, the car stops immediately.", "The engine fails the car stops immediately.", "The engine, fails; the car stops immediately."], "Two independent clauses can be joined by a semicolon alone."),
  ("", ["Smoking is harmful, yet millions of people still smoke.", "Smoking is harmful yet, millions of people still smoke.", "Smoking is harmful yet; millions of people still smoke.", "Smoking is harmful, yet, millions of people still smoke."], "A comma comes before the coordinator <i>yet</i>, not after it."),
  ("", ["Students who live on campus save travel time.", "Students who live on campus, save travel time.", "Students, who live on campus save travel time.", "Students who live on campus; save travel time."], "No comma separates the subject from its verb."),
  ("", ["If the weather improves, the match will continue.", "If, the weather improves the match will continue.", "If the weather improves; the match will continue.", "If the weather improves. The match will continue."], "The <i>if</i>-clause comes first, so a comma follows it."),
  ("", ["Fuel prices rose sharply; as a result, more people used buses.", "Fuel prices rose sharply, as a result, more people used buses.", "Fuel prices rose sharply; as a result more, people used buses.", "Fuel prices rose sharply as, a result more people used buses."], "Semicolon before <i>as a result</i>, comma after it."),
  ("", ["The museum is free on Sundays, so it is always crowded.", "The museum is free on Sundays so, it is always crowded.", "The museum is free on Sundays, so it is, always crowded.", "The museum is free, on Sundays so it is always crowded."], "A comma comes before <i>so</i>."),
  ("", ["Although the course is expensive, many students join it.", "Although the course is expensive many students, join it.", "Although, the course is expensive, many students join it.", "Although the course is expensive; many students join it."], "The adverb clause comes first, so a comma follows it."),
  ("", ["The factory closed because demand fell sharply.", "The factory closed. Because demand fell sharply.", "The factory closed; because demand fell sharply.", "The factory closed because, demand fell sharply."], "A <i>because</i>-clause cannot stand alone after a full stop or a semicolon."),
  ("", ["Many people work from home; for example, designers often work online.", "Many people work from home, for example, designers often work online.", "Many people work from home for example; designers often work online.", "Many people work from home; for example designers, often work online."], "Semicolon before <i>for example</i>, comma after it."),
  ("", ["The road was not safe, nor was it well lit.", "The road was not safe nor, was it well lit.", "The road was not safe; nor, was it well lit.", "The road was not safe, nor, was it well lit."], "A comma comes before <i>nor</i>, not after it."),
  ("", ["When the population grows, the demand for water increases.", "When the population grows the demand, for water increases.", "When, the population grows, the demand for water increases.", "When the population grows; the demand for water increases."], "The <i>when</i>-clause comes first, so a comma follows it."),
  ("", ["Some students study in groups; others prefer to study alone.", "Some students study in groups, others prefer to study alone.", "Some students study in groups others prefer to study alone.", "Some students study in groups; others, prefer to study alone."], "Two independent clauses joined by a semicolon. B is a comma splice; C has no punctuation."),
  ("", ["Drivers must slow down near schools; otherwise, accidents may happen.", "Drivers must slow down near schools, otherwise, accidents may happen.", "Drivers must slow down near schools otherwise accidents may happen.", "Drivers must slow down; near schools otherwise, accidents may happen."], "Semicolon before <i>otherwise</i>, comma after it."),
  ("", ["Exercise improves health, and it reduces stress.", "Exercise improves health and, it reduces stress.", "Exercise improves health; and, it reduces stress.", "Exercise improves health, and, it reduces stress."], "A comma comes before <i>and</i>, not after it."),
  ("", ["Unless the government acts quickly, many species will disappear.", "Unless the government acts quickly many species, will disappear.", "Unless, the government acts quickly, many species will disappear.", "Unless the government acts quickly; many species will disappear."], "The <i>unless</i>-clause comes first, so a comma follows it."),
 ]),
 ("Exercise 3", "Choose the best way to combine the two sentences.", "Chọn cách nối hai câu tốt nhất.", [
  ("The library opens early. Students often study there before class.", ["The library opens early, so students often study there before class.", "The library opens early, students often study there before class.", "The library opens early so, students often study there before class.", "Because the library opens early, so students often study there before class."], "Do not join two clauses with only a comma, and do not use two connectors (<i>because … so</i>)."),
  ("Online learning is flexible. It requires strong self-discipline.", ["Online learning is flexible; however, it requires strong self-discipline.", "Although online learning is flexible, but it requires strong self-discipline.", "Online learning is flexible, however, it requires strong self-discipline.", "Online learning is flexible it requires strong self-discipline."], "Semicolon before <i>however</i>; one connector only."),
  ("Commuters live far from the city centre. They usually drive to work.", ["Commuters who live far from the city centre usually drive to work.", "Commuters live far from the city centre who usually drive to work.", "Commuters, they live far from the city centre, usually drive to work.", "Commuters which live far from the city centre usually drive to work."], "<i>who</i> refers to people and follows the noun directly."),
  ("The factory does not treat its waste. It does not pay environmental fines.", ["The factory does not treat its waste, nor does it pay environmental fines.", "The factory does not treat its waste, nor it pays environmental fines.", "The factory does not treat its waste, nor does not it pay environmental fines.", "The factory does not treat its waste nor pays it environmental fines."], "<i>nor</i> + auxiliary + subject + verb, with no second <i>not</i>."),
  ("Fuel prices rise. More people use public transport.", ["When fuel prices rise, more people use public transport.", "When fuel prices rise, so more people use public transport.", "Fuel prices rise, when more people use public transport.", "When fuel prices rise; more people use public transport."], "Adverb clause first, then a comma."),
  ("Tourism brings money to local communities. It damages natural areas.", ["Tourism brings money to local communities, but it also damages natural areas.", "Tourism brings money to local communities, so it damages natural areas.", "Although tourism brings money to local communities, but it damages natural areas.", "Tourism brings money to local communities; for example, it damages natural areas."], "The ideas contrast, so <i>but</i> is correct."),
  ("Many students work part-time. They want to cover their living costs.", ["Many students work part-time because they want to cover their living costs.", "Many students work part-time because of they want to cover their living costs.", "Because many students work part-time, so they want to cover their living costs.", "Many students work part-time, they want to cover their living costs."], "<i>because</i> + clause; <i>because of</i> + noun."),
  ("The city built a new metro line. Traffic congestion fell.", ["After the city built a new metro line, traffic congestion fell.", "After the city built a new metro line, so traffic congestion fell.", "The city built a new metro line, traffic congestion fell.", "The city built a new metro line; however, traffic congestion fell."], "The second event follows the first; <i>however</i> shows the wrong relationship."),
  ("The library has a large collection. It is open to the public.", ["The library, which has a large collection, is open to the public.", "The library which, has a large collection is open to the public.", "The library, who has a large collection, is open to the public.", "The library has a large collection, it is open to the public."], "<i>which</i> refers to things; the extra information goes between two commas."),
  ("Tuition fees are high. Many students apply for scholarships.", ["Tuition fees are high; therefore, many students apply for scholarships.", "Tuition fees are high; however, many students apply for scholarships.", "Tuition fees are high, therefore, many students apply for scholarships.", "Although tuition fees are high, so many students apply for scholarships."], "The second idea is a result."),
  ("Electric cars are quiet. They are cheap to run.", ["Electric cars are quiet, and they are cheap to run.", "Electric cars are quiet, but they are cheap to run.", "Electric cars are quiet; for example, they are cheap to run.", "Electric cars are quiet, nor are they cheap to run."], "Two similar, positive ideas."),
  ("Some people prefer cities. Others prefer the countryside.", ["While some people prefer cities, others prefer the countryside.", "While some people prefer cities, but others prefer the countryside.", "Some people prefer cities, others prefer the countryside.", "Some people prefer cities; so, others prefer the countryside."], "<i>while</i> shows contrast; one connector only."),
  ("Patients must take the medicine daily. If not, the infection may return.", ["Patients must take the medicine daily; otherwise, the infection may return.", "Patients must take the medicine daily, otherwise the infection may return.", "Patients must take the medicine daily; therefore, the infection may return.", "Patients must take the medicine daily; for instance, the infection may return."], "<i>otherwise</i> = if not; semicolon before it, comma after it."),
  ("The council planted trees along the river. The aim was to give residents more shade.", ["The council planted trees along the river so that residents could enjoy more shade.", "The council planted trees along the river, so that, residents could enjoy more shade.", "So that the council planted trees along the river, residents could enjoy more shade.", "The council planted trees along the river; for example, residents could enjoy more shade."], "<i>so that</i> introduces the purpose."),
  ("The engineers designed the bridge. They won an international award.", ["The engineers who designed the bridge won an international award.", "The engineers which designed the bridge won an international award.", "The engineers designed the bridge who won an international award.", "The engineers, they designed the bridge, won an international award."], "<i>who</i> refers to people and follows the noun directly."),
  ("The village has no hospital. It has no secondary school.", ["The village has no hospital, nor does it have a secondary school.", "The village has no hospital, nor it has a secondary school.", "The village has no hospital, or does it have a secondary school.", "The village has no hospital; nor, it has a secondary school."], "<i>nor</i> + auxiliary + subject + verb."),
  ("Online shopping is convenient. Many people still prefer physical stores.", ["Although online shopping is convenient, many people still prefer physical stores.", "Although online shopping is convenient, but many people still prefer physical stores.", "Because online shopping is convenient, many people still prefer physical stores.", "Online shopping is convenient, so many people still prefer physical stores."], "The ideas contrast; one connector only."),
  ("Researchers studied the data. They found a link between sleep and memory.", ["When researchers studied the data, they found a link between sleep and memory.", "When researchers studied the data; they found a link between sleep and memory.", "Researchers studied the data, they found a link between sleep and memory.", "When researchers studied the data, so they found a link between sleep and memory."], "Adverb clause first, then a comma."),
  ("Fast food contains a lot of salt. It contains a lot of sugar.", ["Fast food contains a lot of salt and sugar.", "Fast food contains a lot of salt, it contains a lot of sugar.", "Fast food contains a lot of salt; however, it contains a lot of sugar.", "Fast food contains a lot of salt, nor sugar."], "A simple sentence with two objects is the clearest combination."),
  ("The government raised the price of cigarettes. Fewer people smoked.", ["The government raised the price of cigarettes; as a result, fewer people smoked.", "The government raised the price of cigarettes; in contrast, fewer people smoked.", "The government raised the price of cigarettes, as a result, fewer people smoked.", "Because the government raised the price of cigarettes, so fewer people smoked."], "The second idea is a result; semicolon before <i>as a result</i>."),
 ]),
]
GAPS = [
 ("Exercise 4", "Complete the passages with the words in the boxes. Use each word once.", "Hoàn thành các đoạn văn với các từ trong khung. Mỗi từ dùng một lần.", [
  (["so", "moreover", "or", "for example", "and", "nor", "as a result", "although", "but", "however"],
   "<b>Public Transport in Modern Cities</b><br>Public transport plays an important role in modern cities. Buses and trains are cheaper than private cars, [[so]] many workers use them every day. Public transport also reduces traffic; [[moreover]], it produces less air pollution. In some cities, residents can travel by underground train, [[or]] they can use electric buses. Many cities invest heavily in modern systems; [[for example]], Singapore has a fast and clean train network.<br><br>Public transport also has problems. Buses are often crowded at rush hour, [[and]] trains are not much better. In many towns, the service is not frequent, [[nor]] is it available late at night. [[As a result]], many people still prefer to drive. [[Although]] new train lines are expensive to build, they bring long-term benefits. Governments want cleaner cities, [[but]] they do not always have enough money; [[however]], careful planning can solve this problem."),
  (["and", "so", "or", "for instance", "in addition", "nor", "however", "but", "otherwise", "therefore"],
   "<b>Working from Home</b><br>Working from home has become common in many industries. Employees save travel time, [[and]] companies spend less on office space. Remote work also helps people with long commutes; [[for instance]], workers in large cities avoid hours of traffic every week. Many employees work efficiently at home, [[so]] some firms now allow remote work permanently. Workers can stay at home every day, [[or]] they can divide their week between home and the office.<br><br>Remote work also has disadvantages. Some employees feel isolated; [[in addition]], they find it difficult to separate work from family life. Home offices are not always quiet, [[nor]] are they always well equipped. Employees need a quiet workspace; [[otherwise]], they lose concentration easily. Online meetings save time; [[however]], they cannot fully replace face-to-face communication. Remote work offers clear benefits, [[but]] it requires strong self-discipline. Clear rules help both sides; [[therefore]], companies should set them from the start."),
 ]),
 ("Exercise 5", "Complete the passages with the words in the boxes. Use each word once.", "Hoàn thành các đoạn văn với các từ trong khung. Mỗi từ dùng một lần.", [
  (["because", "who", "where", "although", "that", "when", "unless", "so that", "if", "whose"],
   "<b>Studying Abroad</b><br>Every year, thousands of Vietnamese students study abroad [[because]] overseas universities offer modern facilities and internationally recognised degrees. International students, [[who]] often live far from their families, need strong support networks. Many of them choose cities [[where]] living costs are reasonable. [[Although]] tuition fees are high, many families consider the investment worthwhile. Surveys suggest [[that]] graduates with international experience often find jobs more easily.<br><br>[[When]] these graduates return home, they bring new skills to the local workforce. However, [[unless]] students prepare carefully, they may struggle with a new culture. Many students work part-time [[so that]] they can cover their living expenses. Students [[whose]] families cannot afford the fees often apply for scholarships. [[If]] governments offered more scholarships, more students would have this opportunity."),
  (["since", "which", "what", "even though", "how", "before", "after", "while", "until", "whether"],
   "<b>Green Spaces in Cities</b><br>Green spaces are important [[since]] they improve both physical and mental health. Parks, [[which]] provide shade and clean air, make cities more pleasant places to live. [[What]] many residents want is a safe place to exercise near their homes. [[Even though]] land in city centres is expensive, many councils still create new parks. Planners observe [[how]] people move through public spaces.<br><br>[[Before]] a new park opens, engineers test the soil and the water supply. [[After]] the park opens, the number of visitors usually rises quickly. [[While]] older residents enjoy quiet walks, younger people prefer sports facilities. Young trees need regular watering [[until]] their roots grow deep. Researchers still debate [[whether]] green roofs are worth the cost."),
 ]),
]

# ---------------- PRACTICE: shared kit (Vietnamese instructions + answer notes) ----------------
EXS = shuffle([(t, vn, [(st, o, WHY_FTS[w]) for st, o, w in items]) for t, en, vn, items in EX], 20261208)
prac = "".join(render_mc(*e) for e in EXS) + "".join(render_gap(t, vn, ps) for t, en, vn, ps in GAPS)
total = sum(len(e[2]) for e in EXS)
ngaps = prac.count('class="gi"')

# ---------------- FREE WRITING (sent to Mr. Nhân via Zalo; keys kept so saved drafts survive) ----------------
TAG = {"two verbs": "hai động từ", "two subjects": "hai chủ ngữ", "two objects": "hai tân ngữ"}
MAKE = [
 ("air pollution / harm", "two verbs"), ("doctors and nurses / work", "two subjects"), ("online learning / save", "two objects"), ("governments / support", "two objects"),
 ("public transport / reduce", "moreover"), ("social media / connect", "but"), ("tourism / create", "however"), ("fast food / contain", "so"),
 ("the new law / not reduce", "nor"), ("smartphones / help", "yet"), ("cities / need", "otherwise"), ("renewable energy / become", "as a result"),
 ("housing prices / rise", "because"), ("students / study", "although"), ("governments / ban", "if"), ("workers / live", "who"),
 ("research / show", "that"), ("schools / provide", "so that"), ("remote work / increase", "when … , but …"), ("electric cars / become", "although … ; therefore, …"),
]
MAKE = [(pr, TAG.get(tg, tg)) for pr, tg in MAKE]
mk = "".join(f'<div class="wq"><p class="s">{i+1}. {html.escape(pr)} <span class="tag">({html.escape(tg)})</span></p><textarea class="wa" rows="2" data-k="ex6-{i+1}" data-q="{i+1}. {html.escape(pr)} ({html.escape(tg)})"></textarea></div>' for i, (pr, tg) in enumerate(MAKE))
wr, wjs = writing("gg_fts_", "Four Types of Sentences", "Exercise 6", "Viết câu theo gợi ý", "Exercise 7", "Viết đoạn văn", mk,
  '<p>Viết một câu cho mỗi gợi ý, dùng chủ ngữ và động từ cho sẵn cùng cấu trúc hoặc từ nối trong ngoặc.</p><div class="note"><p><b>Ví dụ:</b> tuition fees / rise <span class="tag">(therefore)</span> → Tuition fees rise every year<b>; therefore,</b> many students apply for scholarships.</p></div>',
  '<p>Viết một đoạn văn 120–150 từ trả lời câu hỏi dưới đây. Sử dụng cả bốn loại câu: câu đơn (<i>simple</i>), câu ghép (<i>compound</i>), câu phức (<i>complex</i>) và câu ghép phức (<i>compound-complex</i>).</p>',
  '<div class="box">Many cities suffer from serious traffic congestion. What are the main causes of this problem, and what measures can governments take to solve it?</div>', kb="ex7")
prac += wr
lead = ("Tiếng Anh có bốn loại câu: <b class='k'>câu đơn</b> (<i>simple</i>), <b class='k'>câu ghép</b> (<i>compound</i>), <b class='k'>câu phức</b> (<i>complex</i>) "
        "và <b class='k'>câu ghép phức</b> (<i>compound-complex</i>). Loại câu phụ thuộc vào các mệnh đề (<i>clauses</i>) trong câu. Trong IELTS Writing, tiêu chí "
        "<i>Grammatical Range and Accuracy</i> đánh giá cao việc sử dụng đa dạng và chính xác các cấu trúc câu, vì vậy người học cần sử dụng thành thạo cả bốn loại câu.")
crumb = '<div class="crumb"><a href="knowledge-hub.html">Kiến thức Quan trọng</a> › <a href="ielts-structures.html">IELTS Structures · Cấu trúc IELTS</a></div>'
open(OUT, "w").write(page("Four Types of Sentences", "Bốn loại câu trong tiếng Anh", crumb, lead, S, prac, mc_js(total) + wjs))
print(OUT, [len(e[2]) for e in EXS], "MC +", ngaps, "gaps; A-D:", [sum(1 for e in EXS for q in e[2] if q[2] == k) for k in range(4)])
