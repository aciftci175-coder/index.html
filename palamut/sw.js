// İrtifa: internetsiz çalışma. Sürümü kaynak/surum.py yazar.
const V='da4803c6b5',CACHE='palamut-'+V;
const ASSETS=['atlas.webp','ground.webp','station.webp','saira-latin-600.woff2','saira-latin-800.woff2','saira-latin-ext-600.woff2','saira-latin-ext-800.woff2',...[0,1,2,3,4].flatMap(i=>['sky'+i+'.webp','bark'+i+'.webp'])].map(f=>'assets/'+f+'?v='+V);
const FILES=['./','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png',...ASSETS];
const fill=async()=>{const c=await caches.open(CACHE);await Promise.all(FILES.map(async f=>{if(!await c.match(f))await c.add(new Request(f,{cache:'reload'}))}))};
self.addEventListener('install',e=>e.waitUntil(fill().then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('palamut-')&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
// aynı sitedeki başka bir oyun önbelleği silerse her açılışta eksikler tamamlanır
self.addEventListener('message',e=>{if(e.data==='fill')e.waitUntil(fill().catch(()=>{}))});
self.addEventListener('fetch',e=>{
  const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin)return;
  // sayfa: önce ağ (hep güncel), olmazsa önbellek
  if(q.mode==='navigate'){e.respondWith(fetch(q,{cache:'no-store',signal:AbortSignal.timeout(4000)}).then(r=>{if(!r.ok)throw 0;const c=r.clone();e.waitUntil(caches.open(CACHE).then(x=>x.put('./',c)));return r}).catch(async()=>await caches.match('./',{cacheName:CACHE})||fetch(q)));return}
  // görseller sürüm numaralı: önce önbellek
  e.respondWith(caches.match(q,{cacheName:CACHE}).then(m=>m||fetch(q)));
});
