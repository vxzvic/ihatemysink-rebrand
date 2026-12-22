const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(__dirname,'p1p.html'));await p.waitForTimeout(400);
await p.screenshot({path:path.resolve(__dirname,'../ihms-care-faq-1page-paraphrased.png')});
await p.pdf({path:path.resolve(__dirname,'../ihms-care-faq-1page-paraphrased.pdf'),printBackground:true,preferCSSPageSize:true});await b.close()})();
