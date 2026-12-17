import numpy as np, soundfile as sf, librosa
from sea_g2p import SEAPipeline
from vieneu import Vieneu
v=Vieneu(); p=SEAPipeline(lang='vi')
def forms(x,r):
    a=librosa.lpc(x*np.hamming(len(x)),order=12); z=[q for q in np.roots(a) if q.imag>0]; f=sorted((np.angle(q)*r/2/np.pi,-np.log(abs(q))*r/np.pi) for q in z); f=[a for a,b in f if a>180 and b<500]; return f[:2] if len(f)>1 else None
def vowel(a):   # last word: first strong vowel of the final 0.6 s
    a=librosa.resample(np.asarray(a).squeeze().astype(float),orig_sr=48000,target_sr=10000); a=np.append(a[0],a[1:]-.95*a[:-1]); on=np.where(abs(a)>0.02*abs(a).max())[0][-1]; s=a[max(0,on-5500):on]
    F=[forms(s[i:i+250],10000) for i in range(0,len(s)-250,100)]; return F
R={}
for w in ['Reading','Riiding','Ri đing','Ri-đinh','Rí đinh','Ri ding','Red đinh']:
    print(w,'->',p.run('Các bạn luyện '+w+'.'))
    f1=[];f2=[]
    for n in range(8):
        a=v.infer('Các bạn luyện '+w+'.',voice=None,ref_audio='me2.wav'); sf.write(f'../vn/{w}_{n}.wav',a,48000)
        F=[x for x in vowel(a)[4:26] if x]; f1.append(np.median([x[0] for x in F])); f2.append(np.median([x[1] for x in F]))
    print('   F1',np.round(f1).astype(int),'median',int(np.median(f1)),' F2',int(np.median(f2)),flush=True)
