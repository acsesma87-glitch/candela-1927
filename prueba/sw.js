const C='altamar-prueba-v232';
const F=["./","index.html","viaje.html","herramientas.html","altamar.html","manifest.webmanifest","icon-192.png","icon-512.png","icon-180.png"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});

self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url),same=u.origin===location.origin,nav=e.request.mode==='navigate';
e.respondWith((async()=>{
  try{let r=await fetch(same?new Request(e.request.url,{cache:'no-cache'}):e.request);
    if(r.redirected&&nav)r=new Response(await r.blob(),{status:r.status,statusText:r.statusText,headers:r.headers});
    if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp)).catch(()=>{})}
    return r}
  catch(_){
    const m=await caches.match(e.request,{ignoreSearch:true})||(nav&&await caches.match(u.pathname.endsWith('altamar.html')?'altamar.html':'./',{ignoreSearch:true}));
    if(m)return m;
    try{return await fetch(e.request)}catch(_){}
    return new Response('<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><body style="background:#111;color:#eee;font:20px Georgia,serif;text-align:center;padding:60px 20px">No se ha podido cargar. Comprueba la conexión y recarga la página.<br><br><button onclick="location.reload()" style="font:20px Georgia,serif;padding:10px 24px">Recargar</button></body>',{headers:{'content-type':'text/html; charset=utf-8'}})}
})())});
