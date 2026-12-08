// block 1B: F6.2-32.4, lock screen idle -> full takeover (continues the dim of 1A)
gsap.set("#dim", { opacity: 1 });
tl.set("#dim", { opacity: 1 }, 0);
["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9"].forEach(scene);
gsap.set("#s1", { opacity: 1 }); // v8 S5: the first frame of the block is already built

// ---------- S1 gauge ----------
const gt = document.getElementById("gTicks");
for (let i = 0; i <= 40; i++) { // v8.1 denser, brighter scale: the opening frame must read as a full instrument
  const a = Math.PI + (i / 40) * Math.PI, M = i % 20 === 0, m = i % 4 === 0, r0 = M ? 288 : m ? 298 : 308;
  mk("line", { x1: 400 + Math.cos(a) * r0, y1: 420 + Math.sin(a) * r0, x2: 400 + Math.cos(a) * 332, y2: 420 + Math.sin(a) * 332, "stroke-width": M ? 8 : m ? 5 : 3, "stroke-opacity": M ? 0.95 : m ? 0.75 : 0.5 }, gt);
}
sceneIn("s1", 0, "cut");
drift("s1", L(6.22), L(8.3), { rotationY: 8, rotationX: 4 }, { rotationY: -3, rotationX: 0 });
tl.fromTo("#gauge", { scale: 0.85, rotationX: 40 }, { scale: 1, rotationX: 0, duration: 0.6, ease: "expo.out" }, L(6.22));
tl.fromTo("#needle", { rotation: -88, svgOrigin: "400 420" }, { rotation: 74, svgOrigin: "400 420", duration: 1.0, ease: "power2.in" }, L(6.3));
tl.to("#needle", { rotation: 88, svgOrigin: "400 420", duration: 0.5, ease: "elastic.out(1.2, 0.35)" }, L(7.3));
tl.fromTo("#gFill", { strokeDashoffset: 1131 }, { strokeDashoffset: 0, duration: 1.05, ease: "power2.in" }, L(6.3));
wordsIn("#s1a", [6.26, 6.86]);
wordsIn("#s1b", [7.04, 7.34], 0.34);
wordsIn("#s1c", [7.54, 7.92]);
sfx(6.22, "click-soft", -30); sfx(7.26, "impact-bass-1@1.85:0.27", -30);

// ---------- S2 v7 empty IG profile ----------
// purpose: "sıfır hesap" is seen, not read: a believable empty profile whose three zeros jump out at "0"
igPhone("#s2ph", "yeni.hesap");
gsap.set("#s2ph", { scale: 0.76, transformOrigin: "0% 0%", rotationY: 10, rotationX: 3 });
sceneOut("s1", L(8.3), "whip"); sceneIn("s2", L(8.3), "whip");
drift("s2", L(8.3), L(10.9), { rotationY: -6, rotationX: 3 }, { rotationY: 4, rotationX: 0 });
wordsIn("#s2a", [8.56, 8.82, 9.36]);
wordsIn("#s2s", [9.64], 0.34);
wordsIn("#s2ig", [9.96, 10.04, 10.32]);
tl.fromTo("#s2hero", { z: -260 }, { z: 0, duration: 0.5, ease: "expo.out" }, L(8.3)); // v8.1: phone + zero counters are on screen from the first frame
["#s2c0", "#s2c1", "#s2c2"].forEach((s, i) => tl.fromTo(s, { scale: 1 }, { scale: 1.14, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, L(9.66 + i * 0.12)));
["#s2phn0", "#s2phn1", "#s2phn2"].forEach((s, i) => tl.fromTo(s, { color: "#f5f5f4" }, { color: "#f4845d", duration: 0.2, immediateRender: false }, L(9.66 + i * 0.12)));
sfx(8.3, "whoosh-short", -27); sfx(9.66, "pop", -29); sfx(9.78, "pop", -31); sfx(9.90, "pop", -33);

// ---------- S3 v8 the phone runs itself (real reels from the program recording) ----------
// purpose: "telefon kendi çalışıyor, ben dokunmuyorum": real reels scroll and likes/links fire on their own, the touch counter stays at 0
phoneShell(document.getElementById("s3ph"));
["heart", "link", "heart", "link"].forEach((n, i) => { document.getElementById("s3b" + i).innerHTML = ikon(n, 170, "#f4845d", n === "heart" ? 1.5 : 3); });
gsap.set("#s3plane", { rotationX: 50, rotationZ: -12, scale: 0.88, transformOrigin: "50% 40%" });
sceneOut("s2", L(10.9), "fly"); sceneIn("s3", L(10.9), "fly");
drift("s3", L(11.02), L(13.45), { rotationY: 4 }, { rotationY: -3 });
wordsIn("#s3a", [11.02, 11.44]);
wordsIn("#s3b", [11.90, 12.26, 12.46, 12.70]);
wordsIn("#s3c", [12.82], 0.34);
gsap.set(["#s3n", "#s3nl"], { opacity: 0 }); tl.fromTo(["#s3n", "#s3nl"], { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.15, ease: "power2.out", immediateRender: false }, L(11.78));
// auto-scroll: reel -> like + link drop by themselves -> next reel
[11.05, 11.75, 12.45, 13.1].forEach((t, i) => {
  if (i) tl.to("#s3feed", { y: -752 * i, duration: 0.32, ease: "power3.inOut" }, L(t));
  tl.fromTo("#s3b" + i, { opacity: 0, scale: 0.3, y: 30 }, { opacity: 1, scale: 1.1, y: 0, duration: 0.18, ease: "back.out(2.5)", immediateRender: false }, L(t) + 0.3);
  tl.to("#s3b" + i, { opacity: 0, scale: 1.3, y: -40, duration: 0.25, ease: "power2.in" }, L(t) + 0.56);
  sfx(t + 0.34, "click-soft", -36);
});
tl.fromTo("#s3hfr", { strokeDashoffset: 2500 }, { strokeDashoffset: 0, duration: 0.45, ease: "power3.out" }, L(12.82));
tl.fromTo("#s3hf", { scale: 1.08, opacity: 0.4, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.35, ease: "expo.out", immediateRender: false }, L(12.82));
tl.fromTo("#s3tag", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, L(12.95));
tl.fromTo("#s3n", { scale: 1, transformOrigin: "0% 80%" }, { scale: 1.08, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(12.82));
sfx(10.96, "whoosh", -29); sfx(12.82, "impact-bass-1@1.85:0.27", -31);

// ---------- S4 v7 radar + locked answer ----------
// purpose: sets the promise of the video: the radar finds a product and the answer (with reasons) is locked until the end
document.getElementById("s4lk").innerHTML = ikon("lock", 150, "#f4845d", 1.8);
sceneOut("s3", L(13.45), "wipe"); sceneIn("s4", L(13.45), "wipe");
drift("s4", L(13.45), L(18.35), { rotationY: -6, rotationX: 2 }, { rotationY: 5, rotationX: 0 });
gsap.set("#s4rad", { rotationX: 52, transformOrigin: "50% 60%" });
gsap.set(["#s4hit", "#s4hitr"], { opacity: 0 });
tl.fromTo("#s4beam", { rotation: 0, svgOrigin: "300 300" }, { rotation: 1080, svgOrigin: "300 300", duration: 4.9, ease: "none" }, L(13.45));
tl.fromTo("#s4blips circle", { opacity: 0.3 }, { opacity: 1, duration: 0.2, stagger: 0.3 }, L(13.5));
tl.to("#s4hit", { opacity: 1, duration: 0.15 }, L(14.54));
tl.fromTo("#s4hitr", { attr: { r: 18 }, opacity: 1 }, { attr: { r: 90 }, opacity: 0, duration: 0.7, ease: "power2.out", repeat: 4 }, L(14.54));
wordsIn("#s4a", [13.72, 14.14]);
wordsIn("#s4b", [14.52, 15.00]);
tl.fromTo("#s4card", { rotationY: -24, z: -300 }, { rotationY: -6, z: 0, duration: 0.6, ease: "expo.out" }, L(13.45));
tl.fromTo("#s4scan", { x: 0 }, { x: 720, duration: 1.1, ease: "sine.inOut", repeat: 3, yoyo: true }, L(13.6));
tl.fromTo("#s4lk", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.12, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(15.0));
wordsIn("#s4c", [15.52, 15.94, 16.10, 16.60], 0.34);
tl.set("#s4c", { opacity: 0 }, L(17.04));
wordsIn("#s4d", [17.08, 17.80], 0.36);
gsap.set("#s4n", { opacity: 0 }); tl.set("#s4n", { opacity: 1 }, L(17.08)); // v8-e: no pre-text
sfx(13.45, "whoosh-short", -29); sfx(14.54, "ping", -31); sfx(17.06, "sparkle", -31);

// ---------- S5 v8 thrown reels (real reels) ----------
// purpose: most saved "product" videos get thrown out; the question is why
gsap.set("#s5r4", { boxShadow: "inset 0 0 0 5px #f4845d, 0 30px 70px rgba(0,0,0,0.7)" });
sceneOut("s4", L(18.35), "whip"); sceneIn("s5", L(18.35), "whip");
drift("s5", L(18.35), L(21.0), { rotationY: 9 }, { rotationY: -3 });
wordsIn("#s5a", [18.48, 18.66], 0.32);
wordsIn("#s5a2", [19.00, 19.38, 19.58], 0.32);
tl.set("#s5a, #s5a2", { opacity: 0 }, L(19.76));
wordsIn("#s5b", [19.94]);
wordsIn("#s5c", [20.40], 0.36);
wordsIn("#s5d", [20.58]);
// v8.1 one clean exit: X marks land in one beat, the rejected stack leaves together before "attığı."; r0 stays as the hero
[4, 3, 2, 1].forEach((i, k) => tl.to(`#s5r${i} .xx`, { opacity: 1, duration: 0.06 }, L(19.96 + k * 0.05)));
tl.to("#s5r4, #s5r3, #s5r2, #s5r1", { x: -460, y: 140, rotation: -24, opacity: 0, duration: 0.28, ease: "power2.in" }, L(20.30));
sfx(18.35, "whoosh-short", -27); sfx(19.96, "click-soft", -33); sfx(20.30, "whoosh-short", -31);

// ---------- S6 v8 saved real reels, most of them get the Amazon tint ----------
document.querySelectorAll(".s6bk").forEach((e) => { e.innerHTML = ikon("bookmark", 40, "#f5f5f4", 2.4); });
gsap.set("#s6grid", { rotationY: 16, rotationX: 4, transformOrigin: "0% 50%" });
sceneOut("s5", L(21.0), "fly"); sceneIn("s6", L(21.0), "fly");
drift("s6", L(21.02), L(24.35), { rotationY: -7, rotationX: 4 }, { rotationY: 4, rotationX: 0 });
tl.fromTo(".s6t", { z: -300, rotationX: 20 }, { z: 0, rotationX: 0, duration: 0.5, ease: "expo.out", stagger: 0.04 }, L(21.0));
tl.fromTo(".s6bk", { scale: 0, transformOrigin: "50% 0%" }, { scale: 1, duration: 0.2, ease: "back.out(2)", stagger: 0.06 }, L(21.46));
wordsIn("#s6a", [21.16, 21.46, 21.56]);
wordsIn("#s6a2", [22.30]);
wordsIn("#s6b", [22.80], 0.36);
[0, 1, 2, 4, 5, 7].forEach((i, k) => tl.to(`#s6t${i} .tint`, { opacity: 1, duration: 0.15 }, L(22.8 + k * 0.05)));
[3, 6].forEach((i) => tl.to(`#s6t${i}`, { boxShadow: "inset 0 0 0 4px #f5f5f4, 0 30px 70px rgba(0,0,0,0.7)", duration: 0.2 }, L(22.8)));
wordsIn("#s6c", [23.08]);
wordsIn("#s6d", [23.44]);
sfx(21.02, "whoosh", -29); sfx(22.74, "pop", -30);

// ---------- S7 keycard ----------
sceneOut("s6", L(24.35), "wipe"); sceneIn("s7", L(24.35), "wipe");
drift("s7", L(24.35), L(27.65), { rotationY: 7 }, { rotationY: -4 });
gsap.set("#s7ring", { opacity: 0 });
gsap.set(["#s7num", "#s7hero"], { opacity: 0 }); tl.set("#s7hero", { opacity: 1 }, L(24.40)); tl.set("#s7num", { opacity: 1 }, L(25.66)); tl.fromTo("#s7num", { scale: 1.08 }, { scale: 1, duration: 0.15, ease: "power2.out" }, L(25.66)); // v8-e: 1:1 ring replaces wireframe key/reader
tl.fromTo("#s7arc", { strokeDashoffset: 1571 }, { strokeDashoffset: 0, duration: 2.6, ease: "power1.inOut" }, L(24.40));
tl.to("#s7led", { backgroundColor: "#f4845d", duration: 0.15 }, L(27.1));
tl.fromTo("#s7ring", { opacity: 1, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 0, scale: 1.8, duration: 0.6, ease: "power2.out" }, L(27.1));
wordsIn("#s7a", [24.40, 24.56, 24.96, 25.12, 25.28], 0.3);
wordsIn("#s7b", [25.66], 0.36);
wordsIn("#s7c", [26.00, 26.54]);
wordsIn("#s7d", [27.10]);
sfx(24.35, "whoosh-short", -29); sfx(25.8, "click", -29); sfx(27.1, "ping", -31);

// ---------- S8 crowd ----------
// v8.1 S8: real reels instead of person icons; each gets a like ("herkes ... inanılmaz beğendi")
document.querySelectorAll(".s8h").forEach((e) => { e.innerHTML = ikon("heart", 110, "#f4845d", 1.5); });
gsap.set("#s8wall", { rotationY: 16, transformOrigin: "0% 50%" });
sceneOut("s7", L(27.65), "whip"); sceneIn("s8", L(27.65), "whip");
drift("s8", L(27.65), L(30.1), { rotationY: -6 }, { rotationY: 4 });
tl.fromTo(".s8h", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.2)", stagger: 0.05 }, L(28.31));
tl.to(".s8t", { boxShadow: "inset 0 0 0 4px #f4845d, 0 30px 70px rgba(0,0,0,0.7)", duration: 0.15, stagger: 0.03 }, L(29.37));
wordsIn("#s8a", [27.76]);
wordsIn("#s8b", [28.36], 0.36);
wordsIn("#s8c", [28.68, 29.14]);
wordsIn("#s8d", [29.42]);
wordsIn("#s8e", [29.88]);
sfx(27.65, "whoosh-short", -27); sfx(29.37, "sparkle", -31);

// ---------- S9 iris ----------
const bl9 = document.getElementById("s9blades");
for (let i = 0; i < 8; i++) {
  mk("path", { d: "M320 320 L320 20 A300 300 0 0 1 532 108 Z", fill: i % 2 ? "#141416" : "#1b1b1f", stroke: "rgba(245,245,244,0.18)", "stroke-width": 3, transform: `rotate(${i * 45} 320 320)`, class: "s9bl" }, bl9);
}
sceneOut("s8", L(30.1), "fly"); sceneIn("s9", L(30.15), "fly");
drift("s9", L(30.15), L(32.0), { rotationY: 6 }, { rotationY: -3 });
tl.fromTo(".s9bl", { scale: 1, svgOrigin: "320 320" }, { scale: 0.2, svgOrigin: "320 320", duration: 0.9, ease: "power3.inOut", stagger: 0.02 }, L(30.43));
tl.fromTo("#s9blades", { rotation: 0, svgOrigin: "320 320" }, { rotation: 70, svgOrigin: "320 320", duration: 1.0, ease: "power3.inOut" }, L(30.43));
tl.fromTo("#s9light", { scale: 0.2, svgOrigin: "320 320" }, { scale: 1, svgOrigin: "320 320", duration: 1.0, ease: "power3.out" }, L(30.5));
wordsIn("#s9a", [30.30]);
wordsIn("#s9b", [30.50, 30.68], 0.34);
wordsIn("#s9c", [30.90, 31.02, 31.36]);
wordsIn("#s9d", [31.76]);
sfx(30.15, "whoosh", -29); sfx(30.43, "riser@1.84:1.2", -34);

// ---------- exit: program starts ("Radar, ürün bulmaya başla.") ----------
sceneOut("s9", L(32.2), "fly");
// v6: dim continues into o1 (assistant scene)
sfx(32.15, "whoosh", -30);
