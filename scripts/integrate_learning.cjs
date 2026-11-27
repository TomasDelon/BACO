// Add learning controls to approved pages without replacing mathematical content.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {createRequire}=require('node:module');
const root=path.resolve(__dirname,'..'),runtime=path.resolve(process.env.MATHREACT_RUNTIME||process.argv[2]);
const base=path.resolve(process.argv[3]||root),req=createRequire(path.join(runtime,'package.json'));
const {chromium}=req('playwright'),esbuild=req('esbuild');
const questions=JSON.parse(fs.readFileSync(path.join(root,'content/learning/questions.json'),'utf8')).questions;
const catalog=JSON.parse(fs.readFileSync(path.join(root,'content/learning/catalog.json'),'utf8'));
const links=[['index','Accueil'],['cours','Cours'],...Array.from({length:5},(_,i)=>['td'+(i+1),'TD '+(i+1)]),['flashcards','Flashcards'],['revision','Révision']];
esbuild.buildSync({entryPoints:[path.join(root,'src/learning.jsx')],outfile:path.join(root,'assets/learning.js'),bundle:true,minify:true,platform:'browser',format:'iife',nodePaths:[path.join(runtime,'node_modules')],define:{'process.env.NODE_ENV':'"production"'},legalComments:'linked'});
const sha=data=>crypto.createHash('sha256').update(data).digest('hex');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),args:['--no-sandbox']});const reports=[];
 try{
  const page=await browser.newPage();
  for(const key of (process.env.BACO_BUILD_PAGES?process.env.BACO_BUILD_PAGES.split(','):links.map(x=>x[0]))){
   const review=['flashcards','revision'].includes(key),html=fs.readFileSync(path.join(base,(review?'td1':key)+'.html'),'utf8');
   const output=await page.evaluate(({html,key,review,links,questions,catalog})=>{
    const doc=new DOMParser().parseFromString(html,'text/html');
    if(doc.getElementById('baco-learning-script'))throw Error('Rebuild from original enhanced pages, not an already integrated output.');
    function signature(){return{math:[...doc.querySelectorAll('[data-latex]')].map(n=>n.dataset.latex),images:[...doc.querySelectorAll('.mr-kit-image img')].map(n=>n.getAttribute('src')),text:[...doc.querySelectorAll('.mr-paragraph')].map(n=>n.textContent.replace(/\s/g,''))};}
    const before=signature();
    const nav=doc.querySelector('.site-nav');nav.replaceChildren(...links.map(([k,label])=>{const a=doc.createElement('a');a.href=k+'.html';a.textContent=label;if(k===key)a.setAttribute('aria-current','page');return a;}));
    const style=doc.createElement('link');style.rel='stylesheet';style.href='assets/learning.css';style.id='baco-learning-style';doc.head.append(style);
    const script=doc.createElement('script');script.src='assets/learning.js';script.defer=true;script.id='baco-learning-script';
    const content=doc.querySelector('.mr-page-content')||doc.querySelector('main');let dots=0,treeNodes=[];
    if(review){
     const title=key==='flashcards'?'Flashcards':'Révision d’exercices';doc.title=title+' | BACO';
     // Preserve the exact mathematical client and styles. The old TD controls
     // are removed because this page uses its own Correction component.
     const scripts=[...doc.querySelectorAll('script')];scripts.slice(1).forEach(s=>s.remove());
     const mast=content.querySelector('.td-masthead').cloneNode(true);mast.querySelector('.td-document-title').textContent=title;mast.querySelector('.td-subtitle').textContent=key==='flashcards'?'Connaissances et compréhension':'Reprendre les questions déjà travaillées';
     const mount=doc.createElement('div');mount.id='baco-review';mount.dataset.kind=key==='flashcards'?'card':'exercise';
     const fallback=doc.createElement('noscript');fallback.textContent='Activez JavaScript et lancez l’application locale pour réviser.';mount.append(fallback);content.replaceChildren(mast,mount);doc.querySelector('.td-study-sheet').setAttribute('aria-label',title);
    } else if(/^td[1-5]$/.test(key)){
     const items=questions.filter(q=>q.td===key&&q.status!=='retired');
     for(const q of items){
      const a=q.mark_anchor;if(!a)throw Error('Missing mark anchor '+q.id);
      const pointer=a.pointer||a.source_pointer;
      const loc='document'+pointer.split('/').filter(Boolean).map(s=>/^\d+$/.test(s)?'['+s+']':'.'+s).join('');
      const targets=[...doc.querySelectorAll('[data-source-location]')].filter(n=>n.dataset.sourceLocation===loc);
      if(targets.length!==1)throw Error('Ambiguous/missing source anchor '+q.id+' '+loc+' '+targets.length);
      const target=targets[0];target.classList.add('marked-paragraph');
      const slot=doc.createElement('span');slot.className='mark-slot';slot.dataset.markSlot=q.id;slot.id='question-'+q.id.replace(/:/g,'-');
      const marker=a.source_label!==undefined?a.source_label:a.label;
      const candidates=marker?[...target.querySelectorAll('strong')].filter(n=>n.textContent.trim()===marker):[];
      const chosen=candidates[a.label_occurrence||0];
      if(chosen){if(chosen!==target.firstElementChild||target.firstChild!==chosen)slot.classList.add('mark-slot-inline');chosen.before(slot);}
      else if(marker&&marker!=='Exercice'&&marker!==''){throw Error('Missing exact bold label '+q.id+' '+marker);}
      else target.prepend(slot);
      dots++;
     }
     const tracking=doc.createElement('div');tracking.id='baco-tracking';tracking.dataset.td=key;
     const toolbar=doc.getElementById('td-study-controls');toolbar.before(tracking);
     const tree=doc.createElement('details');tree.className='prerequisite-tree';tree.id='prerequis-'+key;const summary=doc.createElement('summary');summary.textContent='Connaissances prérequises';tree.append(summary);
     const knowledge=new Map(catalog.knowledge.map(n=>[n.id,n]));const competencies=new Map(catalog.competencies.map(n=>[n.id,n]));
     const direct=[...new Set(items.flatMap(q=>q.prerequisites||[]))];
     const groups=new Map();
     const add=id=>{const n=knowledge.get(id)||competencies.get(id);if(!n)throw Error('Unknown tree node '+id);const chapter=n.chapter||0;const title=chapter?'Chapitre '+chapter:'Prérequis fondamentaux';if(!groups.has(title))groups.set(title,[]);groups.get(title).push(n);};direct.forEach(add);
     const shown=new Set();
     function hrefFor(n){if(n.href)return n.href;const ref=(n.source_refs||[]).find(r=>typeof r==='object'&&(r.href||r.block_id));if(ref){if(ref.href)return ref.href;return (ref.path||ref.json_path||'content/cours.json').split('/').pop().replace('.json','.html')+'#'+ref.block_id;}const parts=n.id.split(':');if(['cours','td1','td2','td3','td4','td5'].includes(parts[0]))return parts[0]+'.html#'+parts.slice(1).join(':');return null;}
     function nodeElement(n,ancestry=[]){const li=doc.createElement('li');li.dataset.knowledgeId=n.id;const href=hrefFor(n),label=doc.createElement(href?'a':'span');label.textContent=n.label||n.id;if(href)label.href=href;li.append(label);if(n.external){const assumed=doc.createElement('span');assumed.className='prerequisite-crossref';assumed.textContent=' · prérequis supposé';li.append(assumed);}if(shown.has(n.id)){const cross=doc.createElement('span');cross.className='prerequisite-crossref';cross.textContent=' · déjà indiqué';li.append(cross);return li;}shown.add(n.id);treeNodes.push(n.id);const parents=(catalog.edges||[]).filter(e=>e.type==='requires'&&(e.to||e.target||e.dependent)===n.id).map(e=>e.from||e.source||e.prerequisite).filter(id=>!ancestry.includes(id));if(parents.length){const more=doc.createElement('details'),s=doc.createElement('summary');s.textContent='Prérequis de cette notion';more.append(s);const ul=doc.createElement('ul');for(const id of parents){const p=knowledge.get(id)||competencies.get(id);if(!p)throw Error('Invalid prerequisite edge '+id);ul.append(nodeElement(p,[...ancestry,n.id]));}more.append(ul);li.append(more);}return li;}
     for(const [label,nodes] of groups){const branch=doc.createElement('details'),s=doc.createElement('summary');s.textContent=label;branch.append(s);const ul=doc.createElement('ul');nodes.forEach(n=>ul.append(nodeElement(n)));branch.append(ul);tree.append(branch);}
     if(!direct.length)throw Error('Empty prerequisite tree '+key);tracking.before(tree);
    } else if(key==='index'){
     const mount=doc.createElement('div');mount.id='baco-home-counts';const list=doc.querySelector('.document-links');list.before(mount);
     for(const [k,name] of [['flashcards','Flashcards'],['revision','Révision d’exercices']]){const a=doc.createElement('a');a.className='document-link';a.href=k+'.html';const label=doc.createElement('span');label.className='document-label';const heading=doc.createElement('span');heading.className='document-name';heading.textContent=name;const description=doc.createElement('span');description.className='document-description';description.textContent=k==='flashcards'?'Mémoriser le cours et vérifier sa compréhension':'Reprendre les questions marquées dans les TD';label.append(heading,description);const arrow=doc.createElement('span');arrow.className='document-arrow';arrow.setAttribute('aria-hidden','true');arrow.textContent='›';a.append(label,arrow);list.append(a);}
    }
    doc.body.append(script);doc.documentElement.removeAttribute('data-learning-ready');const after=signature();return {html:'<!DOCTYPE html>\n'+doc.documentElement.outerHTML,before,after,dots,treeNodes};
   },{html,key,review,links,questions,catalog});
   if(!review){assert.deepEqual(output.before,output.after,'Original mathematics changed on '+key);}
   fs.writeFileSync(path.join(root,key+'.html'),output.html);
   reports.push({page:key,sha256:sha(output.html),original_content_preserved:!review,dots:output.dots,prerequisite_nodes:output.treeNodes,formulas:output.after.math.length,figures:output.after.images.length});
  }
  fs.mkdirSync(path.join(root,'quality/v2'),{recursive:true});fs.writeFileSync(path.join(root,'quality/v2/integration.json'),JSON.stringify({status:'passed',pages:reports},null,2));console.log(JSON.stringify(reports.map(r=>({page:r.page,dots:r.dots}))));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
