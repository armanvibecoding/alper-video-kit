// v6 accompaniment engine: small layers in the program's free areas (all times are FINAL seconds)
const ES = document.getElementById("ES");
// v6.3 (founder: key word >=90 px, card readable >=2.0 s): big opaque cards over the LOWER program lists only;
// the program headline/counters (y<540) and the phone (x<540) stay visible
const SLOT = {
  B: { x: 548, y: 560, w: 1292, h: 350 },
  Bw: { x: 548, y: 560, w: 1292, h: 350 },
  A: { x: 1120, y: 540, w: 720, h: 370 },
};
const CARDS = [], STARTS = [];
// card height follows its content, bottom stays on the slot's bottom edge
function hug(card, S, h) { card.style.height = Math.min(S.h, Math.ceil(h)) + "px"; card.style.top = S.y + S.h - Math.min(S.h, Math.ceil(h)) + "px"; }
let EQN = 0;
function el(tag, cls, css, parent, html) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (css) e.style.cssText = css;
  if (html !== undefined) e.innerHTML = html;
  (parent || ES).appendChild(e);
  return e;
}
// widths are measured again once the SF fonts are in (fallback metrics are narrower)
const FITS = [];
function fitW(e, maxW, minPx) {
  const f = () => { let s = parseFloat(e.style.fontSize); while (e.scrollWidth > maxW && s > minPx) { s -= 2; e.style.fontSize = s + "px"; } return s; };
  FITS.push(f);
  return f();
}
document.fonts.ready.then(() => FITS.forEach((f) => f()));
const ICON = {
  check: '<svg class="ic" viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  dot: '<svg class="ic" viewBox="0 0 24 24"><circle cx="12" cy="12" r="6" fill="currentColor"/></svg>',
  x: '<svg class="ic" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/></svg>',
  arrow: '<svg viewBox="0 0 40 24" style="width:40px;height:24px;flex:none"><path d="M2 12h32M24 3l10 9-10 9" fill="none" stroke="#f4845d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
};
// exits are placed after all events are known: each card stays >= 2.0 s after its last word, never into the next event
function ESDONE() {
  const st = STARTS.slice().sort((a, b) => a - b), end = F0 + DUR - 0.1, short = [];
  CARDS.forEach((r) => {
    const nxt = st.find((x) => x > r.t0 + 0.01);
    const cap = Math.min(nxt !== undefined ? nxt - 0.05 : end, end);
    const want = Math.max(r.t1, r.last + 2.0, r.t0 + 2.4);
    const t1 = Math.min(want, cap);
    if (t1 - r.last < 2.0) short.push([r.t0, +(t1 - r.last).toFixed(2)]);
    tl.to(r.card, { opacity: 0, y: 14, duration: 0.22, ease: "power2.in" }, L(t1) - 0.22);
  });
  window.__ESHORT = short;
}
// card shell in a slot; returns { card, body }
function shell(t0, t1, slot, kicker, h) {
  const S = SLOT[slot]; const H = h || S.h;
  const id = "eq" + ++EQN;
  const card = el("div", "eq", `left:${S.x}px; top:${S.y + S.h - H}px; width:${S.w}px; height:${H}px`);
  card.id = id;
  el("div", "bar", "", card);
  const k = el("div", "k", "", card, kicker);
  gsap.set(card, { opacity: 0 });
  tl.fromTo(card, { opacity: 1, clipPath: `inset(0px ${S.w}px 0px 0px round 18px)`, x: -16 }, { opacity: 1, clipPath: "inset(0px 0px 0px 0px round 18px)", x: 0, duration: 0.34, ease: "power3.out", immediateRender: false }, L(t0));
  tl.fromTo(card.querySelector(".bar"), { scaleY: 0, transformOrigin: "50% 0%" }, { scaleY: 1, duration: 0.3, ease: "power3.out", immediateRender: false }, L(t0) + 0.04);
  tl.fromTo(k, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.25, ease: "power2.out", immediateRender: false }, L(t0) + 0.1);
  const rec = { card, t0, t1, last: t0 }; CARDS.push(rec); STARTS.push(t0);
  return { card, S, H, rec };
}
// kinetic quote: lines = [["word", "*accent", ...], [...]]; wt = per-word FINAL times (optional)
function Q(t0, t1, o) {
  const { card, S, H, rec } = shell(t0, t1, o.slot || "B", o.k, o.h);
  const words = o.lines.flat();
  const m = el("div", "m", `top:62px; width:${S.w - 64}px; white-space:normal; line-height:1.02; font-size:${S.w > 900 ? 112 : 100}px`, card);
  const spans = words.map((w) => el("span", w[0] === "*" ? "a" : "", "", m, w[0] === "*" ? w.slice(1) : w));
  // shrink only if the words do not fit the card (floor 90 px)
  const f = () => { let s = parseFloat(m.style.fontSize); while ((m.scrollHeight > H - 80 || m.scrollWidth > S.w - 60) && s > 90) { s -= 2; m.style.fontSize = s + "px"; } };
  const fh = () => { f(); hug(card, S, 62 + m.scrollHeight + 34); };
  FITS.push(fh); fh();
  // v8 S1: a word appears from nothing when it is spoken (no faint pre-text)
  gsap.set(spans, { opacity: 0 });
  spans.forEach((sp, i) => {
    const t = o.wt ? L(o.wt[Math.min(i, o.wt.length - 1)]) : L(t0) + 0.16 + i * 0.075;
    rec.last = Math.max(rec.last, F0 + t);
    tl.fromTo(sp, { opacity: 0, "--hf-word-scale": 1.06 }, { opacity: 1, "--hf-word-scale": 1, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
  });
  return card;
}
// chips that light up / tick / get struck as they are said: items = [{s, t, mode: "on"|"check"|"strike"}]
// strip of all items (small, from the first frame) + one spotlight line with the item being said (>=90 px)
function LIST(t0, t1, o) {
  const { card, S, H, rec } = shell(t0, t1, o.slot || "B", o.k, o.h);
  const row = el("div", "chips", `top:58px; flex-wrap: wrap; width:${S.w - 60}px; white-space: normal; row-gap: 8px`, card);
  const chips = o.items.map((it) => el("div", "chip", "height:44px; font-size:24px; padding:0 16px", row, (it.mode === "strike" ? ICON.dot : ICON.check) + `<span>${it.s}</span>` + (it.mode === "strike" ? '<i class="st"></i>' : "")));
  const big = o.items.map((it, i) => {
    const b = el("div", "m lbig", `top:0; bottom:26px; display:flex; align-items:flex-end; width:${S.w - 64}px; white-space:normal; line-height:0.98; font-size:${S.w > 900 ? 108 : 96}px`, card,
      `<span style="opacity:1; position:relative">${it.s}` + (it.mode === "strike" ? '<i class="bst"></i>' : "") + "</span>");
    const f = () => { let s = parseFloat(b.style.fontSize); const sp = b.querySelector("span"); while ((sp.offsetWidth > S.w - 64 || sp.offsetHeight > H - 150) && s > 90) { s -= 2; b.style.fontSize = s + "px"; } };
    FITS.push(f); f();
    gsap.set(b, { opacity: 0 });
    return b;
  });
  const fh = () => { const bh = Math.max(...big.map((b) => b.querySelector("span").offsetHeight)); hug(card, S, 58 + row.offsetHeight + 22 + bh + 26); };
  FITS.push(fh); fh();
  // v8: the chip strip is the card's content from the first frame; big items appear when said, hard cut between them
  o.items.forEach((it, i) => {
    const T = L(it.t), c = chips[i], b = big[i];
    rec.last = Math.max(rec.last, it.t);
    if (i) tl.set(big[i - 1], { opacity: 0 }, T - 0.04);
    tl.fromTo(b, { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, T); // enters from above: never below the card edge
    if (it.mode === "strike") {
      b.querySelector("span").style.color = "#f5f5f4";
      const st = b.querySelector(".bst"); gsap.set(st, { scaleX: 0 });
      tl.to(st, { scaleX: 1, duration: 0.25, ease: "power3.out" }, T + 0.1);
      tl.to(b.querySelector("span"), { color: "#7a7a7e", duration: 0.2 }, T + 0.3);
      const cs = c.querySelector(".st"); gsap.set(cs, { scaleX: 0 });
      tl.to(cs, { scaleX: 1, duration: 0.25, ease: "power3.out" }, T);
    } else {
      b.querySelector("span").style.color = "#f5f5f4";
      tl.to(c, { color: "#f5f5f4", backgroundColor: "rgba(244,132,93,0.22)", boxShadow: "inset 0 0 0 2px rgba(244,132,93,0.95)", duration: 0.18, ease: "power2.out" }, T);
      tl.to(c.querySelector(".ic"), { color: "#f4845d", duration: 0.15 }, T);
      tl.fromTo(b.querySelector("span"), { color: "#f4845d" }, { color: "#f5f5f4", duration: 0.5, ease: "power1.out", immediateRender: false }, T + 0.2);
    }
  });
  return card;
}
// one pair at a time: "A -> B"; pairs = [[a, b, t]]
function MAP(t0, t1, o) {
  const { card, S, rec } = shell(t0, t1, "B", o.k);
  o.pairs.forEach(([a, b, t], i) => {
    const r = el("div", "m", `top:70px; display:flex; align-items:center; gap:34px; font-size:104px`, card, `<span style="opacity:1; color:#8a8a8e">${a}</span><svg viewBox="0 0 40 24" style="width:90px;height:54px;flex:none"><path d="M2 12h32M24 3l10 9-10 9" fill="none" stroke="#f4845d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="a" style="opacity:1">${b}</span>`);
    fitW(r, S.w - 64, 90);
    if (!i) hug(card, S, 70 + 120 + 40);
    rec.last = Math.max(rec.last, t);
    if (i) { gsap.set(r, { opacity: 0 }); tl.fromTo(r, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, L(t)); }
    const nx = o.pairs[i + 1];
    if (nx) tl.set(r, { opacity: 0 }, L(nx[2]) - 0.04);
  });
  return card;
}
// big number + words on one line
function STAT(t0, t1, o) {
  const { card, S, rec } = shell(t0, t1, o.slot || "B", o.k);
  const m = el("div", "m", "top:54px; font-size:96px; display:flex; flex-direction:column; gap:6px", card, `<span class="a" style="font-size:176px; letter-spacing:-0.05em; line-height:0.9">${o.big}</span><span style="color:#f5f5f4; line-height:1">${o.small}</span>`);
  fitW(m, S.w - 64, 90);
  hug(card, S, 54 + 160 + 6 + 98 + 30);
  const [a, b] = m.querySelectorAll("span");
  rec.last = Math.max(o.tb || t0, o.ts || t0);
  gsap.set([a, b], { opacity: 0 });
  tl.fromTo(a, { opacity: 0, scale: 0.9, transformOrigin: "0% 70%" }, { opacity: 1, scale: 1, duration: 0.15, ease: "power2.out", immediateRender: false }, L(o.tb || t0 + 0.15));
  tl.to(a, { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, L(o.tb || t0 + 0.15) + 0.15);
  tl.fromTo(b, { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, L(o.ts || t0 + 0.4));
  return card;
}
// counter change on the panel headline: ring on the number that changed + pill above it
const mcv = document.createElement("canvas").getContext("2d");
function CNT(t, o) {
  const [x0, y0, x1, y1] = o.box;
  mcv.font = "500 40px SFPro, sans-serif";
  const full = mcv.measureText(o.text).width;
  const k = (x1 - x0) / full;
  const pre = o.which === 0 ? "" : o.text.slice(0, o.text.indexOf(",") + 2);
  const numS = String(o.to);
  const nx = x0 + mcv.measureText(pre).width * k, nw = mcv.measureText(numS).width * k * 1.08;
  const cx = nx + nw / 2, cy = (y0 + y1) / 2, rx = nw / 2 + 26, ry = (y1 - y0) / 2 + 16;
  const sv = document.createElementNS(NS, "svg");
  sv.setAttribute("viewBox", "0 0 1920 1080"); sv.style.cssText = "position:absolute; left:0; top:0; width:1920px; height:1080px";
  ES.appendChild(sv);
  const P = 2 * Math.PI * Math.sqrt((rx * rx + ry * ry) / 2);
  const ring = mk("ellipse", { cx, cy, rx, ry, fill: "none", stroke: "#f4845d", "stroke-width": 5, "stroke-dasharray": P, "stroke-dashoffset": P, transform: `rotate(-90 ${cx} ${cy})` }, sv);
  const halo = mk("ellipse", { cx, cy, rx, ry, fill: "none", stroke: "#f4845d", "stroke-width": 3, opacity: 0 }, sv);
  tl.fromTo(ring, { attr: { "stroke-dashoffset": P } }, { attr: { "stroke-dashoffset": 0 }, duration: 0.38, ease: "power2.out", immediateRender: false }, L(t));
  tl.fromTo(halo, { opacity: 0.9, scale: 1, svgOrigin: `${cx} ${cy}` }, { opacity: 0, scale: 1.6, svgOrigin: `${cx} ${cy}`, duration: 0.6, ease: "power2.out", immediateRender: false }, L(t) + 0.36);
  tl.to(ring, { opacity: 0, duration: 0.3, ease: "power2.in" }, L(t) + (o.d || 2.6) - 0.3);
  const p = el("div", "ept cntp", `left:${Math.round(nx - 16)}px; top:${Math.round(y0 - 132)}px`, ES, `<i></i>${o.label}<b>${o.from} → ${o.to}</b>`);
  // keep the big pill left of the balloon column (x < 1140)
  // and right of the program's breadcrumb chip (x 543-610, y 96-105); shrink the numbers (floor 72 px) before overlapping it
  const fx = () => {
    const bb = p.querySelector("b"); let fs = 90; bb.style.fontSize = fs + "px";
    const L0 = Math.max(625, Math.round(nx - 16)); p.style.left = L0 + "px";
    while (L0 + p.offsetWidth > 1140 && fs > 72) { fs -= 2; bb.style.fontSize = fs + "px"; }
    if (L0 + p.offsetWidth > 1140) p.style.left = Math.max(625, 1140 - p.offsetWidth) + "px";
  };
  FITS.push(fx); fx();
  gsap.set(p, { opacity: 0 });
  tl.fromTo(p, { opacity: 0, y: 16, scale: 0.9, transformOrigin: "0% 100%" }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(2)", immediateRender: false }, L(t) + 0.1);
  tl.fromTo(p.querySelector("b"), { scale: 1 }, { scale: 1.18, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false, transformOrigin: "50% 60%" }, L(t) + 0.42);
  tl.to(p, { opacity: 0, y: -10, duration: 0.22, ease: "power2.in" }, L(t) + (o.d || 2.6) - 0.22);
}
// label above the phone + corner brackets around it
function PL(t0, t1, o) {
  const [x0, y0, x1, y1] = o.phone || [78, 168, 416, 918];
  const p = el("div", "ept", `left:${x0}px; top:${y0 - 70}px`, ES, `<i></i>${o.k}` + (o.b ? `<b>${o.b}</b>` : ""));
  gsap.set(p, { opacity: 0 });
  tl.fromTo(p, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, L(t0));
  tl.fromTo(p.querySelector("i"), { scale: 1 }, { scale: 1.6, duration: 0.4, yoyo: true, repeat: Math.max(1, Math.floor((t1 - t0) / 0.8) * 2 - 1), ease: "sine.inOut", immediateRender: false }, L(t0) + 0.3);
  tl.to(p, { opacity: 0, y: -8, duration: 0.22, ease: "power2.in" }, L(t1) - 0.22);
  const sv = document.createElementNS(NS, "svg");
  sv.setAttribute("viewBox", "0 0 1920 1080"); sv.style.cssText = "position:absolute; left:0; top:0; width:1920px; height:1080px";
  ES.appendChild(sv);
  const g = mk("g", { fill: "none", stroke: "#f4845d", "stroke-width": 6, "stroke-linecap": "round" }, sv);
  const c = 46, pad = 10, X0 = x0 - pad, Y0 = y0 - pad, X1 = x1 + pad, Y1 = y1 + pad;
  [[X0, Y0 + c, X0, Y0, X0 + c, Y0], [X1 - c, Y0, X1, Y0, X1, Y0 + c], [X1, Y1 - c, X1, Y1, X1 - c, Y1], [X0 + c, Y1, X0, Y1, X0, Y1 - c]].forEach((q, i) => {
    const pl = mk("polyline", { points: `${q[0]},${q[1]} ${q[2]},${q[3]} ${q[4]},${q[5]}` }, g);
    gsap.set(pl, { opacity: 0 });
    const dx = i === 0 || i === 3 ? -40 : 40, dy = i < 2 ? -40 : 40;
    tl.fromTo(pl, { opacity: 0, x: dx, y: dy }, { opacity: 1, x: 0, y: 0, duration: 0.4, ease: "expo.out", immediateRender: false }, L(t0) + 0.05);
  });
  gsap.set(g, { opacity: 1 });
  tl.to(g, { opacity: 0, duration: 0.25, ease: "power2.in" }, L(t1) - 0.25);
}
// corner brackets locking onto a region (e.g. a score card that just appeared)
function LOCK(t0, t1, box) {
  STARTS.push(t0);
  PLb(t0, t1, box);
}
function PLb(t0, t1, [x0, y0, x1, y1]) {
  const sv = document.createElementNS(NS, "svg");
  sv.setAttribute("viewBox", "0 0 1920 1080"); sv.style.cssText = "position:absolute; left:0; top:0; width:1920px; height:1080px";
  ES.appendChild(sv);
  const g = mk("g", { fill: "none", stroke: "#f4845d", "stroke-width": 6, "stroke-linecap": "round" }, sv);
  const c = 40;
  [[x0, y0 + c, x0, y0, x0 + c, y0], [x1 - c, y0, x1, y0, x1, y0 + c], [x1, y1 - c, x1, y1, x1 - c, y1], [x0 + c, y1, x0, y1, x0, y1 - c]].forEach((q, i) => {
    const pl = mk("polyline", { points: `${q[0]},${q[1]} ${q[2]},${q[3]} ${q[4]},${q[5]}` }, g);
    gsap.set(pl, { opacity: 0 });
    const dx = i === 0 || i === 3 ? -60 : 60, dy = i < 2 ? -60 : 60;
    tl.fromTo(pl, { opacity: 0, x: dx, y: dy }, { opacity: 1, x: 0, y: 0, duration: 0.35, ease: "expo.out", immediateRender: false }, L(t0));
  });
  tl.to(g, { opacity: 0, duration: 0.2 }, L(t1) - 0.2);
}
// chapter card over the program's own chapter chip (full takeover for ~3 s)
function CH(t0, t1, o) {
  STARTS.push(t0);
  const id = "ch" + o.n;
  const w = el("div", "gfull", "", ES);
  w.id = id;
  const seg = (k) => { const a0 = -90 + k * 60 + 3, a1 = a0 + 54, r = 200, p = (a) => [230 + r * Math.cos((a * Math.PI) / 180), 230 + r * Math.sin((a * Math.PI) / 180)];
    const [x0, y0] = p(a0), [x1, y1] = p(a1); return `<path class="ecr" d="M${x0.toFixed(1)} ${y0.toFixed(1)} A${r} ${r} 0 0 1 ${x1.toFixed(1)} ${y1.toFixed(1)}" fill="none" stroke="${k < o.n ? (k === o.n - 1 ? "#f4845d" : "rgba(244,132,93,0.55)") : "rgba(245,245,244,0.22)"}" stroke-width="${k === o.n - 1 ? 34 : 26}" stroke-linecap="round" />`; };
  w.innerHTML = `<div class="wh"><div class="stage" style="perspective: 1600px"><div class="cam"><div class="fly">
    <div class="glow" style="left: 200px; top: 220px; width: 1200px; height: 800px"></div>
    <div class="hero3 ering" style="position: absolute; left: 230px; top: 300px; width: 460px; height: 460px; transform-style: preserve-3d">
      <svg viewBox="0 0 460 460" style="position: absolute; left: 0; top: 0; width: 460px; height: 460px; overflow: visible">${[0, 1, 2, 3, 4, 5].map(seg).join("")}</svg>
      <div class="hero ech" style="left: 0; top: 0; width: 460px; height: 460px; display: flex; align-items: center; justify-content: center; font-size: 210px; letter-spacing: -0.05em"><span class="num">0${o.n}</span></div>
    </div>
    <div class="quiet" style="left: 780px; top: 350px; font-size: 56px; font-family: var(--font-mono)">BÖLÜM 0${o.n} / 06</div>
    ${o.lines.map((ln, i) => `<div class="hero" style="left: 780px; top: ${440 + i * 128}px; font-size: 128px${i ? "; color: var(--mute)" : ""}">${ln}</div>`).join("")}
  </div></div></div></div>`;
  w.querySelectorAll(".hero").forEach((h) => { if (!h.classList.contains("ech") && h.textContent.trim().length > 4) fitW(h, 1840 - 780, 90); });
  scene(id);
  dimIn(L(t0), 0.01); // v8 S7: the source is covered on the scene's first frame
  sceneIn(id, L(t0), "fly");
  drift(id, L(t0), L(t1), { rotationY: -4, z: -40 }, { rotationY: 2, z: 30 });
  gsap.set(w.querySelector(".ering"), { rotationY: 18, rotationX: 6 });
  tl.fromTo(w.querySelectorAll(".ecr"), { opacity: 0 }, { opacity: 1, duration: 0.1, stagger: 0.04, immediateRender: false }, L(t0));
  tl.fromTo(w.querySelector(".ering"), { rotationY: 40, z: -200 }, { rotationY: 18, z: 0, duration: 0.5, ease: "expo.out", immediateRender: false }, L(t0));
  const H = [...w.querySelectorAll(".hero:not(.ech), .quiet")];
  H.forEach((h, i) => { gsap.set(h, { opacity: 0 }); tl.fromTo(h, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, L(t0) + 0.05 + i * 0.12); });
  sceneOut(id, L(t1) - 0.3, "fly");
  dimOut(L(t1) - 0.3, 0.3);
}
// card stop: five-part score ring in the free column + a spoken line under the card
function CARD(t0, t1, o) {
  STARTS.push(t0);
  const id = "cs" + Math.round(t0);
  const w = el("div", "gcard", "", ES);
  w.id = id;
  w.innerHTML = `<div class="wh"><div class="cpad"></div><div class="bpad"></div><div class="stage"><div class="cam"><div class="fly">
    <div class="glow" style="left: 1280px; top: 300px; width: 600px; height: 600px"></div>
    <svg viewBox="0 0 520 520" style="position: absolute; left: 1370px; top: 296px; width: 440px; height: 440px">
      <circle cx="260" cy="260" r="200" fill="none" stroke="rgba(245,245,244,0.10)" stroke-width="44" />
      <g class="segs"></g>
      <text class="num" x="260" y="292" text-anchor="middle" font-family="SFPro" font-weight="800" font-size="150" letter-spacing="-6" fill="#f5f5f4">0</text>
      <text x="260" y="345" text-anchor="middle" font-family="SFMono" font-weight="500" font-size="30" letter-spacing="4" fill="#8a8a8e">/100</text>
    </svg>
    <div class="hero fbr qline" style="left: 520px; top: 780px; font-size: 96px">${o.words.map((x) => (x[0] === "*" ? `<span class="acc">${x.slice(1)}</span>` : `<span>${x}</span>`)).join("")}</div>
  </div></div></div></div>`;
  fitW(w.querySelector(".qline"), 1840 - 520, 50);
  scene(id);
  let acc = 0;
  const segs = w.querySelector(".segs"), T0 = L(t0) + 0.3;
  o.subs.forEach((v, i) => {
    const c = mk("circle", { cx: 260, cy: 260, r: 200, fill: "none", stroke: i % 2 ? "#f5f5f4" : "#f4845d", "stroke-width": 44, pathLength: 100, "stroke-dasharray": "0 100", transform: `rotate(${-90 + acc * 3.6 + 0.6} 260 260)` }, segs);
    tl.fromTo(c, { attr: { "stroke-dasharray": "0 100" } }, { attr: { "stroke-dasharray": `${v - 1.2} ${101.2 - v}` }, duration: 0.3, ease: "power2.out", immediateRender: false }, T0 + i * 0.2);
    acc += v;
  });
  const nO = { v: 0 }, nEl = w.querySelector(".num");
  tl.fromTo(nO, { v: 0 }, { v: o.score, duration: 1.1, ease: "power2.out", onUpdate: () => { nEl.textContent = Math.round(nO.v); }, immediateRender: false }, T0);
  sceneIn(id, L(t0), "rise");
  drift(id, L(t0), L(t1), { rotationY: -14, rotationX: 6 }, { rotationY: 8, rotationX: 0 });
  w.querySelectorAll(".qline span").forEach((s, i) => resolveIn(s, o.wt ? L(o.wt[i]) : L(t0) + 0.4 + i * 0.12, 0.34));
  sceneOut(id, L(t1) - 0.25, "fade");
}
