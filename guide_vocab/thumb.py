"""Thumbnail for the clip, 1280x720 design rendered at 2x -> thumb.html"""
import base64, io
from PIL import Image


def uri(im):
    b = io.BytesIO()
    im.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


quiz = Image.open('shots/type9.png').crop((783, 326, 2064, 802))
read = Image.open('shots/reading.png').crop((0, 196, 1400, 1620))
logo = Image.open('biglogo.png')
html = """<!doctype html><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1280px;height:720px;overflow:hidden;font-family:-apple-system,system-ui,sans-serif;color:#fff;background:linear-gradient(135deg,#2a6fd0 0%%,#1d4f91 55%%,#153a6e 100%%);position:relative}
.logo{position:absolute;left:64px;top:44px;display:flex;align-items:center;gap:14px;background:#fff;border-radius:16px;padding:10px 20px 10px 14px;color:#153a6e;font-size:28px;font-weight:800}
.logo img{height:56px}
h1{position:absolute;left:62px;top:168px;font-size:106px;line-height:1.08;font-weight:900;letter-spacing:-2px;text-shadow:0 6px 18px rgba(0,0,0,.25)}
h1 b{color:#ffd23f;font-weight:900}
.tag{position:absolute;left:64px;top:486px;background:#ffd23f;color:#14305c;font-size:36px;font-weight:800;padding:12px 24px;border-radius:14px}
.row{position:absolute;left:66px;bottom:52px;font-size:31px;font-weight:700;letter-spacing:.3px}
.card{position:absolute;border-radius:20px;background:#fff;overflow:hidden;box-shadow:0 26px 60px rgba(0,0,0,.38)}
.card img{display:block;width:100%%}
.a{right:-40px;top:46px;width:500px;height:470px;transform:rotate(4deg)}
.b{right:38px;bottom:56px;width:600px;transform:rotate(-3deg);border:7px solid #ffd23f}
</style>
<div class="logo"><img src="%s">GG Academy</div>
<h1>TỪ VỰNG<br>THEO <b>CHỦ ĐỀ</b></h1>
<div class="tag">IELTS &amp; Academic English</div>
<div class="row">Đọc · Nghe · Gõ từ · Bài tập</div>
<div class="card a"><img src="%s"></div>
<div class="card b"><img src="%s"></div>
""" % (uri(logo), uri(read), uri(quiz))
open('thumb.html', 'w', encoding='utf8').write(html)
