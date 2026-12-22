/* read the passage aloud: the speaker button is an on/off switch, yellow when on. Only when on does anything
   speak: it reads from the cursor (or the title), and a click on a word reads from there. Off = clicks are silent. */
(function () {
  var b = document.getElementById('readbtn'), pas = document.getElementById('pas'); if (!b) return;
  var a = new Audio(READ);
  var css = document.createElement('style');
  /* title and button stay on one line: a long title wraps beside the button, never under it */
  css.textContent = 'h2:has(>#readbtn){display:flex;align-items:center;gap:10px}h2:has(>#readbtn)[hidden]{display:none}#readbtn{flex:none;width:34px;height:34px;padding:6px;border-radius:50%;border:1.5px solid var(--t);background:#fff;color:var(--t);cursor:pointer}' +
    '#readbtn svg{width:100%;height:100%;fill:currentColor;display:block}#readbtn .s{display:none}#readbtn.on{background:#ffd43b;border-color:#e8a200;color:#1a1a1a}';
  document.head.appendChild(css);
  /* a flashing cursor, as in Word: where the click landed, then the word being read */
  var cur = document.createElement('i'), at_ = -1;
  cur.id = 'caret'; pas.style.position = 'relative'; pas.style.cursor = 'text'; pas.appendChild(cur);
  css.textContent += '#caret{position:absolute;width:2.5px;margin-left:-1px;background:#d9480f;display:none;pointer-events:none;animation:blink 1s step-end infinite}@keyframes blink{50%{opacity:0}}';
  function put(at) {   /* at = character position in the passage, not counting the meanings shown after words */
    var w = document.createTreeWalker(pas, NodeFilter.SHOW_TEXT), n, seen = 0;
    while ((n = w.nextNode())) {
      if (n.parentElement.closest('.xm')) continue;
      if (at < seen + n.data.length) {
        var r = document.createRange(); r.setStart(n, at - seen); r.setEnd(n, at - seen + 1);
        var c = r.getClientRects()[0], box = pas.getBoundingClientRect(); if (!c) return;
        cur.style.left = c.left - box.left + 'px'; cur.style.top = c.top - box.top + 'px'; cur.style.height = c.height + 'px';
        cur.style.display = 'block'; at_ = at; return;
      }
      seen += n.data.length;
    }
  }
  function follow() {
    if (a.paused) return;
    var at = null; TIMES.forEach(function (w) { if (w[0] <= a.currentTime + 0.05) at = w[1]; });
    if (at === null) cur.style.display = 'none'; else if (at !== at_ || cur.style.display === 'none') put(at);
    requestAnimationFrame(follow);
  }
  a.addEventListener('playing', follow);
  a.addEventListener('ended', function () { cur.style.display = 'none'; });
  window.addEventListener('resize', function () { if (cur.style.display === 'block') put(at_); });
  var on = false;
  function power(yes) { on = yes; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); if (!on) a.pause(); }
  b.onclick = function () { power(!on); if (on) { if (cur.style.display !== 'block') a.currentTime = 0; a.play(); } };
  $$('nav button').forEach(function (n) { n.addEventListener('click', function () { power(false); }); });

  pas.addEventListener('click', function (e) {
    /* leave alone: underlined words (they show the meaning), highlights, drawing, and text being selected */
    if (pen || e.target.closest('.x,.xm,[class^="hl-"]') || !getSelection().isCollapsed) return;
    var node, off, p;
    if (document.caretRangeFromPoint) { p = document.caretRangeFromPoint(e.clientX, e.clientY); if (p) { node = p.startContainer; off = p.startOffset; } }
    else if (document.caretPositionFromPoint) { p = document.caretPositionFromPoint(e.clientX, e.clientY); if (p) { node = p.offsetNode; off = p.offset; } }
    if (!node || !pas.contains(node)) return;
    var r = document.createRange(); r.setStart(pas, 0); r.setEnd(node, off);
    var before = r.cloneContents();
    Array.prototype.forEach.call(before.querySelectorAll('.xm'), function (m) { m.remove(); });
    var at = before.textContent.length, from = TIMES[0][0];
    var word = TIMES[0][1];
    TIMES.forEach(function (w) { if (w[1] <= at) { from = w[0]; word = w[1]; } });
    put(word); a.currentTime = from; if (on) a.play();
  });
})();
