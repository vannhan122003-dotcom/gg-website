import json,os,sys,numpy as np,soundfile as sf
from vieneu import Vieneu
src=open('tts.py').read(); ns={}; exec(src[src.index('L=['):src.index('async def')],ns)
v=Vieneu()
def run(name,**kw):
    os.makedirs(name,exist_ok=True); out=[]
    for k,t in ns['L']:
        t2=t.rstrip(',')+('.' if t.endswith(',') else ''); t2=t2[0].upper()+t2[1:]
        c=[]
        for _ in range(5):
            a=np.asarray(v.infer(t2,**kw)).squeeze(); on=np.where(np.abs(a)>0.01)[0]; a=a[max(0,on[0]-2400):on[-1]+3800]; c.append(a)
        c.sort(key=len); a=c[2]; a=a/np.abs(a).max()*0.9; sf.write(f'{name}/{k}.aiff',a,48000,subtype='PCM_16')
        out.append(dict(k=k,t=t,d=len(a)/48000)); print(name,k,[round(len(x)/48000,2) for x in c],flush=True)
    json.dump(out,open(name+'.json','w'),ensure_ascii=False); print(name,'total',round(sum(x['d'] for x in out),1))
if __name__=='__main__':
    run('trucly',voice='Trúc Ly'); run('thucdoan',voice='Thục Đoan')
