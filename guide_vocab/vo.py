"""Record the narration: several takes per line, keep the liveliest, then lift pitch and pace a little.
Run: HF_HOME=~/bin/VieNeu/models ~/bin/VieNeu/venv/bin/python vo.py"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from vieneu import Vieneu
from lines import LINES

SR = 48000
# the engine guesses IELTS as 'eelts'
SAY = {'gg': 'dʒˈiː dʒˈiː', 'ielts': 'ˈaɪ ˈɛlts', 'writing': 'ɹˈaɪtɪŋ'}      # default has a soft t: sounds like 'reading'
v = Vieneu()


def liveliness(a):
    """higher = more movement in the pitch, and a higher voice"""
    f0 = []
    for i in range(0, len(a) - 2048, 960):
        x = a[i:i + 2048]
        if np.sqrt(np.mean(x * x)) < 0.03:
            continue
        x = x - x.mean()
        c = np.fft.irfft(np.abs(np.fft.rfft(x, 4096)) ** 2)[:600]
        lag = 110 + int(np.argmax(c[110:600]))      # 80-436 Hz
        if c[lag] > 0.4 * c[0]:
            f0.append(12 * np.log2(SR / lag / 100))
    if len(f0) < 5:
        return -99
    lo, mid, hi = np.percentile(f0, [15, 50, 85])
    return (hi - lo) + 0.5 * mid


for name, kw, cents, rate in (('mine', dict(ref_audio='../guide_clip/me2.wav'), 170, 1.07), ('trucly', dict(voice='Trúc Ly'), 80, 1.06)):
    if name != 'trucly':      # he chose the female voice
        continue
    os.makedirs(name, exist_ok=True)
    old = {x['k']: x for x in json.load(open(name + '.json'))} if sys.argv[1:] else {}
    out = []
    for k, chunks in LINES:
        text = chunks.replace('|', ' ')
        if sys.argv[1:] and k not in sys.argv[1:]:
            out.append(old[k]); continue
        spoken = text
        takes = []
        for _ in range(7):
            a = np.asarray(v.infer(spoken, temperature=0.9, phoneme_dict=SAY, **kw)).squeeze()
            on = np.where(np.abs(a) > 0.01)[0]
            takes.append(a[max(0, on[0] - 1200):on[-1] + 2400])
        med = float(np.median([len(t) for t in takes]))
        good = [t for t in takes if 0.85 * med <= len(t) <= 1.15 * med] or takes      # drop cut-off or rambling takes
        best = max(good, key=liveliness)
        sf.write('t.wav', best / np.abs(best).max() * 0.9, SR, subtype='PCM_16')
        subprocess.run(['./shift', 't.wav', '%s/%s.aiff' % (name, k), str(cents), str(rate)], check=True)
        d = sf.info('%s/%s.aiff' % (name, k)).duration
        out.append(dict(k=k, t=text, d=d))
        print(name, k, round(d, 2), round(float(liveliness(best)), 1), flush=True)
    json.dump(out, open(name + '.json', 'w'), ensure_ascii=False)
    print(name, 'total', round(sum(x['d'] for x in out), 1))
