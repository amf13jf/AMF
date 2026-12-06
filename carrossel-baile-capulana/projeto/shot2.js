const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const w=await p.evaluate(()=>{const e=document.querySelector('.word');const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width});console.log('wordw',w);
await p.screenshot({path:process.argv[3]});await b.close()})();
