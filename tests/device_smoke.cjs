#!/usr/bin/env node
'use strict';

/** Native-device smoke test, using only Node 22 built-ins and Chrome CDP.
 *
 * Run through the isolated server orchestrator, never against personal data:
 *   .venv/bin/python tests/run_browser.py --script tests/device_smoke.cjs --port 18769
 *
 * BACO_DEVICE_CHROME: executable, default /usr/bin/google-chrome.
 * BACO_DEVICE_SMOKE_OUTPUT_DIR: parent for a new, uniquely named evidence folder.
 * BACO_DEVICE_NO_SANDBOX=1: explicit container-only override, absent by default.
 *
 * The script refuses the normal application port and any non-loopback origin.
 * It also requires pristine learning state before performing any UI mutation.
 * It never installs a driver, attaches to a user's browser, or clears a database.
 * Protocol references:
 * https://nodejs.org/download/release/v22.22.1/docs/api/globals.html#class-websocket
 * https://chromedevtools.github.io/devtools-protocol/
 */

const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const os = require('node:os');
const {spawn} = require('node:child_process');
const {setTimeout: delay} = require('node:timers/promises');

const ROOT = path.resolve(__dirname, '..');
const ITEM = 'td4:e12:q4:c';
const DOT = `[data-question-id="${ITEM}"]`;
const EXPECTED_VERSION = '2.0.0';
let interrupted = false;

function testOrigin(raw) {
  assert.ok(raw, 'BACO_TEST_ORIGIN is required. Use tests/run_browser.py with its temporary database.');
  const url = new URL(raw);
  assert.ok(url.protocol === 'http:' && ['127.0.0.1', 'localhost', '[::1]'].includes(url.hostname),
    'Only an explicit HTTP loopback test origin is allowed.');
  assert.ok(url.port && Number(url.port) >= 1024 && Number(url.port) <= 65535 && Number(url.port) !== 8765,
    'A non-production test port is required; port 8765 is forbidden.');
  assert.ok(!url.username && !url.password && url.pathname === '/' && !url.search && !url.hash,
    'BACO_TEST_ORIGIN must contain only a loopback origin.');
  return url.origin;
}

class CDP {
  constructor(address) {
    this.socket = new WebSocket(address);
    this.pending = new Map();
    this.handlers = new Map();
    this.sequence = 0;
    this.ready = new Promise((resolve, reject) => {
      const timeout = setTimeout(() => reject(new Error('CDP connection timed out')), 10000);
      this.socket.addEventListener('open', () => {clearTimeout(timeout); resolve();}, {once:true});
      this.socket.addEventListener('error', () => {clearTimeout(timeout); reject(new Error('CDP connection failed'));}, {once:true});
    });
    this.socket.addEventListener('message', event => {
      const message = JSON.parse(event.data);
      if (message.id) {
        const pending = this.pending.get(message.id);
        if (!pending) return;
        this.pending.delete(message.id);
        clearTimeout(pending.timeout);
        if (message.error) pending.reject(new Error(`${pending.method}: ${JSON.stringify(message.error)}`));
        else pending.resolve(message.result);
      } else {
        for (const handler of this.handlers.get(message.method) || []) handler(message.params, message.sessionId);
      }
    });
    this.socket.addEventListener('close', () => {
      for (const pending of this.pending.values()) {
        clearTimeout(pending.timeout);
        pending.reject(new Error(`CDP closed during ${pending.method}`));
      }
      this.pending.clear();
    });
  }
  on(method, handler) {
    if (!this.handlers.has(method)) this.handlers.set(method, []);
    this.handlers.get(method).push(handler);
  }
  async send(method, params = {}, sessionId) {
    await this.ready;
    assert.equal(this.socket.readyState, WebSocket.OPEN, 'Owned Chrome CDP connection is not open.');
    const id = ++this.sequence;
    return new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {this.pending.delete(id); reject(new Error(`CDP command timed out: ${method}`));}, 15000);
      this.pending.set(id, {resolve, reject, timeout, method});
      this.socket.send(JSON.stringify({id, method, params, ...(sessionId ? {sessionId} : {})}));
    });
  }
  close() {this.socket.close();}
}

async function main() {
  // Validate before starting Chrome, creating output files, or making requests.
  const origin = testOrigin(process.env.BACO_TEST_ORIGIN);
  assert.ok(Number(process.versions.node.split('.')[0]) >= 22 && typeof WebSocket === 'function',
    'Node 22 or newer with its built-in WebSocket is required.');
  const noSandbox = process.env.BACO_DEVICE_NO_SANDBOX === '1';
  assert.ok(!process.env.BACO_DEVICE_NO_SANDBOX || ['0', '1'].includes(process.env.BACO_DEVICE_NO_SANDBOX),
    'BACO_DEVICE_NO_SANDBOX accepts only 0 or the explicit container override 1.');
  const chromePath = path.resolve(process.env.BACO_DEVICE_CHROME || '/usr/bin/google-chrome');
  await fs.access(chromePath, 1);
  const outputBase = path.resolve(process.env.BACO_DEVICE_SMOKE_OUTPUT_DIR || path.join(ROOT, 'quality/v2/device-smoke'));
  await fs.mkdir(outputBase, {recursive:true});
  const output = await fs.mkdtemp(path.join(outputBase, 'run-'));
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), 'baco-owned-chrome-'));
  const report = {status:'running', origin, node:process.version, platform:process.platform,
    chromeExecutable:chromePath, nativeSandbox:!noSandbox, output,
    checks:[], layouts:[], screenshots:[], runtimeErrors:[], consoleErrors:[],
    failedRequests:[], httpFailures:[], externalRequests:[], incidentalRequests:[], mutations:[]};
  let chrome, chromeExited = false, exitPromise, cdp, session, chromeLog = '';
  const signal = () => {interrupted = true; if (chrome && !chromeExited) chrome.kill('SIGTERM'); cdp?.close();};
  process.once('SIGINT', signal);
  process.once('SIGTERM', signal);
  const assertActive = () => {if (interrupted) throw new Error('Smoke test interrupted');};
  const pass = (name, detail = {}) => {report.checks.push({name, status:'passed', ...detail}); console.log(`PASS ${name}`);};
  const api = async endpoint => {
    const response = await fetch(origin + endpoint, {redirect:'error', signal:AbortSignal.timeout(10000)});
    assert.equal(response.status, 200, `Read-only pre/postcondition request failed: ${endpoint}`);
    return response.json();
  };
  const evaluate = async expression => {
    assertActive();
    const result = await cdp.send('Runtime.evaluate', {expression, awaitPromise:true, returnByValue:true}, session);
    if (result.exceptionDetails) throw new Error('Browser evaluation failed: ' + JSON.stringify(result.exceptionDetails));
    return result.result.value;
  };
  const waitFor = async (expression, name, timeout = 20000) => {
    report.waitingFor = name;
    const end = Date.now() + timeout;
    while (Date.now() < end) {
      assertActive();
      try {if (await evaluate(`Boolean(${expression})`)) {delete report.waitingFor; return;}}
      catch (error) {
        // A navigation can replace the execution context between polling calls.
        if (!/Execution context was destroyed|Cannot find context with specified id/.test(error.message)) throw error;
      }
      await delay(100);
    }
    throw new Error('Timed out waiting for ' + name);
  };
  const settle = () => evaluate('document.fonts.ready.then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))))');
  const viewport = async width => {
    await cdp.send('Emulation.setDeviceMetricsOverride', {width, height:width === 390 ? 844 : 900, deviceScaleFactor:1, mobile:false}, session);
    await settle();
  };
  const navigate = async page => {
    const destination = origin + '/' + page + '.html';
    const result = await cdp.send('Page.navigate', {url:destination}, session);
    assert.ok(!result.errorText, result.errorText);
    await waitFor(`location.href === ${JSON.stringify(destination)} && document.readyState === 'complete' && document.documentElement.dataset.learningReady === 'true'`, page + ' readiness');
    await settle();
  };
  const scrollTo = async selector => evaluate(`(async () => {
    const element = document.querySelector(${JSON.stringify(selector)});
    if (!element) throw new Error('Missing study control');
    element.scrollIntoView({block:'center', inline:'center', behavior:'instant'});
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    return true;
  })()`);
  const click = async selector => {
    await scrollTo(selector);
    const point = await evaluate(`(() => {
      const element = document.querySelector(${JSON.stringify(selector)}), rect = element.getBoundingClientRect();
      if (element.disabled || !rect.width || !rect.height) throw new Error('Control is disabled or invisible');
      const x = rect.x + rect.width / 2, y = rect.y + rect.height / 2;
      const hit = document.elementFromPoint(x, y);
      if (!hit || !element.contains(hit)) throw new Error('Control is obscured');
      return {x,y};
    })()`);
    await cdp.send('Input.dispatchMouseEvent', {type:'mouseMoved', ...point}, session);
    await cdp.send('Input.dispatchMouseEvent', {type:'mousePressed', button:'left', buttons:1, clickCount:1, ...point}, session);
    await cdp.send('Input.dispatchMouseEvent', {type:'mouseReleased', button:'left', buttons:0, clickCount:1, ...point}, session);
  };
  const key = async (name, code, number) => {
    await cdp.send('Input.dispatchKeyEvent', {type:'rawKeyDown', key:name, code, windowsVirtualKeyCode:number, nativeVirtualKeyCode:number}, session);
    await cdp.send('Input.dispatchKeyEvent', {type:'keyUp', key:name, code, windowsVirtualKeyCode:number, nativeVirtualKeyCode:number}, session);
  };
  const screenshots = async (name, selector) => {
    for (const width of [1100, 390]) {
      await viewport(width);
      await scrollTo(selector);
      const layout = await evaluate(`({viewport:innerWidth, documentWidth:document.documentElement.scrollWidth,
        bodyWidth:document.body.scrollWidth, mathErrors:document.querySelectorAll('merror,.MathJax_Error').length,
        brokenImages:[...document.images].filter(i => !i.complete || !i.naturalWidth).length,
        errors:[...document.querySelectorAll('.learning-error')].map(e => e.textContent)})`);
      report.layouts.push({page:name, ...layout});
      assert.equal(layout.viewport, width);
      assert.ok(layout.documentWidth <= width + 1, name + ' has global horizontal overflow');
      assert.equal(layout.mathErrors, 0, name + ' contains a math-rendering error');
      assert.equal(layout.brokenImages, 0, name + ' has a broken image');
      assert.deepEqual(layout.errors, [], name + ' has an application error');
      const screenshot = await cdp.send('Page.captureScreenshot', {format:'png', fromSurface:true, captureBeyondViewport:false}, session);
      const bytes = Buffer.from(screenshot.data, 'base64');
      assert.equal(bytes.subarray(0,8).toString('hex'), '89504e470d0a1a0a');
      assert.equal(bytes.readUInt32BE(16), width, 'Unexpected screenshot width');
      const filename = name + '-' + width + '.png';
      await fs.writeFile(path.join(output, filename), bytes);
      report.screenshots.push(filename);
    }
    await viewport(1100);
  };

  try {
    const bootstrap = await api('/api/v1/bootstrap');
    assert.equal(bootstrap.app_version, EXPECTED_VERSION);
    assert.equal(bootstrap.content_version, EXPECTED_VERSION);
    assert.equal(bootstrap.counts.card_due, 0, 'Refusing to use existing learning state.');
    assert.equal(bootstrap.counts.exercise_due, 0, 'Refusing to use existing learning state.');
    report.application = {appVersion:bootstrap.app_version, contentVersion:bootstrap.content_version, timezone:bootstrap.timezone};
    for (const td of ['td1','td2','td3','td4','td5']) {
      const marks = await api('/api/v1/td/' + td + '/marks');
      assert.ok(Object.values(marks.marks).every(item => item.status === 'none' && item.version === 0),
        'Refusing to modify a database with pre-existing TD marks or versions.');
    }
    const queue = await api('/api/v1/queue?kind=card&mode=practice&limit=500');
    assert.ok(queue.items.length > 0 && queue.items.every(item => item.is_new),
      'A pristine test database with available new cards is required.');
    pass('isolated-origin-and-pristine-state', {appVersion:bootstrap.app_version});

    const args = ['--headless=new', '--no-first-run', '--no-default-browser-check',
      '--disable-background-networking', '--disable-component-update', '--disable-sync',
      '--remote-debugging-address=127.0.0.1', '--remote-debugging-port=0',
      '--user-data-dir=' + profile, '--window-size=1100,900',
      ...(noSandbox ? ['--no-sandbox', '--disable-dev-shm-usage'] : []), 'about:blank'];
    chrome = spawn(chromePath, args, {stdio:['ignore','ignore','pipe'], detached:process.platform !== 'win32'});
    let launchError;
    exitPromise = new Promise(resolve => {
      chrome.once('exit', (code, sig) => {chromeExited = true; resolve({code, signal:sig});});
      chrome.once('error', error => {launchError = error; chromeExited = true; resolve({error:String(error)});});
    });
    chrome.stderr.on('data', chunk => {chromeLog = (chromeLog + chunk.toString()).slice(-20000);});
    let address;
    const deadline = Date.now() + 20000;
    while (Date.now() < deadline) {
      assertActive();
      if (launchError || chromeExited) throw new Error('Owned Chrome did not start: ' + (launchError || chromeLog));
      try {
        const [port, target] = (await fs.readFile(path.join(profile, 'DevToolsActivePort'), 'utf8')).trim().split('\n');
        if (/^\d+$/.test(port) && target?.startsWith('/devtools/browser/')) {
          address = `ws://127.0.0.1:${port}${target}`;
          break;
        }
      } catch (error) {if (error.code !== 'ENOENT') throw error;}
      await delay(100);
    }
    assert.ok(address, 'Owned Chrome did not publish its debugging endpoint.');
    cdp = new CDP(address);
    await cdp.ready;
    report.browser = await cdp.send('Browser.getVersion');
    const {targetId} = await cdp.send('Target.createTarget', {url:'about:blank'});
    ({sessionId:session} = await cdp.send('Target.attachToTarget', {targetId, flatten:true}));
    const requestURLs = new Map();
    cdp.on('Runtime.exceptionThrown', (event, sid) => {if (sid === session) report.runtimeErrors.push(event.exceptionDetails);});
    cdp.on('Runtime.consoleAPICalled', (event, sid) => {
      if (sid === session && event.type === 'error') report.consoleErrors.push(event.args.map(arg => arg.description || arg.value));
    });
    cdp.on('Network.requestWillBeSent', (event, sid) => {
      if (sid !== session) return;
      const {url, method} = event.request;
      requestURLs.set(event.requestId, url);
      if (/^https?:/.test(url) && new URL(url).origin !== origin) report.externalRequests.push(url);
      if (['POST','PUT','PATCH','DELETE'].includes(method)) report.mutations.push({url, method});
    });
    cdp.on('Network.loadingFailed', (event, sid) => {
      if (sid === session && !event.canceled) report.failedRequests.push({url:requestURLs.get(event.requestId), error:event.errorText});
    });
    cdp.on('Network.responseReceived', (event, sid) => {
      if (sid !== session || event.response.status < 400) return;
      const failure = {url:event.response.url, status:event.response.status};
      // Chrome may probe an optional favicon absent from the static allowlist.
      // Record that separately; do not hide any failed app, API or font request.
      if (failure.url === origin + '/favicon.ico' && failure.status === 404) report.incidentalRequests.push(failure);
      else report.httpFailures.push(failure);
    });
    for (const domain of ['Page','Runtime','Network']) await cdp.send(domain + '.enable', {}, session);
    await viewport(1100);

    await navigate('td4');
    await waitFor(`document.querySelector(${JSON.stringify(DOT)})?.disabled === false`, 'nested TD mark');
    assert.equal(await evaluate(`document.querySelector(${JSON.stringify(DOT)}).dataset.status`), 'none');
    await click(DOT);
    await waitFor(`document.querySelector(${JSON.stringify(DOT)})?.dataset.status === 'green' && document.querySelector(${JSON.stringify(DOT)})?.getAttribute('aria-busy') === 'false'`, 'committed green mark');
    let history = await api('/api/v1/items/' + encodeURIComponent(ITEM) + '/history');
    assert.equal(history.marks.length, 1);
    assert.equal(history.attempts.length, 0);
    pass('nested-td4-mark-creates-no-attempt', {item:ITEM});
    await evaluate('window.__bacoSmokeOldDocument = true');
    await cdp.send('Page.reload', {ignoreCache:true}, session);
    await waitFor(`!window.__bacoSmokeOldDocument && document.readyState === 'complete' && document.documentElement?.dataset.learningReady === 'true' && document.querySelector(${JSON.stringify(DOT)})?.disabled === false && document.querySelector(${JSON.stringify(DOT)})?.dataset.status === 'green'`, 'persisted mark after reload');
    await settle();
    await screenshots('td4-mark', DOT);
    pass('reload-retains-committed-mark');

    await navigate('revision');
    const select = '[aria-label="Type de séance"]';
    await waitFor(`document.querySelector(${JSON.stringify(select)})?.disabled === false && document.querySelector('.review-empty')`, 'exercise queue readiness');
    await click(select);
    await key('Home', 'Home', 36);
    await key('ArrowDown', 'ArrowDown', 40);
    await key('Enter', 'Enter', 13);
    await waitFor(`document.querySelector(${JSON.stringify(select)})?.value === 'practice' && document.querySelector('.review-unit')?.dataset.itemId === ${JSON.stringify(ITEM)} && document.querySelector('.review-front')?.textContent.trim() && document.querySelector('.td-toggle')?.disabled === false`, 'practice exercise front');
    assert.equal(await evaluate("document.querySelectorAll('.review-back,.review-grade,.review-sources').length"), 0);
    await click('.review-correction .td-toggle');
    await waitFor("document.querySelector('.review-correction .td-toggle')?.getAttribute('aria-expanded') === 'true' && document.querySelector('.grade-orange')?.disabled === false", 'exercise reveal');
    await screenshots('exercise-reveal', '.review-unit');
    await click('.grade-orange');
    await waitFor("document.querySelector('.review-saved')?.textContent.includes('Réponse enregistrée') && !document.querySelector('.review-unit')", 'confirmed exercise review');
    history = await api('/api/v1/items/' + encodeURIComponent(ITEM) + '/history');
    assert.equal(history.attempts.length, 1);
    assert.equal(history.attempts[0].rating, 'orange');
    assert.equal(history.marks.length, 1);
    await navigate('td4');
    await waitFor(`document.querySelector(${JSON.stringify(DOT)})?.disabled === false && document.querySelector(${JSON.stringify(DOT)})?.dataset.status === 'orange'`, 'review-to-dot synchronization');
    pass('exercise-reveal-grade-and-dot-synchronization', {item:ITEM, rating:'orange', attempts:1});

    await navigate('flashcards');
    await waitFor("document.querySelector('.review-unit[data-kind=card]') && document.querySelector('.review-front')?.textContent.trim() && document.querySelector('.td-toggle')?.disabled === false", 'first card');
    const card = await evaluate("document.querySelector('.review-unit').dataset.itemId");
    assert.equal(await evaluate("document.querySelectorAll('.review-back,.review-grade,.review-sources').length"), 0);
    await click('.review-correction .td-toggle');
    await waitFor("document.querySelector('.review-correction .td-toggle')?.getAttribute('aria-expanded') === 'true' && document.querySelector('.grade-3')?.disabled === false", 'card reveal');
    await screenshots('card-reveal', '.review-unit');
    await click('.grade-3');
    await waitFor(`document.querySelector('.review-saved')?.textContent.includes('Réponse enregistrée') && document.querySelector('.review-unit')?.dataset.itemId !== ${JSON.stringify(card)}`, 'confirmed card review and advancement');
    const cardHistory = await api('/api/v1/items/' + encodeURIComponent(card) + '/history');
    assert.equal(cardHistory.attempts.length, 1);
    assert.equal(String(cardHistory.attempts[0].rating), '3');
    assert.equal(await evaluate("document.querySelectorAll('.review-grade').length"), 0);
    pass('card-reveal-grade-and-advance', {item:card, rating:3, attempts:1});

    if(process.env.BACO_SESSION_UI==='1') await require('./session_ui_checks.cjs')({origin,cdp,session,evaluate,waitFor,settle,click,screenshots,pass,api,card,ITEM,report});
    const storage = await evaluate('(async () => ({local:localStorage.length, session:sessionStorage.length, indexedDB:(await indexedDB.databases()).length, cookies:document.cookie}))()');
    assert.deepEqual(storage, {local:0, session:0, indexedDB:0, cookies:''});
    pass('no-browser-progress-storage');
    assert.equal(report.mutations.length, process.env.BACO_SESSION_UI==='1'?5:3, 'Expected exactly one manual mark and two actual review grades.');
    assert.deepEqual(report.runtimeErrors, []);
    assert.deepEqual(report.consoleErrors, []);
    assert.deepEqual(report.failedRequests, []);
    assert.deepEqual(report.httpFailures, []);
    assert.deepEqual(report.externalRequests, []);
    pass('no-runtime-errors-external-requests-or-overflow');
    report.status = 'passed';
  } catch (error) {
    report.status = 'failed';
    report.error = {message:error.message, stack:error.stack};
    if (cdp && session && !chromeExited) {
      try {
        const image = await cdp.send('Page.captureScreenshot', {format:'png', fromSurface:true}, session);
        await fs.writeFile(path.join(output, 'failure.png'), Buffer.from(image.data, 'base64'));
      } catch (_) { /* Preserve the original error if the browser is unavailable. */ }
    }
  } finally {
    process.removeListener('SIGINT', signal);
    process.removeListener('SIGTERM', signal);
    if (cdp && !chromeExited) {
      try {await cdp.send('Browser.close');} catch (_) { /* Chrome can close before acknowledging. */ }
    }
    cdp?.close();
    if (chrome && !chromeExited) {
      await Promise.race([exitPromise, delay(1500)]);
      if (!chromeExited) {
        // Signal only the process group created by our detached spawn.
        try {process.kill(process.platform === 'win32' ? chrome.pid : -chrome.pid, 'SIGTERM');} catch (_) {}
        await Promise.race([exitPromise, delay(1500)]);
      }
      if (!chromeExited) {
        try {process.kill(process.platform === 'win32' ? chrome.pid : -chrome.pid, 'SIGKILL');} catch (_) {}
        await Promise.race([exitPromise, delay(1500)]);
      }
    }
    report.cleanup = {ownedBrowserExited:!chrome || chromeExited, ownedProfileRemoved:false};
    if (!chrome || chromeExited) {
      try {
        await fs.rm(profile, {recursive:true, force:true, maxRetries:3, retryDelay:100});
        report.cleanup.ownedProfileRemoved = true;
      } catch (error) {
        report.status = 'failed';
        report.cleanup.error = 'Could not remove the owned temporary profile: ' + error.message;
      }
    } else {
      report.status = 'failed';
      report.cleanup.error = 'Owned browser did not exit; its profile was retained for diagnosis.';
    }
    await fs.writeFile(path.join(output, 'chrome-stderr.log'), chromeLog);
    await fs.writeFile(path.join(output, 'result.json'), JSON.stringify(report, null, 2) + '\n');
    console.log(JSON.stringify({status:report.status, report:path.join(output, 'result.json'), checks:report.checks.length, screenshots:report.screenshots.length, cleanup:report.cleanup}));
  }
  if (report.status !== 'passed') {
    console.error(report.error?.stack || report.cleanup?.error);
    process.exitCode = 1;
  }
}

main().catch(error => {console.error(error.stack || error); process.exitCode = 1;});
