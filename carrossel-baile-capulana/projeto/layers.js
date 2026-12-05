const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const src=fs.readFileSync(process.argv[2],'utf8');
for(const m of ['big','top']){fs.writeFileSync('/tmp/claude-0/s/937149847285/scratchpad/build/_'+m+'.html',src.replace('__MODE__',m));
await p.goto('file:///tmp/claude-0/s/937149847285/scratchpad/build/_'+m+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(m==='big'){const w=await p.evaluate(()=>{const e=document.querySelector('.word');const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width});
 const fs0=200*980/w;await p.evaluate(s=>document.querySelector('.word').style.fontSize=s+'px',fs0);console.log('font',fs0.toFixed(1));}
await p.screenshot({path:process.argv[3]+'-'+m+'.png',omitBackground:true});}
await b.close()})();
