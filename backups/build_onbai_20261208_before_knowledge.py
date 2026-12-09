#!/usr/bin/env python3
"""«Ôn bài cũ» page: design B header (from build_pages_designB) + intro + 3 level buttons
(Foundation / Pre / Core IELTS). Each button opens its level panel (lesson cards go in LESSONS later).
Rerun to rebuild. Page id is stored in onbai_page.json after the first run."""
import sys, json, os
sys.path.insert(0, "/Users/nhan/bin/ggweb")
import wp
from build_pages_designB import HEADER, META_OFF

IDF = "/Users/nhan/bin/ggweb/onbai_page.json"
LEVELS = [  # key, button label, colour class, panel intro
    ("foundation", "Foundation IELTS", "lf", "Ôn lại các bài học của khóa Foundation IELTS."),
    ("pre", "Pre IELTS", "lp", "Ôn lại các bài học của khóa Pre IELTS."),
    ("core", "Core IELTS", "lc", "Ôn lại các bài học của khóa Core IELTS."),
]
LESSONS = {"foundation": [], "pre": [], "core": []}  # (title, url) — filled as lessons go online

btns = "".join(f'<button class="ob-b {c}" data-k="{k}" aria-controls="ob-{k}">{t}</button>' for k, t, c, _ in LEVELS)
def panel(k, t, intro):
    items = LESSONS[k]
    body = ("".join(f'<a class="ob-l" href="{u}">{n}<span>Ôn bài →</span></a>' for n, u in items)
            if items else '<p class="ob-e">Bài ôn tập đang được cập nhật.</p>')
    return f'<section class="ob-p" id="ob-{k}" hidden><h2>{t}</h2><p class="ob-i">{intro}</p><div class="ob-g">{body}</div></section>'
panels = "".join(panel(k, t, i) for k, t, _, i in LEVELS)

HTML = """<style>
.ob{font-family:"Be Vietnam Pro",system-ui,sans-serif;color:#14231e;max-width:1000px;margin:0 auto;padding:26px 24px 60px;text-align:center}
.ob *{box-sizing:border-box}
.ob h1{font-size:40px;font-weight:800;letter-spacing:-.8px;margin:6px 0 10px;color:#0f4d3f}
.ob .ob-lead{font-size:17px;color:#3d4a45;margin:0 auto 28px;max-width:640px}
.ob .ob-row{display:flex;gap:18px;justify-content:center;flex-wrap:wrap}
.ob .ob-b{all:unset;box-sizing:border-box;cursor:pointer;min-width:250px;padding:22px 30px;border-radius:16px;font-size:20px!important;font-weight:800!important;
  letter-spacing:.4px!important;text-transform:uppercase;color:#fff!important;text-align:center;box-shadow:0 8px 20px rgba(0,0,0,.14);transition:transform .2s,box-shadow .2s,filter .2s}
.ob .ob-b:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(0,0,0,.18)}
.ob .ob-b.on{outline:4px solid #fff;outline-offset:-4px;transform:translateY(-3px)}
.ob .lf{background:linear-gradient(135deg,#7fbf3f,#1f7a5c)!important}
.ob .lp{background:linear-gradient(135deg,#FF9A00,#E8335E)!important}
.ob .lc{background:linear-gradient(135deg,#1FA2FF,#1A5BD8)!important}
.ob .ob-p{margin-top:30px;background:#fff;border-radius:24px;box-shadow:0 8px 24px rgba(0,0,0,.06);padding:28px 30px;text-align:left}
.ob .ob-p h2{font-size:26px;font-weight:800;margin:0 0 4px;color:#0f4d3f}
.ob .ob-i{color:#5c6b66;margin:0 0 16px}
.ob .ob-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
.ob .ob-l{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:14px 16px;border-radius:14px;background:#f3f8f6;font-weight:600;color:#14231e;text-decoration:none}
.ob .ob-l span{font-size:13px;color:#1f7a5c;white-space:nowrap}
.ob .ob-l:hover{background:#e3f1ea}
.ob .ob-e{color:#5c6b66;font-style:italic;margin:0}
@media(max-width:760px){.ob h1{font-size:30px}.ob .ob-lead{font-size:15.5px}.ob .ob-b{width:100%;min-width:0;font-size:17px!important;padding:18px}.ob .ob-p{padding:22px 18px}}
</style>
<div class="ob">
<h1>Ôn bài cũ</h1>
<p class="ob-lead">Xem lại các bài học quan trọng của khóa học tại GG Academy. Chọn trình độ của bạn:</p>
<div class="ob-row">@@BTNS@@</div>
@@PANELS@@
</div>
<script>(function(){var r=document.querySelector('.ob');if(!r)return;
function show(k,push){r.querySelectorAll('.ob-p').forEach(function(p){p.hidden=p.id!=='ob-'+k});
r.querySelectorAll('.ob-b').forEach(function(b){b.classList.toggle('on',b.dataset.k===k)});
if(push)history.replaceState(null,'','#'+k);}
r.querySelectorAll('.ob-b').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k,true);
document.getElementById('ob-'+b.dataset.k).scrollIntoView({behavior:'smooth',block:'nearest'})})});
var h=location.hash.slice(1);if(['foundation','pre','core'].indexOf(h)>-1)show(h,false);})();</script>
""".replace("@@BTNS@@", btns).replace("@@PANELS@@", panels)

BODY = {"id": "obai001", "elType": "container", "isInner": False,
        "settings": {"content_width": "full", "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}},
        "elements": [{"id": "obai002", "elType": "widget", "widgetType": "html", "isInner": False, "elements": [], "settings": {"html": HTML}}]}

if __name__ == "__main__":
    meta = dict(META_OFF)
    meta.update({"_elementor_edit_mode": "builder", "_elementor_template_type": "wp-page", "_elementor_page_settings": {"hide_title": "yes"},
                 "site-sidebar-layout": "no-sidebar", "site-content-layout": "page-builder", "ast-site-content-layout": "full-width-container",
                 "site-post-title": "disabled", "ast-featured-img": "disabled",
                 "_elementor_data": json.dumps([HEADER, BODY], ensure_ascii=False)})
    text = "Ôn bài cũ – xem lại các bài học quan trọng của khóa Foundation IELTS, Pre IELTS và Core IELTS tại GG Academy."
    if os.path.exists(IDF):
        pid = json.load(open(IDF))["id"]
        wp.call("POST", f"pages/{pid}", {"meta": meta, "content": text})
    else:
        p, _ = wp.call("POST", "pages", {"title": "Ôn bài cũ", "slug": "on-bai-cu", "status": "draft", "content": text, "meta": meta})
        pid = p["id"]; json.dump({"id": pid}, open(IDF, "w"))
    wp.call("DELETE", "elementor/v1/cache")
    p, _ = wp.call("GET", f"pages/{pid}?context=edit")
    print(pid, p["status"], p["link"])
