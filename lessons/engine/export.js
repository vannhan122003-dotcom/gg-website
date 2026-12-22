/* Writing tab: save the student's sentences as a Word file to send to the teacher */
(function () {
  var wide = document.querySelectorAll('.page')[3].querySelector('.inner');
  var bar = document.createElement('div');
  bar.className = 'ex-card exp';
  bar.innerHTML = '<input type="text" id="sname" placeholder="Họ và tên" autocomplete="name"><input type="text" id="sclass" placeholder="Lớp"><button type="button" class="go" id="word">Xuất file Word</button><span>Tải file rồi gửi cho giáo viên.</span>';
  wide.appendChild(bar);
  var st = document.createElement('style');
  st.textContent = '.exp{display:flex;flex-wrap:wrap;gap:8px;align-items:center}html body .exp input{flex:1 1 180px;width:auto!important}html body .exp #sclass{flex:0 1 110px}.exp span{color:#64748b;font-size:13px}';
  document.head.appendChild(st);
  var name = document.getElementById('sname'), cls = document.getElementById('sclass');
  try { var me = JSON.parse(localStorage.getItem('gg_student') || '{}'); name.value = me.n || ''; cls.value = me.c || ''; } catch (e) {}
  [name, cls].forEach(function (i) { i.addEventListener('input', function () { try { localStorage.setItem('gg_student', JSON.stringify({ n: name.value, c: cls.value })); } catch (e) {} }); });

  function x(s) { return String(s).replace(/[^\t\n\x20-\uD7FF\uD800-\uDFFF\uE000-\uFFFD]/g, '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function run(text, bold) {
    return '<w:r>' + (bold ? '<w:rPr><w:b/></w:rPr>' : '') + String(text).split('\n').map(function (l) { return '<w:t xml:space="preserve">' + x(l) + '</w:t>'; }).join('<w:br/>') + '</w:r>';
  }
  function para(runs, style) { return '<w:p>' + (style ? '<w:pPr><w:pStyle w:val="' + style + '"/></w:pPr>' : '') + runs + '</w:p>'; }

  /* a .docx is a zip of XML files; stored without compression */
  var CRC = []; for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; CRC[n] = c >>> 0; }
  function zip(files) {
    var enc = new TextEncoder(), parts = [], dir = [], at = 0;
    function le(a) { var o = []; a.forEach(function (p) { for (var i = 0; i < p[1]; i++) o.push((p[0] >>> (8 * i)) & 255); }); return new Uint8Array(o); }
    files.forEach(function (f) {
      var nm = enc.encode(f[0]), d = enc.encode(f[1]), c = 0xFFFFFFFF;
      for (var i = 0; i < d.length; i++) c = CRC[(c ^ d[i]) & 255] ^ (c >>> 8);
      c = (c ^ 0xFFFFFFFF) >>> 0;
      var common = [[20, 2], [0x800, 2], [0, 2], [0, 2], [0x21, 2], [c, 4], [d.length, 4], [d.length, 4], [nm.length, 2], [0, 2]];
      parts.push(le([[0x04034b50, 4]].concat(common)), nm, d);
      dir.push(le([[0x02014b50, 4], [20, 2]].concat(common, [[0, 2], [0, 2], [0, 2], [0, 4], [at, 4]])), nm);
      at += 30 + nm.length + d.length;
    });
    var size = dir.reduce(function (s, p) { return s + p.length; }, 0);
    return new Blob(parts.concat(dir, [le([[0x06054b50, 4], [0, 2], [0, 2], [files.length, 2], [files.length, 2], [size, 4], [at, 4], [0, 2]])]), { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' });
  }

  function docx() {
    var W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"', head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>';
    var title = document.title, d = new Date();
    var body = para(run('Writing: ' + title), 'Title') +
      para(run('Họ và tên: ', true) + run(name.value.trim())) + para(run('Lớp: ', true) + run(cls.value.trim())) +
      para(run('Ngày: ', true) + run(d.toLocaleDateString('en-GB'))) + para(run('Write one sentence with each pair of words.'));
    $$('textarea').forEach(function (a) {
      var words = a.parentNode.querySelector('.wp span').textContent.replace(/^\s*\d+\.\s*/, '');
      body += para(run(words, true), 'Item') + para(run(a.value.trim()), 'Answer');
    });
    var style = function (id, ppr, rpr) { return '<w:style w:type="paragraph" w:styleId="' + id + '"><w:name w:val="' + id + '"/><w:pPr>' + ppr + '</w:pPr><w:rPr>' + rpr + '</w:rPr></w:style>'; };
    var rel = function (list) { return head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + list.map(function (r, i) { return '<Relationship Id="rId' + (i + 1) + '" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/' + r[0] + '" Target="' + r[1] + '"/>'; }).join('') + '</Relationships>'; };
    var type = function (p, t) { return '<Override PartName="/word/' + p + '.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.' + t + '+xml"/>'; };
    return zip([
      ['[Content_Types].xml', head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>' + type('document', 'document.main') + type('styles', 'styles') + type('numbering', 'numbering') + '</Types>'],
      ['_rels/.rels', rel([['officeDocument', 'word/document.xml']])],
      ['word/_rels/document.xml.rels', rel([['styles', 'styles.xml'], ['numbering', 'numbering.xml']])],
      ['word/styles.xml', head + '<w:styles ' + W + '><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="26"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="80"/></w:pPr></w:pPrDefault></w:docDefaults>' +
        style('Title', '<w:jc w:val="center"/>', '<w:b/><w:sz w:val="28"/>') + style('Item', '<w:keepNext/><w:numPr><w:numId w:val="1"/></w:numPr>', '') + style('Answer', '<w:spacing w:after="200"/><w:ind w:left="720"/>', '') + '</w:styles>'],
      ['word/numbering.xml', head + '<w:numbering ' + W + '><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>'],
      ['word/document.xml', head + '<w:document ' + W + '><w:body>' + body + '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr></w:body></w:document>']
    ]);
  }

  document.getElementById('word').onclick = function () {
    if (!$$('textarea').some(function (a) { return a.value.trim(); })) { alert('Hãy viết ít nhất một câu trước khi xuất file.'); return; }
    if (!name.value.trim()) { alert('Hãy nhập họ và tên.'); name.focus(); return; }
    var a = document.createElement('a');
    a.href = URL.createObjectURL(docx());
    a.download = ['Writing', document.title, name.value.trim(), cls.value.trim()].filter(Boolean).join(' - ').replace(/[\\\/:*?"<>|]/g, ' ') + '.docx';
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 60000);
  };
})();
