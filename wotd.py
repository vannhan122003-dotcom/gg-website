"""Word of the day card for the GG homepage hero (used by build_home_designB.py).
Words live in word_of_day.tsv. The card opens on today's word (changes at midnight Vietnam time;
day 0 = EPOCH = line 1 of the list). Students can browse with ‹ › through the WHOLE list, looping at both ends."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
EPOCH = "2026-12-05"  # launch day = first word in the list


def words():
    out = []
    for line in open(os.path.join(HERE, "word_of_day.tsv"), encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        cols = [x.strip() for x in line.rstrip("\n").split("\t")]
        assert len(cols) == 9, cols[0]
        out.append(cols)  # word, ipa, pos, cefr, vi, ex1, ex1vi, ex2, ex2vi
    return out


CSS = """
.ggb .wotd{position:relative;width:272px;justify-self:center;align-self:center;margin-top:-24px;text-align:left;
  background:#fff;border-radius:22px;padding:16px 16px 12px;box-shadow:0 16px 36px rgba(15,77,63,.14),0 2px 6px rgba(15,77,63,.06);
  border:1px solid rgba(255,255,255,.9);overflow:hidden;animation:wo-in .6s ease-out both}
.ggb .wotd::before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:linear-gradient(90deg,#FF9A00,#E8335E,#1FA2FF,#3ccf91)}
.ggb .wotd::after{content:"";position:absolute;right:-46px;top:-46px;width:120px;height:120px;border-radius:50%;
  background:radial-gradient(circle,rgba(133,206,209,.45),rgba(133,206,209,0) 70%);pointer-events:none}
@keyframes wo-in{from{transform:translateY(12px)}to{transform:none}}
.ggb .wo-top{display:flex;align-items:center;justify-content:space-between;gap:6px;margin:2px 0 10px}
.ggb .wo-badge{display:inline-flex;align-items:center;gap:5px;padding:4px 10px 4px 8px;border-radius:999px;font-size:10.5px;font-weight:800;
  letter-spacing:.5px;text-transform:uppercase;color:#fff;background:linear-gradient(90deg,#1FA2FF,#2fbf8f);white-space:nowrap}
.ggb .wo-badge svg{width:12px;height:12px}
.ggb .wo-date{font-size:11.5px;font-weight:600;color:var(--mut);white-space:nowrap}
.ggb .wo-row{display:flex;align-items:center;justify-content:space-between;gap:8px}
.ggb .wo-w{font-size:25px;line-height:1.15;font-weight:800;color:var(--g);letter-spacing:-.3px;word-break:break-word}
#gg-wotd .wo-say,#gg-wotd .wo-say:focus{flex:none;min-height:0!important;width:38px;height:38px;border-radius:50%;border:0;cursor:pointer;display:grid;place-items:center;padding:0!important;
  background:linear-gradient(135deg,#FF9A00,#E8335E)!important;box-shadow:0 6px 14px rgba(232,51,94,.3);transition:none}
#gg-wotd .wo-say:hover{transform:scale(1.08)}
.ggb .wo-say svg{width:18px;height:18px;fill:#fff}
#gg-wotd .wo-say.on{animation:wo-pulse .9s ease-in-out infinite}
@keyframes wo-pulse{50%{transform:scale(1.12);box-shadow:0 0 0 8px rgba(232,51,94,.15)}}
.ggb .wo-meta{display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin:5px 0 9px}
.ggb .wo-ipa{font-family:"Segoe UI","Helvetica Neue",Arial,sans-serif;font-size:14px;color:#4a5a55}
.ggb .wo-pos,.ggb .wo-cefr{font-size:11px;font-weight:800;padding:2px 8px;border-radius:999px;line-height:1.5}
.ggb .wo-pos.v{background:#e4f6ec;color:#16803f}.ggb .wo-pos.n{background:#e6f0ff;color:#1a5bd8}
.ggb .wo-pos.adj{background:#fff0e3;color:#d2640a}.ggb .wo-pos.adv{background:#f3e9ff;color:#7a3fc4}
.ggb .wo-cefr{color:#fff;letter-spacing:.3px;background:#0f4d3f}
.ggb .wo-cefr.B2{background:linear-gradient(90deg,#1f7a5c,#2fbf8f)}
.ggb .wo-cefr.C1{background:linear-gradient(90deg,#1a5bd8,#5b3fd8)}
.ggb .wo-cefr.C2{background:linear-gradient(90deg,#E8335E,#b0246f)}
.ggb .wo-vi{margin:0 0 9px;font-size:14.5px;line-height:1.4;font-weight:700;color:var(--ink)}
.ggb .wo-exs{max-height:132px;overflow-y:auto;padding-right:4px;scrollbar-width:thin;scrollbar-color:#bfe3e4 transparent}
.ggb .wo-exs::-webkit-scrollbar{width:5px}.ggb .wo-exs::-webkit-scrollbar-thumb{background:#bfe3e4;border-radius:9px}
.ggb .wo-ex{margin:0 0 7px;padding:7px 10px;border-radius:11px;background:#f2f9f9;border-left:3px solid #85CED1}
.ggb .wo-ex:last-child{margin-bottom:0}
.ggb .wo-en{display:block;font-size:13px;line-height:1.45;font-style:italic;color:#2f3f3a}
.ggb .wo-vn{display:block;margin-top:2px;font-size:12px;line-height:1.4;color:#6b7a76}
.ggb .wo-en mark{font-style:normal;font-weight:700;color:var(--g);background:linear-gradient(transparent 58%,#ffe08a 58%);padding:0 1px}
.ggb .wo-foot{display:flex;align-items:center;justify-content:space-between;margin-top:10px}
#gg-wotd .wo-nav,#gg-wotd .wo-nav:focus{background-image:none!important;width:28px!important;height:28px!important;min-height:0!important;border-radius:50%!important;
  border:1px solid #d6e4e2!important;background:#fff!important;cursor:pointer;display:grid;place-items:center;
  padding:0!important;color:var(--g)!important;box-shadow:none!important;transition:none!important}
#gg-wotd .wo-nav:hover{background:#e6f4f4!important}
.ggb .wo-nav svg{width:13px;height:13px}
.ggb .wo-hint{font-size:11.5px;color:var(--mut);text-align:center}
#gg-wotd .wo-today,#gg-wotd .wo-today:focus{border:0!important;background:none!important;padding:0!important;min-height:0!important;box-shadow:none!important;
  font-size:11.5px;font-weight:700;color:#1a5bd8!important;cursor:pointer;text-decoration:underline;text-underline-offset:2px;transition:none!important}
@media(min-width:1101px){.ggb .trio{grid-template-columns:260px minmax(0,440px) 272px;gap:46px}}
@media(max-width:1100px){.ggb .trio .wotd{grid-column:1/-1;width:100%;max-width:480px;margin:22px auto 0}}
@media(max-width:760px){.ggb .trio .wotd{grid-column:1/-1!important;order:5!important;max-width:none;margin-top:14px;padding:15px 14px 11px}
  .ggb .wo-w{font-size:23px}.ggb .wo-exs{max-height:150px}}
@media(prefers-reduced-motion:reduce){.ggb .wotd{animation:none}#gg-wotd .wo-say.on{animation:none}}
"""

SPARK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M12 2l2.2 6.3L20.5 10l-6.3 2.2L12 18.5l-2.2-6.3L3.5 10l6.3-1.7z"/></svg>'
SPEAK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9v6h4l5 4V5L7 9H3zm13.5 3a4.5 4.5 0 0 0-2.5-4v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>'
LEFT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
RIGHT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

HTML = f"""<div class="wotd" id="gg-wotd" aria-live="polite">
  <div class="wo-top"><span class="wo-badge">{SPARK}Word of the day</span><span class="wo-date"></span></div>
  <div class="wo-row"><span class="wo-w"></span><button class="wo-say" type="button" aria-label="Nghe phát âm" title="Nghe phát âm">{SPEAK}</button></div>
  <div class="wo-meta"><span class="wo-ipa"></span><span class="wo-pos"></span><span class="wo-cefr"></span></div>
  <p class="wo-vi"></p>
  <div class="wo-exs"></div>
  <div class="wo-foot"><button class="wo-nav wo-prev" type="button" aria-label="Từ trước">{LEFT}</button><span class="wo-hint"></span><button class="wo-nav wo-next" type="button" aria-label="Từ tiếp theo">{RIGHT}</button></div>
</div>"""


def recording():
    """the natural-voice recording made by wotd_audio.py"""
    f = os.path.join(HERE, "word_audio.json")
    r = json.load(open(f, encoding="utf-8")) if os.path.isfile(f) else {"url": "", "clips": {}}
    missing = [w[0] for w in words() if w[0] not in r["clips"]]
    assert not missing, "record these words first (./wotd_audio.py): " + ", ".join(missing[:5])
    return json.dumps(r, ensure_ascii=False)


def _utc_args():
    y, m, d = (int(x) for x in EPOCH.split("-"))
    return f"{y},{m - 1},{d}"


def js():
    data = json.dumps(words(), ensure_ascii=False)
    return """<script>(function(){
var W=%s, box=document.getElementById('gg-wotd'); if(!box||!W.length) return;
var N=W.length, E=Date.UTC(%s), DAY=864e5, now=new Date(Date.now()+7*36e5);   // Vietnam time (UTC+7)
var days=Math.floor((now.getTime()-E)/DAY), t=((days%%N)+N)%%N, cur=t;         // t = today's word
var dd=('0'+now.getUTCDate()).slice(-2)+'/'+('0'+(now.getUTCMonth()+1)).slice(-2);
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function hl(s){return esc(s).replace(/\\*([^*]+)\\*/g,'<mark>$1</mark>');}
function q(c){return box.querySelector(c);}
function ex(en,vn){return '<p class="wo-ex"><span class="wo-en">'+hl(en)+'</span><span class="wo-vn">'+esc(vn)+'</span></p>';}
function show(i){var w=W[i];
  q('.wo-w').textContent=w[0]; q('.wo-ipa').textContent='/'+w[1]+'/';
  var p=q('.wo-pos'); p.textContent=w[2]; p.className='wo-pos '+w[2];
  var c=q('.wo-cefr'); c.textContent=w[3]; c.className='wo-cefr '+w[3];
  q('.wo-vi').textContent=w[4];
  var x=q('.wo-exs'); x.innerHTML=ex(w[5],w[6])+ex(w[7],w[8]); x.scrollTop=0;
  q('.wo-date').textContent=(i===t)?'Hôm nay · '+dd:'';
  q('.wo-hint').innerHTML=(i===t)?'Mỗi ngày một từ mới':'<button class="wo-today" type="button">Về từ hôm nay</button>';
  var b=q('.wo-today'); if(b) b.onclick=function(){cur=t;show(cur);};}
q('.wo-prev').onclick=function(){cur=(cur-1+N)%%N;show(cur);};
q('.wo-next').onclick=function(){cur=(cur+1)%%N;show(cur);};
var say=q('.wo-say'), REC=%s, au=null, timer=0;   // one recording holds every word: {url, clips:{word:[start,length]}}
function quiet(){clearTimeout(timer);say.classList.remove('on');if(au)au.pause();}
if(!REC.url){say.style.display='none';}
else say.onclick=function(){var c=REC.clips[W[cur][0]];if(!c)return;quiet();
  if(!au){au=new Audio(REC.url);au.preload='auto';}
  say.classList.add('on');au.currentTime=c[0];
  au.onplaying=function(){clearTimeout(timer);timer=setTimeout(quiet,Math.max(300,(c[0]+c[1]-au.currentTime)*1000-60));};
  var p=au.play();if(p&&p.catch)p.catch(quiet);};
q('.wo-prev').addEventListener('click',quiet);q('.wo-next').addEventListener('click',quiet);
show(cur);
})();</script>""" % (data, _utc_args(), recording())
