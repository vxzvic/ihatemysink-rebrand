const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const O=process.argv[2];
for(const [H,n] of [[1350,'post-1080x1350'],[1920,'story-1080x1920']]) for(const ex of [true,false]){
const p=await b.newPage({viewport:{width:1080,height:H}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/p.html');await p.evaluate(([H,ex])=>go(H,ex?EX:TP),[H,ex]);await p.waitForTimeout(600);
console.log(n,ex,await p.evaluate(()=>[document.getElementById('gl').getBoundingClientRect().bottom,document.getElementById('lg').getBoundingClientRect().bottom]));
await p.screenshot({path:`${O}/google-review-${ex?'example':'template'}-${n}.png`});await p.close();}
await b.close();})();
