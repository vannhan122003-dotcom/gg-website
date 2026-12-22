ObjC.import('Foundation');const R=p=>ObjC.unwrap($.NSString.stringWithContentsOfFileEncodingError(p,4,null));var TEMPLATE_B64='',imageStore={},imageDims={};function b64ToUtf8(){return R("/Users/nhan/bin/ggweb/lessons/vocab_food_env/tpl.html")}const ROMAN=['I','II','III','IV','V','VI'];
function esc(s){
  return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}
function escJs(s){
  return String(s == null ? '' : s).replace(/\\/g,'\\\\').replace(/'/g,"\\'");
}

/* ============================================================
   BLOCK RENDERERS — theory section content (JSON -> HTML)
   ============================================================ */
function renderBlock(b){
  switch(b.type){
    case 'p':
      return '<p>' + resolveInlineImages(b.html || '') + '</p>';
    case 'h4':
      return '<h4 class="sub-h">' + esc(b.text) + '</h4>';
    case 'clause_box': {
      const items = (b.items || []).map(it =>
        '<div><b>' + esc(it.label) + '</b>' + (it.def ? ' — ' + esc(it.def) : '') +
        (it.example ? '<br><em>' + esc(it.example) + '</em>' : '') + '</div>'
      ).join('');
      return '<div class="clause-box">' + items + '</div>';
    }
    case 'table': {
      const headRow = '<tr>' + (b.headers || []).map(h => '<th>' + esc(h) + '</th>').join('') + '</tr>';
      const bodyRows = (b.rows || []).map(r =>
        '<tr>' + r.map(c => '<td>' + (c || '') + '</td>').join('') + '</tr>'
      ).join('');
      return '<table class="gram-table">' + headRow + bodyRows + '</table>';
    }
    case 'fanboys': {
      const spans = (b.words || []).map(w => '<span>' + esc(w) + '</span>').join('');
      return '<div class="fanboys">' + spans + '</div>';
    }
    case 'note':
      return '<div class="note">' + resolveInlineImages(b.html || '') + '</div>';
    case 'example_para':
      return '<div class="example-para highlightable">' + resolveInlineImages(b.html || '') + '</div>';
    case 'ielts_example': {
      let out = '<div class="ielts-label">IELTS Writing example</div>';
      (b.examples || []).forEach(ex => {
        out += '<div class="example-para highlightable">' + resolveInlineImages(ex.html || '') + '</div>';
      });
      if(b.explanation) out += '<p style="margin-top:10px;">' + resolveInlineImages(b.explanation) + '</p>';
      return out;
    }
    case 'quick_check': {
      const opts = (b.options || []).map(o =>
        '<button class="qc-opt" data-correct="' + (o.correct ? 'true' : 'false') +
        '" onclick="checkAnswer(this,' + (o.correct ? 'true' : 'false') + ')">' + esc(o.text) + '</button>'
      ).join('');
      return '<div class="quick-check"><div class="qc-label" data-i18n="quick_check">Quick check</div>' +
        '<p class="qc-q">' + esc(b.question) + '</p><div class="qc-options">' + opts +
        '</div><div class="qc-feedback"></div></div>';
    }
    case 'image': {
      const uri = imageStore[b.id];
      if(!uri) return '';
      return renderDiagramBlock(uri, isLargeDiagram(imageDims[b.id]));
    }
    default:
      return '';
  }
}

// Wide charts (S/V/O-style sentence diagrams) and large, detail-dense pictures (multi-step
// process flowcharts, which are often roughly square rather than wide) both need to stay big
// and legible. Only images that are both modestly sized AND not markedly wide are safe to treat
// as small decorative icons — aspect ratio alone isn't enough; a big square flowchart is not an icon.
function isLargeDiagram(dims){
  if(!dims || !dims.h) return true; // unknown dimensions — the safer default is not to shrink it
  const aspect = dims.w / dims.h;
  const area = dims.w * dims.h;
  return aspect >= 2.2 || area >= 400000;
}

// Small S/M/L(/Full) button group so a teacher can correct a sizing guess by hand, right in the
// generated lesson, without needing to regenerate anything.
function renderSizeCtrl(sizes, active){
  return '<div class="img-size-ctrl">' + sizes.map(s =>
    '<button type="button" data-size="' + s + '" class="' + (s === active ? 'active' : '') +
    '" onclick="setImgSize(this,\'' + s + '\')">' + (s === 'full' ? 'Full' : s.toUpperCase()) + '</button>'
  ).join('') + '</div>';
}

function renderDiagramBlock(uri, large){
  const initial = large ? 'full' : 's';
  return '<div class="diagram-block" data-size="' + initial + '">' +
    renderSizeCtrl(['s', 'm', 'l', 'full'], initial) +
    '<img src="' + uri + '" alt="">' +
  '</div>';
}

function renderInlineFigure(uri){
  return '<figure class="inline-fig" data-size="s">' +
    renderSizeCtrl(['s', 'm', 'l'], 's') +
    '<img src="' + uri + '" alt="">' +
  '</figure>';
}

// Replaces an inline [IMAGE:id] marker (an image that was wrapped in running paragraph text
// in the source docx, e.g. a reading-passage illustration) with a small figure floated beside
// the text, matching how Word's "square" text wrapping actually looked in the original document.
// Large or detail-dense images would become illegible shrunk to that size, so those break out
// of the paragraph into a full-width block instead, even though the source happened to mark
// them as sitting inside a paragraph's flow.
function resolveInlineImages(html){
  if(!html) return html;
  return html.replace(/\[IMAGE:(gg-img-\d+)\]/g, function(match, id){
    const uri = imageStore[id];
    if(!uri) return '';
    if(isLargeDiagram(imageDims[id])){
      return '</p>' + renderDiagramBlock(uri, true) + '<p>';
    }
    return renderInlineFigure(uri);
  });
}


function renderTheorySection(section, index){
  const blocksHtml = (section.blocks || []).map(renderBlock).join('\n');
  const openAttr = index === 0 ? ' open' : '';
  return '<details class="topic"' + openAttr + '>' +
    '<summary>' + (index + 1) + ' \u00b7 ' + esc(section.title) + '</summary>' +
    '<div class="topic-body">' + blocksHtml + '</div>' +
  '</details>';
}

/* ============================================================
   EXERCISE RENDERERS — tabs + panels (prefixed per-skill for
   unique ids when a lesson has more than one skill)
   ============================================================ */
function renderExerciseTabs(sets, prefix){
  return sets.map((s, i) => {
    const id = prefix + 'ex' + (i + 1);
    const active = i === 0 ? ' active' : '';
    return '<button class="passage-tab' + active + '" data-target="' + id + '" onclick="switchPassage(\'' + id + '\')">' +
      '<span data-i18n="exercise_word">Exercise</span> ' + (i + 1) + '</button>';
  }).join('\n');
}

function renderExerciseCard(item, index){
  const num = index + 1;
  let inner = '<div class="ex-label"><span class="ex-num">' + num + '.</span>';
  if(item.tag) inner += ' <span class="ex-tag">' + esc(item.tag) + '</span>';
  inner += '</div>';

  // A writing/description exercise that references a diagram needs the student to actually
  // see it — always render it at full legible size here, never shrunk as a decorative icon.
  if(item.image_id && imageStore[item.image_id]){
    inner += renderDiagramBlock(imageStore[item.image_id], true);
  }

  let placeholder, modelHtml;
  if(item.prompt){
    inner += '<p class="ex-prompt">' + esc(item.prompt) + '</p>';
    placeholder = 'Complete the sentence\u2026';
    const trimmedPrompt = esc(item.prompt).replace(/[\u2026\s]+$/, '');
    modelHtml = '<b>Model:</b> ' + trimmedPrompt + ' ' + esc(item.model_answer || '');
  } else {
    placeholder = 'Write your answer here\u2026';
    modelHtml = esc(item.model_answer || '');
  }
  inner += '<textarea class="ex-input" placeholder="' + placeholder + '"></textarea>';
  inner += '<div class="ex-controls">' +
    '<button class="ex-btn" onclick="toggleModel(this)" data-i18n="show_model">Show model answer</button>' +
  '</div>';
  inner += '<div class="ex-model">' + modelHtml + '</div>';
  return '<div class="ex-card"><div class="ex-content">' + inner + '</div></div>';
}

function renderExercisePanel(set, index, prefix){
  const id = prefix + 'ex' + (index + 1);
  const activeCls = index === 0 ? ' active' : '';
  let out = '<div class="passage' + activeCls + '" id="' + id + '">';
  out += '<div class="passage-title">' + esc(set.title) + '</div>';
  out += '<div class="passage-sub">' + esc(set.instructions || '') + '</div>';
  if(set.example_tag || set.example_text){
    out += '<div class="model-ref"><span class="tag"><span data-i18n="example_word">EXAMPLE</span>' +
      (set.example_tag ? ' \u2014 ' + esc(set.example_tag) : '') + '</span><p>' +
      (set.example_html || esc(set.example_text || '')) + '</p></div>';
  }
  (set.items || []).forEach((item, i) => { out += renderExerciseCard(item, i); });
  out += '</div>';
  return out;
}

/* ============================================================
   SKILL RENDERERS — one tab, one learn block, one practice block
   per skill; only the active skill's blocks are visible at once
   ============================================================ */
function renderSkillTabs(skills){
  return skills.map((sk, i) => {
    const num = ROMAN[i] || (i + 1);
    const active = i === 0 ? ' active' : '';
    return '<button class="skill-tab' + active + '" type="button" data-skill="skill' + i + '" onclick="switchSkill(\'skill' + i + '\')">' +
      '<span class="num">' + num + '</span><span>' + esc(sk.skill_label || 'Skill ' + (i + 1)) + '</span></button>';
  }).join('\n');
}

function renderSkillLearnBlock(sk, index){
  const activeCls = index === 0 ? ' active' : '';
  if(sk.practice_kind){
    return '<div class="skill-block' + activeCls + '" data-skill="skill' + index + '" data-has-learn="true">' +
      renderPracticeLearn(sk) +
    '</div>';
  }
  const introHeading = sk.intro_heading || sk.skill_label || 'Lesson';
  const introParagraph = sk.intro_paragraph ? '<p>' + sk.intro_paragraph + '</p>' : '';
  const keyTermsHtml = (sk.key_terms && sk.key_terms.length)
    ? renderBlock({ type: 'clause_box', items: sk.key_terms })
    : '';
  const theoryHtml = (sk.theory_sections || []).map(renderTheorySection).join('\n\n');
  // A lesson-shape skill that ends up with no real theory content (either because
  // the teacher picked "Exercise Only" mode, or the source genuinely had nothing to
  // teach) gets data-has-learn="false" so the generated lesson's own JS can hide its
  // empty Learn pane and show just the exercises — see applySkillLayoutMode() in
  // the template’s client script.
  const hasLearn = !!(introParagraph || keyTermsHtml || theoryHtml.trim());
  return '<div class="skill-block' + activeCls + '" data-skill="skill' + index + '" data-has-learn="' + (hasLearn ? 'true' : 'false') + '">' +
    '<div class="section-label" data-i18n="learn_label">LEARN</div>' +
    '<h2 class="h">' + esc(introHeading) + '</h2>' +
    introParagraph +
    keyTermsHtml +
    theoryHtml +
  '</div>';
}

function renderSkillPracticeBlock(sk, index){
  const prefix = 's' + index;
  const activeCls = index === 0 ? ' active' : '';
  if(sk.practice_kind){
    return '<div class="skill-block' + activeCls + '" data-skill="skill' + index + '">' +
      renderPracticePractice(sk, prefix) +
    '</div>';
  }
  const tabsHtml = renderExerciseTabs(sk.exercise_sets || [], prefix);
  const panelsHtml = (sk.exercise_sets || []).map((set, i) => renderExercisePanel(set, i, prefix)).join('\n\n');
  return '<div class="skill-block' + activeCls + '" data-skill="skill' + index + '">' +
    '<div class="passage-nav">' + tabsHtml + '</div>' +
    panelsHtml +
  '</div>';
}

/* ============================================================
   PRACTICE-TEST RENDERERS — faithful passage/prompt/cue-card
   display (learn side) and real, checkable question types
   (practice side). No theory framing, no invented content.
   ============================================================ */
function renderPracticeLearn(sk){
  if(sk.practice_kind === 'reading'){
    const paras = (sk.passage_paragraphs || []).map(p => '<p>' + resolveInlineImages(esc(p)) + '</p>').join('\n');
    return '<div class="section-label">READING PASSAGE</div>' +
      '<h2 class="h">' + esc(sk.passage_title || 'Reading Passage') + '</h2>' +
      paras;
  }
  if(sk.practice_kind === 'writing'){
    return '<div class="section-label">WRITING TASK</div>' +
      '<h2 class="h">' + esc(sk.task_label || 'Writing Task') + '</h2>' +
      resolveInlineImages(sk.task_html || '');
  }
  if(sk.practice_kind === 'speaking'){
    let out = '<div class="section-label">SPEAKING</div><h2 class="h">' + esc(sk.skill_label || 'Speaking') + '</h2>';
    (sk.parts || []).forEach(part => {
      out += '<div class="speaking-part-label">' + esc(part.part_label || '') + '</div>';
      if(part.prompt_html){
        out += '<div class="cue-card">' + part.prompt_html + '</div>';
      }
      if(part.questions && part.questions.length){
        out += '<ol>' + part.questions.map(q => '<li>' + esc(q) + '</li>').join('') + '</ol>';
      }
    });
    return out;
  }
  return '';
}

function renderPracticePractice(sk, prefix){
  if(sk.practice_kind === 'reading') return renderReadingQuestions(sk, prefix);
  if(sk.practice_kind === 'writing') return renderWritingPractice(sk, prefix);
  if(sk.practice_kind === 'speaking') return renderSpeakingPractice(sk, prefix);
  return '';
}

function renderReadingQuestions(sk, prefix){
  let out = '<div id="' + prefix + 'ex1" class="passage active">';
  (sk.question_groups || []).forEach((group, gi) => {
    const groupId = prefix + '-qg' + gi;
    out += '<div class="q-group" id="' + groupId + '">';
    out += '<div class="q-group-head">' + esc(group.range_label || '') + '</div>';
    out += '<p class="q-instructions">' + esc(group.instructions || '') + '</p>';

    if(group.type === 'tfng'){
      (group.questions || []).forEach(q => {
        out += '<div class="ex-card q-item"><div class="ex-content">' +
          '<p class="ex-prompt"><span class="q-num">' + q.number + '.</span> ' + esc(q.text) + '</p>' +
          '<select class="ex-input" data-answer="' + esc(q.answer) + '">' +
            '<option value="">\u2014</option>' +
            '<option value="TRUE">TRUE</option>' +
            '<option value="FALSE">FALSE</option>' +
            '<option value="NOT GIVEN">NOT GIVEN</option>' +
          '</select>' +
        '</div></div>';
      });
    } else if(group.type === 'mcq'){
      (group.questions || []).forEach(q => {
        const letters = ['A','B','C','D','E','F'];
        const correctLetter = letters[q.answer_index] || 'A';
        let opts = '<option value="">\u2014</option>';
        (q.options || []).forEach((opt, oi) => {
          opts += '<option value="' + letters[oi] + '">' + letters[oi] + '. ' + esc(opt) + '</option>';
        });
        out += '<div class="ex-card q-item"><div class="ex-content">' +
          '<p class="ex-prompt"><span class="q-num">' + q.number + '.</span> ' + esc(q.text) + '</p>' +
          '<select class="ex-input" data-answer="' + correctLetter + '">' + opts + '</select>' +
        '</div></div>';
      });
    } else if(group.type === 'gap_fill'){
      let html = esc(group.summary_html || '');
      (group.questions || []).forEach(q => {
        const input = '<input type="text" class="ex-input gap-input" data-qnum="' + q.number + '" data-answer="' + esc(q.answer) + '">';
        html = html.split('{{' + q.number + '}}').join(input);
      });
      out += '<div class="ex-card"><div class="ex-content"><p class="gap-summary">' + html + '</p></div></div>';
    } else if(group.type === 'short_answer'){
      (group.questions || []).forEach(q => {
        out += '<div class="ex-card q-item"><div class="ex-content">' +
          '<p class="ex-prompt"><span class="q-num">' + q.number + '.</span> ' + esc(q.text) + '</p>' +
          '<input type="text" class="ex-input" data-answer="' + esc(q.answer) + '" placeholder="Your answer\u2026">' +
        '</div></div>';
      });
    }

    out += '<div class="practice-controls"><button type="button" class="btn btn-primary" onclick="checkQuestionGroup(this)">Check answers</button></div>';
    out += '</div>'; // .q-group
  });
  out += '</div>'; // .passage
  return out;
}

function renderWritingPractice(sk, prefix){
  const minWords = sk.min_words || 250;
  return '<div id="' + prefix + 'ex1" class="passage active">' +
    '<div class="ex-card"><div class="ex-content">' +
      '<textarea class="ex-input writing-textarea" placeholder="Write your response here\u2026" oninput="updateWordCount(this)"></textarea>' +
      '<div class="word-count" data-min="' + minWords + '">0 words (min ' + minWords + ')</div>' +
    '</div></div>' +
  '</div>';
}

function renderSpeakingPractice(sk, prefix){
  let out = '<div id="' + prefix + 'ex1" class="passage active">';
  (sk.parts || []).forEach((part, pi) => {
    out += '<div class="ex-card"><div class="ex-content">' +
      '<div class="ex-label"><span class="ex-tag">' + esc(part.part_label || ('Part ' + (pi + 1))) + '</span></div>' +
      '<textarea class="ex-input" placeholder="Jot your prep notes / practice answer here\u2026"></textarea>' +
    '</div></div>';
  });
  out += '</div>';
  return out;
}

/* ============================================================
   ASSEMBLE FINAL LESSON HTML (v2): Reading -> Vocabulary -> Exercises
   ============================================================ */
function assembleLesson(data){
  const skills = data.skills || [];
  const readings = skills.filter(s => s.practice_kind === 'reading');
  const lessons = skills.filter(s => !s.practice_kind);
  const others = skills.filter(s => s.practice_kind && s.practice_kind !== 'reading');
  const words = [];
  lessons.forEach(s => (s.theory_sections || []).forEach(t => (t.blocks || []).forEach(b => {
    if(b.type === 'table' && /^word$/i.test((b.headers || [])[0] || '')) (b.rows || []).forEach(r =>
      words.push(String(r[0]).replace(/<[^>]+>/g,'').replace(/\s*\(.*?\)\s*/g,'').trim()));
  })));
  let n = 0;
  const attr = s => esc(s).replace(/"/g,'&quot;');
  const data_q = (answer, show, why) => ' data-q data-answer="' + attr(answer) + '" data-show="' + attr(show) + '" data-why="' + attr(why || '') + '"';
  function group(g){
    const qs = g.questions || [], first = n + 1;
    let body = '';
    if(g.type === 'gap_fill'){
      body = esc(g.summary_html || '');
      qs.forEach(q => { const k = ++n;
        body = body.split('(' + q.number + ') {{' + q.number + '}}').join('{{' + q.number + '}}')
          .split('{{' + q.number + '}}').join('<b>(' + k + ')</b> <input type="text" class="gap-input" autocomplete="off"' + data_q(q.answer, String(q.answer).split('|')[0], q.explanation) + '>');
      });
      body = '<div class="ex-card"><p class="gap-summary">' + body + '</p></div>';
    } else qs.forEach(q => { const k = ++n;
      body += '<div class="ex-card"><p><b>' + k + '.</b> ' + esc(q.text) + '</p>';
      if(g.type === 'mcq' || g.type === 'tfng'){
        const tf = g.type === 'tfng';
        const opts = tf ? ['TRUE','FALSE','NOT GIVEN'] : (q.options || []);
        const val = i => tf ? opts[i] : 'ABCDEF'[i];
        const right = tf ? q.answer : 'ABCDEF'[q.answer_index || 0];
        const show = tf ? q.answer : right + '. ' + opts[q.answer_index || 0];
        body += '<div' + data_q(right, show, q.explanation) + '>' + opts.map((o, i) =>
          '<label class="opt"><input type="radio" name="q' + k + '" value="' + val(i) + '"> ' + (tf ? '' : '<b>' + val(i) + '.</b> ') + esc(o) + '</label>').join('') + '</div>';
      } else body += '<input type="text" autocomplete="off"' + data_q(q.answer, String(q.answer).split('|')[0], q.explanation) + '>';
      body += '</div>';
    });
    const range = n > first ? 'Questions ' + first + '–' + n : 'Question ' + first;
    return '<h3>' + range + '</h3><p>' + esc(g.instructions || '') + '</p>' + body;
  }
  const passage = sk => {
    let h = renderPracticeLearn(sk);
    words.forEach(w => { if(w) h = h.replace(new RegExp('(?<![\\w>])(' + w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&') + '(?:s|es|d|ed)?)(?!\\w)','i'), '<b>$1</b>'); });
    return h;
  };
  const pane = h => '<div class="pane"><div class="inner">' + h + '</div></div>';
  const pages = [];
  readings.forEach((sk, i) => {
    const gs = (sk.question_groups || []).filter(g => g.stage !== 'exercise');
    const label = readings.length > 1 ? 'Reading ' + (i + 1) : 'Reading';
    pages.push({ label, split: gs.length > 0, html: pane(passage(sk)) + (gs.length ? pane(gs.map(group).join('')) : '') });
  });
  const parts = [];
  lessons.forEach(sk => {
    if(!(sk.theory_sections || []).length) return;
    let intro = sk.intro_paragraph ? '<p>' + sk.intro_paragraph + '</p>' : '';
    if(sk.key_terms && sk.key_terms.length) intro += renderBlock({ type:'clause_box', items: sk.key_terms });
    sk.theory_sections.forEach((t, i) => parts.push({ label: t.title || sk.skill_label || 'Lesson',
      html: (i ? '' : intro) + '<h2 class="h">' + esc(t.title) + '</h2>' + (t.blocks || []).map(renderBlock).join('') }));
  });
  parts.forEach(part => {
    let h = part.html;
    words.forEach(w => { h = h.split('<td><b>' + w + ' (').join('<td><button class="say" data-w="' + attr(w) + '">🔊</button> <b>' + w + ' ('); });
    pages.push({ label: part.label, html: pane(h) });
  });
  let ex = '';
  readings.forEach(sk => (sk.question_groups || []).filter(g => g.stage === 'exercise').forEach(g => { ex += group(g); }));
  lessons.forEach(sk => (sk.exercise_sets || []).forEach(set => {
    ex += '<h3>' + esc(set.title) + '</h3><p>' + esc(set.instructions || '') + '</p>';
    if(set.example_text) ex += '<div class="example-para">Example: ' + esc(set.example_text) + '</div>';
    ex += (set.items || []).map(renderExerciseCard).join('');
  }));
  if(ex) pages.push({ label: 'Exercises', split: readings.length === 1, html: (readings.length === 1 ? pane(passage(readings[0])) : '') + pane(ex) });
  others.forEach(sk => pages.push({ label: sk.skill_label || sk.practice_kind, split: true,
    html: pane(renderPracticeLearn(sk)) + pane(renderPracticePractice(sk, 'p' + pages.length)) }));
  const tabs = pages.map((p, i) => '<button type="button"><b>' + (i + 1) + '</b>' + esc(p.label) + '</button>').join('');
  const body = pages.map(p => '<div class="page ' + (p.split ? 'split' : 'wide') + '">' + p.html + '</div>').join('\n');
  return b64ToUtf8(TEMPLATE_B64)
    .split('__TITLE__').join(esc(data.lesson_title || 'Lesson'))
    .split('__SUB__').join(esc(data.lesson_subtitle || 'Lesson'))
    .split('__TABS__').join(tabs)
    .split('__PAGES__').join(body);
}


$(assembleLesson({"lesson_title": "Food and the Environment", "lesson_subtitle": "Th\u1ef1c ph\u1ea9m v\u00e0 M\u00f4i tr\u01b0\u1eddng", "file_slug": "food_env", "skills": [{"skill_label": "Vocabulary", "intro_paragraph": "Thirty-two topic words and twelve collocations.", "theory_sections": [{"title": "Farming and production", "blocks": [{"type": "table", "headers": ["Word", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>agriculture (n)</b>", "farming: growing food and keeping animals", "n\u00f4ng nghi\u1ec7p (tr\u1ed3ng tr\u1ecdt v\u00e0 ch\u0103n nu\u00f4i)", "<ul><li><b>Agriculture</b> provides employment for millions of rural workers.</li><li>Many countries depend on <b>agriculture</b> for jobs.</li></ul>"], ["<b>cultivation (n)</b>", "growing crops on land", "vi\u1ec7c tr\u1ed3ng tr\u1ecdt, canh t\u00e1c", "<ul><li>The <b>cultivation</b> of rice requires large amounts of water.</li><li>New machines make <b>cultivation</b> faster.</li></ul>"], ["<b>livestock (n)</b>", "animals on a farm, such as cows and pigs", "v\u1eadt nu\u00f4i trong trang tr\u1ea1i (b\u00f2, l\u1ee3n\u2026)", "<ul><li><b>Livestock</b> production requires extensive grazing land.</li><li>Farmers need clean water for their <b>livestock</b>.</li></ul>"], ["<b>yield (n)</b>", "the amount of food a farm produces", "s\u1ea3n l\u01b0\u1ee3ng thu ho\u1ea1ch, n\u0103ng su\u1ea5t", "<ul><li>Better seeds can raise the <b>yield</b> of a small farm.</li><li>Dry weather can reduce the <b>yield</b> of wheat.</li></ul>"], ["<b>fertiliser (n)</b>", "something put on soil to help plants grow", "ph\u00e2n b\u00f3n", "<ul><li>Excessive use of <b>fertiliser</b> harms rivers.</li><li>Natural <b>fertiliser</b> can improve poor soil.</li></ul>"], ["<b>irrigation (n)</b>", "bringing water to farm land", "vi\u1ec7c t\u01b0\u1edbi ti\u00eau (d\u1eabn n\u01b0\u1edbc v\u00e0o ru\u1ed9ng)", "<ul><li>Modern <b>irrigation</b> saves water in dry areas.</li><li><b>Irrigation</b> helps crops to grow in the dry season.</li></ul>"], ["<b>soil erosion (n)</b>", "wind or water carrying soil away", "x\u00f3i m\u00f2n \u0111\u1ea5t", "<ul><li>Tree roots help to prevent <b>soil erosion</b>.</li><li>Heavy rain can cause serious <b>soil erosion</b>.</li></ul>"], ["<b>deforestation (n)</b>", "cutting down large areas of forest", "n\u1ea1n ph\u00e1 r\u1eebng", "<ul><li><b>Deforestation</b> threatens many rare animals.</li><li><b>Deforestation</b> is a serious problem in tropical areas.</li></ul>"]]}, {"type": "table", "headers": ["Collocation", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>raise the yield</b>", "grow more food on the same land", "t\u0103ng n\u0103ng su\u1ea5t", "<ul><li>Good seeds help farmers <b>raise the yield</b>.</li><li>Irrigation can <b>raise the yield</b> of dry fields.</li></ul>"], ["<b>intensive cultivation</b>", "farming the same land heavily to get more food", "th\u00e2m canh", "<ul><li><b>Intensive cultivation</b> can damage the soil.</li><li>Many areas depend on <b>intensive cultivation</b>.</li></ul>"], ["<b>clear forests for livestock</b>", "cut down trees to make space for farm animals", "ph\u00e1 r\u1eebng \u0111\u1ec3 ch\u0103n nu\u00f4i", "<ul><li>Some companies <b>clear forests for livestock</b>.</li><li>Strict laws can stop companies that <b>clear forests for livestock</b>.</li></ul>"]]}]}, {"title": "Supply and consumption", "blocks": [{"type": "table", "headers": ["Word", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>supply chain (n)</b>", "all the steps from the farm to the buyer", "chu\u1ed7i cung \u1ee9ng", "<ul><li>Severe storms can interrupt the <b>supply chain</b>.</li><li>A long <b>supply chain</b> can raise food prices.</li></ul>"], ["<b>distribution (n)</b>", "taking goods to shops and buyers", "vi\u1ec7c ph\u00e2n ph\u1ed1i (\u0111\u01b0a h\u00e0ng \u0111\u1ebfn n\u01a1i b\u00e1n)", "<ul><li>Poor roads make the <b>distribution</b> of food difficult.</li><li>Good roads improve the <b>distribution</b> of fresh food.</li></ul>"], ["<b>consumption (n)</b>", "the amount of something people eat or use", "m\u1ee9c ti\u00eau th\u1ee5 (l\u01b0\u1ee3ng \u0103n, d\u00f9ng)", "<ul><li>The <b>consumption</b> of processed food is rising.</li><li>Lower <b>consumption</b> of sugar improves health.</li></ul>"], ["<b>household (n)</b>", "all the people who live in one home", "h\u1ed9 gia \u0111\u00ecnh", "<ul><li>The average <b>household</b> can reduce food waste.</li><li>Every <b>household</b> produces some waste.</li></ul>"], ["<b>retailer (n)</b>", "a shop or business that sells to people", "nh\u00e0 b\u00e1n l\u1ebb", "<ul><li>A <b>retailer</b> can sell unusual vegetables at a lower price.</li><li>Every large <b>retailer</b> can help to cut food waste.</li></ul>"], ["<b>packaging (n)</b>", "the material around a product", "bao b\u00ec \u0111\u00f3ng g\u00f3i", "<ul><li>Recyclable <b>packaging</b> is becoming more common.</li><li>Plastic <b>packaging</b> often ends up in the sea.</li></ul>"], ["<b>surplus (n)</b>", "extra; more than people need", "ph\u1ea7n d\u01b0 th\u1eeba", "<ul><li>Farmers may sell a <b>surplus</b> to local schools.</li><li>A food <b>surplus</b> can be given to people in need.</li></ul>"], ["<b>perishable (adj)</b>", "going bad quickly", "d\u1ec5 h\u01b0 h\u1ecfng, mau \u00f4i thiu", "<ul><li><b>Perishable</b> goods require cold storage.</li><li>Milk and fish are <b>perishable</b> foods.</li></ul>"]]}, {"type": "table", "headers": ["Collocation", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>perishable goods</b>", "products that go bad quickly", "h\u00e0ng d\u1ec5 h\u1ecfng", "<ul><li><b>Perishable goods</b> need to be kept cold.</li><li>Trains can carry <b>perishable goods</b> quickly.</li></ul>"], ["<b>a wide range of products</b>", "many different products", "nhi\u1ec1u lo\u1ea1i s\u1ea3n ph\u1ea9m", "<ul><li>Supermarkets sell <b>a wide range of products</b>.</li><li>Local markets also offer <b>a wide range of products</b>.</li></ul>"], ["<b>redirect unsold food</b>", "send food that was not sold to another place", "chuy\u1ec3n th\u1ef1c ph\u1ea9m b\u00e1n kh\u00f4ng h\u1ebft \u0111\u1ebfn n\u01a1i c\u1ea7n", "<ul><li>Charities <b>redirect unsold food</b> to poor families.</li><li>Some apps help shops <b>redirect unsold food</b>.</li></ul>"]]}]}, {"title": "Environmental impact", "blocks": [{"type": "table", "headers": ["Word", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>emissions (n)</b>", "gases sent into the air", "kh\u00ed th\u1ea3i", "<ul><li>Cleaner transport can lower <b>emissions</b>.</li><li>Factories must reduce harmful <b>emissions</b>.</li></ul>"], ["<b>footprint (n)</b>", "the effect of an activity on nature", "d\u1ea5u ch\u00e2n sinh th\u00e1i (m\u1ee9c t\u00e1c \u0111\u1ed9ng \u0111\u1ebfn m\u00f4i tr\u01b0\u1eddng)", "<ul><li>A plant-based meal usually has a smaller <b>footprint</b>.</li><li>Buying local food can reduce a carbon <b>footprint</b>.</li></ul>"], ["<b>biodiversity (n)</b>", "many different kinds of plants and animals", "\u0111a d\u1ea1ng sinh h\u1ecdc", "<ul><li>Wetlands support a high level of <b>biodiversity</b>.</li><li>Pollution is a threat to <b>biodiversity</b>.</li></ul>"], ["<b>habitat (n)</b>", "the natural home of an animal or plant", "m\u00f4i tr\u01b0\u1eddng s\u1ed1ng t\u1ef1 nhi\u00ean", "<ul><li>Road building can destroy a <b>habitat</b>.</li><li>Forests are the <b>habitat</b> of many birds.</li></ul>"], ["<b>contamination (n)</b>", "making water, soil or food dirty and unsafe", "s\u1ef1 nhi\u1ec5m b\u1ea9n, \u00f4 nhi\u1ec5m", "<ul><li>Chemical waste causes the <b>contamination</b> of drinking water.</li><li>Food <b>contamination</b> can make people ill.</li></ul>"], ["<b>depletion (n)</b>", "using up almost all of something", "s\u1ef1 c\u1ea1n ki\u1ec7t", "<ul><li>Overfishing leads to the <b>depletion</b> of fish stocks.</li><li>The <b>depletion</b> of forests worries scientists.</li></ul>"], ["<b>scarcity (n)</b>", "not having enough of something", "s\u1ef1 khan hi\u1ebfm", "<ul><li>Water <b>scarcity</b> affects many dry regions.</li><li>Food <b>scarcity</b> is common after a long drought.</li></ul>"], ["<b>degradation (n)</b>", "becoming worse and weaker", "s\u1ef1 suy tho\u00e1i (ng\u00e0y c\u00e0ng k\u00e9m \u0111i)", "<ul><li>Overgrazing causes land <b>degradation</b>.</li><li>Pollution speeds up the <b>degradation</b> of soil.</li></ul>"]]}, {"type": "table", "headers": ["Collocation", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>greenhouse gas emissions</b>", "gases that make the Earth warmer", "kh\u00ed th\u1ea3i nh\u00e0 k\u00ednh", "<ul><li>Cars produce <b>greenhouse gas emissions</b>.</li><li>Governments aim to cut <b>greenhouse gas emissions</b>.</li></ul>"], ["<b>land degradation</b>", "land becoming poor and less useful", "suy tho\u00e1i \u0111\u1ea5t", "<ul><li><b>Land degradation</b> reduces food production.</li><li>Planting trees can slow <b>land degradation</b>.</li></ul>"], ["<b>water scarcity</b>", "not having enough water", "khan hi\u1ebfm n\u01b0\u1edbc", "<ul><li><b>Water scarcity</b> is a problem for farmers.</li><li>Climate change can increase <b>water scarcity</b>.</li></ul>"]]}]}, {"title": "Solutions and policy", "blocks": [{"type": "table", "headers": ["Word", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>sustainable (adj)</b>", "good for now and also for the future", "b\u1ec1n v\u1eefng", "<ul><li><b>Sustainable</b> fishing protects ocean resources.</li><li>Cities need <b>sustainable</b> transport systems.</li></ul>"], ["<b>conservation (n)</b>", "protecting nature", "s\u1ef1 b\u1ea3o t\u1ed3n", "<ul><li>Water <b>conservation</b> is essential in dry seasons.</li><li>Forest <b>conservation</b> protects wild animals.</li></ul>"], ["<b>incentive (n)</b>", "a reward that makes people want to do something", "\u01b0u \u0111\u00e3i, \u0111\u1ed9ng l\u1ef1c khuy\u1ebfn kh\u00edch", "<ul><li>Tax reductions provide an <b>incentive</b> to recycle.</li><li>A lower price is an <b>incentive</b> to buy local food.</li></ul>"], ["<b>regulation (n)</b>", "an official rule", "quy \u0111\u1ecbnh", "<ul><li>Strict <b>regulation</b> limits dangerous chemicals.</li><li>A new <b>regulation</b> bans some farm chemicals.</li></ul>"], ["<b>subsidy (n)</b>", "money from the government to make something cheaper", "ti\u1ec1n tr\u1ee3 c\u1ea5p c\u1ee7a ch\u00ednh ph\u1ee7", "<ul><li>A <b>subsidy</b> can make solar pumps affordable.</li><li>The government gives a <b>subsidy</b> to rice farmers.</li></ul>"], ["<b>awareness (n)</b>", "knowing about a problem", "nh\u1eadn th\u1ee9c, s\u1ef1 hi\u1ec3u bi\u1ebft v\u1ec1 v\u1ea5n \u0111\u1ec1", "<ul><li>Campaigns raise <b>awareness</b> of food waste.</li><li>Schools can raise <b>awareness</b> of pollution.</li></ul>"], ["<b>initiative (n)</b>", "a new plan to solve a problem", "s\u00e1ng ki\u1ebfn, k\u1ebf ho\u1ea1ch m\u1edbi", "<ul><li>A school <b>initiative</b> reduces lunch waste.</li><li>A city <b>initiative</b> gives unsold food to charities.</li></ul>"], ["<b>mitigate (v)</b>", "to make a problem less serious", "l\u00e0m gi\u1ea3m nh\u1eb9", "<ul><li>Planting trees helps to <b>mitigate</b> flood damage.</li><li>Better planning can <b>mitigate</b> the effects of floods.</li></ul>"]]}, {"type": "table", "headers": ["Collocation", "Meaning", "Vietnamese", "Examples"], "rows": [["<b>adopt a method</b>", "start to use a way of doing something", "\u00e1p d\u1ee5ng m\u1ed9t ph\u01b0\u01a1ng ph\u00e1p", "<ul><li>Many farmers <b>adopt a method</b> that saves water.</li><li>Schools can <b>adopt a method</b> of sorting waste.</li></ul>"], ["<b>offer an incentive</b>", "give a reward to encourage an action", "\u0111\u01b0a ra \u01b0u \u0111\u00e3i \u0111\u1ec3 khuy\u1ebfn kh\u00edch", "<ul><li>Shops <b>offer an incentive</b> to bring reusable bags.</li><li>Governments <b>offer an incentive</b> to plant trees.</li></ul>"], ["<b>mitigate the damage</b>", "make the harm less serious", "gi\u1ea3m thi\u1ec3u thi\u1ec7t h\u1ea1i", "<ul><li>Quick action can <b>mitigate the damage</b>.</li><li>Flood walls help to <b>mitigate the damage</b>.</li></ul>"]]}]}], "exercise_sets": [{"title": "Make sentences", "instructions": "Use the words given.", "items": [{"tag": "irrigation / save / water", "prompt": null, "model_answer": "Modern irrigation systems save water.", "image_id": null}, {"tag": "deforestation / destroy / habitat", "prompt": null, "model_answer": "Deforestation destroys the habitat of many species.", "image_id": null}, {"tag": "retailers / reduce / packaging", "prompt": null, "model_answer": "Retailers can reduce unnecessary packaging.", "image_id": null}, {"tag": "households / waste / perishable food", "prompt": null, "model_answer": "Many households waste perishable food.", "image_id": null}, {"tag": "governments / offer / incentive", "prompt": null, "model_answer": "Governments often offer an incentive to sustainable farms.", "image_id": null}, {"tag": "livestock / produce / emissions", "prompt": null, "model_answer": "Livestock farming produces considerable emissions.", "image_id": null}, {"tag": "public awareness / increase", "prompt": null, "model_answer": "Public awareness of food waste is increasing.", "image_id": null}, {"tag": "conservation / protect / biodiversity", "prompt": null, "model_answer": "Conservation projects protect biodiversity.", "image_id": null}]}]}, {"skill_label": "Reading", "practice_kind": "reading", "passage_title": "Feeding People, Protecting the Planet", "passage_paragraphs": ["A. Few human activities shape the planet as profoundly as the production of food. Agriculture occupies vast areas of land and uses most of the fresh water that people withdraw from rivers and aquifers. For centuries, the main concern of farmers and governments was to raise the yield of each field so that growing populations could be fed. That goal remains important, but it is now accompanied by a second question: how can enough food be produced without damaging the natural systems on which future harvests depend?", "B. The pressure begins on the farm. Where intensive cultivation continues year after year, the ground may lose its structure, and soil erosion carries the fertile upper layer away. Fertiliser helps crops to grow, yet the amount that plants do not absorb can wash into lakes and streams, causing contamination of the water. Irrigation allows crops to flourish in dry regions, but it can also lead to the depletion of groundwater and, eventually, to water scarcity in nearby towns. Deforestation adds to the problem, since forests cleared for crops or livestock no longer store carbon or provide a habitat for wildlife.", "C. These changes affect the climate and living things alike. Food systems are responsible for roughly a third of the greenhouse gas emissions caused by human activity. Meat and dairy products generally have a larger environmental footprint than grains, beans and vegetables, partly because animals require land for grazing or for growing feed. As natural areas shrink, biodiversity declines. The resulting land degradation is often slow and difficult to notice, but it can take many decades to repair.", "D. The journey from field to table brings further costs. A modern supply chain links growers, processors, transport companies and every retailer that sells to the public. Efficient distribution makes a wide range of products available throughout the year, although perishable goods such as fruit, fish and milk must be kept cold while they travel. Packaging protects food and extends its life, but much of it is thrown away after a single use. The pattern of consumption matters as well: what people choose to eat influences what farmers decide to grow.", "E. Waste is perhaps the most striking weakness of the system. According to the Food and Agriculture Organization of the United Nations, about one third of the food produced for people is lost or wasted. In poorer countries, much of the loss occurs before food reaches the market, because storage and transport are inadequate. In wealthier ones, a large share is discarded by shops, restaurants and above all by households. A surplus that could nourish families therefore ends up in landfill, together with all the water, energy and labour used to produce it.", "F. No single measure can solve these problems, but progress is possible. Sustainable farming methods, such as rotating crops and planting trees beside fields, support the conservation of soil and water. A government can offer a subsidy or another incentive to farmers who adopt such methods, while regulation can limit the most harmful practices. Food banks and similar initiatives redirect unsold food to people who need it. Public awareness also plays a part, because careful shopping and storage reduce waste at home. Together, these actions can mitigate the damage and help the food system to serve both people and nature."], "question_groups": [{"type": "mcq", "stage": "reading", "instructions": "Choose the best heading for each paragraph.", "questions": [{"number": 1, "text": "Paragraph A", "options": ["Costs between the farm and the table", "Effects on the atmosphere and wildlife", "Food that is never eaten", "A second aim for food production"], "answer_index": 3, "explanation": "\u0110o\u1ea1n A: n\u0103ng su\u1ea5t v\u1eabn quan tr\u1ecdng, nh\u01b0ng c\u00f2n ph\u1ea3i b\u1ea3o v\u1ec7 thi\u00ean nhi\u00ean."}, {"number": 2, "text": "Paragraph B", "options": ["Damage that starts in the fields", "A second aim for food production", "A combination of possible remedies", "Costs between the farm and the table"], "answer_index": 0, "explanation": "\u0110o\u1ea1n B: t\u00e1c h\u1ea1i b\u1eaft \u0111\u1ea7u ngay t\u1eeb \u0111\u1ed3ng ru\u1ed9ng."}, {"number": 3, "text": "Paragraph C", "options": ["Effects on the atmosphere and wildlife", "A second aim for food production", "Costs between the farm and the table", "Food that is never eaten"], "answer_index": 0, "explanation": "\u0110o\u1ea1n C: kh\u00ed th\u1ea3i v\u00e0 \u0111a d\u1ea1ng sinh h\u1ecdc suy gi\u1ea3m."}, {"number": 4, "text": "Paragraph D", "options": ["A second aim for food production", "Costs between the farm and the table", "Damage that starts in the fields", "A combination of possible remedies"], "answer_index": 1, "explanation": "\u0110o\u1ea1n D: v\u1eadn chuy\u1ec3n, gi\u1eef l\u1ea1nh v\u00e0 bao b\u00ec."}, {"number": 5, "text": "Paragraph E", "options": ["Food that is never eaten", "A second aim for food production", "Costs between the farm and the table", "Damage that starts in the fields"], "answer_index": 0, "explanation": "\u0110o\u1ea1n E: th\u1ef1c ph\u1ea9m b\u1ecb th\u1ea5t tho\u00e1t v\u00e0 l\u00e3ng ph\u00ed."}, {"number": 6, "text": "Paragraph F", "options": ["A second aim for food production", "Damage that starts in the fields", "Food that is never eaten", "A combination of possible remedies"], "answer_index": 3, "explanation": "\u0110o\u1ea1n F: ph\u01b0\u01a1ng ph\u00e1p canh t\u00e1c, ch\u00ednh s\u00e1ch v\u00e0 nh\u1eadn th\u1ee9c."}]}, {"type": "tfng", "instructions": "Do the statements agree with the information in the passage? Choose TRUE, FALSE or NOT GIVEN.", "questions": [{"number": 7, "text": "Raising yields is no longer considered important.", "answer": "FALSE", "explanation": "\u0110o\u1ea1n A: \u00abThat goal remains important\u00bb \u2013 m\u1ee5c ti\u00eau \u0111\u00f3 v\u1eabn quan tr\u1ecdng."}, {"number": 8, "text": "Fertiliser that crops do not absorb can pollute water.", "answer": "TRUE", "explanation": "\u0110o\u1ea1n B: l\u01b0\u1ee3ng ph\u00e2n b\u00f3n c\u00e2y kh\u00f4ng h\u1ea5p th\u1ee5 c\u00f3 th\u1ec3 tr\u00f4i xu\u1ed1ng h\u1ed3, su\u1ed1i."}, {"number": 9, "text": "Meat generally has a larger environmental footprint than beans.", "answer": "TRUE", "explanation": "\u0110o\u1ea1n C: th\u1ecbt v\u00e0 s\u1eefa th\u01b0\u1eddng c\u00f3 d\u1ea5u ch\u00e2n m\u00f4i tr\u01b0\u1eddng l\u1edbn h\u01a1n ng\u0169 c\u1ed1c, \u0111\u1eadu, rau."}, {"number": 10, "text": "Most packaging used for food is made of plastic.", "answer": "NOT GIVEN", "explanation": "\u0110o\u1ea1n D n\u00f3i bao b\u00ec d\u00f9ng m\u1ed9t l\u1ea7n, kh\u00f4ng n\u00f3i l\u00e0m b\u1eb1ng ch\u1ea5t li\u1ec7u g\u00ec."}, {"number": 11, "text": "In poorer countries, much food is lost before it is sold.", "answer": "TRUE", "explanation": "\u0110o\u1ea1n E: ph\u1ea7n l\u1edbn th\u1ea5t tho\u00e1t x\u1ea3y ra tr\u01b0\u1edbc khi th\u1ef1c ph\u1ea9m \u0111\u1ebfn ch\u1ee3."}, {"number": 12, "text": "Regulation alone is enough to solve the problems of the food system.", "answer": "FALSE", "explanation": "\u0110o\u1ea1n F: kh\u00f4ng m\u1ed9t bi\u1ec7n ph\u00e1p \u0111\u01a1n l\u1ebb n\u00e0o gi\u1ea3i quy\u1ebft \u0111\u01b0\u1ee3c."}]}, {"type": "gap_fill", "stage": "reading", "instructions": "Complete the summary. Write ONE WORD from the passage in each gap.", "summary_html": "Farming can harm the environment in several ways. Unused fertiliser may cause the {{13}} of water, and heavy irrigation can cause the {{14}} of groundwater. Clearing forests removes the {{15}} of many animals. Waste is another concern, since about one {{16}} of food produced for people is never eaten. Possible answers include government support such as a {{17}} and greater public {{18}}.", "questions": [{"number": 13, "answer": "contamination", "explanation": "\u0110o\u1ea1n B"}, {"number": 14, "answer": "depletion", "explanation": "\u0110o\u1ea1n B"}, {"number": 15, "answer": "habitat", "explanation": "\u0110o\u1ea1n B"}, {"number": 16, "answer": "third", "explanation": "\u0110o\u1ea1n E"}, {"number": 17, "answer": "subsidy", "explanation": "\u0110o\u1ea1n F"}, {"number": 18, "answer": "awareness", "explanation": "\u0110o\u1ea1n F"}]}, {"type": "mcq", "stage": "exercise", "instructions": "Choose the correct meaning.", "questions": [{"number": 19, "text": "yield means:", "options": ["growing crops on land", "all the steps from the farm to the buyer", "many different kinds of plants and animals", "the amount of food a farm produces"], "answer_index": 3, "explanation": "yield = s\u1ea3n l\u01b0\u1ee3ng thu ho\u1ea1ch, n\u0103ng su\u1ea5t (the amount of food a farm produces)"}, {"number": 20, "text": "surplus means:", "options": ["money from the government to make something cheaper", "something put on soil to help plants grow", "taking goods to shops and buyers", "extra; more than people need"], "answer_index": 3, "explanation": "surplus = ph\u1ea7n d\u01b0 th\u1eeba (extra; more than people need)"}, {"number": 21, "text": "perishable means:", "options": ["the material around a product", "something put on soil to help plants grow", "going bad quickly", "many different kinds of plants and animals"], "answer_index": 2, "explanation": "perishable = d\u1ec5 h\u01b0 h\u1ecfng, mau \u00f4i thiu (going bad quickly)"}, {"number": 22, "text": "biodiversity means:", "options": ["the amount of food a farm produces", "the natural home of an animal or plant", "many different kinds of plants and animals", "taking goods to shops and buyers"], "answer_index": 2, "explanation": "biodiversity = \u0111a d\u1ea1ng sinh h\u1ecdc (many different kinds of plants and animals)"}, {"number": 23, "text": "scarcity means:", "options": ["the effect of an activity on nature", "not having enough of something", "an official rule", "using up almost all of something"], "answer_index": 1, "explanation": "scarcity = s\u1ef1 khan hi\u1ebfm (not having enough of something)"}, {"number": 24, "text": "incentive means:", "options": ["bringing water to farm land", "a reward that makes people want to do something", "the amount of food a farm produces", "many different kinds of plants and animals"], "answer_index": 1, "explanation": "incentive = \u01b0u \u0111\u00e3i, \u0111\u1ed9ng l\u1ef1c khuy\u1ebfn kh\u00edch (a reward that makes people want to do something)"}, {"number": 25, "text": "subsidy means:", "options": ["many different kinds of plants and animals", "money from the government to make something cheaper", "making water, soil or food dirty and unsafe", "wind or water carrying soil away"], "answer_index": 1, "explanation": "subsidy = ti\u1ec1n tr\u1ee3 c\u1ea5p c\u1ee7a ch\u00ednh ph\u1ee7 (money from the government to make something cheaper)"}, {"number": 26, "text": "mitigate means:", "options": ["to make a problem less serious", "all the people who live in one home", "the amount of food a farm produces", "the effect of an activity on nature"], "answer_index": 0, "explanation": "mitigate = l\u00e0m gi\u1ea3m nh\u1eb9 (to make a problem less serious)"}, {"number": 27, "text": "habitat means:", "options": ["becoming worse and weaker", "animals on a farm, such as cows and pigs", "the natural home of an animal or plant", "many different kinds of plants and animals"], "answer_index": 2, "explanation": "habitat = m\u00f4i tr\u01b0\u1eddng s\u1ed1ng t\u1ef1 nhi\u00ean (the natural home of an animal or plant)"}, {"number": 28, "text": "depletion means:", "options": ["growing crops on land", "the natural home of an animal or plant", "wind or water carrying soil away", "using up almost all of something"], "answer_index": 3, "explanation": "depletion = s\u1ef1 c\u1ea1n ki\u1ec7t (using up almost all of something)"}, {"number": 29, "text": "distribution means:", "options": ["gases sent into the air", "not having enough of something", "taking goods to shops and buyers", "many different kinds of plants and animals"], "answer_index": 2, "explanation": "distribution = vi\u1ec7c ph\u00e2n ph\u1ed1i (\u0111\u01b0a h\u00e0ng \u0111\u1ebfn n\u01a1i b\u00e1n) (taking goods to shops and buyers)"}, {"number": 30, "text": "conservation means:", "options": ["the material around a product", "good for now and also for the future", "the amount of something people eat or use", "protecting nature"], "answer_index": 3, "explanation": "conservation = s\u1ef1 b\u1ea3o t\u1ed3n (protecting nature)"}]}, {"type": "mcq", "stage": "exercise", "instructions": "Choose the best word.", "questions": [{"number": 31, "text": "Farmers use ______ to bring water to dry fields.", "options": ["regulation", "packaging", "irrigation", "consumption"], "answer_index": 2, "explanation": "irrigation = vi\u1ec7c t\u01b0\u1edbi ti\u00eau (d\u1eabn n\u01b0\u1edbc v\u00e0o ru\u1ed9ng) (bringing water to farm land)"}, {"number": 32, "text": "Heavy rain on bare slopes often causes ______.", "options": ["soil erosion", "conservation", "distribution", "surplus"], "answer_index": 0, "explanation": "soil erosion = x\u00f3i m\u00f2n \u0111\u1ea5t (wind or water carrying soil away)"}, {"number": 33, "text": "Cattle, sheep and goats are types of ______.", "options": ["livestock", "fertiliser", "habitat", "household"], "answer_index": 0, "explanation": "livestock = v\u1eadt nu\u00f4i trong trang tr\u1ea1i (b\u00f2, l\u1ee3n\u2026) (animals on a farm, such as cows and pigs)"}, {"number": 34, "text": "A government may introduce a ______ to ban harmful chemicals.", "options": ["footprint", "yield", "surplus", "regulation"], "answer_index": 3, "explanation": "regulation = quy \u0111\u1ecbnh (an official rule)"}, {"number": 35, "text": "Milk and fish are ______ and must be stored carefully.", "options": ["sustainable", "perishable", "durable", "global"], "answer_index": 1, "explanation": "perishable = d\u1ec5 h\u01b0 h\u1ecfng, mau \u00f4i thiu (going bad quickly)"}, {"number": 36, "text": "Reducing meat ______ can lower emissions.", "options": ["contamination", "cultivation", "consumption", "awareness"], "answer_index": 2, "explanation": "consumption = m\u1ee9c ti\u00eau th\u1ee5 (l\u01b0\u1ee3ng \u0103n, d\u00f9ng) (the amount of something people eat or use)"}, {"number": 37, "text": "Many cities have launched an ______ to reduce food waste.", "options": ["erosion", "initiative", "emission", "irrigation"], "answer_index": 1, "explanation": "initiative = s\u00e1ng ki\u1ebfn, k\u1ebf ho\u1ea1ch m\u1edbi (a new plan to solve a problem)"}, {"number": 38, "text": "Each ______ can save money by planning meals.", "options": ["livestock", "habitat", "subsidy", "household"], "answer_index": 3, "explanation": "household = h\u1ed9 gia \u0111\u00ecnh (all the people who live in one home)"}, {"number": 39, "text": "______ destroys the homes of countless species.", "options": ["Irrigation", "Distribution", "Packaging", "Deforestation"], "answer_index": 3, "explanation": "deforestation = n\u1ea1n ph\u00e1 r\u1eebng (cutting down large areas of forest)"}, {"number": 40, "text": "Supermarkets and market stalls are both examples of a ______.", "options": ["retailer", "subsidy", "habitat", "yield"], "answer_index": 0, "explanation": "retailer = nh\u00e0 b\u00e1n l\u1ebb (a shop or business that sells to people)"}, {"number": 41, "text": "Cars, factories and farms all produce ______.", "options": ["emissions", "incentives", "households", "regulations"], "answer_index": 0, "explanation": "emissions = kh\u00ed th\u1ea3i (gases sent into the air)"}, {"number": 42, "text": "A ______ method protects resources for later generations.", "options": ["perishable", "intensive", "sustainable", "wasteful"], "answer_index": 2, "explanation": "sustainable = b\u1ec1n v\u1eefng (good for now and also for the future)"}]}, {"type": "mcq", "stage": "exercise", "instructions": "Choose the word that completes the collocation.", "questions": [{"number": 43, "text": "______ cultivation", "options": ["heavy-handed", "thick", "intensive", "deep-seated"], "answer_index": 2, "explanation": "intensive cultivation: th\u00e2m canh"}, {"number": 44, "text": "______ the yield of a field", "options": ["grow up", "lift up", "raise", "rise"], "answer_index": 2, "explanation": "raise the yield: t\u0103ng n\u0103ng su\u1ea5t"}, {"number": 45, "text": "greenhouse gas ______", "options": ["productions", "exits", "leavings", "emissions"], "answer_index": 3, "explanation": "greenhouse gas emissions: kh\u00ed th\u1ea3i nh\u00e0 k\u00ednh"}, {"number": 46, "text": "water ______", "options": ["absence", "rarity", "shortness", "scarcity"], "answer_index": 3, "explanation": "water scarcity: khan hi\u1ebfm n\u01b0\u1edbc"}, {"number": 47, "text": "a wide ______ of products", "options": ["range", "row", "rank", "chain"], "answer_index": 0, "explanation": "a wide range of: nhi\u1ec1u lo\u1ea1i"}, {"number": 48, "text": "______ a method", "options": ["adopt", "adapt to", "accept in", "attach"], "answer_index": 0, "explanation": "adopt a method: \u00e1p d\u1ee5ng ph\u01b0\u01a1ng ph\u00e1p"}, {"number": 49, "text": "______ an incentive", "options": ["do", "tell", "offer", "say"], "answer_index": 2, "explanation": "offer an incentive: \u0111\u01b0a ra khuy\u1ebfn kh\u00edch"}, {"number": 50, "text": "______ the damage", "options": ["decline", "descend", "decrease in", "mitigate"], "answer_index": 3, "explanation": "mitigate the damage: gi\u1ea3m thi\u1ec3u thi\u1ec7t h\u1ea1i"}, {"number": 51, "text": "supply ______", "options": ["chain", "circle", "string", "rope"], "answer_index": 0, "explanation": "supply chain: chu\u1ed7i cung \u1ee9ng"}, {"number": 52, "text": "public ______", "options": ["awareness", "knowing", "noticing", "attention of"], "answer_index": 0, "explanation": "public awareness: nh\u1eadn th\u1ee9c c\u1ed9ng \u0111\u1ed3ng"}]}, {"type": "mcq", "stage": "exercise", "instructions": "Choose the correct word form.", "questions": [{"number": 53, "text": "The region has a long history of ______.", "options": ["agricultural", "agriculturally", "agriculture", "agriculturalist"], "answer_index": 2, "explanation": "c\u1ea7n danh t\u1eeb sau \"of\""}, {"number": 54, "text": "______ policies help to protect rural areas.", "options": ["Agriculture", "Agriculturally", "Agriculturalists", "Agricultural"], "answer_index": 3, "explanation": "c\u1ea7n t\u00ednh t\u1eeb \u0111\u1ee9ng tr\u01b0\u1edbc danh t\u1eeb \"policies\""}, {"number": 55, "text": "Farms should be managed ______.", "options": ["sustainable", "sustainability", "sustainably", "sustain"], "answer_index": 2, "explanation": "c\u1ea7n tr\u1ea1ng t\u1eeb b\u1ed5 ngh\u0129a cho \u0111\u1ed9ng t\u1eeb"}, {"number": 56, "text": "The ______ of wild areas requires public support.", "options": ["conserve", "conservative", "conservatively", "conservation"], "answer_index": 3, "explanation": "c\u1ea7n danh t\u1eeb sau \"The\""}, {"number": 57, "text": "Factories must not ______ rivers.", "options": ["contamination", "contaminated", "contaminate", "contaminating"], "answer_index": 2, "explanation": "sau \"must not\" d\u00f9ng \u0111\u1ed9ng t\u1eeb nguy\u00ean m\u1eabu"}, {"number": 58, "text": "Households ______ large amounts of energy.", "options": ["consume", "consumption", "consumer", "consumable"], "answer_index": 0, "explanation": "c\u00e2u c\u1ea7n m\u1ed9t \u0111\u1ed9ng t\u1eeb"}, {"number": 59, "text": "Water is becoming ______ in many areas.", "options": ["scarcity", "scarcely", "scarceness", "scarce"], "answer_index": 3, "explanation": "c\u1ea7n t\u00ednh t\u1eeb sau \"becoming\""}, {"number": 60, "text": "New rules ______ the use of chemicals.", "options": ["regulation", "regulatory", "regulate", "regulator"], "answer_index": 2, "explanation": "c\u00e2u c\u1ea7n m\u1ed9t \u0111\u1ed9ng t\u1eeb"}, {"number": 61, "text": "Goods are ______ to shops by road.", "options": ["distribution", "distributed", "distributive", "distributor"], "answer_index": 1, "explanation": "c\u00e2u b\u1ecb \u0111\u1ed9ng c\u1ea7n qu\u00e1 kh\u1ee9 ph\u00e2n t\u1eeb"}, {"number": 62, "text": "Fertile land is highly ______.", "options": ["productive", "produce", "production", "productivity"], "answer_index": 0, "explanation": "c\u1ea7n t\u00ednh t\u1eeb sau \"highly\""}]}, {"type": "gap_fill", "stage": "exercise", "instructions": "Complete the passage. Use each word once: sustainable, emissions, packaging, deforestation, surplus, yield, livestock, footprint, initiative, fertiliser.", "summary_html": "A {{63}} food system must meet present needs without harming the future. Farmers can protect their {{64}} by caring for the soil and applying only as much {{65}} as crops require. Keeping fewer {{66}} on damaged land gives vegetation time to recover, while an end to {{67}} preserves forests. Transport firms can cut {{68}}, and shops can use less {{69}}. Where there is a {{70}} of fresh food, a local {{71}} can pass it to people in need. Each of these steps reduces the environmental {{72}} of a meal.", "questions": [{"number": 63, "answer": "sustainable", "explanation": "good for now and also for the future: b\u1ec1n v\u1eefng"}, {"number": 64, "answer": "yield", "explanation": "the amount of food a farm produces: s\u1ea3n l\u01b0\u1ee3ng thu ho\u1ea1ch, n\u0103ng su\u1ea5t"}, {"number": 65, "answer": "fertiliser", "explanation": "something put on soil to help plants grow: ph\u00e2n b\u00f3n"}, {"number": 66, "answer": "livestock", "explanation": "animals on a farm, such as cows and pigs: v\u1eadt nu\u00f4i trong trang tr\u1ea1i (b\u00f2, l\u1ee3n\u2026)"}, {"number": 67, "answer": "deforestation", "explanation": "cutting down large areas of forest: n\u1ea1n ph\u00e1 r\u1eebng"}, {"number": 68, "answer": "emissions", "explanation": "gases sent into the air: kh\u00ed th\u1ea3i"}, {"number": 69, "answer": "packaging", "explanation": "the material around a product: bao b\u00ec \u0111\u00f3ng g\u00f3i"}, {"number": 70, "answer": "surplus", "explanation": "extra; more than people need: ph\u1ea7n d\u01b0 th\u1eeba"}, {"number": 71, "answer": "initiative", "explanation": "a new plan to solve a problem: s\u00e1ng ki\u1ebfn, k\u1ebf ho\u1ea1ch m\u1edbi"}, {"number": 72, "answer": "footprint", "explanation": "the effect of an activity on nature: d\u1ea5u ch\u00e2n sinh th\u00e1i (m\u1ee9c t\u00e1c \u0111\u1ed9ng \u0111\u1ebfn m\u00f4i tr\u01b0\u1eddng)"}]}, {"type": "mcq", "stage": "exercise", "instructions": "Choose the sentence with the same meaning.", "questions": [{"number": 73, "text": "Deforestation leads to a loss of biodiversity.", "options": ["Forests are cleared because there are few living things.", "Biodiversity causes the clearing of forests.", "Forests grow again when living things disappear.", "Fewer kinds of living things survive when forests are cleared."], "answer_index": 3, "explanation": "leads to = g\u00e2y ra"}, {"number": 74, "text": "Water is scarce in the region.", "options": ["The region does not have enough water.", "The region has a water surplus.", "The water in the region is dirty.", "The region sends water elsewhere."], "answer_index": 0, "explanation": "scarce = khan hi\u1ebfm, kh\u00f4ng \u0111\u1ee7"}, {"number": 75, "text": "A subsidy encourages farmers to save water.", "options": ["Farmers pay a fine for saving water.", "Government money gives farmers a reason to use less water.", "Farmers receive water instead of money.", "A rule forbids farmers to use water."], "answer_index": 1, "explanation": "subsidy = ti\u1ec1n tr\u1ee3 c\u1ea5p c\u1ee7a ch\u00ednh ph\u1ee7"}, {"number": 76, "text": "Much household food is discarded.", "options": ["Homes buy very little food.", "Homes store food for a long time.", "Homes throw away a large amount of food.", "Shops give homes free food."], "answer_index": 2, "explanation": "discard = v\u1ee9t b\u1ecf"}, {"number": 77, "text": "Regulation can mitigate pollution.", "options": ["Official rules always increase pollution.", "Official rules can make pollution less serious.", "Pollution can remove official rules.", "Rules can measure pollution only."], "answer_index": 1, "explanation": "mitigate = l\u00e0m gi\u1ea3m nh\u1eb9"}, {"number": 78, "text": "Perishable products require rapid distribution.", "options": ["Goods that last for years must be sold slowly.", "Goods that decay easily must be delivered quickly.", "Fresh goods do not need transport.", "Delivery makes products decay."], "answer_index": 1, "explanation": "perishable = d\u1ec5 h\u01b0 h\u1ecfng"}]}]}]})).writeToFileAtomicallyEncodingError("/Users/nhan/bin/ggweb/lessons/vocab_food_env/lesson.html",true,4,null);'ok'