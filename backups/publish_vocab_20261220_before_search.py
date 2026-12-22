#!/usr/bin/env python3
"""Publish Topic Vocabulary: the lesson pages, the numbered tiles on section page 3126 and the MỚI badge on the hub button.
  publish_vocab.py <topic>   that topic's page + tiles + badge      publish_vocab.py   every published topic
Lessons come from topics/<topic>/live.html, built by ./topic.py <topic> publish (use that, not this file)."""
import base64, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
import publish as P, wp
import icons
hub = P.SITE + "/kien-thuc-quan-trong/"
ALL = {}
for name in os.listdir(os.path.join(D, "topics")):
    f = os.path.join(D, "topics", name, "topic.json")
    if os.path.isfile(f):
        t = json.load(open(f, encoding="utf8"))
        if t.get("published"): ALL[name] = t
ORDER = sorted(ALL, key=lambda n: ALL[n]["number"])
assert ORDER, "no published topic"
NEWEST = ORDER[-1]
SLIM = (".elementor-element-gghdr01{display:none!important}"
        "html body .ggs{transform:none!important;transition:none!important}html body #page{padding-top:60px;box-sizing:border-box}.ggfe iframe{scroll-margin-top:60px}"
        "@media(max-width:760px){html body #page{padding-top:56px}.ggfe iframe{scroll-margin-top:56px}}"
        "@media(min-width:801px){body:has(.ggfe) #colophon{display:none!important}}"
        "body #page{min-height:100vh;display:flex;flex-direction:column}body #page>#content{flex:1 0 auto;width:100%;max-width:100%}body #page>#content>.ast-container{width:100%;max-width:100%}body #page>footer{margin-top:auto;width:100%}"
        "#block-22 img{width:28px!important}.site-primary-footer-wrap,.site-primary-footer-wrap .ast-builder-grid-row{min-height:0!important;padding-top:6px!important;padding-bottom:6px!important}#block-22{margin:0!important}"
        "html body .ggl .ls{padding-top:6px!important;padding-bottom:6px!important;margin-top:0!important}html body .ggl .card.ttl{padding:12px 20px!important;margin:6px 0!important;min-height:0}"
        "html body .ggl .card.ttl h1{font-size:24px!important;margin:0!important}html body .ggl .card.ttl h1 .vn{font-size:16px!important}html body .ggl .card.ttl figure{margin:0!important;width:auto!important}html body .ggl .card.ttl .au figcaption{margin:0!important}@media(min-width:701px){html body .ggl .card.ttl .au{top:50%!important;transform:translateY(-50%)}html body .ggl .au figcaption a{margin-top:0!important}}html body .ggl .ls{margin-bottom:0!important}html body .ggl .card{margin-bottom:6px!important}body:has(.ggfe) .elementor-widget-html{margin-bottom:0!important}body:has(.ggfe) .e-con{--gap:0px;--row-gap:0px}body:has(.ggfe) .ggfe{margin-top:0!important}")
css = (SLIM + P.SCOPED + ".ggfe{margin:0 auto}.ggfe iframe{display:block;width:100%;height:900px;"
       "border:0;background:#fff}body:has(.ggfe) .wp-elce{display:none!important}.ggl .card.ttl{min-height:0}")
for SLUG in ([sys.argv[1]] if len(sys.argv) > 1 else ORDER):
    T = ALL[SLUG]
    EN, VN = T["title_en"], T["title_vi"]
    TITLE = f"{EN} · {VN}"
    page = open(os.path.join(D, "topics", SLUG, "live.html"), encoding="utf8").read()
    sound = re.search(r'READ="data:audio/mpeg;base64,([^"]+)"', page)
    if sound:
        import hashlib
        mp3 = base64.b64decode(sound.group(1))
        name = f"gg-read-{SLUG}-{hashlib.md5(mp3).hexdigest()[:6]}.mp3"
        tmp = os.path.join(D, "preview", name)
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        open(tmp, "wb").write(mp3)
        url = P.upload(tmp, name, T["passage_title"])
        os.remove(tmp)
        page = page[:sound.start()] + 'READ="%s"' % url + page[sound.end():]
    b64 = base64.b64encode(page.encode("utf8")).decode()
    html = f'''<style>{css}
html body .ggl .ls{{padding:0 16px!important;margin:-6px auto 6px!important;max-width:none}}html body .ggl .ls:has(h1.one){{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}html body .ggl h1.one{{margin:0!important;font:600 14px/1.5 "Be Vietnam Pro",sans-serif!important;color:#0f4d3f;text-align:center}}html body .ggl h1.one a{{color:#1a5bd8;text-decoration:none}}html body .ggl h1.one b{{font-size:16px}}</style><div class="ggl"><main class="ls"><h1 class="one"><a href="{hub}">Kiến thức Quan trọng</a> › <a href="{P.link("vocabulary")}">Topic Vocabulary</a> › <b>{EN}</b> · {VN}</h1></main></div>
<div class="ggfe"><iframe id="ggfe" title="{TITLE}" data-no-lazy="1" allow="clipboard-write"></iframe></div>
<script data-no-optimize="1" data-no-defer="1">(function(){{var f=document.getElementById('ggfe'),b=atob('{b64}'),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
f.addEventListener('load',function(){{var d=f.contentDocument;if(!d||!d.body||!window.ResizeObserver)return;var fit=function(){{f.style.height=window.innerWidth<=800?d.body.offsetHeight+4+'px':(window.innerHeight-60)+'px'}};new ResizeObserver(fit).observe(d.body);window.addEventListener('resize',fit);
d.querySelectorAll('nav button').forEach(function(x){{x.addEventListener('click',function(){{f.scrollIntoView()}})}})}});f.srcdoc=new TextDecoder().decode(u);
/* freeze the toolbar + tabs under the menu while the page scrolls (phone: tabs only) */
function pin(){{var d=f.contentDocument;if(!d||!d.body)return;var h=d.querySelector('header'),n=d.querySelector('nav');if(!h||!n)return;var ph=window.innerWidth<=760,top=(ph?56:60)-f.getBoundingClientRect().top;
var dy=ph?Math.max(0,top-n.offsetTop):Math.max(0,top-h.offsetTop);[h,n].forEach(function(e){{var y=(ph&&e===h)?0:dy;e.style.position='relative';e.style.zIndex=30;e.style.background='#fff';e.style.transform=y?'translateY('+y+'px)':''}})}}
var busy=false,trap=false;window.ggBusy=function(){{busy=true;if(!trap){{history.pushState({{gg:1}},'');trap=true}}}};
window.addEventListener('popstate',function(){{if(!busy)return;if(confirm('Bạn có muốn thoát bài không? Bài làm đã được lưu trên máy này.')){{busy=false;history.back()}}else history.pushState({{gg:1}},'')}});
window.addEventListener('beforeunload',function(e){{if(busy){{e.preventDefault();e.returnValue=''}}}});
window.addEventListener('scroll',pin,{{passive:true}});window.addEventListener('resize',pin);f.addEventListener('load',pin)}})();</script>'''
    text = TITLE + ". Bài đọc, 15 từ vựng và 5 cụm từ học thuật có nghĩa tiếng Việt, bài tập có đáp án ngay."
    desc = f"Từ vựng IELTS chủ đề {VN}: bài đọc, 15 từ và 5 cụm từ có ví dụ, bài tập có đáp án ngay – GG Academy."
    pid, link = P.put("lessons", SLUG, TITLE, SLUG, P.pages["sections"]["vocabulary"], html, text, desc)
    name = f"gg-vocab-{SLUG}-{__import__('hashlib').md5(open(os.path.join(D, 'topics', SLUG, 'photo.jpg'), 'rb').read()).hexdigest()[:6]}.jpg"   # share picture = the topic photo
    P.upload(os.path.join(D, "topics", SLUG, "photo.jpg"), name, T["photo_alt"])
    wp.call("POST", f"pages/{pid}", {"featured_media": P.media[name]["id"]})
    print("lesson", pid, link)

# section page: compact numbered tiles (room for 50+ topics)
TOPICS = [(n, ALL[n]["title_en"], ALL[n]["title_vi"], n == NEWEST) for n in ORDER]
tiles = "".join(f'<a class="tp" href="{P.link("vocabulary", s_)}">{icons.svg(s_)}<span><b>{n}. {en}</b><i>{vn}</i></span>' + ('<u>MỚI</u>' if nw else '') + '</a>'
                for n, (s_, en, vn, nw) in enumerate(TOPICS, 1))
MARKS = """<style>.ggl .cnt{margin:4px 0 0!important;font-size:14px;font-weight:700;color:#1d7a43}
.ggl a.tp.dn{border-color:#1d7a43!important;background:#e6f6ec!important}
.ggl a.tp s{position:absolute;bottom:-8px;right:10px;text-decoration:none;background:#1d7a43;color:#fff;font:800 11px/1 "Be Vietnam Pro",sans-serif;border-radius:999px;padding:4px 8px}</style>
<script data-no-optimize="1" data-no-defer="1">(function(){function paint(){var d={},n=0;try{d=JSON.parse(localStorage.getItem('gg_done'))||{}}catch(e){}
var tiles=document.querySelectorAll('.ggl a.tp');tiles.forEach(function(a){var m=a.getAttribute('href').match(/vocabulary\\/([^\\/]+)/),on=!!(m&&d[m[1]]),s=a.querySelector('s');
a.classList.toggle('dn',on);if(on){n++;if(!s){s=document.createElement('s');s.textContent='✓ Đã học';a.appendChild(s)}}else if(s)s.remove()});
var c=document.getElementById('ggcnt');if(c)c.textContent='Bạn đã học '+n+' / '+tiles.length+' chủ đề'+(n?'':' · học xong bài nào, bấm «Đánh dấu đã học»')}
paint();window.addEventListener('pageshow',paint);window.addEventListener('storage',paint)})();</script>"""
card = f'''<style>{SLIM}{P.SCOPED}
.ggl h1{{font-size:24px!important;margin:0!important}}.ggl h1 .vn{{font-size:16px!important}}.ggl a.tp b{{font-size:14px!important}}.ggl a.tp i{{font-size:12px!important}}.ggl a.tp em{{width:28px!important;height:28px!important;line-height:28px!important;font-size:13px!important}}.ggl a.tp{{padding:8px 10px!important}}.ggl .tps{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:18px}}@media(max-width:900px){{.ggl .tps{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}@media(max-width:600px){{.ggl .tps{{grid-template-columns:1fr}}}}
.ggl a.tp{{position:relative;display:flex;align-items:center;gap:10px;padding:11px 12px;border:1.5px solid #cfe5da;border-radius:12px;background:#f7fcf9;text-decoration:none;color:#14231e}}
.ggl a.tp:hover{{border-color:#1f7a5c;background:#ecf8f1}}.ggl a.tp em{{flex:none;width:32px;height:32px;border-radius:50%;background:#0f4d3f;color:#fff;font:700 14px/32px "Be Vietnam Pro",sans-serif;text-align:center}}
.ggl a.tp b{{display:block;font-size:15px;line-height:1.3;color:#0f4d3f}}.ggl a.tp i{{display:block;font-style:normal;font-size:13px;line-height:1.35;color:#1a5bd8}}
.ggl a.tp u{{position:absolute;top:-8px;right:10px;text-decoration:none;background:#ffd54a;color:#7a1f00;font:800 11px/1 "Be Vietnam Pro",sans-serif;border-radius:999px;padding:4px 8px}}</style>
<div class="ggl"><main class="ls"><div class="crumb"><a href="{hub}">Kiến thức Quan trọng</a></div><section class="card"><h1>Topic Vocabulary<span class="vn">Từ vựng theo chủ đề</span></h1><p class="cnt" id="ggcnt"></p>
<div class="tps">{tiles}</div></section></main></div>{MARKS}'''
P.put("sections", "vocabulary", "Topic Vocabulary · Từ vựng theo chủ đề", "vocabulary", 0, card,
      f"Topic Vocabulary · Từ vựng theo chủ đề – {ALL[NEWEST]['title_en']}", f"Từ vựng theo chủ đề tại GG Academy. Bài mới: {ALL[NEWEST]['title_vi']}.")

# hub: MỚI badge on the vocabulary button (only that widget's style is extended)
BADGE = '<style>/*ggnew*/.elementor a[href$="/vocabulary/"]:not(nav a){position:relative}.elementor a[href$="/vocabulary/"]:not(nav a):not(.crumb a)::after{content:"★ MỚI";position:absolute;top:12px;right:12px;z-index:5;background:#ffd54a;color:#7a1f00;font:800 14px/1 "Be Vietnam Pro",sans-serif;padding:7px 12px;border-radius:999px;box-shadow:0 4px 10px rgba(0,0,0,.2)}</style>'
p, _ = wp.call("GET", f"pages/{P.HUB_ID}?context=edit")
data = json.loads(p["meta"]["_elementor_data"])
def walk(els):
    for e in els:
        h = e.get("settings", {}).get("html") if isinstance(e.get("settings"), dict) else None
        if h and "/vocabulary/" in h and e.get("id") != "gghdr02":
            e["settings"]["html"] = h.split("<style>/*ggnew*/")[0].replace("/kien-thuc-quan-trong/vocabulary/", "/vocabulary/") + BADGE
            return True
        if walk(e.get("elements", [])): return True
    return False
assert walk(data), "vocabulary button not found on hub"
wp.call("POST", f"pages/{P.HUB_ID}", {"meta": {"_elementor_data": json.dumps(data, ensure_ascii=False)}})
wp.call("DELETE", "elementor/v1/cache")
try: wp.call("POST", "litespeed/v1/purge/all")
except Exception as e: print("cache purge skipped:", type(e).__name__)
print("done")
