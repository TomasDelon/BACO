// Exhaustive render/source-link inspection of the real HTTP fragment corpus.
// Functional React interactions are covered separately by browser.cjs.
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),{createRequire}=require('module');
const root=path.resolve(__dirname,'..'),req=createRequire(path.join(process.env.MATHREACT_RUNTIME,'package.json'));
const origin=process.env.BACO_TEST_ORIGIN||'http://127.0.0.1:18765';
const items=[...JSON.parse(fs.readFileSync(path.join(root,'content/learning/cards.json'))).cards,...JSON.parse(fs.readFileSync(path.join(root,'content/learning/questions.json'))).questions].filter(i=>i.status==='active');
const originals=Object.fromEntries(['cours','td1','td2','td3','td4','td5'].map(n=>[n+'.html',fs.readFileSync(path.join(root,n+'.html'),'utf8')]));
(async()=>{
 const browser=await req('playwright').chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),args:['--no-sandbox']});
 const reports=[],errors=[],external=[];
 try{
  const p=await browser.newPage();p.on('pageerror',e=>errors.push(String(e)));p.on('request',r=>{if(/^https?:/.test(r.url())&&!r.url().startsWith(origin+'/'))external.push(r.url())});
  await p.goto(origin+'/flashcards.html');await p.locator('.review-unit').waitFor();await p.evaluate(()=>document.fonts.ready);
  const result=await p.evaluate(async({ids,originals})=>{
   const anchors=Object.fromEntries(Object.entries(originals).map(([name,html])=>[name,new Set([...new DOMParser().parseFromString(html,'text/html').querySelectorAll('[id]')].map(n=>n.id))]));
   const corpus=[];
   for(const id of ids){
    const front=await(await fetch('/api/v1/items/'+encodeURIComponent(id)+'?side=front')).json();
    const back=await(await fetch('/api/v1/items/'+encodeURIComponent(id)+'?side=back')).json();
    if(front.error||back.error)throw Error('HTTP item failure '+id);
    if('source_links' in front||'suggestions' in front||'back_html' in front)throw Error('Front exposes answer metadata '+id);
    for(const link of back.source_links||[]){const [file,anchor]=link.href.split('#');if(!anchors[file]||anchor&&!anchors[file].has(anchor))throw Error('Unresolved source link '+id+' '+link.href);}
    corpus.push({id,front:front.html,back:back.html});
   }
   const treeReports=[];
   for(const [name,html] of Object.entries(originals).filter(([n])=>n.startsWith('td'))){
    const doc=new DOMParser().parseFromString(html,'text/html'),tree=doc.querySelector('.prerequisite-tree');
    if(!tree||tree.open)throw Error('Missing or initially open prerequisite tree '+name);
    for(const a of tree.querySelectorAll('a[href]')){const [file,anchor]=a.getAttribute('href').split('#');if(!anchors[file]||!anchors[file].has(anchor))throw Error('Unresolved tree link '+name+' '+a.getAttribute('href'));}
    treeReports.push({page:name,nodes:tree.querySelectorAll('[data-knowledge-id]').length,links:tree.querySelectorAll('a[href]').length,collapsed:true});
   }
   window.__bacoRenderCorpus=corpus;
   document.getElementById('baco-review').hidden=true;
   const host=document.createElement('article');host.className='review-unit';host.id='baco-exhaustive-render-test';document.querySelector('.mr-page-content').append(host);
   return{items:corpus.length,sourceLinksResolved:true,treeReports};
  },{ids:items.map(i=>i.id),originals});
  for(const width of [1100,390]){
   await p.setViewportSize({width,height:900});
   const inspected=await p.evaluate(async()=>{
    const host=document.getElementById('baco-exhaustive-render-test'),results=[];
    for(const item of window.__bacoRenderCorpus){
     for(const side of ['front','back']){
      host.innerHTML=side==='front'?'<div class="review-front">'+item[side]+'</div>':'<section class="td-correction review-correction"><div class="td-solution"><div class="review-back">'+item[side]+'</div></div></section>';
      await Promise.all([...host.querySelectorAll('img')].map(i=>i.complete?Promise.resolve():new Promise(resolve=>{i.onload=resolve;i.onerror=resolve})));
      await new Promise(r=>requestAnimationFrame(r));
      const badImages=[...host.querySelectorAll('img')].filter(i=>!i.complete||!i.naturalWidth).length;
      const duplicate=[...host.querySelectorAll('[id]')].map(n=>n.id).filter((x,i,a)=>a.indexOf(x)!==i);
      const mathErrors=host.querySelectorAll('merror,.MathJax_Error').length;
      const scale=[...host.querySelectorAll('.mr-equation .mr-latex-vector>svg')].map(e=>e.getBoundingClientRect().width/(e.width.baseVal.value||1));
      const record={id:item.id,side,width:innerWidth,scrollWidth:document.documentElement.scrollWidth,math:host.querySelectorAll('[data-latex]').length,images:host.querySelectorAll('img').length};
      if(record.scrollWidth>innerWidth+1||badImages||duplicate.length||mathErrors||scale.some(s=>s<.99))throw Error(JSON.stringify({...record,badImages,duplicate,mathErrors,scale}));
      results.push(record);
     }
    }
    return results;
   });reports.push(...inspected);console.log('PASS all fragments at '+width+'px, '+inspected.length+' sides');
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
  fs.writeFileSync(path.join(root,'quality/v2/all-fragments.json'),JSON.stringify({status:'passed',transport:'real HTTP, compiled fragment contents in exact study containers',...result,renderChecks:reports.length,views:[1100,390],reports,errors,externalRequests:external},null,2));
 }catch(e){fs.writeFileSync(path.join(root,'quality/v2/all-fragments-failure.json'),JSON.stringify({error:String(e),errors,external},null,2));throw e;}
 finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
