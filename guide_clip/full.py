import asyncio,edge_tts,os,sys,json,subprocess,wave,array
src=open('tts.py').read(); ns={}; exec(src[src.index('L=['):src.index('async def')],ns)
async def m(n,v):
    os.makedirs(n,exist_ok=True)
    for k,t in ns['L']:
        for i in range(20):
            try: await edge_tts.Communicate(t,v,rate='+46%').save(f'{n}/{k}.mp3'); break
            except Exception: await asyncio.sleep(2)
        else: sys.exit('failed '+k)
    out=[]
    for k,t in ns['L']:
        subprocess.run(['afconvert','-f','WAVE','-d','LEI16',f'{n}/{k}.mp3','t.wav'],check=True)
        w=wave.open('t.wav'); a=array.array('h',w.readframes(w.getnframes())); r=w.getframerate()*w.getnchannels()
        out.append(dict(k=k,t=t,d=max(i for i in range(0,len(a),20) if abs(a[i])>250)/r+0.06))
    json.dump(out,open(f'{n}.json','w'),ensure_ascii=False); print(n,[round(x['d'],2) for x in out],round(sum(x['d'] for x in out),1))
asyncio.run(m('ava','en-US-AvaMultilingualNeural')); asyncio.run(m('emma','en-US-EmmaMultilingualNeural'))
