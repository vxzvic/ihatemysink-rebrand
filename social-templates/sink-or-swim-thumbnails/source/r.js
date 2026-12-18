const {chromium}=require('playwright');const path=require('path');
const L=[['trailer','Season 1','Official trailer'],['ep1','Ep. 01','Splash'],['ep2','Ep. 02','AirDrop'],['ep3','Ep. 03','Smooth'],['ep4','Ep. 04','Networking'],['ep5','Ep. 05','The Podcast','center bottom','auto 112%'],['ep6','Ep. 06','Street Interviews'],['ep7','Ep. 07','Leg Day'],['ep8','Ep. 08','The Date'],['ep9','Ep. 09','Inner Peace'],['ep10','Ep. 10','Sink or Swim']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [f,e,t,pos,sz] of L){const u=new URLSearchParams({f,e,t,...(pos?{pos}:{}),...(sz?{sz}:{})});
await p.goto('file://'+path.resolve(__dirname,'p.html')+'?'+u);await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,'..',`sink-or-swim-${f}-thumbnail-1080x1920.png`)});}
await b.close()})();
