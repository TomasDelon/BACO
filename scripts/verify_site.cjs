// The V2 browser gate uses an actual local HTTP server and a temporary DB.
const {spawnSync}=require('node:child_process'),path=require('node:path'),fs=require('node:fs');
const root=path.resolve(__dirname,'..'),venv=path.join(root,'.venv/bin/python');
if(!fs.existsSync(venv))throw Error('Run ./setup-baco.sh first.');
const result=spawnSync(venv,[path.join(root,'tests/run_browser.py')],{cwd:root,env:process.env,stdio:'inherit'});process.exit(result.status??1);
