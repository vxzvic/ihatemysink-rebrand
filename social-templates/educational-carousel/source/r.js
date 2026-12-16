const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const O=process.argv[2];
const p=await b.newPage({viewport:{width:6480,height:1350}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/p.html');
for(const ex of [true,false]){await p.evaluate(ex=>go(ex?EX:TP),ex);await p.waitForTimeout(700);
 await p.screenshot({path:`${O}/pano-${ex?'example':'template'}.png`});
 for(let i=0;i<6;i++) await p.screenshot({path:`${O}/educational-${ex?'example':'template'}-slide-${i+1}.png`,clip:{x:i*1080,y:0,width:1080,height:1350}});}
await b.close();})();
