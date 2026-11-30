/* GG website – Mac watch.
   The Mac website watcher calls this web app every 5 min (?k=KEY) = heartbeat.
   check() runs every 10 min, 07:00–22:00 Mon–Sat: if Linh's newest text in the doc is unanswered and the Mac has
   been silent > 15 min, write a ⏸ note under it (once) and email Mr. Nhan. */
var DOC_ID = '1-YtbhO_GgA4Acea1c5pp63m0XzPaGkM10V4KYsLiDaQ';
var TZ = 'Asia/Ho_Chi_Minh';
var STALE_MIN = 15;

function doGet(e) {
  var p = PropertiesService.getScriptProperties();
  var q = (e && e.parameter) || {};
  var key = p.getProperty('KEY');
  if (!key && q.init && String(q.init).length >= 24) {        // first call (by Mr. Nhan in the browser) sets the key
    p.setProperty('KEY', String(q.init));
    p.setProperty('BEAT', String(Date.now()));
    setup_();
    return ContentService.createTextOutput('GG Mac watch: OK – đã bật. Bạn có thể đóng tab này.');
  }
  if (!key || q.k !== key) return ContentService.createTextOutput('no');
  p.setProperty('BEAT', String(Date.now()));
  return ContentService.createTextOutput('ok');
}

function setup_() {
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('check').timeBased().everyMinutes(10).create();
}

function check() {
  var now = new Date();
  var h = +Utilities.formatDate(now, TZ, 'H'), dow = +Utilities.formatDate(now, TZ, 'u');
  if (h < 7 || h >= 22 || dow === 7) return;
  var p = PropertiesService.getScriptProperties();
  var beat = +(p.getProperty('BEAT') || 0);
  if (Date.now() - beat < STALE_MIN * 60000) return;            // Mac is awake – it will handle the doc itself

  var body = DocumentApp.openById(DOC_ID).getBody();
  var paras = body.getParagraphs(), start = -1, last = null;
  for (var i = 0; i < paras.length; i++) if (paras[i].getText().trim() === 'YÊU CẦU') start = i;
  for (var j = paras.length - 1; j > start; j--) {
    var hasImg = paras[j].findElement(DocumentApp.ElementType.INLINE_IMAGE);
    if (paras[j].getText().trim() || hasImg) { last = paras[j]; break; }
  }
  if (!last) return;
  var t = last.getText().trim();
  if (/^(✅|❓|💬|⏸)\s*Claude/.test(t)) return;                 // answered, or already told her

  var hm = Utilities.formatDate(now, TZ, 'HH:mm');
  body.insertParagraph(body.getChildIndex(last) + 1,
    '⏸ Claude (' + hm + '): Máy anh Nhân đang tắt nên em chưa làm được. Em đã báo anh Nhân, khi máy bật lên em sẽ làm ngay.');
  MailApp.sendEmail(Session.getEffectiveUser().getEmail(),
    'Linh has a website request – please open your Mac',
    'Linh wrote in "Quản trị website" at about ' + hm + ' and your Mac has been offline since ' +
    Utilities.formatDate(new Date(beat), TZ, 'dd/MM HH:mm') + '.\n\nHer latest text:\n' + (t || '(an image)').slice(0, 800) +
    '\n\nOpen the Mac (plugged in) and Claude will do it within 5 minutes.\nDoc: https://docs.google.com/document/d/' + DOC_ID + '/edit');
}
