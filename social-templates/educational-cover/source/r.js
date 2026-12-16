const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const ex of [true,false]){const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/p.html');await p.evaluate(ex=>go(ex?EX:TP),ex);await p.waitForTimeout(500);
await p.screenshot({path:`${__dirname}/../educational-cover-${ex?'example':'template'}-1080x1350.png`});await p.close();}
await b.close();})();
