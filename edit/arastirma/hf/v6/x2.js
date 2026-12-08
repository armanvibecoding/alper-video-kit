// v8-e sample F113.70-157.30 (rest of e1): every sentence = A (hero graphic) or B (program camera >= 1.6x into the real reel/log + keyword >= 120 px).
// Word times from blok-whisper wb_e1.json. The program headline ("Algoritma eğitiliyor") and the recording clock never enter a camera window.
gsap.set("#dim", { opacity: 1, background: "rgba(9,9,10,0.97)" }); tl.set("#dim", { opacity: 1 }, 0); // v8-e: program behind takeover scenes <= 3 %
const SC = ["ya", "yb", "yc", "yd", "ye", "yf", "yg", "yh", "yi", "yj"];
document.querySelectorAll("[data-ik]").forEach((e) => { e.innerHTML = ikon(e.dataset.ik, +e.dataset.s, "currentColor", +(e.dataset.w || 1.6)); });
phoneShell($("#yaph")); gsap.set("#yaph", { scale: 0.8, transformOrigin: "0% 0%", rotationY: 12 });
SC.forEach(scene);

// ---- program camera window (mode B), same as x1 ----
const CW = $("#cw"), PV = $("#pv");
gsap.set(CW, { opacity: 0 });
function camShow(t0, t1, box, a, b) {
  const [l, tp, w, h] = box, at = L(t0), bt = L(t1);
  const pos = ([cx, cy, z]) => ({ x: w / 2 - cx * z, y: h / 2 - cy * z, scale: z });
  tl.set(CW, { left: l, top: tp, width: w, height: h, rotationY: 0, rotationX: 0 }, at - 0.02);
  tl.set(PV, pos(a), at - 0.02);
  tl.fromTo(CW, { opacity: 0 }, { opacity: 1, duration: 0.01, ease: "none", immediateRender: false }, at);
  tl.fromTo(CW, { z: -160 }, { z: 0, duration: 0.4, ease: "expo.out", immediateRender: false }, at);
  tl.to(PV, Object.assign(pos(b), { duration: Math.max(0.4, bt - at - 0.2), ease: "sine.inOut" }), at + 0.05);
  tl.to(CW, { opacity: 0, duration: 0.01, ease: "none" }, bt - 0.1);
}
const lightIc = (sel, t) => { tl.to(sel + " .ib", { color: "#f4845d", boxShadow: "inset 0 0 0 4px rgba(244,132,93,0.95), 0 40px 90px rgba(244,132,93,0.25)", duration: 0.2 }, L(t)); tl.fromTo(sel + " .ib", { scale: 1 }, { scale: 1.12, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(t)); tl.to(sel + " b", { color: "#f5f5f4", duration: 0.2 }, L(t)); };
const offAt = (ids, t) => tl.set(ids, { opacity: 0 }, L(t) - 0.04);

// Y1 A: the real reel on a phone + what the system is for (three hero pairs replace each other on the beat)
sceneIn("ya", 0, "cut");
drift("ya", 0, L(120.70), { rotationY: -5 }, { rotationY: 3 });
wordsIn("#ya0", [113.72, 113.90]); wordsIn("#ya0b", [114.32, 114.68, 115.08]);
offAt(["#ya0"], 116.68);
wordsIn("#ya1a", [116.68]); wordsIn("#ya1b", [117.18]);
offAt(["#ya1a", "#ya1b"], 117.64);
wordsIn("#ya2a", [117.64]); wordsIn("#ya2b", [118.00]);
offAt(["#ya2a", "#ya2b"], 119.06);
wordsIn("#ya3a", [119.06, 119.26]); wordsIn("#ya3b", [119.62]);
sfx(116.68, "pop", -31); sfx(117.64, "click-soft", -31); sfx(119.62, "sparkle", -32);

// Y2 B: camera on the real reel playing in the program phone
sceneOut("ya", L(120.70), "whip"); sceneIn("yb", L(120.70), "whip");
camShow(120.70, 123.12, [110, 290, 600, 620], [247, 560, 1.6], [247, 500, 2.0]);
wordsIn("#yb0", [120.72, 121.10, 121.26]); wordsIn("#yb0b", [121.36, 121.80]);
wordsIn("#yb1", [121.96]);
wordsIn("#yb2", [122.46, 122.74]);
sfx(120.70, "whoosh-short", -30); sfx(121.96, "pop", -31);

// Y3 A: three real reels, each gets the "fits the pattern" check
sceneOut("yb", L(123.12), "fly"); sceneIn("yc", L(123.12), "fly");
drift("yc", L(123.12), L(127.72), { rotationY: 6 }, { rotationY: -3 });
gsap.set(".ycok", { opacity: 0 });
[["#ycc0", 126.22], ["#ycc1", 126.40], ["#ycc2", 126.58]].forEach(([s, t]) => tl.fromTo(s, { opacity: 0, scale: 1.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.15, ease: "back.out(2)", immediateRender: false }, L(t)));
wordsIn("#yc0", [123.16, 123.64, 123.92]);
wordsIn("#yc0b", [124.42, 124.80, 125.00]);
wordsIn("#yc1", [126.22]);
wordsIn("#yc2", [126.54]);
sfx(126.22, "click-soft", -31); sfx(126.40, "click-soft", -31); sfx(126.58, "pop", -30);

// Y4 A: a real reel stamped AI
sceneOut("yc", L(127.72), "whip"); sceneIn("yd", L(127.72), "whip");
drift("yd", L(127.72), L(131.42), { rotationY: -6 }, { rotationY: 4 });
tl.fromTo("#ydai", { scale: 1 }, { scale: 1.12, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(128.38));
wordsIn("#yd0", [127.74]);
wordsIn("#yd1", [128.38, 128.72]);
wordsIn("#yd2", [129.18]);
wordsIn("#yd3", [129.42, 129.80, 130.08]);
wordsIn("#yd4", [130.42, 131.12]);
sfx(128.38, "sparkle", -32);

// Y5 A: the track - fast test now, influencer / UGC later
sceneOut("yd", L(131.42), "wipe"); sceneIn("ye", L(131.42), "wipe");
drift("ye", L(131.42), L(137.72), { rotationY: 4, rotationX: 2 }, { rotationY: -3, rotationX: 0 });
wordsIn("#ye1", [131.48, 132.40]);
lightIc("#ye_n1", 132.40); lightIc("#ye_n2", 133.00); lightIc("#ye_n3", 134.14);
gsap.set("#yeb", { opacity: 0 }); tl.fromTo("#yeb", { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, L(135.20));
tl.to(["#ye_n2 .ib", "#ye_n3 .ib"], { boxShadow: "inset 0 0 0 4px rgba(245,245,244,0.5), 0 40px 90px rgba(0,0,0,0.7)", color: "#f5f5f4", duration: 0.2 }, L(136.34));
sfx(132.40, "pop", -30); sfx(133.00, "click-soft", -31); sfx(134.14, "click-soft", -31);

// Y6 A: seven products tested small, the winners grow (scale)
sceneOut("ye", L(137.72), "fly"); sceneIn("yf", L(137.72), "fly");
drift("yf", L(137.72), L(143.30), { rotationY: 5 }, { rotationY: -3 });
gsap.set(".yfbar", { height: 240, transformOrigin: "50% 100%" }); // seven products on screen from the first frame (no empty bars)
tl.fromTo(".yfbar", { scaleY: 1 }, { scaleY: 1.12, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", stagger: 0.05, immediateRender: false }, L(140.18));
tl.to(["#yfb1", "#yfb4"], { background: "linear-gradient(180deg, #f4845d, #c9603f)", duration: 0.15 }, L(141.28));
tl.to(["#yfb0", "#yfb2", "#yfb3", "#yfb5", "#yfb6"], { scaleY: 0.4, opacity: 0.5, duration: 0.3 }, L(141.28));
tl.to(["#yfb1", "#yfb4"], { height: 540, duration: 0.45, ease: "expo.out" }, L(142.06));
wordsIn("#yf0", [138.26]); wordsIn("#yf0b", [138.70]); wordsIn("#yf0c", [139.28]); offAt(["#yf0", "#yf0b", "#yf0c"], 140.18);
wordsIn("#yf1", [140.18, 140.78, 141.06]);
wordsIn("#yf2", [141.28]);
wordsIn("#yf3", [142.06]);
sfx(140.18, "click-soft", -31); sfx(142.06, "impact-bass-1@1.85:0.27", -31);

// Y7 B: camera pushes into the real "İzlendi" log (headline stays out of frame)
sceneOut("yf", L(143.30), "whip"); sceneIn("yg", L(143.30), "whip");
camShow(143.30, 146.02, [100, 300, 900, 600], [770, 620, 1.6], [740, 600, 2.0]);
wordsIn("#yg1", [143.38]);
wordsIn("#yg2", [143.90]);
wordsIn("#yg3", [144.52]);
wordsIn("#yg4", [144.76, 145.10, 145.32]);
sfx(143.30, "whoosh-short", -30); sfx(144.52, "pop", -31);

// Y8 A: under one hour ring
sceneOut("yg", L(146.02), "fly"); sceneIn("yh", L(146.02), "fly");
drift("yh", L(146.02), L(151.22), { rotationY: -5, rotationX: 3 }, { rotationY: 4, rotationX: 0 });
gsap.set("#yharc", { strokeDashoffset: 1500 }); tl.fromTo("#yharc", { strokeDashoffset: 1500 }, { strokeDashoffset: 260, duration: 4.5, ease: "power1.inOut" }, L(146.10));
wordsIn("#yh0", [146.10, 146.76, 147.02]);
wordsIn("#yh1", [147.46, 147.68]);
gsap.set(["#yhc1", "#yhc2"], { opacity: 0 }); tl.set("#yhc1", { opacity: 1 }, L(147.46)); tl.set("#yhc2", { opacity: 1 }, L(147.68)); // v8-e: ring words only when spoken
["#ye_n1 b", "#ye_n2 b", "#ye_n3 b"].forEach((s, i) => { gsap.set(s, { opacity: 0 }); tl.set(s, { opacity: 1 }, L([132.40, 133.00, 134.14][i])); });
wordsIn("#yh2", [148.12, 148.50]);
wordsIn("#yh3", [149.60, 150.32, 150.68]);
sfx(147.68, "pop", -31); sfx(150.68, "ping", -32);

// Y9 B: camera on the real training reel in the program phone (closer than Y2)
sceneOut("yh", L(151.22), "wipe"); sceneIn("yi", L(151.22), "wipe");
camShow(151.22, 153.86, [110, 290, 600, 620], [247, 620, 1.7], [247, 520, 2.1]);
wordsIn("#yi0", [151.30]); wordsIn("#yi0b", [151.82]);
wordsIn("#yi1", [152.26]);
wordsIn("#yi2", [153.16, 153.44]);
sfx(151.22, "whoosh-short", -30); sfx(152.26, "pop", -31);

// Y10 A: what you train with is what comes back
sceneOut("yi", L(153.86), "whip"); sceneIn("yj", L(153.86), "whip");
drift("yj", L(153.86), L(157.30), { rotationY: 5 }, { rotationY: -3 });
tl.to("#yjar", { strokeDashoffset: 0, duration: 0.4, ease: "power3.out" }, L(154.50));
[["#yjo0", 155.12], ["#yjo1", 155.34], ["#yjo2", 155.52]].forEach(([s, t]) => tl.fromTo(s, { boxShadow: "inset 0 0 0 1.5px rgba(255,255,255,0.12), 0 30px 70px rgba(0,0,0,0.7)" }, { boxShadow: "inset 0 0 0 6px #f4845d, 0 30px 70px rgba(0,0,0,0.7)", duration: 0.15, immediateRender: false }, L(t)));
wordsIn("#yj1", [154.12]);
wordsIn("#yj2", [154.50]);
wordsIn("#yj3", [155.12, 155.34]);
wordsIn("#yj4", [155.52, 155.84, 156.48]);
sfx(154.50, "whoosh-short", -31); sfx(155.12, "click-soft", -31); sfx(155.34, "click-soft", -31); sfx(155.52, "pop", -30);
sceneOut("yj", L(157.28), "cut");
