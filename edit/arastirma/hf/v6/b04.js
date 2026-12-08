scene("c4");
const mer = document.getElementById("c4mer");
const ms = []; for (let i = 0; i < 6; i++) ms.push(mk("ellipse", { cx: 250, cy: 250, rx: 10, ry: 200 }, mer));
const rot = { a: 0 };
const upd = () => ms.forEach((m, i) => { const ang = (rot.a + i * 30) * Math.PI / 180; m.setAttribute("rx", Math.abs(Math.cos(ang) * 200).toFixed(1)); });
upd();
tl.fromTo(rot, { a: 0 }, { a: 150, duration: 3.6, ease: "none", onUpdate: upd }, L(233.55));
const C = [["İspanya", 234.35, [190, 170]], ["Almanya", 235.03, [232, 132]], ["Amerika", 235.83, [120, 200]], ["Avustralya", 236.77, [360, 330]]];
const lab = document.getElementById("c4lab");
C.forEach(([name, t, p], k) => {
  const d = document.createElement("div");
  d.className = "hero"; d.style.cssText = "left: 40px; top: 10px; font-size: 132px"; d.textContent = name;
  if (k === 1 || k === 3) d.classList.add("acc");
  lab.appendChild(d);
  gsap.set(d, { opacity: 0 });
  tl.fromTo(d, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.15, ease: "power3.out" }, L(t)); // v8: no blur entry
  const tOut = k < C.length - 1 ? C[k + 1][1] - 0.2 : 237.0;
  tl.to(d, { opacity: 0, duration: 0.05 }, L(tOut)); // clean swap, stays inside the band
  const pin = mk("g", {}, document.getElementById("c4pins"));
  mk("circle", { cx: p[0], cy: p[1], r: 13, fill: "#f4845d" }, pin);
  const ring = mk("circle", { cx: p[0], cy: p[1], r: 13, fill: "none", stroke: "#f4845d", "stroke-width": 4 }, pin);
  gsap.set(pin, { opacity: 0 });
  tl.fromTo(pin, { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.3, ease: "bounce.out" }, L(t));
  tl.fromTo(ring, { attr: { r: 13 }, opacity: 1 }, { attr: { r: 60 }, opacity: 0, duration: 0.6, ease: "power2.out" }, L(t + 0.2));

});
sceneIn("c4", L(233.55), "whip");
drift("c4", L(233.55), L(237.0), { rotationY: -12 }, { rotationY: 8 });
gsap.set("#c4k", { opacity: 0 });
tl.set("#c4k", { opacity: 1 }, L(233.62));
sceneOut("c4", L(237.0), "fade");
sfx(233.55, "whoosh-short", -28);
sfx(234.35, "click-soft", -31); sfx(235.03, "click-soft", -31); sfx(235.83, "click-soft", -31); sfx(236.77, "click-soft", -31);
