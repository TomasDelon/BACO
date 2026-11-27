#!/usr/bin/env node
'use strict';
// Run only through tests/run_browser.py with BACO_ADAPTIVE_UI=1.
// All persisted state belongs to the harness's fresh TemporaryDirectory.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createRequire}=require('node:module');
const ROOT=path.resolve(__dirname,'..');
const raw=process.env.BACO_TEST_ORIGIN;
assert.ok(raw&&process.env.BACO_ADAPTIVE_UI==='1','Use the isolated adaptive test harness.');
const origin=new URL(raw);
assert.equal(origin.protocol,'http:');assert.ok(['127.0.0.1','localhost'].includes(origin.hostname));
assert.ok(Number(origin.port)>=18700&&Number(origin.port)<=18799,'Dedicated187xx test port required.');
assert.ok(process.env.BACO_TEST_DATA_DIR?.includes('baco-browser-data-'),'Harness-owned temporary data required.');
const req=createRequire(path.join(process.env.MATHREACT_RUNTIME,'package.json'));
const {chromium}=req('playwright');
const bank=JSON.parse(fs.readFileSync(path.join(ROOT,'content/learning/paths.json')));
const activities=new Map(bank.activities.map(x=>[x.id,x]));
const output=path.resolve(process.env.BACO_ADAPTIVE_OUTPUT_DIR||path.join(ROOT,'quality/v2.1/adaptive-ui'));
fs.mkdirSync(output,{recursive:true});
const report={status:'running',origin:origin.origin,checks:[],screenshots:[],layouts:[],externalRequests:[],pageErrors:[],consoleErrors:[],expectedFailures:[]};
const pass=name=>{report.checks.push({name,status:'passed'});console.log('PASS '+name);};
let token,browser;
async function api(route,body,expected=200){
 const response=await fetch(origin.origin+route,{method:body?'POST':'GET',headers:body?{'Content-Type':'application/json','X-BACO-Token':token,Origin:origin.origin}:{},body:body?JSON.stringify(body):undefined});
 const value=await response.json();assert.equal(response.status,expected,route+' '+JSON.stringify(value));return value;
}
async function ready(page){await page.waitForFunction(()=>document.documentElement.dataset.learningReady==='true'&&document.getElementById('baco-review')?.getAttribute('aria-busy')!=='true');await page.evaluate(()=>document.fonts.ready);}
async function session(page){const sid=await page.locator('#baco-review').getAttribute('data-session-id');assert.ok(sid);return api('/api/v1/study/sessions/'+sid);}
async function navigate(page,query){await page.goto(origin.origin+'/flashcards.html?'+query);await ready(page);return session(page);}
async function changed(page,previous){await page.waitForFunction(({id,index})=>{const r=document.querySelector('.review-unit');return !r||r.dataset.itemId!==id||document.querySelector('.review-session-count')?.textContent.split('/')[0]!==String(index);},{id:previous.current?.id,index:previous.index});await ready(page);return session(page);}
async function reveal(page){await page.locator('.review-reveal').click();await page.locator('.review-ratings button').first().waitFor();await ready(page);return session(page);}
async function currentGrade(page,rating){
 const s=await session(page),item=s.current;
 if(!item.revealed)await reveal(page);
 const selector=item.kind==='worked'||(item.checked&&!item.checked.correct)?'.review-ratings button':item.type==='card'?'.grade-'+(rating||3):'.grade-'+(rating||'green');
 await page.locator(selector).click();return changed(page,s);
}
async function answerExact(page){
 let s=await session(page),item=s.current,source=activities.get(item.id);
 if(item.answer_format&&!item.revealed){
  const spec=source.answer_spec;
  if(spec.kind==='number')for(let i=0;i<spec.values.length;i++)await page.locator('.study-number-input').nth(i).fill(String(spec.values[i]));
  else await page.locator('.study-choice input[value="'+spec.correct+'"]').check();
  await page.locator('.study-check').click();await page.locator('.study-checked').waitFor();await ready(page);
 }else if(!item.revealed)await reveal(page);
 return currentGrade(page,item.type==='card'?3:'green');
}
async function reach(page,id){
 for(let i=0;i<12;i++){
  const s=await session(page);assert.ok(s.current,'Target must belong to module');
  if(s.current.id===id)return s;
  await answerExact(page);
 }
 throw Error('Target not reached '+id);
}
async function layout(page,name){
 for(const width of [1100,390]){
  await page.setViewportSize({width,height:900});await page.evaluate(()=>document.fonts.ready);
  const state=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,brokenImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length,mathErrors:document.querySelectorAll('merror,.MathJax_Error').length,overflow:document.querySelector('.review-unit')?.scrollWidth,root:document.querySelector('.review-unit')?.clientWidth}));
  report.layouts.push({name,...state});assert.ok(state.scrollWidth<=width+1,name+' global overflow');assert.equal(state.brokenImages,0,name+' broken image');assert.equal(state.mathErrors,0,name+' math error');
  const file=name+'-'+width+'.png';await page.screenshot({path:path.join(output,file),fullPage:false});report.screenshots.push(file);
 }
 await page.setViewportSize({width:1100,height:900});
}
(async()=>{
 try{
  const boot=await api('/api/v1/bootstrap');token=boot.mutation_token;
  assert.equal(boot.app_version,'2.1.0');assert.equal(boot.counts.card_due,0);assert.equal(boot.counts.exercise_due,0);
  const before=await api('/api/v1/study/analytics');assert.equal(before.practice_attempts,0);assert.equal(before.legacy_review_attempts,0);
  assert.equal((await api('/api/v1/study/overview')).active_session,null);
  pass('fresh-isolated-database-and-version');
  browser=await chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),args:process.env.BACO_BROWSER_NO_SANDBOX==='1'?['--no-sandbox']:[]});
  report.browser=browser.version();
  const context=await browser.newContext({viewport:{width:1100,height:900}});
  const attach=page=>{
   page.on('pageerror',e=>report.pageErrors.push(String(e)));
   page.on('console',m=>{if(m.type()==='error'&&!m.text().includes('net::ERR_FAILED')&&!m.text().includes('409 (CONFLICT)')&&!m.text().includes('404 (NOT FOUND)'))report.consoleErrors.push(m.text());});
   page.on('request',r=>{if(/^https?:/.test(r.url())&&new URL(r.url()).origin!==origin.origin)report.externalRequests.push(r.url());});
  };
  const page=await context.newPage();attach(page);
  await page.goto(origin.origin+'/index.html');await page.locator('.baco-pathway').waitFor();
  assert.equal(await page.locator('.baco-pathway').getAttribute('open'),null);
  await page.locator('.baco-pathway>summary').click();await page.locator('.pathway-row').last().waitFor();
  assert.equal(await page.locator('.pathway-row').count(),bank.modules.length);
  assert.equal((await api('/api/v1/study/analytics')).practice_attempts,0);
  await layout(page,'home-pathway');pass('optional-read-only-profile');

  let daily=await navigate(page,'session=day');
  assert.ok(daily.total<=12&&daily.total>0);
  const dailyId=daily.session_id;
  assert.equal(await page.locator('.review-back').count(),0);
  await page.reload();await ready(page);assert.equal((await session(page)).session_id,dailyId);
  for(let i=0;i<5&&(await session(page)).current?.kind!=='recall';i++)await answerExact(page);
  daily=await session(page);assert.equal(daily.current.kind,'recall');
  const front=await page.locator('.review-recall .mr-callout-heading').innerText();
  await page.evaluate(()=>window.__originalCallout=document.querySelector('.review-recall'));
  assert.equal(await page.locator('.review-recall .mr-callout-content').count(),0);
  await page.locator('.review-prompt-title').focus();await page.keyboard.press('Space');
  await page.locator('.review-ratings button').first().waitFor();await ready(page);
  assert.equal(await page.evaluate(()=>window.__originalCallout===document.querySelector('.review-recall')),true);
  assert.equal(await page.locator('.review-recall .mr-callout-heading').innerText(),front);
  assert.equal(await page.locator('.review-recall .mr-callout-content').count(),1);
  await layout(page,'daily-recall-expanded');
  await page.reload();await ready(page);assert.equal((await session(page)).current.revealed,true);
  const oldCount=(await api('/api/v1/study/analytics')).legacy_review_attempts;
  await page.locator('.review-prompt-title').focus();await page.keyboard.press('3');await changed(page,daily);
  assert.equal((await api('/api/v1/study/analytics')).legacy_review_attempts,oldCount+1);
  pass('daily-resume-callout-in-place-keyboard-and-persistence');

  const numeric=bank.activities.find(a=>a.kind==='independent'&&a.answer_spec?.kind==='number');assert.ok(numeric);
  await navigate(page,'session=practice&module='+encodeURIComponent(numeric.module_id));
  let study=await reach(page,numeric.id);
  // Earlier worked/guided steps may be viewed, but cannot grant independent credit.
  let overview=await api('/api/v1/study/overview');
  assert.equal(overview.modules.find(m=>m.id===numeric.module_id).evidence.independent_successes,0);
  assert.equal(await page.locator('.review-back').count(),0);
  const b=await context.newPage();attach(b);
  await navigate(b,'session=practice&module='+encodeURIComponent(numeric.module_id));
  await page.locator('.review-hint-button').first().click();await page.locator('.study-hints .review-hint').first().waitFor();await ready(page);
  await b.locator('.review-hint-button').first().click();await b.locator('.learning-error').waitFor();
  assert.match(await b.locator('.learning-error').innerText(),/autre onglet/);
  report.expectedFailures.push('409 stale session version from deliberate second tab');
  await b.locator('.learning-error button').click();await ready(b);
  assert.equal((await session(b)).current.hint_count,1);await b.close();
  await page.reload();await ready(page);assert.equal((await session(page)).current.hint_count,1);
  await layout(page,'practice-hint');
  for(let i=0;i<numeric.answer_spec.values.length;i++)await page.locator('.study-number-input').nth(i).fill(String(numeric.answer_spec.values[i]));
  await page.locator('.study-number-input').first().focus();await page.keyboard.press('Space');
  assert.equal((await session(page)).current.revealed,false,'Typing space in answer must not reveal');
  await page.locator('.study-check').click();await page.locator('.study-checked').waitFor();await ready(page);
  assert.match(await page.locator('.study-checked').innerText(),/exact/);
  study=await session(page);assert.equal(study.current.checked.correct,true);assert.equal(study.current.checked.assisted,true);
  if(numeric.verification_scope==='final-answer-only')assert.match(await page.locator('.study-checked').innerText(),/Valeurs/);
  await layout(page,'numeric-checked');
  const countBefore=(await api('/api/v1/study/analytics')).practice_attempts;
  const feedback=page.locator('.study-feedback');await feedback.locator('summary').click();
  await feedback.locator('textarea').fill('<script>window.unwanted=true</script> Indice à relire.');
  await feedback.locator('button').click();await page.locator('.study-feedback-saved').filter({hasText:'Enregistré.'}).waitFor();
  assert.equal((await api('/api/v1/study/analytics')).practice_attempts,countBefore);
  assert.equal(await page.evaluate(()=>!!window.unwanted),false);
  pass('progressive-hints-stale-tab-recovery-objective-scope-and-private-feedback');

  // Deliberately lose an acknowledgement after the server commits. The retry
  // must send the same UUID and must not create a second practice attempt.
  let lost=false;const sent=[];
  await page.route('**/api/v1/study/sessions/*/answer',async route=>{
   sent.push(JSON.parse(route.request().postData()));
   if(!lost){lost=true;await route.fetch();await route.abort('failed');}
   else await route.continue();
  });
  await page.locator('.grade-green').click();await page.locator('.learning-error').waitFor();
  assert.match(await page.locator('.learning-error').innerText(),/non confirmé/);
  assert.equal((await api('/api/v1/study/analytics')).practice_attempts,countBefore+1);
  await page.locator('.learning-error button').click();await changed(page,study);
  assert.equal(sent.length,2);assert.deepEqual(sent[0],sent[1]);
  assert.equal((await api('/api/v1/study/analytics')).practice_attempts,countBefore+1);
  await page.unroute('**/api/v1/study/sessions/*/answer');
  report.expectedFailures.push('Lost answer acknowledgement injected after commit, exact UUID retry');
  overview=await api('/api/v1/study/overview');assert.equal(overview.modules.find(m=>m.id===numeric.module_id).evidence.independent_successes,0);
  pass('assisted-answer-no-independent-credit-and-exactly-once-retry');

  const choice=bank.activities.find(a=>a.kind==='independent'&&a.answer_spec?.kind==='choice');assert.ok(choice);
  await navigate(page,'session=practice&module='+encodeURIComponent(choice.module_id));await reach(page,choice.id);
  await page.locator('.study-choice input[value="'+choice.answer_spec.correct+'"]').check();
  await page.locator('.study-check').click();await page.locator('.study-checked').waitFor();await ready(page);
  const checked=await session(page);assert.equal(checked.current.checked.correct,true);
  await layout(page,'choice-checked');await currentGrade(page,'green');pass('choice-check-and-independent-self-rating');

  await navigate(page,'session=diagnostic');assert.ok((await session(page)).total<=10);await layout(page,'diagnostic-front');
  await navigate(page,'session=cumulative');assert.ok((await session(page)).total<=8);assert.ok((await session(page)).total>0);await layout(page,'cumulative-front');
  pass('diagnostic-and-cumulative-use-real-authored-bank');
  const storage=await page.evaluate(async()=>({local:localStorage.length,session:sessionStorage.length,cookies:document.cookie,indexed:typeof indexedDB.databases==='function'?(await indexedDB.databases()).length:0}));
  assert.deepEqual(storage,{local:0,session:0,cookies:'',indexed:0});pass('no-browser-progress-storage');
  assert.deepEqual(report.externalRequests,[]);assert.deepEqual(report.pageErrors,[]);assert.deepEqual(report.consoleErrors,[]);
  pass('offline-no-runtime-errors-and-mobile-desktop-layout');
  report.status='passed';report.after=await api('/api/v1/study/analytics');
 }catch(error){report.status='failed';report.error=String(error.stack||error);throw error;}
 finally{fs.writeFileSync(path.join(output,'result.json'),JSON.stringify(report,null,2));if(browser)await browser.close();}
})().catch(e=>{console.error(e);process.exit(1)});
