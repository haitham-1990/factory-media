const {chromium}=require('playwright');
(async()=>{const [,,html,out,ids]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:2000},deviceScaleFactor:1});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const id of ids.split(',')){const el=await p.$('#'+id);await el.screenshot({path:`${out}/${id}.png`});}
await b.close();})();
