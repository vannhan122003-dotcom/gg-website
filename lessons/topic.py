#!/usr/bin/python3
"""Topic Vocabulary maker.
  ./topic.py <topic>            check the content, record the voice, build a preview in lessons/preview/
  ./topic.py <topic> publish    check, build and put it on the website (only after Mr. Nhan approves the preview)
A topic = topics/<topic>/topic.json + a photo. <topic> is the web address name, e.g. food-and-the-environment."""
import asyncio, base64, html, io, json, os, random, re, subprocess, sys

D = os.path.dirname(os.path.abspath(__file__))
read = lambda *p: open(os.path.join(*p), encoding='utf8').read()
esc = html.escape
bare = lambda x: re.sub(r'<[^>]+>|[*~]', '', x)


def check(t, folder):
    """Return the list of problems; nothing is built while there is one."""
    bad = []
    say = bad.append
    words, colls = t['words'], t['collocations']
    items = words + colls
    keys = [x['w'] for x in items]
    if len(words) != 15 or len(colls) != 5:
        say('need 15 words and 5 collocations (have %d and %d)' % (len(words), len(colls)))
    if len(set(keys)) != len(keys):
        say('a word or collocation is listed twice')
    text = ' '.join(bare(e) for e, v in t['passage']).lower()
    if not 180 <= len(text.split()) <= 230:
        say('passage should be about 200 words (has %d)' % len(text.split()))
    for x in items:
        k = x['w']
        if len(x['examples']) != 2 or not all(k.lower() in bare(e).lower() for e in x['examples']):
            say('%s: needs two examples that contain it' % k)
        if x['cloze'].count('____') != 1:
            say('%s: its sentence needs one ____' % k)
        if k.lower() not in text:
            say('%s: not in the passage' % k)
    marked = {m.lower() for e, v in t['passage'] for m in re.findall(r'[*~](.+?)[*~]', e)}
    for w in words:
        if w['w'].lower() not in marked:
            say('%s: not highlighted in the passage' % w['w'])
    for k in marked:
        if k not in [w['w'].lower() for w in words] and k not in t['extras']:
            say('%s: highlighted in the passage but has no Vietnamese meaning' % k)
    used = [b['type'] for b in blocks(t, folder)]
    if 'tf' in used and len(t['true_false']) != 5 or any(a not in ('TRUE', 'FALSE', 'NOT GIVEN') for s, a, why in t['true_false']):
        say('need 5 True / False / Not Given statements')
    gaps = re.findall(r'\[(.+?)\|(.+?)\]', t['summary'])
    if 'summary' in used and len(gaps) != 5 or any(not re.search(r'\b%s\b' % re.escape(a.lower()), text) or ' ' in a for a, why in gaps):
        say('summary: need 5 gaps, each ONE word taken from the passage')
    rb = blocks(t, folder)
    total, extra_english = 0, []
    for block in rb:
        kind = block['type']
        if kind == 'tf':
            total += block.get('use', 5)
        elif kind == 'summary':
            total += 5
        else:
            total += len(block['items'])
            extra_english += [x for row in block['items'] for x in (row[:3] if kind == 'mcq' else row[:2]) for x in (x if isinstance(x, list) else [x])] + block.get('extra', [])
            if kind in ('completion', 'short') and any(' ' in a or not re.search(r'\b%s\b' % re.escape(a.lower()), text) for x, a, why in block['items']):
                say(kind + ': every answer must be ONE word from the passage')
            if kind == 'completion' and any(x.count('____') != 1 for x, a, why in block['items']):
                say('completion: each sentence needs one ____')
            if kind == 'mcq' and any(len(set(w + [a])) != 4 for x, a, w, why in block['items']):
                say('mcq: need four different options')
    if total != 10 or not 2 <= len(rb) <= 3:
        say('reading: need 10 questions in 2 or 3 types (has %d in %d)' % (total, len(rb)))
    mc = t['multiple_choice']
    if len(mc) != 10 or len({k for k, o in mc}) != 10 or any(k not in keys or len(set(o)) != 3 or k in o for k, o in mc):
        say('multiple choice: need 10 different items, each with 3 different wrong answers')
    fill = re.findall(r'{(.+?)}', t['fill'])
    if len(fill) != 10 or len(set(fill)) != 10 or any(f not in keys for f in fill):
        say('gap passage: need 10 different items from the list, in {braces}')
    for k, s in t.get('dictation', {}).items():
        if k not in keys or k.lower() not in s.lower() or len(s.split()) > 9:
            say('dictation %s: a short sentence (9 words at most) that contains it' % k)
    if 'dictation' in t and len(t['dictation']) != len(keys):
        say('dictation: need one sentence for every word and collocation')
    if len(t['writing']) != 15:
        say('need 15 writing tasks')
    english = ' '.join([text, t['summary'], t['fill']] + [x['cloze'] + ' '.join(x['examples']) for x in items]
                       + [s for s, a, w in t['true_false']] + [m for w, m in t['writing']])
    english = ' '.join([english] + extra_english)
    personal = re.findall(r'\b(?:I|[Mm]y|[Ww]e|[Oo]ur|[Hh]e|[Ss]he|[Hh]is|[Hh]er)\b', re.sub(r'\[.+?\|.+?\]|<[^>]+>', '', english))
    if personal:
        say('no personal words in lessons: ' + ', '.join(sorted(set(personal))))
    if not os.path.isfile(os.path.join(folder, t['photo'])):
        say('photo not found: ' + t['photo'])
    return bad


def photo(path):
    from PIL import Image, ImageOps
    im = Image.open(path)
    if im.size == (960, 420) and os.path.getsize(path) <= 200_000:
        return open(path, 'rb').read()
    out = io.BytesIO()   # re-saving also drops the camera data
    ImageOps.fit(im.convert('RGB'), (960, 420), centering=(0.5, 0.65)).save(out, 'JPEG', quality=78, optimize=True)
    return out.getvalue()


async def voice(folder, keys):
    path = os.path.join(folder, 'audio.json')
    a = json.load(open(path)) if os.path.isfile(path) else {}
    missing = [k for k in keys if k not in a]
    if missing:
        import edge_tts
        for k in missing:
            data = b''
            async for c in edge_tts.Communicate(k, 'en-GB-SoniaNeural', rate='-8%').stream():
                if c['type'] == 'audio':
                    data += c['data']
            assert data, 'no sound recorded for ' + k
            a[k] = base64.b64encode(data).decode()
        json.dump(a, open(path, 'w'))
    return {k: a[k] for k in keys}


def blocks(t, folder):
    """the reading question types of this topic: reading.json, or True/False + summary"""
    f = os.path.join(folder, 'reading.json')
    return json.load(open(f, encoding='utf8')) if os.path.isfile(f) else [{'type': 'tf'}, {'type': 'summary'}]


def reading(t, folder, gapbox):
    q, n, rnd = [], 1, random.Random(11)
    radios = lambda name, opts, a, show, why: '<div data-q data-answer="%s" data-show="%s" data-why="%s">%s</div>' % (
        a, show, esc(why), ''.join('<label class="opt"><input type="radio" name="%s" value="%s"> %s</label>' % (name, v, lab) for v, lab in opts))
    card = lambda num, text, rest: '<div class="ex-card"><p><b>%d.</b> %s</p>%s</div>' % (num, text, rest)

    def head(count, how):
        q.append('<h3>Questions %d–%d</h3><p>%s</p>' % (n, n + count - 1, how))
    for b, block in enumerate(blocks(t, folder)):
        kind = block['type']
        if kind == 'tf':
            rows = t['true_false'][:block.get('use', 5)]
            head(len(rows), 'Choose TRUE, FALSE or NOT GIVEN.')
            for i, (text, a, why) in enumerate(rows):
                q.append(card(n + i, text, radios('t%d' % i, [(o, o) for o in ('TRUE', 'FALSE', 'NOT GIVEN')], a, a, why)))
        elif kind == 'summary':
            rows = re.findall(r'\[(.+?)\|(.+?)\]', t['summary'])
            head(len(rows), 'Complete the summary. Write ONE WORD from the passage.')
            num = iter(range(n, n + len(rows)))
            text = re.sub(r'\[(.+?)\|(.+?)\]', lambda m: '<b>(%d)</b> %s' % (next(num), gapbox(m[1], m[2])), t['summary'])
            q.append('<div class="ex-card"><p>%s</p></div>' % text)
        elif kind == 'mcq':
            rows = block['items']
            head(len(rows), 'Choose the correct answer, A, B, C or D.')
            for i, (text, right, wrong, why) in enumerate(rows):
                opts = [right] + wrong
                rnd.shuffle(opts)
                letter = 'ABCD'[opts.index(right)]
                q.append(card(n + i, text, radios('r%d_%d' % (b, i), [('ABCD'[k], '<b>%s.</b> %s' % ('ABCD'[k], o)) for k, o in enumerate(opts)], letter, letter, why)))
        elif kind == 'endings':
            rows = block['items']
            ends = [e for start, e, why in rows] + block['extra']
            rnd.shuffle(ends)
            letters = 'ABCDEFGH'[:len(ends)]
            head(len(rows), 'Complete each sentence with the correct ending, A–%s.' % letters[-1])
            q.append('<div class="ex-card">' + ''.join('<p><b>%s.</b> %s</p>' % (c, e) for c, e in zip(letters, ends)) + '</div>')
            for i, (start, e, why) in enumerate(rows):
                c = letters[ends.index(e)]
                sel = '<select data-q data-answer="%s" data-show="%s" data-why="%s"><option value=""></option>%s</select>' % (
                    c, c, esc(why), ''.join('<option>%s</option>' % x for x in letters))
                q.append(card(n + i, start + ' ' + sel, ''))
        else:   # completion (sentence with ____) and short answer (question)
            rows = block['items']
            head(len(rows), ('Complete each sentence.' if kind == 'completion' else 'Answer each question.') + ' Write ONE WORD from the passage.')
            for i, (text, a, why) in enumerate(rows):
                box = gapbox(a, why)
                q.append(card(n + i, text.replace('____', box) if kind == 'completion' else text + ' ' + box, ''))
        n += len(rows)
    return q


async def passage_sound(folder, title, passage):
    """title + passage in one recording, with the start time of every word of the passage"""
    whole = title + '.\n\n' + passage
    path = os.path.join(folder, 'passage.json')
    old = json.load(open(path)) if os.path.isfile(path) else {}
    if old.get('text') != whole:
        import edge_tts
        data, times, at = b'', [], 0
        async for c in edge_tts.Communicate(whole, 'en-GB-SoniaNeural', rate='-8%', boundary='WordBoundary').stream():
            if c['type'] == 'audio':
                data += c['data']
            elif c['type'] == 'WordBoundary':
                i = whole.find(c['text'], at)
                if i >= 0:
                    if i >= len(title) + 3:   # words of the title only move the search on
                        times.append([round(c['offset'] / 1e7, 2), i - len(title) - 3])
                    at = i + len(c['text'])
        assert data and len(times) > 100, 'passage sound or word times are missing'
        old = {'text': whole, 'mp3': base64.b64encode(data).decode(), 'times': times}
        json.dump(old, open(path, 'w'))
    return old


def build(t, folder):
    words, colls = t['words'], t['collocations']
    items = {x['w']: dict(k=x['w'], head='%s (%s)' % (x['w'], x['pos']) if 'pos' in x else x['w'], en=x['en'], vi=x['vi'],
                          ex=x['examples'][0], ex2=x['examples'][1], cloze=x['cloze']) for x in words + colls}
    keys = list(items)
    evi = json.load(open(os.path.join(folder, 'examples_vi.json'), encoding='utf8'))
    for k in keys:
        items[k]['exv'], items[k]['ex2v'] = evi[k]
    meaning = dict(t['extras'], **{w['w'].lower(): w['vi'] for w in words})
    mk = lambda x: re.sub(r'[*~](.+?)[*~]', lambda m: '<span class="x" data-m="%s">%s</span>' % (esc(meaning[m[1].lower()]), m[1]), x)
    passage = ' '.join('<span class="al" data-a="%d">%s</span>' % (n, mk(e)) for n, (e, v) in enumerate(t['passage']))
    vietnamese = ' '.join('<span class="al" data-a="%d">%s</span>' % (n, bare(v)) for n, (e, v) in enumerate(t['passage']))
    gapbox = lambda a, why: '<input type="text" class="gap-input" autocomplete="off" data-q data-answer="%s" data-show="%s" data-why="%s">' % (a, a, esc(why))

    q = reading(t, folder, gapbox)
    rnd = random.Random(7)   # fixed order, so saved answers stay valid after a rebuild
    E = ['<h3>Exercise 1</h3><p>Match each word or phrase with its meaning.</p>']
    n = 0
    for part in (keys[:10], keys[10:]):
        shown = part[:]
        rnd.shuffle(shown)
        let = {k: 'ABCDEFGHIJ'[i] for i, k in enumerate(shown)}
        E.append('<div class="ex-card match"><div>' + ''.join('<p><b>%s.</b> %s</p>' % (let[k], items[k]['en']) for k in shown) + '</div><div>')
        for k in part:
            n += 1
            sel = '<select data-q data-answer="%s" data-show="%s" data-why="%s"><option value=""></option>%s</select>' % (
                let[k], let[k], esc(items[k]['vi']), ''.join('<option>%s</option>' % c for c in 'ABCDEFGHIJ'))
            E.append('<p><b>%d.</b> %s %s</p>' % (n, items[k]['head'], sel))
        E.append('</div></div>')
    E.append('<h3>Exercise 2</h3><p>Choose the best answer.</p><div class="two">')
    for j, (k, others) in enumerate(t['multiple_choice']):
        opts = others + [k]
        rnd.shuffle(opts)
        right = 'ABCD'[opts.index(k)]
        n += 1
        E.append('<div class="ex-card"><p><b>%d.</b> %s</p><div data-q data-answer="%s" data-show="%s. %s" data-why="%s">%s</div></div>' % (
            n, items[k]['cloze'].replace('____', '______'), right, right, k, esc(items[k]['vi']),
            ''.join('<label class="opt"><input type="radio" name="m%d" value="%s"> <b>%s.</b> %s</label>' % (j, 'ABCD'[i], 'ABCD'[i], o) for i, o in enumerate(opts))))
    E.append('</div>')
    bank = re.findall(r'{(.+?)}', t['fill'])
    rnd.shuffle(bank)
    count = iter(range(n + 1, n + 100))
    body = re.sub(r'{(.+?)}', lambda m: '<b>(%d)</b> %s' % (next(count), gapbox(m[1], items[m[1]]['vi'])), t['fill'])
    E.append('<h3>Exercise 3</h3><p>Complete the passage. Use each word once.</p><div class="ex-card"><p><b>%s</b></p><p>%s</p></div>' % (' &nbsp;·&nbsp; '.join(sorted(bank)), body))

    send = ('<h3>Make sentences</h3><p>Write one sentence with each pair of words.</p><div class="two">'
            + ''.join('<div class="ex-card"><p class="wp"><span><b>%d.</b> %s</span><button type="button" class="hint">Gợi ý</button></p><textarea rows="2" style="width:100%%"></textarea><p class="model" hidden>%s</p></div>' % (i + 1, w, m) for i, (w, m) in enumerate(t['writing']))
            + '</div>')
    pane = lambda x: '<div class="pane"><div class="inner">%s</div></div>' % x
    speaker = ('<button type="button" id="readbtn" aria-label="Listen to the passage">'
               '<svg class="p" viewBox="0 0 24 24"><path d="M3 9v6h4l5 5V4L7 9H3z"/><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>'
               '<svg class="s" viewBox="0 0 24 24"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg></button>')
    top = ('<h2>%s ' + speaker + '</h2><img class="pic" alt="%s" src="data:image/jpeg;base64,%s"><p id="pas">%s <span style="white-space:nowrap;color:#64748b">(%d words)</span></p>') % (
        t['passage_title'], esc(t['photo_alt']), base64.b64encode(photo(os.path.join(folder, t['photo']))).decode(), passage,
        len(' '.join(bare(e) for e, v in t['passage']).split()))
    pages = ('<div class="page split">' + pane(top) + pane(''.join(q)) + '</div>'
             '<div class="page wide">' + pane('<div id="learn"></div>') + '</div>'
             '<div class="page wide">' + pane(''.join(E)) + '</div>'
             '<div class="page wide">' + pane(send) + '</div>')
    tabs = [('Reading', '#1d4ed8'), ('Learn words', '#14532d'), ('Exercises', '#0f766e'), ('Writing', '#b45309')]
    nav = '<nav>' + ''.join('<button type="button" style="--c:%s"><b>%d</b>%s</button>' % (c, i + 1, x) for i, (x, c) in enumerate(tabs)) + '</nav>'

    E_ = os.path.join(D, 'engine')
    head = read(E_, 'head.html').replace('{{PLAIN}}', read(E_, 'plain.css')).replace('{{EN}}', t['title_en']).replace('{{VN}}', t['title_vi'])
    read_ = asyncio.run(passage_sound(folder, t['passage_title'], ' '.join(bare(e) for e, v in t['passage'])))
    sent = t.get('dictation', {})   # short sentences for listen-and-write
    sounds = asyncio.run(voice(folder, keys + list(sent.values())))
    sounds.update({'s:' + k: sounds.pop(s) for k, s in sent.items()})
    data = dict(SENT=sent, READ='data:audio/mpeg;base64,' + read_['mp3'], TIMES=read_['times'], AUDIO=sounds, ITEMS=items, ROUNDS=[keys[:11], keys[11:]], NW=len(words), VI=vietnamese, VT=t['passage_title_vi'])
    js = 'var %s;\n' % ','.join('%s=%s' % (k, json.dumps(v, ensure_ascii=False)) for k, v in data.items())
    script = read(E_, 'base.js') + js + read(E_, 'features.js') + read(E_, 'words.js') + read(E_, 'read.js') + read(E_, 'export.js') + 'show(0);\n'
    # every topic keeps its own saved work in the student's browser
    script = script.replace('gg_food', 'gg_' + t['key'])
    if os.path.isfile(os.path.join(folder, 'reading.json')):
        script = script.replace('_env_v2', '_env_r2')
    return head + nav + pages + '<script>' + script + '</script></body></html>'


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__ + '\nTopics: ' + ', '.join(sorted(os.listdir(os.path.join(D, 'topics')))))
    slug = sys.argv[1]
    publish = 'publish' in sys.argv[2:]
    folder = slug if os.path.isabs(slug) else os.path.join(D, 'topics', slug)
    t = json.load(open(os.path.join(folder, 'topic.json'), encoding='utf8'))
    bad = check(t, folder)
    if bad:
        sys.exit('NOT BUILT. Fix first:\n- ' + '\n- '.join(bad))
    page = build(t, folder)
    if not publish:
        out = os.path.join(D, 'preview', 'vocab-%s.html' % os.path.basename(folder))
        open(out, 'w', encoding='utf8').write(page)
        print('preview:', out)
        if 'quiet' not in sys.argv:
            subprocess.run(['open', out])
        return
    open(os.path.join(folder, 'live.html'), 'w', encoding='utf8').write(page)
    if not t.get('published'):
        s = read(folder, 'topic.json')
        s, hits = re.subn(r'"published":\s*false', '"published": true', s)
        assert hits == 1, 'set "published": false in topic.json first'
        open(os.path.join(folder, 'topic.json'), 'w', encoding='utf8').write(s)
    subprocess.run(['python3', os.path.join(D, 'publish_vocab.py'), slug], check=True)


main()
