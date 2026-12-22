/* Food and the Environment: saved progress, score in the Zalo message, retry wrong answers, flashcards, leave warning */
(function () {
  var K = 'gg_food_env_v2', Q = $$('[data-q]'), S = { a: {}, first: {}, known: {}, t: 0 };
  try { var old = JSON.parse(localStorage.getItem(K) || 'null'); if (old) for (var k in old) S[k] = old[k]; } catch (e) {}
  function store() { S.t = t; try { localStorage.setItem(K, JSON.stringify(S)); } catch (e) {} }
  function field(q) { return q.matches('input,select') ? q : null; }
  function val(q) { return field(q) ? q.value : ((q.querySelector('input:checked') || {}).value || ''); }
  function put(q, v) {
    if (field(q)) { q.value = v; return; }
    $$('input', q).forEach(function (i) { i.checked = i.value === v; });
  }
  function right(q) {
    var v = norm(val(q));
    return String(q.dataset.answer).split('|').some(function (a) { return norm(a) === v; });
  }
  function unmark(q) {
    q.classList.remove('ok', 'no');
    var w = q.nextElementSibling;
    if (w && w.classList.contains('why')) w.remove();
  }
  function busy() { try { if (window.parent !== window && window.parent.ggBusy) window.parent.ggBusy(); } catch (e) {} }

  /* 1. restore and save */
  Q.forEach(function (q, i) { if (S.a[i]) put(q, S.a[i]); });
  t = S.t || 0;
  function collect() {
    Q.forEach(function (q, i) { var v = val(q); if (v) S.a[i] = v; else delete S.a[i]; });
    store();
  }
  document.addEventListener('input', function (e) { if (e.target.id !== 'font') { collect(); busy(); } });
  document.addEventListener('change', function (e) { if (e.target.id !== 'font') { collect(); busy(); } });
  document.addEventListener('mouseup', function () { var s = getSelection(); if (s && !s.isCollapsed) busy(); });
  setInterval(store, 5000);
  window.addEventListener('pagehide', store);

  /* 2. retry wrong answers */
  var check = document.getElementById('check'), retry = document.createElement('button'), reset = document.createElement('button');
  retry.className = 'go'; retry.type = 'button'; retry.textContent = 'Làm lại câu sai'; retry.style.display = 'none';
  reset.className = 'tool'; reset.type = 'button'; reset.textContent = 'Làm lại từ đầu';
  check.after(retry);
  document.getElementById('score').after(reset);
  check.addEventListener('click', function () {
    var wrong = 0;
    $$('.page.on [data-q]').forEach(function (q) {
      var i = Q.indexOf(q);
      if (val(q) && !(i in S.first)) S.first[i] = right(q) ? 1 : 0;
      if (!right(q)) wrong++;
    });
    store();
    retry.style.display = wrong ? '' : 'none';
    retry.textContent = 'Làm lại câu sai (' + wrong + ')';
  });
  retry.onclick = function () {
    var first = null;
    $$('.page.on [data-q]').forEach(function (q) {
      if (!q.classList.contains('no')) return;
      unmark(q); put(q, ''); if (!first) first = q;
    });
    collect();
    retry.style.display = 'none';
    document.getElementById('score').textContent = '';
    if (first) (first.closest('.ex-card') || first).scrollIntoView({ block: 'center' });
  };
  $$('nav button').forEach(function (b) { b.addEventListener('click', function () { retry.style.display = 'none'; }); });
  reset.onclick = function () {
    if (!confirm('Xoá toàn bộ bài làm và làm lại từ đầu?')) return;
    Q.forEach(function (q) { unmark(q); put(q, ''); });
    $$('textarea').forEach(function (a) { a.value = ''; });
    S = { a: {}, first: {}, known: {}, t: 0 }; t = 0;
    try { localStorage.removeItem('gg_food_env'); } catch (e) {}
    store();
    retry.style.display = 'none';
    document.getElementById('score').textContent = '';
  };

  /* 3. name, score and time in the Zalo message */
  var zs = document.getElementById('zs'), name = document.getElementById('sname');
  zs.onclick = function () {
    var done = 0, ok = 0, firstDone = 0, firstOk = 0, m = document.getElementById('zm');
    Q.forEach(function (q) { if (val(q)) { done++; if (right(q)) ok++; } });
    for (var i in S.first) { firstDone++; firstOk += S.first[i]; }
    if (!name.value.trim()) { m.textContent = 'Nhập họ tên và lớp ở ô phía trên trước khi gửi.'; name.scrollIntoView({ block: 'center' }); name.focus(); return; }
    var text = 'Food and the Environment - ' + name.value.trim() +
      '\nĐiểm: ' + ok + '/' + Q.length + ' (đã làm ' + done + ' câu)' +
      (firstDone ? '\nLần chấm đầu: ' + firstOk + '/' + firstDone : '') +
      '\nThời gian: ' + Math.floor(t / 60) + ' phút ' + (t % 60) + ' giây\n\n' +
      $$('textarea').map(function (a, i) { return (i + 1) + '. ' + a.value; }).join('\n');
    var y = document.createElement('textarea'); y.value = text; document.body.appendChild(y); y.select();
    var copied = document.execCommand('copy'); y.remove();
    m.textContent = copied ? '✓ Đã sao chép điểm và bài viết. Zalo đang mở – hãy dán và gửi cho thầy Nhân.' : 'Không sao chép được – hãy tự chọn và sao chép bài làm.';
    window.open('https://zalo.me/0984351477', '_blank');
  };

  /* 4. flashcards: meaning first, then the word */
  var words = $$('tr').filter(function (r) { return r.querySelector('.say'); }).map(function (r) {
    var c = r.cells, li = c[3].querySelector('li');
    return { w: r.querySelector('.say').dataset.w, head: c[0].querySelector('b').textContent, en: c[1].textContent, vi: c[2].textContent, ex: li ? li.innerHTML : '' };
  });
  var nav = document.querySelector('nav'), pages = $$('.page'), tab = document.createElement('button'), page = document.createElement('div');
  var index = $$('nav button').length;
  tab.type = 'button'; tab.innerHTML = '<b>' + (index + 1) + '</b>Flashcards'; tab.style.setProperty('--c', '#be185d');
  page.className = 'page wide'; page.innerHTML = '<div class="fcp"><div class="fc"></div></div>';
  nav.appendChild(tab); pages[pages.length - 1].after(page);
  var box = page.querySelector('.fc'), queue = [];
  function fill() { queue = words.map(function (_, i) { return i; }).filter(function (i) { return !S.known[words[i].w]; }).sort(function () { return Math.random() - .5; }); }
  function card(open) {
    var known = words.filter(function (x) { return S.known[x.w]; }).length;
    var top = '<p class="fcn">Đã thuộc ' + known + ' / ' + words.length + '</p>';
    if (!queue.length) {
      box.innerHTML = top + '<h2>Bạn đã thuộc tất cả các từ.</h2><button type="button" data-do="all">Ôn lại từ đầu</button>';
      return;
    }
    var x = words[queue[0]];
    box.innerHTML = top + '<p class="fce">' + x.en + '</p><p class="fcv">' + x.vi + '</p>' +
      (open ? '<h2>' + x.head + ' <button type="button" data-do="say">🔊</button></h2><p class="fcx">' + x.ex + '</p>' +
        '<button type="button" data-do="again">Học lại</button><button type="button" class="yes" data-do="know">Đã thuộc</button>'
        : '<button type="button" class="yes" data-do="open">Xem từ</button>');
  }
  box.onclick = function (e) {
    var a = e.target.dataset.do;
    if (!a) return;
    if (a === 'open') return card(true);
    if (a === 'say') return say(words[queue[0]].w);
    if (a === 'all') { S.known = {}; store(); fill(); return card(false); }
    var i = queue.shift();
    if (a === 'know') { S.known[words[i].w] = 1; store(); } else queue.splice(Math.min(3, queue.length), 0, i);
    card(false);
  };
  tab.onclick = function () { show(index); retry.style.display = 'none'; fill(); card(false); };
  var css = document.createElement('style');
  css.textContent = 'html body nav{gap:6px;padding-left:12px;padding-right:12px}html body nav button{padding-left:11px;padding-right:11px}html body nav button b{margin-right:6px}.fcp{flex:1;overflow:auto;padding:28px 14px}.fc{max-width:560px;margin:0 auto;text-align:center;border:2px solid #e5e7eb;border-radius:18px;padding:28px 22px;min-height:280px}' +
    '.fcn{margin:0 0 18px;color:#64748b;font-weight:700;font-size:14px}.fce{font-size:24px;margin:0 0 6px;line-height:1.4}.fcv{font-size:18px;color:#475569;margin:0 0 20px}' +
    '.fc h2{color:var(--t);margin:8px 0}.fcx{font-size:17px;margin:0 0 18px}.fc button{font:700 16px inherit;border:2px solid #cbd5e1;background:#fff;border-radius:999px;padding:10px 22px;margin:4px 6px;cursor:pointer}' +
    '.fc button.yes{background:var(--t);border-color:var(--t);color:#fff}';
  document.head.appendChild(css);
})();

/* recorded natural voice, paragraph letters, translation buttons (AUDIO and VI are filled in by web.py) */
(function () {
  var player = new Audio(), robot = say;
  say = function (w) {
    if (!AUDIO[w]) return robot(w);
    player.src = 'data:audio/mpeg;base64,' + AUDIO[w];
    player.play();
  };
  var pane = document.querySelector('.page.split .pane'), i = 0;
  $$('p', pane).forEach(function (p) {
    var first = p.firstChild, m = first && first.nodeType === 3 && first.textContent.match(/^([A-F])\.\s+/);
    if (!m) return;
    first.textContent = first.textContent.slice(m[0].length);
    var letter = document.createElement('b'), btn = document.createElement('button'), vi = document.createElement('div');
    letter.className = 'para'; letter.textContent = m[1]; p.insertBefore(letter, first);
    btn.type = 'button'; btn.className = 'tr'; btn.textContent = 'Dịch đoạn ' + m[1];
    vi.className = 'vi'; vi.textContent = VI[i++]; vi.hidden = true;
    p.after(btn, vi);
    btn.onclick = function () {
      vi.hidden = !vi.hidden;
      btn.textContent = (vi.hidden ? 'Dịch đoạn ' : 'Ẩn bản dịch ') + m[1];
      fit();
    };
  });
  var css = document.createElement('style');
  css.textContent = '.para{display:inline-block;min-width:1.7em;height:1.7em;line-height:1.7em;text-align:center;border-radius:7px;background:var(--t);color:#fff;margin-right:10px;font-weight:800}' +
    '.tr{display:inline-block;margin:-4px 0 14px;font:700 13px inherit;color:var(--t);background:none;border:1.5px solid #cbd5e1;border-radius:999px;padding:4px 14px;cursor:pointer}' +
    '.vi{margin:-4px 0 18px;padding:10px 14px;border-left:4px solid var(--t);background:rgba(100,116,139,.09);border-radius:0 10px 10px 0;line-height:1.7}.vi[hidden]{display:none}';
  document.head.appendChild(css);
})();
