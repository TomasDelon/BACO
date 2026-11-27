const fs=require('fs'),path=require('path'),assert=require('assert/strict');
const {createRequire}=require('module'),req=createRequire(path.join(process.env.MATHREACT_RUNTIME,'package.json'));
const {chromium}=req('playwright');const origin=process.env.BACO_TEST_ORIGIN;
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.MATHREACT_CHROMIUM,args:['--no-sandbox']});
 try{
 const page=await browser.newPage({viewport:{width:1100,height:900}}),errors=[];page.on('pageerror',e=>errors.push(String(e)));
 await page.goto(origin+'/td4.html');await page.waitForFunction(()=>document.querySelectorAll('.question-mark:not(:disabled)').length===6);
 const mark=page.locator('[data-question-id="td4:e12:q4:c"]');
 for(const color of ['green','orange','red','none','green']){await mark.click();await page.waitForFunction(v=>document.querySelector('[data-question-id="td4:e12:q4:c"]').dataset.status===v,color);}
 await page.reload();await page.waitForFunction(()=>document.querySelector('[data-question-id="td4:e12:q4:c"]').dataset.status==='green');
 await page.goto(origin+'/revision.html');await page.getByLabel('Type de séance').selectOption('practice');await page.locator('.review-front .mr-paragraph').first().waitFor();assert.equal(await page.locator('.review-grade').count(),0);
 await page.locator('.td-toggle').click();await page.locator('.review-grade').first().waitFor();
 await page.screenshot({path:'quality/v2/vertical-desktop.png',fullPage:true});await page.setViewportSize({width:390,height:900});await page.screenshot({path:'quality/v2/vertical-mobile.png',fullPage:true});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 await page.locator('.review-grade').last().click();await page.waitForFunction(()=>document.querySelector('.review-saved')?.textContent.includes('Réponse enregistrée'));
 await page.goto(origin+'/flashcards.html');await page.locator('.review-front .mr-callout-heading').first().waitFor();await page.locator('.review-prompt-title').focus();await page.keyboard.press('Space');await page.locator('.review-grade').first().waitFor();await page.keyboard.press('3');await page.waitForFunction(()=>document.querySelector('.review-saved')?.textContent.includes('Réponse enregistrée'));assert.equal(await page.locator('.review-grade').count(),0);
 await page.goto(origin+'/flashcards.html?item=understanding:norm-comparison');await page.waitForFunction(()=>document.querySelector('.review-unit')?.dataset.itemId==='understanding:norm-comparison');await page.locator('.review-front .mr-paragraph').first().waitFor();await page.locator('.td-toggle').click();await page.locator('.review-grade').first().waitFor();
 assert.deepEqual(errors,[]);fs.writeFileSync('quality/v2/vertical-slice.json',JSON.stringify({status:'passed',transport:'actual HTTP',item:'td4:e12:q4:c',checks:['5 mark transitions','reload persistence','exercise front/back','mobile overflow','exercise grade','recall front/back','keyboard grade','next correction closed','understanding direct selection'],errors},null,2));console.log('PASS actual HTTP vertical slice');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
