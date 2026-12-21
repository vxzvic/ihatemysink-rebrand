const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(__dirname,'p.html'));await p.waitForTimeout(400);
const o=path.resolve(__dirname,'..');
await p.screenshot({path:o+'/ihms-care-faq-one-pager.png'});
await p.pdf({path:o+'/ihms-care-faq-one-pager.pdf',width:'8.5in',height:'11in',printBackground:true});
const h=await p.evaluate(()=>[...document.querySelectorAll('.q')].map(c=>Math.round(c.getBoundingClientRect().bottom)).slice(-1));console.log('col bottoms',h);
await b.close()})();
