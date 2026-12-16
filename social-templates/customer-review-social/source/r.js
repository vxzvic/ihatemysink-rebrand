const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const O=process.argv[2];
for(const [H,n] of [[1350,'post-1080x1350'],[1920,'story-1080x1920']]) for(const f of [true,false]){
 const p=await b.newPage({viewport:{width:1080,height:H}});p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file://'+__dirname+'/rv.html');await p.evaluate(([H,f])=>go(H,f),[H,f]);await p.waitForTimeout(500);
 const r=await p.evaluate(()=>{const c=document.querySelector('.card').getBoundingClientRect(),l=document.querySelector('.logo').getBoundingClientRect();return [Math.round(c.bottom),Math.round(l.top),Math.round(l.bottom)]});
 console.log(n,f,r);
 await p.screenshot({path:O+`/review-social-${f?'example':'template'}-${n}.png`});await p.close();}
await b.close();})();
