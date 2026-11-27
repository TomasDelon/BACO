// Adapt the approved BACO study extension to each actual document.
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {createRequire}=require('module');
const [runtimeArg,inputArg,outputArg,key]=process.argv.slice(2);
const runtime=path.resolve(runtimeArg),input=path.resolve(inputArg),output=path.resolve(outputArg);
const root=path.resolve(__dirname,'..'),req=createRequire(path.join(runtime,'package.json'));
const siteRoot=fs.existsSync(path.join(root,'site/assets'))?path.join(root,'site'):root;
const {chromium}=req('playwright'),esbuild=req('esbuild');
const pageTitle=key==='cours'?'Cours':'TD '+key.slice(2);
const source=JSON.parse(fs.readFileSync(path.join(root,'content',key+'.json'),'utf8'));
const expected=source.blocks.filter(b=>b.type==='callout'&&b.kind==='proof'&&b.id.startsWith('correction-')).length;
const css=fs.readFileSync(path.join(siteRoot,'assets/site.css'),'utf8')+'\n'+fs.readFileSync(path.join(siteRoot,'assets/study.css'),'utf8')+'\nbody{padding:0}.site-header{margin-bottom:24px}.site-skip{position:absolute;left:-9999px}.site-skip:focus{left:12px;top:12px;z-index:10;background:white;padding:12px}.mr-page.td-study-sheet{margin-top:0}.td-study-sheet .mr-title.mr-chapter-title{scroll-margin-top:20px}.td-study-sheet .mr-toc-column{min-width:0}@media(max-width:820px){.site-header{margin-bottom:0}}';
const links=[['index','Accueil'],['cours','Cours'],...Array.from({length:5},(_,i)=>['td'+(i+1),'TD '+(i+1)])];
const nav='<a class="site-skip" href="#main">Aller au contenu</a><header class="site-header"><nav class="site-nav" aria-label="Navigation principale">'+links.map(([k,t])=>'<a href="'+k+'.html"'+(k===key?' aria-current="page"':'')+'>'+t+'</a>').join('')+'</nav></header>';
(async()=>{const browser=await chromium.launch({executablePath:req('./authoring/browser.cjs').browserPath(),args:['--no-sandbox']});try{
 const page=await browser.newPage({viewport:{width:1100,height:1000}});
 await page.setContent(fs.readFileSync(input,'utf8'));await page.waitForFunction(()=>document.documentElement.dataset.mathreactReady==='true');await page.evaluate(()=>document.fonts.ready);
 const baseline=await page.evaluate(()=>({formulas:[...document.querySelectorAll('[data-latex]')].map(e=>e.dataset.latex),images:[...document.querySelectorAll('.mr-kit-image img')].map(e=>e.src),paragraphs:[...document.querySelectorAll('.mr-paragraph')].map(e=>e.textContent).join('').replace(/\s/g,''),body:[...document.querySelectorAll('.mr-page-content')].flatMap(p=>[...p.children]).filter(e=>e.id!=='sommaire'&&!e.matches('.mr-toc')).map(e=>e.textContent).join('').replace(/\s/g,'')}));
 const report=await page.evaluate(({css,nav,pageTitle,key,expected})=>{
  const main=document.querySelector('main.mathreact-document');
  const originals=[...main.querySelectorAll('.mr-page-content')].flatMap(e=>[...e.children]);
  const tocTitle=originals.find(e=>e.id==='sommaire'),rows=[...main.querySelectorAll('.mr-toc-row')];
  if(!tocTitle)throw Error('Missing canonical contents title');
  const body=originals.filter(e=>e.id!=='sommaire'&&!e.matches('.mr-toc'));
  function appendMerged(parent,node){
   const prev=parent.lastElementChild;
   if(node.dataset.continuation==='true'&&prev&&node.dataset.sourceLocation&&node.dataset.sourceLocation===prev.dataset.sourceLocation){
    if(node.matches('.mr-callout,.mr-prose-note')){const sel=node.matches('.mr-callout')?'.mr-callout-content':'.mr-prose-content';const target=prev.querySelector(sel);[...node.querySelector(sel).children].forEach(c=>appendMerged(target,c));return;}
    if(node.matches('.mr-paragraph')){prev.append(...node.childNodes);return;}
    if(node.matches('.mr-table-scroll')){prev.querySelector('tbody').append(...node.querySelector('tbody').children);return;}
   } parent.append(node);
  }
  const sheet=document.createElement('section');sheet.className='mr-page td-study-sheet';sheet.setAttribute('aria-label',pageTitle);
  const content=document.createElement('div');content.className='mr-page-content';sheet.append(content);
  const mast=document.createElement('header');mast.className='td-masthead';mast.innerHTML='<div class="td-kicker">ENSIMAG · 1A · BACO</div><h1 class="td-document-title">'+pageTitle+'</h1><p class="td-subtitle">'+(key==='cours'?'Bases d’analyse convexe et optimisation':'Rappels de cours et exercices corrigés')+'</p>';content.append(mast);
  if(expected){const toolbar=document.createElement('div');toolbar.id='td-study-controls';content.append(toolbar);}
  const toc=document.createElement('div');toc.className='td-contents';toc.append(tocTitle);
  const tocNav=document.createElement('nav');tocNav.className='mr-toc';tocNav.setAttribute('aria-label','Sommaire');
  const grid=document.createElement('div');grid.className='mr-toc-columns';
  let cut=Math.ceil(rows.length/2);const groupRows=rows.map((row,i)=>row.classList.contains('mr-toc-chapter')||row.classList.contains('mr-toc-level-2')?i:-1).filter(i=>i>0);
  if(groupRows.length)cut=groupRows.reduce((a,b)=>Math.abs(a-rows.length/2)<Math.abs(b-rows.length/2)?a:b);
  for(const list of [rows.slice(0,cut),rows.slice(cut)]){const col=document.createElement('div');col.className='mr-toc-column';list.forEach(r=>col.append(r));grid.append(col);}
  tocNav.append(grid);toc.append(tocNav);content.append(toc);for(const node of body)appendMerged(content,node);
  main.replaceChildren(sheet);main.id='main';main.setAttribute('tabindex','-1');
  for(const figure of main.querySelectorAll('.mr-kit-image')){figure.style.setProperty('--baco-figure-width',figure.style.width||'560px');figure.tabIndex=0;figure.setAttribute('aria-label',figure.querySelector('img').alt);figure.setAttribute('aria-description','La figure peut défiler horizontalement sur un petit écran.');}
  const beforeProofText=content.textContent;
  const proofs=[...main.querySelectorAll('.mr-proof[id^="correction-"]')];const assertLength=proofs.length;
  if(assertLength!==expected)throw Error('Expected '+expected+' merged corrections, got '+assertLength);
  for(const old of proofs){const box=document.createElement('section');box.className='td-correction';box.id=old.id;box.dataset.open='false';box.setAttribute('aria-label',old.querySelector('.mr-callout-caption').textContent);const control=document.createElement('div');control.className='td-correction-control';const sol=old.querySelector('.mr-callout-content');sol.className='td-solution';sol.id=old.id+'-content';sol.hidden=true;box.append(control,sol);old.replaceWith(box);}
  document.body.insertAdjacentHTML('afterbegin',nav);
  const style=document.createElement('style');style.id='baco-study-style';style.textContent=css;document.head.append(style);
  document.title=pageTitle+' | BACO';document.documentElement.lang='fr';
  document.querySelectorAll('[data-mr-copy-status]').forEach(e=>e.remove());document.documentElement.removeAttribute('data-td-ready');document.documentElement.removeAttribute('data-mathreact-ready');
  return {corrections:proofs.length,toc:rows.length,formulas:[...document.querySelectorAll('[data-latex]')].map(e=>e.dataset.latex),images:[...document.querySelectorAll('.mr-kit-image img')].map(e=>e.src),paragraphs:[...document.querySelectorAll('.mr-paragraph')].map(e=>e.textContent).join('').replace(/\s/g,'')};
 },{css,nav,pageTitle,key,expected});
 assert.deepEqual(report.formulas,baseline.formulas,'Formula content and order must survive study conversion');assert.deepEqual(report.images,baseline.images);assert.equal(report.paragraphs,baseline.paragraphs,'All paragraph text must survive conversion');
 let client='document.documentElement.dataset.tdReady="true";';
 if(expected)client=esbuild.buildSync({entryPoints:[path.join(siteRoot,'src/study.jsx')],nodePaths:[path.join(runtime,'node_modules')],bundle:true,write:false,minify:true,platform:'browser',format:'iife',define:{'process.env.NODE_ENV':'"production"'}}).outputFiles[0].text;
 const serialized=await page.content(),pos=serialized.lastIndexOf('</body>');if(pos<0)throw Error('Missing body');
 const html=serialized.slice(0,pos)+'<script>'+client.replaceAll('</script','<\\/script')+'</script>'+serialized.slice(pos);
 const sha=value=>crypto.createHash('sha256').update(value).digest('hex');
 fs.writeFileSync(output,html);fs.writeFileSync(output+'.integration.json',JSON.stringify({source:key,sourceSHA256:sha(fs.readFileSync(path.join(root,'content',key+'.json'))),sourceHTMLSHA256:sha(fs.readFileSync(input)),htmlSHA256:sha(html),corrections:expected,formulasPreserved:report.formulas.length,figuresPreserved:report.images.length,paragraphsPreserved:true,tocEntries:report.toc,canonicalComponentsPreserved:true},null,2));
 console.log(JSON.stringify({output,corrections:expected,formulas:report.formulas.length}));
 }finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
