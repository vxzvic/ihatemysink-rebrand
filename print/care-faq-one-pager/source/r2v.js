const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(__dirname,'p2v.html'));await p.waitForTimeout(400);
const out=n=>path.resolve(__dirname,'../ihms-care-faq-2page-'+n+'.png');
const secs=await p.$$('.page');for(let i=0;i<secs.length;i++)await secs[i].screenshot({path:out(i+1)});
const bottoms=await p.$$eval('.page',ps=>ps.map(s=>{const qs=s.querySelectorAll('.q');const l=qs[qs.length-1].getBoundingClientRect();return Math.round(l.bottom-s.getBoundingClientRect().top)}));console.log('bottoms',bottoms);
await p.pdf({path:path.resolve(__dirname,'../ihms-care-faq-2page.pdf'),printBackground:true,preferCSSPageSize:true});await b.close()})();
