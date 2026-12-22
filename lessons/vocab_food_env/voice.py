"""Record the 32 words with a natural neural voice into audio.json (run once per topic)."""
import asyncio, base64, json, os, re
import edge_tts

D = os.path.dirname(os.path.abspath(__file__))
words = list(dict.fromkeys(re.findall(r'data-w="([^"]+)"', open(D + '/lesson.html', encoding='utf8').read())))


async def one(word):
    data = b''
    async for c in edge_tts.Communicate(word, 'en-GB-SoniaNeural', rate='-8%').stream():
        if c['type'] == 'audio':
            data += c['data']
    return base64.b64encode(data).decode()


async def main():
    out = {w: await one(w) for w in words}
    assert all(out.values())
    json.dump(out, open(D + '/audio.json', 'w'))
    print(len(out), 'words,', os.path.getsize(D + '/audio.json') // 1024, 'KB')


asyncio.run(main())
