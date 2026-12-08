scene("c2");
// sub-scores shown on the card: 15, 20, 14, 15, 15 = 79
const segs = [15, 20, 14, 15, 15];
let acc = 0;
segs.forEach((v, i) => {
  const c = mk("circle", { cx: 260, cy: 260, r: 200, fill: "none", stroke: i % 2 ? "#f5f5f4" : "#f4845d", "stroke-width": 44, pathLength: 100, "stroke-dasharray": "0 100", transform: `rotate(${-90 + acc * 3.6 + 0.6} 260 260)`, class: "c2s" }, document.getElementById("c2segs"));
  tl.fromTo(c, { attr: { "stroke-dasharray": "0 100" } }, { attr: { "stroke-dasharray": `${v - 1.2} ${101.2 - v}` }, duration: 0.32, ease: "power2.out" }, L(185.0) + i * 0.24);
  acc += v;
});
const n2 = { v: 0 }; const n2el = document.getElementById("c2num");
tl.fromTo(n2, { v: 0 }, { v: 79, duration: 1.3, ease: "power2.out", onUpdate: () => { n2el.textContent = Math.round(n2.v); } }, L(185.0));
sceneIn("c2", L(184.12), "rise");
drift("c2", L(184.12), L(186.9), { rotationY: -14, rotationX: 6 }, { rotationY: 8, rotationX: 0 });
tl.fromTo("#c2ring", { rotation: -40, scale: 0.8 }, { rotation: 0, scale: 1, duration: 0.8, ease: "expo.out" }, L(184.12));
wordsIn("#c2a", [184.34, 184.52]);
tl.to("#c2a", { opacity: 0, y: -24, duration: 0.15, ease: "power2.in" }, L(184.82));
wordsIn("#c2b", [185.00, 185.26, 185.46, 185.60], 0.34);
sceneOut("c2", L(186.85), "sink");
sfx(184.12, "whoosh-short", -29); sfx(185.0, "pop", -30); sfx(186.0, "ping", -32);
