scene("c3");
const r3 = document.getElementById("c3rays");
for (let i = 0; i < 7; i++) { const a = (-150 + i * 40) * Math.PI / 180; mk("line", { x1: 280 + Math.cos(a) * 230, y1: 280 + Math.sin(a) * 230, x2: 280 + Math.cos(a) * 300, y2: 280 + Math.sin(a) * 300, class: "c3r" }, r3); }
gsap.set(".c3r", { opacity: 0 });
sceneIn("c3", L(200.3), "flip");
drift("c3", L(200.3), L(203.8), { rotationY: 12, rotationX: 4 }, { rotationY: -8, rotationX: 0 });
gsap.set("#c3arrow", { opacity: 0 });
tl.fromTo("#c3arrow", { opacity: 0, x: 320, y: -320 }, { opacity: 1, x: 0, y: 0, duration: 0.22, ease: "power4.in" }, L(201.05));
tl.fromTo("#c3t", { x: 0 }, { x: 12, duration: 0.06, yoyo: true, repeat: 3, ease: "none" }, L(201.27));
tl.fromTo("#c3hit", { attr: { r: 40 }, opacity: 1 }, { attr: { r: 230 }, opacity: 0, duration: 0.5, ease: "power2.out" }, L(201.27));
wordsIn("#c3a", [201.30, 201.60, 201.86], 0.32);
tl.to("#c3a", { opacity: 0, y: -30, duration: 0.15, ease: "power2.in" }, L(202.25));
wordsIn("#c3b", [202.44, 202.78]);
wordsIn("#c3c", [203.26], 0.36);
tl.fromTo(".c3r", { opacity: 0, scale: 0.4, svgOrigin: "280 280" }, { opacity: 1, scale: 1, svgOrigin: "280 280", duration: 0.4, ease: "back.out(2)", stagger: 0.04 }, L(203.19));
sceneOut("c3", L(203.6), "fly");
sfx(200.3, "whoosh-short", -29); sfx(201.27, "impact-bass-1@1.85:0.27", -31); sfx(203.19, "sparkle", -32);
