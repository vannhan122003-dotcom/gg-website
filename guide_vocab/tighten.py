"""Shorten the pauses inside each line (speech itself is untouched): tighten.py <voice> -> <voice>_t/ and <voice>_t.json"""
import json, os, sys
import numpy as np, soundfile as sf

V, out = sys.argv[1], sys.argv[1] + '_t'
os.makedirs(out, exist_ok=True)
J = json.load(open(V + '.json'))
KEEP = 0.18      # longest silence left inside a line, seconds
for x in J:
    a, sr = sf.read('%s/%s.aiff' % (V, x['k']))
    h = sr // 100
    e = np.array([np.sqrt(np.mean(a[i:i + h] ** 2)) for i in range(0, len(a), h)])
    quiet = e < e.max() * 0.03
    keep = np.ones(len(a), bool)
    i = 0
    while i < len(quiet):
        j = i
        while j < len(quiet) and quiet[j]:
            j += 1
        n = j - i
        limit = int(KEEP * 100) if i and j < len(quiet) else 3      # edges: 30 ms is enough
        if n > limit:
            cut = (n - limit) * h
            mid = (i * h + min(j * h, len(a))) // 2
            keep[max(0, mid - cut // 2):mid + cut // 2] = False
        i = max(j, i + 1)
    b = a[keep]
    sf.write('%s/%s.aiff' % (out, x['k']), b, sr, subtype='PCM_16')
    x['d'] = len(b) / sr
json.dump(J, open(out + '.json', 'w'), ensure_ascii=False)
print(V, 'speech now', round(sum(x['d'] for x in J), 1), 's')
