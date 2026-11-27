// Additional real-browser checks for the approved compact interface.
// Called by the native Chrome harness only with a fresh temporary data directory.
'use strict';
const assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const path=require('node:path');
const os=require('node:os');

module.exports=async function checkSession({origin,cdp,session,evaluate,waitFor,settle,click,screenshots,pass,api,card,ITEM,report}){
  const go=async url=>{
    await cdp.send('Page.navigate',{url:origin+'/'+url},session);
    await waitFor('location.href==='+JSON.stringify(origin+'/'+url)+' && document.readyState==="complete" && document.documentElement.dataset.learningReady==="true"','navigation '+url);
    await settle();
  };
  const ready=()=>waitFor('document.querySelector(".review-unit") && document.querySelector(".review-reveal")?.disabled===false','question ready');
  const reveal=async()=>{
    await click('.review-reveal');
    await waitFor('document.querySelector(".review-reveal")?.getAttribute("aria-expanded")==="true" && document.querySelector(".review-grade")?.disabled===false','answer ready');
  };
  const checkLayout=async()=>{
    const layout=await evaluate('(()=>{const h=document.querySelector(".review-session-header"),t=h.querySelector("h1").getBoundingClientRect(),p=h.querySelector("progress").getBoundingClientRect(),c=h.querySelector(".review-session-count").getBoundingClientRect(),a=h.getBoundingClientRect();return {gapLeft:p.left-t.right,gapRight:c.left-p.right,width:p.width,available:a.width-t.width-c.width,border:getComputedStyle(h).borderBottomWidth,color:getComputedStyle(h.querySelector("h1")).color}})()');
    assert.equal(layout.border,'0px');
    assert.equal(layout.color,'rgb(57, 115, 183)');
    assert.ok(layout.gapLeft>=0&&layout.gapLeft<=15&&layout.gapRight>=0&&layout.gapRight<=15,JSON.stringify(layout));
    assert.ok(layout.width>=layout.available-30,JSON.stringify(layout));
  };
  await go('flashcards.html?item=recall%3Acours-d28');
  await ready();
  assert.equal(await evaluate('document.querySelector(".review-recall").dataset.calloutNumber'),'28');
  assert.equal(await evaluate('document.querySelectorAll(".review-recall .mr-callout-content").length'),0);
  assert.equal(await evaluate('document.querySelectorAll(".review-back,.review-grade").length'),0);
  await evaluate('window.originalCallout=document.querySelector(".review-recall")');
  await screenshots('convex-front','.review-panel');
  await reveal();
  assert.equal(await evaluate('window.originalCallout===document.querySelector(".review-recall")'),true);
  assert.equal(await evaluate('document.querySelectorAll(".review-recall .mr-callout-heading").length'),1);
  const equation=await evaluate('document.querySelector(".review-recall .mr-equation").dataset.latex');
  assert.ok(equation.includes('C\\text{ convexe}\\iff')&&!equation.includes('\\\\'),equation);
  assert.equal(await evaluate('getComputedStyle(document.querySelector(".review-remark-label")).color'),'rgb(57, 115, 183)');
  const centered=await evaluate('(()=>{const p=document.querySelector(".review-ratings").getBoundingClientRect(),a=[...document.querySelectorAll(".review-grade")].map(x=>x.getBoundingClientRect());return Math.abs((a[0].left+a.at(-1).right)/2-(p.left+p.right)/2)})()');
  assert.ok(centered<2,'Ratings are not centered: '+centered);
  await checkLayout();
  await screenshots('convex-answer','.review-panel');
  pass('canonical-recall-in-place-and-compact-layout',{equation,centered});
  await go('flashcards.html?item=understanding%3Anorm-comparison');
  await ready();
  assert.equal(await evaluate('document.querySelector(".review-unit").dataset.cardStyle'),'understanding');
  assert.equal(await evaluate('document.querySelectorAll(".review-recall").length'),0);
  await reveal();
  assert.equal(await evaluate('document.querySelectorAll(".review-grade").length'),4);
  await screenshots('understanding-answer','.review-panel');
  pass('plain-understanding-question');
  // Explicitly seed due dates in the harness-owned temporary DB. No real
  // review data or production origin is used. FSRS and indexed due agree.
  const dir=process.env.BACO_TEST_DATA_DIR;
  assert.ok(dir&&path.dirname(dir)===os.tmpdir()&&path.basename(dir).startsWith('baco-browser-data-'));
  const code='import sqlite3,json,sys\nfrom pathlib import Path\np=Path(sys.argv[1])/"study.sqlite3"\nassert p.is_file()\nwith sqlite3.connect(p) as c:\n r=c.execute("select fsrs_card_json from card_state where item_id=?",(sys.argv[2],)).fetchone()\n assert r\n d=json.loads(r[0]);d["due"]="2000-01-01T00:00:00+00:00"\n assert c.execute("update card_state set due=?,fsrs_card_json=? where item_id=?",(d["due"],json.dumps(d),sys.argv[2])).rowcount==1\n assert c.execute("update exercise_state set due=? where item_id=?",("2000-01-01",sys.argv[3])).rowcount==1\n';
  execFileSync(process.env.BACO_TEST_PYTHON,['-c',code,dir,card,ITEM]);
  await go('index.html');
  await click('.baco-session-start');
  await waitFor('location.search==="?session=day" && document.querySelector(".review-session-title")?.textContent==="Séance du jour"','home study link');
  await ready();await checkLayout();
  assert.equal(await evaluate('document.querySelectorAll(".compact-review-filters").length'),0);
  assert.equal(await evaluate('document.querySelector(".review-unit").dataset.itemId'),card);
  const originalCount=await evaluate('document.querySelector(".review-session-count").textContent');
  assert.ok(originalCount.startsWith('0/'));
  await screenshots('daily-front','.review-panel');
  await reveal();await click('.grade-3');
  await waitFor('document.querySelector(".review-unit")?.dataset.itemId==='+JSON.stringify(ITEM),'interleaved due exercise');
  assert.ok((await evaluate('document.querySelector(".review-session-count").textContent')).startsWith('1/'));
  await ready();
  await click('.review-hint-button');
  assert.equal(await evaluate('document.querySelector(".review-hint").hidden'),false);
  await reveal();await click('.grade-green');
  await waitFor('document.querySelector(".review-unit")?.dataset.kind==="card" && document.querySelector(".review-session-count").textContent.startsWith("2/")','return to card');
  const history=await api('/api/v1/items/'+encodeURIComponent(ITEM)+'/history');
  assert.equal(history.attempts.length,2);
  assert.equal(history.attempts[0].rating,'orange');
  pass('daily-interleaving-persistence-and-assisted-grade',{first:card,second:ITEM,third:'card',originalCount});
};
