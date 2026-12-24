#!/usr/bin/env python3
"""Publish «Kiến thức Quan trọng» lessons to ggacademy.edu.vn.
Structure: hub /kien-thuc-quan-trong/ (page 3119, build_onbai.py) → section pages (children of 3119) → lesson pages (children of a section).
Usage:  python3 publish.py                 # sections + every lesson in LESSONS (rebuilds previews first)
Only lessons APPROVED by Mr. Nhan go in LESSONS. ids are kept in pages.json / media.json."""
import json, os, re, subprocess, sys, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(D))
import wp
from build_pages_designB import HEADER, META_OFF

HUB_ID = 3119
SITE = "https://ggacademy.edu.vn"
SECTIONS = [  # slug, English, Vietnamese, colour class, intro (EN, VN)
    ("ielts-structures", "IELTS Structures", "Cấu trúc IELTS", "lc", "Sentence structures, paragraphs, introductions, Writing Task 1 and Speaking.", "Cấu trúc câu, đoạn văn, mở bài, Writing Task 1 và Speaking."),
    ("vocabulary", "Topic Vocabulary", "Từ vựng theo chủ đề", "lp", "Academic vocabulary by topic.", "Từ vựng học thuật theo chủ đề."),
    ("toeic-reading-grammar", "TOEIC Reading Grammar", "Ngữ pháp TOEIC Reading", "lf", "Grammar points that often appear in TOEIC Reading Parts 5 and 6.", "Các chủ điểm ngữ pháp thường gặp trong TOEIC Reading Part 5 và Part 6."),
]
LESSONS = [  # section slug, lesson slug, English title, Vietnamese title, builder script, preview file, meta description
    ("ielts-structures", "four-types-of-sentences", "Four Types of Sentences", "Bốn loại câu trong tiếng Anh",
     "four_types_of_sentences.py", "four-types-of-sentences.html",
     "Câu đơn, câu ghép, câu phức và câu ghép phức trong tiếng Anh: quy tắc, ví dụ và hơn 120 câu luyện tập – GG Academy."),
    ("ielts-structures", "sentence-problems", "Sentence Problems", "Các lỗi về câu",
     "sentence_problems.py", "sentence-problems.html",
     "Câu vụn, câu dài lê thê, câu dính liền, lỗi nối câu bằng dấu phẩy, câu thiếu thành phần và lỗi cấu trúc song song: cách nhận biết, cách sửa và hơn 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "hedging", "Hedging", "Ngôn ngữ thận trọng",
     "hedging.py", "hedging.html",
     "Hedging – ngôn ngữ thận trọng trong IELTS Writing: trạng từ, lượng từ, động từ khuyết thiếu, động từ và cụm từ, kèm ví dụ có dịch nghĩa và hơn 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "coherence-and-cohesion", "Coherence and Cohesion", "Tính mạch lạc và liên kết",
     "coherence_cohesion.py", "coherence-and-cohesion.html",
     "Coherence và cohesion trong IELTS Writing: sắp xếp ý hợp lý, từ thay thế, đại từ nhất quán và tránh lặp từ, kèm ví dụ có dịch nghĩa và 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "topic-sentences-and-concluding-sentences", "Topic Sentences and Concluding Sentences", "Câu chủ đề và câu kết đoạn",
     "topic_sentences.py", "topic-sentences.html",
     "Câu chủ đề có trọng tâm và câu kết đoạn trong IELTS Writing Task 2: chủ đề và ý kiểm soát, tìm ý, cụm danh từ, khi nào cần câu kết đoạn, kèm ví dụ có dịch nghĩa và hơn 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "paragraph-structure", "Paragraph Structure", "Cấu trúc đoạn văn",
     "paragraph_structure.py", "paragraph-structure.html",
     "Cấu trúc đoạn thân bài IELTS Writing Task 2: câu chủ đề, câu triển khai (giải thích, ví dụ, kết quả) và từ nối, kèm đoạn văn mẫu có dịch nghĩa và hơn 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "the-introduction", "The Introduction", "Mở bài",
     "introduction.py", "introduction.html",
     "Cách viết mở bài IELTS Writing Task 2: câu dẫn, câu luận đề, mở bài đầy đủ và mở bài hai câu, kèm ví dụ có dịch nghĩa và hơn 80 câu luyện tập – GG Academy."),
    ("ielts-structures", "the-conclusion", "The Conclusion", "Kết bài",
     "conclusion.py", "conclusion.html",
     "Cách viết kết bài IELTS Writing Task 2: nhắc lại các quan điểm, câu bình luận cuối, các lỗi cần tránh và cách kết bài khớp với mở bài, kèm ví dụ có dịch nghĩa và hơn 80 câu luyện tập – GG Academy."),
    ("ielts-structures", "writing-task-2-opinion-essays", "Writing Task 2: Opinion Essays", "Bài luận nêu quan điểm",
     "opinion_essay.py", "opinion-essay.html",
     "Cách viết IELTS Writing Task 2 dạng nêu quan điểm (agree or disagree): chọn lập trường, lập dàn ý, chuỗi ý, ba bài mẫu có dịch nghĩa và hơn 80 câu luyện tập – GG Academy."),
    ("ielts-structures", "writing-task-2-discussion-essays", "Writing Task 2: Discussion Essays", "Bài luận thảo luận hai quan điểm",
     "discussion_essay.py", "discussion-essay.html",
     "Cách viết IELTS Writing Task 2 dạng thảo luận (discuss both views and give your opinion): lập dàn ý, câu chủ đề, chuỗi ý, ba bài mẫu có dịch nghĩa và bài tập – GG Academy."),
    ("ielts-structures", "writing-task-2-problem-and-solution-essays", "Writing Task 2: Problem and Solution Essays", "Bài luận vấn đề và giải pháp",
     "problem_essay.py", "problem-essay.html",
     "Cách viết IELTS Writing Task 2 dạng vấn đề và giải pháp (causes, problems, solutions): lập dàn ý, chuỗi ý, ba bài mẫu có dịch nghĩa và bài tập – GG Academy."),
    ("ielts-structures", "writing-task-2-advantages-and-disadvantages-essays", "Writing Task 2: Advantages and Disadvantages Essays", "Bài luận ưu điểm và nhược điểm",
     "adv_essay.py", "advantages-essay.html",
     "Cách viết IELTS Writing Task 2 dạng ưu điểm và nhược điểm (advantages and disadvantages, outweigh, positive or negative): lập dàn ý, ba bài mẫu có dịch nghĩa và bài tập – GG Academy."),
    ("ielts-structures", "writing-task-2-two-part-question-essays", "Writing Task 2: Two-Part Question Essays", "Bài luận hai câu hỏi",
     "two_part_essay.py", "two-part-essay.html",
     "Cách viết IELTS Writing Task 2 dạng hai câu hỏi (two-part question): lý do, đánh giá, giải pháp, ảnh hưởng; lập dàn ý, ba bài mẫu có dịch nghĩa và bài tập – GG Academy."),
    ("ielts-structures", "writing-task-1-charts-with-a-trend", "Writing Task 1: Charts with a Trend", "Biểu đồ có xu hướng",
     "task1_trend.py", "task1-trend.html",
     "Cách viết IELTS Writing Task 1 biểu đồ có xu hướng: bố cục bài, đoạn tổng quan, động từ, trạng từ và giới từ mô tả số liệu, bài mẫu có dịch nghĩa và hơn 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "writing-task-1-charts-without-a-trend", "Writing Task 1: Charts without a Trend", "Biểu đồ không có xu hướng",
     "task1_no_trend.py", "task1-no-trend.html",
     "Cách viết IELTS Writing Task 1 biểu đồ không có xu hướng (biểu đồ tròn, biểu đồ cột một năm, bảng số liệu): đoạn tổng quan, ngôn ngữ so sánh, tỉ lệ, phân số, bài mẫu có dịch nghĩa và hơn 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "writing-task-1-map", "Writing Task 1: Map", "Bản đồ",
     "task1_map.py", "task1-map.html",
     "Cách viết IELTS Writing Task 1 dạng bản đồ (map): thì của động từ, đoạn tổng quan, cụm từ chỉ vị trí và sự thay đổi, bài mẫu có dịch nghĩa và hơn 100 câu luyện tập – GG Academy."),
    ("ielts-structures", "writing-task-1-process", "Writing Task 1: Process", "Quy trình",
     "task1_process.py", "task1-process.html",
     "Cách viết IELTS Writing Task 1 dạng quy trình (process): thì hiện tại đơn, thể bị động, từ chỉ thứ tự, đoạn tổng quan, bài mẫu có dịch nghĩa và hơn 90 câu luyện tập – GG Academy."),
]
# lesson pictures kept in preview/ : local file -> (name on the website, alt text)
IMAGES = {"sp-choppy.png": ("gg-lesson-choppy-sentences.png", "Chopping vegetables into small pieces"),
          "tr-addition.jpg": ("gg-lesson-transitions-addition.jpg", "A bicycle in a city cycle lane"),
          "tr-urban.jpg": ("gg-lesson-transitions-urban.jpg", "A school computer room"),
          "tr-rural.jpg": ("gg-lesson-transitions-rural.jpg", "A rural classroom without computers"),
          "tr-cause.jpg": ("gg-lesson-transitions-cause.jpg", "An airplane waiting in thick fog"),
          "tr-example.jpg": ("gg-lesson-transitions-example.jpg", "Recycling bins on a street in Japan"),
          "tr-sequence.jpg": ("gg-lesson-transitions-sequence.jpg", "Clay bricks at a brickworks"),
          "tr-conclusion.jpg": ("gg-lesson-transitions-conclusion.jpg", "The inside of a public library"),
          "ad-home-pro.jpg": ("gg-lesson-advantages-home-pro.jpg", "A home office by a window"),
          "ad-home-con.jpg": ("gg-lesson-advantages-home-con.jpg", "A laptop on a dark desk late at night"),
          "ad-abroad-pro.jpg": ("gg-lesson-advantages-abroad-pro.jpg", "A university campus in Europe"),
          "ad-abroad-con.jpg": ("gg-lesson-advantages-abroad-con.jpg", "A small rented room with a suitcase, bills and coins"),
          "ad-cash-pro.jpg": ("gg-lesson-advantages-cash-pro.jpg", "Paying by phone at a card machine"),
          "ad-cash-con.jpg": ("gg-lesson-advantages-cash-con.jpg", "A market stall with a box of cash"),
          "ad-eating.jpg": ("gg-lesson-advantages-eating.jpg", "A restaurant table with several dishes"),
          "ad-museum.jpg": ("gg-lesson-advantages-museum.jpg", "A spacious art gallery"),
          "tp-job-why.jpg": ("gg-lesson-twopart-job-why.jpg", "A modern co-working office with laptops"),
          "tp-job-judge.jpg": ("gg-lesson-twopart-job-judge.jpg", "A tidy desk with a notebook and a small plant beside a packed box"),
          "tp-buy-why.jpg": ("gg-lesson-twopart-buy-why.jpg", "A shop window display with a big sale of goods"),
          "tp-buy-effect.jpg": ("gg-lesson-twopart-buy-effect.jpg", "A crowded wardrobe full of clothes"),
          "tp-culture-why.jpg": ("gg-lesson-twopart-culture-why.jpg", "A smartphone and headphones on a desk"),
          "tp-culture-fix.jpg": ("gg-lesson-twopart-culture-fix.jpg", "Lanterns at a traditional Vietnamese festival street"),
          "sp-stringy.png": ("gg-lesson-stringy-sentences.png", "A tangled string"),
          "sp-fragment.jpg": ("gg-lesson-sentence-fragments.jpg", "A missing puzzle piece"),
          "hd-exaggeration.jpg": ("gg-lesson-hedging-exaggeration.jpg", "A man exaggerating the size of a fish"),
          "ts-hamburger.png": ("gg-lesson-paragraph-hamburger.png", "Paragraph structure as a hamburger"),
          "ts-four-areas.png": ("gg-lesson-money-health-education.png", "Money, health and education"),
          "pd-oj.jpg": ("gg-process-oj.jpg", "How orange juice is produced"),
          "pd-brick.jpg": ("gg-process-brick.jpg", "How bricks are made"),
          "pd-sugar.jpg": ("gg-process-sugar.jpg", "How sugar is produced from sugar cane"),
          "pd-noodles.jpg": ("gg-process-noodles.jpg", "How instant noodles are made"),
          "pd-mosquito.jpg": ("gg-process-mosquito.jpg", "The life cycle of a mosquito"),
          "pd-plastic.jpg": ("gg-process-plastic.jpg", "How plastic bottles are recycled")}
NO_LEAD = {"ielts-structures"}  # Mr. Nhan 09/12: no intro text under the title (still used for the Google description)
PJ, MJ = os.path.join(D, "pages.json"), os.path.join(D, "media.json")
pages = json.load(open(PJ)) if os.path.exists(PJ) else {"sections": {}, "lessons": {}}
media = json.load(open(MJ)) if os.path.exists(MJ) else {}

def upload(path, name, alt):
    if name in media: return media[name]["url"]
    data = open(path, "rb").read()
    ctype = "image/png" if name.endswith(".png") else "audio/mpeg" if name.endswith(".mp3") else "image/jpeg"
    req = urllib.request.Request(SITE + "/wp-json/wp/v2/media", data=data, method="POST", headers={
        "Authorization": wp._auth(), "Content-Type": ctype, "Content-Disposition": f'attachment; filename="{name}"', "User-Agent": "Mozilla/5.0"})
    m = json.loads(urllib.request.urlopen(req).read())
    wp.call("POST", f"media/{m['id']}", {"alt_text": alt})
    media[name] = {"id": m["id"], "url": m["source_url"]}
    json.dump(media, open(MJ, "w"), indent=1)
    return m["source_url"]

def scope(css, pre=".ggl"):
    """Prefix every selector with .ggl (one level of @media supported); 'body' → .ggl itself."""
    out = []
    def fix(sel):
        parts = []
        for s in sel.split(","):
            s = s.strip()
            if not s: continue
            if s.startswith("body"): s = pre + s[4:]
            elif s.startswith("@") or s.startswith("from") or s.startswith("to") or s.endswith("%"): pass
            else: s = pre + " " + s
            parts.append(s)
        return ",".join(parts)
    i = 0
    while i < len(css):
        j = css.find("{", i)
        if j < 0: break
        sel = css[i:j].strip()
        if sel.startswith("@media"):
            depth, k = 1, j + 1
            while depth:
                if css[k] == "{": depth += 1
                elif css[k] == "}": depth -= 1
                k += 1
            out.append(sel + "{" + scope(css[j + 1:k - 1], pre) + "}")
            i = k
        else:
            k = css.find("}", j)
            out.append(fix(sel) + css[j:k + 1]); i = k + 1
    return "\n".join(out)

CSS = open(os.path.join(D, "lesson.css")).read()
CSS = re.sub(r"\.pv\{[^}]*\}", "", CSS)
SCOPED = scope(CSS) + """
.ggl{max-width:none}
.ggl a{transition:none}
body:has(.ggl) .wp-elce:not(#ggzalo){display:none!important}
#ggzalo #elce-zalo{display:flex;flex-direction:column;align-items:center;padding:0 6px 10px}
#ggzalo .zlab{display:block;margin-top:-10px;white-space:nowrap;background:#fff!important;color:#1a73d9!important;font:700 15px/1.2 "Be Vietnam Pro",sans-serif!important;padding:5px 10px!important;border-radius:999px;border:1.5px solid #2196F3;text-decoration:none!important;box-shadow:0 3px 8px rgba(0,0,0,.12)}
.ggl .card h1,.ggl .card h2,.ggl .card h3{font-family:"Be Vietnam Pro",system-ui,sans-serif}
.ggl .ex li{list-style:none;margin:0}
.ggl table{border-collapse:collapse!important}
"""

def elementor_page(html):
    body = {"id": "gglsn01", "elType": "container", "isInner": False,
            "settings": {"content_width": "full", "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}},
            "elements": [{"id": "gglsn02", "elType": "widget", "widgetType": "html", "isInner": False, "elements": [], "settings": {"html": html}}]}
    meta = dict(META_OFF)
    meta.update({"_elementor_edit_mode": "builder", "_elementor_template_type": "wp-page", "_elementor_page_settings": {"hide_title": "yes"},
                 "site-sidebar-layout": "no-sidebar", "site-content-layout": "page-builder", "ast-site-content-layout": "full-width-container",
                 "site-post-title": "disabled", "ast-featured-img": "disabled",
                 "_elementor_data": json.dumps([HEADER, body], ensure_ascii=False)})
    return meta

import urllib.error, time
def put(kind, key, title, slug, parent, html, text, desc):
    meta = elementor_page(html)
    meta["featured_media"] = media["gg-share-logo.jpg"]["id"]   # share picture: never the home banner
    pid = pages[kind].get(key)
    body = {"title": title, "slug": slug, "parent": parent, "status": "publish", "content": text, "meta": meta}
    if pid:
        try: p, _ = wp.call("POST", f"pages/{pid}", body)
        except urllib.error.HTTPError as e:
            # big lesson pages: the server can answer 500 AFTER saving, so look before giving up
            if e.code != 500: raise
            time.sleep(10)
            p, _ = wp.call("GET", f"pages/{pid}?context=edit")
            if p["meta"].get("_elementor_data") != meta.get("_elementor_data"): raise
            print("server said 500, page is saved:", slug)
    else:
        p, _ = wp.call("POST", "pages", body); pages[kind][key] = p["id"]
        json.dump(pages, open(PJ, "w"), indent=1)
    wp.call("POST", "rankmath/v1/updateMeta", {"objectType": "post", "objectID": p["id"],
            "meta": {"rank_math_description": desc, "rank_math_title": title + " - GG Academy"}})
    return p["id"], p["link"]

def link(sec, les=None):
    top = "" if sec == "vocabulary" else "/kien-thuc-quan-trong"   # vocabulary lives at /vocabulary/
    return f"{SITE}{top}/{sec}/" + (f"{les}/" if les else "")

if __name__ == "__main__":
    ev = upload(os.path.join(D, "ev.png"), "gg-lesson-electric-car.png", "Electric car")
    av = upload(os.path.join(D, "nhan_avatar.jpg"), "mr-pham-van-nhan-avatar.jpg", "Mr. Phạm Văn Nhân")
    hub = f"{SITE}/kien-thuc-quan-trong/"
    # sections
    ONLY = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None   # one lesson + its section list
    only_sec = next(l[0] for l in LESSONS if l[1] == ONLY) if ONLY else None
    for slug, en, vn, cls, ien, ivn in SECTIONS:
        if ONLY and slug != only_sec: continue
        if slug == "vocabulary": continue   # built by publish_vocab.py (card with the lesson)
        items = "".join(f'<a href="{link(s, ls)}"><b>{e}</b><span>{v}</span></a>' for s, ls, e, v, *_ in LESSONS if s == slug)
        lst = f'<div class="list">{items}</div>' if items else '<p class="vi" style="margin-top:16px">Bài ôn tập đang được cập nhật. · Lessons are being updated.</p>'
        lead = "" if slug in NO_LEAD else f'<p class="lead">{ien}<br><span class="vi">({ivn})</span></p>'
        html = (f'<style>{SCOPED}</style><div class="ggl"><main class="ls"><div class="crumb"><a href="{hub}">Kiến thức Quan trọng</a></div>'
                f'<section class="card"><h1>{en}<span class="vn">{vn}</span></h1>{lead}{lst}</section></main></div>')
        pid, url = put("sections", slug, f"{en} · {vn}", slug, HUB_ID, html, f"{en} · {vn} – {ivn}", f"{en} · {vn}: {ivn} Ôn tập miễn phí tại GG Academy.")
        print("section", pid, url)
    # lessons
    for sec, slug, en, vn, script, prev, desc in LESSONS:
        if ONLY and slug != ONLY: continue
        subprocess.run([sys.executable, os.path.join(D, script)], check=True, capture_output=True)
        h = open(os.path.join(D, "preview", prev)).read()
        main = h.split('<main class="ls">', 1)[1].split("</main>", 1)[0]
        tail = h.split("</main>", 1)[1].replace("</body></html>", "")
        secname = next(f"{e} · {v}" for s, e, v, *_ in SECTIONS if s == sec)
        main = re.sub(r'<div class="crumb">.*?</div>', f'<div class="crumb"><a href="{hub}">Kiến thức Quan trọng</a> › <a href="{link(sec)}">{secname}</a></div>', main, count=1, flags=re.S)
        main = main.replace('src="ev.png"', f'src="{ev}"').replace('src="nhan_avatar.jpg"', f'src="{av}"')
        for f, (nm, alt) in IMAGES.items():
            if f'src="{f}"' in main:
                main = main.replace(f'src="{f}"', f'src="{upload(os.path.join(D, "preview", f), nm, alt)}"')
        assert not re.search(r'src="(?!https?:)', main), "local image left: " + str(re.findall(r'src="(?!https?:)[^"]+"', main))
        tail = tail.replace('<div class="wp-elce"', '<div class="wp-elce" id="ggzalo"', 1)
        html = f'<style>{SCOPED}</style><div class="ggl"><main class="ls">{main}</main></div>{tail}'
        text = f"{en} · {vn}. " + re.sub(r"<[^>]+>", " ", main.split("</section>", 1)[0])[:600]
        pid, url = put("lessons", slug, f"{en} · {vn}", slug, pages["sections"][sec], html, " ".join(text.split()), desc)
        print("lesson", pid, url)
    wp.call("DELETE", "elementor/v1/cache")
