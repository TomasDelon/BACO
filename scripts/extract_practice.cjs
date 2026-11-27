// Extract only HTML produced and verified by the genuine MathReact publisher.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createRequire}=require('node:module');
const [runtime,manifestPath]=process.argv.slice(2),root=path.resolve(__dirname,'..');
const req=createRequire(path.join(path.resolve(runtime),'package.json'));
const {chromium}=req('playwright');
(async()=>{
 const manifest=JSON.parse(fs.readFileSync(manifestPath,'utf8')),items={},tdHints={},tdDigests={},reports=[];
 const browser=await chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),args:process.env.BACO_BUILD_NO_SANDBOX==='1'?['--no-sandbox']:[]});
 try{
  for(const batch of manifest.batches){
   const receipt=JSON.parse(fs.readFileSync(batch.receipt,'utf8'));assert.equal(receipt.status,'complete');assert.equal(receipt.htmlValidated,true);
   const page=await browser.newPage();await page.goto('file://'+batch.path);await page.evaluate(()=>document.fonts.ready);
   const fragments=await page.evaluate(entries=>{
    function appendMerged(parent,node){
     const prev=parent.lastElementChild;
     if(node.dataset.continuation==='true'&&prev&&node.dataset.sourceLocation&&node.dataset.sourceLocation===prev.dataset.sourceLocation){
      if(node.matches('.mr-callout,.mr-prose-note')){const sel=node.matches('.mr-callout')?'.mr-callout-content':'.mr-prose-content';for(const c of [...node.querySelector(sel).children])appendMerged(prev.querySelector(sel),c);return;}
      if(node.matches('.mr-paragraph')){prev.append(...node.childNodes);return;}
      if(node.matches('.mr-table-scroll')){prev.querySelector('tbody').append(...node.querySelector('tbody').children);return;}
     }parent.append(node);
    }
    const holder=document.createElement('div');
    for(const node of [...document.querySelectorAll('.mr-page-content')].flatMap(p=>[...p.children]).filter(n=>!n.matches('.mr-toc')&&n.id!=='sommaire'))appendMerged(holder,node);
    return entries.map(entry=>{
     const box=holder.querySelector('#'+entry.fragment_id);if(!box)throw Error('Missing '+entry.fragment_id);
     const content=box.querySelector(':scope>.mr-callout-content');if(!content)throw Error('Missing canonical content');
     content.querySelectorAll('[data-mr-copy-status]').forEach(n=>n.remove());
     if(!content.innerHTML.trim()||content.querySelector('script,iframe,object,embed'))throw Error('Invalid fragment');
     return {html:content.innerHTML,math_count:content.querySelectorAll('[data-latex]').length,image_count:content.querySelectorAll('img').length};
    });
   },batch.entries);
   fragments.forEach((fragment,i)=>{
    const e=batch.entries[i];
    if(e.field==='td_hint'){tdHints[e.item_id]??=[];tdHints[e.item_id][e.index]=fragment.html;tdDigests[e.item_id]??=[];tdDigests[e.item_id][e.index]=e.source_digest;}
    else{
     const item=items[e.item_id]??={hint_html:[],options:[]};
     if(e.field==='front'||e.field==='back')item[e.field+'_html']=fragment.html;
     else if(e.field==='hint')item.hint_html[e.index]=fragment.html;
     else if(e.field==='option')item.options[e.index]={id:e.option_id,html:fragment.html};
     item.source_digests??={};item.source_digests[e.field+'/'+e.index]=e.source_digest;
    }
    reports.push({...e,...fragment,html:undefined,publisher_receipt:path.basename(batch.receipt)});
   });
   await page.close();
  }
  for(const activity of manifest.activities){
   const item=items[activity.id];assert.ok(item?.front_html&&item?.back_html,activity.id);
   assert.equal(item.hint_html.length,activity.hints?.length||0);
   item.source_links=[];
   for(const ref of activity.source_refs||[]){
    let href,label;
    if(typeof ref==='string'){const [p,...a]=ref.split(':');if(/^(cours|td[1-5])$/.test(p)){href=p+'.html#'+a.join(':');label=p==='cours'?'Cours':p.toUpperCase();}}
    else{const p=path.basename(ref.path||ref.json_path||'','.json');const anchor=ref.block_id||ref.anchor;href=ref.href||(anchor?p+'.html#'+anchor:null);label=ref.label||(p==='cours'?'Cours':p.toUpperCase());}
    if(href&&/^(cours|td[1-5])\.html(#[A-Za-z0-9_.:-]+)?$/.test(href)&&!item.source_links.some(l=>l.href===href))item.source_links.push({href,label});
   }
  }
  assert.equal(Object.keys(tdHints).length,manifest.td_hint_count);
  for(const [id,hints]of Object.entries(tdHints))assert.ok(hints.length===3&&hints.every(Boolean),id);
  const folder=path.join(root,'assets/learning');fs.mkdirSync(folder,{recursive:true});
  // Commit each complete artifact only after every compilation/extraction passes.
  for(const [name,data]of [['practice-fragments.json',items],['hints-fragments.json',{items:tdHints,source_digests:tdDigests}]]){
   const target=path.join(folder,name),tmp=target+'.candidate';fs.writeFileSync(tmp,JSON.stringify(data));fs.renameSync(tmp,target);
  }
  fs.mkdirSync(path.join(root,'quality/v2.1'),{recursive:true});
  fs.writeFileSync(path.join(root,'quality/v2.1/practice-rendering.json'),JSON.stringify({status:'passed',engine:'MathReact Studio 1.3.0 / renderer 0.7.1',practice_items:Object.keys(items).length,td_hint_sets:Object.keys(tdHints).length,fragments:reports},null,2));
  console.log(JSON.stringify({compiled_activities:Object.keys(items).length,td_hint_sets:Object.keys(tdHints).length,fragments:reports.length}));
 }finally{await browser.close()}
})().catch(error=>{console.error(error);process.exit(1)});
