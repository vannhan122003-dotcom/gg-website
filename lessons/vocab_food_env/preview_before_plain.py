"""Preview of the shorter Food lesson (15 words + 5 collocations). Writes to the Desktop only; the live lesson is untouched."""
import asyncio, base64, html, json, os, re
import edge_tts

D = os.path.dirname(os.path.abspath(__file__))
L = open(D + '/lesson.html', encoding='utf8').read()
OUT = os.path.expanduser('~/Desktop/Food and the Environment - PREVIEW.html')
plain = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x))

table = {}
for w, head, en, vi, ex in re.findall(r'<tr><td><button class="say" data-w="([^"]+)">🔊</button> <b>(.*?)</b></td><td>(.*?)</td><td>(.*?)</td><td><ul><li>(.*?)</li>', L):
    table[w] = dict(k=w, head=plain(head), en=plain(en), vi=plain(vi), ex=ex)

CLOZE = {
 'agriculture': 'In many rural regions, most jobs depend on ____.',
 'yield': 'Better seeds can increase the ____ of a rice field.',
 'fertiliser': 'Adding too much ____ to the soil can harm nearby streams.',
 'irrigation': 'Without ____, many crops could not grow in dry areas.',
 'livestock': 'Cattle, pigs and sheep are common types of ____.',
 'deforestation': 'Clearing land for farms is a leading cause of ____.',
 'emissions': 'Cleaner engines can reduce harmful ____ from lorries.',
 'biodiversity': 'A rainforest is famous for its rich ____.',
 'scarcity': 'Long droughts may result in a ____ of drinking water.',
 'supply chain': 'A delay at one port can disrupt the whole ____.',
 'packaging': 'Many supermarkets are trying to use less plastic ____.',
 'consumption': 'The ____ of processed food has risen in many cities.',
 'sustainable': 'A ____ method can be used for many years without damaging nature.',
 'incentive': 'A lower tax gives companies an ____ to recycle.',
 'regulation': 'A new ____ limits the chemicals that factories may release.',
}
COLL = [
 ('raise the yield', 'to make a field produce more', 'tăng năng suất', 'Scientists are looking for ways to <b>raise the yield</b> of wheat.', 'New methods can help farmers to ____ of each field.'),
 ('water scarcity', 'not enough water for people’s needs', 'tình trạng khan hiếm nước', '<b>Water scarcity</b> affects many dry regions.', 'Saving rainwater is one answer to ____.'),
 ('greenhouse gas emissions', 'gases that warm the planet, sent into the air', 'khí thải nhà kính', 'Transport is a major source of <b>greenhouse gas emissions</b>.', 'Governments have promised to cut ____ in order to slow climate change.'),
 ('offer an incentive', 'to give someone a reason to do something', 'đưa ra ưu đãi khuyến khích', 'Some councils <b>offer an incentive</b> to homes that separate waste.', 'Authorities may ____ to farms that use less water.'),
 ('mitigate the damage', 'to make the harm less serious', 'giảm nhẹ thiệt hại', 'Planting trees can help to <b>mitigate the damage</b>.', 'Quick action can ____ caused by floods.'),
]
ROUNDS = [['agriculture', 'yield', 'fertiliser', 'irrigation', 'scarcity', 'livestock', 'emissions', 'deforestation'] + [COLL[0][0], COLL[1][0], COLL[2][0]],
          ['biodiversity', 'supply chain', 'packaging', 'consumption', 'sustainable', 'incentive', 'regulation'] + [COLL[3][0], COLL[4][0]]]
items = {k: dict(table[k], cloze=CLOZE[k]) for k in CLOZE}
items.update({c[0]: dict(k=c[0], head=c[0], en=c[1], vi=c[2], ex=c[3], cloze=c[4]) for c in COLL})

exec(open(D + '/pairs.py', encoding='utf8').read())


def mk(x):
    return re.sub(r'[*~](.+?)[*~]', lambda m: ('<span class="x" data-m="%s">%s</span>' % (html.escape(table[m[1].lower()]['vi']), m[1])) if m[1].lower() in table else '<b>%s</b>' % m[1], x)


p = ' '.join('<span class="al" data-a="%d">%s</span>' % (n, mk(e)) for n, (e, v) in enumerate(PAIRS))
VI = ' '.join('<span class="al" data-a="%d">%s</span>' % (n, v.replace('*', '').replace('~', '')) for n, (e, v) in enumerate(PAIRS))

TF = [('Fertiliser and irrigation can lead to problems for soil and rivers.', 'TRUE', '“These methods can cause soil erosion, pollute rivers…”'),
      ('Livestock farming has little effect on wild animals.', 'FALSE', 'Chăn nuôi gây phá rừng, phá huỷ nơi sống của động vật hoang dã.'),
      ('Meat is usually transported further than fruit.', 'NOT GIVEN', 'Bài không so sánh quãng đường của thịt và trái cây.'),
      ('Fish has to be kept cold.', 'TRUE', '“Perishable goods, such as fruit and fish, must also be kept cold.”'),
      ('Farmers who protect soil and water earn more than other farmers.', 'NOT GIVEN', 'Bài chỉ nói chính phủ có thể đưa ra ưu đãi, không so sánh thu nhập.')]
GAPS = [('yield', 'tăng năng suất'), ('scarcity', 'khan hiếm nước'), ('biodiversity', 'đa dạng sinh học suy giảm'), ('packaging', 'bao bì bị vứt đi'), ('regulation', 'quy định chặt chẽ hơn')]
SUMMARY = ('Chemicals added to the soil and large amounts of water help to increase the <b>(6)</b> [0] of crops, but they can also cause water <b>(7)</b> [1]. '
           'Raising animals releases greenhouse gases and leads to the clearing of forests, so <b>(8)</b> [2] declines. Later, a great deal of <b>(9)</b> [3] is discarded soon after use. '
           'Progress is possible if governments reward careful farmers and introduce stricter <b>(10)</b> [4].')
q = ['<h3>Questions 1–5</h3><p>Choose TRUE, FALSE or NOT GIVEN.</p>']
for i, (text, a, why) in enumerate(TF):
    opts = ''.join('<label class="opt"><input type="radio" name="t%d" value="%s"> %s</label>' % (i, o, o) for o in ('TRUE', 'FALSE', 'NOT GIVEN'))
    q.append('<div class="ex-card"><p><b>%d.</b> %s</p><div data-q data-answer="%s" data-show="%s" data-why="%s">%s</div></div>' % (i + 1, text, a, a, html.escape(why), opts))
for i, (a, why) in enumerate(GAPS):
    SUMMARY = SUMMARY.replace('[%d]' % i, '<input type="text" class="gap-input" autocomplete="off" data-q data-answer="%s" data-show="%s" data-why="%s">' % (a, a, why))
q.append('<h3>Questions 6–10</h3><p>Complete the summary. Write ONE WORD from the passage.</p><div class="ex-card"><p>%s</p></div>' % SUMMARY)

WRITE = ['agriculture / raise the yield', 'livestock / greenhouse gas emissions', 'irrigation / water scarcity', 'government / offer an incentive', 'regulation / mitigate the damage']
send = ('<h3>Make sentences</h3><p>Write one sentence with each pair of words.</p>'
        + ''.join('<div class="ex-card"><p><b>%d.</b> %s</p><textarea rows="2" style="width:100%%"></textarea></div>' % (i + 1, w) for i, w in enumerate(WRITE))
        + '<div class="send"><p><b>Gởi bài cho thầy Nhân chấm</b></p><input type="text" id="sname" placeholder="Họ tên và lớp"> <button type="button" class="go" id="zs">Gửi qua Zalo</button><p id="zm"></p></div>')

import random
rnd = random.Random(7)


def gapbox(a, why):
    return '<input type="text" class="gap-input" autocomplete="off" data-q data-answer="%s" data-show="%s" data-why="%s">' % (a, a, html.escape(why))


E = ['<h3>Exercise 1</h3><p>Match each word or phrase with its meaning.</p>']
keys = list(CLOZE) + [c[0] for c in COLL]
n = 0
for part in (keys[:10], keys[10:]):
    shown = part[:]
    rnd.shuffle(shown)
    let = {k: 'ABCDEFGHIJ'[i] for i, k in enumerate(shown)}
    E.append('<div class="ex-card">' + ''.join('<p><b>%s.</b> %s</p>' % (let[k], items[k]['en']) for k in shown) + '<hr>')
    for k in part:
        n += 1
        sel = '<select data-q data-answer="%s" data-show="%s" data-why="%s"><option value=""></option>%s</select>' % (
            let[k], let[k], html.escape(items[k]['vi']), ''.join('<option>%s</option>' % c for c in 'ABCDEFGHIJ'))
        E.append('<p><b>%d.</b> %s %s</p>' % (n, items[k]['head'], sel))
    E.append('</div>')

MC = [('agriculture', ['packaging', 'scarcity', 'incentive']), ('irrigation', ['deforestation', 'packaging', 'regulation']),
      ('livestock', ['fertiliser', 'irrigation', 'packaging']), ('biodiversity', ['scarcity', 'consumption', 'incentive']),
      ('supply chain', ['biodiversity', 'fertiliser', 'incentive']), ('consumption', ['deforestation', 'irrigation', 'biodiversity']),
      ('sustainable', ['scarce', 'perishable', 'intensive']), ('raise the yield', ['water scarcity', 'offer an incentive', 'greenhouse gas emissions']),
      ('offer an incentive', ['raise the yield', 'water scarcity', 'greenhouse gas emissions']), ('mitigate the damage', ['offer an incentive', 'raise the yield', 'water scarcity'])]
E.append('<h3>Exercise 2</h3><p>Choose the best answer.</p>')
for j, (k, others) in enumerate(MC):
    opts = others + [k]
    rnd.shuffle(opts)
    right = 'ABCD'[opts.index(k)]
    E.append('<div class="ex-card"><p><b>%d.</b> %s</p><div data-q data-answer="%s" data-show="%s. %s" data-why="%s">%s</div></div>' % (
        21 + j, CLOZE.get(k, items[k]['cloze']).replace('____', '______'), right, right, k, html.escape(items[k]['vi']),
        ''.join('<label class="opt"><input type="radio" name="m%d" value="%s"> <b>%s.</b> %s</label>' % (j, 'ABCD'[i], 'ABCD'[i], o) for i, o in enumerate(opts))))

FILL = ('Farming can be made more {sustainable} without lowering the {yield} of crops. Using less chemical {fertiliser} protects rivers, and saving rainwater reduces the risk of {scarcity} in dry months. '
        'Protecting forests is equally important, because {deforestation} releases carbon, and lower {emissions} help to slow climate change. Shops can help by using less plastic {packaging}. '
        'A change in {consumption} habits, such as buying only what is needed, also matters. Finally, a clear {regulation} can stop harmful practices, while a payment or tax reduction gives farmers an {incentive} to improve.')
bank = re.findall(r'{(.+?)}', FILL)
rnd.shuffle(bank)
count = iter(range(31, 41))
body = re.sub(r'{(.+?)}', lambda m: '<b>(%d)</b> %s' % (next(count), gapbox(m[1], items[m[1]]['vi'])), FILL)
E.append('<h3>Exercise 3</h3><p>Complete the passage. Use each word once.</p><div class="ex-card"><p><b>%s</b></p><p>%s</p></div>' % (' &nbsp;·&nbsp; '.join(sorted(bank)), body))

pane = lambda x: '<div class="pane"><div class="inner">%s</div></div>' % x
pages = ('<div class="page split">' + pane('<h2>Feeding People, Protecting the Planet</h2><p id="pas">%s</p>' % p) + pane(''.join(q)) + '</div>'
         '<div class="page wide">' + pane('<div id="learn"></div>') + '</div>'
         '<div class="page wide">' + pane(''.join(E)) + '</div>'
         '<div class="page wide">' + pane(send) + '</div>')
nav = '<nav>' + ''.join('<button type="button" style="--c:%s"><b>%d</b>%s</button>' % (c, i + 1, n) for i, (n, c) in enumerate([('Reading', '#1d4ed8'), ('Learn words', '#14532d'), ('Exercises', '#0f766e'), ('Writing', '#b45309')])) + '</nav>'


async def voice():
    a = json.load(open(D + '/audio.json'))
    for k in items:
        if k not in a:
            data = b''
            async for c in edge_tts.Communicate(k, 'en-GB-SoniaNeural', rate='-8%').stream():
                if c['type'] == 'audio':
                    data += c['data']
            a[k] = base64.b64encode(data).decode()
    return {k: a[k] for k in items}

audio = asyncio.run(voice())
head = L[:L.index('<nav>')]
head = re.sub(r'(<nav[^>]*>)', r'\1', head)
script = L[L.index('<script>', L.index('<nav>')):L.index('var AUDIO=')]
feat = open(D + '/features.js', encoding='utf8').read()
feat = feat[:feat.index('  /* 4. flashcards')].replace('gg_food_env_v2', 'gg_food_preview_v3') + '})();\n'
js = 'var AUDIO=%s,ITEMS=%s,ROUNDS=%s,VI=%s;\n' % tuple(json.dumps(x, ensure_ascii=False) for x in (audio, items, ROUNDS, VI))
open(OUT, 'w', encoding='utf8').write(head + nav + pages + script + js + feat + open(D + '/preview.js', encoding='utf8').read() + 'show(0);\n</script></body></html>')
print(OUT, len(items), 'items', len(plain(p).split()), 'words in passage')
