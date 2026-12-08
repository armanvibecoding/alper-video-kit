scene("u6");
dimIn(L(469.62), 0.3);
const tiles = document.getElementById("u6tiles"), holes = document.getElementById("u6holes");
for (let i = 0; i < 26; i++) { const h = document.createElement("div"); h.style.cssText = `position:absolute; left:${20 + i * 51}px; top:12px; width:26px; height:18px; border-radius:4px; background:#050506`; holes.appendChild(h); const h2 = h.cloneNode(); h2.style.top = "300px"; holes.appendChild(h2); }
const shades = ["#2b2b30", "#3a2a24", "#26262b", "#41302a", "#2e2e33"];
const T = [];
for (let i = 0; i < 5; i++) {
  const d = document.createElement("div");
  d.className = "u6t"; d.style.cssText = `position:absolute; left:${40 + i * 256}px; top:48px; width:236px; height:234px; border-radius:14px; background:linear-gradient(160deg, ${shades[i]}, #111113); box-shadow: inset 0 0 0 2px rgba(255,255,255,0.08)`;
  d.innerHTML = `<div style="position:absolute; left:18px; bottom:20px; width:${80 + i * 22}px; height:12px; border-radius:6px; background:${i === 2 ? "#f4845d" : "rgba(255,255,255,0.22)"}"></div><svg viewBox="0 0 60 60" style="position:absolute; left:88px; top:70px; width:60px; height:60px"><path d="M18 10 L50 30 L18 50 Z" fill="rgba(245,245,244,0.35)" /></svg>`;
  tiles.appendChild(d); T.push(d);
}
gsap.set("#u6strip", { rotationX: 24, rotationY: -10 });
sceneIn("u6", L(469.65), "fly");
drift("u6", L(469.65), L(476.3), { rotationY: 6 }, { rotationY: -6 });
tl.fromTo(".u6t", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.4, ease: "expo.out", stagger: 0.07 }, L(469.75));
wordsIn("#u6a", [469.80, 470.40], 0.36);
tl.to("#u6a", { opacity: 0, y: 24, duration: 0.15, ease: "power2.in" }, L(471.22));
// kurguyu: reorder tiles
const order = [3, 0, 4, 1, 2];
order.forEach((slot, i) => tl.to(T[i], { x: (slot - i) * 256, y: i % 2 ? -50 : 50, duration: 0.25, ease: "power2.in" }, L(471.44) + i * 0.03));
order.forEach((slot, i) => tl.to(T[i], { y: 0, duration: 0.25, ease: "power2.out" }, L(471.72) + i * 0.03));
wordsIn("#u6b", [471.52, 472.28], 0.34);
// akışı: playhead runs
tl.fromTo("#u6head", { x: 0 }, { x: 1250, duration: 0.6, ease: "power2.inOut" }, L(472.28));
tl.to("#u6b", { opacity: 0, y: 24, duration: 0.15, ease: "power2.in" }, L(472.8));
// reklam: strip collapses into a 9:16 ad frame
wordsIn("#u6c", [473.06, 473.44], 0.34);
tl.to("#u6strip", { scaleX: 0.2, scaleY: 1.4, rotationX: 0, rotationY: 0, x: 180, y: -40, opacity: 0, duration: 0.5, ease: "power3.inOut" }, L(473.0));
const ads = document.getElementById("u6ads");
const looks = [
  '<div style="position:absolute; left:26px; right:26px; top:40px; height:56px; border-radius:10px; background:#f4845d"></div><div style="position:absolute; left:26px; top:120px; width:180px; height:14px; border-radius:7px; background:rgba(255,255,255,0.3)"></div>',
  '<div style="position:absolute; left:0; right:0; top:0; height:50%; background:#2f2f35"></div><div style="position:absolute; left:0; right:0; bottom:0; height:50%; background:#3d2a22"></div><div style="position:absolute; left:26px; bottom:40px; width:160px; height:14px; border-radius:7px; background:#f5f5f4"></div>',
  '<div style="position:absolute; left:60px; top:120px; width:140px; height:140px; border-radius:50%; border:10px solid #f4845d"></div><div style="position:absolute; left:26px; bottom:40px; width:200px; height:14px; border-radius:7px; background:rgba(255,255,255,0.3)"></div>',
];
const A = looks.map((html, i) => {
  const d = document.createElement("div");
  d.className = "reel"; d.style.cssText = "left:1050px; top:440px; width:260px; height:462px; border-radius:24px";
  d.innerHTML = html + '<svg viewBox="0 0 60 60" style="position:absolute; left:100px; top:200px; width:60px; height:60px"><path d="M18 10 L50 30 L18 50 Z" fill="#f5f5f4" /></svg>';
  ads.appendChild(d); gsap.set(d, { opacity: 0 }); return d;
});
tl.fromTo(A[1], { opacity: 0, scale: 0.5, z: -400 }, { opacity: 1, scale: 1, z: 0, duration: 0.5, ease: "expo.out" }, L(473.3));
tl.to("#u6c", { opacity: 0, duration: 0.03 }, L(474.58)); // hard swap before "farklı"
// farklı tarzlarda: three looks fan out
tl.fromTo(A[0], { opacity: 0 }, { opacity: 1, x: -330, rotation: -8, duration: 0.5, ease: "expo.out" }, L(474.9));
tl.fromTo(A[2], { opacity: 0 }, { opacity: 1, x: 330, rotation: 8, duration: 0.5, ease: "expo.out" }, L(475.3));
wordsIn("#u6d", [474.64, 474.98], 0.34);
sceneOut("u6", L(476.2), "fly");
dimOut(L(476.3), 0.35);
sfx(469.65, "whoosh", -30); sfx(471.44, "click", -31); sfx(472.28, "whoosh-short", -31); sfx(473.3, "pop", -30); sfx(474.9, "click-soft", -31); sfx(475.3, "click-soft", -31);
