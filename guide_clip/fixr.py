import json,numpy as np,soundfile as sf
from vn import v,ns
T=dict(ns['L'])
for name,ref in (('voice2','me2.wav'),('nhan','me.wav')):
    J=json.load(open(name+'.json'))
    for x in J:
        if 'Reading' not in x['t']: continue
        c=[]
        for _ in range(7):
            a=np.asarray(v.infer(x['t'].replace('Reading','Ri ding'),ref_audio=ref)).squeeze(); on=np.where(np.abs(a)>0.01)[0]; c.append(a[max(0,on[0]-2400):on[-1]+3800])
        c.sort(key=len); a=c[3]; a=a/np.abs(a).max()*0.9; sf.write(f"{name}/{x['k']}.aiff",a,48000,subtype='PCM_16'); x['d']=len(a)/48000; print(name,x['k'],[round(len(q)/48000,2) for q in c])
    json.dump(J,open(name+'.json','w'),ensure_ascii=False)
