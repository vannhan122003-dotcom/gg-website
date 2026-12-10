#!/usr/bin/env python3
"""Full-screen website pages that show Apps Script web apps in a frame (10/12/2026).
Why: opened directly at script.google.com, Google shows the banner "This application was created by a Google Apps
Script user"; inside a frame on our own site the banner is not shown. The apps' own links (getWebAppUrl) point back to
these pages, and the page passes its ?query on to the app (?level=, ?test=, &t=, ?view=...).
Rerun to rebuild; page ids are kept in app_pages.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
D = os.path.dirname(os.path.abspath(__file__))
IDS = os.path.join(D, "app_pages.json")
APPS = [  # slug, page title, Apps Script /exec address
    ("ielts-reading", "IELTS Reading Tests · Luyện đề IELTS Reading",
     "https://script.google.com/macros/s/AKfycbypw38guyi5BVzsMVd0xc_QFUDY-pzXvGLwGS2bZN47-yMHdILNZaQfcswZa0_jD6xG3Q/exec"),
    ("toeic-reading", "TOEIC Reading Tests · Luyện đề TOEIC Reading",
     "https://script.google.com/macros/s/AKfycbzbQX-pS_nzxkWK9qr8pzlmLConKPBBGSjBE4cs8NYPpo0Ri8FNevQtVnIRf7ZUrGCp7g/exec"),
    ("quan-ly-hoc-vien", "Student Management · Quản lý học viên",
     "https://script.google.com/macros/s/AKfycbzx0zK8vDQah4LCCnfFV3npIkY3JM36WtK25Y5RpB6JQ49-SWvmk75CjuQyxpHNO0br/exec"),
    ("gg-workspace", "GG Workspace · Lịch dạy và lớp học",
     "https://script.google.com/macros/s/AKfycbzx0zK8vDQah4LCCnfFV3npIkY3JM36WtK25Y5RpB6JQ49-SWvmk75CjuQyxpHNO0br/exec?view=ws"),
]
if len(sys.argv) > 1: APPS = [a for a in APPS if a[0] in sys.argv[1:]]

def html(title, exec_url):
    return f"""<!-- wp:html -->
<style>html,body{{margin:0!important;padding:0!important;height:100%;overflow:hidden;background:#fff}}
#ggapp{{position:fixed;inset:0;width:100vw;height:100vh;height:100dvh;border:0;display:block;z-index:1}}
body>*:not(#ggapp):not(script):not(style){{display:none!important}}</style>
<iframe id="ggapp" title="{title}" allow="clipboard-read; clipboard-write; fullscreen"></iframe>
<script>(function(){{var f=document.getElementById('ggapp');document.body.appendChild(f);
var b={json.dumps(exec_url)},q=location.search.slice(1);f.src=q?b+(b.indexOf('?')<0?'?':'&')+q:b;document.title={json.dumps(title.split(' · ')[0] + ' – GG Academy')};}})();</script>
<!-- /wp:html -->"""

ids = json.load(open(IDS)) if os.path.exists(IDS) else {}
for slug, title, url in APPS:
    body = {"title": title, "slug": slug, "status": "publish", "template": "elementor_canvas", "content": html(title, url)}
    if slug in ids:
        r, _ = wp.call("POST", f"wp/v2/pages/{ids[slug]}", body)
    else:
        r, _ = wp.call("POST", "wp/v2/pages", body)
        ids[slug] = r["id"]
    print(slug, r["id"], r["link"])
json.dump(ids, open(IDS, "w"), indent=1)
