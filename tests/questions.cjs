'use strict';
/** Browser acceptance for the supplied question component in all five TDs.
 * Runs actual delivered file URLs, so these checks cannot write learning data.
 * MATHREACT_RUNTIME points at the supplied runtime containing Playwright.
 * MATHREACT_CHROMIUM points at an actual Chrome/Chromium executable.
 */
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const {createRequire}=require('node:module');
const ROOT=path.resolve(process.env.BACO_QUESTION_PROJECT||path.join(__dirname,'..'));
const requireRuntime=createRequire(path.join(process.env.MATHREACT_RUNTIME,'package.json'));
const {chromium}=requireRuntime('playwright');
const questions=JSON.parse(fs.readFileSync(path.join(ROOT,'content/learning/questions.json'),'utf8')).questions;
const OUTPUT=path.resolve(process.env.BACO_QUESTION_OUTPUT||path.join(ROOT,'quality/questions/browser'));
const SEL='.rs1-question-interaction-demo';

async function state(root,open){
  const button=root.locator('.rs1-question-toggle'),details=root.locator('details.rs1-correction');
  assert.equal(await button.getAttribute('aria-expanded'),String(open));
  assert.equal(await root.getAttribute('data-open'),String(open));
  assert.equal(await details.evaluate(n=>n.open),open);
  assert.equal(await root.locator('.rs1-solution').isVisible(),open);
  assert.equal(await button.getAttribute('aria-controls'),await details.getAttribute('id'));
  assert.match(await button.getAttribute('aria-label'),open?/^Masquer /:/^Afficher /);
}

async function widths(root){
  const row=await root.locator('.rs1-question-row').boundingBox();
  const answer=await root.locator('.rs1-solution').boundingBox();
  assert.ok(row&&answer);
  assert.ok(Math.abs(row.x-answer.x)<1&&Math.abs(row.width-answer.width)<1,JSON.stringify({row,answer}));
  const padding=await root.evaluate(n=>{
    const row=getComputedStyle(n.querySelector('.rs1-question-row'));
    const sol=getComputedStyle(n.querySelector('.rs1-solution'));
    return [row.paddingLeft,sol.paddingLeft,row.paddingRight,sol.paddingRight];
  });
  assert.equal(padding[0],padding[1]);assert.equal(padding[2],padding[3]);
}

async function noOverflow(page){
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),
    'Unexpected page-level horizontal overflow. Equations/figures must scroll locally.');
}

async function main(){
  fs.mkdirSync(OUTPUT,{recursive:true});
  const browser=await chromium.launch({
    executablePath:process.env.MATHREACT_CHROMIUM||requireRuntime('./authoring/browser.cjs').browserPath(),
    ...(process.env.BACO_QUESTION_NO_SANDBOX==='1'?{args:['--no-sandbox']}:{})
  });
  const reports=[],errors=[],requests=[];
  try{
    for(const mobile of [false,true]){
      const context=await browser.newContext({viewport:mobile?{width:390,height:844}:{width:1100,height:900},hasTouch:mobile,isMobile:mobile,deviceScaleFactor:1,reducedMotion:'reduce'});
      for(const td of ['td1','td2','td3','td4','td5']){
        const page=await context.newPage();
        page.on('pageerror',error=>errors.push({page:td,mobile,error:String(error)}));
        page.on('request',request=>{if(/^https?:/.test(request.url()))requests.push({page:td,url:request.url()});});
        await page.goto(pathToFileURL(path.join(ROOT,td+'.html')).href,{waitUntil:'load'});
        await page.waitForFunction(()=>document.documentElement.dataset.questionsReady==='true');
        await page.evaluate(()=>document.fonts.ready);
        const roots=page.locator(SEL),expected=questions.filter(q=>q.td===td&&q.status!=='retired');
        assert.equal(await roots.count(),expected.length);
        assert.equal(await page.locator('details.rs1-correction[open]').count(),0);
        assert.equal(await page.locator(`${SEL} summary[tabindex="-1"]`).count(),expected.length);
        assert.equal(await page.locator('.question-mark:not(:disabled)').count(),0,'file URLs must not persist progress');
        const beforeIds=await page.locator('[data-mark-slot]').evaluateAll(nodes=>nodes.map(n=>n.dataset.markSlot));
        assert.deepEqual(beforeIds,expected.map(q=>q.id));
        await noOverflow(page);
        for(let i=0;i<expected.length;i++){
          const root=roots.nth(i),button=root.locator('.rs1-question-toggle');
          assert.equal(await root.getAttribute('data-question-interaction'),expected[i].id);
          await root.scrollIntoViewIfNeeded();
          await state(root,false);
          if(mobile){
            assert.equal(await button.evaluate(n=>getComputedStyle(n).opacity),'1');
            const rect=await button.boundingBox();assert.ok(rect.width>=40&&rect.height>=40);
            await button.tap();
          }else{
            const old=await root.boundingBox();
            await root.locator('.rs1-question-row').hover();
            assert.deepEqual(await root.boundingBox(),old,'Hover must not move the question');
            assert.equal(await button.evaluate(n=>getComputedStyle(n).opacity),'1');
            const styles=await root.evaluate(n=>({border:getComputedStyle(n).borderTopColor,surface:getComputedStyle(n.querySelector('.rs1-question-row')).backgroundColor}));
            assert.equal(styles.border,'rgba(0, 0, 0, 0)');assert.equal(styles.surface,'rgb(242, 243, 245)');
            await button.click();
          }
          await state(root,true);await widths(root);await noOverflow(page);
          assert.equal(await page.locator('details.rs1-correction[open]').count(),1,'Disclosures must be independent');
          if(mobile)await button.tap();else await button.click();
          await state(root,false);
        }
        const first=roots.nth(0),second=roots.nth(1);
        await first.locator('.rs1-question-toggle').focus();await page.keyboard.press('Enter');await state(first,true);
        await second.locator('.rs1-question-toggle').focus();await page.keyboard.press('Space');await state(second,true);
        assert.equal(await page.locator('details.rs1-correction[open]').count(),2);
        // Repeated beforeprint events must not overwrite the saved closed set.
        await page.evaluate(()=>{window.dispatchEvent(new Event('beforeprint'));window.dispatchEvent(new Event('beforeprint'));});
        assert.equal(await page.locator('details.rs1-correction[open]').count(),expected.length);
        await page.emulateMedia({media:'print'});
        assert.equal(await first.locator('.rs1-question-toggle').isVisible(),false);
        await page.emulateMedia({media:'screen'});
        await page.evaluate(()=>window.dispatchEvent(new Event('afterprint')));
        await state(first,true);await state(second,true);
        assert.equal(await page.locator('details.rs1-correction[open]').count(),2,'Print must restore the exact previous state');
        await page.locator('[data-baco-questions-all]').click();
        assert.equal(await page.locator('details.rs1-correction[open]').count(),expected.length);
        await page.locator('[data-baco-questions-all]').click();
        assert.equal(await page.locator('details.rs1-correction[open]').count(),0);
        // A click in the statement text does not unfold the answer.
        await first.locator('.rs1-question-body').click({position:{x:75,y:8}});
        await state(first,false);
        if(td==='td1'||td==='td4'){
          const target=td==='td1'?first:page.locator('[data-question-interaction="td4:e12:q4:b"]');
          await target.scrollIntoViewIfNeeded();
          await page.screenshot({path:path.join(OUTPUT,`${td}-${mobile?'mobile':'desktop'}-collapsed.png`)});
          await target.locator('.rs1-question-toggle').focus();await page.keyboard.press('Enter');
          await state(target,true);
          await page.screenshot({path:path.join(OUTPUT,`${td}-${mobile?'mobile':'desktop'}-expanded.png`)});
        }
        reports.push({page:td,width:mobile?390:1100,questions:expected.length,all_independent:true,shared_width_and_inset:true,hover_stable:!mobile,touch_target_40px:mobile,keyboard:true,print_restoration:true,global_controls:true,offline:true});
        await page.close();
      }
      await context.close();
    }
    // Pressure fixture uses actual compiled figure/equation nodes within the
    // unchanged component. It is not an additional pedagogical question.
    const page=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,reducedMotion:'reduce'});
    page.on('pageerror',error=>errors.push({page:'pressure-fixture',error:String(error)}));
    page.on('request',request=>{if(/^https?:/.test(request.url()))requests.push({page:'pressure-fixture',url:request.url()});});
    await page.goto(pathToFileURL(path.join(ROOT,'td2.html')).href);
    await page.waitForFunction(()=>document.documentElement.dataset.questionsReady==='true');
    await page.evaluate(()=>{
      const unit=document.querySelector('.rs1-question-interaction-demo');
      const body=unit.querySelector('.rs1-question-body');
      const figure=document.querySelector('.mr-kit-image').cloneNode(true);
      figure.removeAttribute('id');body.append(figure);
      const table=document.createElement('div');table.className='mr-table-scroll';
      table.innerHTML='<table><thead><tr><th>Cas</th><th>Valeur</th></tr></thead><tbody><tr><td>Premier cas</td><td></td></tr><tr><td>Second cas, avec une description sur plusieurs lignes</td><td>2</td></tr></tbody></table>';
      const formula=document.querySelector('.mr-inline-math').cloneNode(true);
      table.querySelector('tbody tr td:last-child').append(formula);body.append(table);
    });
    const fixture=page.locator(SEL).first();
    await fixture.locator('.rs1-question-toggle').tap();await state(fixture,true);await widths(fixture);await noOverflow(page);
    assert.ok(await fixture.locator('.rs1-question-body .mr-kit-image').isVisible());
    assert.ok(await fixture.locator('.rs1-question-body table').isVisible());
    await page.screenshot({path:path.join(OUTPUT,'multiline-figure-table-fixture-mobile.png')});
    await page.close();
    assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
    const report={status:'passed',scope:'Actual BACO TD1–TD5 file URLs, all126questions at1100/390px; separate multiline/table/figure pressure fixture',browser:browser.version(),reports,pressure_fixture:true,page_errors:errors,external_requests:requests};
    fs.writeFileSync(path.join(OUTPUT,'validation.json'),JSON.stringify(report,null,2)+'\n');
    console.log(JSON.stringify({status:'passed',question_toggles:252,pages:10,browser:browser.version(),output:OUTPUT}));
  }finally{await browser.close();}
}
main().catch(error=>{console.error(error);process.exitCode=1;});
