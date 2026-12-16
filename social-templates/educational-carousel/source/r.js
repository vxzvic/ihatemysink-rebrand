const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const O=process.argv[2];
for(const ex of [true,false]) for(let i=0;i<5;i++){const p=await b.newPage({viewport:{width:1080,height:1350}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/edu.html');await p.evaluate(([i,ex])=>go(i,ex),[i,ex]);await p.waitForTimeout(400);
const ov=await p.evaluate(()=>[...document.querySelectorAll('.h1,.body,.box')].map(e=>{const r=e.getBoundingClientRect();return e.className.split(' ')[1]+':'+Math.round(r.top)+'-'+Math.round(r.bottom)}).join(' '));console.log(ex,i,ov);
await p.screenshot({path:`${O}/educational-${ex?'example':'template'}-slide-${i+1}.png`});await p.close();}
await b.close();})();
