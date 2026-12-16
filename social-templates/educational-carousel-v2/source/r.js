const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const k of ['EX','TP']) for(let i=0;i<6;i++){const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/p.html');await p.evaluate(([k,i])=>go(eval(k),i),[k,i]);await p.waitForTimeout(400);
await p.screenshot({path:`${__dirname}/../${k=='EX'?'example':'template'}-slide-${i+1}.png`});await p.close();}
await b.close();})();
