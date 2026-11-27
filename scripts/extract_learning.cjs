// Extract only from genuine, published MathReact output. JSON remains the source.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createRequire}=require('node:module');
const [runtime,manifestPath]=process.argv.slice(2),root=path.resolve(__dirname,'..');
const req=createRequire(path.join(path.resolve(runtime),'package.json'));
const {chromium}=req('playwright');
(async()=>{
 const manifest=JSON.parse(fs.readFileSync(manifestPath,'utf8')),out={},reports=[];
 const browser=await chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),args:['--no-sandbox']});
 try{
  for(const batch of manifest.batches){
   const receipt=JSON.parse(fs.readFileSync(batch.receipt,'utf8'));assert.equal(receipt.status,'complete');assert.equal(receipt.htmlValidated,true);
   const page=await browser.newPage();await page.goto('file://'+batch.path);await page.evaluate(()=>document.fonts.ready);
   const fragments=await page.evaluate(entries=>{
    function appendMerged(parent,node){const prev=parent.lastElementChild;if(node.dataset.continuation==='true'&&prev&&node.dataset.sourceLocation&&node.dataset.sourceLocation===prev.dataset.sourceLocation){if(node.matches('.mr-callout,.mr-prose-note')){const sel=node.matches('.mr-callout')?'.mr-callout-content':'.mr-prose-content';for(const c of [...node.querySelector(sel).children])appendMerged(prev.querySelector(sel),c);return;}if(node.matches('.mr-paragraph')){prev.append(...node.childNodes);return;}if(node.matches('.mr-table-scroll')){prev.querySelector('tbody').append(...node.querySelector('tbody').children);return;}}parent.append(node);}
    const holder=document.createElement('div');for(const n of [...document.querySelectorAll('.mr-page-content')].flatMap(p=>[...p.children]).filter(n=>!n.matches('.mr-toc')&&n.id!=='sommaire'))appendMerged(holder,n);
    return entries.map(entry=>{const box=holder.querySelector('#'+entry.fragment_id);if(!box)throw Error('Missing fragment '+entry.fragment_id);const content=box.querySelector(':scope>.mr-callout-content');if(!content)throw Error('Missing canonical content');content.querySelectorAll('[data-mr-copy-status]').forEach(x=>x.remove());const html=content.innerHTML;if(!html.trim())throw Error('Empty fragment');if(content.querySelector('script,iframe,object,embed'))throw Error('Active fragment rejected');return {id:entry.item_id,side:entry.side,html,math:[...content.querySelectorAll('[data-latex]')].map(x=>x.dataset.latex),images:[...content.querySelectorAll('img')].map(x=>x.src),paragraphs:content.querySelectorAll('.mr-paragraph').length};});
   },batch.entries);
   for(let i=0;i<fragments.length;i++){const f=fragments[i],entry=batch.entries[i];out[f.id]??={source_links:entry.source_links};out[f.id][f.side+'_html']=f.html;out[f.id][f.side+'_source_digest']=entry.source_digest;reports.push({item_id:f.id,side:f.side,source_digest:entry.source_digest,math_count:f.math.length,image_count:f.images.length,paragraphs:f.paragraphs,publisher_receipt:path.basename(batch.receipt)});}
   await page.close();
  }
  for(const [id,item] of Object.entries(out)){assert.ok(item.front_html&&item.back_html,id+' needs both sides');}
  fs.mkdirSync(path.join(root,'assets/learning'),{recursive:true});fs.writeFileSync(path.join(root,'assets/learning/fragments.json'),JSON.stringify(out));
  fs.mkdirSync(path.join(root,'quality/v2'),{recursive:true});fs.writeFileSync(path.join(root,'quality/v2/fragment-rendering.json'),JSON.stringify({status:'passed',engine:'MathReact Studio 1.3.0 / renderer 0.7.1',items:Object.keys(out).length,fragments:reports},null,2));
  console.log(JSON.stringify({compiled_items:Object.keys(out).length,fragments:reports.length}));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
