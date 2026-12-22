"""Slim locked menu bar shared by the homepage and the other pages.
Appears (slides down) after the visitor scrolls past the big header; hides again at the top."""
SITE = "https://ggacademy.edu.vn/"
UP = SITE + "wp-content/uploads/"
LOGO = UP + "2026/07/Logo-GG-1-895x1024.png"
IDP = UP + "2026/11/idp-ielts-logo.png"
IELTS_R = "https://ggacademy.edu.vn/ielts-reading/"
TOEIC_R = "https://ggacademy.edu.vn/toeic-reading/"
NAV = [("Trang chủ", SITE), ("Về GG", SITE + "ve-gg/"), ("Khóa học", SITE + "khoa-hoc/"), ("Góc học viên", SITE + "goc-hoc-vien/"), ("Liên hệ", SITE + "lien-he/"), ("Kiến thức Quan trọng", SITE + "kien-thuc-quan-trong/")]
_nav = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV)

STICKY = """
<style>
.ggs{position:fixed;left:0;right:0;top:0;z-index:9990;transform:translateY(-110%);transition:transform .3s ease;
  background:rgba(255,255,255,.92);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:0 4px 18px rgba(20,35,30,.10);
  font-family:"Be Vietnam Pro",system-ui,sans-serif;color:#14231e}
body.admin-bar .ggs{top:32px}
.ggs.show{transform:translateY(0)}
/* «Ôn bài cũ» menu item: last, set apart, always yellow + catchy; reacts on hover / click / current page */
:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"]{background:linear-gradient(135deg,#FFE14D,#FFC107)!important;color:#3a2a00!important;text-shadow:none!important;
  font-weight:800!important;padding:7px 16px!important;border-radius:999px!important;border-bottom:0!important;margin-left:12px;margin-right:14px;align-self:center;
  box-shadow:0 3px 12px rgba(255,193,7,.55);animation:ggob 2.4s ease-in-out infinite;white-space:nowrap;display:inline-block;
  transition:transform .18s ease,filter .18s ease,background .18s ease!important}
:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"]:hover{transform:translateY(-2px) scale(1.05);filter:brightness(1.07);animation-play-state:paused;box-shadow:0 8px 20px rgba(255,193,7,.7)}
:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"]:active{transform:scale(.94);filter:brightness(.95)}
:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"].on{background:linear-gradient(135deg,#FFD23F,#FFB300)!important;color:#0f4d3f!important;animation:none;
  box-shadow:0 0 0 3px #fff,0 0 0 5px #0f4d3f,0 6px 16px rgba(15,77,63,.3)}
:is(.ggb,.ggb-site) .mnav a[href$="/kien-thuc-quan-trong/"],.ggs .mn a[href$="/kien-thuc-quan-trong/"]{margin:6px 0 0;text-align:center}
:is(.ggb,.ggb-site) .nav,.ggs .nv{align-items:center!important}
@keyframes ggob{0%,100%{box-shadow:0 3px 12px rgba(255,193,7,.45)}50%{box-shadow:0 3px 20px 4px rgba(255,193,7,.85)}}
@media (prefers-reduced-motion:reduce){:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"]{animation:none}}
.ggs *{box-sizing:border-box}
.ggs a{text-decoration:none;color:inherit}
.ggs .in{max-width:1140px;margin:0 auto;padding:0 24px;height:60px;display:flex;align-items:center;gap:20px}
.ggs .lg{display:flex;align-items:center;gap:8px;font-weight:800;font-size:16px;white-space:nowrap}
.ggs .lg img{height:32px;width:auto}
.ggs .nv{display:flex;gap:20px;font-size:14.5px;font-weight:500;margin-left:auto}
.ggs .nv a:hover{color:#1f7a5c}
.ggs .nv a.on{color:#0f4d3f;font-weight:700}
.ggs .in{max-width:1260px;gap:14px}.ggs .nv{gap:14px}.ggs .nv a,.ggs .idp,.ggs .rd{white-space:nowrap;flex:none}
@media(min-width:1025px) and (max-width:1200px){html body .ggs .idp{zoom:.72}.ggs .lg{font-size:14px}.ggs .rdb{font-size:12.5px!important;padding:8px 11px!important}.ggs .in{gap:10px;padding:0 14px}.ggs .nv{gap:10px;font-size:13.5px}}
.ggs .idp{display:flex;align-items:center;gap:8px;padding:5px 10px;border-radius:10px;background:linear-gradient(135deg,#fff,#e9ecef);border:1px solid #dde2e6}
.ggs .idp span{font-size:9px;font-weight:800;letter-spacing:1px;color:#4a5158;line-height:1.15;text-align:center}
.ggs .idp img{height:15px;width:auto}
.ggs .rd{position:relative}
.ggs .rdb{border:0;cursor:pointer;font-family:"Be Vietnam Pro",system-ui,sans-serif!important;letter-spacing:0!important;text-transform:none!important;line-height:1.2;font-size:14px;font-weight:800;color:#fff!important;padding:10px 16px;border-radius:999px;white-space:nowrap;
  background:linear-gradient(90deg,#FF9A00,#E8335E 55%,#1A5BD8);box-shadow:0 6px 14px rgba(232,51,94,.25)}
.ggs .rdm{display:none;position:absolute;right:0;top:calc(100% + 8px);background:#fff;border-radius:14px;padding:8px;min-width:230px;box-shadow:0 12px 30px rgba(0,0,0,.15)}
.ggs .rd.open .rdm{display:block}
.ggs .rdm a{display:block;padding:12px 14px;border-radius:10px;font-weight:700;font-size:14px;color:#fff;margin:4px 0}
.ggs .rdm .i{background:linear-gradient(90deg,#FF9A00,#E8335E)}.ggs .rdm .t{background:linear-gradient(90deg,#1FA2FF,#1A5BD8)}
.ggs .bg{display:none;background:none;border:0;font-size:24px;cursor:pointer;color:#14231e;padding:4px}
.ggs .mn{display:none}
.ggs .mn.open{display:flex;flex-direction:column;padding:6px 16px 14px;max-width:1140px;margin:0 auto}
.ggs .mn a{padding:11px 10px;border-radius:10px;font-weight:600}
@media(max-width:1024px){.ggs .nv,.ggs .idp{display:none}.ggs .bg{display:block}.ggs .rd{margin-left:auto}}
@media(max-width:760px){.ggs .in{padding:0 14px;height:56px;gap:10px}.ggs .lg span{display:none}.ggs .rdb{font-size:13px;padding:9px 13px}}
@media(max-width:782px){body.admin-bar .ggs{top:46px}}
</style>
<div class="ggs" id="ggs" aria-hidden="true">
  <div class="in">
    <a class="lg" href="@@SITE@@"><img src="@@LOGO@@" alt="GG Academy"><span>GG Academy</span></a>
    <nav class="nv">@@NAV@@</nav>
    <div class="idp"><span>SILVER<br>PARTNER</span><img src="@@IDP@@" alt="IDP IELTS"></div>
    <div class="rd"><button class="rdb" type="button">Làm bài Reading ▾</button>
      <div class="rdm"><a class="i" href="@@IELTS@@" target="_blank" rel="noopener">Thực hành IELTS Reading</a><a class="t" href="@@TOEIC@@" target="_blank" rel="noopener">Thực hành TOEIC Reading</a></div></div>
    <button class="bg" type="button" aria-label="Menu">☰</button>
  </div>
  <nav class="mn">@@NAV@@</nav>
</div>
<script>(function(){
var s=document.getElementById('ggs'); if(!s||s.dataset.ok) return; s.dataset.ok=1; document.body.appendChild(s);
var rd=s.querySelector('.rd'), mn=s.querySelector('.mn');
s.querySelector('.rdb').onclick=function(e){e.stopPropagation();rd.classList.toggle('open');};
s.querySelector('.bg').onclick=function(e){e.stopPropagation();mn.classList.toggle('open');};
document.addEventListener('click',function(){rd.classList.remove('open');});
var p=location.pathname.replace(/\\/+$/,'/'), k=/\\/(ielts|toeic|tieng-anh-nen-tang|tieng-anh-giao-tiep)\\//.test(p)?'/khoa-hoc/':p;
s.querySelectorAll('.nv a,.mn a').forEach(function(a){if(new URL(a.href).pathname===k)a.classList.add('on')});
function upd(){var on=window.scrollY>170; s.classList.toggle('show',on); s.setAttribute('aria-hidden',on?'false':'true');
  if(!on){rd.classList.remove('open');mn.classList.remove('open');}}
window.addEventListener('scroll',upd,{passive:true}); upd();
})();</script>
"""
for _k, _v in dict(SITE=SITE, LOGO=LOGO, IDP=IDP, NAV=_nav, IELTS=IELTS_R, TOEIC=TOEIC_R).items():
    STICKY = STICKY.replace("@@" + _k + "@@", _v)
