// v7 sample F53.70-113.70: every sentence = A (hero graphic) or B (program camera + big keyword). Purposes in PLAN-v7.md
gsap.set("#dim", { opacity: 1 }); tl.set("#dim", { opacity: 1 }, 0);
const SC = ["xa", "xb", "xc", "xd", "xe", "xf", "xg", "xh", "xi", "xj", "xk", "xl", "xm", "xn", "xo"];
document.querySelectorAll("[data-ik]").forEach((e) => { e.innerHTML = ikon(e.dataset.ik, +e.dataset.s, "currentColor", +(e.dataset.w || 1.6)); });
igPhone("#xbph", "yeni.hesap"); gsap.set("#xbph", { scale: 0.76, transformOrigin: "0% 0%", rotationY: 10, rotationX: 3 });
// v8: devices carry real reels from the program recording (reel_asset.py)
["#xcph", "#xeph", "#xhph", "#xiph", "#xnph"].forEach((s) => phoneShell($(s)));
gsap.set("#xcph", { scale: 0.78, transformOrigin: "0% 0%", rotationY: -10 });
gsap.set("#xeph", { scale: 0.84, transformOrigin: "0% 0%", rotationY: 14 });
gsap.set("#xhph", { scale: 0.84, transformOrigin: "0% 0%", rotationY: 12 });
gsap.set("#xiph", { scale: 0.8, transformOrigin: "0% 0%", rotationY: -18 });
gsap.set("#xnph", { scale: 0.84, transformOrigin: "0% 0%", rotationY: 12 });
$("#xeic0").innerHTML = ikon("eye", 110, "#f4845d", 2); $("#xeic1").innerHTML = ikon("heart", 110, "#f4845d", 2);
document.querySelectorAll(".xtag").forEach((e) => { e.innerHTML = e.innerHTML.replace("__BAG__", ikon("shopping-bag", 44, "#09090a", 2.4)); });
// X4 network
const NN = [[90, 120], [90, 280], [90, 440], [320, 70], [320, 230], [320, 390], [320, 520], [550, 170], [550, 380]];
const LK = [[0, 3], [0, 4], [1, 4], [1, 5], [2, 5], [2, 6], [0, 5], [3, 7], [4, 7], [5, 8], [6, 8], [4, 8], [1, 3]];
LK.forEach(([a, b], i) => mk("line", { id: "xdl" + i, x1: NN[a][0], y1: NN[a][1], x2: NN[b][0], y2: NN[b][1], opacity: 0.45 }, $("#xdl")));
NN.forEach(([x, y], i) => mk("circle", { id: "xdn" + i, cx: x, cy: y, r: i > 6 ? 34 : 24, fill: "#1c1c20", stroke: "#f5f5f4", "stroke-width": 4 }, $("#xdn")));
// X14 crosses over the first three rail buttons (rail at x 540, y 300, pitch 124)
[0, 1, 2].forEach((i) => { const g = mk("g", { id: "xnx" + i, opacity: 0 }, $("#xnx")); const y = 300 + i * 124; mk("line", { x1: 552, y1: y + 12, x2: 638, y2: y + 98 }, g); mk("line", { x1: 638, y1: y + 12, x2: 552, y2: y + 98 }, g); });
SC.forEach(scene);

// ---- program camera window (mode B) ----
const CW = $("#cw"), PV = $("#pv");
gsap.set(CW, { opacity: 0 });
function camShow(t0, t1, box, a, b) {
  // v8: flat window (no tilt), in/out <= 0.12 s, a steady push of the real program
  const [l, tp, w, h] = box, at = L(t0), bt = L(t1);
  const pos = ([cx, cy, z]) => ({ x: w / 2 - cx * z, y: h / 2 - cy * z, scale: z });
  tl.set(CW, { left: l, top: tp, width: w, height: h, rotationY: 0, rotationX: 0 }, at - 0.02);
  tl.set(PV, pos(a), at - 0.02);
  tl.fromTo(CW, { opacity: 0 }, { opacity: 1, duration: 0.01, ease: "none", immediateRender: false }, at);
  tl.fromTo(CW, { z: -160 }, { z: 0, duration: 0.4, ease: "expo.out", immediateRender: false }, at);
  tl.to(PV, Object.assign(pos(b), { duration: Math.max(0.4, bt - at - 0.2), ease: "sine.inOut" }), at + 0.05);
  tl.to(CW, { opacity: 0, duration: 0.01, ease: "none" }, bt - 0.1);
}
const lightIc = (sel, t) => { tl.to(sel + " .ib", { color: "#f4845d", boxShadow: "inset 0 0 0 4px rgba(244,132,93,0.95), 0 40px 90px rgba(244,132,93,0.25)", duration: 0.2 }, L(t)); tl.fromTo(sel + " .ib", { scale: 1 }, { scale: 1.12, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(t)); if (document.querySelector(sel + " b")) tl.to(sel + " b", { color: "#f5f5f4", duration: 0.2 }, L(t)); };
// v8 S2: hard cut between words that share a place (the old one is gone one frame before the new one)
const swap = (ids, ts) => ids.forEach((id, i) => { gsap.set(id, { opacity: 0 }); tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.15, ease: "power2.out", immediateRender: false }, L(ts[i])); if (ids[i + 1]) tl.set(id, { opacity: 0 }, L(ts[i + 1]) - 0.04); });

// X1 B: the 20 training reels on the phone
sceneIn("xa", 0, "cut");
camShow(53.70, 56.57, [110, 290, 600, 620], [247, 560, 1.15], [247, 500, 1.75]);
drift("xa", 0, L(56.52), { rotationY: -5 }, { rotationY: 3 });
tl.fromTo("#xa20", { scale: 0.9, transformOrigin: "0% 80%" }, { scale: 1, duration: 0.5, ease: "back.out(1.6)" }, 0.05);
wordsIn("#xa2", [53.64, 53.86, 54.50, 54.96]);
wordsIn("#xa1", [55.70, 56.02], 0.32);
sfx(55.72, "pop", -31);

// X2 A: empty account
sceneOut("xa", L(56.52), "whip"); sceneIn("xb", L(56.52), "whip");
drift("xb", L(56.52), L(59.50), { rotationY: -6, rotationX: 3 }, { rotationY: 4, rotationX: 0 });
wordsIn("#xb1", [56.54, 56.92]);
wordsIn("#xb1b", [57.22, 57.84]);
wordsIn("#xb2", [58.24], 0.34);
wordsIn("#xb3", [58.46, 58.56, 58.82]);
tl.fromTo("#xbhero", { z: -260 }, { z: 0, duration: 0.5, ease: "expo.out" }, L(56.52)); // v8.1 same hero as b01 s2, on screen from the first frame
["#xbc0", "#xbc1", "#xbc2"].forEach((s, i) => tl.fromTo(s, { scale: 1 }, { scale: 1.14, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, L(58.16 + i * 0.12)));
["#xbphn0", "#xbphn1", "#xbphn2"].forEach((s, i) => tl.fromTo(s, { color: "#f5f5f4", scale: 1 }, { color: "#f4845d", scale: 1.5, duration: 0.2, immediateRender: false }, L(58.16 + i * 0.1)));
sfx(56.52, "whoosh-short", -29); sfx(58.16, "pop", -30);

// X3 A: signpost "the method is this"
sceneOut("xb", L(59.50), "fly"); sceneIn("xc", L(59.50), "fly");
drift("xc", L(59.55), L(62.51), { rotationY: 5 }, { rotationY: -3 });
wordsIn("#xc1", [59.48, 59.90, 60.30]);
wordsIn("#xc2", [61.46], 0.36);
tl.to("#xchero", { x: 480, scale: 0.9, transformOrigin: "100% 50%", duration: 0.3, ease: "power3.inOut" }, L(61.30)); // v8.1 the hero group makes room for "yöntem"
wordsIn("#xc3", [61.86, 62.06, 62.30]);
tl.to("#xcarp", { strokeDashoffset: 0, duration: 0.45, ease: "power3.out" }, L(61.86));
tl.to("#xcar", { x: 40, duration: 0.25, yoyo: true, repeat: 1, ease: "power2.inOut" }, L(62.33));
sfx(61.46, "impact-bass-1@1.85:0.27", -31);

// X4 A: the algorithm network lights up
sceneOut("xc", L(62.51), "wipe"); sceneIn("xd", L(62.51), "wipe");
drift("xd", L(62.51), L(65.72), { rotationY: 8, rotationX: 3 }, { rotationY: -4, rotationX: 0 });
tl.fromTo("#xdn circle", { scale: 0.85, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.35, ease: "back.out(2)", stagger: 0.04 }, L(62.51));
LK.forEach((_, i) => tl.to("#xdl" + i, { opacity: 1, duration: 0.18 }, L(63.83) + i * 0.08));
tl.to(["#xdn7", "#xdn8"], { fill: "#f4845d", stroke: "#f4845d", duration: 0.25 }, L(65.06));
wordsIn("#xd1", [62.86, 63.16, 63.68]);
wordsIn("#xd2", [64.42], 0.34);
wordsIn("#xd3", [65.06, 65.24]);
sfx(65.06, "sparkle", -32);

// X5 A: a real reel is watched (eye) and liked (heart), related real reels fan out of it
sceneOut("xd", L(65.72), "whip"); sceneIn("xe", L(65.72), "whip");
drift("xe", L(65.72), L(69.34), { rotationY: -5 }, { rotationY: 4 });
[["#xeic0", 65.84, 66.5], ["#xeic1", 66.66, 67.4]].forEach(([s, a, b]) => { tl.fromTo(s, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.18, ease: "back.out(2.4)", immediateRender: false }, L(a)); tl.to(s, { opacity: 0, scale: 1.25, duration: 0.2, ease: "power2.in" }, L(b)); });
gsap.set(".xes, #xest .vcard", { opacity: 0 });
[0, 1, 2].forEach((i) => tl.fromTo("#xes" + i, { opacity: 0, x: -380, rotationY: -40, z: -260 }, { opacity: 1, x: 0, rotationY: -14, z: 0, duration: 0.5, ease: "expo.out", immediateRender: false }, L(68.06) + i * 0.1));
wordsIn("#xe1", [65.86]); wordsIn("#xe2", [66.66], 0.34);
tl.set("#xe1, #xe2", { opacity: 0 }, L(68.22));
wordsIn("#xe3a", [68.26]); wordsIn("#xe3b", [68.60]); wordsIn("#xe3c", [69.08]);
sfx(65.84, "click-soft", -30); sfx(66.66, "pop", -30); sfx(68.09, "whoosh-short", -31);

// X6 A: a real feed scrolls, two reels are marked "satış" -> "how do we find them?"
sceneOut("xe", L(69.34), "fly"); sceneIn("xf", L(69.34), "fly");
gsap.set("#xfwall", { rotationY: -14, rotationX: 4 });
tl.fromTo("#xffeed", { y: 0 }, { y: -700, duration: 5.6, ease: "none" }, L(69.34));
tl.to("#xff2 .xtag", { opacity: 1, duration: 0.15 }, L(73.34));
tl.to("#xff2", { boxShadow: "inset 0 0 0 6px #f4845d, 0 30px 70px rgba(0,0,0,0.7)", duration: 0.15 }, L(73.34));
wordsIn("#xf1", [69.68, 69.96, 70.12]);
wordsIn("#xf1b", [70.28, 70.72]);
wordsIn("#xf2", [71.20, 71.78]);
wordsIn("#xf2b", [72.04, 72.66]);
tl.set(["#xf1", "#xf1b", "#xf2", "#xf2b"], { opacity: 0 }, L(73.30)); // v8.1 the small lines leave one frame before the key words take their place
wordsIn("#xf3", [73.34, 73.64], 0.32);
wordsIn("#xf4", [73.80], 0.32);
wordsIn("#xf5", [74.16]);
wordsIn("#xf6", [74.34]);
sfx(73.34, "kaching", -33);

// X7 B: the software (flat program camera on the decision area, never the headline)
sceneOut("xf", L(74.90), "wipe"); sceneIn("xg", L(74.90), "wipe");
camShow(74.90, 76.44, [100, 300, 1000, 600], [780, 560, 1.6], [800, 600, 1.9]);
wordsIn("#xg1", [74.94, 75.10, 75.28]);
wordsIn("#xg2", [75.40], 0.3);
wordsIn("#xg3", [75.68], 0.3);
sfx(74.90, "whoosh-short", -30);

// X8 A: hunter method (reticle locks on a real reel) + automation gear
sceneOut("xg", L(76.34), "whip"); sceneIn("xh", L(76.34), "whip");
drift("xh", L(76.34), L(80.24), { rotationY: 6 }, { rotationY: -4 });
tl.fromTo("#xhg", { rotation: 0, transformOrigin: "50% 50%" }, { rotation: 240, duration: 1.6, ease: "power1.inOut" }, L(79.19));
wordsIn("#xh1", [76.40, 76.82]);
wordsIn("#xh2", [77.54, 77.80], 0.34);
wordsIn("#xh3", [79.42], 0.34);
wordsIn("#xh4", [78.94, 79.92]);
sfx(77.42, "impact-bass-1@1.85:0.27", -31); sfx(79.42, "click-soft", -30);

// X9 A: the real program on a monitor controls the real reel phone - remotely, then by cable
sceneOut("xh", L(80.24), "fly"); sceneIn("xi", L(80.24), "fly");
drift("xi", L(80.24), L(87.05), { rotationY: -5, rotationX: 3 }, { rotationY: 4, rotationX: 0 });
gsap.set("#xilap", { rotationY: 14, transformOrigin: "0% 50%" });
gsap.set("#xiwifi", { opacity: 0 });
tl.fromTo("#xiwifi", { opacity: 0.25, scale: 0.9, transformOrigin: "50% 80%" }, { opacity: 1, scale: 1, duration: 0.25, repeat: 3, yoyo: true, ease: "sine.inOut", immediateRender: false }, L(81.80));
tl.to("#xiwifi", { opacity: 0, duration: 0.15 }, L(83.30));
tl.to("#xicab", { strokeDashoffset: 0, duration: 0.6, ease: "power2.inOut" }, L(83.38));
tl.to("#xiph", { boxShadow: "inset 0 0 0 2px rgba(255,255,255,0.16), inset 0 0 0 9px #0a0a0b, 0 0 0 6px #f4845d, 0 60px 120px rgba(0,0,0,0.8)", duration: 0.2 }, L(85.68));
tl.to("#xilap", { boxShadow: "inset 0 0 0 3px #f4845d, 0 50px 110px rgba(0,0,0,0.8)", duration: 0.2 }, L(84.78));
swap(["#xiw1", "#xiw2", "#xiw3"], [81.80, 83.38, 86.52]);
gsap.set("#xiq", { opacity: 0 }); tl.fromTo("#xiq", { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, L(84.78)); tl.set("#xiq", { opacity: 0 }, L(86.48));
sfx(81.80, "ping", -32); sfx(83.38, "whoosh-short", -31); sfx(86.52, "click-soft", -30);

// X10 A: not a niche (struck card) - the video language of brands (real reels fan in)
sceneOut("xi", L(87.10), "whip"); sceneIn("xj", L(87.10), "whip");
drift("xj", L(87.05), L(91.68), { rotationY: 5 }, { rotationY: -4 });
wordsIn("#xj0", [87.12, 87.38]);
wordsIn("#xj1", [87.54, 88.26], 0.34);
gsap.set("#xjstrike", { scaleX: 0 }); tl.to("#xjstrike", { scaleX: 1, duration: 0.25, ease: "power3.out" }, L(89.40));
tl.to("#xjn", { rotationZ: -6, y: 60, opacity: 0, duration: 0.12, ease: "power2.in" }, L(89.85));
// v8.1 the niche's real reels are on screen from the first frame (right), then drop into the slot the "niş" card leaves
[0, 1, 2].forEach((i) => gsap.set("#xjr" + i, { rotation: (i - 1) * 7 }));
gsap.set("#xjfan", { x: 1110, y: -220, scale: 1.1, transformOrigin: "0% 0%" });
tl.set("#xjfan", { x: 0, y: 0, scale: 1 }, L(89.98)); tl.fromTo("#xjfan", { z: -180 }, { z: 0, duration: 0.35, ease: "expo.out", immediateRender: false }, L(89.98));
wordsIn("#xj2", [90.12]);
wordsIn("#xj3", [90.78, 91.00], 0.34);
sfx(89.40, "click-soft", -30); sfx(90.78, "sparkle", -32);

// X11 B: the 20 reels come from single-product Shopify stores (camera on the real phone)
sceneOut("xj", L(91.68), "wipe"); sceneIn("xk", L(91.68), "wipe");
camShow(91.68, 97.12, [110, 290, 600, 620], [790, 380, 1], [810, 350, 1.1]);  // v9c: was the phone (US-flag puppies in source 92-101) -> program title
wordsIn("#xk0", [91.76, 91.90, 92.20]); tl.set("#xk0", { opacity: 0 }, L(92.60));
[["#xk1", 92.64], ["#xk2", 93.80], ["#xk3", 94.94]].forEach(([s, t]) => { gsap.set(s, { opacity: 0 }); tl.fromTo(s, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, L(t)); });
gsap.set(["#xk4", "#xk5"], { opacity: 0 });
tl.fromTo("#xk4", { opacity: 0, scale: 0.92, transformOrigin: "0% 80%" }, { opacity: 1, scale: 1, duration: 0.15, ease: "power2.out", immediateRender: false }, L(95.78));
tl.fromTo("#xk5", { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, L(96.14));
sfx(92.64, "click-soft", -31); sfx(93.80, "click-soft", -31); sfx(94.94, "click-soft", -31); sfx(95.78, "ping", -31);

// X12 B: radar on every reel - watch, copy link, like (camera on the real "İzlendi ... beğenildi" log)
sceneOut("xk", L(97.02), "whip"); sceneIn("xl", L(97.02), "whip");
camShow(97.02, 100.80, [100, 300, 900, 600], [770, 610, 1.7], [740, 620, 1.995]);
lightIc("#xl1", 98.02); lightIc("#xl2", 98.78); lightIc("#xl3", 99.82);
wordsIn("#xlw0", [97.10]); tl.set("#xlw0", { opacity: 0 }, L(97.98));
wordsIn("#xlw1", [98.02]); wordsIn("#xlw2", [98.78, 99.14]); wordsIn("#xlw3", [99.82, 100.08]);
sfx(97.74, "click-soft", -30); sfx(98.78, "click-soft", -30); sfx(99.82, "pop", -29);

// X13 A: the account's wall of real reels gets one tag "likes this kind of video"
sceneOut("xl", L(100.70), "fly"); sceneIn("xm", L(100.70), "fly");
drift("xm", L(100.70), L(104.08), { rotationY: -6 }, { rotationY: 4 });
gsap.set("#xmgrid", { rotationY: 16, transformOrigin: "0% 50%" });
gsap.set("#xmtag", { opacity: 0 });
tl.fromTo("#xmtag", { opacity: 0, rotation: -6, x: -200, transformOrigin: "0% 50%" }, { opacity: 1, rotation: -3, x: 0, duration: 0.3, ease: "back.out(1.4)", immediateRender: false }, L(101.91));
wordsIn("#xm0", [100.74]); tl.set("#xm0", { opacity: 0 }, L(101.87));
wordsIn("#xm1", [101.94, 102.12, 102.38, 102.82]);
wordsIn("#xm2", [103.26], 0.34);
tl.fromTo("#xmtag", { scale: 1 }, { scale: 1.05, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(103.26));
tl.to(".xmo", { boxShadow: "inset 0 0 0 5px #f4845d, 0 30px 70px rgba(0,0,0,0.7)", duration: 0.15, stagger: 0.04 }, L(103.26));
sfx(103.26, "impact-bass-1@1.85:0.27", -31);

// X14 A: no save / follow / comment on the real reel - only link + like
sceneOut("xm", L(104.08), "wipe"); sceneIn("xn", L(104.08), "wipe");
[[0, 104.20], [1, 104.94], [2, 105.50]].forEach(([i, t]) => { tl.fromTo("#xnx" + i, { opacity: 0, scale: 1.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.15, ease: "back.out(2)" }, L(t)); tl.set("#xn" + (i + 1) + " b", { textDecoration: "line-through", textDecorationColor: "#f4845d", textDecorationThickness: "6px" }, L(t) + 0.1); tl.to("#xn" + (i + 1) + " .xc", { color: "#4a4a4e", duration: 0.15 }, L(t) + 0.1); });
const lightB = (sel, t) => { tl.to(sel + " .xc", { color: "#09090a", background: "#f4845d", duration: 0.15 }, L(t)); tl.to(sel + " b", { color: "#f4845d", duration: 0.15 }, L(t)); tl.fromTo(sel + " .xc", { scale: 1 }, { scale: 1.15, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(t)); };
lightB("#xn4", 107.24); lightB("#xn5", 108.56);
gsap.set(["#xnw1", "#xnw2a", "#xnw2b"], { opacity: 0 });
tl.fromTo("#xnw1", { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, L(106.04));
tl.fromTo("#xnw2a", { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, L(106.84));
tl.fromTo("#xnw2b", { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, L(107.24));
sfx(104.23, "click-soft", -31); sfx(104.94, "click-soft", -31); sfx(105.50, "click-soft", -31); sfx(107.24, "pop", -30); sfx(108.56, "pop", -30);

// X15 B: what is happening now = training the algorithm (camera pushes into the real decision log)
sceneOut("xn", L(109.25), "whip"); sceneIn("xo", L(109.25), "whip");
camShow(109.25, 113.70, [100, 300, 900, 600], [770, 620, 1.6], [740, 600, 1.995]);
wordsIn("#xo1a", [109.32, 109.74, 109.94]);
wordsIn("#xo1b", [110.26, 110.78]);
wordsIn("#xo2", [110.94], 0.34);
wordsIn("#xo3", [111.58], 0.34);
wordsIn("#xo4", [112.12, 112.34, 112.88, 113.20]);
sfx(111.80, "sparkle", -32);
