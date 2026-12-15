// Adapted from the supplied Colour-bus-rush builder. Keep the game's HTML intact.
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
const tmp = process.env.RUNNER_TEMP;
const src = fs.readFileSync(path.join(tmp,'project-path'),'utf8');
const app = path.join(tmp,'wrapper');
const exists = (dir,name) => fs.existsSync(path.join(dir,name));
const run = (cwd,cmd,...args) => execFileSync(cmd,args,{cwd,stdio:'inherit'});
let www=src;
if (exists(src,'package.json')) {
  const file=path.join(src,'package.json');
  const pkg=JSON.parse(fs.readFileSync(file,'utf8').replace(/^\uFEFF/,''));
  const d=pkg.devDependencies || {};
  const vite=pkg.dependencies?.vite || d.vite;
  const adjust=vite==='^8.3.0' && d.esbuild==='^0.25.0';
  if (adjust) {
    d.esbuild='0.28.2';
    fs.writeFileSync(file,JSON.stringify(pkg,null,2));
  }
  const opts=['--legacy-peer-deps','--include=dev','--include=optional','--no-audit','--no-fund'];
  if (!adjust && exists(src,'package-lock.json')) {
    try { run(src,'npm','ci',...opts); }
    catch { run(src,'npm','install',...opts); }
  } else run(src,'npm','install',...opts);
  if (vite && (!pkg.scripts?.build || pkg.scripts.build.trim()==='vite build')) {
    run(src,'node',path.join(src,'node_modules/vite/bin/vite.js'),'build','--base','./');
  } else run(src,'npm','run','build');
  www=['dist','build','out'].map(x=>path.join(src,x)).find(x=>exists(x,'index.html'));
  if (!www) throw Error('Missing index.html in dist, build or out');
}
fs.cpSync(www,path.join(app,'www'),{recursive:true,filter:f=>!path.basename(f).startsWith('.') && !['node_modules','PUT_GAME_FILES_HERE.md'].includes(path.basename(f))});
if (!exists(app,'www/index.html')) throw Error('Missing game entry');
fs.writeFileSync(path.join(app,'package.json'),JSON.stringify({
  name:'game-app',private:true,version:'1.0.0',
  dependencies:{'@capacitor/core':'8','@capacitor/android':'8'},
  devDependencies:{'@capacitor/cli':'8'}
}));
run(app,'npm','install','--no-audit','--no-fund');
run(app,'npx','--no-install','cap','add','android');
run(app,'npx','--no-install','cap','sync','android');
