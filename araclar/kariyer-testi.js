// Tam kariyer testi: node araclar/kariyer-testi.js   (once: python3 kaynak/build.py)
// Cikti: sezon sayisi, sayfa hatasi, NaN/undefined, rakip karti, ekran goruntuleri (araclar/cikti/)
const path=require('path'),fs=require('fs');
const {chromium}=require('playwright');
const root=path.resolve(__dirname,'..'),out=path.join(__dirname,'cikti');fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:390,height:844}});
const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.goto('file://'+root+'/nusi/index.html');await pg.waitForTimeout(800);
await pg.click('#go');
const sel=['#toEnd','#goalGo','.pk-skip','#bdoOk','#evgo','.evbtn','.paper button','.sheet [data-pick]'];
for(let i=0;i<600;i++){
  if(await pg.$('.gz'))break;
  let hit=false;
  for(const s of sel){const e=await pg.$(s);if(e&&await e.isVisible()){try{await e.click({timeout:1500});hit=true;break}catch(_){}}}
  await pg.waitForTimeout(hit?120:300);
}
const info=await pg.evaluate(()=>({sezon:P.seasons.length,bitti:P.done,haber:P.news.length,rakip:!!P.rival}));
const txt=await pg.evaluate(()=>document.body.innerText);
console.log(JSON.stringify(info),'NaN/undefined:',/NaN|undefined/.test(txt),'hatalar:',errs);
await pg.screenshot({path:out+'/bitis.png'});
await b.close();process.exit(errs.length||/NaN|undefined/.test(txt)||info.sezon!==22?1:0)})();
