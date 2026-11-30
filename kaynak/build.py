import re,time,json
import os
S=os.path.dirname(os.path.abspath(__file__))+'/'
src=open(S+'oyun.html').read().replace('/*PENALTI_JS*/',open(S+'penalti.js').read()); logos=open(S+'logos.json').read(); troph=open(S+'trophies.json').read()
D=os.path.abspath(S+'../nusi')+'/'
old=open(D+'index.html').read()
head=old[:old.index('<script>window.LOGOS_INLINE=')]
BUILD=time.strftime('%Y%m%d%H%M%S')
tail=f'''
<script>
/* Uygulama güncelleme: her açılışta ve uygulamaya dönüldüğünde yeni sürümü kontrol et */
(function(){{
  var BUILD='{BUILD}',busy=false;
  function reloadNow(){{if(busy)return;busy=true;try{{sessionStorage.setItem('fky.autocont','1')}}catch(e){{}}location.reload()}}
  function swUpdate(build){{
    navigator.serviceWorker.getRegistration().then(function(g){{
      if(!g)return;
      var done=false;
      function go(){{if(done)return;done=true;try{{sessionStorage.setItem('fky.reloadedFor',build)}}catch(e){{}}reloadNow()}}
      function watch(w){{if(!w)return;if(w.state==='activated')return go();w.addEventListener('statechange',function(){{if(w.state==='activated')go()}})}}
      g.addEventListener('updatefound',function(){{watch(g.installing)}});
      g.update().then(function(){{watch(g.installing||g.waiting)}}).catch(function(){{}});
    }}).catch(function(){{}});
  }}
  function check(){{
    if(!('serviceWorker' in navigator))return;
    fetch('version.json?t='+Date.now(),{{cache:'no-store'}}).then(function(r){{return r.ok?r.json():null}}).then(function(v){{
      if(v&&v.build&&v.build!==BUILD){{
        try{{if(sessionStorage.getItem('fky.reloadedFor')===v.build)return}}catch(e){{}}
        // önce yeni sürüm indirilip hazırlanır; internet kesilirse eski sürüm bozulmaz
        swUpdate(v.build);
      }}
    }}).catch(function(){{}});
  }}
  if('serviceWorker' in navigator){{
    window.addEventListener('load',function(){{navigator.serviceWorker.register('sw.js',{{updateViaCache:'none'}}).catch(function(){{}})}});
  }}
  window.addEventListener('load',check);
  document.addEventListener('visibilitychange',function(){{if(document.visibilityState==='visible')check()}});
}})();
</script>
</body>
</html>
'''
open(D+'index.html','w').write(head+'<script>window.LOGOS_INLINE='+logos+';window.TROPHIES_INLINE='+troph+';</script>\n'+src+tail)
open(D+'version.json','w').write(json.dumps({'build':BUILD}))
h2=head.replace('<link rel="manifest" href="manifest.webmanifest">\n','').replace('href="icon-192.png"','href="nusi/icon-192.png"').replace('href="apple-touch-icon.png"','href="nusi/apple-touch-icon.png"')
open(os.path.abspath(S+'../futbol-kariyer.html'),'w').write(h2+'<script>window.LOGOS_INLINE='+logos+';window.TROPHIES_INLINE='+troph+';</script>\n'+src+'\n</body>\n</html>\n')
open(D+'sw.js','w').write(f'''// Futbol Kariyer Yolu: çevrimdışı çalışma. Sürüm {BUILD}
const CACHE='kariyer-yolu-{BUILD}';
const FILES=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(f,{{cache:'reload'}})))).then(()=>self.skipWaiting()))}});
const FONTS='kariyer-fontlar';
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==FONTS).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
// Önce önbellek: oyun çevrim dışı da anında açılır. Arka planda ağdan yenilenir; yeni sürümü sayfa version.json ile fark edip yeniler.
self.addEventListener('fetch',e=>{{
  const req=e.request;if(req.method!=='GET')return;
  const url=new URL(req.url);
  if(url.origin!==location.origin){{
    if(/(^|\\.)fonts\\.(googleapis|gstatic)\\.com$/.test(url.hostname))e.respondWith(caches.open(FONTS).then(c=>c.match(req).then(m=>{{
      const net=fetch(req).then(r=>{{if(r&&(r.ok||r.type==='opaque'))c.put(req,r.clone());return r}}).catch(()=>m);
      return m||net}})));
    return;
  }}
  if(url.pathname.endsWith('version.json'))return;
  e.respondWith(caches.open(CACHE).then(c=>c.match(req,{{ignoreSearch:true}}).then(m=>{{
    const net=fetch(req,{{cache:'no-store'}}).then(r=>{{if(r.ok)c.put(req,r.clone());return r}}).catch(()=>null);
    if(m){{e.waitUntil(net);return m}}
    return net.then(r=>r||c.match('index.html')).then(r=>r||new Response('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0;background:#07130e;color:#e6efe8;font:16px system-ui;display:grid;place-items:center;min-height:100vh;text-align:center;padding:24px"><div><h2>Bağlantı yok</h2><p>Oyunun ilk açılışı için internet gerekir. Bağlanınca bu sayfayı yenile.</p></div>',{{status:503,headers:{{'content-type':'text/html; charset=utf-8'}}}}))}})));
}});
''')
print('build',BUILD)
