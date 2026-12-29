/* Hors connexion : l'appli reste utilisable. En ligne, on prend toujours la version du site ; la copie ne sert qu'en secours. */
const V='aop-17fdcd54fa',FICHIERS=['./','config.js','compte.js','liste-amf.js','fonts/outfit.woff2','logo.svg','manifest.webmanifest'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(FICHIERS.map(f=>new Request(f,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('aop-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const base=new URL('./',self.location).href,u=e.request.url.split(/[?#]/)[0];
  if(e.request.method!=='GET'||!u.startsWith(base)||!FICHIERS.includes(u.slice(base.length)||'./'))return;
  const copie=()=>caches.open(V).then(c=>c.match(u));
  const reseau=fetch(e.request.url,{cache:'no-cache'}).then(r=>{if(!r.ok)throw r;const d=r.clone();e.waitUntil(caches.open(V).then(c=>c.put(u,d)));return r});
  const attente=new Promise(ok=>setTimeout(()=>copie().then(c=>c&&ok(c)),2500));
  e.respondWith(Promise.race([reseau,attente]).catch(()=>copie().then(c=>c||Response.error())));
});
