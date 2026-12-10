// Offline support: the whole app is cached on first visit.
// Bump CACHE when you add/replace images so phones re-download them.
const CACHE = "workout-v6";
const FILES = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "img/Bench_Dips-0.svg", "img/Bench_Dips-1.svg", "img/Bodyweight_Squat-0.svg", "img/Bodyweight_Squat-1.svg", "img/Bodyweight_Walking_Lunge-0.svg", "img/Bodyweight_Walking_Lunge-1.svg", "img/Butt_Lift_Bridge-0.svg", "img/Butt_Lift_Bridge-1.svg", "img/Crossover_Reverse_Lunge-0.svg", "img/Crossover_Reverse_Lunge-1.svg", "img/Dead_Bug-0.svg", "img/Dead_Bug-1.svg", "img/Decline_Push-Up-0.svg", "img/Decline_Push-Up-1.svg", "img/Flat_Bench_Lying_Leg_Raise-0.svg", "img/Flat_Bench_Lying_Leg_Raise-1.svg", "img/Freehand_Jump_Squat-0.svg", "img/Freehand_Jump_Squat-1.svg", "img/Incline_Push-Up-0.svg", "img/Incline_Push-Up-1.svg", "img/Inverted_Row-0.svg", "img/Inverted_Row-1.svg", "img/Lateral_Bound-0.svg", "img/Lateral_Bound-1.svg", "img/Mountain_Climbers-0.svg", "img/Mountain_Climbers-1.svg", "img/Plank-0.svg", "img/Plank-1.svg", "img/Plyo_Push-up-0.svg", "img/Plyo_Push-up-1.svg", "img/Push-Up_Wide-0.svg", "img/Push-Up_Wide-1.svg", "img/Pushups-0.svg", "img/Pushups-1.svg", "img/Side_Bridge-0.svg", "img/Side_Bridge-1.svg", "img/Single_Leg_Glute_Bridge-0.svg", "img/Single_Leg_Glute_Bridge-1.svg", "img/Split_Squats-0.svg", "img/Split_Squats-1.svg", "img/Step-up_with_Knee_Raise-0.svg", "img/Step-up_with_Knee_Raise-1.svg", "img/Superman-0.svg", "img/Superman-1.svg", "img/fig-archer-pushup-0.svg", "img/fig-archer-pushup-1.svg", "img/fig-bird-dog-0.svg", "img/fig-bird-dog-1.svg", "img/fig-hollow-hold-0.svg", "img/fig-hollow-hold-1.svg", "img/fig-pike-pushup-0.svg", "img/fig-pike-pushup-1.svg", "img/fig-pistol-squat-0.svg", "img/fig-pistol-squat-1.svg", "img/fig-towel-curl-0.svg", "img/fig-towel-curl-1.svg", "img/fig-towel-row-0.svg", "img/fig-towel-row-1.svg"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {cache: "reload"})))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  if (e.request.mode === "navigate") { // page: network first so updates arrive, cache when offline
    e.respondWith(fetch(e.request, {cache: "no-cache"}).then(r => { caches.open(CACHE).then(c => c.put("index.html", r.clone())); return r; })
      .catch(() => caches.match("index.html")));
  } else { // images, icons: cache first
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
  }
});
