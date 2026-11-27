// Real same-origin HTTP acceptance of the delivered app, using a temporary DB.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createRequire}=require('node:module');
const root=path.resolve(__dirname,'..'),runtime=process.env.MATHREACT_RUNTIME;
if(!runtime)throw Error('MATHREACT_RUNTIME required');
const req=createRequire(path.join(runtime,'package.json')),{chromium}=req('playwright');
const origin=process.env.BACO_TEST_ORIGIN||'http://127.0.0.1:18765';
const pages=['index','cours','td1','td2','td3','td4','td5','flashcards','revision'];
const questions=JSON.parse(fs.readFileSync(path.join(root,'content/learning/questions.json'),'utf8')).questions.filter(q=>q.status==='active');
const out=path.resolve(process.env.BACO_BROWSER_OUTPUT_DIR||path.join(root,'quality/v2.1/legacy-browser'));fs.mkdirSync(out,{recursive:true});
const wait=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),chromiumSandbox:process.env.BACO_BROWSER_NO_SANDBOX!=='1',...(process.env.BACO_BROWSER_NO_SANDBOX==='1'?{args:['--no-sandbox']}:{})});
 const reports=[],errors=[],external=[];
 async function context(){const c=await browser.newContext();await c.addInitScript(()=>{window.__copies=[];Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>window.__copies.push(t)},configurable:true});});return c;}
 function watch(p){p.on('pageerror',e=>errors.push(String(e)));p.on('request',r=>{if(/^https?:/.test(r.url())&&!r.url().startsWith(origin+'/'))external.push(r.url());});}
 async function open(c,key){const p=await c.newPage();watch(p);await p.goto(origin+'/'+key+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>document.documentElement.dataset.learningReady==='true');return p;}
 try{
  const c=await context();
  for(const key of pages){
   const p=await open(c,key);const report={page:key,checks:[],layouts:[]};
   assert.deepEqual(await p.locator('.site-nav a').evaluateAll(ns=>ns.map(n=>n.getAttribute('href'))),pages.map(x=>x+'.html'));
   assert.equal(await p.locator('.site-nav a[aria-current=page]').getAttribute('href'),key+'.html');
   assert.equal(await p.locator('main').count(),1);
   const duplicate=await p.locator('[id]').evaluateAll(ns=>ns.map(n=>n.id).filter((x,i,a)=>a.indexOf(x)!==i));assert.deepEqual(duplicate,[]);
   if(/^td/.test(key)){
    await p.waitForFunction(()=>[...document.querySelectorAll('.question-mark')].length>0&&[...document.querySelectorAll('.question-mark')].every(n=>!n.disabled));
    const expected=questions.filter(q=>q.td===key).length;assert.equal(await p.locator('.question-mark').count(),expected);
    assert.equal(await p.locator('.prerequisite-tree[open]').count(),0);assert.equal(await p.locator('.prerequisite-tree').count(),1);
    await p.waitForFunction(()=>document.documentElement.dataset.questionsReady==='true');
    const count=expected;assert.equal(await p.locator('.rs1-question-toggle').count(),count);
    assert.equal(await p.locator('details.rs1-correction').count(),count);
    assert.equal(await p.locator('details.rs1-correction[open]').count(),0);
    // The supplied desktop kit reveals its chevron on row hover. Move the real pointer first.
    for(let i=0;i<count;i++){const t=p.locator('.rs1-question-toggle').nth(i);await p.locator('.rs1-question-row').nth(i).hover();await t.click();assert.equal(await t.getAttribute('aria-expanded'),'true');assert.equal(await p.locator('details.rs1-correction[open]').count(),1);await t.click();assert.equal(await t.getAttribute('aria-expanded'),'false');assert.equal(await p.locator('details.rs1-correction[open]').count(),0);}
    const first=p.locator('.rs1-question-toggle').first();await first.focus();await p.keyboard.press('Enter');assert.equal(await first.getAttribute('aria-expanded'),'true');assert.equal(await p.locator('details.rs1-correction[open]').count(),1);await p.keyboard.press('Space');assert.equal(await first.getAttribute('aria-expanded'),'false');assert.equal(await p.locator('details.rs1-correction[open]').count(),0);
    await p.locator('.td-all').click();assert.equal(await p.locator('details.rs1-correction[open]').count(),count);await p.locator('.td-all').click();assert.equal(await p.locator('details.rs1-correction[open]').count(),0);
    const bold=await p.locator('.mr-paragraph strong').evaluateAll(ns=>ns.filter(n=>/^\([0-9a-z]+\)$/.test(n.textContent.trim())).every(n=>parseInt(getComputedStyle(n).fontWeight)>=600));assert.equal(bold,true);
    // Every real button uses the actual React handler and HTTP transaction.
    for(const status of ['green','orange','red','none']){
     await p.locator('.question-mark').evaluateAll(ns=>ns.forEach(n=>n.click()));
     await p.waitForFunction(s=>[...document.querySelectorAll('.question-mark')].every(n=>n.dataset.status===s&&n.getAttribute('aria-busy')!=='true'),status,{timeout:45000});
     assert.equal(await p.locator('details.rs1-correction[open]').count(),0,'Mark-dot clicks must not open any correction');
     assert.equal(await p.locator('.rs1-question-toggle[aria-expanded="true"]').count(),0,'Mark-dot clicks must not change disclosure controls');
    }
    report.mark_cycles=expected;report.corrections=count;report.mark_disclosure_independence=true;
   }
   if(['flashcards','revision'].includes(key)){
    await p.waitForFunction(()=>document.querySelector('.review-unit,.review-empty'));
    assert.equal(await p.locator('.review-grade').count(),0);assert.equal(await p.locator('.review-sources:visible').count(),0);
    if(await p.locator('.review-unit').count()){assert.equal(await p.locator('.review-back').count(),0);await p.locator('.td-toggle').click();await p.waitForFunction(()=>document.querySelector('.td-toggle')?.getAttribute('aria-expanded')==='true');assert.equal(await p.locator('.td-toggle').getAttribute('aria-expanded'),'true');}
   }
   const math=p.locator('[data-latex]:visible').first();if(await math.count()){await math.dblclick();assert.equal(await p.evaluate(()=>window.__copies.at(-1)),await math.getAttribute('data-latex'));report.copy_exact=true;}
   for(const width of [1100,390]){
    await p.setViewportSize({width,height:900});await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
    const measure=await p.evaluate(()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,mathErrors:document.querySelectorAll('merror,.MathJax_Error').length,images:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).length,paragraphOverflow:[...document.querySelectorAll('.mr-paragraph')].filter(n=>n.getClientRects().length&&n.scrollWidth>n.clientWidth+2).map(n=>n.textContent.slice(0,150))}));
    assert.ok(measure.scroll<=width+1,key+' global overflow '+JSON.stringify(measure));assert.equal(measure.mathErrors,0);assert.equal(measure.images,0);report.layouts.push(measure);
    await p.screenshot({path:path.join(out,key+'-'+width+'.png'),fullPage:false});
    if(/^td/.test(key)){await p.locator('.td-all').click();assert.equal(await p.locator('details.rs1-correction[open]').count(),questions.filter(q=>q.td===key).length);const opened=await p.evaluate(()=>document.documentElement.scrollWidth);assert.ok(opened<=width+1);await p.locator('.td-all').click();assert.equal(await p.locator('details.rs1-correction[open]').count(),0);}
   }
   report.status='passed';reports.push(report);console.log(JSON.stringify({page:key,status:report.status,marks:report.mark_cycles}));await p.close();
  }
  const p=await open(c,'td4');await p.waitForFunction(()=>document.querySelector('.question-mark:not(:disabled)'));
  const item='td4:e12:q4:c';const dot=p.locator('[data-question-id="'+item+'"]');assert.equal(await dot.count(),1);
  // A failed network write retains the committed state, then retries one UUID.
  let failed=false;await p.route('**/api/v1/exercises/**/mark',route=>{if(!failed){failed=true;return route.abort('failed');}return route.continue();});
  await dot.click();await p.locator('.learning-error button').waitFor();assert.equal(await dot.getAttribute('data-status'),'none');assert.equal(await p.locator('details.rs1-correction[open]').count(),0,'Failed mark write must not unfold a correction');await p.locator('.learning-error button').click();await p.waitForFunction(id=>document.querySelector('[data-question-id="'+id+'"]').dataset.status==='green',item);assert.equal(await p.locator('details.rs1-correction[open]').count(),0,'Retrying a mark must not unfold a correction');
  await p.unroute('**/api/v1/exercises/**/mark');
  const fresh=await context();const freshPage=await open(fresh,'td4');await freshPage.waitForFunction(id=>document.querySelector('[data-question-id="'+id+'"]').dataset.status==='green',item);
  // Stale tab is rejected and refreshed, not silently overwriting another save.
  await dot.click();await p.waitForFunction(id=>document.querySelector('[data-question-id="'+id+'"]').dataset.status==='orange',item);assert.equal(await p.locator('details.rs1-correction[open]').count(),0,'Persisted mark clicks must not unfold a correction');
  await freshPage.locator('[data-question-id="'+item+'"]').click();await freshPage.locator('.learning-error').waitFor();await freshPage.waitForFunction(id=>document.querySelector('[data-question-id="'+id+'"]').dataset.status==='orange',item);assert.equal(await freshPage.locator('details.rs1-correction[open]').count(),0,'Rejected stale mark clicks must not unfold a correction');
  const review=await open(c,'revision');await review.getByLabel('Type de séance').selectOption('practice');await review.locator('.review-unit').waitFor();assert.equal(await review.locator('.review-grade').count(),0);
  const exerciseId=await review.locator('.review-unit').getAttribute('data-item-id');await review.locator('.review-prompt-title').focus();await review.keyboard.press('Space');await review.locator('.review-grade').first().waitFor();
  await review.locator('.review-note-details summary').click();await review.getByLabel('Note sur la difficulté rencontrée, facultative').fill('<img src=x onerror=alert(1)> Test de note');await review.locator('.review-grade').last().click();await review.waitForFunction(()=>document.querySelector('.review-saved').textContent.includes('Réponse enregistrée'));
  const cardPage=await open(c,'flashcards');await cardPage.locator('.review-unit').waitFor();const firstCard=await cardPage.locator('.review-unit').getAttribute('data-item-id');await cardPage.locator('.review-prompt-title').focus();await cardPage.keyboard.press('Space');await cardPage.locator('.review-grade').first().waitFor();
  // Commit really succeeds, but the response is lost. Retrying the exact UUID
  // must reveal that same commit instead of scheduling a second attempt.
  const reviewPayloads=[];let loseResponse=true;
  await cardPage.route('**/api/v1/reviews',async route=>{reviewPayloads.push(route.request().postDataJSON());if(loseResponse){loseResponse=false;await route.fetch();await route.abort('failed');}else await route.continue();});
  await cardPage.keyboard.press('3');await cardPage.locator('.learning-error button').waitFor();assert.equal(await cardPage.locator('.td-toggle').isDisabled(),true);assert.equal(await cardPage.locator('.review-grade:enabled').count(),0);assert.equal(await cardPage.locator('.review-unit').getAttribute('data-item-id'),firstCard);
  await cardPage.locator('.learning-error button').click();await cardPage.waitForFunction(old=>document.querySelector('.review-unit')?.dataset.itemId!==old,firstCard);assert.equal(reviewPayloads.length,2);assert.deepEqual(reviewPayloads[0],reviewPayloads[1]);
  const cardHistory=await (await c.request.get(origin+'/api/v1/items/'+encodeURIComponent(firstCard)+'/history')).json();assert.equal(cardHistory.attempts.length,1);
  assert.equal(await cardPage.locator('.review-grade').count(),0);assert.equal(await cardPage.locator('.td-toggle').getAttribute('aria-expanded'),'false');
  assert.equal(await cardPage.evaluate(()=>localStorage.length),0);assert.equal(await cardPage.evaluate(()=>sessionStorage.length),0);assert.deepEqual(await cardPage.evaluate(()=>indexedDB.databases()),[]);
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
  fs.writeFileSync(path.join(out,'acceptance.json'),JSON.stringify({status:'passed',transport:'real HTTP',pages:reports,interactions:{failureRetry:true,lostCommittedResponseExactlyOnce:true,pendingRetryPreserved:true,freshBrowserProfilePersistence:true,staleTwoTabs:true,exerciseReview:exerciseId,cardReview:firstCard,keyboardRevealAndGrade:true,noBrowserProgress:true},errors,externalRequests:external},null,2));
  console.log('PASS real HTTP browser acceptance');await c.close();await fresh.close();
 }catch(e){fs.writeFileSync(path.join(out,'failure.json'),JSON.stringify({error:String(e),stack:e.stack,reports,errors,external},null,2));throw e;}
 finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
