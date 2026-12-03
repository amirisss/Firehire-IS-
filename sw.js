const V='fh-v1',CORE=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png'],EXTRA=/*PRE*/[]/*END*/;
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(V);await Promise.all(CORE.map(u=>c.add(u).catch(()=>{})));
await Promise.all(EXTRA.map(async u=>{try{await c.put(u,await fetch(new Request(u,{mode:/^http/.test(u)?'no-cors':'same-origin'})))}catch(x){}}));self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k!==V)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||/\.apk(\?|$)/.test(r.url))return;
e.respondWith((async()=>{const c=await caches.open(V),hit=await c.match(r,{ignoreSearch:true});
const net=fetch(r).then(res=>{if(res&&(res.ok||res.type==='opaque'))c.put(r,res.clone());return res}).catch(()=>null);
if(hit){e.waitUntil(net);return hit}const res=await net;return res||(r.mode==='navigate'?await c.match('index.html'):Response.error())})())});
