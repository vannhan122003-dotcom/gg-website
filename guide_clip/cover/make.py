import base64
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
html=f'''<!DOCTYPE html><meta charset=utf-8><style>
*{{margin:0;box-sizing:border-box}}
body{{width:1920px;height:1080px;overflow:hidden;position:relative;font-family:"Be Vietnam Pro";background:#FFCB05;color:#0F4C3A}}
.rays{{position:absolute;inset:-900px;background:repeating-conic-gradient(from 0deg at 46% 54%,#FFD83D 0 7deg,#FFC400 7deg 14deg)}}
.glow{{position:absolute;inset:0;background:radial-gradient(circle at 66% 52%,#FFF3B0 0,#FFE36Acc 22%,#FFD00000 52%)}}
.t{{position:absolute;left:-40px;bottom:-250px;width:960px;filter:drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 18px 26px #0005)}}
.logo{{position:absolute;right:56px;top:32px;background:#fff;border-radius:60px;padding:12px 32px 12px 22px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:38px}}
.logo img{{height:62px}}
.h{{position:absolute;left:800px;top:168px;font-weight:900;font-size:104px;line-height:1;letter-spacing:-3px;white-space:nowrap}}
.score{{position:absolute;left:960px;top:252px;white-space:nowrap;font-weight:900;line-height:1;letter-spacing:-14px;color:#0F4C3A}}
.q{{font-size:500px;color:#E3182D;-webkit-text-stroke:26px #fff;paint-order:stroke fill;display:inline-block;transform:rotate(-7deg);filter:drop-shadow(0 14px 0 #0003)}}
.n{{font-size:300px;-webkit-text-stroke:22px #fff;paint-order:stroke fill;filter:drop-shadow(0 12px 0 #0003)}}
.b{{position:absolute;left:800px;top:782px;background:#0F4C3A;color:#fff;font-weight:900;font-size:84px;letter-spacing:-2px;line-height:1;padding:30px 44px 36px;border-radius:26px;transform:rotate(-2deg);white-space:nowrap}}
.b b{{color:#FFD83D;font-weight:900}}
.f{{position:absolute;left:806px;top:988px;font-weight:800;font-size:42px;letter-spacing:-.5px;white-space:nowrap}}
</style><div class=rays></div><div class=glow></div>
<div class=score><span class=q>?</span><span class=n>/40</span></div>
<img class=t src="{b('cut2.png')}">
<div class=logo><img src="{b('biglogo.png')}">GG Academy</div>
<div class=h>60 PHÚT. 40 CÂU.</div>
<div class=b>BẠN ĐÚNG <b>MẤY CÂU?</b></div><div class=f>IELTS Reading miễn phí · ggacademy.edu.vn</div>'''
open('cover.html','w').write(html)
