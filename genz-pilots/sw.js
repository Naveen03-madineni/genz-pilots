const CACHE = "genz-pilots-v96";
const ASSETS = [
  "./",
  "./index.html",
  "./css/style.css",
  "./js/app.js",
  "./js/hub.js",
  "./js/questions.js",
  "./js/concept-videos.js",
  "./manifest.json",
  "./icons/icon.svg",
  "./icons/icon-192.png",
  "./icons/icon-512.png",
  "./icons/airliner.svg",
  "./icons/airliner-far.svg",
  "./icons/ga-plane.svg",
  "./icons/helicopter.svg",
  "./icons/glider.svg",
  "./icons/balloon.svg",
  "./icons/seaplane.svg",
  "./posters/dgca-updates.svg",
  "./posters/flying-schools.svg",
  "./posters/pilot-booking.svg",
];

self.addEventListener("install", (event) => {
  self.skipWaiting();
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(ASSETS)));
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);
  if (url.pathname.startsWith("/api/")) return;
  event.respondWith(
    fetch(event.request)
      .then((response) => {
        const copy = response.clone();
        caches.open(CACHE).then((cache) => cache.put(event.request, copy));
        return response;
      })
      .catch(() => caches.match(event.request))
  );
});

self.addEventListener("message", (event) => {
  const data = event.data || {};
  if (data.type !== "dgca-notify") return;
  event.waitUntil(
    self.registration.showNotification(data.title || "Genz Pilots · DGCA update", {
      body: data.body || "A new official DGCA notice is available.",
      icon: "./icons/icon-192.png",
      badge: "./icons/icon-192.png",
    })
  );
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  event.waitUntil(
    self.clients.matchAll({ type: "window", includeUncontrolled: true }).then((windows) => {
      if (windows.length) {
        windows[0].focus();
        return;
      }
      return self.clients.openWindow("/");
    })
  );
});
