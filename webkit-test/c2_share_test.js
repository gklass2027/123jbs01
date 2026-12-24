
const { webkit } = require('playwright');
const fs = require('fs');
(async()=>{
  const b = await webkit.launch();
  const p = await b.newPage();
  const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
  await p.goto('http://127.0.0.1:8000/agent.html');
  await p.waitForFunction(()=>window.__agent&&window.__agent.ready);
  await p.setInputFiles('#filepick', ['../zero-day-lab/samples/contact.vcf','../zero-day-lab/samples/photo.png']);
  await p.waitForTimeout(2500);
  const lines=fs.readFileSync('../zero-day-lab/reports/beacon_log.jsonl','utf8').trim().split('\n');
  const res=lines.map(l=>{try{return JSON.parse(l).json}catch(e){return null}}).filter(j=>j&&j.cmd==='pull:share').slice(-1);
  console.log('SHARE =>', JSON.stringify(res[0]&&res[0].result,null,1).slice(0,700));
  console.log('ERRS:',JSON.stringify(errs));
  await p.screenshot({path:'share_result.png',fullPage:true});
  await b.close();
})().catch(e=>{console.error('FATAL',e);process.exit(1)});
