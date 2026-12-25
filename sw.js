// Lila: çevrimdışı çalışma. Kabuk dosyaları sürümlü, resim ve sesler kalıcı ambarda.
const K='lila-kabuk-4',M='lila-ambar-3';
const KABUK=["./", "index.html", "stil.css?s=4", "manifest.json", "simge/192.png", "veri.js?s=4", "arac.js?s=4", "ses.js?s=4", "bebek.js?s=4", "gorev.js?s=4", "oyun.js?s=4", "kasaba.js?s=4", "buyuk.js?s=4"];
self.addEventListener('install',e=>e.waitUntil(caches.open(K).then(c=>c.addAll(KABUK.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(l=>Promise.all(l.filter(x=>x.startsWith('lila-')&&x!==K&&x!==M).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url);if(u.origin!==location.origin)return;
  if(q.mode==='navigate'){e.respondWith(fetch(q).then(r=>{if(r.ok){const k=r.clone();caches.open(K).then(c=>c.put('index.html',k));}return r;}).catch(()=>caches.match('index.html')));return;}
  if(/\/(i|p|f)\//.test(u.pathname)){e.respondWith(caches.open(M).then(async c=>{const v=await c.match(q);if(v)return v;const r=await fetch(q);if(r.ok&&r.status===200)c.put(q,r.clone()).catch(()=>{});return r;}));return;}
  e.respondWith(caches.match(q).then(v=>v||fetch(q)));});
