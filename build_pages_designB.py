#!/usr/bin/env python3
"""Give the other pages the homepage (design B) look: same header + flowing text, pastel background,
Be Vietnam Pro, white rounded cards, pill buttons. Content stays as it is.
Each page gets ONE extra container at the top (id gghdr01) holding the CSS + header; rerunning replaces it.
Backups: ~/Documents/GG website/backups/page_<id>_FULL_before_designB_20261128.json"""
import sys, json, os
sys.path.insert(0, "/Users/nhan/bin/ggweb")
import wp
from gg_sticky import STICKY
from gg_lang import LANG   # flag language switch, visitor pages

PAGES = [1710, 45, 47, 1712, 2689, 2762, 2654, 2683]
BK = "/Users/nhan/Documents/GG website/backups/"
UP = "https://ggacademy.edu.vn/wp-content/uploads/"
LOGO = UP + "2026/07/Logo-GG-1-895x1024.png"
IDP = UP + "2026/11/idp-ielts-logo.png"
SITE = "https://ggacademy.edu.vn/"
NAV = [("Trang chủ", SITE), ("Về GG", SITE + "ve-gg/"), ("Khóa học", SITE + "khoa-hoc/"), ("Góc học viên", SITE + "goc-hoc-vien/"), ("Liên hệ", SITE + "lien-he/"), ("Kiến thức Quan trọng", SITE + "kien-thuc-quan-trong/")]
nav = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV)
msgs = [("Chào mừng bạn đến với GG Academy", "Welcome to GG Academy"), ("Luyện thi IELTS &amp; TOEIC - Đà Nẵng", "IELTS &amp; TOEIC prep - Da Nang"),
        ("GG Academy - Đối tác Bạc của IDP IELTS", "GG Academy - IDP IELTS Silver Partner"), ("Thực hành Reading miễn phí", "Free Reading practice")]
one = "".join(f'<span class="vi">{a}</span><span class="en">{b}</span><b></b>' for a, b in msgs)

HTML = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
/* ===== GG design B – site pages (only pages that contain .ggb-site) ===== */
body:has(.ggb-site),body:has(.ggb-site) #page,body:has(.ggb-site) .site-content,body:has(.ggb-site) #content,body:has(.ggb-site) .ast-container{background:#C8E9EA!important}
.ggb-site{--g:#0f4d3f;--g2:#1f7a5c;--lime:#7fbf3f;--ink:#14231e;--mut:#5c6b66;font-family:"Be Vietnam Pro",system-ui,sans-serif;color:var(--ink);line-height:1.5}
.ggb-site *{box-sizing:border-box}
.ggb-site a{text-decoration:none;color:inherit}
.ggb-site img{display:block;max-width:100%;height:auto}
.ggb-site .wrap{max-width:1140px;margin:0 auto;padding:0 24px}
.ggb-site .hdr{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:16px 0}
.ggb-site .logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px}
.ggb-site .logo img{height:40px;width:auto}
.ggb-site .nav{display:flex;gap:20px;font-weight:500;font-size:15px;white-space:nowrap}.ggb-site .logo{white-space:nowrap;flex-shrink:0}.ggb-site .wrap:has(>.hdr){max-width:1380px}@media(max-width:1600px){.ggb-site .nav{gap:14px;font-size:14.5px}}@media(max-width:1440px){.ggb-site .hdr .lock{zoom:.85}.ggb-site .nav{gap:11px;font-size:14px}}@media(max-width:1240px){.ggb-site .hdr .lock{zoom:.72}.ggb-site .logo{font-size:16px}.ggb-site .nav{gap:9px;font-size:13.5px}}
.ggb-site .nav a{padding:4px 2px;border-bottom:2px solid transparent}
.ggb-site .nav a:hover{color:var(--g2)}
.ggb-site .nav a.on{color:var(--g);font-weight:700;border-bottom-color:var(--lime)}
.ggb-site .lock{display:flex;flex-direction:column;align-items:flex-end;gap:5px}
.ggb-site .lock small{font-size:11px;color:var(--mut);font-weight:500}
.ggb-site .lrow{display:flex;align-items:center;gap:12px;padding:7px 14px;border-radius:14px;background:linear-gradient(135deg,#fff 0%,#eef0f2 50%,#dfe3e7 100%);border:1px solid #d9dee2;box-shadow:0 3px 10px rgba(0,0,0,.06)}
.ggb-site .lgg{height:30px;width:auto}
.ggb-site .lsp{font-size:10.5px;font-weight:800;letter-spacing:1.2px;line-height:1.2;color:#4a5158;text-align:center;padding:0 12px;border-left:1px solid #c7cdd2;border-right:1px solid #c7cdd2}
.ggb-site .lidp{height:22px;width:auto}
.ggb-site .burger{display:none;background:none;border:0;font-size:26px;line-height:1;color:var(--ink);cursor:pointer;padding:4px 6px}
.ggb-site .mnav{display:none}
.ggb-site .mnav.open{display:flex;flex-direction:column;gap:2px;background:#fff;border-radius:16px;padding:10px;margin-bottom:10px;box-shadow:0 8px 24px rgba(0,0,0,.08)}
.ggb-site .mnav a{padding:12px 14px;border-radius:10px;font-weight:600}
.ggb-site .mq{position:relative;overflow:hidden;padding:12px 0;border-radius:999px;background:rgba(255,255,255,.75);border:1px solid rgba(26,91,216,.12);box-shadow:0 4px 18px rgba(20,33,61,.06);-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);margin:4px 0 18px}
.ggb-site .mq__t{display:flex;width:max-content;align-items:center;gap:14px;animation:ggmq2 40s linear infinite;white-space:nowrap}
.ggb-site .mq:hover .mq__t{animation-play-state:paused}
.ggb-site .mq .vi{font-size:17px;font-weight:700;background:linear-gradient(90deg,#E8335E,#FF9A00);-webkit-background-clip:text;background-clip:text;color:transparent}
.ggb-site .mq .en{font-size:16px;font-weight:500;color:#1A5BD8;opacity:.85}
.ggb-site .mq b{width:6px;height:6px;border-radius:50%;background:linear-gradient(135deg,#FF9A00,#1FA2FF);margin:0 18px;flex:none}
@keyframes ggmq2{from{transform:translateX(0)}to{transform:translateX(calc(-50% - 7px))}}
@media (prefers-reduced-motion:reduce){.ggb-site .mq__t{animation:none}}
@media(max-width:1024px){.ggb-site .nav{display:none}.ggb-site .burger{display:block}}
@media(max-width:760px){.ggb-site .lock small{display:none}.ggb-site .lsp{font-size:9px;padding:0 8px}.ggb-site .lgg{height:22px}.ggb-site .lidp{height:15px}.ggb-site .lrow{gap:8px;padding:6px 10px}.ggb-site .logo span{display:none}.ggb-site .wrap{padding:0 16px}}

/* --- restyle the existing Elementor content --- */
body:has(.ggb-site) .elementor .e-con.e-parent{background-color:transparent!important}
body:has(.ggb-site) .elementor-heading-title,body:has(.ggb-site) .elementor-widget-text-editor,body:has(.ggb-site) .elementor-icon-box-title,
body:has(.ggb-site) .elementor-icon-box-description,body:has(.ggb-site) .elementor-image-box-title,body:has(.ggb-site) .elementor-image-box-description,
body:has(.ggb-site) .elementor-widget-text-editor *,body:has(.ggb-site) .elementor-accordion,body:has(.ggb-site) .e-n-accordion,
body:has(.ggb-site) .elementor-button,body:has(.ggb-site) .wpcf7{font-family:"Be Vietnam Pro",system-ui,sans-serif!important}
body:has(.ggb-site) h2.elementor-heading-title{font-weight:800!important;letter-spacing:-.5px}
body:has(.ggb-site) .elementor-widget-text-editor{color:#3d4a45}
/* boxes that had a coloured background / border → white rounded cards */
body:has(.ggb-site) .e-con.e-child[data-settings*='"background_background":"classic"'],
body:has(.ggb-site) .e-con.e-child[data-settings*='"border_border"']{background-color:#fff!important;border:0!important;border-radius:24px!important;box-shadow:0 8px 24px rgba(0,0,0,.06)!important}
/* dark-green level pills (PRE/CORE IELTS, TOEIC levels) stay dark: green gradient pill, white text */
body:has(.ggb-site) .e-con.e-child.elementor-element-97c2595,body:has(.ggb-site) .e-con.e-child.elementor-element-650662d,body:has(.ggb-site) .e-con.e-child.elementor-element-999ed9b,body:has(.ggb-site) .e-con.e-child.elementor-element-8f26980,body:has(.ggb-site) .e-con.e-child.elementor-element-96ac7dd{background:linear-gradient(90deg,#0f4d3f,#1f7a5c)!important;border-radius:999px!important;box-shadow:0 6px 16px rgba(15,77,63,.22)!important}
body:has(.ggb-site) .elementor-element-97c2595 .elementor-heading-title,body:has(.ggb-site) .elementor-element-650662d .elementor-heading-title,body:has(.ggb-site) .elementor-element-999ed9b .elementor-heading-title,body:has(.ggb-site) .elementor-element-8f26980 .elementor-heading-title,body:has(.ggb-site) .elementor-element-96ac7dd .elementor-heading-title{color:#fff!important}
/* box with a background switch but no colour (IELTS "Đầu vào" under PRE only) → plain, like CORE */
body:has(.ggb-site) .e-con.e-child.elementor-element-0b6f921{background:transparent!important;box-shadow:none!important}
/* buttons → green pills */
body:has(.ggb-site) .elementor-button{border-radius:999px!important;background:linear-gradient(90deg,#0f4d3f,#1f7a5c)!important;color:#fff!important;
  border:0!important;font-weight:700!important;letter-spacing:.3px;box-shadow:0 6px 16px rgba(15,77,63,.22);transition:transform .2s}
body:has(.ggb-site) .elementor-button:hover{transform:translateY(-2px)}
body:has(.ggb-site) .elementor-button .elementor-button-text{color:#fff!important}
/* images & video softly rounded */
body:has(.ggb-site) .elementor-widget-image img,body:has(.ggb-site) .elementor-widget-video .elementor-wrapper{border-radius:20px}
/* contact form */
body:has(.ggb-site) .wpcf7 input:not([type=submit]),body:has(.ggb-site) .wpcf7 select,body:has(.ggb-site) .wpcf7 textarea{width:100%;padding:13px 14px;border-radius:12px;border:1px solid #dfe8e2;background:#fff;font-size:15px}
body:has(.ggb-site) .wpcf7 select{height:50px!important;-webkit-appearance:menulist}
body:has(.ggb-site) .wpcf7 input[type=submit]{width:100%;background:linear-gradient(90deg,#0f4d3f,#1f7a5c);color:#fff;border:0;border-radius:12px;padding:15px;font-weight:700;font-size:16px;cursor:pointer}
/* chat buttons: same animation, smaller */
body:has(.ggb-site) .wp-elce{transform:scale(.72);transform-origin:bottom right}
/* ===== CHRISTMAS 2026 banner (same as home; remove after the season: delete this block + XMAS bits) ===== */
html{overflow-x:clip}
.ggb-site .hdr{position:relative;isolation:isolate;padding:16px 0 22px;margin-bottom:12px}
.ggb-site .hsky{position:absolute;top:0;bottom:0;left:calc(50% - 50vw);width:100vw;z-index:-1;overflow:hidden;pointer-events:none;
 background:radial-gradient(1.5px 1.5px at 12% 30%,#fff9 50%,transparent),radial-gradient(1px 1px at 33% 18%,#fff8 50%,transparent),radial-gradient(1.5px 1.5px at 58% 26%,#fff7 50%,transparent),radial-gradient(1px 1px at 81% 14%,#fff9 50%,transparent),radial-gradient(1px 1px at 92% 40%,#fff7 50%,transparent),linear-gradient(180deg,#06122a 0%,#0d2547 65%,#173a63 100%)}
.ggb-site .hsky::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:12px;background:radial-gradient(28px 9px at 30px 12px,#f4f9ff 98%,transparent) 0 0/60px 12px repeat-x,linear-gradient(#0000 70%,#f4f9ff 70%)}
.ggb-site .hsky i{position:absolute;top:-14px;color:#fff;font-style:normal;line-height:1;text-shadow:0 0 4px rgba(255,255,255,.7);animation:gghsnow linear infinite}
@keyframes gghsnow{0%{transform:translate(0,0)}50%{transform:translate(12px,70px)}100%{transform:translate(-4px,150px)}}
.ggb-site .hdr .logo{background:#fff;padding:5px 16px 5px 6px;border-radius:999px;box-shadow:0 2px 10px rgba(0,0,0,.25)}
.ggb-site .hdr .logo span{color:var(--g)}
.ggb-site .hdr .nav a{color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.4)}.ggb-site .hdr .nav a:hover{color:#ffd76a}
.ggb-site .hdr .nav a.on{color:#ffd76a;border-bottom-color:#ffd76a}
.ggb-site .hdr .lock small{color:#d8e4f5}
.ggb-site .hdr .burger{color:#fff}
.ggb-site .mq2{overflow:hidden;padding:2px 0 4px;margin:-8px 0 14px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)}
.ggb-site .mq2__t{display:flex;width:max-content;align-items:center;gap:10px;animation:ggxmq 34s linear infinite;white-space:nowrap}
.ggb-site .mq2 span{font-size:14px;font-weight:700;color:#c62828;letter-spacing:.3px}
.ggb-site .mq2 span.v{color:#1b7a3a}
.ggb-site .mq2 i{font-style:normal;color:#9fc4e8;margin:0 14px;font-size:13px}
@keyframes ggxmq{from{transform:translateX(calc(-50% - 5px))}to{transform:translateX(0)}}
/* SANTA SLEIGH 2026 */
.ggb-site .hsky .santa{position:absolute;top:8px;left:0;width:230px;height:67px;pointer-events:none;animation:ggsanta 16s linear infinite,ggbob 2.4s ease-in-out infinite;filter:drop-shadow(0 0 8px rgba(255,230,160,.35))}
.ggb-site .hsky .santa img{width:100%;height:100%;display:block}
@keyframes ggsanta{0%{transform:translateX(-260px)}100%{transform:translateX(100vw)}}
@keyframes ggbob{50%{margin-top:7px}}
@media (max-width:760px){.ggb-site .hsky .santa{width:160px;height:47px;top:4px}}
@media (prefers-reduced-motion:reduce){.ggb-site .hsky .santa{animation:none;left:58%}}
@media (prefers-reduced-motion:reduce){.ggb-site .hsky i{display:none}.ggb-site .mq2__t{animation:none}}
@media (max-width:760px){.ggb-site .mq2 span{font-size:12.5px}}
/* ===== end CHRISTMAS 2026 ===== */
</style>
<div class="ggb-site"><div class="wrap">
  <div class="hdr"><div class="hsky" aria-hidden="true"></div>
    <a class="logo" href="@@SITE@@"><img src="@@LOGO@@" alt="GG Academy"><span>GG Academy</span></a>
    <nav class="nav">@@nav@@</nav>
    <div class="lock">
      <small>GG Academy tự hào là Đối tác Bạc của IDP IELTS</small>
      <div class="lrow"><img class="lgg" src="@@LOGO@@" alt="GG Academy"><span class="lsp">PROUD<br>SILVER PARTNER</span><img class="lidp" src="@@IDP@@" alt="IDP IELTS"></div>
    </div>
    <button class="burger" aria-label="Menu" onclick="this.closest('.ggb-site').querySelector('.mnav').classList.toggle('open')">☰</button>
  </div>
  <nav class="mnav">@@nav@@</nav>
  <div class="mq" aria-hidden="true"><div class="mq__t">@@one@@@@one@@</div></div>
  @@XMQ@@
</div></div>
<script>(function(){var p=location.pathname.replace(/\\/+$/,'/');var k=/\\/(ielts|toeic|tieng-anh-nen-tang|tieng-anh-giao-tiep)\\//.test(p)?'/khoa-hoc/':p;
document.querySelectorAll('.ggb-site .nav a,.ggb-site .mnav a').forEach(function(a){if(new URL(a.href).pathname===k)a.classList.add('on')});})();
(function(){var h=document.querySelector('.ggb-site .hsky');if(!h||h.querySelector('.santa'))return;var s=document.createElement('div');s.className='santa';s.setAttribute('aria-hidden','true');s.innerHTML='<img alt="" width="230" height="67" src="https://ggacademy.edu.vn/wp-content/uploads/2026/12/christmas-santa-sleigh.webp">';h.appendChild(s);})();
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;var h=document.querySelector('.ggb-site .hsky');if(!h||h.querySelector('i'))return;
for(var j=0;j<(innerWidth<760?16:34);j++){var e=document.createElement('i');e.textContent='\\u2744';
e.style.cssText='left:'+(Math.random()*100)+'%;font-size:'+(7+Math.random()*7)+'px;opacity:'+(.6+Math.random()*.4)+';animation-duration:'+(5+Math.random()*5)+'s;animation-delay:-'+(Math.random()*10)+'s';h.appendChild(e);}})();</script>
"""
xm = '<span>Merry Christmas</span><i>❄</i><span class="v">Giáng Sinh An Lành!</span><i>❄</i>'
XMQ = f'<div class="mq2" aria-hidden="true"><div class="mq2__t">{xm*4}{xm*4}</div></div>'  # CHRISTMAS 2026
for _k, _v in dict(SITE=SITE, LOGO=LOGO, IDP=IDP, nav=nav, one=one, XMQ=XMQ).items():
    HTML = HTML.replace("@@" + _k + "@@", _v)

HTML = HTML + STICKY + LANG
# One-line centred header with tabs on every page above phone width (17/12/2026), same rules as the home page.
from build_home_designB import ONE_LINE, CENTER
HTML = HTML + "<!--gg-tabs-oneline-->" + (ONE_LINE + CENTER).replace("html body .ggb ", "html body .ggb-site ")

HEADER = {"id": "gghdr01", "elType": "container", "isInner": False,
          "settings": {"content_width": "full", "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}},
          "elements": [{"id": "gghdr02", "elType": "widget", "widgetType": "html", "isInner": False, "elements": [], "settings": {"html": HTML}}]}

META_OFF = {"ast-main-header-display": "disabled", "ast-hfb-above-header-display": "disabled", "ast-hfb-below-header-display": "disabled",
            "ast-hfb-mobile-header-display": "disabled", "theme-transparent-header-meta": "disabled"}

if __name__ == "__main__":
    for pid in PAGES:
        p, _ = wp.call("GET", f"pages/{pid}?context=edit")
        bk = BK + f"page_{pid}_FULL_before_designB_20261128.json"
        if not os.path.exists(bk):  # keep the very first (original) copy
            json.dump(p, open(bk, "w"), ensure_ascii=False)
        data = json.loads(p["meta"].get("_elementor_data") or "[]")
        data = [e for e in data if e.get("id") != "gghdr01"]
        data.insert(0, HEADER)
        meta = dict(META_OFF); meta["_elementor_data"] = json.dumps(data, ensure_ascii=False)
        wp.call("POST", f"pages/{pid}", {"meta": meta})
        print("styled", pid, p["title"]["raw"])
    wp.call("DELETE", "elementor/v1/cache")
