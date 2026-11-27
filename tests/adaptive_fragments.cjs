#!/usr/bin/env node
'use strict';
// Exhaustive actual-browser layout gate for authored practice and TD hints.
// It reads only shipped content/fragments. No attempts are submitted.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createRequire}=require('node:module');
const root=path.resolve(__dirname,'..');
assert.equal(process.env.BACO_ADAPTIVE_UI,'1','Use the fresh adaptive harness.');
assert.ok(process.env.BACO_TEST_DATA_DIR?.includes('baco-browser-data-'));
const origin=new URL(process.env.BACO_TEST_ORIGIN);
assert.ok(origin.protocol==='http:'&&['127.0.0.1','localhost'].includes(origin.hostname)&&Number(origin.port)>=18700&&Number(origin.port)<=18799);
const req=createRequire(path.join(process.env.MATHREACT_RUNTIME,'package.json'));
const paths=JSON.parse(fs.readFileSync(path.join(root,'content/learning/paths.json')));
let fragments=JSON.parse(fs.readFileSync(path.join(root,'assets/learning/practice-fragments.json')));fragments=fragments.items||fragments;
let tdHints=JSON.parse(fs.readFileSync(path.join(root,'assets/learning/hints-fragments.json')));tdHints=tdHints.items||tdHints;
const corpus=[];
for(const activity of paths.activities){
 const item=fragments[activity.id];assert.ok(item,activity.id);
 corpus.push({id:activity.id,side:'front',html:item.front_html},{id:activity.id,side:'back',html:item.back_html});
 for(const [index,html]of(item.hint_html||[]).entries())corpus.push({id:activity.id,side:'hint-'+(index+1),html});
 for(const option of item.options||[])corpus.push({id:activity.id,side:'option-'+option.id,html:option.html});
}
for(const[id,hints]of Object.entries(tdHints))for(const[index,html]of hints.entries())corpus.push({id,side:'td-hint-'+(index+1),html});
const output=path.resolve(process.env.BACO_ADAPTIVE_OUTPUT_DIR||path.join(root,'quality/v2.1/adaptive-fragments'));fs.mkdirSync(output,{recursive:true});
const report={status:'running',activities:paths.activities.length,tdHintUnits:Object.keys(tdHints).length,fragments:corpus.length,widths:[1100,390],checks:[],failures:[],pageErrors:[],externalRequests:[]};
let browser;
(async()=>{
 try{
  browser=await req('playwright').chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),args:process.env.BACO_BROWSER_NO_SANDBOX==='1'?['--no-sandbox']:[]});
  report.browser=browser.version();const page=await browser.newPage({viewport:{width:1100,height:900}});
  page.on('pageerror',e=>report.pageErrors.push(String(e)));
  page.on('request',r=>{if(/^https?:/.test(r.url())&&new URL(r.url()).origin!==origin.origin)report.externalRequests.push(r.url());});
  await page.goto(origin.origin+'/flashcards.html');await page.locator('.review-unit').waitFor();await page.evaluate(()=>document.fonts.ready);
  await page.evaluate(items=>{
   const root=document.getElementById('baco-review');root.replaceChildren();
   const panel=document.createElement('section');panel.className='review-panel';
   const body=document.createElement('div');body.className='review-session-body';
   const host=document.createElement('article');host.className='review-unit';host.id='adaptive-fragment-host';
   body.append(host);panel.append(body);root.append(panel);window.__adaptiveRenderCorpus=items;
  },corpus);
  for(const width of report.widths){
   await page.setViewportSize({width,height:900});
   const inspected=await page.evaluate(async()=>{
    const host=document.getElementById('adaptive-fragment-host'),records=[];
    for(const item of window.__adaptiveRenderCorpus){
     const div=document.createElement('div');div.className=item.side==='front'?'review-front':item.side.startsWith('hint')||item.side.startsWith('td-hint')?'review-hint':'review-back';
     div.innerHTML=item.html;host.replaceChildren(div);
     await Promise.all([...host.querySelectorAll('img')].map(i=>i.complete?Promise.resolve():new Promise(resolve=>{i.onload=resolve;i.onerror=resolve;setTimeout(resolve,5000);})));await new Promise(r=>requestAnimationFrame(r));
     const ids=[...host.querySelectorAll('[id]')].map(n=>n.id),duplicate=ids.filter((v,i)=>ids.indexOf(v)!==i);
     const vectorScales=[...host.querySelectorAll('.mr-equation .mr-latex-vector>svg')].map(e=>e.getBoundingClientRect().width/(e.width.baseVal.value||1));
     records.push({id:item.id,side:item.side,width:innerWidth,documentWidth:document.documentElement.scrollWidth,
      badImages:[...host.querySelectorAll('img')].filter(i=>!i.complete||!i.naturalWidth).length,
      mathErrors:host.querySelectorAll('merror,.MathJax_Error').length,duplicateIds:duplicate,
      minDisplayMathScale:vectorScales.length?Math.min(...vectorScales):1,formulas:host.querySelectorAll('[data-latex]').length});
    }
    return records;
   });
   report.checks.push(...inspected);
   const failures=inspected.filter(x=>x.documentWidth>x.width+1||x.badImages||x.mathErrors||x.duplicateIds.length||x.minDisplayMathScale<.99);
   report.failures.push(...failures);
   for(const failed of failures.slice(0,4)){
    const item=corpus.find(x=>x.id===failed.id&&x.side===failed.side);
    await page.evaluate(html=>document.getElementById('adaptive-fragment-host').innerHTML='<div class="review-back">'+html+'</div>',item.html);
    await page.screenshot({path:path.join(output,'failure-'+width+'-'+String(report.failures.indexOf(failed))+'.png'),fullPage:true});
   }
   console.log(`${failures.length?'FAIL':'PASS'} ${inspected.length} adaptive fragments at ${width}px`);
  }
  assert.deepEqual(report.failures,[],'Adaptive fragment layout failure');assert.deepEqual(report.pageErrors,[]);assert.deepEqual(report.externalRequests,[]);
  report.status='passed';report.renderChecks=report.checks.length;
 }catch(e){report.status='failed';report.error=String(e.stack||e);throw e;}
 finally{fs.writeFileSync(path.join(output,'result.json'),JSON.stringify(report,null,2));if(browser)await browser.close();}
})().catch(e=>{console.error(e);process.exit(1)});
