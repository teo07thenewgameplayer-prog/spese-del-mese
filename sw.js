// Tiene una copia dell'app sul dispositivo, così si apre anche senza internet.
// Le spese non passano di qui: stanno nel localStorage del telefono.
const NOME = 'spese-app-', CACHE = NOME + '1.9';
const FILE = ['./', 'manifest.webmanifest', 'fonts/figtree-400.woff2', 'fonts/figtree-500.woff2', 'fonts/figtree-600.woff2', 'fonts/figtree-700.woff2', 'icone/icona-192.png', 'icone/icona-512.png', 'icone/apple-touch-icon.png', 'video/guida.jpg', 'video/guida-en.jpg', 'video/guida-fr.jpg', 'video/guida-de.jpg', 'video/guida-es.jpg', 'video/piano.jpg', 'video/piano-en.jpg', 'video/piano-fr.jpg', 'video/piano-de.jpg', 'video/piano-es.jpg', 'manifest-en.webmanifest', 'manifest-fr.webmanifest', 'manifest-de.webmanifest', 'manifest-es.webmanifest'];

self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILE)).then(() => self.skipWaiting())));

self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(k => Promise.all(k.filter(n => n.startsWith(NOME) && n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())));

self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || new URL(r.url).origin !== location.origin || r.url.includes('.mp4')) return; // i video si vedono solo online
  if (r.mode === 'navigate') { // prima la versione nuova, poi quella salvata
    e.respondWith((async () => {
      const c = await caches.open(CACHE);
      try {
        const n = await fetch(r.url, { cache: 'no-cache', signal: AbortSignal.timeout(4000) });
        if (n.ok) await c.put('./', n.clone());
        return n;
      } catch { return (await c.match('./')) || Response.error(); }
    })());
  } else e.respondWith(caches.open(CACHE).then(async c => (await c.match(r)) || fetch(r)));
});
