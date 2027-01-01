// Service Worker: macht die App offline nutzbar.
// Strategie: HTML zuerst frisch aus dem Netz laden (Updates sofort sichtbar). Kommt binnen
// WARTEZEIT nichts Brauchbares, startet die gespeicherte Fassung; die neue wird im Hintergrund
// abgelegt und erscheint beim nächsten Start. Übrige Dateien Cache-First.
const CACHE = 'kana-dojo-v43';
const WARTEZEIT = 2500; // Millisekunden
const CORE = ['./', './index.html', './manifest.json', './icon-192.png', './icon-512.png', './icon-maskable-192.png', './icon-maskable-512.png', './puzzle.jpg',
  './fonts/noto-serif-jp.woff2', './fonts/zen-antique-soft.woff2',
  './start/ibj-logo.webp', './start/pagode.webp', './start/torii.webp', './start/schrein.webp', './start/burg.webp', './start/garten.webp'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;

  // Seitenaufruf der App: Netz mit Zeitgrenze, sonst die gespeicherte Seite
  if (e.request.mode === 'navigate') {
    const pfad = new URL(e.request.url).pathname;
    const start = new URL('./', self.registration.scope).pathname;
    // Andere Seiten (z. B. Datenschutz) nie als Startseite ablegen
    if (pfad !== start && pfad !== start + 'index.html') return;

    const netz = fetch(e.request).then(async res => {
      if (res.ok) { // nur echte Seiten speichern, keine Fehlerseiten
        const kopie = res.clone();
        await res.clone().blob(); // erst fertig, wenn die Seite ganz da ist (Netz kann mittendrin hängen)
        await caches.open(CACHE).then(c => c.put('./index.html', kopie)).catch(() => {}); // Speicher voll: trotzdem starten
      }
      return res;
    });
    e.waitUntil(netz.catch(() => {})); // lädt im Hintergrund fertig, auch wenn schon gestartet wurde
    e.respondWith((async () => {
      const frist = new Promise(r => setTimeout(r, WARTEZEIT));
      const res = await Promise.race([netz.catch(() => null), frist]);
      // opaqueredirect = Weiterleitung, z. B. nach einem Domain-Umzug: an den Browser durchreichen
      if (res && (res.ok || res.type === 'opaqueredirect')) return res;
      return (await caches.match('./index.html')) || netz;
    })());
    return;
  }

  // Übrige Dateien (Icons, Manifest, Schriften): Cache zuerst
  e.respondWith(
    caches.match(e.request).then(hit => {
      if (hit) return hit;
      return fetch(e.request).then(res => {
        if (res.ok && new URL(e.request.url).origin === location.origin) {
          const clone = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, clone));
        }
        return res;
      }).catch(() => caches.match('./index.html'));
    })
  );
});
