/* Learn words: two rounds of learn -> match -> type -> use, then reviews on days 2, 4 and 7 */
(function () {
  var player = new Audio(), box = document.getElementById('learn'), K = 'gg_food_preview';
  say = function (w) { player.src = 'data:audio/mpeg;base64,' + AUDIO[w]; player.play(); };
  var M = { done: {} };
  try { M = JSON.parse(localStorage.getItem(K)) || M; } catch (e) {}
  function keep() { try { localStorage.setItem(K, JSON.stringify(M)); } catch (e) {} }
  var DAY = 864e5, STEPS = ['Học', 'Nối nghĩa', 'Gõ từ', 'Đặt vào câu'];
  function mix(a) { return a.slice().sort(function () { return Math.random() - .5; }); }
  function btn(t, fn, cls) { var b = document.createElement('button'); b.type = 'button'; b.className = 'lb ' + (cls || ''); b.textContent = t; b.onclick = fn; return b; }
  function el(tag, cls, inner) { var e = document.createElement(tag); e.className = cls || ''; e.innerHTML = inner || ''; return e; }
  function menu() {
    box.innerHTML = '';
    var list = el('div', 'wl');
    Object.keys(ITEMS).forEach(function (k, n) {
      var x = ITEMS[k], w = el('div', 'wr', '<div class="wk"><b>' + (n + 1) + '. ' + x.head + '</b></div><div class="wm">' + x.en + '<span class="vn">' + x.vi + '</span></div><div class="we"><div>• ' + x.ex + '<span class="vn">' + x.exv + '</span></div><div>• ' + x.ex2 + '<span class="vn">' + x.ex2v + '</span></div></div>');
      if (n === 0) {
        var h = el('div', 'wh', 'Words');
        h.appendChild(btn('Ôn tập: nghe – gõ từ', function () { if (Object.keys(SENT).length) dictate(); else run('Ôn tập', Object.keys(ITEMS), 2, menu); }, 'ot'));
        h.appendChild(el('span', 'tap', '<svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M4 3l7.5 18 2.4-7.4 7.4-2.4z" fill="#fff" stroke="#111" stroke-width="1.6" stroke-linejoin="round"/></svg>'));
        list.appendChild(h);
      }
      if (n === NW) list.appendChild(el('div', 'wh', 'Collocations'));
      w.firstChild.appendChild(btn('Nghe', function () { say(k); }, 'say2'));
      list.appendChild(w);
    });
    box.appendChild(list);
  }
  var EAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9h4l5-4v14l-5-4H3z"/><path d="M15 8.5a5 5 0 010 7M17.5 6a8.5 8.5 0 010 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
  function ear(k) { var b = btn('', function () { say(k); }, 'ear'); b.innerHTML = EAR; b.setAttribute('aria-label', 'Nghe'); return b; }
  function shell(note, done, total, quit) {
    box.innerHTML = '';
    var q = el('div', 'quiz', '<div class="qh"><b>' + note + '</b><span>' + (total ? done + ' / ' + total : '') + '</span></div><div class="qp"><i style="width:' + (total ? 100 * done / total : 0) + '%"></i></div>');
    if (quit) q.firstChild.appendChild(btn('Thoát', quit, 'out'));
    var body = el('div', 'qb'); q.appendChild(body); box.appendChild(q); fit();
    return body;
  }
  function card(k, note, next, done, total) {
    var x = ITEMS[k], c = shell(note, done, total, menu);
    var head = el('div', 'qt', '<h2>' + x.head + '</h2>'); head.appendChild(ear(k)); c.appendChild(head);
    c.appendChild(el('p', 'big', x.en)); c.appendChild(el('p', 'vn', x.vi)); c.appendChild(el('p', 'ex', x.ex + '<span class="vn">' + x.exv + '</span>'));
    c.appendChild(btn('Tiếp tục', next, 'yes'));
    say(k);
  }
  function run(title, keys, start, finish) {
    var step = start, queue = [];
    function begin() {
      if (step > (start === 2 ? 2 : 3)) return finish();
      queue = step === 0 ? keys.slice() : mix(keys);
      ask();
    }
    function ask() {
      if (!queue.length) { step++; return begin(); }
      var k = queue[0], x = ITEMS[k], note = title + ' · ' + (start === 2 ? 'Nghe – gõ từ' : STEPS[step]);
      var total = keys.length, done = keys.filter(function (o) { return queue.indexOf(o) < 0; }).length;
      if (step === 0) return card(k, note, function () { queue.shift(); ask(); }, done, total);
      var c = shell(note, done, total, menu);
      function mark(ok) {
        queue.shift();
        if (ok) { c.parentNode.classList.add('yes'); $$('button, input', c).forEach(function (b) { b.disabled = true; }); c.appendChild(el('p', 'good', '✓ Đúng')); setTimeout(ask, 800); return; }
        queue.push(k);
        card(k, 'Chưa đúng. Xem lại rồi làm lại sau.', ask, done, total);
      }
      function choices(list, label) {
        var g = el('div', 'qc'); c.appendChild(g);
        mix(list).forEach(function (o, n) { var b = btn('', function () { mark(o === k); }, 'wide'); b.innerHTML = '<em>' + 'ABCD'[n] + '</em><span>' + label(o) + '</span>'; g.appendChild(b); });
      }
      function others() { return [k].concat(mix(keys.filter(function (o) { return o !== k; })).slice(0, 3)); }
      if (step === 1) {
        var head = el('div', 'qt', '<h2>' + x.head + '</h2>'); head.appendChild(ear(k)); c.appendChild(head);
        choices(others(), function (o) { return ITEMS[o].en + ' — ' + ITEMS[o].vi; });
      } else if (step === 3) {
        c.appendChild(el('p', 'big', x.cloze.replace('____', '________')));
        choices(others(), function (o) { return ITEMS[o].k; });
      } else {
        var ask1 = el('div', 'qt', '<div><p class="big">' + x.en + '</p><p class="vn">' + x.vi + '</p></div>'); ask1.appendChild(ear(k)); c.appendChild(ask1);
        /* one box per letter (first letter given); they fill as the student types */
        var slots = el('div', 'qs', k.split(' ').map(function (w) { return '<span>' + w.split('').map(function () { return '<i></i>'; }).join('') + '</span>'; }).join(''));
        var cells = $$('i', slots), letters = k.replace(/ /g, '');
        var row = el('div', 'qi'), i = el('input', 'li'); i.type = 'text'; i.placeholder = 'Gõ từ tiếng Anh'; i.autocomplete = 'off'; i.spellcheck = false;
        function fill() { var t = i.value.replace(/ /g, ''); cells.forEach(function (cell, n) { cell.textContent = t[n] || (n === 0 ? letters[0] : ''); cell.className = t[n] ? 'in' : (n === 0 ? 'hint' : ''); }); }
        function go() { if (i.value.trim()) mark(norm(i.value) === norm(k)); }
        i.oninput = fill;
        i.onkeydown = function (e) { if (e.key === 'Enter') go(); };
        row.appendChild(i); row.appendChild(btn('Kiểm tra', go, 'yes'));
        c.appendChild(slots); c.appendChild(row); fill();
        i.focus(); say(k);
      }
    }
    begin();
  }
  /* listen and write: 10 words and a short sentence with each, all in random order; the other 10 come next time */
  function dictate() {
    var all = Object.keys(ITEMS), seen = M.heard || [];
    var fresh = mix(all.filter(function (k) { return seen.indexOf(k) < 0; }));
    var keys = fresh.concat(mix(all.filter(function (k) { return fresh.indexOf(k) < 0; }))).slice(0, 10);
    M.heard = fresh.length > 10 ? seen.concat(keys) : []; keep();
    var queue = mix(keys.map(function (k) { return { k: k }; }).concat(keys.map(function (k) { return { k: k, s: true }; })));
    var total = queue.length, done = 0;
    function plain(t) { return t.toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').replace(/ +/g, ' ').trim(); }
    function ask() {
      if (!queue.length) {
        var end = shell('Hoàn thành', total, total, menu);
        end.appendChild(el('p', 'good', '✓ Đã nghe và viết xong'));
        end.appendChild(btn('Làm 10 từ tiếp theo', dictate, 'yes'));
        return;
      }
      var q = queue[0], k = q.k, text = q.s ? SENT[k] : k, id = q.s ? 's:' + k : k;
      var c = shell('Nghe – viết · ' + (q.s ? 'Câu' : 'Từ'), done, total, menu);
      function play(rate) { say(id); player.playbackRate = rate; }
      var row0 = el('div', 'qt'), hear = btn('', function () { play(1); }, 'ear'); hear.innerHTML = EAR; hear.setAttribute('aria-label', 'Nghe');
      row0.appendChild(hear); row0.appendChild(btn('Nghe chậm', function () { play(.7); }));
      var hold = btn('Tạm dừng', function () { if (player.paused) player.play(); else player.pause(); });   // stop half-way and continue
      var label = function () { hold.textContent = player.paused && !player.ended && player.currentTime > 0 ? 'Nghe tiếp' : 'Tạm dừng'; };
      player.onplay = player.onpause = player.onended = label;
      row0.appendChild(hold);
      c.appendChild(row0);
      if (!q.s) c.appendChild(el('p', 'vn', ITEMS[k].vi));
      var i = el('input', 'li' + (q.s ? ' long' : '')); i.type = 'text'; i.autocomplete = 'off'; i.spellcheck = false; i.setAttribute('autocorrect', 'off'); i.setAttribute('autocapitalize', 'off');
      i.placeholder = q.s ? 'Gõ cả câu nghe được' : 'Gõ từ nghe được';
      var check = btn('Kiểm tra', go, 'yes'), out = el('div');
      var skip = btn('Tiếp theo ›', function () {   // move on; a skipped item comes back once, at the end
        queue.shift(); if (q.skipped) total--; else { q.skipped = true; queue.push(q); }
        ask();
      }, 'skip');
      c.appendChild(i); c.appendChild(check); c.appendChild(skip); c.appendChild(out);
      i.onkeydown = function (e) { if (e.key === 'Enter') { e.preventDefault(); go(); } };
      function go() {
        if (i.disabled || !i.value.trim()) return;
        var ok = plain(i.value) === plain(text), typed = plain(i.value).split(' ');
        i.disabled = true; check.disabled = true; skip.remove(); queue.shift();
        if (ok) done++; else queue.push(q);
        /* show the answer; words that were missed or misspelt are marked */
        var marked = text.split(' ').map(function (w) { var at = typed.indexOf(plain(w)); if (at < 0) return '<u class="miss">' + w + '</u>'; typed.splice(0, at + 1); return w; }).join(' ');
        out.appendChild(el('p', ok ? 'good' : 'bad', ok ? '✓ Đúng' : 'Chưa đúng. Câu này sẽ quay lại.'));
        out.appendChild(el('p', 'big', ok ? text : marked));
        var next = btn('Tiếp tục', ask, 'yes'); out.appendChild(next); next.focus(); fit();
      }
      i.focus(); play(1);
    }
    ask();
  }
  menu();

  /* mark this lesson as learned (kept in this browser; the topic list reads the same record) */
  (function () {
    var slug = 'preview';
    try { var m = window.parent.location.pathname.match(/vocabulary\/([^\/]+)/); if (m) slug = m[1]; } catch (e) {}
    function all() { try { return JSON.parse(localStorage.getItem('gg_done')) || {}; } catch (e) { return {}; } }
    var a = el('a', 'done'); a.setAttribute('role', 'button'); a.tabIndex = 0;
    function paint() { var on = !!all()[slug]; a.textContent = on ? '✓ Đã học' : 'Đánh dấu đã học'; a.classList.toggle('yes', on); }
    a.onclick = function () {
      var d = all();
      if (d[slug]) delete d[slug]; else d[slug] = new Date().toISOString().slice(0, 10);
      try { localStorage.setItem('gg_done', JSON.stringify(d)); } catch (e) {}
      paint();
    };
    a.onkeydown = function (e) { if (e.key === 'Enter') a.onclick(); };
    document.querySelector('nav').appendChild(a);
    paint();
  })();

  /* one translate button for the passage, tap meanings for the extra words */
  var pas = document.getElementById('pas'), vi = el('div', 'vi'), bar = el('div', 'bar');
  var right = $$('.page.split .pane')[1], qs = right.querySelector('.inner'), shown = false, wide = window.matchMedia('(min-width:801px)');
  var tr = btn('Dịch sang tiếng Việt', function () { toggle(!shown); }, 'tr');
  var title = $$('.page.split h2')[0];
  title.innerHTML = '<span class="al" data-a="t">' + title.innerHTML + '</span>';
  var speak = title.querySelector('#readbtn'); if (speak) title.appendChild(speak);   // beside the highlight span, not inside it
  vi.innerHTML = '<h2><span class="al" data-a="t">' + VT + '</span></h2><p class="vt">' + VI + '</p>';
  vi.insertBefore($$('.page.split .pic')[0].cloneNode(true), vi.querySelector('.vt')); bar.hidden = true; pas.after(tr); document.body.appendChild(bar);
  function toggle(on) {
    shown = on; light(null);
    tr.textContent = on ? 'Ẩn bản dịch' : 'Dịch sang tiếng Việt';
    if (on && wide.matches) { right.insertBefore(vi, qs); qs.style.display = 'none'; right.scrollTop = 0; }
    else { qs.style.display = ''; if (on) tr.after(vi); else vi.remove(); }
    fit();
  }
  function light(n) {
    $$('.al.lit').forEach(function (s) { s.classList.remove('lit'); });
    bar.hidden = true;
    if (n === null) return;
    $$('.al[data-a="' + n + '"]').forEach(function (s) { s.classList.add('lit'); });
    if (!wide.matches) { bar.textContent = $$('.al[data-a="' + n + '"]').filter(function (s) { return !vi.contains(s); })[0].textContent + '  ↔  ' + vi.querySelector('[data-a="' + n + '"]').textContent; bar.hidden = false; }
  }
  [title, pas, vi].forEach(function (box) {
    $$('.al', box).forEach(function (s) {
      s.addEventListener('mouseenter', function () { if (shown) light(s.dataset.a); });
      s.addEventListener('mouseleave', function () { if (shown && wide.matches) light(null); });
      s.addEventListener('click', function () { if (shown) light(s.dataset.a); });
    });
  });
  $$('nav button').forEach(function (b) { b.addEventListener('click', function () { if (shown) toggle(false); }); });
  $$('.x', pas).forEach(function (s) {
    s.onclick = function () {
      var n = s.nextSibling;
      if (n && n.className === 'xm') n.remove(); else s.after(el('span', 'xm', ' (' + s.dataset.m + ')'));
      fit();
    };
  });

  $$('.hint').forEach(function (b) {
    b.onclick = function () { var m = b.closest('.ex-card').querySelector('.model'); m.hidden = !m.hidden; fit(); };
  });
  $$('header button').filter(function (b) { return b.textContent === 'Làm lại từ đầu'; }).forEach(function (b) {
    var old = b.onclick;
    b.onclick = function () { old(); if (!$$('[data-q]').some(function (q) { return q.value || q.querySelector('input:checked'); })) { M = { done: {} }; keep(); menu(); try { localStorage.removeItem('gg_food_w2'); } catch (e) {} } };
  });

  document.getElementById('font').after(document.getElementById('minus'), document.getElementById('plus'));

  /* phone: one row with text size and answers; the other tools open from one button */
  var more = btn('Công cụ ▾', function () {
    var open = document.body.classList.toggle('tools');
    more.textContent = open ? 'Công cụ ▴' : 'Công cụ ▾';
    fit();
  }, 'more');
  document.querySelector('header').appendChild(more);

  /* Learn words needs no answer or restart buttons */
  $$('header button').forEach(function (b) { if (b.textContent === 'Làm lại từ đầu') b.classList.add('reset'); });
  $$('nav button').forEach(function (b, i) { b.addEventListener('click', function () { document.body.classList.toggle('learn', i === 1); }); });

  var css = document.createElement('style');
  css.textContent = '.li.long{width:min(100%,680px);font-size:20px}.bad{color:#b91c1c;font-weight:800}.miss{color:#b91c1c;font-weight:800;text-underline-offset:4px}.qt .ear+.lb{font-size:14px;padding:6px 14px}.lc{max-width:640px;margin:0 auto;text-align:center}.lc h2{font-size:30px;color:var(--t);margin:10px 0}.lc .big{font-size:22px;line-height:1.5}.lc .vn{color:#475569}.lc .ex{margin:14px 0}' +
    '.rv{margin-top:26px;border-top:2px solid #e5e7eb;padding-top:8px}.rv h3{color:var(--t);margin:8px 0}.wl{max-width:980px;margin:0 auto;text-align:left}.wh{color:var(--t);font-weight:800;font-size:20px;border-bottom:3px solid var(--t);padding:14px 0 6px}.wr{display:grid;grid-template-columns:230px 1fr 1.3fr;gap:6px 22px;align-items:center;padding:11px 4px;border-bottom:1px solid #e5e7eb;line-height:1.5}.wk{display:flex;align-items:center;justify-content:space-between;gap:8px;color:var(--t)}.wm .vn{display:block;color:#475569}.wr .say2{padding:3px 9px;margin:0}@media(max-width:800px){.wr{grid-template-columns:1fr}}.ex-card select{font:inherit;margin-left:10px}.ls{color:#64748b;font-weight:700;font-size:14px}.lb{font-family:inherit;font-weight:700;font-size:16px;border:2px solid #cbd5e1;background:#fff;color:#1f2937;border-radius:999px;padding:10px 22px;margin:5px;cursor:pointer}' +
    '.lb.yes{background:var(--t);border-color:var(--t);color:#fff}.lb.wide{display:block;width:100%;border-radius:12px;text-align:left;margin:8px 0;font-weight:500}.lb.quiet{display:block;margin:18px auto 0;border:0;color:#64748b;font-size:13px}.lb:disabled{opacity:.45;cursor:default}' +
    '.li{display:block;margin:12px auto;font:inherit;font-size:22px;text-align:center;padding:10px;border:2px solid #cbd5e1;border-radius:12px;width:min(100%,420px)}.good{color:#15803d;font-weight:800;font-size:20px}' +
    '.x{border-bottom:2px dotted var(--t);cursor:pointer;font-weight:700}.xm{color:#475569;font-style:italic}.lb.tr{font-size:14px;padding:6px 16px;margin:4px 0 14px;color:var(--t)}.vi{padding:16px 22px;line-height:1.9;font-size:var(--fs,18px)}.al{border-radius:4px}.al.lit{background:#fde047;color:#111;box-shadow:0 0 0 2px #fde047;cursor:pointer}.bar{position:fixed;left:8px;right:8px;bottom:8px;z-index:50;background:#111827;color:#fff;border-radius:12px;padding:10px 14px;font-size:15px;text-align:center}.bar[hidden]{display:none}';
  document.head.appendChild(css);
  var plainCss = document.querySelectorAll('head style');
  [].forEach.call(plainCss, function (s) { if (s.textContent.indexOf('/* plain, hand-made look') === 0) document.head.appendChild(s); });
})();
