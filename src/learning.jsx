import React, {useState, useEffect, useRef, useCallback} from 'react';
import {createRoot} from 'react-dom/client';
import {createPortal} from 'react-dom';

const API='/api/v1';
const isLocalApp=location.protocol==='http:' && ['127.0.0.1','localhost','[::1]'].includes(location.hostname);
const labels={none:'Non évalué',green:'Réussi sans aide',orange:'Partiellement réussi / avec aide',red:'Non réussi'};
const cycle={none:'green',green:'orange',orange:'red',red:'none'};
let token='';
async function request(path, options={},refreshToken=true) {
  const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),15000);
  try {
    const response=await fetch(API+path,{cache:'no-store',credentials:'omit',...options,
      headers:{Accept:'application/json',...(options.body?{'Content-Type':'application/json','X-BACO-Token':token}:{}),...options.headers},signal:controller.signal});
    const value=await response.json();
    if(!response.ok){if(value.error?.code==='invalid_token'&&options.body&&refreshToken){const bootstrap=await request('/bootstrap',{},false);token=bootstrap.mutation_token;return request(path,options,false);}const error=new Error(value.error?.message || 'La demande a échoué.');error.status=response.status;error.code=value.error?.code;throw error;}
    return value;
  } finally { clearTimeout(timer); }
}
const offlineText='Pour enregistrer votre travail, lancez start-baco.sh puis ouvrez l’application locale.';
function Chevron({open}) {return <svg className={'td-chevron'+(open?' td-open':'')} width="15" height="15" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M7 4.5 12.5 10 7 15.5" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round"/></svg>}
function ErrorNotice({error,retry}){return error?<div className="learning-error" role="alert"><span>{error}</span>{retry&&<button type="button" onClick={retry}>Réessayer</button>}</div>:null}

function useBootstrap(){
 const [state,setState]=useState({loading:isLocalApp,ready:false,error:isLocalApp?'':offlineText});
 const reload=useCallback(async()=>{if(!isLocalApp)return;setState(s=>({...s,loading:true,error:''}));try{const b=await request('/bootstrap');token=b.mutation_token;setState({...b,ready:true,loading:false,error:''});}catch(e){setState({loading:false,ready:false,error:'L’application locale ne répond pas. Aucune modification n’est enregistrée.'});}},[]);
 useEffect(()=>{reload()},[reload]);
 return [state,reload];
}
function Mark({item,initial,ready,onError,onSaved,refresh}){
 const [state,setState]=useState(initial),[pending,setPending]=useState(false);
 const current=useRef(initial),queued=useRef(0),running=useRef(false),retryOp=useRef(null);
 useEffect(()=>{if(!running.current&&!retryOp.current){current.current=initial;setState(initial);}},[initial]);
 const save=async op=>{const result=await request('/exercises/'+encodeURIComponent(item)+'/mark',{method:'PUT',body:JSON.stringify(op)});current.current=result;setState(result);onSaved(result);return result;};
 const drain=async()=>{
  if(running.current||!ready)return;running.current=true;setPending(true);
  try{
   while(queued.current>0||retryOp.current){
    let op=retryOp.current;
    if(!op){queued.current--;op={status:cycle[current.current.status],expected_version:current.current.version,mutation_id:crypto.randomUUID()};}
    try{await save(op);retryOp.current=null;onError(null,null);}
    catch(e){queued.current=0;if(e.status===409){retryOp.current=null;const refreshed=await refresh();if(refreshed){current.current=refreshed[item]||{status:'none',version:0};setState(current.current);onError('Cette question a changé dans un autre onglet. Son état a été actualisé.',null);}}else{retryOp.current=op;onError('L’enregistrement n’a pas été confirmé. Le dernier état confirmé reste affiché.',()=>drain());}break;}
   }
  }finally{running.current=false;setPending(false);}
 };
 const next=cycle[state.status||'none'];
 return <button className={'question-mark mark-'+(state.status||'none')} type="button" disabled={!ready} aria-busy={pending} data-question-id={item} data-status={state.status||'none'} data-version={state.version||0} aria-label={labels[state.status||'none']+'. Cliquer pour : '+labels[next]} title={labels[state.status||'none']+' → '+labels[next]} onClick={()=>{if(retryOp.current){onError('Réessayez l’enregistrement en attente avant de modifier cette question.',()=>drain());return;}queued.current++;drain();}}><span className="mark-dot" aria-hidden="true"/><span className="sr-only">{labels[state.status||'none']}</span></button>;
}
function TDTracking({td}){
 const [bootstrap,reconnect]=useBootstrap(),[marks,setMarks]=useState({}),[loaded,setLoaded]=useState(false),[issue,setIssue]=useState(null);
 const slots=useRef([...document.querySelectorAll('[data-mark-slot]')]);
 const refresh=useCallback(async()=>{try{const result=await request('/td/'+td+'/marks');setMarks(result.marks);setLoaded(true);return result.marks;}catch(e){setLoaded(false);setIssue({message:'Impossible de charger les évaluations enregistrées.',retry:()=>refresh()});return null;}},[td]);
 useEffect(()=>{if(bootstrap.ready)refresh()},[bootstrap.ready,refresh]);
 const onError=(message,retry)=>setIssue(message?{message,retry}:null);
 return <><div className="learning-connection" role="status">{bootstrap.loading?'Connexion…':bootstrap.ready?(loaded?'Évaluations enregistrées sur cet ordinateur.':'Chargement des évaluations…'):bootstrap.error}</div><ErrorNotice error={issue?.message || (!bootstrap.ready&&!bootstrap.loading&&isLocalApp?bootstrap.error:null)} retry={issue?.retry || (!bootstrap.ready&&isLocalApp?reconnect:null)}/>{slots.current.map(slot=>createPortal(<Mark item={slot.dataset.markSlot} initial={marks[slot.dataset.markSlot]||{status:'none',version:0}} ready={bootstrap.ready&&loaded} onError={onError} refresh={refresh} onSaved={result=>setMarks(old=>({...old,[result.id]:result}))}/>,slot,slot.dataset.markSlot))}</>;
}

function HomeCounts(){const [bootstrap,reconnect]=useBootstrap();return <><div className="learning-home-counts" aria-live="polite">{bootstrap.ready?<><a href="flashcards.html">{bootstrap.counts.card_due} cartes à revoir · {bootstrap.counts.card_new} nouvelles</a><a href="revision.html">{bootstrap.counts.exercise_due} exercices à reprendre</a></>:<span>{bootstrap.loading?'Chargement des révisions…':bootstrap.error}</span>}</div>{!bootstrap.ready&&isLocalApp&&!bootstrap.loading&&<button className="learning-link-button" onClick={reconnect}>Réessayer</button>}</>}

function Review({kind}){
 const [bootstrap,reconnect]=useBootstrap(),[category,setCategory]=useState('all'),[td,setTD]=useState(''),[mode,setMode]=useState('due');
 const [queue,setQueue]=useState(null),[item,setItem]=useState(null),[front,setFront]=useState(''),[back,setBack]=useState(null),[open,setOpen]=useState(false),[busy,setBusy]=useState(false),[error,setError]=useState(null),[note,setNote]=useState(''),[saved,setSaved]=useState('');
 const prompt=useRef(null),pending=useRef(null),generation=useRef(0),busyRef=useRef(false),queueGeneration=useRef(0),seen=useRef(new Set()),selected=useRef(new URLSearchParams(location.search).get('item'));
 const syncBusy=value=>{busyRef.current=value;setBusy(value)};
 const queuePath=useCallback(()=>'/queue?'+new URLSearchParams({kind,category,td,mode,limit:'500'}),[kind,category,td,mode]);
 const showItem=useCallback(async selected=>{
   const stamp=++generation.current;setItem(selected);setFront('');setBack(null);setOpen(false);setNote('');
   if(!selected)return;
   const content=await request('/items/'+encodeURIComponent(selected.id)+'?side=front');
   if(stamp!==generation.current)return;
   if(content.type!==kind)throw new Error('Cette question appartient à une autre séance.');
   const {html,...metadata}=content;setItem({...selected,...metadata});setFront(html);
   setTimeout(()=>prompt.current?.focus({preventScroll:true}),0);
 },[kind]);
 const refresh=useCallback(async()=>{
   if(!bootstrap.ready)return;const stamp=++queueGeneration.current;syncBusy(true);setError(null);
   try{const data=await request(queuePath());if(stamp!==queueGeneration.current)return;setQueue(data);const explicit=selected.current;selected.current=null;await showItem(explicit?{id:explicit}:data.items.find(i=>!seen.current.has(i.id))||null);}
   catch(e){if(stamp===queueGeneration.current)setError({text:'Impossible de charger cette séance. Réessayez lorsque l’application répond.',retry:refresh});}
   finally{if(stamp===queueGeneration.current)syncBusy(false);}
 },[bootstrap.ready,queuePath,showItem]);
 useEffect(()=>{seen.current=new Set();refresh()},[refresh]);
 const reveal=async()=>{if(busyRef.current||pending.current||!item)return;if(open){setOpen(false);return;}syncBusy(true);try{if(!back)setBack(await request('/items/'+encodeURIComponent(item.id)+'?side=back'));setOpen(true);setError(null);}catch(e){setError({text:'La correction n’a pas pu être chargée.',retry:()=>reveal()});}finally{syncBusy(false)}};
 const commit=async operation=>{
   if(busyRef.current)return;syncBusy(true);
   let result;
   try{result=await request('/reviews',{method:'POST',body:JSON.stringify(operation)});}
   catch(e){if(e.status===409){pending.current=null;setError({text:'Cette question a été modifiée dans un autre onglet. Rechargez la séance avant de répondre.',retry:refresh});}
    else if(e.status&&e.status<500){pending.current=null;setError({text:e.message,retry:refresh});}
    else{pending.current=operation;setError({text:'L’enregistrement n’a pas été confirmé. Réessayez pour vérifier le même enregistrement.',retry:()=>commit(operation)});}}
   if(result){pending.current=null;seen.current.add(operation.item_id);setError(null);setSaved('Réponse enregistrée. Prochaine révision : '+formatDate(result.due,bootstrap.timezone)+'.');setOpen(false);setBack(null);setItem(null);setFront('');try{const data=await request(queuePath());setQueue(data);await showItem(data.items.find(i=>!seen.current.has(i.id))||null);}catch(e){setError({text:'Votre réponse est enregistrée. Rechargez la séance pour continuer.',retry:refresh});}}
   syncBusy(false);
 };
 const grade=rating=>{if(!item||!open||busyRef.current||pending.current)return;commit({item_id:item.id,rating,expected_version:item.version,content_revision:item.content_revision,mutation_id:crypto.randomUUID(),...(note.trim()?{note:note.trim()}: {})});};
 useEffect(()=>{const key=e=>{if(e.ctrlKey||e.metaKey||e.altKey||e.repeat||/^(INPUT|TEXTAREA|SELECT|BUTTON|A)$/.test(e.target.tagName)||e.target.isContentEditable)return;if(e.code==='Space'&&!open){e.preventDefault();reveal();}const ix=Number(e.key);if(open&&ix>=1&&ix<=(kind==='card'?4:3)){e.preventDefault();grade(kind==='card'?ix:['red','orange','green'][ix-1]);}};window.addEventListener('keydown',key);return()=>window.removeEventListener('keydown',key)});
 const activeLabel=kind==='card'?(item?.category==='understanding'?'Compréhension':'Connaissances'):(item?.td?'TD '+item.td.replace('td','')+' · Exercice '+String(item.exercise).replace('exo-','')+' '+item.label:'Révision d’exercices');
 return <>
  <div className="review-filters"><label>Afficher<select aria-label="Type de séance" value={mode} onChange={e=>setMode(e.target.value)} disabled={busy||!!pending.current}><option value="due">À revoir aujourd’hui</option><option value="practice">Entraînement libre</option></select></label>{kind==='card'?<label>Questions<select aria-label="Catégorie" value={category} onChange={e=>setCategory(e.target.value)} disabled={busy||!!pending.current}><option value="all">Toutes</option><option value="recall">Connaissances</option><option value="understanding">Compréhension</option></select></label>:<label>Feuille<select aria-label="TD" value={td} onChange={e=>setTD(e.target.value)} disabled={busy||!!pending.current}><option value="">Tous les TD</option>{[1,2,3,4,5].map(n=><option value={'td'+n} key={n}>TD {n}</option>)}</select></label>}</div>
  <p className="review-counts" aria-live="polite">{queue?(queue.counts.due+' à revoir'+(kind==='card'?' · '+queue.counts.new+' nouvelles disponibles':'')):bootstrap.loading?'Connexion…':!bootstrap.ready?bootstrap.error:'Chargement…'}</p>
  <p className="review-saved" role="status">{saved}</p>
  <ErrorNotice error={error?.text || (!bootstrap.ready&&!bootstrap.loading&&isLocalApp?bootstrap.error:null)} retry={error?.retry || (!bootstrap.ready&&isLocalApp?reconnect:null)}/>
  {item?<article className="review-unit" data-item-id={item.id} data-kind={kind} aria-busy={busy}>
   <h2 className="review-prompt-title" tabIndex="-1" ref={prompt}>{activeLabel}</h2>
   <div className="review-front" dangerouslySetInnerHTML={{__html:front}}/>
   <section className="td-correction review-correction" data-open={String(open)}>
    <button type="button" className="td-toggle" aria-expanded={open} aria-controls="review-answer" onClick={reveal} disabled={busy||!!pending.current||!front}><Chevron open={open}/><span>Correction</span><span className="td-toggle-hint">{open?'Masquer':'Afficher'}</span></button>
    <div className="td-solution" id="review-answer" hidden={!open}>{back&&<><div className="review-back" dangerouslySetInnerHTML={{__html:back.html}}/><nav className="review-sources" aria-label="Sources">{(back.source_links||[]).map((source,i)=><a key={i} href={source.href}>{source.label}</a>)}</nav>{back.suggestions?.length>0&&<details className="review-remediation"><summary>Reprendre un prérequis</summary><p>Ces rappels sont facultatifs. Ils ne modifient pas vos évaluations.</p><ul>{back.suggestions.map((s,i)=><li key={i}>{s.href?<a href={s.href}>{s.label}</a>:s.label}</li>)}</ul></details>}</>}</div>
   </section>
   {open&&<div className="review-evaluation">{kind==='exercise'&&<label className="review-note">Note sur la difficulté rencontrée, facultative<textarea maxLength={2000} rows={2} value={note} onChange={e=>setNote(e.target.value)} disabled={busy||!!pending.current}/></label>}<p className="review-rating-help">{kind==='card'?'Réponse fausse, incomplète ou obtenue avec une aide essentielle : À revoir.':'Réussi sans aide : résultat correct obtenu avant d’afficher la correction.'}</p><div className="review-ratings">{(kind==='card'?[[1,'À revoir'],[2,'Difficile'],[3,'Bien'],[4,'Facile']]:[['red','Non réussi'],['orange','Partiel / avec aide'],['green','Réussi sans aide']]).map(([value,label],i)=><button key={value} type="button" className={'review-grade grade-'+value} onClick={()=>grade(value)} disabled={busy||!!pending.current}><span>{label}</span><kbd>{i+1}</kbd></button>)}</div></div>}
  </article>:bootstrap.ready&&queue?<div className="review-empty"><h2>{seen.current.size?'Fin de cette séance':mode==='practice'?'Aucune question disponible':'Tout est à jour'}</h2><p>{kind==='exercise'?'Évaluez une question dans un TD pour l’ajouter aux révisions.':'Les prochaines cartes apparaîtront lorsqu’elles seront dues. Vous pouvez aussi utiliser l’entraînement libre.'}</p>{queue.next_due&&<p>Prochaine échéance : {formatDate(queue.next_due,bootstrap.timezone)}.</p>}<a href={kind==='exercise'?'td1.html':'cours.html'}>{kind==='exercise'?'Ouvrir les TD':'Revenir au cours'}</a></div>:null}
 </>;
}
function formatDate(value,zone='Europe/Paris'){if(!value)return'non planifiée';if(/^\d{4}-\d{2}-\d{2}$/.test(value)){const [y,m,d]=value.split('-');return d+'/'+m+'/'+y;}return new Intl.DateTimeFormat('fr-FR',{dateStyle:'medium',timeStyle:'short',timeZone:zone}).format(new Date(value));}
const tracking=document.getElementById('baco-tracking');if(tracking)createRoot(tracking).render(<TDTracking td={tracking.dataset.td}/>);
const home=document.getElementById('baco-home-counts');if(home)createRoot(home).render(<HomeCounts/>);
const review=document.getElementById('baco-review');if(review)createRoot(review).render(<Review kind={review.dataset.kind}/>);
document.documentElement.dataset.learningReady='true';
