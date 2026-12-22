const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [cols,h,b,gap]=process.argv.slice(2);
(async()=>{const t=fs.readFileSync(path.resolve(__dirname,'p_tpl.html'),'utf8').replaceAll('VAR_COLS',cols).replaceAll('VAR_H',h).replaceAll('VAR_B',b).replaceAll('VAR_GAP',gap);
fs.writeFileSync(path.resolve(__dirname,'p.html'),t);
const br=await chromium.launch();const p=await br.newPage({viewport:{width:816,height:1056}});await p.goto('file://'+path.resolve(__dirname,'p.html'));await p.waitForTimeout(300);
console.log(cols,h,b,gap,'max bottom',Math.max(...await p.evaluate(()=>[...document.querySelectorAll('.q')].map(e=>e.getBoundingClientRect().bottom))));await br.close()})();
