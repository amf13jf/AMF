const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});const src=fs.readFileSync(process.argv[2],'utf8');
for(const m of ['base','mask']){const f=process.argv[2].replace('.html','_'+m+'.html');fs.writeFileSync(f,src.replace('__MODE__',m));await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:process.argv[3]+'_'+m+'.png'});}
await b.close()})();
