"""Run real local server and browser in one execution namespace, with test data."""
from pathlib import Path
import argparse,os,subprocess,sys,tempfile,time,urllib.request
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--script',default='tests/browser.cjs');p.add_argument('--project',type=Path,default=ROOT);p.add_argument('--port',type=int,default=18765);p.add_argument('--data-dir',type=Path);a=p.parse_args()
with tempfile.TemporaryDirectory(prefix='baco-browser-data-') as temporary:
 data=a.data_dir or Path(temporary)
 if data.resolve().is_relative_to(a.project.resolve()):raise SystemExit('Test DB must be outside the project')
 env={**os.environ,'BACO_TEST_ORIGIN':f'http://127.0.0.1:{a.port}'}
 if os.environ.get('BACO_SESSION_UI')=='1' or os.environ.get('BACO_ADAPTIVE_UI')=='1':
  if a.data_dir: raise SystemExit('Session fixture requires a fresh harness-owned temporary directory')
  if os.environ.get('BACO_ADAPTIVE_UI')=='1' and not 18700 <= a.port <= 18799: raise SystemExit('Adaptive tests require a dedicated 187xx port')
  env.update(BACO_TEST_DATA_DIR=str(data),BACO_TEST_PYTHON=sys.executable)
 log_path=Path(os.environ['BACO_BROWSER_SERVER_LOG']).resolve() if os.environ.get('BACO_BROWSER_SERVER_LOG') else ROOT/'quality/v2'/(Path(a.script).stem+'-server.log')
 log_path.parent.mkdir(parents=True,exist_ok=True)
 with log_path.open('w') as log:
  server=subprocess.Popen([sys.executable,'-m','server.cli','--data-dir',str(data),'serve','--port',str(a.port),'--no-browser'],cwd=a.project,env=env,stdout=log,stderr=subprocess.STDOUT)
  try:
   for attempt in range(100):
    if server.poll() is not None:raise RuntimeError('Server failed: '+log_path.read_text())
    try:
     urllib.request.urlopen(env['BACO_TEST_ORIGIN']+'/api/v1/bootstrap',timeout=1).read();break
    except OSError:time.sleep(.1)
   else:raise RuntimeError('Server did not become ready')
   result=subprocess.run(['node',str((ROOT/a.script).resolve())],cwd=ROOT,env=env)
   if result.returncode:raise SystemExit(result.returncode)
  finally:
   server.terminate()
   try:server.wait(timeout=5)
   except subprocess.TimeoutExpired:server.kill();server.wait()
