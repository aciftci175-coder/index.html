// Futbol Kariyer Yolu: çevrimdışı çalışma. Sürüm 20261130082449
const CACHE='kariyer-yolu-20261130082449';
const FILES=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting()))});
const FONTS='kariyer-fontlar';
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==FONTS).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
// Önce önbellek: oyun çevrim dışı da anında açılır. Arka planda ağdan yenilenir; yeni sürümü sayfa version.json ile fark edip yeniler.
self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET')return;
  const url=new URL(req.url);
  if(url.origin!==location.origin){
    if(/(^|\.)fonts\.(googleapis|gstatic)\.com$/.test(url.hostname))e.respondWith(caches.open(FONTS).then(c=>c.match(req).then(m=>{
      const net=fetch(req).then(r=>{if(r&&(r.ok||r.type==='opaque'))c.put(req,r.clone());return r}).catch(()=>m);
      return m||net})));
    return;
  }
  if(url.pathname.endsWith('version.json'))return;
  e.respondWith(caches.open(CACHE).then(c=>c.match(req,{ignoreSearch:true}).then(m=>{
    const net=fetch(req,{cache:'no-store'}).then(r=>{if(r.ok)c.put(req,r.clone());return r}).catch(()=>null);
    if(m){e.waitUntil(net);return m}
    return net.then(r=>r||c.match('index.html')).then(r=>r||new Response('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0;background:#07130e;color:#e6efe8;font:16px system-ui;display:grid;place-items:center;min-height:100vh;text-align:center;padding:24px"><div><h2>Bağlantı yok</h2><p>Oyunun ilk açılışı için internet gerekir. Bağlanınca bu sayfayı yenile.</p></div>',{status:503,headers:{'content-type':'text/html; charset=utf-8'}}))})));
});
