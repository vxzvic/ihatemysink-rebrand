const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const O=process.argv[2];
const p=await b.newPage({viewport:{width:1080,height:1350}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/p.html');
for(const ex of [true,false]){await p.evaluate(ex=>go(ex?EX:TP),ex);await p.waitForTimeout(500);
 const w=await p.evaluate(()=>[...document.querySelectorAll('.tx')].map(e=>e.scrollWidth>e.clientWidth||e.scrollHeight>e.clientHeight));console.log(ex,w);
 await p.screenshot({path:`${O}/did-you-know-${ex?'example':'template'}-1080x1350.png`});}
await b.close();})();
