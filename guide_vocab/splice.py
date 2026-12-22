import json, subprocess
import numpy as np, soundfile as sf

subprocess.run(['afconvert', '-f', 'WAVE', '-d', 'LEI16@48000', '-c', '1', 'gg.mp3', 'gg.wav'], check=True)


def trim(a):
    on = np.where(np.abs(a) > 0.02 * np.abs(a).max())[0]
    return a[max(0, on[0] - 600):on[-1] + 2400]


def rms(a):
    v = a[np.abs(a) > 0.02]
    return float(np.sqrt(np.mean(v ** 2)))


vi, sr = sf.read('trucly/intro.aiff')
en = trim(sf.read('gg.wav')[0])
en = np.clip(en * rms(vi) / rms(en), -0.97, 0.97)
a = np.concatenate([trim(vi), np.zeros(int(0.03 * sr)), en])
sf.write('trucly/intro.aiff', a, sr, subtype='PCM_16')
J = json.load(open('trucly.json'))
for x in J:
    if x['k'] == 'intro':
        x['d'] = len(a) / sr
json.dump(J, open('trucly.json', 'w'), ensure_ascii=False)
print('intro', round(len(a) / sr, 2), 's')
