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

})();
