document.querySelectorAll("[data-ik]").forEach((e) => { e.innerHTML = ikon(e.dataset.ik, +e.dataset.s, "currentColor", +(e.dataset.w || 1.6)); });
["k1","k2","k3","k4","k5","k6","k7","k8","k9","k10","k11","k12"].forEach(scene);
gsap.set("#dim", { opacity: 1 }); tl.set("#dim", { opacity: 1 }, 0);
scene("k0");
sceneIn("k0", 0, "cut");
drift("k0", 0, L(629.95), { rotationY: -5, z: -20 }, { rotationY: 3, z: 30 });
tl.fromTo("#k0k", { opacity: 0 }, { opacity: 1, duration: 0.15 }, 0);
wordsIn("#k0a", [628.10, 628.10, 628.46, 628.62], 0.15); wordsIn("#k0b", [628.90, 629.15], 0.2); wordsIn("#k0c", [629.40], 0.2);
tl.to("#k0Hl", { opacity: 1, duration: 0.15 }, L(628.46));  // v9c: "bu ürünü" = assistant line, not a reel
gsap.set("#k0fan", { rotationY: -6 });
tl.fromTo("#k0fan", { rotationY: -6 }, { rotationY: 4, duration: 1.9, ease: "sine.inOut", immediateRender: false }, 0);
sceneOut("k0", L(629.9), "fly");
sfx(628.9, "pop", -31);

// K1 reticle
sceneIn("k1", L(630.0), "fly");
drift("k1", L(630.0), L(632.8), { rotationY: -8 }, { rotationY: 6 });
tl.fromTo(".k1c", { scale: 1.3, svgOrigin: "300 300" }, { scale: 1, svgOrigin: "300 300", duration: 0.6, ease: "expo.out", immediateRender: false }, L(630.24));
tl.fromTo("#k1ring", { attr: { r: 40 }, opacity: 1 }, { attr: { r: 260 }, opacity: 0, duration: 0.7, ease: "power2.out" }, L(631.04));
tl.fromTo("#k1dot", { scale: 1, svgOrigin: "300 300" }, { scale: 1.5, svgOrigin: "300 300", duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, L(631.04));
wordsIn("#k1a", [630.06, 630.58]); wordsIn("#k1b", [631.10], 0.36); wordsIn("#k1c", [631.50], 0.36); wordsIn("#k1d", [631.62, 631.86]);
sfx(630.0, "whoosh", -30); sfx(631.04, "impact-bass-1@1.85:0.27", -31);

// K2 box -> bubbles
sceneOut("k1", L(632.85), "whip"); sceneIn("k2", L(632.85), "whip");
drift("k2", L(632.85), L(638.75), { rotationY: 8, rotationX: 4 }, { rotationY: -6, rotationX: 0 });
tl.fromTo("#k2box", { y: 60, rotationX: -20 }, { y: 0, rotationX: 0, duration: 0.5, ease: "expo.out", immediateRender: false }, L(632.85));
wordsIn("#k2a", [632.94, 633.24]); wordsIn("#k2b", [633.66, 633.96], 0.34);
tl.to("#k2b", { opacity: 0, y: -30, duration: 0.15, ease: "power2.in" }, L(634.3));
tl.to("#k2box .k2c:nth-child(2)", { boxShadow: "inset 0 0 0 5px #f4845d, 0 30px 70px rgba(0,0,0,0.7)", scale: 1.06, duration: 0.2 }, L(634.48));
const bubs = document.getElementById("k2bubs");
const BP = [[560, 400, 634.72], [170, 280, 635.9], [430, 250, 636.4], [690, 290, 636.82]];
BP.forEach(([x, y, t], i) => {
  const b = document.createElementNS(NS, "svg"); b.setAttribute("viewBox", "0 0 220 170");
  b.style.cssText = "position:absolute; left:440px; top:520px; width:220px; height:170px";
  b.innerHTML = `<path d="M20 20 H200 V120 H90 L50 158 L56 120 H20 Z" fill="${i === 0 ? "#f4845d" : "#f5f5f4"}" /><g fill="${i === 0 ? "#09090a" : "#3a3a3e"}"><circle cx="70" cy="70" r="11" /><circle cx="110" cy="70" r="11" /><circle cx="150" cy="70" r="11" /></g>`;
  bubs.appendChild(b); gsap.set(b, { opacity: 0 });
  tl.fromTo(b, { opacity: 0, x: 0, y: 40, scale: 0.3 }, { opacity: 1, x: x - 440, y: y - 520, scale: i === 0 ? 1.15 : 0.9, duration: 0.55, ease: "back.out(1.5)" }, L(t));
});
wordsIn("#k2c", [634.52, 634.78], 0.34); wordsIn("#k2d", [635.04], 0.36);
wordsIn("#k2e", [635.98, 636.48]); wordsIn("#k2f", [636.90, 637.04], 0.34);
sfx(632.85, "whoosh-short", -28); sfx(634.48, "pop", -30); sfx(635.9, "click-soft", -32); sfx(636.4, "click-soft", -32); sfx(636.82, "click-soft", -32);

// K3 pixels -> player, criterion tick
const px = document.getElementById("k3px");
let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
for (let r = 0; r < 9; r++) for (let c = 0; c < 16; c++) {
  const d = document.createElement("div"); d.className = "k3q";
  const warm = (c + r) % 5 === 0;
  const k = Math.min(2, Math.floor((c * 50) / 267)), sx = c * 50 - k * 267;
  d.style.cssText = `position:absolute; left:${c * 50}px; top:${r * 50}px; width:50px; height:50px; background-image:url(assets/v8/st${[5, 11, 17][k]}.jpg); background-size:267px 570px; background-position:-${sx}px -${r * 50 + 60}px`; // v8: tiles of three real reel frames
  px.appendChild(d);
  const x0 = (rnd() - 0.5) * 700, y0 = (rnd() - 0.5) * 380, z0 = -500 * rnd(), r0 = (rnd() - 0.5) * 120;
  gsap.set(d, { x: x0, y: y0, z: z0, rotation: r0 });
  tl.fromTo(d, { x: x0, y: y0, z: z0, rotation: r0 }, { x: 0, y: 0, z: 0, rotation: 0, duration: 0.9, ease: "expo.out", immediateRender: false }, L(639.72) + rnd() * 0.8);
}
gsap.set("#k3px", { rotationY: -16, rotationX: 6 });
sceneOut("k2", L(638.8), "fly"); sceneIn("k3", L(638.85), "fly");
drift("k3", L(638.85), L(643.55), { rotationY: -6 }, { rotationY: 6 });
gsap.set("#k3play", { opacity: 0, z: 60 }); gsap.set("#k3crit", { opacity: 0 });
tl.fromTo("#k3play", { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, L(640.76));
tl.fromTo("#k3crit", { opacity: 0, y: 80 }, { opacity: 1, y: 0, duration: 0.45, ease: "expo.out" }, L(642.15));
tl.fromTo("#k3tick", { strokeDashoffset: 70 }, { strokeDashoffset: 0, duration: 0.3, ease: "power2.out" }, L(642.55));
wordsIn("#k3a", [638.96, 639.34, 639.70]); wordsIn("#k3b", [639.78, 640.04], 0.34); wordsIn("#k3c", [640.28, 640.42]); wordsIn("#k3d", [640.80], 0.36);
sfx(638.85, "whoosh", -30); sfx(639.75, "glitch-1", -34); sfx(640.76, "pop", -30); sfx(642.55, "ping", -31);

// K4 magnet
sceneOut("k3", L(643.6), "wipe"); sceneIn("k4", L(643.6), "wipe");
drift("k4", L(643.6), L(648.25), { rotationY: 8 }, { rotationY: -5 });
gsap.set("#k4mag", { rotation: -90 });
tl.fromTo("#k4mag", { y: 60 }, { y: 0, duration: 0.5, ease: "expo.out", immediateRender: false }, L(643.6));
tl.fromTo("#k4field path", { opacity: 0.2 }, { opacity: 1, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }, L(646.2));
const kc = document.getElementById("k4cards");
[[90, 400], [130, 560], [90, 720]].forEach(([x, y], i) => {
  const d = document.createElement("div"); d.className = "reel";
  d.style.cssText = `left:${x}px; top:${y}px; width:110px; height:150px; border-radius:14px; overflow:hidden`;
  d.innerHTML = `<img src="assets/v8/st${[2, 13, 20][i]}.jpg" style="width:100%; height:100%; object-fit:cover" />`;
  kc.appendChild(d); gsap.set(d, { opacity: 0 });
  tl.fromTo(d, { opacity: 0, x: -420, rotation: -30 }, { opacity: 1, x: 0, rotation: 0, duration: 0.45, ease: "back.out(1.3)" }, L(646.32 + i * 0.22));
});
gsap.set("#k4cards", { x: 0 });
wordsIn("#k4a", [643.84, 644.16, 644.30, 644.40], 0.3); wordsIn("#k4b", [645.30, 645.52]); wordsIn("#k4c", [645.80], 0.36);
wordsIn("#k4d", [646.32, 646.66]); wordsIn("#k4e", [646.88, 647.22], 0.34);
sfx(643.6, "whoosh-short", -29); sfx(646.32, "click-soft", -31); sfx(646.54, "click-soft", -31); sfx(646.76, "click-soft", -31);

// K5 door shuts
sceneOut("k4", L(648.3), "whip"); sceneIn("k5", L(648.3), "whip");
drift("k5", L(648.35), L(652.2), { rotationY: -10 }, { rotationY: 6 });
gsap.set("#k5door", { rotationY: -58 });
tl.fromTo("#k5door", { rotationY: -58 }, { rotationY: 0, duration: 0.45, ease: "bounce.out", immediateRender: false }, L(651.55));
tl.fromTo("#k5frame", { x: 0 }, { x: 10, duration: 0.05, yoyo: true, repeat: 3, ease: "none" }, L(651.8));
wordsIn("#k5a", [648.52, 648.64]); wordsIn("#k5b", [648.96, 649.22], 0.34);
wordsIn("#k5d", [649.74, 650.34, 650.50, 650.62], 0.3); wordsIn("#k5e", [651.24, 651.56], 0.32); wordsIn("#k5f", [651.78], 0.32);
sfx(648.35, "whoosh", -30); sfx(651.8, "impact-bass-2", -31);

// K6 rising curve
sceneOut("k5", L(652.25), "whip"); sceneIn("k6", L(652.25), "whip");
drift("k6", L(652.25), L(657.75), { rotationY: 8, rotationX: 4 }, { rotationY: -5, rotationX: 0 });
const k6p = document.getElementById("k6p"), k6d = document.getElementById("k6dot");
const k6len = k6p.getTotalLength(); k6p.setAttribute("stroke-dasharray", k6len); k6p.setAttribute("stroke-dashoffset", k6len);
const k6s = { p: 0 };
const k6u = () => { const pt = k6p.getPointAtLength(k6len * k6s.p); k6d.setAttribute("cx", pt.x); k6d.setAttribute("cy", pt.y); k6p.setAttribute("stroke-dashoffset", (k6len * (1 - k6s.p)).toFixed(1)); };
k6u();
tl.fromTo(k6s, { p: 0 }, { p: 1, duration: 3.6, ease: "power1.inOut", onUpdate: k6u }, L(652.45));
wordsIn("#k6a", [652.16, 652.68, 652.86, 653.26], 0.3); wordsIn("#k6b", [653.78, 654.12, 654.66, 654.76], 0.3);
wordsIn("#k6c1", [655.18], 0.36); wordsIn("#k6c2", [655.50], 0.36); wordsIn("#k6d", [656.22, 656.78]);
sfx(652.25, "whoosh-short", -28); sfx(655.42, "riser@1.84:1.2", -34);

// K7 description + pinned comment
sceneOut("k6", L(657.8), "fly"); sceneIn("k7", L(657.85), "fly");
drift("k7", L(657.85), L(664.45), { rotationY: -10, rotationX: 3 }, { rotationY: 6, rotationX: 0 });
gsap.set(["#k7pin", "#k7tack"], { opacity: 0 });
tl.fromTo("#k7desc", { rotationY: 30, x: 200 }, { rotationY: 0, x: 0, duration: 0.7, ease: "expo.out", immediateRender: false }, L(657.9));
gsap.set(["#k7t1", "#k7link", "#k7t2"], { opacity: 0 });
tl.fromTo("#k7t1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.15, immediateRender: false }, L(659.46));
tl.fromTo("#k7link", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.15, ease: "back.out(2)", immediateRender: false }, L(661.56));
tl.fromTo("#k7t2", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.15, immediateRender: false }, L(663.3));
tl.fromTo("#k7pin", { opacity: 0, y: 120, rotationX: -40 }, { opacity: 1, y: 0, rotationX: 0, duration: 0.55, ease: "expo.out" }, L(662.3));
tl.fromTo("#k7tack", { opacity: 0, y: -260, rotation: -25 }, { opacity: 1, y: 0, rotation: 0, duration: 0.45, ease: "bounce.out" }, L(662.54));
wordsIn("#k7a", [658.02, 658.54, 658.88, 659.10], 0.3); wordsIn("#k7b", [659.50, 659.82]); wordsIn("#k7c", [660.40, 660.72, 661.14], 0.3);
wordsIn("#k7d", [661.66], 0.36); wordsIn("#k7e", [662.36, 662.60, 663.10]);
sfx(657.85, "whoosh", -30); sfx(661.56, "click", -31); sfx(662.95, "click", -29);

// K8 toggles
const lst = document.getElementById("k8list");
const rows = [[["ertelemeyen,"], [665.16]], [["bahane", "üretmeyen,"], [666.14, 666.44]], [["aksiyon", "almaya", "hazır"], [667.14, 667.48, 667.76]], [["belirli", "bir", "sermayesi", "olan"], [668.30, 668.66, 668.74, 669.22]]];
rows.forEach(([w, ts], i) => {
  const row = document.createElement("div"); row.style.cssText = `position:absolute; left:0; top:${i * 120}px; width:1100px; height:100px`;
  row.innerHTML = `<div class="k8tr" style="position:absolute; left:0; top:14px; width:128px; height:72px; border-radius:36px; background:#2a2a2f; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.1)"><div class="k8kn" style="position:absolute; left:8px; top:8px; width:56px; height:56px; border-radius:50%; background:#8a8a8e"></div></div>` +
    `<div class="hero fbr" id="k8w${i}" style="left:170px; top:6px; font-size:84px">${w.map((x) => "<span>" + x + "</span>").join("")}</div>`;
  lst.appendChild(row);
  const tr = row.querySelector(".k8tr"), kn = row.querySelector(".k8kn");
  tl.to(kn, { x: 56, backgroundColor: "#f5f5f4", duration: 0.25, ease: "back.out(2)" }, L(ts[0]));
  tl.to(tr, { backgroundColor: "#f4845d", duration: 0.2 }, L(ts[0]));
  wordsIn("#k8w" + i, ts, 0.3);
});
gsap.set("#k8list", { rotationY: 14, rotationX: 6 });
sceneOut("k7", L(664.5), "wipe"); sceneIn("k8", L(664.5), "wipe");
drift("k8", L(664.5), L(670.45), { rotationY: -6 }, { rotationY: 4 });
wordsIn("#k8z", [670.14], 0.36);
sfx(664.5, "whoosh-short", -29); sfx(665.16, "click", -31); sfx(666.14, "click", -31); sfx(667.14, "click", -31); sfx(668.3, "click", -31); sfx(670.14, "ping", -31);

// K9 DM thread -> rising path
const chat = document.getElementById("k9chat");
const K9T = ["Detayları okudum, yazıyorum", "Tanışalım", "Ne zaman konuşabiliriz?"];
[[0, 672.50, 0], [1, 673.08, 1], [2, 673.64, 0]].forEach(([i, t, right]) => {
  const b = document.createElement("div");
  b.style.cssText = `position:absolute; ${right ? "right:0" : "left:0"}; top:${30 + i * 150}px; width:420px; height:110px; border-radius:${right ? "40px 40px 10px 40px" : "40px 40px 40px 10px"}; background:${right ? "#f4845d" : "#26262b"}; box-shadow: 0 30px 60px rgba(0,0,0,0.5)`;
  b.style.width = "540px"; b.style.height = "110px";
  b.innerHTML = `<div style="position:absolute; left:36px; top:0; height:110px; display:flex; align-items:center; font-weight:600; font-size:34px; white-space:nowrap; color:${right ? "#141416" : "#f5f5f4"}">${K9T[i]}</div>`;
  chat.appendChild(b); gsap.set(b, { opacity: 0 });
  tl.fromTo(b, { opacity: 0, y: 40, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.7)" }, L(t));

});
gsap.set("#k9ah", { opacity: 0 });
sceneOut("k8", L(670.5), "whip"); sceneIn("k9", L(670.5), "whip");
drift("k9", L(670.55), L(677.45), { rotationY: -8, rotationX: 3 }, { rotationY: 6, rotationX: 0 });
tl.to("#k9chat", { opacity: 0, y: -60, duration: 0.3, ease: "power2.in" }, L(674.9));
tl.fromTo("#k9pp", { strokeDashoffset: 1200 }, { strokeDashoffset: 0, duration: 1.6, ease: "power2.inOut" }, L(675.22));
tl.fromTo("#k9ah", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(676.75));
wordsIn("#k9a", [670.74, 671.42, 671.84, 672.26], 0.3); wordsIn("#k9b", [672.68, 673.14], 0.34); wordsIn("#k9c", [673.66], 0.34);
wordsIn("#k9d", [675.14, 675.30, 675.52]); wordsIn("#k9e", [676.36, 676.52, 676.68, 677.00], 0.3);
sfx(670.55, "whoosh", -30); sfx(675.22, "whoosh-short", -32);

// K10 500 likes -> pipeline
sceneOut("k9", L(677.5), "whip"); sceneIn("k10", L(677.55), "whip");
drift("k10", L(677.55), L(688.45), { rotationY: 6, rotationX: 3 }, { rotationY: -6, rotationX: 0 });
gsap.set(".k10s", { opacity: 0 }); gsap.set(".k10ar", { opacity: 0 });
tl.fromTo("#k10thumb", { scale: 0.3, rotation: -30, opacity: 0, transformOrigin: "50% 80%" }, { scale: 1, rotation: 0, opacity: 1, duration: 0.5, ease: "back.out(2.2)" }, L(678.4));
const n10 = { v: 0 }, n10el = document.getElementById("k10n");
tl.fromTo(n10, { v: 0 }, { v: 500, duration: 0.8, ease: "power3.out", onUpdate: () => { n10el.textContent = Math.round(n10.v); } }, L(678.65));
tl.fromTo("#k10n", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(678.6));
wordsIn("#k10a0", [677.58, 678.30, 678.44], 0.3); wordsIn("#k10a", [679.02, 679.36], 0.34);
tl.to("#k10like", { opacity: 0, duration: 0.04 }, L(682.25));
tl.fromTo("#k10s1", { opacity: 0, y: 80, rotationY: -30 }, { opacity: 1, y: 0, rotationY: 0, duration: 0.55, ease: "expo.out" }, L(682.45));
tl.fromTo(".k10ar:nth-child(1)", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.3 }, L(685.9));
tl.fromTo(["#k10s2", "#k10s3"], { opacity: 0, y: 80, rotationY: -30 }, { opacity: 1, y: 0, rotationY: 0, duration: 0.55, ease: "expo.out", stagger: 0.08 }, L(682.6));
[["#k10s1", 682.45], ["#k10s2", 686.01], ["#k10s3", 687.51]].forEach(([s, t]) => tl.fromTo(s, { boxShadow: "inset 0 0 0 0px rgba(244,132,93,0), 0 30px 70px rgba(0,0,0,0.6)" }, { boxShadow: "inset 0 0 0 5px rgba(244,132,93,0.95), 0 30px 70px rgba(0,0,0,0.6)", duration: 0.15, immediateRender: false }, L(t)));
tl.fromTo("#k10s2", { scale: 1 }, { scale: 1.05, duration: 0.18, yoyo: true, repeat: 1, immediateRender: false }, L(686.01));
tl.fromTo(".k10ar:nth-child(2)", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.3 }, L(687.4));
tl.fromTo("#k10s3", { scale: 1 }, { scale: 1.05, duration: 0.18, yoyo: true, repeat: 1, immediateRender: false }, L(687.51));
wordsIn("#k10l1", [682.44, 682.84], 0.34); wordsIn("#k10k", [683.26, 683.56]); wordsIn("#k10l2", [686.22, 686.80], 0.34); wordsIn("#k10l3", [687.80, 688.18], 0.34);
sfx(677.55, "whoosh-short", -28); sfx(678.4, "pop", -29); sfx(678.65, "riser@1.84:1.2", -34); sfx(682.45, "click", -31); sfx(686.01, "click", -31); sfx(687.51, "click", -31);

// K11 gift
const ry = document.getElementById("k11rays");
for (let i = 0; i < 9; i++) { const a = (-160 + i * 17.5) * Math.PI / 180; mk("line", { x1: 280 + Math.cos(a) * 150, y1: 230 + Math.sin(a) * 150, x2: 280 + Math.cos(a) * 250, y2: 230 + Math.sin(a) * 250, class: "k11r" }, ry); }
gsap.set(".k11r", { opacity: 0 }); gsap.set("#k11glow", { opacity: 0 });
sceneOut("k10", L(688.5), "whip"); sceneIn("k11", L(688.5), "whip");
drift("k11", L(688.55), L(691.65), { rotationY: 10 }, { rotationY: -6 });
tl.fromTo("#k11g", { rotation: 0, transformOrigin: "50% 90%" }, { rotation: 4, duration: 0.08, yoyo: true, repeat: 7, ease: "sine.inOut" }, L(690.15));
tl.to("#k11lid", { y: -150, rotation: -18, svgOrigin: "280 230", duration: 0.45, ease: "back.out(1.8)" }, L(691.03));
tl.fromTo("#k11glow", { opacity: 0, scale: 0.3, svgOrigin: "280 250" }, { opacity: 1, scale: 1, svgOrigin: "280 250", duration: 0.4, ease: "power2.out" }, L(691.03));
tl.fromTo(".k11r", { opacity: 0, scale: 0.5, svgOrigin: "280 230" }, { opacity: 1, scale: 1, svgOrigin: "280 230", duration: 0.4, ease: "back.out(2)", stagger: 0.03 }, L(691.05));
wordsIn("#k11a", [688.82, 689.10, 689.40, 689.58, 690.04], 0.3); wordsIn("#k11b", [690.22, 690.96]); wordsIn("#k11c", [691.08], 0.36); wordsIn("#k11d", [691.48]);
sfx(688.55, "whoosh", -30); sfx(691.03, "sparkle", -29);

// K12 sign-off
sceneOut("k11", L(691.7), "wipe"); sceneIn("k12", L(691.75), "wipe");
drift("k12", L(691.75), L(698.0), { rotationX: 6, z: -60 }, { rotationX: 0, z: 40 });
gsap.set("#k12arr", { opacity: 0 });
tl.fromTo("#k12ring", { rotation: -30 }, { rotation: 30, duration: 6.4, ease: "none", immediateRender: false }, L(691.75));
tl.fromTo(".k12s", { opacity: 0.25 }, { opacity: 1, duration: 0.12, stagger: 0.08, immediateRender: false }, L(691.75));
wordsIn("#k12a", [692.00, 692.28, 692.58, 692.84], 0.3); wordsIn("#k12b", [693.12], 0.4); wordsIn("#k12c", [693.44]);
tl.to(["#k12a", "#k12b", "#k12c"], { opacity: 0, y: 30, duration: 0.18, ease: "power2.in" }, L(695.3));
wordsIn("#k12d", [695.52, 695.70, 696.34, 696.52, 696.64], 0.2); wordsIn("#k12e", [696.74], 0.2);
tl.fromTo("#k12arr", { opacity: 0, y: -30 }, { opacity: 1, y: 20, duration: 0.2, ease: "power2.out" }, L(696.85));
tl.to(["#k12d", "#k12e", "#k12arr"], { opacity: 0, duration: 0.04 }, L(697.34));
wordsIn("#k12f", [697.38, 697.78], 0.2);
wordsIn("#k12g", [698.02, 698.48, 698.78], 0.2); // v8-e: hold the end card to the last frame (no blank tail)
sfx(691.75, "whoosh-short", -29); sfx(693.05, "chime", -31); sfx(696.85, "click-soft", -31); sfx(697.38, "whoosh-cinematic", -31);
sfx(672.50, "click-soft", -31); sfx(673.08, "click-soft", -31); sfx(673.64, "click-soft", -31);
