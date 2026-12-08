// block o2: F573.9-628.1, assistant (orb) section 2. v8 timing = the AUDIO (whisper word starts, cross-checked with the karaoke
// underline in the source frames). The source edit jump-cuts inside the assistant replies (F~579.4 and F~605.9), so the
// sentences "altmış dakikada otuz dokuz aday yakaladı sistem / Uzmanlar otuz beşini eledi" and "Doksan reel taradık ... en güçlüsü bu"
// are NOT heard and are not shown.
["pa", "pb", "pc", "pd", "pe", "pf", "pg", "pi", "pj", "pk", "pl"].forEach(scene);
let seed = 0x0b2c11;
const rnd = () => { seed = (Math.imul(1664525, seed) + 1013904223) >>> 0; return seed / 4294967296; };
dimIn(0, 0.01); // v8: no program leak on the first frame
function cnt(sel, to, at, d) {
  const o = { v: 0 }, e = document.querySelector(sel);
  tl.fromTo(o, { v: 0 }, { v: to, duration: d, ease: "power2.out", onUpdate: () => { e.textContent = String(Math.round(o.v)); }, immediateRender: false }, at);
}

// ---------- PA "Şimdi sesli asistanımızla da bir konuşalım. Ne durumdayız bakalım." ----------
sceneIn("pa", 0, "pop");
drift("pa", 0, L(577.6), { rotationY: -6, rotationX: 2 }, { rotationY: 4, rotationX: 0 });
gsap.set("#paChip", { opacity: 0 });
tl.fromTo("#paCore", { scale: 0.9, svgOrigin: "300 300" }, { scale: 1.08, svgOrigin: "300 300", duration: 0.4, ease: "sine.inOut", yoyo: true, repeat: 8 }, 0);
tl.fromTo("#paRing", { rotation: 0, svgOrigin: "300 300" }, { rotation: 100, svgOrigin: "300 300", duration: 3.7, ease: "none" }, 0);
tl.fromTo("#paK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, 0.02);
wordsIn("#paA", [574.02]); wordsIn("#paB", [574.2], 0.3); wordsIn("#paC", [574.54], 0.3); wordsIn("#paD", [575.06, 575.12, 575.22]);
tl.fromTo("#paChip", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.15, ease: "back.out(2)" }, L(575.76));
sfx(573.92, "whoosh-short", -29); sfx(575.76, "pop", -31);

// ---------- PB "Seksen beş reel inceledik" ----------
sceneOut("pa", L(577.58), "fly"); sceneIn("pb", L(577.62), "fly");
drift("pb", L(577.62), L(579.5), { rotationY: 6, rotationX: 3 }, { rotationY: -3, rotationX: 0 });
tl.fromTo("#pbK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(577.64));
tl.fromTo("#pbC1", { y: 40, rotationX: 12 }, { y: 0, rotationX: 0, duration: 0.35, ease: "expo.out", immediateRender: false }, L(577.62));
cnt("#pbN1", 85, L(578.0), 0.6);
wordsIn("#pbR", [578.8], 0.3); wordsIn("#pbS", [579.0]);
tl.fromTo("#pbC1", { scale: 1 }, { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(578.6));
sfx(577.62, "whoosh-short", -29); sfx(578.0, "pop", -31);

// ---------- PC "panoda dört aday kaldı. İki adayın arka plan incelemesi bitti." ----------
sceneOut("pb", L(579.48), "whip"); sceneIn("pc", L(579.5), "whip");
drift("pc", L(579.5), L(583.4), { rotationY: 6 }, { rotationY: -4 });
const svgD = document.getElementById("pcDots");
const KEEP = [5, 17, 22, 33], P = [];
for (let i = 0; i < 39; i++) {
  const c = i % 13, r = Math.floor(i / 13), x = 40 + c * 58, y = 120 + r * 120;
  const d = mk("circle", { cx: x, cy: y, r: 20, fill: "#f5f5f4", "fill-opacity": 0.85 }, svgD);
  P.push({ d, x, y, k: KEEP.includes(i) });
}
P.forEach((p, i) => {
  if (p.k) {
    const j = KEEP.indexOf(i);
    tl.to(p.d, { attr: { fill: "#f4845d" }, duration: 0.15 }, L(579.6));
    tl.to(p.d, { attr: { cx: 110 + j * 190, cy: 280, r: 88 }, duration: 0.45, ease: "power3.inOut" }, L(579.9) + j * 0.04);
  } else {
    tl.to(p.d, { attr: { fill: "#4a4a4e" }, duration: 0.12 }, L(579.55) + rnd() * 0.15);
    tl.to(p.d, { attr: { cy: p.y + 380 + rnd() * 120 }, opacity: 0, duration: 0.4, ease: "power2.in" }, L(579.65) + rnd() * 0.3);
  }
});
tl.fromTo("#pcGlow", { opacity: 0.4 }, { opacity: 1, duration: 0.3 }, L(580.0));
tl.fromTo("#pcK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(579.52));
wordsIn("#pcC", [580.0, 580.32, 580.6], 0.3); wordsIn("#pcD", [580.9, 581.68], 0.3); wordsIn("#pcE", [582.52, 583.12]);
sfx(579.5, "whoosh", -30); sfx(579.65, "glitch-1", -34); sfx(580.0, "ping", -30);

// ---------- PD 4 candidates (rows are laid out from the first frame, each fills when its score is spoken) ----------
drift("pd", L(583.4), L(596.3), { rotationY: -5, rotationX: 3 }, { rotationY: 3, rotationX: 0 });
tl.fromTo("#pdK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(583.8));
const rows = document.getElementById("pdRows");
const C4 = [[83, "Çocuk Böcek Ezme Oyun Matı", 585.32], [80, "Ortopedik Köpek Yatağı", 588.9], [79, "Bebek Taşıma Yeleği", 592.16], [79, "Hello Kitty Pijama Takımı", 594.72]];
C4.forEach(([s, n, t], i) => {
  const r = document.createElement("div"); r.className = "card3"; r.id = "pdR" + i;
  r.style.cssText = `left:0; top:${i * 134}px; width:1580px; height:118px; border-radius:24px`;
  r.innerHTML = `<div class="pdIn" style="position:absolute; inset:0"><div class="hero" style="left:30px; top:28px; font-size:30px; font-family:var(--font-mono); font-weight:500; letter-spacing:0.1em; color:var(--mute)">#${i + 1}</div>` +
    `<div class="hero" style="left:120px; top:30px; font-size:62px">${n}</div>` +
    `<div style="position:absolute; right:150px; top:51px; width:${s * 3.4}px; height:16px; border-radius:8px; background:${i === 0 ? "#f4845d" : "rgba(245,245,244,0.4)"}" class="pdBar"></div>` +
    `<div class="hero ${i === 0 ? "acc" : ""}" style="right:30px; top:24px; font-size:76px; font-family:var(--font-mono); font-weight:700; letter-spacing:-0.06em">${s}</div></div>`;
  rows.appendChild(r);
  const inn = r.querySelector(".pdIn"); gsap.set(inn, { opacity: 0 });
  tl.fromTo(inn, { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, L(t));
  tl.fromTo(r.querySelector(".pdBar"), { scaleX: 0, transformOrigin: "100% 50%" }, { scaleX: 1, duration: 0.5, ease: "power3.out", immediateRender: false }, L(t) + 0.05);
  tl.fromTo(r, { boxShadow: "inset 0 0 0 1.5px rgba(255,255,255,0.08), 0 24px 60px rgba(0,0,0,0.6)" }, { boxShadow: "inset 0 0 0 4px rgba(244,132,93,0.95), 0 24px 60px rgba(0,0,0,0.6)", duration: 0.15, immediateRender: false }, L(t));
  tl.to(r, { boxShadow: "inset 0 0 0 1.5px rgba(255,255,255,0.08), 0 24px 60px rgba(0,0,0,0.6)", duration: 0.3 }, L(C4[i + 1] ? C4[i + 1][2] : 596.0));
  sfx(t, i === 0 ? "ping" : "pop", -31);
});
sceneOut("pc", L(583.38), "whip"); sceneIn("pd", L(583.4), "whip");

// ---------- PE "Kitty ile Snugg Babby hâlâ arka planda inceleniyor, sonuçları bekleniyor." ----------
sceneOut("pd", L(596.28), "whip"); sceneIn("pe", L(596.3), "whip");
drift("pe", L(596.3), L(600.85), { rotationY: 5 }, { rotationY: -3 });
tl.fromTo(".peSp", { rotation: 0, svgOrigin: "60 60" }, { rotation: 1440, svgOrigin: "60 60", duration: 4.6, ease: "none" }, L(596.3));
gsap.set("#peP", { rotationY: -10, rotationX: 4 });
gsap.set(".peBox", { opacity: 0 });
tl.fromTo("#peB4", { opacity: 0, scale: 1.04 }, { opacity: 1, scale: 1, duration: 0.15, ease: "power2.out", immediateRender: false }, L(596.46));
tl.fromTo("#peB3", { opacity: 0, scale: 1.04 }, { opacity: 1, scale: 1, duration: 0.15, ease: "power2.out", immediateRender: false }, L(597.2));
tl.fromTo("#peK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(596.35));
wordsIn("#peA", [598.0]); wordsIn("#peB", [598.66, 598.88], 0.3); wordsIn("#peC", [599.24], 0.3); wordsIn("#peD", [600.08, 600.5]);
sfx(596.3, "whoosh", -30); sfx(596.46, "click-soft", -31); sfx(597.2, "click-soft", -31);

// ---------- PF Alper: "Hangi ürünü satalım?" ----------
sceneOut("pe", L(600.83), "fly"); sceneIn("pf", L(600.85), "pop");
drift("pf", L(600.85), L(602.35), { rotationY: -4, z: -30 }, { rotationY: 2, z: 20 });
tl.fromTo("#pfK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(600.87));
wordsIn("#pfA", [600.95, 601.72], 0.3); wordsIn("#pfB", [601.9], 0.3);
tl.fromTo("#pfQ", { scale: 0.92 }, { scale: 1, duration: 0.4, ease: "expo.out", immediateRender: false }, L(600.85));
sfx(600.85, "whoosh-short", -29);

// ---------- PG "Alper, kazanan ürün belli: pelüş stres rahatlatıcı." ----------
sceneOut("pf", L(602.33), "fly"); sceneIn("pg", L(602.35), "fly");
drift("pg", L(602.35), L(606.25), { rotationY: 4, z: -40 }, { rotationY: -2, z: 40 });
const rg = document.getElementById("pgRg");
for (let i = 0; i < 24; i++) { const a = (i / 24) * Math.PI * 2; mk("line", { x1: 500 + Math.cos(a) * 200, y1: 500 + Math.sin(a) * 200, x2: 500 + Math.cos(a) * 385, y2: 500 + Math.sin(a) * 385 }, rg); }
tl.fromTo("#pgK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(602.37));
wordsIn("#pgA", [602.4, 603.02]); wordsIn("#pgA2", [603.46, 603.8]);
wordsIn("#pgB", [604.44, 604.9], 0.3); wordsIn("#pgC", [605.38], 0.32);
gsap.set("#pgMed", { rotationY: 16 });
tl.fromTo("#pgMed", { rotationY: 16 }, { rotationY: -8, duration: 2.0, ease: "sine.inOut", immediateRender: false }, L(602.35));
tl.fromTo("#pgMed", { scale: 1 }, { scale: 1.08, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(604.44));
tl.fromTo("#pgRays", { rotation: 0 }, { rotation: 30, duration: 3.9, ease: "none", immediateRender: false }, L(602.35));
tl.fromTo("#pgGlow", { opacity: 0.4, scale: 0.85 }, { opacity: 1, scale: 1.1, duration: 0.5, ease: "power2.out", immediateRender: false }, L(604.44));
sfx(602.35, "whoosh", -30); sfx(604.2, "riser@1.46:0.3", -34); sfx(604.44, "impact-bass-1@1.85:0.27", -26); sfx(605.38, "ping", -30);

// ---------- PI "Elinde oynanan küçük bir nesneyle stres ve sıkılma gibi her gün yaşanan bir derdi çözüyor." ----------
sceneOut("pg", L(606.28), "fly"); sceneIn("pi", L(606.3), "fly");
drift("pi", L(606.3), L(612.7), { rotationY: 5, rotationX: 2 }, { rotationY: -4, rotationX: 0 });
for (let k = 0; k < 6; k++) tl.fromTo("#piBl", { attr: { rx: 140, ry: 130 } }, { attr: { rx: 170, ry: 100 }, duration: 0.35, ease: "power2.inOut", yoyo: true, repeat: 1, immediateRender: false }, L(606.6) + k * 1.0);
wordsIn("#piA", [606.4, 607.12, 607.56, 607.9, 608.18]); wordsIn("#piB", [608.86], 0.32); wordsIn("#piC", [609.58, 609.72], 0.32); wordsIn("#piD", [610.42, 610.78, 610.96, 611.42, 611.6]);
sfx(606.3, "whoosh-short", -29); sfx(608.86, "pop", -31); sfx(609.72, "pop", -32);

// ---------- PJ "Reklamda fayda tek karede gözle görülür, parmakla bastırma sahnesi ilk saniyede kaydırmayı durduruyor." ----------
sceneOut("pi", L(612.68), "whip"); sceneIn("pj", L(612.7), "whip");
drift("pj", L(612.7), L(619.35), { rotationY: -6 }, { rotationY: 4 });
wordsIn("#pjA", [613.54, 614.04, 614.3]); wordsIn("#pjB", [614.7, 615.12], 0.32); wordsIn("#pjC", [615.96, 616.42, 616.96]); wordsIn("#pjD", [617.44, 617.64], 0.32);
gsap.set("#pjT", { opacity: 0 });
tl.fromTo("#pjTap", { opacity: 0, scale: 1.6, svgOrigin: "300 270" }, { opacity: 1, scale: 1, svgOrigin: "300 270", duration: 0.15, ease: "power2.out" }, L(615.96));
tl.fromTo("#pjBl", { attr: { rx: 170, ry: 160 } }, { attr: { rx: 220, ry: 110 }, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, L(616.42));
tl.fromTo("#pjRip", { opacity: 1, attr: { r: 50 } }, { opacity: 0, attr: { r: 290 }, duration: 0.7, ease: "power2.out" }, L(616.42));
tl.to("#pjTap", { opacity: 0, duration: 0.2 }, L(616.9));
tl.fromTo("#pjT", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.15 }, L(617.44));
const tO = { v: 0 }, tE = document.getElementById("pjT");
tl.fromTo(tO, { v: 0 }, { v: 1, duration: 1.0, ease: "none", onUpdate: () => { tE.textContent = tO.v.toFixed(1).replace(".", ",") + " sn"; }, immediateRender: false }, L(617.44));
tl.fromTo("#pjT", { scale: 1 }, { scale: 1.12, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, L(618.44));
sfx(612.7, "whoosh", -30); sfx(616.42, "click", -29); sfx(617.64, "ping", -30);

// ---------- PK "Ben olsam masada sıkılan, dikkatini toplamakta zorlanan çalışan açısıyla satardım." ----------
sceneOut("pj", L(619.33), "whip"); sceneIn("pk", L(619.35), "whip");
drift("pk", L(619.35), L(624.7), { rotationY: 5, z: -20 }, { rotationY: -3, z: 30 });
tl.fromTo(".pkc", { scale: 1.3, svgOrigin: "280 280" }, { scale: 1, svgOrigin: "280 280", duration: 0.5, ease: "expo.out", immediateRender: false }, L(619.35));
tl.fromTo("#pkK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(619.37));
wordsIn("#pkA", [619.46, 619.9]); wordsIn("#pkB", [620.3, 620.74], 0.32); wordsIn("#pkC", [621.55, 622.06, 622.64]); wordsIn("#pkD", [623.1], 0.32);
sfx(619.35, "whoosh-short", -29); sfx(623.1, "ping", -31);

// ---------- PL "Videosu da yapay zekâyla rahatça üretilebilir. Ben olsam" (same fan as b13 K0) ----------
sceneOut("pk", L(624.68), "fly"); sceneIn("pl", L(624.7), "fly");
gsap.set("#plFan", { rotationY: -14 });
tl.fromTo("#plFan", { rotationY: -14 }, { rotationY: -6, duration: 3.4, ease: "sine.inOut", immediateRender: false }, L(624.7));
tl.fromTo("#plK", { opacity: 0 }, { opacity: 1, duration: 0.15 }, L(624.72)); tl.to("#plHl", { opacity: 1, duration: 0.15 }, L(624.8));
wordsIn("#plA", [624.8], 0.3); wordsIn("#plB", [625.56, 625.86], 0.3); wordsIn("#plC", [626.28, 626.7]); wordsIn("#plD", [627.64, 628.08]);
sfx(624.7, "whoosh-short", -29);
