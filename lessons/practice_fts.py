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
  ("Many cities lack affordable housing; ______, young workers often share flats.", ["as a result", "in contrast", "otherwise", "moreover"], "An expected result."),
  ("Plastic waste harms marine life; ______, sea turtles often mistake plastic bags for food.", ["for instance", "nevertheless", "consequently", "otherwise"], "The second clause gives an example."),
  ("The hospital hired more doctors, ______ waiting times remained long.", ["yet", "so", "for", "or"], "A surprising continuation."),
  ("Governments must invest in renewable energy; ______, carbon emissions will continue to rise.", ["otherwise", "moreover", "therefore", "for example"], "<i>otherwise</i> = if governments do not invest."),
  ("Public libraries offer free internet access, ______ they run evening classes for adults.", ["and", "but", "or", "so"], "A similar, additional idea."),
  ("Rural areas have cleaner air; ______, urban areas offer better job opportunities.", ["on the other hand", "therefore", "for example", "in addition"], "A complete contrast between two places."),
 ]),
 ("Exercise 2", "Choose the correctly punctuated sentence.", "Chọn câu có dấu câu đúng.", [
  ("", ["Cycling is cheap; moreover, it keeps people healthy.", "Cycling is cheap, moreover, it keeps people healthy.", "Cycling is cheap moreover it keeps people healthy.", "Cycling is cheap; moreover it keeps people healthy."], "Semicolon before the conjunctive adverb, comma after it."),
  ("", ["The plan is good; however, it is too expensive.", "The plan is good, however, it is too expensive.", "The plan is good however it is too expensive.", "The plan is good; however it is too expensive."], "Semicolon before <i>however</i>, comma after it."),
  ("", ["Because the roads are flooded, the schools close early.", "Because the roads are flooded the schools close early.", "Because the roads are flooded; the schools close early.", "Because, the roads are flooded the schools close early."], "The adverb clause comes first, so a comma follows it."),
  ("", ["Prices are rising, so many families spend less.", "Prices are rising so many families spend less.", "Prices are rising; so many families spend less.", "Prices are rising, so, many families spend less."], "A comma comes before the coordinator <i>so</i>."),
  ("", ["Many people rely on buses because owning a car is expensive.", "Many people rely on buses because, owning a car is expensive.", "Many people rely on buses; because owning a car is expensive.", "Many people rely on buses. Because owning a car is expensive."], "The adverb clause comes at the end, so no comma is needed."),
  ("", ["The engine fails; the car stops immediately.", "The engine fails, the car stops immediately.", "The engine fails the car stops immediately.", "The engine fails; and the car stops immediately."], "Two independent clauses can be joined by a semicolon alone."),
  ("", ["Smoking is harmful, yet millions of people still smoke.", "Smoking is harmful yet, millions of people still smoke.", "Smoking is harmful yet; millions of people still smoke.", "Smoking is harmful, yet, millions of people still smoke."], "A comma comes before the coordinator <i>yet</i>, not after it."),
  ("", ["Students who live on campus save travel time.", "Students who live on campus, save travel time.", "Students, who live on campus save travel time.", "Students who live on campus; save travel time."], "No comma separates the subject from its verb."),
  ("", ["If the weather improves, the match will continue.", "If, the weather improves the match will continue.", "If the weather improves; the match will continue.", "If the weather improves. The match will continue."], "The <i>if</i>-clause comes first, so a comma follows it."),
  ("", ["Fuel prices rose sharply; as a result, more people used buses.", "Fuel prices rose sharply, as a result, more people used buses.", "Fuel prices rose sharply as a result; more people used buses.", "Fuel prices rose sharply as, a result more people used buses."], "Semicolon before <i>as a result</i>, comma after it."),
  ("", ["The museum is free on Sundays, so it is always crowded.", "The museum is free on Sundays so, it is always crowded.", "The museum is free on Sundays; so, it is always crowded.", "The museum is free, on Sundays so it is always crowded."], "A comma comes before <i>so</i>."),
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
  ("The library opens early. Many students study there before class.", ["The library opens early, so many students study there before class.", "The library opens early, many students study there before class.", "The library opens early; so, many students study there before class.", "Because the library opens early, so many students study there before class."], "Do not join two clauses with only a comma, and do not use two connectors (<i>because … so</i>)."),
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
  ("Some engineers designed the bridge. They won an international award.", ["The engineers who designed the bridge won an international award.", "The engineers which designed the bridge won an international award.", "The engineers designed the bridge who won an international award.", "The engineers, they designed the bridge, won an international award."], "<i>who</i> refers to people and follows the noun directly."),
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
   "<b>Public Transport in Modern Cities</b><br>Public transport plays an important role in modern cities. Buses and trains are cheaper than private cars, [[so]] many workers use them every day. Public transport also reduces traffic; [[moreover]], it produces less air pollution. In some cities, residents can travel by underground train, [[or]] they can use electric buses. Many cities invest heavily in modern systems; [[for example]], Singapore has a fast and clean train network.<br><br>Public transport also has problems. Buses are often crowded at rush hour, [[and]] they are sometimes late. In many towns, the service is not frequent, [[nor]] is it available late at night. [[As a result]], many people still prefer to drive. [[Although]] new train lines are expensive to build, they bring long-term benefits. Governments want cleaner cities, [[but]] they do not always have enough money; [[however]], careful planning can solve this problem."),
  (["and", "so", "or", "for instance", "in addition", "nor", "however", "but", "otherwise", "therefore"],
   "<b>Working from Home</b><br>Working from home has become common in many industries. Employees save travel time, [[and]] they spend less money on transport. Companies also benefit; [[for instance]], they spend less on office space. Many employees work efficiently at home, [[so]] some firms now allow remote work permanently. Workers can stay at home every day, [[or]] they can divide their week between home and the office.<br><br>Remote work also has disadvantages. Some employees feel isolated; [[in addition]], they find it difficult to separate work from family life. Home offices are not always quiet, [[nor]] are they always well equipped. Employees need a quiet workspace; [[otherwise]], they lose concentration easily. Online meetings save time; [[however]], they cannot fully replace face-to-face communication. Remote work offers clear benefits, [[but]] it requires strong self-discipline. Clear rules help both sides; [[therefore]], companies should set them from the start."),
 ]),
 ("Exercise 5", "Complete the passages with the words in the boxes. Use each word once.", "Hoàn thành các đoạn văn với các từ trong khung. Mỗi từ dùng một lần.", [
  (["because", "who", "where", "although", "that", "when", "unless", "so that", "if", "whose"],
   "<b>Studying Abroad</b><br>Every year, thousands of Vietnamese students study abroad [[because]] overseas universities offer modern facilities and internationally recognised degrees. International students, [[who]] often live far from their families, need strong support networks. Many of them choose cities [[where]] living costs are reasonable. [[Although]] tuition fees are high, many families consider the investment worthwhile. Research shows [[that]] graduates with international experience find jobs more easily.<br><br>[[When]] these graduates return home, they bring new skills to the local workforce. However, [[unless]] students prepare carefully, they may struggle with a new culture. Many students work part-time [[so that]] they can cover their living expenses. Students [[whose]] families cannot afford the fees often apply for scholarships. [[If]] governments offered more scholarships, more students would have this opportunity."),
  (["since", "which", "what", "even though", "how", "before", "after", "while", "until", "whether"],
   "<b>Green Spaces in Cities</b><br>Green spaces are important [[since]] they improve both physical and mental health. Parks, [[which]] provide shade and clean air, make cities more pleasant places to live. [[What]] many residents want is a safe place to exercise near their homes. [[Even though]] land in city centres is expensive, many councils still create new parks. Planners observe [[how]] people move through public spaces.<br><br>[[Before]] a new park opens, engineers test the soil and the water supply. [[After]] the park opens, the number of visitors usually rises quickly. [[While]] older residents enjoy quiet walks, younger people prefer sports facilities. Young trees need regular watering [[until]] their roots grow deep. Researchers still debate [[whether]] green roofs are worth the cost."),
 ]),
]

# shuffle options so that the correct answer (listed first above) is spread evenly over A–D
rng = random.Random(20261208)
EXS = []
for title, en, vn, items in EX:
    pos = ([0, 1, 2, 3] * ((len(items) + 3) // 4))[:len(items)]
    rng.shuffle(pos)
    out = []
    for (stem, opts, why), p in zip(items, pos):
        wrong = opts[1:]; rng.shuffle(wrong)
        o = wrong[:p] + [opts[0]] + wrong[p:]
        out.append((stem, o, p, why))
    EXS.append((title, en, vn, out))

import re
def render_mc(title, en, vn, items):
    h = f'<h3 class="exh">{title} <span class="vi">· {vn}</span></h3><p>{en}</p>'
    for i, (stem, opts, ans, why) in enumerate(items):
        one = " one" if max(len(o) for o in opts) > 28 else ""
        bt = "".join(f'<button data-j="{j}">{"ABCD"[j]}. {html.escape(o)}</button>' for j, o in enumerate(opts))
        st = f'{i+1}. {html.escape(stem).replace("______", "<span class=gap>______</span>")}' if stem else f"{i+1}."
        h += f'<div class="q" data-a="{ans}" data-w="{html.escape(why)}"><p class="s">{st}</p><div class="opts{one}">{bt}</div><div class="fb"></div></div>'
    return h

def render_gap(title, en, vn, passages):
    n = [0]
    def rep(m):
        n[0] += 1
        return f'<span class="gn">({n[0]})</span><input class="gi" data-a="{html.escape(m.group(1).lower())}" aria-label="gap {n[0]}" autocomplete="off" spellcheck="false">'
    h = f'<h3 class="exh">{title} <span class="vi">· {vn}</span></h3><p>{en}</p>'
    for box_words, text in passages:
        wb = "".join(f"<span>{w}</span>" for w in box_words)
        h += f'<div class="gset"><div class="wbox">{wb}</div><div class="passage">{re.sub(r"[[](?:[[])(.+?)]]", rep, text)}</div><button class="chk">Check answers · Kiểm tra</button><p class="gs"></p></div>'
    return h

secs = ""
for L, en, vn, body in S:
    secs += f'<section class="card"><h2><span class="n">{L}</span><span>{en} <span class="vn">· {vn}</span></span></h2>{body}</section>'
prac = "".join(render_mc(*e) for e in EXS) + "".join(render_gap(*g) for g in GAPS)
total = sum(len(e[3]) for e in EXS)
ngaps = prac.count('class="gi"')

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lesson.css")).read()
JS = """<script>(function(){var done=0,right=0,tot=%d,sc=document.getElementById('score');
document.querySelectorAll('.q').forEach(function(q){var a=+q.dataset.a,o=q.querySelector('.opts'),fb=q.querySelector('.fb'),ans=false;
o.querySelectorAll('button').forEach(function(b){b.onclick=function(){if(ans)return;ans=true;done++;var j=+b.dataset.j;
if(j===a){b.classList.add('ok');right++}else{b.classList.add('no');o.children[a].classList.add('ok')}
fb.innerHTML=(j===a?'✓ Correct. ':'✗ Answer: '+'ABCD'[a]+'. ')+q.dataset.w;fb.classList.add('show');
sc.textContent='Multiple choice: '+right+' / '+done+' correct ('+(tot-done)+' left)';}});});
document.querySelectorAll('.gset').forEach(function(s){s.querySelector('.chk').onclick=function(){var r=0,g=s.querySelectorAll('.gi');
g.forEach(function(i){var v=i.value.trim().toLowerCase().replace(/\\s+/g,' ');var ok=v===i.dataset.a;i.classList.toggle('ok',ok);i.classList.toggle('no',!ok);if(ok)r++;else i.title='Answer: '+i.dataset.a});
s.querySelector('.gs').textContent=r+' / '+g.length+' correct'+(r<g.length?' — hover over a red gap to see the answer.':'.');};});})();</script>""" % total
