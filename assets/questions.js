/* Adapted from MathReact Questions Repliables Kit, TP1 v11.
 * The original disclosure interaction is retained. BACO adds a separate human
 * label, an all-open control, and a single print-state owner.
 */
(()=>{
 'use strict';
 let printing=null;
 const selector='.rs1-question-interaction-demo';
 function controls(){return [...document.querySelectorAll(selector)];}
 function updateToolbar(){
  const roots=controls(),opened=roots.filter(r=>r.querySelector('details.rs1-correction').open).length;
  const counter=document.querySelector('[data-baco-question-count]');
  const all=document.querySelector('[data-baco-questions-all]');
  if(counter)counter.textContent=opened+' / '+roots.length+' corrections affichées';
  if(all){all.textContent=opened===roots.length?'Tout masquer':'Tout afficher';all.setAttribute('aria-expanded',String(opened===roots.length));}
 }
 function init(){
  for(const root of controls()){
   if(root.dataset.initialized==='true')continue;
   const disclosure=root.querySelector('details.rs1-correction');
   const button=root.querySelector('.rs1-question-toggle');
   if(!disclosure||!button)continue;
   const label=root.dataset.questionLabel||root.dataset.questionInteraction.replace(/^question-/,'');
   const sync=()=>{
    root.dataset.open=disclosure.open?'true':'false';
    button.setAttribute('aria-expanded',String(disclosure.open));
    const text=(disclosure.open?'Masquer':'Afficher')+' la correction de '+label;
    button.setAttribute('aria-label',text);button.setAttribute('title',text);
    updateToolbar();
   };
   button.addEventListener('click',()=>{disclosure.open=!disclosure.open;sync();});
   disclosure.addEventListener('toggle',sync);
   root.dataset.initialized='true';sync();
  }
  const all=document.querySelector('[data-baco-questions-all]');
  if(all&&!all.dataset.initialized){
   all.addEventListener('click',()=>{
    const list=controls().map(r=>r.querySelector('details.rs1-correction'));
    const open=!list.every(d=>d.open);list.forEach(d=>{d.open=open;});
    updateToolbar();
   });
   all.dataset.initialized='true';
  }
  document.documentElement.dataset.tdReady='true';
  document.documentElement.dataset.questionsReady='true';
  updateToolbar();
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
 // A single owner, rather than the old controller plus the kit print handler.
 window.addEventListener('beforeprint',()=>{
  if(printing!==null)return;
  printing=controls().map(r=>r.querySelector('details.rs1-correction')).filter(d=>!d.open);
  printing.forEach(d=>{d.open=true;});
 });
 window.addEventListener('afterprint',()=>{
  if(printing===null)return;
  printing.forEach(d=>{d.open=false;});printing=null;updateToolbar();
 });
 window.BacoQuestions=Object.freeze({init});
})();
