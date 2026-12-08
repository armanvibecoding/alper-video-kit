// block o1: F32.4-51.6, assistant (orb) section 1 - the program screen is empty, so full hero graphics.
// The dim continues from b01 (no flash). Word times from the on-screen karaoke + VAD chunks.
gsap.set("#dim", { opacity: 1 });
tl.set("#dim", { opacity: 1 }, 0);
["oa", "ob", "oc", "od", "oe", "of"].forEach(scene);
let seed = 0x51f15e;
const rnd = () => { seed = (Math.imul(1664525, seed) + 1013904223) >>> 0; return seed / 4294967296; };

// ---------- OA voice command ----------
const bars = document.getElementById("oaBars");
const NB = 30;
for (let i = 0; i < NB; i++) mk("rect", { x: i * 25.5, y: 150, width: 14, height: 40, rx: 7, class: "oab" }, bars);
sceneIn("oa", L(32.4), "pop");
drift("oa", L(32.4), L(36.2), { rotationY: 6, rotationX: 2 }, { rotationY: -4, rotationX: 0 });
gsap.set("#oaOrb", { opacity: 0 });
gsap.set("#oaChip", { opacity: 0 });
// speech-like bar motion while Alper speaks (32.4-33.9), deterministic heights
for (let k = 0; k < 9; k++) {
  const t = L(32.4) + k * 0.17;
  document.querySelectorAll(".oab").forEach((b, i) => {
    const env = Math.sin(((i + 0.5) / NB) * Math.PI);
    const h = 30 + env * (60 + rnd() * 230);
    tl.to(b, { attr: { height: h, y: 170 - h / 2 }, duration: 0.17, ease: "sine.inOut" }, t);
  });
}
tl.to(".oab", { attr: { height: 14, y: 163 }, duration: 0.3, ease: "power2.inOut", stagger: { each: 0.01, from: "center" } }, L(33.95));
tl.to("#oaWave", { opacity: 0, scale: 0.6, duration: 0.3, ease: "power2.in", transformOrigin: "50% 50%" }, L(34.2));
tl.fromTo("#oaOrb", { opacity: 0, scale: 0.5, z: -400 }, { opacity: 1, scale: 1, z: 0, duration: 0.6, ease: "expo.out" }, L(34.3));
tl.fromTo("#oaRing", { strokeDashoffset: 1571 }, { strokeDashoffset: 0, duration: 1.7, ease: "power1.inOut" }, L(34.4));
tl.fromTo("#oaCore", { scale: 0.85, svgOrigin: "300 300" }, { scale: 1.08, svgOrigin: "300 300", duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: 3 }, L(34.4));
tl.fromTo("#oaChip", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }, L(33.6));
tl.to("#oaChip", { x: -640, y: -300, scale: 0.5, opacity: 0, duration: 0.55, ease: "power3.in" }, L(34.45));
tl.fromTo("#oaK", { opacity: 0 }, { opacity: 1, duration: 0.25 }, L(32.42));
wordsIn("#oaA", [32.48], 0.34);
wordsIn("#oaB", [32.90, 33.12, 33.46]);
sfx(32.38, "whoosh-short", -28); sfx(34.45, "click-soft", -30); sfx(34.4, "riser@1.46:1.7", -35);

// ---------- OB "Tamamdır Alper, başlıyorum." ----------
sceneOut("oa", L(33.88), "fly"); sceneIn("ob", L(33.90), "fly");
drift("ob", L(33.90), L(35.05), { rotationY: 5 }, { rotationY: -2 });
tl.fromTo("#obPow", { scale: 0.7, rotation: -40, transformOrigin: "50% 50%" }, { scale: 1, rotation: 0, duration: 0.55, ease: "back.out(1.6)" }, L(33.90));
tl.fromTo("#obPlay", { scale: 0.4, opacity: 0, svgOrigin: "300 300" }, { scale: 1, opacity: 1, svgOrigin: "300 300", duration: 0.4, ease: "back.out(2)" }, L(34.30));
tl.fromTo("#obGlow", { opacity: 0.3 }, { opacity: 1, duration: 0.3, ease: "power2.out" }, L(34.35));
wordsIn("#obA", [33.94, 34.42]);
wordsIn("#obB", [35.00], 0.34);
sfx(33.93, "impact-bass-1@1.85:0.27", -27);

// ---------- OC 20 brand videos teach the video language ----------
sceneOut("ob", L(35.92), "fly"); sceneIn("oc", L(36.00), "rise");
drift("oc", L(36.00), L(40.70), { rotationY: 7, rotationX: 3 }, { rotationY: -3, rotationX: 0 });
const grid = document.getElementById("ocGrid");
const tiles = [];
for (let i = 0; i < 20; i++) {
  const d = document.createElement("div"); d.className = "reel";
  const c = i % 5, r = Math.floor(i / 5);
  d.style.cssText = `left:${c * 104}px; top:${r * 166}px; width:90px; height:152px; border-radius:14px`;
  d.innerHTML = `<img src="assets/v8/st${i}.jpg" style="position:absolute; inset:0; width:100%; height:100%; object-fit:cover; border-radius:14px">`; // v8: real reel frames, no empty tiles
  grid.appendChild(d); tiles.push(d);
}
gsap.set(tiles, { filter: "brightness(0.38) saturate(0.4)" }); // not yet watched: dark, not faint
const NT0 = L(36.15), NT1 = L(39.30);
tiles.forEach((d, i) => {
  const t = NT0 + (i / 19) * (NT1 - NT0);
  tl.fromTo(d, { filter: "brightness(0.38) saturate(0.4)", scale: 0.92, boxShadow: "0 0 0 0px rgba(244,132,93,0), 0 26px 50px rgba(0,0,0,0.6)" },
    { filter: "brightness(1) saturate(1)", scale: 1, boxShadow: "0 0 0 4px rgba(244,132,93,0.95), 0 26px 50px rgba(0,0,0,0.6)", duration: 0.22, ease: "back.out(2)", immediateRender: false }, t);
});
const nO = { v: 0 }, nEl = document.getElementById("ocN");
tl.fromTo(nO, { v: 0 }, { v: 20, duration: NT1 - NT0, ease: "none", onUpdate: () => { nEl.textContent = String(Math.round(nO.v)); }, immediateRender: false }, NT0);
tl.fromTo("#ocN", { opacity: 0, scale: 0.8, transformOrigin: "0% 50%" }, { opacity: 1, scale: 1, duration: 0.3, ease: "expo.out" }, L(36.02));
wordsIn("#ocA", [36.28, 36.50, 37.04]);
wordsIn("#ocB", [37.58], 0.32);
wordsIn("#ocB2", [38.06], 0.32);
wordsIn("#ocC", [38.82, 39.48, 39.88]);
wordsIn("#ocD", [40.42, 40.76], 0.34);
wordsIn("#ocE", [41.14]);
sfx(35.98, "whoosh-short", -29); sfx(36.15, "pop", -32); sfx(38.00, "pop", -33); sfx(39.70, "ping", -31);

// ---------- OD "Ardından ürün avına geçeceğim;" ----------
sceneOut("oc", L(41.88), "fly"); sceneIn("od", L(42.08), "fly");
drift("od", L(42.0), L(44.0), { rotationY: -6 }, { rotationY: 3 });
tl.fromTo(".odc", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.06, ease: "expo.out" }, L(42.08));
tl.to(["#odc0", "#odc2"], { opacity: 0.35, duration: 0.2 }, L(42.88));
tl.fromTo("#odc1", { scale: 1 }, { scale: 1.12, duration: 0.3, ease: "expo.out" }, L(42.88));
tl.fromTo("#odMid", { scale: 1.6, opacity: 0, svgOrigin: "150 150" }, { scale: 1, opacity: 1, svgOrigin: "150 150", duration: 0.35, ease: "expo.out" }, L(42.52));
tl.fromTo("#odDot", { scale: 0, svgOrigin: "150 150" }, { scale: 1, svgOrigin: "150 150", duration: 0.25, ease: "back.out(2.5)" }, L(42.88));
wordsIn("#odA", [42.12]);
wordsIn("#odB", [42.52, 42.88], 0.32);
wordsIn("#odC", [43.16]);
sfx(41.98, "whoosh", -29); sfx(42.9, "ping", -31);

// ---------- OE funnel -> shortlist ----------
sceneOut("od", L(43.85), "fly"); sceneIn("oe", L(44.02), "rise");
drift("oe", L(44.02), L(46.5), { rotationY: 6, rotationX: 2 }, { rotationY: -3, rotationX: 0 });
tl.fromTo(".oeg", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.04, ease: "expo.out" }, L(44.05));
[0, 2, 3, 5, 6].forEach((k) => tl.to("#oeg" + k, { opacity: 0.18, scale: 0.94, duration: 0.25, ease: "power2.out" }, L(46.12) + k * 0.03));
[1, 4, 7].forEach((k) => tl.to("#oeg" + k, { boxShadow: "inset 0 0 0 5px #f4845d, 0 24px 60px rgba(0,0,0,0.7)", scale: 1.05, duration: 0.2 }, L(46.50) + k * 0.03));
wordsIn("#oeA", [44.14, 44.38, 44.74, 45.02]);
wordsIn("#oeB", [45.36], 0.3);
wordsIn("#oeC", [46.12]);
wordsIn("#oeD", [46.50, 46.84], 0.3);
wordsIn("#oeE", [47.32]);
sfx(44.0, "whoosh-short", -29); sfx(45.35, "glitch-1", -34); sfx(45.62, "pop", -32); sfx(45.9, "pop", -33);

// ---------- OF chapter card ----------
sceneOut("oe", L(47.85), "fly"); sceneIn("of", L(47.95), "fly");
drift("of", L(47.95), L(52.25), { rotationY: -4, z: -40 }, { rotationY: 2, z: 30 });
gsap.set("#ofRing", { rotationY: 18, rotationX: 6 });
tl.fromTo(".ofr", { opacity: 0 }, { opacity: 1, duration: 0.1, stagger: 0.04, immediateRender: false }, L(47.95));
tl.fromTo("#ofRing", { rotationY: 40, z: -200 }, { rotationY: 18, z: 0, duration: 0.5, ease: "expo.out", immediateRender: false }, L(47.95));
[["#ofT", 46.55], ["#ofH", 46.67], ["#ofH2", 46.79], ["#ofS", 47.6]].forEach(([s, t]) => { gsap.set(s, { opacity: 0 }); tl.fromTo(s, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, L(t)); });
tl.fromTo("#ofN", { scale: 1 }, { scale: 1.06, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(49.45));
sfx(47.95, "impact-bass-1@1.85:0.27", -28);
// v8b: of holds to F50.8, y1 follows (no raw "Algoritma eğitiliyor" frames)
sfx(50.48, "whoosh-short", -30);
