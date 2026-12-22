const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056}});await p.goto('file://'+path.resolve(__dirname,'p2.html'));await p.waitForTimeout(300);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.pg')].map(pg=>{const t=pg.getBoundingClientRect().top;const qs=[...pg.querySelectorAll('.q')];return Math.round(qs[qs.length-1].getBoundingClientRect().bottom-t)}).join(' / ')));await b.close()})();
