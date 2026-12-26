/* Con conexión trae siempre la última versión; sin conexión usa la guardada. Los datos no pasan por acá. */
const C='mi-mes-app',F=['./','manifest.webmanifest','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;
 e.respondWith((async()=>{const c=await caches.open(C),k=e.request.mode==='navigate'?'./':e.request;
  try{const r=await fetch(e.request,{cache:'no-cache',signal:AbortSignal.timeout(4000)});if(r.ok)c.put(k,r.clone());return r}
  catch{return(await c.match(k,{ignoreSearch:true}))||Response.error()}})())});
