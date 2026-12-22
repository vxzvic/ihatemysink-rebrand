const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(__dirname,'p2.html'));await p.waitForTimeout(400);
const o=path.resolve(__dirname,'..');
const pgs=await p.$$('.pg');for(let i=0;i<pgs.length;i++)await pgs[i].screenshot({path:o+`/ihms-care-faq-page-${i+1}.png`});
await p.pdf({path:o+'/ihms-care-faq-one-pager.pdf',width:'8.5in',height:'11in',printBackground:true,preferCSSPageSize:true});await b.close()})();
