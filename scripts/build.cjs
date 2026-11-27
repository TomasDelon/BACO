const path = require('node:path');
const root = path.resolve(__dirname, '..');
// Use the verified local MathReact runtime when MATHREACT_RUNTIME is set.
const modules = process.env.MATHREACT_RUNTIME ? path.join(process.env.MATHREACT_RUNTIME, 'node_modules') : path.join(root, 'node_modules');
const esbuild = require(path.join(modules, 'esbuild'));
esbuild.buildSync({entryPoints:[path.join(root,'src/study.jsx')], outfile:path.join(root,'assets/study.js'), bundle:true, minify:true, platform:'browser', format:'iife', define:{'process.env.NODE_ENV':'"production"'}, nodePaths:[modules], legalComments:'linked'});
