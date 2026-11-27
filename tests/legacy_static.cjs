// Browser verification of the delivered, continuous BACO study pages.
const fs=require('fs'),path=require('path'),assert=require('assert/strict');
const {createRequire}=require('module');
const root=path.resolve(__dirname,'..');
const runtime=path.resolve(process.env.MATHREACT_RUNTIME||path.join(root,'runtime/MathReact'));
const site=path.resolve(process.env.BACO_SITE_DIR||(fs.existsSync(path.join(root,'site/assets'))?path.join(root,'site'):root));
const req=createRequire(path.join(runtime,'package.json'));
const {chromium}=req('playwright');
const names=process.argv.slice(2);
const pages=names.length?names:['index','cours','td1','td2','td3','td4','td5'];
const allPages=['index','cours','td1','td2','td3','td4','td5','flashcards','revision'];
const counts={index:0,cours:0,td1:6,td2:12,td3:17,td4:13,td5:4};
const audit=path.resolve(process.env.BACO_AUDIT_DIR||path.join(root,'quality/v2/legacy-static'));fs.mkdirSync(audit,{recursive:true});

(async()=>{
 const browser=await chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM||req('./authoring/browser.cjs').browserPath(),args:['--no-sandbox']});
 const reports=[];
 try{
  for(const key of pages){
   const page=await browser.newPage({viewport:{width:1100,height:900}}),errors=[],requests=[];
   page.setDefaultTimeout(20000);
   page.on('pageerror',e=>errors.push(String(e)));
   page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});
   await page.addInitScript(()=>{window.copies=[];Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>window.copies.push(t)},configurable:true});});
   if(process.env.BACO_IN_MEMORY==='1'){
    const html=fs.readFileSync(path.join(site,key+'.html'),'utf8');
    await page.setContent(html.replace(/<head(?:\s[^>]*)?>/i,m=>m+'<script>window.copies=[];Object.defineProperty(navigator,\'clipboard\',{value:{writeText:async t=>window.copies.push(t)},configurable:true});</script>'));
   }else await page.goto('file://'+path.join(site,key+'.html'));
   await page.evaluate(()=>document.fonts.ready);
   if(key!=='index')await page.waitForFunction(()=>document.documentElement.dataset.mathreactReady==='true'&&document.documentElement.dataset.tdReady==='true');
   const report={page:key,checks:[],layouts:[],errors};
   const basics=await page.evaluate(()=>({
    language:document.documentElement.lang,
    main:document.querySelectorAll('main').length,
    nav:[...document.querySelectorAll('.site-nav a')].map(a=>a.getAttribute('href')),
    current:[...document.querySelectorAll('.site-nav a[aria-current="page"]')].map(a=>a.getAttribute('href')),
    duplicateIds:[...document.querySelectorAll('[id]')].map(e=>e.id).filter((id,i,a)=>a.indexOf(id)!==i),
    missingFragments:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(id=>id&&!document.getElementById(decodeURIComponent(id))),
    brokenImages:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.alt),
    mathErrors:document.querySelectorAll('merror,.MathJax_Error').length,
    tocTitles:document.querySelectorAll('#sommaire').length,
    rejectedFooter:document.body.textContent.includes('Démonstration · exercices 1 à 3 du TD 1.'),
    documentTitles:document.querySelectorAll('.td-document-title').length,
    corrections:document.querySelectorAll('.td-correction').length,
    allClosed:[...document.querySelectorAll('.td-solution')].every(e=>e.hidden),
    labels:[...document.querySelectorAll('.mr-paragraph strong')].filter(e=>/^\([0-9a-z]+\)$/.test(e.textContent.trim())).map(e=>({text:e.textContent.trim(),weight:parseInt(getComputedStyle(e).fontWeight)})),
   }));
   assert.equal(basics.language,'fr');assert.equal(basics.main,1);assert.equal(basics.documentTitles,1);
   assert.deepEqual(basics.nav,allPages.map(k=>k+'.html'));assert.deepEqual(basics.current,[key+'.html']);
   for(const href of basics.nav)assert.ok(fs.statSync(path.join(site,href)).isFile());
   assert.deepEqual(basics.duplicateIds,[]);assert.deepEqual(basics.missingFragments,[]);assert.deepEqual(basics.brokenImages,[]);
   assert.equal(basics.mathErrors,0);assert.equal(basics.rejectedFooter,false);assert.equal(basics.corrections,counts[key]);assert.equal(basics.allClosed,true);
   assert.equal(basics.tocTitles,key==='index'?0:1);assert.ok(basics.labels.every(e=>e.weight>=600),'Question labels must remain bold');
   report.checks.push('French, semantic headings, nine nav targets, current page, unique IDs, resolved anchors, loaded images, no math errors, bold labels, corrections closed initially');
   report.questionLabels=basics.labels.length;
   async function state(){return await page.evaluate(()=>[...document.querySelectorAll('.td-solution')].map(e=>!e.hidden));}
   const toggles=page.locator('.td-toggle');
   for(let i=0;i<counts[key];i++){
    const button=toggles.nth(i);await button.click();
    await page.waitForFunction(j=>{const b=document.querySelectorAll('.td-toggle')[j];return b.getAttribute('aria-expanded')==='true';},i);
    const open=await state();assert.equal(open.filter(Boolean).length,1);assert.equal(open[i],true);
    const control=await button.getAttribute('aria-controls');assert.equal(await page.locator('#'+control).getAttribute('hidden'),null);
    await button.click();await page.waitForFunction(j=>document.querySelectorAll('.td-toggle')[j].getAttribute('aria-expanded')==='false',i);
   }
   if(counts[key]){
    await toggles.first().focus();await page.keyboard.press('Enter');await page.waitForFunction(()=>document.querySelector('.td-toggle').getAttribute('aria-expanded')==='true');
    await page.keyboard.press('Space');await page.waitForFunction(()=>document.querySelector('.td-toggle').getAttribute('aria-expanded')==='false');
    const all=page.locator('.td-all');await all.click();await page.waitForFunction(()=>[...document.querySelectorAll('.td-solution')].every(e=>!e.hidden));
    assert.ok((await state()).every(Boolean));assert.equal(await all.textContent(),'Tout masquer');
    await all.click();await page.waitForFunction(()=>[...document.querySelectorAll('.td-solution')].every(e=>e.hidden));
    assert.ok((await state()).every(v=>!v));assert.equal(await all.textContent(),'Tout afficher');
    report.checks.push('Every correction opens independently and closes; aria-controls/expanded; Enter and Space; show all and hide all');
   }
   if(key!=='index'){
    const eq=page.locator('.mr-equation[data-latex]').first();await eq.dblclick();
    const actual=await page.evaluate(()=>window.copies.at(-1));assert.equal(actual,await eq.getAttribute('data-latex'));
    report.checks.push('Formula double-click dispatches exact LaTeX to an instrumented clipboard');
   }
   for(const width of [1100,390]){
    await page.setViewportSize({width,height:900});
    for(const opened of counts[key]?[false,true]:[false]){
     if(counts[key]){const now=(await state()).every(Boolean);if(now!==opened){await page.locator('.td-all').click();await page.waitForFunction(v=>[...document.querySelectorAll('.td-solution')].every(e=>e.hidden!==v),opened);}}
     await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
     const layout=await page.evaluate(()=>({
      width:innerWidth,documentWidth:document.documentElement.scrollWidth,
      paragraphOverflow:[...document.querySelectorAll('.mr-paragraph')].filter(e=>e.getClientRects().length&&e.scrollWidth>e.clientWidth+2).map(e=>({text:e.textContent.slice(0,100),width:e.clientWidth,scroll:e.scrollWidth})),
      imageOverflow:[...document.querySelectorAll('.mr-kit-image')].filter(e=>e.getClientRects().length&&e.getBoundingClientRect().right>innerWidth+1).map(e=>e.id),
      formulaScale:[...document.querySelectorAll('.mr-equation .mr-latex-vector>svg')].filter(e=>e.getClientRects().length).map(e=>e.getBoundingClientRect().width/(e.width.baseVal.value||1)),
     }));
     report.layouts.push({opened,...layout});assert.ok(layout.documentWidth<=width+1,key+' global horizontal overflow '+JSON.stringify(layout));
     assert.deepEqual(layout.imageOverflow,[]);
     assert.ok(layout.formulaScale.every(r=>r>=0.99),'Displayed formulas must not shrink below intrinsic text size');
    }
   }
   if(counts[key]&&(await state()).some(Boolean)){await page.locator('.td-all').click();await page.waitForFunction(()=>[...document.querySelectorAll('.td-solution')].every(e=>e.hidden));}
   assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);report.checks.push('Desktop and mobile, closed and open states, no global overflow, no browser errors, zero network dependencies');
   report.navigationMode=process.env.BACO_IN_MEMORY==='1'?'in-memory HTML; static target checks':'file URL';report.status='passed';reports.push(report);fs.writeFileSync(path.join(audit,'browser-'+key+'.json'),JSON.stringify(report,null,2));
   console.log(JSON.stringify({page:key,status:'passed',corrections:counts[key],questionLabels:report.questionLabels,paragraphOverflows:report.layouts.reduce((n,l)=>n+l.paragraphOverflow.length,0)}));await page.close();
  }
  fs.writeFileSync(path.join(audit,'site-browser-last-run.json'),JSON.stringify({status:'passed',pages:reports.map(r=>r.page),reports},null,2));
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exit(1);});
