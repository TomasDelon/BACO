/* Compact, local-only review interface. Reuses the compiled MathReact HTML and
 * the V2 API, rather than creating a second scheduling or persistence engine. */
(() => {
  'use strict';
  const root = document.getElementById('baco-review');
  if (!root) return;
  if (['day','diagnostic','cumulative','practice'].includes(new URLSearchParams(location.search).get('session'))) return;
  const mixed = new URLSearchParams(location.search).get('session') === 'day';
  const kind = root.dataset.kind;
  const meta = window.BACO_REVIEW_META || {headers:{}, hints:{}};
  const local = location.protocol === 'http:' && ['127.0.0.1','localhost','[::1]'].includes(location.hostname);
  let token='', busy=false, pending=null, item=null, opened=false, assisted=false;
  let mode='due', category='all', td='', seen=new Set(), lastKind='', target=[], total=0;
  let explicit = mixed ? null : new URLSearchParams(location.search).get('item');
  let note=null, front=null, callout=null, answer=null, toggle=null, grades=null, hintBox=null;
  const make=(tag, cls, text)=>{
    const el=document.createElement(tag);
    if(cls) el.className=cls;
    if(text!==undefined) el.textContent=text;
    return el;
  };
  const btn=(cls,label,action)=>{
    const b=make('button',cls,label);b.type='button';b.dataset.lock='1';
    b.addEventListener('click',action);return b;
  };
  const lock=value=>{
    busy=value;root.setAttribute('aria-busy',String(value));
    root.querySelectorAll('[data-lock]').forEach(e=>e.disabled=value||!!pending);
  };
  async function api(path, options={}, refresh=true){
    const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),15000);
    try{
      const response=await fetch('/api/v1'+path,{
        cache:'no-store', credentials:'omit', ...options,
        headers:{Accept:'application/json',...(options.body?{'Content-Type':'application/json','X-BACO-Token':token}:{}),...options.headers},
        signal:controller.signal
      });
      const result=await response.json();
      if(!response.ok){
        if(result.error?.code==='invalid_token' && options.body && refresh){
          token=(await api('/bootstrap',{},false)).mutation_token;
          return api(path,options,false);
        }
        const e=new Error(result.error?.message||'Demande impossible.');e.status=response.status;e.code=result.error?.code;throw e;
      }
      return result;
    }finally{clearTimeout(timer)}
  }
  function selectControl(label, choices, callback){
    const s=make('select','review-select');s.setAttribute('aria-label',label);s.dataset.lock='1';
    for(const [value,text] of choices){const o=make('option','',text);o.value=value;s.append(o)}
    s.addEventListener('change',()=>{if(busy||pending)return;callback(s.value);seen.clear();lastKind='';target=[];explicit=null;refresh()});
    return s;
  }
  const filters=make('div','review-filters compact-review-filters');
  if(!mixed){
    filters.append(selectControl('Type de séance',[['due','À revoir aujourd’hui'],['practice','Entraînement libre']],v=>mode=v));
    if(kind==='card') filters.append(selectControl('Catégorie',[['all','Toutes les cartes'],['recall','Connaissances'],['understanding','Compréhension']],v=>category=v));
    else filters.append(selectControl('TD',[['','Tous les TD'],...[1,2,3,4,5].map(n=>['td'+n,'TD '+n])],v=>td=v));
  }
  const panel=make('section','review-panel');
  const header=make('header','review-session-header');
  const heading=make('h1','review-session-title',mixed?'Séance du jour':kind==='card'?'Flashcards':'Révision des exercices');
  const progress=make('progress','review-progress');progress.max=1;progress.value=0;
  progress.setAttribute('aria-label','Progression de la séance');
  const count=make('span','review-session-count','0/0');
  header.append(heading,progress,count);
  const notice=make('div','review-notice');notice.setAttribute('role','alert');notice.hidden=true;
  const status=make('div','review-saved sr-only');status.setAttribute('role','status');
  const host=make('div','review-session-body');
  panel.append(header,notice,status,host);
  root.replaceChildren(...(mixed?[]:[filters]),panel);
  document.documentElement.dataset.learningReady='true';
  if(mixed){
    document.title='Séance du jour | BACO';
    const main=root.closest('main');if(main)main.setAttribute('aria-label','Séance du jour');
  }
  function updateProgress(){
    progress.max=Math.max(1,total);progress.value=Math.min(seen.size,total);
    count.textContent=seen.size+'/'+total;
  }
  function clearError(){notice.replaceChildren();notice.hidden=true}
  function fail(message,retry){
    notice.className='review-notice learning-error';notice.hidden=false;
    notice.replaceChildren(make('span','',message));
    if(retry){
      const b=make('button','','Réessayer');b.type='button';
      b.addEventListener('click',()=>{if(!busy)retry()});notice.append(b);
    }
  }
  function queuePath(k,cat='all',sheet=''){
    return '/queue?'+new URLSearchParams({kind:k,category:cat,td:sheet,mode:mixed?'due':mode,limit:'500'});
  }
  async function getQueue(){
    if(!mixed)return api(queuePath(kind,category,td));
    const [cards,exercises]=await Promise.all([api(queuePath('card')),api(queuePath('exercise'))]);
    const dueCards=cards.items.filter(i=>!i.is_new&&!seen.has(i.id));
    const dueExercises=exercises.items.filter(i=>!seen.has(i.id));
    const fresh=cards.items.filter(i=>i.is_new&&!seen.has(i.id));
    // Never bypass the server's daily admission quota. Interleave the two
    // due queues without disrupting their internal ordering. New cards follow.
    const items=[];
    let turn=lastKind==='card'?'exercise':'card';
    while(dueCards.length||dueExercises.length){
      if(turn==='card'&&dueCards.length || !dueExercises.length){
        items.push(dueCards.shift());turn='exercise';
      }else{items.push(dueExercises.shift());turn='card'}
    }
    items.push(...fresh);
    // Remediation may promote a directly linked card already eligible in
    // the queue. It never creates an attempt, adds unadmitted cards or
    // places a new card ahead of a due item.
    const first=items[0];
    if(first&&target.length){
      const idx=items.findIndex(i=>i.type==='card'&&target.includes(i.id)&&(!i.is_new||first.is_new));
      if(idx>=0){const [related]=items.splice(idx,1);items.unshift(related);target=target.filter(x=>x!==related.id)}
    }
    return {items,counts:{due:cards.counts.due+exercises.counts.due,new:cards.counts.new},
      next_due:cards.next_due||exercises.next_due};
  }
  function empty(){
    item=null;opened=false;host.replaceChildren();
    const e=make('div','review-empty');
    e.append(make('h2','',seen.size?'Séance terminée':'Tout est à jour'));
    if(!seen.size)e.append(make('p','',kind==='exercise'&&!mixed?'Évaluez une question dans un TD pour l’ajouter aux révisions.':'Les prochaines questions apparaîtront à leur échéance.'));
    const a=make('a','review-back-home',mixed?'Retour à l’accueil':kind==='exercise'?'Ouvrir les TD':'Revenir au cours');
    a.href=mixed?'index.html':kind==='exercise'?'td1.html':'cours.html';e.append(a);
    host.append(e);
  }
  function htmlInto(el, html){el.innerHTML=html;return el}
  function showFront(data){
    item=data;opened=false;assisted=false;note=null;callout=null;hintBox=null;
    host.replaceChildren();
    const article=make('article','review-unit');article.dataset.itemId=item.id;article.dataset.kind=item.type;
    const formal=item.type==='card'&&item.category==='recall';
    article.dataset.cardStyle=formal?'callout':item.type==='exercise'?'exercise':'understanding';
    const h=meta.headers[item.id];
    if(formal&&h){
      callout=make('aside',h.css+' review-front review-recall');
      if(h.kind)callout.dataset.calloutKind=h.kind;
      if(h.number)callout.dataset.calloutNumber=h.number;
      if(h.label)callout.setAttribute('aria-label',h.label);
      htmlInto(callout,h.header);
      front=callout;
      const title=callout.querySelector('.mr-callout-heading');
      title.classList.add('review-prompt-title');title.tabIndex=-1;
      if(h.scoped){
        const caption=title.querySelector('.mr-callout-caption')||title;
        const temp=make('div');htmlInto(temp,item.html);
        const scope=make('span','review-recall-scope');
        scope.append(document.createTextNode(' · '));
        for(const child of [...temp.childNodes]){
          if(child.nodeType===1&&child.tagName==='P'){
            scope.append(...child.childNodes,document.createTextNode(' '));
          }else scope.append(child);
        }
        caption.append(scope);
      }
      article.append(callout);
    }else{
      if(item.type==='exercise'){
        const label='TD '+String(item.td||'').replace('td','')+' · Exercice '+String(item.exercise||'').replace('exo-','')+(item.label?' '+item.label:'');
        const title=make('h2','review-prompt-title',label);title.tabIndex=-1;article.append(title);
      }
      front=htmlInto(make('div','review-front'),item.html);
      if(item.type!=='exercise'){front.classList.add('review-prompt-title');front.tabIndex=-1}
      article.append(front);
    }
    const correction=make('section','review-correction');correction.dataset.open='false';
    const actions=make('div','review-actions');
    if(item.type==='exercise'){
      hintBox=make('div','review-hints');hintBox.hidden=true;
      let level=0;
      const showHint=async()=>{
        if(busy||pending||opened||level>=3)return;
        lock(true);clearError();
        try{
          const data=await api('/study/hints/'+encodeURIComponent(item.id)+'?level='+(level+1));
          hintBox.append(htmlInto(make('div','review-hint'),data.html));
          assisted=true;level++;hintBox.hidden=false;
          hint.setAttribute('aria-expanded','true');
          hint.textContent='Indice suivant';
          hint.hidden=level>=3;
        }catch(e){fail('L’indice n’a pas pu être chargé.',showHint)}
        finally{lock(false)}
      };
      const hint=btn('review-hint-button','Indice',showHint);
      hint.setAttribute('aria-expanded','false');
      correction.append(hintBox);actions.append(hint);
    }
    toggle=btn('td-toggle review-reveal','Afficher la réponse',reveal);
    toggle.setAttribute('aria-expanded','false');toggle.setAttribute('aria-controls','review-answer');
    actions.append(toggle);correction.append(actions);
    answer=make('div','review-answer');answer.id='review-answer';answer.hidden=true;
    correction.append(answer);article.append(correction);
    grades=make('div','review-evaluation');article.append(grades);
    host.append(article);
    const prompt=article.querySelector('.review-prompt-title');
    prompt?.focus({preventScroll:true});
  }
  async function loadNext(){
    const queue=await getQueue();
    const available=queue.items.filter(i=>!seen.has(i.id));
    const next=explicit||available[0]?.id;
    total=seen.size+available.length+(explicit&&!available.some(i=>i.id===explicit)?1:0);
    updateProgress();
    if(!next){empty();return}
    const data=await api('/items/'+encodeURIComponent(next)+'?side=front');
    if(!mixed&&data.type!==kind)throw new Error('Cette question appartient à une autre séance.');
    explicit=null;showFront(data);
  }
  async function refresh(){
    if(busy||pending)return;lock(true);clearError();
    try{
      if(!local){host.textContent='Lancez start-baco.sh pour commencer votre séance locale.';return}
      if(!token)token=(await api('/bootstrap')).mutation_token;
      await loadNext();
    }catch(e){fail('Impossible de charger la séance. '+(e.message||''),refresh)}
    finally{lock(false)}
  }
  function appendSources(data){
    if(data.source_links?.length){
      const details=make('details','review-extra');
      details.append(make('summary','','Sources'));
      const nav=make('nav','review-sources');nav.setAttribute('aria-label','Sources');
      for(const source of data.source_links){const a=make('a','',source.label);a.href=source.href;nav.append(a)}
      details.append(nav);answer.append(details);
    }
    if(data.suggestions?.length){
      const details=make('details','review-extra review-remediation');
      details.append(make('summary','','Reprendre un prérequis'));
      const list=make('ul');
      for(const s of data.suggestions){const li=make('li');if(s.href){const a=make('a','',s.label);a.href=s.href;li.append(a)}else li.textContent=s.label;list.append(li)}
      details.append(list);answer.append(details);
    }
  }
  function renderBack(data){
    opened=true;toggle.setAttribute('aria-expanded','true');
    toggle.closest('.review-actions').hidden=true;
    if(hintBox)hintBox.hidden=true;
    const back=htmlInto(make('div','review-back'),data.html);
    if(callout){
      const content=make('div','mr-callout-content');
      const remarks=[];
      // Move only trailing, explicitly identified remarks outside the formal
      // block. The approved convex-set card has a known explanatory ending.
      while(back.lastElementChild){
        const last=back.lastElementChild;
        const isRemark=/^\s*Remarque\s*[:.]/i.test(last.textContent)||last.dataset.calloutKind==='remark';
        const convexRemark=item.id==='recall:cours-d28'&&/^\s*Autrement dit/.test(last.textContent)&&last.textContent.includes('vide');
        if(!isRemark&&!convexRemark)break;
        if(convexRemark){const label=make('strong','review-remark-label','Remarque. ');last.prepend(label)}
        else if(last.querySelector('strong'))last.querySelector('strong').classList.add('review-remark-label');
        else last.classList.add('review-remark');
        remarks.unshift(last);last.remove();
      }
      content.append(back);callout.append(content);answer.append(...remarks);
    }else answer.append(back);
    appendSources(data);
    answer.hidden=false;
    grades.replaceChildren();
    const options=item.type==='card'?[[1,'À revoir'],[2,'Difficile'],[3,'Bien'],[4,'Facile']]:[['red','Incorrect'],['orange','Partiel'],['green','Réussi']];
    const ratings=make('div','review-ratings');
    for(const [value,label] of options){
      const b=btn('review-grade grade-'+value,label,()=>grade(value));
      if(item.type==='exercise'&&value==='green')b.title='Réussi sans aide';
      if(item.type==='exercise'&&value==='orange')b.title='Partiel / avec aide';
      ratings.append(b);
    }
    grades.append(ratings);
    if(item.type==='exercise'){
      const details=make('details','review-extra review-note-details');
      details.append(make('summary','','Note facultative'));
      note=make('textarea','review-note-input');note.rows=2;note.maxLength=2000;note.dataset.lock='1';
      note.setAttribute('aria-label','Note sur la difficulté rencontrée, facultative');
      details.append(note);grades.append(details);
    }
  }
  async function reveal(){
    if(busy||pending||opened||!item)return;lock(true);clearError();
    try{
      const data=await api('/items/'+encodeURIComponent(item.id)+'?side=back');
      if(data.version!==item.version||data.content_revision!==item.content_revision){
        fail('Cette question a changé dans un autre onglet. Rechargez la séance.',refresh);return;
      }
      renderBack(data);
    }catch(e){fail('La réponse n’a pas pu être chargée.',reveal)}
    finally{lock(false)}
  }
  async function commit(op){
    if(busy)return;lock(true);clearError();let result;
    try{result=await api('/reviews',{method:'POST',body:JSON.stringify(op)})}
    catch(e){
      if(e.status&&e.status<500){
        pending=null;
        fail(e.status===409?'Cette question a changé dans un autre onglet. Rechargez la séance.':e.message,refresh);
      }else{
        pending=op;fail('Enregistrement non confirmé. Réessayez le même enregistrement.',()=>commit(op));
      }
      lock(false);return;
    }
    pending=null;seen.add(op.item_id);lastKind=item?.type||lastKind;
    status.textContent='Réponse enregistrée.';
    if(mixed&&lastKind==='exercise'&&op.rating!=='green'){
      try{
        const r=await api('/items/'+encodeURIComponent(op.item_id)+'/suggestions');
        target=r.suggestions.filter(s=>s.type==='card'&&!seen.has(s.id)).map(s=>s.id);
      }catch(e){target=[]}
    }
    item=null;opened=false;host.replaceChildren();
    try{await loadNext()}
    catch(e){fail('Votre réponse est enregistrée. Rechargez la séance pour continuer.',refresh)}
    finally{lock(false)}
  }
  function grade(rating){
    if(!item||!opened||busy||pending)return;
    if(assisted&&item.type==='exercise'&&rating==='green')rating='orange';
    const op={item_id:item.id,rating,expected_version:item.version,content_revision:item.content_revision,mutation_id:crypto.randomUUID()};
    if(note?.value.trim())op.note=note.value.trim();
    commit(op);
  }
  window.addEventListener('keydown',e=>{
    if(e.ctrlKey||e.altKey||e.metaKey||e.repeat||/^(INPUT|TEXTAREA|SELECT|BUTTON|A|SUMMARY)$/.test(e.target.tagName)||e.target.isContentEditable||!item)return;
    if(e.code==='Space'&&!opened){e.preventDefault();reveal()}
    const n=Number(e.key);
    if(opened&&n>=1&&n<=(item.type==='card'?4:3)){e.preventDefault();grade(item.type==='card'?n:['red','orange','green'][n-1])}
  });
  refresh();
})();
