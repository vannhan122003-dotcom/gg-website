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
  function due() {
    var out = [];
    Object.keys(M.done).forEach(function (k) {
      var d = M.done[k], gap = [2, 4, 7][d.n];
      if (gap && Date.now() - d.at >= gap * DAY) out.push(k);
    });
    return out;
  }
  function menu() {
    box.innerHTML = '';
    var c = el('div', 'lc', '<h2>15 words and 5 collocations</h2><p>Bấm 🔊 để nghe. Học xong thì sang Exercises.</p>');
    c.appendChild(btn('Ôn tập: nghe nghĩa, gõ từ', function () {
      run('Ôn tập', ROUNDS[0].concat(ROUNDS[1]), 2, menu);
    }));
    box.appendChild(c);
    var list = el('div', 'wl');
    Object.keys(ITEMS).forEach(function (k, n) {
      var x = ITEMS[k], w = el('div', 'wr', '<div class="wk"><b>' + (n + 1) + '. ' + x.head + '</b></div><div class="wm">' + x.en + '<span class="vn">' + x.vi + '</span></div><div class="we">' + x.ex + '</div>');
      if (n === 0) list.appendChild(el('div', 'wh', 'Words'));
      if (n === 15) list.appendChild(el('div', 'wh', 'Collocations'));
      w.firstChild.appendChild(btn('🔊', function () { say(k); }, 'say2'));
      list.appendChild(w);
    });
    box.appendChild(list);
  }
  function card(k, note, next) {
    var x = ITEMS[k];
    box.innerHTML = '';
    var c = el('div', 'lc', '<p class="ls">' + note + '</p><h2>' + x.head + '</h2>');
    c.appendChild(btn('🔊 Nghe', function () { say(k); }));
    c.appendChild(el('p', 'big', x.en)); c.appendChild(el('p', 'vn', x.vi)); c.appendChild(el('p', 'ex', x.ex));
    c.appendChild(btn('Tiếp tục', next, 'yes'));
    box.appendChild(c);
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
      var k = queue[0], x = ITEMS[k], note = title + ' · ' + STEPS[step] + ' · còn ' + queue.length;
      if (step === 0) return card(k, note, function () { queue.shift(); ask(); });
      box.innerHTML = '';
      var c = el('div', 'lc', '<p class="ls">' + note + '</p>');
      box.appendChild(c);
      function mark(ok) {
        queue.shift();
        if (ok) { c.appendChild(el('p', 'good', '✓ Đúng')); setTimeout(ask, 700); return; }
        queue.push(k);
        card(k, 'Chưa đúng. Xem lại rồi làm lại sau.', ask);
      }
      function choices(list, label) {
        mix(list).forEach(function (o) { c.appendChild(btn(label(o), function () { mark(o === k); }, 'wide')); });
      }
      function others() { return [k].concat(mix(keys.filter(function (o) { return o !== k; })).slice(0, 3)); }
      if (step === 1) {
        c.appendChild(el('h2', '', x.head));
        choices(others(), function (o) { return ITEMS[o].en + ' — ' + ITEMS[o].vi; });
      } else if (step === 3) {
        c.appendChild(el('p', 'big', x.cloze.replace('____', '________')));
        choices(others(), function (o) { return ITEMS[o].k; });
      } else {
        c.appendChild(el('p', 'big', x.en)); c.appendChild(el('p', 'vn', x.vi));
        c.appendChild(btn('🔊 Nghe', function () { say(k); }));
        var i = el('input', 'li'); i.type = 'text'; i.placeholder = 'Gõ từ tiếng Anh'; i.autocomplete = 'off'; i.spellcheck = false;
        c.appendChild(i);
        function go() { if (i.value.trim()) mark(norm(i.value) === norm(k)); }
        i.onkeydown = function (e) { if (e.key === 'Enter') go(); };
        c.appendChild(btn('Kiểm tra', go, 'yes'));
        i.focus(); say(k);
      }
      c.appendChild(btn('Thoát vòng', menu, 'quiet'));
    }
    begin();
  }
  menu();

  /* one translate button for the passage, tap meanings for the extra words */
  var pas = document.getElementById('pas'), vi = el('div', 'vi'), bar = el('div', 'bar');
  var right = $$('.page.split .pane')[1], qs = right.querySelector('.inner'), shown = false, wide = window.matchMedia('(min-width:801px)');
  var tr = btn('Dịch sang tiếng Việt', function () { toggle(!shown); }, 'tr');
  vi.innerHTML = VI; bar.hidden = true; pas.after(tr); document.body.appendChild(bar);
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
    if (!wide.matches) { bar.textContent = pas.querySelector('[data-a="' + n + '"]').textContent + '  ↔  ' + vi.querySelector('[data-a="' + n + '"]').textContent; bar.hidden = false; }
  }
  [pas, vi].forEach(function (box) {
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

  var zs = document.getElementById('zs'), name = document.getElementById('sname');
  zs.onclick = function () {
    var m = document.getElementById('zm');
    function score(sel) {
      var Q = $$('[data-q]', sel === '.page.split' ? document.querySelector(sel) : $$('.page')[2]), ok = 0;
      Q.forEach(function (q) {
        var v = q.matches('input,select') ? q.value : ((q.querySelector('input:checked') || {}).value || '');
        if (norm(v) === norm(q.dataset.answer)) ok++;
      });
      return ok + '/' + Q.length;
    }
    if (!name.value.trim()) { m.textContent = 'Nhập họ tên và lớp trước khi gửi.'; name.focus(); return; }
    var text = 'Food and the Environment - ' + name.value.trim() + '\nBài đọc: ' + score('.page.split') + '\nBài tập từ vựng: ' + score('.page:nth-of-type(3)') +
      '\nThời gian: ' + Math.floor(t / 60) + ' phút\n\n' + $$('textarea').map(function (a, i) { return (i + 1) + '. ' + a.value; }).join('\n');
    var y = el('textarea'); y.value = text; document.body.appendChild(y); y.select();
    var copied = document.execCommand('copy'); y.remove();
    m.textContent = copied ? '✓ Đã sao chép. Hãy dán vào Zalo và gửi cho thầy Nhân.' : 'Không sao chép được – hãy tự chọn và sao chép bài làm.';
    window.open('https://zalo.me/0984351477', '_blank');
  };
  $$('header button').filter(function (b) { return b.textContent === 'Làm lại từ đầu'; }).forEach(function (b) {
    var old = b.onclick;
    b.onclick = function () { old(); if (!$$('[data-q]').some(function (q) { return q.value || q.querySelector('input:checked'); })) { M = { done: {} }; keep(); menu(); } };
  });

  var css = document.createElement('style');
  css.textContent = '.lc{max-width:640px;margin:0 auto;text-align:center}.lc h2{font-size:30px;color:var(--t);margin:10px 0}.lc .big{font-size:22px;line-height:1.5}.lc .vn{color:#475569}.lc .ex{margin:14px 0}' +
    '.rv{margin-top:26px;border-top:2px solid #e5e7eb;padding-top:8px}.rv h3{color:var(--t);margin:8px 0}.wl{max-width:980px;margin:18px auto 0;text-align:left}.wh{color:var(--t);font-weight:800;font-size:20px;border-bottom:3px solid var(--t);padding:14px 0 6px}.wr{display:grid;grid-template-columns:230px 1fr 1.3fr;gap:6px 22px;align-items:center;padding:11px 4px;border-bottom:1px solid #e5e7eb;line-height:1.5}.wk{display:flex;align-items:center;justify-content:space-between;gap:8px;color:var(--t)}.wm .vn{display:block;color:#475569}.wr .say2{padding:3px 9px;margin:0}@media(max-width:800px){.wr{grid-template-columns:1fr}}.ex-card select{font:inherit;margin-left:10px}.ls{color:#64748b;font-weight:700;font-size:14px}.lb{font-family:inherit;font-weight:700;font-size:16px;border:2px solid #cbd5e1;background:#fff;color:#1f2937;border-radius:999px;padding:10px 22px;margin:5px;cursor:pointer}' +
    '.lb.yes{background:var(--t);border-color:var(--t);color:#fff}.lb.wide{display:block;width:100%;border-radius:12px;text-align:left;margin:8px 0;font-weight:500}.lb.quiet{display:block;margin:18px auto 0;border:0;color:#64748b;font-size:13px}.lb:disabled{opacity:.45;cursor:default}' +
    '.li{display:block;margin:12px auto;font:inherit;font-size:22px;text-align:center;padding:10px;border:2px solid #cbd5e1;border-radius:12px;width:min(100%,420px)}.good{color:#15803d;font-weight:800;font-size:20px}' +
    '.x{border-bottom:2px dotted var(--t);cursor:pointer;font-weight:700}.xm{color:#475569;font-style:italic}.lb.tr{font-size:14px;padding:6px 16px;margin:4px 0 14px;color:var(--t)}.vi{padding:16px 22px;line-height:1.9;font-size:var(--fs,18px)}.al{border-radius:4px}.al.lit{background:#fde047;color:#111;box-shadow:0 0 0 2px #fde047;cursor:pointer}.bar{position:fixed;left:8px;right:8px;bottom:8px;z-index:50;background:#111827;color:#fff;border-radius:12px;padding:10px 14px;font-size:15px;text-align:center}.bar[hidden]{display:none}';
  document.head.appendChild(css);
})();
