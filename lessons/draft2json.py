#!/usr/bin/python3
"""drafts/<web-name>.txt (one line per item) -> topics/<web-name>/topic.json
Sections: header line, [W] word|pos|meaning|vi|example|example|sentence with ____  [C] same without pos
[P] english|vietnamese  [X] word|vi  [TF] statement|answer|why  [S] summary with [answer=why]
[MC] item|wrong;wrong;wrong  [F] passage with {items}  [WR] key words|model sentence"""
import json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
for slug in sys.argv[1:]:
    sec, key = {}, 'H'
    for line in open(os.path.join(D, 'drafts', slug + '.txt'), encoding='utf8'):
        line = line.strip()
        if not line:
            continue
        if re.fullmatch(r'\[[A-Z]+\]', line):
            key = line[1:-1]
        else:
            sec.setdefault(key, []).append(line)
    num, k, en, vi, pt, ptv, alt = sec['H'][0].split('|')
    bold = lambda w, s: re.sub('(?i)(%s)' % re.escape(w), r'<b>\1</b>', s, count=1)

    def item(line, pos):
        f = line.split('|')
        w = f.pop(0)
        p = f.pop(0) if pos else None
        m, v, e1, e2, c = f
        d = dict(w=w, en=m, vi=v, examples=[bold(w, e1), bold(w, e2)], cloze=c)
        if p:
            d['pos'] = p
        return d
    t = dict(number=int(num), key=k, title_en=en, title_vi=vi, passage_title=pt, passage_title_vi=ptv, photo='photo.jpg', photo_alt=alt, published=False,
             words=[item(x, True) for x in sec['W']], collocations=[item(x, False) for x in sec['C']],
             extras=dict(x.split('|') for x in sec['X']), passage=[x.split('|') for x in sec['P']],
             true_false=[x.split('|') for x in sec.get('TF', [])], summary=re.sub(r'\[([^\]=]+)=([^\]]+)\]', r'[\1|\2]', ' '.join(sec.get('S', []))),
             multiple_choice=[[a, b.split(';')] for a, b in (x.split('|') for x in sec['MC'])], fill=' '.join(sec['F']),
             writing=[x.split('|') for x in sec['WR']])
    old = os.path.join(D, 'topics', slug, 'topic.json')
    if os.path.isfile(old):
        t['published'] = json.load(open(old, encoding='utf8'))['published']
    os.makedirs(os.path.dirname(old), exist_ok=True)
    out = []
    for a, v in t.items():
        if isinstance(v, list):
            out.append(' %s: [\n%s\n ]' % (json.dumps(a), ',\n'.join('  ' + json.dumps(x, ensure_ascii=False) for x in v)))
        else:
            out.append(' %s: %s' % (json.dumps(a), json.dumps(v, ensure_ascii=False)))
    open(old, 'w', encoding='utf8').write('{\n' + ',\n'.join(out) + '\n}\n')
    print(slug, 'ok')
