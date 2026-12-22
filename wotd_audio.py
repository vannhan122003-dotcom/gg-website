#!/usr/bin/python3
"""Record every word of word_of_day.tsv in the natural voice used for the lessons, join the clips into one mp3,
upload it, and write word_audio.json = {"url": ..., "clips": {word: [start_seconds, length_seconds]}}.
Run again after adding words (clips already recorded are reused)."""
import asyncio, base64, hashlib, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wp, wotd
import edge_tts

CACHE = os.path.join(HERE, 'word_audio_clips.json')
BYTES_PER_SECOND = 6000   # edge-tts sends 48 kbit/s constant-rate mp3


async def record(words):
    clips = json.load(open(CACHE)) if os.path.isfile(CACHE) else {}
    for n, w in enumerate(words, 1):
        if w in clips:
            continue
        data = b''
        async for c in edge_tts.Communicate(w, 'en-GB-SoniaNeural', rate='-8%').stream():
            if c['type'] == 'audio':
                data += c['data']
        assert data, 'no sound for ' + w
        clips[w] = base64.b64encode(data).decode()
        if n % 20 == 0:
            json.dump(clips, open(CACHE, 'w'))
            print(n, 'recorded', flush=True)
    json.dump(clips, open(CACHE, 'w'))
    return clips


words = [w[0] for w in wotd.words()]
clips = asyncio.run(record(words))
sprite, at = b'', {}
for w in words:
    d = base64.b64decode(clips[w])
    at[w] = [round(len(sprite) / BYTES_PER_SECOND, 3), round(len(d) / BYTES_PER_SECOND, 3)]
    sprite += d
name = 'gg-wotd-%s.mp3' % hashlib.md5(sprite).hexdigest()[:6]
req = urllib.request.Request(wp.SITE + 'wp/v2/media',
                             data=sprite, method='POST', headers={'Authorization': wp._auth(), 'Content-Type': 'audio/mpeg',
                             'Content-Disposition': 'attachment; filename="%s"' % name, 'User-Agent': 'Mozilla/5.0'})
m = json.loads(urllib.request.urlopen(req, timeout=300).read())
json.dump({'url': m['source_url'], 'clips': at}, open(os.path.join(HERE, 'word_audio.json'), 'w'), ensure_ascii=False)
print(len(at), 'words,', len(sprite) // 1024, 'KB ->', m['source_url'])
