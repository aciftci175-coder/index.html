// Cevrimdisi acilis testi: node araclar/cevrimdisi-testi.js
const http=require('http'),fs=require('fs'),path=require('path');
const {chromium}=require('playwright');
const dir=path.resolve(__dirname,'..','nusi');
const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json'};
const srv=http.createServer((q,r)=>{let p=path.join(dir,q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';
 fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':mime[path.extname(p)]||'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
 const url='http://localhost:'+srv.address().port+'/index.html';
 const b=await chromium.launch();const c=await b.newContext();const pg=await c.newPage();
 await pg.goto(url);await pg.evaluate(()=>navigator.serviceWorker.ready);await pg.waitForTimeout(1500);
 await c.setOffline(true);await pg.reload();await pg.waitForTimeout(800);
 const ok=!!await pg.$('#go');console.log('cevrimdisi acildi:',ok);
 await b.close();srv.close();process.exit(ok?0:1)});
