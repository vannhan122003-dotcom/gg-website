#!/usr/bin/env python3
"""«Ôn bài cũ» page: design B header (from build_pages_designB) + intro + 4 KNOWLEDGE buttons
(Grammar / Vocabulary / Pronunciation / IELTS Structures; was by level until 08/12/2026). Each button opens its level panel (lesson cards go in LESSONS later).
Rerun to rebuild. Page id is stored in onbai_page.json after the first run."""
import sys, json, os
sys.path.insert(0, "/Users/nhan/bin/ggweb")
import wp
from build_pages_designB import HEADER, META_OFF

IDF = "/Users/nhan/bin/ggweb/onbai_page.json"
LEVELS = [  # key, button label, colour class, panel intro — 2026-12-08: by KNOWLEDGE, not by level (levels overlapped); 09/12 order: IELTS Structures, IELTS Vocabulary, TOEIC (user)
    ("structures", "Cấu trúc IELTS · IELTS Structures", "lc", "Ôn lại cấu trúc câu, đoạn văn, mở bài, Writing Task 1 & 2 và các phần thi Speaking."),
    ("vocabulary", "Từ vựng IELTS theo chủ đề · Topic Vocabulary", "lp", "Ôn lại từ vựng học thuật theo chủ đề IELTS: giáo dục, môi trường, công nghệ, sức khỏe…"),
    ("grammar", "Ngữ pháp TOEIC Reading · TOEIC Reading Grammar", "lf", "Các chủ điểm ngữ pháp thường gặp trong TOEIC Reading Part 5 và Part 6."),
]
LESSONS = {"grammar": [], "vocabulary": [], "pronunciation": [], "structures": []}  # (title, url) — filled as lessons go online

SEC_URL = {"grammar": "/kien-thuc-quan-trong/toeic-reading-grammar/", "vocabulary": "/vocabulary/", "pronunciation": "/kien-thuc-quan-trong/pronunciation/", "structures": "/kien-thuc-quan-trong/ielts-structures/"}
# 2026-12-08: each button opens its own section page (user: "each button will direct to new page"); lessons live under the sections (lessons/publish.py)
IMG = {"vocabulary": "https://ggacademy.edu.vn/wp-content/uploads/2026/12/kien-thuc-tu-vung.jpg",
       "grammar": "https://ggacademy.edu.vn/wp-content/uploads/2026/12/kien-thuc-ngu-phap-toeic-reading.jpg",
       "structures": "https://ggacademy.edu.vn/wp-content/uploads/2026/12/kien-thuc-cau-truc-ielts.jpg"}
# 2026-12-08: three SQUARE buttons with the course illustrations (user)
btns = "".join(f'<a class="ob-b {c}" href="{SEC_URL[k]}"><img src="{IMG[k]}" alt="{t.split(" · ")[0]}" loading="lazy"><span class="ob-t"><span>{t.split(" · ")[0]}</span><small>{t.split(" · ")[1]}</small></span></a>' for k, t, c, _ in LEVELS)
panels = ""
HTML = """<style>
.ob{font-family:"Be Vietnam Pro",system-ui,sans-serif;color:#14231e;max-width:1000px;margin:0 auto;padding:26px 24px 60px;text-align:center}
.ob *{box-sizing:border-box}
.ob h1{font-size:40px;font-weight:800;letter-spacing:-.8px;margin:6px 0 10px;color:#0f4d3f}
.ob .ob-lead{font-size:17px;color:#3d4a45;margin:0 auto 28px;max-width:640px}
.ob .ob-row{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;max-width:960px;margin:0 auto}
.ob .ob-b span{display:block}
.ob .ob-b{all:unset;display:flex;flex-direction:column;justify-content:center;text-decoration:none!important;box-sizing:border-box;cursor:pointer;min-width:210px;padding:20px 24px;border-radius:16px;font-size:20px!important;font-weight:800!important;
  letter-spacing:.4px!important;text-transform:uppercase;color:#fff!important;text-align:center;box-shadow:0 8px 20px rgba(0,0,0,.14);transition:transform .2s,box-shadow .2s,filter .2s}
.ob .ob-b:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(0,0,0,.18)}
.ob .ob-b.on{outline:4px solid #fff;outline-offset:-4px;transform:translateY(-3px)}
.ob .lf{background:linear-gradient(135deg,#7fbf3f,#1f7a5c)!important}
.ob .lp{background:linear-gradient(135deg,#FF9A00,#E8335E)!important}
.ob .lc{background:linear-gradient(135deg,#1FA2FF,#1A5BD8)!important}
.ob .lx{background:linear-gradient(135deg,#a66bff,#6a3fd1)!important}
.ob .ob-p{margin-top:30px;background:#fff;border-radius:24px;box-shadow:0 8px 24px rgba(0,0,0,.06);padding:28px 30px;text-align:left}
.ob .ob-p h2{font-size:26px;font-weight:800;margin:0 0 4px;color:#0f4d3f}
.ob .ob-i{color:#5c6b66;margin:0 0 16px}
.ob .ob-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
.ob .ob-l{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:14px 16px;border-radius:14px;background:#f3f8f6;font-weight:600;color:#14231e;text-decoration:none}
.ob .ob-l span{font-size:13px;color:#1f7a5c;white-space:nowrap}
.ob .ob-l:hover{background:#e3f1ea}
.ob .ob-e{color:#5c6b66;font-style:italic;margin:0}
@media(max-width:760px){.ob h1{font-size:30px}.ob .ob-lead{font-size:15.5px}.ob .ob-row{grid-template-columns:1fr}.ob .ob-b{width:100%;min-width:0;font-size:17px!important;padding:18px}.ob .ob-p{padding:22px 18px}}
/* square buttons 08/12 */
.ob .ob-row{display:grid;grid-template-columns:repeat(3,260px);gap:26px;justify-content:center;max-width:none}
.ob .ob-b{all:unset;box-sizing:border-box;cursor:pointer;display:flex!important;flex-direction:column;aspect-ratio:1/1;width:260px;min-width:0;padding:0!important;border-radius:22px;overflow:hidden;background:#fff!important;box-shadow:0 10px 26px rgba(0,0,0,.12);transition:transform .2s,box-shadow .2s;text-decoration:none!important}
.ob .ob-b:hover{transform:translateY(-4px);box-shadow:0 16px 32px rgba(0,0,0,.18)}
.ob .ob-b img{display:block;width:100%;flex:1 1 auto;min-height:0;object-fit:contain;background:#fff;padding:14px 12px 6px}
.ob .ob-t{flex:none;display:flex;flex-direction:column;justify-content:center;height:84px;padding:10px 12px;color:#fff;text-align:center}
.ob .lf .ob-t{background:linear-gradient(135deg,#7fbf3f,#1f7a5c)}.ob .lp .ob-t{background:linear-gradient(135deg,#FF9A00,#E8335E)}.ob .lc .ob-t{background:linear-gradient(135deg,#1FA2FF,#1A5BD8)}
.ob .ob-t span{font-size:16px!important;font-weight:800;letter-spacing:.3px;text-transform:uppercase;line-height:1.25}
.ob .ob-t small{display:block;font-size:13px!important;font-weight:600;margin-top:3px;opacity:.95}
.ob .lf,.ob .lp,.ob .lc{background:#fff!important}
@media(max-width:900px){.ob .ob-row{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.ob .ob-b{width:auto}.ob .ob-t{height:72px;padding:6px 6px}.ob .ob-t span{font-size:13px!important}.ob .ob-t small{font-size:11px!important}.ob .ob-b img{padding:8px 6px 4px}}
@media(max-width:560px){.ob .ob-row{grid-template-columns:repeat(2,minmax(0,1fr))}.ob .ob-b:last-child{grid-column:1/-1;width:calc(50% - 6px);justify-self:center}}
/* 09/12: every title on ONE line, same size on all three cards (scales with card width) */
.ob .ob-b{container-type:inline-size}
.ob .ob-t span{white-space:nowrap;letter-spacing:0!important;font-size:min(15px,6cqi)!important}
.ob .ob-t small{white-space:nowrap;font-size:min(13px,6.4cqi)!important}
</style>
<div class="ob">
<h1>Kiến thức Quan trọng</h1>
<p class="ob-lead">Xem lại các bài học quan trọng của khóa học tại GG Academy. Chọn mảng kiến thức bạn muốn ôn:</p>
<div class="ob-row">@@BTNS@@</div>
@@PANELS@@
</div>
<script>(function(){var m={grammar:'/kien-thuc-quan-trong/toeic-reading-grammar/',vocabulary:'/vocabulary/',structures:'/kien-thuc-quan-trong/ielts-structures/'};
var h=location.hash.slice(1);if(m[h])location.replace(m[h]);})();</script>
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
    text = "Kiến thức Quan trọng – xem lại ngữ pháp, từ vựng, phát âm và cấu trúc IELTS đã học tại GG Academy."
    if os.path.exists(IDF):
        pid = json.load(open(IDF))["id"]
        wp.call("POST", f"pages/{pid}", {"meta": meta, "content": text, "title": "Kiến thức Quan trọng"})
    else:
        p, _ = wp.call("POST", "pages", {"title": "Ôn bài cũ", "slug": "kien-thuc-quan-trong", "status": "draft", "content": text, "meta": meta})
        pid = p["id"]; json.dump({"id": pid}, open(IDF, "w"))
    wp.call("DELETE", "elementor/v1/cache")
    p, _ = wp.call("GET", f"pages/{pid}?context=edit")
    print(pid, p["status"], p["link"])
