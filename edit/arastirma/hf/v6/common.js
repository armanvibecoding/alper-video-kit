// shared helpers; expects F0 (block start in final seconds) and DUR
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const L = (f) => +(f - F0).toFixed(3);
const NS = "http://www.w3.org/2000/svg";
const $ = (s) => document.querySelector(s);
const mk = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent.appendChild(e); return e; };
const SFX = [];
const sfx = (f, name, db) => SFX.push([+(f).toFixed(3), name, db]);

function resolveIn(sel, at, d = 0.4) {
  // v8 (V7-INCELEME S1/S8): no faint pre-text and no blur. A word is invisible until it is spoken, then it is in within 0.15 s
  // v8-e (ghost gate): the word is 0 until spoken, then 1 on the next frame (no faint in-between frame); only the scale settles
  tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.01, ease: "none" }, at);
  tl.fromTo(sel, { "--hf-word-scale": 1.06, "--hf-word-blur": "0px" }, { "--hf-word-scale": 1, duration: 0.15, ease: "power2.out" }, at);
}
// times are FINAL seconds
function wordsIn(sel, times, d = 0.38) { times.forEach((t, i) => resolveIn(sel + " span:nth-child(" + (i + 1) + ")", L(t), d)); }
function scramble(el, text, at, dur) {
  const glyphs = "ABCDEFGHIJKLMNOPRSTUVYZ0123456789#%+<>";
  let s = 0x27c0ffee; const frames = Math.max(2, Math.round(dur * 30)); const chars = Array.from(text);
  for (let f = 0; f <= frames; f++) {
    const lock = (f / frames) * chars.length;
    const row = chars.map((c, i) => { if (c === " " || i < lock) return c; s = (Math.imul(1664525, s) + 1013904223) >>> 0; return glyphs.charAt(s % glyphs.length); }).join("");
    tl.set(el, { textContent: row }, at + f / 30);
  }
}
// registry organic-light-leak-overlay recipe (local seconds)
function leak(id, t0, D) {
  const Lk = "#" + id;
  gsap.set(Lk, { opacity: 0 });
  tl.fromTo(Lk, { opacity: 0 }, { opacity: 0.36, duration: D * 0.24, ease: "sine.out" }, t0 + D * 0.08);
  tl.to(Lk, { opacity: 0.16, duration: D * 0.2, ease: "sine.inOut" }, t0 + D * 0.42);
  tl.to(Lk, { opacity: 0, duration: D * 0.26, ease: "sine.in" }, t0 + D * 0.68);
  tl.fromTo(Lk + " .amb", { xPercent: -20, scale: 0.92, rotation: -4 }, { xPercent: 18, scale: 1.1, rotation: 2, duration: D, ease: "sine.inOut" }, t0);
  tl.fromTo(Lk + " .red", { xPercent: 20, yPercent: -8, scale: 1.08 }, { xPercent: -16, yPercent: 8, scale: 0.94, duration: D, ease: "sine.inOut" }, t0);
  tl.fromTo(Lk + " .gold", { xPercent: -28, rotation: -6 }, { xPercent: 24, rotation: 4, duration: D, ease: "sine.inOut" }, t0);
}
// registry light-sweep-pass idea: one band crosses once (local seconds)
function band(sel, at, from, to, d = 0.6) {
  gsap.set(sel, { x: from, opacity: 0 });
  tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.08, ease: "none" }, at);
  tl.fromTo(sel, { x: from }, { x: to, duration: d, ease: "power2.inOut" }, at);
  tl.to(sel, { opacity: 0, duration: 0.08, ease: "none" }, at + d - 0.08);
}
function dimIn(t, d = 0.35) { gsap.set("#dim", { opacity: 0 }); tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: d, ease: "power2.out" }, t); }
function dimOut(t, d = 0.35) { tl.to("#dim", { opacity: 0, duration: d, ease: "power2.inOut" }, t); }

// ---- scene machinery (local seconds) ----
const defs = document.getElementById("fxdefs");
const blurP = {};
function scene(id) {
  const f = mk("filter", { id: "bl_" + id, x: "-10%", y: "0%", width: "120%", height: "100%" }, defs);
  const n = mk("feGaussianBlur", { in: "SourceGraphic", stdDeviation: "0 0" }, f);
  blurP[id] = { p: { v: 0 }, n: n };
  document.querySelector("#" + id + " .wh").style.filter = "url(#bl_" + id + ")";
  gsap.set("#" + id, { opacity: 0 });
}
// v6.1: short whip (0.32 s) so a text-less transition frame never lasts more than 0.2 s
const WH = 0.32;
function blurEnv(id, t) {
  const b = blurP[id]; const w = () => b.n.setAttribute("stdDeviation", b.p.v.toFixed(2) + " 0");
  tl.to(b.p, { v: 14, duration: WH / 2, ease: "power3.in", onUpdate: w }, t);
  tl.to(b.p, { v: 0, duration: WH / 2, ease: "power3.out", onUpdate: w }, t + WH / 2);
}
function wbar(t) {
  if (!document.getElementById("wbar")) return;
  gsap.set("#wbar", { opacity: 0, x: -40 });
  tl.fromTo("#wbar", { x: -40, opacity: 1 }, { x: 1940, opacity: 1, duration: 0.3, ease: "power3.out", immediateRender: false }, t);
  tl.set("#wbar", { opacity: 0 }, t + 0.31);
}
// text-bearing elements of a scene (v6: text never travels across the frame edge)
function textsOf(id) {
  const out = [];
  document.querySelectorAll("#" + id + " *").forEach((el) => {
    if (el.closest("svg") && el.tagName !== "text") return;
    for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { out.push(el); break; }
  });
  return out;
}
// v8 (V7-INCELEME S2/S5): a scene change takes at most 0.15 s. The outgoing scene's words vanish on the cut frame
// (no text crossfade); the incoming scene is fully built from its first frame and only settles with a short camera move.
function sceneIn(id, t, kind) {
  const S = "#" + id;
  tl.fromTo(S, { opacity: 0 }, { opacity: 1, duration: 0.01, ease: "none" }, t); // v8.1 clean cut: the new scene is whole on its first frame, the move below gives the energy
  const m = { whip: [{ x: 140 }, { x: 0 }], wipe: [{ x: -120 }, { x: 0 }], fly: [{ z: -320 }, { z: 0 }], pop: [{ z: -200 }, { z: 0 }], rise: [{ y: 90 }, { y: 0 }], flip: [{ rotationY: -14 }, { rotationY: 0 }], sink: [{ y: -90 }, { y: 0 }] }[kind];
  if (m) tl.fromTo(S + " .fly", m[0], Object.assign({ duration: 0.4, ease: "expo.out", immediateRender: false }, m[1]), t);
}
function sceneOut(id, t, kind) {
  const S = "#" + id;
  const T = textsOf(id); if (T.length) tl.set(T, { visibility: "hidden" }, t);
  tl.to(S, { opacity: 0, duration: 0.01, ease: "none" }, t); // v8.1 no cross-fade between scenes
}
function drift(id, t0, t1, a, b) {
  tl.fromTo("#" + id + " .cam", a, Object.assign({ duration: Math.max(0.2, t1 - t0), ease: "sine.inOut" }, b), t0);
}
