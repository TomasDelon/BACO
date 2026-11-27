"""Rebuild the BACO pages using the verified MathReact publisher."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import shutil

ROOT = Path(__file__).resolve().parents[1]
PAGES = ['cours', 'td1', 'td2', 'td3', 'td4', 'td5']
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--runtime', default=os.environ.get('MATHREACT_RUNTIME'), help='MathReact runtime directory, renderer 0.7.1')
parser.add_argument('--publisher', default=os.environ.get('MATHREACT_PUBLISHER'), help='Current MathReact skill publish_course.py path')
parser.add_argument('--pages', nargs='+', choices=PAGES, default=PAGES)
args = parser.parse_args()
if not args.runtime or not args.publisher:
    parser.error('Set --runtime and --publisher, or MATHREACT_RUNTIME and MATHREACT_PUBLISHER.')
runtime = Path(args.runtime).resolve()
publisher = Path(args.publisher).resolve()
if not (runtime/'authoring/cli.cjs').is_file() or not publisher.is_file():
    parser.error('The verified runtime and publisher must be available locally.')
build = ROOT/'build'
build.mkdir(exist_ok=True)
base = build/'base-pages'
base.mkdir(exist_ok=True)
env={**os.environ,'MATHREACT_RUNTIME':str(runtime),'BACO_INDEX_OUTPUT':str(base/'index.html')}
subprocess.run([sys.executable,str(ROOT/'scripts/validate_learning.py')],check=True)

for key in [p for p in PAGES if p in args.pages or not (base/(p+'.html')).exists()]:
    subprocess.run([sys.executable, str(publisher), str(ROOT/'content'/(key+'.json')), str(build/key), '--runtime', str(runtime)], check=True)
    subprocess.run(['node', str(ROOT/'scripts/enhance.cjs'), str(runtime), str(build/(key+'.html')), str(base/(key+'.html')), key], check=True)
if (build/'td1.html').is_file():
    subprocess.run([sys.executable, str(ROOT/'scripts/build_index.py')], check=True,env=env)
subprocess.run([sys.executable,str(ROOT/'scripts/build_learning.py'),'--runtime',str(runtime),'--publisher',str(publisher)],check=True,env=env)
subprocess.run(['node',str(ROOT/'scripts/integrate_learning.cjs'),str(runtime),str(base)],check=True,env=env)
subprocess.run([sys.executable,str(ROOT/'scripts/build_review_ui.py')],check=True)
subprocess.run([sys.executable,str(ROOT/'scripts/build_questions.py')],check=True)
if (ROOT/'content/learning/paths.json').exists():
    subprocess.run([sys.executable,str(ROOT/'scripts/build_practice.py'),'--runtime',str(runtime),'--publisher',str(publisher)],check=True,env=env)
    subprocess.run([sys.executable,str(ROOT/'scripts/integrate_adaptive.py')],check=True)
subprocess.run([sys.executable,str(ROOT/'scripts/validate_learning.py'),'--rendered'],check=True)
subprocess.run([sys.executable, str(ROOT/'scripts/check.py')], check=True)
print('Build complete. Run the browser checks and inspect changed mathematics before delivery.')
