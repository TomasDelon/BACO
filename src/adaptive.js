/* BACO 2.1: persisted local study sessions. Mathematical HTML is compiled
 * beforehand with MathReact; this controller never generates an answer. */
(() => {
  'use strict';
  const params = new URLSearchParams(location.search);
  const mode = ({day:'daily', diagnostic:'diagnostic', cumulative:'cumulative', practice:'practice'})[params.get('session')];
  const root = document.getElementById('baco-review');
  const home = document.getElementById('baco-pathway');
  const local = location.protocol === 'http:' && ['127.0.0.1','localhost','[::1]'].includes(location.hostname);
  const meta = window.BACO_REVIEW_META || {headers:{}};
  let token = '', state = null, busy = false, pending = null, renderedKey = '';
  let front, callout, answer, actions, ratings, hints, inputForm, note, extra;

  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  };
  const html = (node, value) => { node.innerHTML = value || ''; return node; };
  const button = (label, cls, action) => {
    const b = el('button', cls, label); b.type = 'button'; b.dataset.studyControl = 'true';
    b.addEventListener('click', action); return b;
  };
  const link = (label, href, cls) => {
    const a = el('a', cls, label); a.href = href; return a;
  };
  async function api(path, options = {}, retryToken = true) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 15000);
    try {
      const response = await fetch('/api/v1' + path, {
        cache:'no-store', credentials:'omit', ...options, signal:controller.signal,
        headers:{Accept:'application/json', ...(options.body ? {'Content-Type':'application/json','X-BACO-Token':token} : {})}
      });
      const result = await response.json();
      if (!response.ok) {
        if (result.error?.code === 'invalid_token' && options.body && retryToken) {
          token = (await api('/bootstrap', {}, false)).mutation_token;
          return api(path, options, false);
        }
        const error = new Error(result.error?.message || 'Demande impossible.');
        error.status = response.status; error.code = result.error?.code; throw error;
      }
      return result;
    } finally { clearTimeout(timer); }
  }

  // The home overview is optional and read-only. Opening it cannot create
  // attempts, change due dates or give credit for a prerequisite.
  if (home) {
    const details = el('details', 'baco-pathway');
    const summary = el('summary', '', 'Mon parcours');
    const body = el('div', 'pathway-body'); details.append(summary, body); home.append(details);
    let loaded = false;
    details.addEventListener('toggle', async () => {
      if (!details.open || loaded) return;
      if (!local) { body.textContent = 'Lancez start-baco.sh pour retrouver votre parcours.'; return; }
      body.textContent = 'Chargement du parcours…';
      try {
        const overview = await api('/study/overview');
        body.replaceChildren();
        if (!overview.available) { body.textContent = 'Le parcours est indisponible dans cette version.'; return; }
        const nav = el('nav', 'pathway-actions'); nav.setAttribute('aria-label', 'Choisir une séance');
        nav.append(link('Faire le point', 'flashcards.html?session=diagnostic'), link('Bilan cumulatif', 'flashcards.html?session=cumulative'));
        body.append(nav);
        body.append(el('p', 'pathway-help', 'Le diagnostic est facultatif. Les étapes se débloquent à partir de vos réponses.'));
        const labels = {new:'À découvrir',in_progress:'En cours',independent:'Autonome',consolidate:'À consolider'};
        const list = el('ul', 'pathway-list');
        for (const module of overview.modules || []) {
          const row = el('li', 'pathway-row');
          const name = link(module.title, 'flashcards.html?session=practice&module=' + encodeURIComponent(module.id));
          if (!module.available && module.reason) name.title = module.reason;
          row.append(name, el('span', 'pathway-status status-' + module.status, labels[module.status] || 'En cours'));
          list.append(row);
        }
        body.append(list);
        const evidence = el('details', 'pathway-evidence');
        evidence.append(el('summary', '', 'Comprendre ma progression'));
        evidence.append(el('p', '', 'Une lecture ou un indice ne compte pas comme une réussite autonome. Les preuves restent autoévaluées ; les réponses courtes vérifiables sont contrôlées. Une réussite ne valide pas automatiquement tous ses prérequis.'));
        const activity = el('div', 'pathway-activity'); evidence.append(activity); body.append(evidence);
        let analyticsLoaded = false;
        evidence.addEventListener('toggle', async () => {
          if (!evidence.open || analyticsLoaded) return;
          try {
            const a = await api('/study/analytics');
            const totals = a.counts || a.summary || a;
            if (typeof totals.practice_attempts === 'number') activity.textContent = totals.practice_attempts + ' tentatives dans le parcours.';
            analyticsLoaded = true;
          } catch (_) { /* The optional overview does not interrupt study. */ }
        });
        loaded = true;
      } catch (_) {
        body.textContent = 'Le parcours n’a pas pu être chargé. Refermez puis rouvrez cette section pour réessayer.';
      }
    });
  }
  if (!root || !mode) return;

  const panel = el('section', 'review-panel');
  const header = el('header', 'review-session-header');
  const titles = {daily:'Séance du jour',diagnostic:'Faire le point',cumulative:'Bilan cumulatif',practice:'Entraînement'};
  header.append(el('h1', 'review-session-title', titles[mode]));
  const progress = el('progress', 'review-progress'); progress.max = 1; progress.value = 0;
  progress.setAttribute('aria-label', 'Progression de la séance');
  const count = el('span', 'review-session-count', '0/0'); header.append(progress, count);
  const notice = el('div', 'review-notice'); notice.hidden = true; notice.setAttribute('role', 'alert');
  const status = el('div', 'sr-only'); status.setAttribute('role', 'status');
  const host = el('div', 'review-session-body');
  panel.append(header, notice, status, host); root.replaceChildren(panel);
  document.title = titles[mode] + ' | BACO';
  const lock = value => {
    busy = value; root.setAttribute('aria-busy', String(value));
    root.querySelectorAll('[data-study-control]').forEach(n => { n.disabled = value || !!pending || n.dataset.permanentDisabled === 'true'; });
  };
  const clearError = () => { notice.hidden = true; notice.replaceChildren(); };
  function fail(message, retry) {
    notice.hidden = false; notice.className = 'review-notice learning-error';
    notice.replaceChildren(el('span', '', message));
    if (retry) {
      const b = el('button', '', 'Réessayer'); b.type = 'button';
      b.addEventListener('click', () => { if (!busy) retry(); }); notice.append(b);
    }
  }
  async function send(op) {
    if (busy) return;
    lock(true); clearError();
    try {
      const result = await api(op.path, {method:'POST', body:JSON.stringify(op.body)});
      pending = null;
      if (op.feedback) { status.textContent = 'Signalement enregistré.'; op.success?.(); }
      else { state = result; render(); status.textContent = op.label || ''; }
    } catch (error) {
      if (error.status && error.status < 500) {
        pending = null;
        if (error.code === 'stale_item') {
          fail('Cette question a été évaluée dans un autre onglet. Actualisez-la pour continuer.', () => mutate('resync'));
        } else if (error.code === 'study_content_updated') {
          fail('Le contenu a été mis à jour. Reprenez une séance avec la nouvelle version.', start);
        } else {
          fail(error.status === 409 ? 'La séance a changé dans un autre onglet. Retrouvez son état enregistré.' : error.message, reload);
        }
      } else {
        pending = op;
        fail('Enregistrement non confirmé. Réessayez le même enregistrement.', () => send(op));
      }
    } finally { lock(false); }
  }
  function mutate(action, data = {}) {
    if (!state?.session_id || busy || pending) return;
    if (action === 'answer' && note?.value.trim()) data.note = note.value.trim();
    send({path:'/study/sessions/' + encodeURIComponent(state.session_id) + '/' + action,
      body:{expected_version:state.version, mutation_id:crypto.randomUUID(), ...data},
      label:action === 'answer' ? 'Réponse enregistrée.' : ''});
  }
  async function reload() {
    if (busy || pending) return;
    lock(true); clearError();
    try {
      token = (await api('/bootstrap')).mutation_token;
      state = await api('/study/sessions/' + encodeURIComponent(state.session_id)); render();
    } catch (error) { fail(error.message, error.code === 'study_content_updated' ? start : reload); }
    finally { lock(false); }
  }
  function renderPrompt(item) {
    host.replaceChildren();
    callout = null; note = null;
    const article = el('article', 'review-unit'); article.dataset.itemId = item.id; article.dataset.kind = item.type;
    const h = item.kind === 'recall' ? meta.headers[item.id] : null;
    article.dataset.cardStyle = h ? 'callout' : item.kind === 'understanding' ? 'understanding' : 'exercise';
    if (h) {
      callout = el('aside', h.css + ' review-front review-recall');
      callout.setAttribute('aria-label', h.label || '');
      if (h.kind) callout.dataset.calloutKind = h.kind;
      if (h.number) callout.dataset.calloutNumber = h.number;
      html(callout, h.header);
      const title = callout.querySelector('.mr-callout-heading'); title.classList.add('review-prompt-title'); title.tabIndex = -1;
      if (h.scoped) {
        const scope = el('span', 'review-recall-scope'); scope.append(document.createTextNode(' · '));
        const temp = html(el('div'), item.front_html || item.html);
        for (const child of [...temp.childNodes]) {
          if (child.nodeType === 1 && child.tagName === 'P') scope.append(...child.childNodes, document.createTextNode(' '));
          else scope.append(child);
        }
        (title.querySelector('.mr-callout-caption') || title).append(scope);
      }
      front = callout;
    } else {
      front = html(el('div', 'review-front review-prompt-title'), item.front_html || item.html); front.tabIndex = -1;
    }
    article.append(front);
    hints = el('div', 'study-hints'); article.append(hints);
    inputForm = el('form', 'study-answer-form'); inputForm.autocomplete = 'off';
    const format = item.answer_format;
    if (format?.kind === 'number') {
      const fields = el('div', 'study-number-fields');
      for (let i = 0; i < (format.count || 1); i++) {
        const input = el('input', 'study-number-input'); input.type = 'text'; input.inputMode = 'text';
        input.maxLength = 100; input.required = true; input.name = 'answer-' + i;
        input.setAttribute('aria-label', (format.count || 1) > 1 ? 'Valeur ' + (i + 1) : 'Votre réponse');
        input.placeholder = (format.count || 1) > 1 ? 'Valeur ' + (i + 1) : 'Réponse, ex. 1/3';
        input.dataset.studyControl = 'true'; fields.append(input);
      }
      inputForm.append(fields);
    } else if (format?.kind === 'choice') {
      const fieldset = el('fieldset', 'study-choice-fields'); fieldset.append(el('legend', 'sr-only', 'Votre réponse'));
      for (const option of format.options || []) {
        const label = el('label', 'study-choice');
        const input = el('input'); input.type = 'radio'; input.name = 'answer'; input.value = option.id;
        input.required = true; input.dataset.studyControl = 'true';
        label.append(input, html(el('span'), option.html)); fieldset.append(label);
      }
      inputForm.append(fieldset);
    }
    if (format) {
      const submit = button('Vérifier', 'review-grade study-check', () => {}); submit.type = 'submit';
      inputForm.append(submit);
      inputForm.addEventListener('submit', e => {
        e.preventDefault(); if (busy || pending || state.current?.revealed) return;
        let value;
        if (format.kind === 'number') {
          const values = [...inputForm.querySelectorAll('input[type=text]')].map(n => n.value.trim());
          value = values.length === 1 ? values[0] : values;
        } else value = inputForm.querySelector('input:checked')?.value;
        if (value !== undefined) mutate('check', {answer:value});
      });
      article.append(inputForm);
    }
    actions = el('div', 'review-actions'); article.append(actions);
    answer = el('div', 'review-answer'); answer.id = 'study-answer'; answer.hidden = true; article.append(answer);
    ratings = el('div', 'review-ratings'); article.append(ratings);
    extra = el('div', 'study-extra'); article.append(extra); host.append(article);
    article.querySelector('.review-prompt-title')?.focus({preventScroll:true});
  }
  function appendBack(item) {
    const back = html(el('div', 'review-back'), item.back_html);
    if (callout) {
      const content = el('div', 'mr-callout-content');
      const remarks = [];
      while (back.lastElementChild) {
        const last = back.lastElementChild;
        const formalRemark = /^\s*Remarque\s*[:.]/i.test(last.textContent) || last.dataset.calloutKind === 'remark';
        const convexRemark = item.id === 'recall:cours-d28' && /^\s*Autrement dit/.test(last.textContent) && last.textContent.includes('vide');
        if (!formalRemark && !convexRemark) break;
        if (convexRemark) last.prepend(el('strong', 'review-remark-label', 'Remarque. '));
        else if (last.querySelector('strong')) last.querySelector('strong').classList.add('review-remark-label');
        else last.classList.add('review-remark');
        remarks.unshift(last); last.remove();
      }
      content.append(back); callout.append(content); answer.append(...remarks);
    } else answer.append(back);
    answer.hidden = false;
    if (item.checked) {
      const scope = item.checked.verification_scope || item.verification_scope;
      const exact = scope === 'selected-answer-only' ? 'Choix exact.' : scope === 'final-answer-only' ? 'Valeurs exactes.' : 'Réponse exacte.';
      const outcome = item.checked.correct ? exact + (item.checked.assisted ? ' Avec aide.' : '') : 'À reprendre.';
      const result = el('p', 'study-checked ' + (item.checked.correct ? 'is-correct' : 'is-incorrect'), outcome);
      result.setAttribute('role', 'status'); answer.prepend(result);
    }
    if (item.rubric?.length) {
      const detail = el('details', 'review-extra'); detail.append(el('summary', '', 'Points à vérifier'));
      const list = el('ul'); for (const criterion of item.rubric) list.append(el('li', '', typeof criterion === 'string' ? criterion : criterion.text || criterion.description || ''));
      detail.append(list); extra.append(detail);
    }
    if (item.source_links?.length) {
      const detail = el('details', 'review-extra'); detail.append(el('summary', '', 'Sources'));
      const nav = el('nav', 'review-sources'); nav.setAttribute('aria-label', 'Sources');
      for (const source of item.source_links) nav.append(link(source.label, source.href));
      detail.append(nav); extra.append(detail);
    }
    if (item.type !== 'card' && item.kind !== 'worked') {
      const personal = el('details', 'review-extra'); personal.append(el('summary', '', 'Note facultative'));
      note = el('textarea', 'review-note-input'); note.rows = 2; note.maxLength = 2000;
      note.setAttribute('aria-label', 'Note personnelle sur cette tentative'); note.dataset.studyControl = 'true';
      personal.append(note); extra.append(personal);
    }
    const detail = el('details', 'review-extra study-feedback'); detail.append(el('summary', '', 'Signaler un problème'));
    const select = el('select'); select.setAttribute('aria-label', 'Type de problème'); select.dataset.studyControl = 'true';
    for (const [value, text] of [['unclear','Explication peu claire'],['incorrect','Erreur possible'],['layout','Affichage'],['other','Autre']]) {
      const option = el('option', '', text); option.value = value; select.append(option);
    }
    const message = el('textarea', 'review-note-input'); message.rows = 2; message.maxLength = 2000;
    message.setAttribute('aria-label', 'Précision facultative'); message.placeholder = 'Précision facultative'; message.dataset.studyControl = 'true';
    const saved = el('span', 'study-feedback-saved'); saved.setAttribute('role', 'status');
    const submit = button('Enregistrer', 'review-hint-button', () => {
      if (busy || pending) return;
      send({path:'/study/feedback', feedback:true,
        body:{item_id:item.id,kind:select.value,note:message.value.trim(),mutation_id:crypto.randomUUID()},
        success:() => { saved.textContent = 'Enregistré.'; submit.dataset.permanentDisabled = 'true'; }});
    });
    detail.append(select, message, submit, saved); extra.append(detail);
  }
  function render() {
    const item = state.current;
    const done = state.progress?.completed ?? state.index ?? 0;
    const total = state.progress?.total ?? state.total ?? 0;
    progress.max = Math.max(1, total); progress.value = done; count.textContent = done + '/' + total;
    root.dataset.sessionId = state.session_id; root.dataset.sessionMode = state.mode;
    if (!item) {
      renderedKey = ''; host.replaceChildren();
      const empty = el('div', 'review-empty');
      empty.append(el('h2', '', done ? 'Séance terminée' : mode === 'cumulative' ? 'Votre bilan viendra après les premières séances' : 'Tout est à jour'));
      empty.append(link('Retour à l’accueil', 'index.html', 'review-back-home')); host.append(empty);
      document.documentElement.dataset.learningReady = 'true'; return;
    }
    const key = state.session_id + '/' + state.index + '/' + item.id + '/' + item.content_revision + '/' + (item.checked?.assisted ? 'assisted' : 'independent');
    if (key !== renderedKey) { renderedKey = key; renderPrompt(item); }
    hints.replaceChildren();
    for (const content of item.hint_html || []) hints.append(html(el('div', 'review-hint'), content));
    hints.hidden = !(item.hint_html || []).length;
    actions.replaceChildren();
    inputForm.hidden = !!item.revealed || !item.answer_format;
    if (!item.revealed) {
      if (item.hint_available) actions.append(button(item.hint_count ? 'Indice suivant' : 'Indice', 'review-hint-button', () => mutate('hint')));
      const reveal = button(item.kind === 'worked' ? 'Voir l’exemple' : 'Afficher la réponse', 'review-reveal', () => mutate('reveal'));
      reveal.setAttribute('aria-expanded', 'false'); reveal.setAttribute('aria-controls', 'study-answer'); actions.append(reveal);
    } else if (!answer.dataset.rendered) {
      appendBack(item); answer.dataset.rendered = 'true';
    }
    ratings.replaceChildren();
    if (item.revealed) {
      if (item.kind === 'worked') ratings.append(button('Continuer', 'review-grade', () => mutate('answer', {rating:'viewed'})));
      else if (item.checked && !item.checked.correct) ratings.append(button('Continuer', 'review-grade', () => mutate('answer', {rating:'red'})));
      else {
        const options = item.type === 'card'
          ? [[1,'À revoir'],[2,'Difficile'],[3,'Bien'],[4,'Facile']]
          : [['red','À revoir'],['orange','Avec aide'],['green','Réussi']];
        for (const [rating, label] of options) ratings.append(button(label, 'review-grade grade-' + rating, () => mutate('answer', {rating})));
      }
    }
    document.documentElement.dataset.learningReady = 'true';
  }
  async function start() {
    if (busy || pending) return;
    if (!local) { host.textContent = 'Lancez start-baco.sh pour commencer votre séance locale.'; document.documentElement.dataset.learningReady = 'true'; return; }
    lock(true); clearError();
    try {
      token = (await api('/bootstrap')).mutation_token;
    } catch (error) { fail('Impossible de charger la séance. ' + error.message, start); lock(false); return; }
    lock(false);
    const body = {mode,mutation_id:crypto.randomUUID()};
    if (mode === 'practice') body.module_id = params.get('module') || '';
    send({path:'/study/sessions',body});
  }
  window.addEventListener('keydown', event => {
    if (event.ctrlKey || event.altKey || event.metaKey || event.repeat || event.target.isContentEditable ||
        /^(INPUT|TEXTAREA|SELECT|BUTTON|A|SUMMARY)$/.test(event.target.tagName) || busy || pending || !state?.current) return;
    if (event.code === 'Space' && !state.current.revealed) { event.preventDefault(); mutate('reveal'); }
    const n = Number(event.key), choices = [...ratings.querySelectorAll('button')];
    if (state.current.revealed && n >= 1 && n <= choices.length) { event.preventDefault(); choices[n - 1].click(); }
  });
  start();
})();
