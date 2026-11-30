#!/usr/bin/env python3
"""Về GG page (1710): "THÀNH VIÊN CÔNG TY G&G" section (container ggmem01), placed after the
Sứ mệnh/Tầm nhìn/Giá trị row (047fc43) and before the teachers board. Rerun after editing.
Photos = portraits from G&G profile 030626 (media 3084–3090, see gg_members_media.json).
Backup before first push: ~/Documents/GG website/backups/page_1710_FULL_20261129_before_members.json"""
import sys, json, html
sys.path.insert(0, "/Users/nhan/bin/ggweb")
import wp

M = json.load(open("/Users/nhan/bin/ggweb/gg_members_media.json"))
MEMBERS = [  # (media key, name, role, [short info lines])
    ("pham-bich-ha", "Mrs. Phạm Bích Hà", "Chủ tịch HĐQT", []),
    ("bui-y-lan", "ThS. Bùi Ý Lan", "Tổng giám đốc · Chuyên gia đào tạo tiếng Anh Kids",
     ["Thạc sĩ Ngôn ngữ Anh – Đại học Đà Nẵng", "Giám đốc đại diện Quỹ Lerici (Ý) tại Mỹ Sơn"]),
    ("le-thi-thao-ty", "Mrs. Lê Thị Thảo Ty", "Trưởng ban tài chính", []),
    ("dinh-thi-doan-huong", "TS. Đinh Thị Đoan Hương", "Chuyên gia giáo dục mầm non quốc tế",
     ["Tiến sĩ GD mầm non – ĐH Victoria (New Zealand)", "Trưởng ngành GD mầm non – ĐH Đông Á", "Sáng lập hệ thống mầm non Monties"]),
    ("phan-tran-thanh-truc", "TS. Phan Trần Thanh Trúc", "Chuyên gia đào tạo ESG, STEM",
     ["Tiến sĩ – ĐH Công nghệ Quốc gia Đài Bắc (Đài Loan)", "Giảng viên ĐH Xây dựng Miền Trung"]),
    ("pham-minh-man", "ThS. Phạm Minh Mận", "Chuyên gia giáo dục STEM & Art quốc tế", []),
    ("pham-van-nhan", "Mr. Phạm Văn Nhân", "Giám đốc Trung tâm Ngoại ngữ GG · Chuyên gia IELTS",
     ["IELTS 8.0 · Cử nhân Ngôn ngữ Anh"]),
]

CSS = """<style>
.ggmem{max-width:1140px;margin:0 auto;padding:10px 16px 6px;font-family:'Be Vietnam Pro',sans-serif}
.ggmem h2{margin:0 0 8px;text-align:center;font-size:30px;font-weight:700;color:#084433;line-height:1.25;letter-spacing:0;text-transform:none}
.ggmem .sub{text-align:center;color:#3d5a4c;font-size:16px;margin:0 auto 26px;max-width:720px}
.ggmem .grid{display:flex;flex-wrap:wrap;justify-content:center;gap:22px}
.ggmem .card{width:240px;background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 6px 22px rgba(8,68,51,.10);border:1px solid rgba(8,68,51,.06);transition:transform .25s,box-shadow .25s}
.ggmem .card:hover{transform:translateY(-4px);box-shadow:0 12px 30px rgba(8,68,51,.16)}
.ggmem .ph{aspect-ratio:4/5;background:#d9dcdb;overflow:hidden}
.ggmem .ph img{width:100%;height:100%;object-fit:cover;object-position:50% 18%;display:block;border-radius:0!important}
.ggmem .tx{padding:14px 16px 16px}
.ggmem .nm{font-size:16.5px;font-weight:700;color:#084433;margin:0;line-height:1.3;text-align:center}
.ggmem .rl{font-size:13.5px;font-weight:600;color:#3f8f2f;margin:0 0 8px;line-height:1.4}
.ggmem ul{margin:0;padding:0;list-style:none}
.ggmem li{font-size:13px;color:#4a5a52;line-height:1.45;padding-left:12px;position:relative;margin:3px 0}
.ggmem li:before{content:"";position:absolute;left:0;top:.6em;width:5px;height:5px;border-radius:50%;background:#8fca6e}
@media(max-width:760px){.ggmem h2{font-size:24px}.ggmem .sub{font-size:14.5px;margin-bottom:18px}
 .ggmem .grid{gap:12px}.ggmem .card{width:calc(50% - 6px)}.ggmem .tx{padding:10px 11px 12px}
 .ggmem .nm{font-size:14.5px}.ggmem .rl{font-size:12.5px}.ggmem li{font-size:12px}}
</style>"""

cards = []
for key, name, role, info in MEMBERS:
    # 29/11: user wants name + title (TS./ThS./Mr./Mrs.) only — role/info kept above but not shown
    cards.append(f'<div class="card"><div class="ph"><img src="{M[key]["url"]}" alt="{html.escape(name)}" loading="lazy" width="608" height="760"></div>'
                 f'<div class="tx"><p class="nm">{html.escape(name)}</p></div></div>')
HTML = CSS + ('<div class="ggmem"><h2>THÀNH VIÊN CÔNG TY G&amp;G</h2>'
              '<p class="sub">Đội ngũ lãnh đạo và chuyên gia của Công ty Cổ phần Giáo dục Bền vững G&amp;G</p>'
              '<div class="grid">' + "".join(cards) + '</div></div>')

SECTION = {"id": "ggmem01", "elType": "container", "isInner": False,
           "settings": {"content_width": "full", "padding": {"unit": "px", "top": "30", "right": "0", "bottom": "10", "left": "0", "isLinked": False}},
           "elements": [{"id": "ggmem02", "elType": "widget", "widgetType": "html", "isInner": False, "elements": [], "settings": {"html": HTML}}]}

if __name__ == "__main__":
    p, _ = wp.call("GET", "pages/1710?context=edit")
    data = json.loads(p["meta"]["_elementor_data"])
    data = [e for e in data if e.get("id") != "ggmem01"]
    i = next(k for k, e in enumerate(data) if e.get("id") == "047fc43")
    data.insert(i + 1, SECTION)
    wp.call("POST", "pages/1710", {"meta": {"_elementor_data": json.dumps(data, ensure_ascii=False)}})
    wp.call("DELETE", "elementor/v1/cache")
    print("members section pushed to page 1710")
