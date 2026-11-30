// Eski /futbol/ adresine kayıtlı servis çalışanını temizler ve oyunu yeni adrese (nusi) yönlendirir.
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  const ks=await caches.keys();await Promise.all(ks.map(k=>caches.delete(k)));
  await self.registration.unregister();
  const to=new URL('../nusi/',self.registration.scope).href;
  const cs=await self.clients.matchAll({type:'window'});cs.forEach(c=>{try{c.navigate(to)}catch(err){}});
})()));
