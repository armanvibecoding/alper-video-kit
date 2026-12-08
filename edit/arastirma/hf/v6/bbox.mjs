// Bounding-box gate: seeks hf/index.html every STEP seconds and measures every visible text run.
// Fails when text leaves x 60..1860, leaves its clip-path polygon, enters the balloon box or the
// caption band, or when a graphic painted above the text covers more than 8 % of it.
// v6.1: also fails when one of our texts or cards sits on a text box of the SOURCE footage (OCR boxes
// from srcbox.json, 2 fps) while the block is not dimmed as a takeover (#dim effective opacity < 0.6).
// usage: node bbox.mjs <out.json> [step]
const puppeteer = (await import(process.env.HF_NPX + "/puppeteer-core/lib/puppeteer/puppeteer-core.js")).default; // HF_NPX = hyperframes node_modules (README §3)
import http from "node:http";
import fs from "node:fs";
import path from "node:path";

const HF = path.resolve(path.dirname(new URL(import.meta.url).pathname), "../../../hf");
const OUT = process.argv[2] || "bbox.json";
const STEP = +(process.argv[3] || 0.1);
const types = { ".html": "text/html", ".js": "text/javascript", ".png": "image/png", ".jpg": "image/jpeg", ".mp4": "video/mp4", ".ttf": "font/ttf", ".css": "text/css", ".svg": "image/svg+xml" };
const srv = http.createServer((q, r) => {
  const p = path.join(HF, decodeURIComponent(q.url.split("?")[0]));
  fs.readFile(p, (e, b) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { "content-type": types[path.extname(p)] || "application/octet-stream" }); r.end(b); });
}).listen(0);
const port = srv.address().port;
const exe = process.env.CHROME_BIN || path.join(process.env.HOME, ".cache/puppeteer/chrome/mac_arm-150.0.7871.24/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing");
const br = await puppeteer.launch({ executablePath: exe, headless: true, args: ["--no-sandbox"] });
const pg = await br.newPage();
await pg.setViewport({ width: 1920, height: 1080 });
const VEND = process.env.HF_NPX + "/hyperframes/dist/vendor/npm/";
await pg.setRequestInterception(true);
pg.on("request", (rq) => {
  const m = rq.url().match(/cdn\.jsdelivr\.net\/npm\/(gsap@[0-9.]+\/dist\/[\w.]+\.js)/);
  if (rq.resourceType() === "media") rq.abort();
  else if (m) rq.respond({ status: 200, contentType: "text/javascript", body: fs.readFileSync(VEND + m[1]) });
  else rq.continue();
});
pg.on("pageerror", (e) => console.log("PAGEERR", e.message)); pg.on("console", (m) => { if (m.type() === "error") console.log("CONSOLE", m.text()); });
await pg.goto(`http://127.0.0.1:${port}/index.html`, { waitUntil: "domcontentloaded" });
for (let i = 0; i < 100 && !(await pg.evaluate(() => !!(window.__timelines && window.__timelines.main))); i++) await new Promise((r) => setTimeout(r, 200));
await pg.evaluate(() => Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 3000))]));
const dur = await pg.evaluate(() => +document.getElementById("root").dataset.duration);
const SRC = JSON.parse(fs.readFileSync(path.join(path.dirname(new URL(import.meta.url).pathname), "srcbox.json"), "utf8"));
const res = await pg.evaluate((dur, STEP, SRC) => {
  const F0g = typeof window.__F0 === "number" ? window.__F0 : null;
  const dimEl = document.getElementById("dim");
  function srcBoxes(t) {
    if (F0g === null) return [];
    const f = F0g + t, a = (Math.floor(f * 2) / 2).toFixed(1), b = (Math.ceil(f * 2) / 2).toFixed(1);
    return [...(SRC[(+a).toFixed(1)] || SRC[String(+a)] || []), ...(SRC[(+b).toFixed(1)] || SRC[String(+b)] || [])];
  }
  const tl = window.__timelines.main;
  const SKIP = /^(stage|cam|fly|wh|scene|gfull|gcard|gcol|gui|gwrap|bgl|glow|pad|cpad|bpad|leak|amb|red|gold|sweep|layer|clip|seam|plate|balloon|nt|st|ghost|gls|isl|scr|ph3|btn)$/;
  const timed = [...document.querySelectorAll("[data-start]")];
  function activeAt(el, t) {
    for (let a = el; a && a.id !== "root"; a = a.parentElement) {
      if (a.dataset && a.dataset.start !== undefined) { const s = +a.dataset.start, d = +a.dataset.duration; if (t < s || t >= s + d) return false; }
    }
    return true;
  }
  function vis(el) {
    let o = 1;
    for (let a = el; a && a.id !== "root"; a = a.parentElement) {
      const cs = getComputedStyle(a);
      if (cs.display === "none") return 0;
      if (a === el && cs.visibility === "hidden") return 0;
      o *= +cs.opacity;
    }
    if (getComputedStyle(el).visibility === "hidden") return 0;
    return o;
  }
  function clipPoly(el) {
    for (let a = el.parentElement; a && a.id !== "root"; a = a.parentElement) {
      const c = getComputedStyle(a).clipPath;
      if (c && c.startsWith("polygon(")) return c.slice(8, -1).split(",").map((p) => p.trim().split(/\s+/).map(parseFloat));
    }
    return null;
  }
  function inPoly(x, y, P) {
    let c = false;
    for (let i = 0, j = P.length - 1; i < P.length; j = i++) {
      const [xi, yi] = P[i], [xj, yj] = P[j];
      if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c;
    }
    return c;
  }
  // text runs: elements with own non-empty text nodes
  const texts = [];
  document.querySelectorAll("#root *").forEach((el) => {
    if (el.closest("svg") && el.tagName !== "text") return;
    for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { texts.push(el); break; }
  });
  const all = [...document.querySelectorAll("#root *")];
  const order = new Map(all.map((e, i) => [e, i]));
  const graphics = all.filter((e) => {
    if (e.tagName === "VIDEO") return false;
    if ([...e.classList].some((c) => SKIP.test(c))) return false;
    if (e.id === "dim" || e.id === "dimh" || e.id === "dimT" || e.id === "dimM" || /^scrim/.test(e.id)) return false;
    if (e.tagName === "svg" || e.tagName === "IMG") return true;
    if (e.closest("svg")) return false;
    const cs = getComputedStyle(e);
    return (cs.backgroundColor !== "rgba(0, 0, 0, 0)" || cs.backgroundImage !== "none") && !texts.includes(e);
  });
  const issues = []; let samples = 0;
  const waitBuf = []; let waitLong = false;
  // v8 gates (V7-INCELEME): S1 faint pre-text, S2 text x text, S8 blurred entry, S3/S4 empty device / gradient screen / line-icon hero,
  // S6 small hero, S7 source leak. run-length state per element
  const semiRun = new Map(), blurRun = new Map(), smallRun = new Map();
  const scenes = [...document.querySelectorAll(".gfull")];
  const dimAlpha = (() => { if (!dimEl) return 0; const m = getComputedStyle(dimEl).backgroundColor.match(/[\d.]+/g); return m && m.length > 3 ? +m[3] : 1; })();
  const shapeBox = (g) => { if (g.tagName !== "svg") { const q = g.getBoundingClientRect(); return Math.max(q.width, q.height); }
    let m = 0; g.querySelectorAll("path,polyline,polygon,ellipse,circle,rect,line,g").forEach((s) => { if (vis(s) < 0.15) return; const q = s.getBoundingClientRect(); m = Math.max(m, Math.min(q.width, 1900), Math.min(q.height, 700)); }); return m; };
  for (let t = 0; t < dur - 0.02; t += STEP) {
    tl.seek(t, false); samples++;
    const dimOp = dimEl ? vis(dimEl) : 0;
    const SB = dimOp < 0.6 ? srcBoxes(t) : [];
    // v6.3 founder decision (key word >=90 px): opaque .eq cards may cover the LOWER program lists (box top >= 525 and not wholly left of x 520 = phone);
    // the headline/counters and the phone stay protected
    const SBtop = SB.filter((q) => q[1] < 525 || q[2] < 520);
    const hitTop = (r) => { for (const q of SBtop) { const ix = Math.max(0, Math.min(r.right, q[2]) - Math.max(r.left, q[0])), iy = Math.max(0, Math.min(r.bottom, q[3]) - Math.max(r.top, q[1])); if (ix * iy > 0.2 * (q[2] - q[0]) * (q[3] - q[1])) return q[4]; } return null; };
    const hitSrc = (r) => { for (const q of SB) { const ix = Math.max(0, Math.min(r.right, q[2]) - Math.max(r.left, q[0])), iy = Math.max(0, Math.min(r.bottom, q[3]) - Math.max(r.top, q[1])); if (ix * iy > 0.2 * (q[2] - q[0]) * (q[3] - q[1])) return q[4]; } return null; };
    if (SB.length) for (const g of graphics) {
      if (!activeAt(g, t) || vis(g) < 0.3) continue;
      if (g.tagName === "svg" || g.tagName === "IMG" || g.closest(".gfull, .gcard") || !/^(eq|ept|chip)/.test(g.className || "")) continue;
      const q = g.getBoundingClientRect(); if (q.width < 4 || q.height < 4) continue;
      const h = (g.closest(".eq") ? hitTop : hitSrc)(q); if (h) issues.push({ t: +t.toFixed(2), text: "[" + (g.id || g.className || g.tagName) + "]", box: [q.left, q.top, q.right, q.bottom].map(Math.round), why: "src-ui:" + h, op: 1 });
    }
    // ---- v8 scene-level gates
    for (const sc of scenes) {
      if (!activeAt(sc, t) || vis(sc) < 0.5) { smallRun.delete(sc); continue; }
      const dimEff = dimEl ? dimAlpha * vis(dimEl) : 0;
      if (dimEff < 0.92) issues.push({ t: +t.toFixed(2), text: "[" + sc.id + "]", box: [0, 0, 0, 0], why: "src-leak:dim" + dimEff.toFixed(2), op: 1 });
      let big = 0;
      sc.querySelectorAll("svg, img, video, .ph3, .card3, .reel, .camwin, [data-ik], .vcard, .hero3, .vlift, .vscore, .vcount").forEach((g) => {
        if (g.parentElement && g.parentElement.closest("svg")) return;
        const o = vis(g); if (o < 0.3) return;
        const q = g.getBoundingClientRect(); if (q.width < 4) return;
        if (g.dataset && g.dataset.ik && +g.dataset.s >= 200) issues.push({ t: +t.toFixed(2), text: "[" + (g.id || "ik") + "]", box: [q.left, q.top, q.right, q.bottom].map(Math.round), why: "line-icon-hero", op: +o.toFixed(2) });
        if (g.classList.contains("ph3") || g.classList.contains("reel") || g.classList.contains("vcard")) {
          if (!g.querySelector("video, img, .ig") && !/url\(/.test(g.style.background + g.style.backgroundImage)) issues.push({ t: +t.toFixed(2), text: "[" + (g.id || g.className) + "]", box: [q.left, q.top, q.right, q.bottom].map(Math.round), why: "empty-device", op: +o.toFixed(2) });
          g.querySelectorAll("*").forEach((c) => { const bi = getComputedStyle(c).backgroundImage; if (/gradient/.test(bi) && (bi.match(/rgba?\(\d+, \d+, \d+/g) || []).some((x) => { const v = x.match(/\d+/g).map(Number); return Math.max(...v) - Math.min(...v) > 40; }) && c.getBoundingClientRect().width > 120 && vis(c) > 0.3) { if (!g.__gr) { g.__gr = 1; } } });
          if (g.__gr) { g.__gr = 0; issues.push({ t: +t.toFixed(2), text: "[" + (g.id || g.className) + "]", box: [q.left, q.top, q.right, q.bottom].map(Math.round), why: "gradient-screen", op: +o.toFixed(2) }); }
        }
        big = Math.max(big, shapeBox(g));
      });
      const cwin = document.getElementById("cw"); if (cwin && vis(cwin) >= 0.3) { const q = cwin.getBoundingClientRect(); big = Math.max(big, q.width, q.height); }
      const n = big < 400 ? (smallRun.get(sc) || 0) + 1 : 0; smallRun.set(sc, n);
      if (n >= 10) issues.push({ t: +t.toFixed(2), text: "[" + sc.id + "]", box: [0, 0, 0, 0], why: "small-hero:" + Math.round(big), op: 1 });
    }
    // v8.1 empty-wait (team-lead 2026-12-08): a scene is on screen, no single graphic (camera windows excluded) covers >=35 % of the
    // centre box x384-1536 y216-864, and every visible text is < 90 px (founder key-word size) -> after 0.6 s every sample is a finding
    { let on = false, hf = 0, big = 0;
      for (const sc of scenes) { if (!activeAt(sc, t) || vis(sc) < 0.5) continue; on = true;
        sc.querySelectorAll("svg, img, video, .ph3, .card3, .reel, [data-ik], .vcard, .hero3, .vlift, .vscore, .vcount").forEach((g) => {
          if (g.parentElement && g.parentElement.closest("svg")) return; if (g.closest(".camwin") || g.id === "cw") return; if (vis(g) < 0.5) return;
          let q = g.getBoundingClientRect();
          if (g.classList.contains("hero3")) { // a group counts only with what is visible in it now (union of its visible children)
            let L0 = 1e9, T0 = 1e9, R0 = -1e9, B0 = -1e9; for (const c of g.children) { if (vis(c) < 0.5) continue; const r = c.getBoundingClientRect(); if (r.width < 4) continue; L0 = Math.min(L0, r.left); T0 = Math.min(T0, r.top); R0 = Math.max(R0, r.right); B0 = Math.max(B0, r.bottom); }
            if (R0 < L0) return; q = { left: L0, top: T0, right: R0, bottom: B0 }; }
          const ix = Math.max(0, Math.min(q.right, 1536) - Math.max(q.left, 384)), iy = Math.max(0, Math.min(q.bottom, 864) - Math.max(q.top, 216));
          hf = Math.max(hf, (ix * iy) / (1152 * 648)); }); }
      if (on) for (const el of texts) { if (!activeAt(el, t)) continue; if (vis(el) < 0.5) continue; const rg = document.createRange(); rg.selectNodeContents(el); const r = rg.getBoundingClientRect(); if (r.width < 2 || r.top > 925) continue;
        big = Math.max(big, parseFloat(getComputedStyle(el).fontSize) * (r.height / (el.offsetHeight || r.height))); }
      { const vw0 = document.querySelector(".vwin"); if (vw0 && vis(vw0) >= 0.5) globalThis.__progN = (globalThis.__progN || 0) + 1; globalThis.__allN = (globalThis.__allN || 0) + 1; }
      // v9 (V9-YON): a program moment (full-stage #cw window with the real recording, moving camera + one highlight) is content, not a wait
      { const vw = document.querySelector(".vwin"); if (vw && vis(vw) >= 0.5) { const q = vw.getBoundingClientRect(); if (q.width >= 1500) hf = 1; } }
      if (on && hf < 0.35 && big < 90) { waitBuf.push({ t: +t.toFixed(2), text: "[bos-bekleme]", box: [0, 0, 0, 0], why: "empty-wait:hero" + hf.toFixed(2) + ",txt" + Math.round(big), op: 1 }); if (waitBuf.length >= 6) { issues.push(...waitBuf.splice(0)); waitLong = true; } }
      else { waitBuf.length = 0; waitLong = false; }
      if (waitLong && waitBuf.length) issues.push(...waitBuf.splice(0)); }
    const liveT = [];
    for (const el of texts) {
      if (!activeAt(el, t)) { semiRun.delete(el); blurRun.delete(el); continue; }
      { const o = vis(el); const semi = o >= 0.06 && o < 0.85; const sn = semi ? (semiRun.get(el) || 0) + 1 : 0; semiRun.set(el, sn);
        const fm = getComputedStyle(el).filter.match(/blur\(([\d.]+)px\)/); const bl = fm && +fm[1] > 1.5 && o >= 0.06; const bn = bl ? (blurRun.get(el) || 0) + 1 : 0; blurRun.set(el, bn);
        if (sn >= 2 || bn >= 1) { const rg0 = document.createRange(); rg0.selectNodeContents(el); const r0 = rg0.getBoundingClientRect(); if (r0.width >= 2) issues.push({ t: +t.toFixed(2), text: el.textContent.trim().slice(0, 40), box: [r0.left, r0.top, r0.right, r0.bottom].map(Math.round), why: sn >= 2 ? "faint-text" : "blur-text", op: +o.toFixed(2) }); }
        // v8-e ghost gate (team-lead 03:23): a visible word in grey reads as pre-text. Grey = r~g~b and colour luminance 0.2-0.75, opacity >= 0.3, font >= 40 px (partial-opacity runs are faint-text)
        if (o >= 0.06) { const cs = getComputedStyle(el); const m = cs.color.match(/[\d.]+/g); const fs = parseFloat(cs.fontSize);
          if (m && fs >= 40) { const [r, g, b2] = m.map(Number); const lum = (0.2126 * r + 0.7152 * g + 0.0722 * b2) / 255; const grey = Math.max(r, g, b2) - Math.min(r, g, b2) < 24;
            if (grey && lum >= 0.2 && lum < 0.75 && o >= 0.3) { const rg0 = document.createRange(); rg0.selectNodeContents(el); const r0 = rg0.getBoundingClientRect(); if (r0.width >= 2 && r0.top < 925) issues.push({ t: +t.toFixed(2), text: el.textContent.trim().slice(0, 40), box: [r0.left, r0.top, r0.right, r0.bottom].map(Math.round), why: "ghost-grey", op: +(lum * o).toFixed(2) }); } } }
        if (o >= 0.06) { const rg0 = document.createRange(); rg0.selectNodeContents(el); const r0 = rg0.getBoundingClientRect(); if (r0.width >= 2 && r0.height >= 2) { const h = r0.height; liveT.push([el, { left: r0.left, right: r0.right, top: r0.top + 0.24 * h, bottom: r0.bottom - 0.2 * h, width: r0.width, height: 0.56 * h }]); } } }
    }
    for (let i = 0; i < liveT.length; i++) for (let j = i + 1; j < liveT.length; j++) {
      const [a, ra] = liveT[i], [b, rb] = liveT[j];
      if (a.contains(b) || b.contains(a)) continue;
      const ix = Math.max(0, Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left)), iy = Math.max(0, Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top));
      const sm = Math.min(ra.width * ra.height, rb.width * rb.height);
      if (ix * iy > 0.05 * sm) issues.push({ t: +t.toFixed(2), text: a.textContent.trim().slice(0, 24) + " x " + b.textContent.trim().slice(0, 24), box: [ra.left, ra.top, ra.right, ra.bottom].map(Math.round), why: "text-overlap", op: 1 });
    }
    for (const el of texts) {
      if (!activeAt(el, t)) continue;
      const o = vis(el); if (o < 0.06) continue;
      const rg = document.createRange(); rg.selectNodeContents(el);
      const r = rg.getBoundingClientRect();
      if (r.width < 2 || r.height < 2) continue;
      const txt = el.textContent.trim().slice(0, 40);
      const box = [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)];
      const why = [];
      if (r.left < 60 || r.right > 1860) why.push("x-bounds");
      const eqc = el.closest(".eq"); if (eqc) { const c = eqc.getBoundingClientRect(); if (r.right > c.right - 6 || r.bottom > c.bottom - 4) why.push("card-overflow"); }
      if (r.bottom > 930 + 1) why.push("caption-band");
      if (r.right > 1150 && r.left < 1450 && r.top < 290) why.push("balloon-box");
      const P = clipPoly(el);
      if (P) { const m = 2; const pts = [[r.left + m, r.top + m], [r.right - m, r.top + m], [r.left + m, r.bottom - m], [r.right - m, r.bottom - m]]; if (pts.some(([x, y]) => !inPoly(x, y, P))) why.push("clipped"); }
      if (SB.length) { const h = (el.closest(".eq") ? hitTop : hitSrc)(r); if (h) why.push("src-ui:" + h); }
      const area = r.width * r.height;
      for (const g of graphics) {
        if (g.contains(el) || el.contains(g) || order.get(g) < order.get(el)) continue;
        if (!activeAt(g, t) || vis(g) < 0.15) continue;
        if (/strike/.test(g.id || "")) continue; // deliberate strike-through line on a spoken word
        const parts = g.tagName === "svg" ? [...g.querySelectorAll("path,polyline,polygon,ellipse,circle,rect,line,text,image")].filter((s) => vis(s) >= 0.15) : [g];
        let hit = false;
        for (const s of parts) {
          const q = s.getBoundingClientRect();
          const ix = Math.max(0, Math.min(r.right, q.right) - Math.max(r.left, q.left)), iy = Math.max(0, Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top));
          if ((ix * iy) / area > 0.08) { hit = true; break; }
        }
        if (hit) { why.push("covered-by:" + (g.id || g.tagName)); break; }
      }
      if (why.length) issues.push({ t: +t.toFixed(2), text: txt, box, why: why.join(","), op: +o.toFixed(2) });
    }
  }
  // v8.1 scene-overlap (team-lead 63.0): just after every scene cut no two scenes (or a scene and the camera window) may both show
  { const cwEl = document.getElementById("cw");
    for (const sc of scenes) { if (sc.dataset.start === undefined) continue; const cut = +sc.dataset.start + 0.08;
      for (const dt of [-0.06, -0.03, 0.01, 0.03, 0.06, 0.09, 0.12]) { const t = cut + dt; if (t <= 0 || t >= dur) continue; tl.seek(t, false);
        const on = scenes.filter((s) => activeAt(s, t) && vis(s) >= 0.15).map((s) => s.id + ":" + vis(s).toFixed(2));
        // v9 push: two scenes sliding side by side (one moving out left, the other in from the right, gap <= 8 px) never overlap in space
        const live = scenes.filter((s) => activeAt(s, t) && vis(s) >= 0.15); const txOf = (s) => { const w = s.querySelector(".wh"); return w ? new DOMMatrix(getComputedStyle(w).transform).m41 : 0; };
        const push = live.length === 2 && (() => { const [a, b] = live.map(txOf).sort((x, y) => x - y); return a < 0 && b > 0 && Math.abs(b - a - 1920) <= 8; })();
        if (on.length > 1 && !push) issues.push({ t: +t.toFixed(2), text: "[" + on.join(" ") + "]", box: [0, 0, 0, 0], why: "scene-overlap", op: 1 }); } } }
  return { samples, issues, prog: globalThis.__progN || 0, all: globalThis.__allN || 0 };
}, dur, STEP, SRC);
await br.close(); srv.close();
fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
const groups = {};
for (const i of res.issues) { const k = i.text + " | " + i.why; (groups[k] = groups[k] || []).push(i.t); }
console.log("samples", res.samples, "issues", res.issues.length, "program-ani", res.all ? (100 * res.prog / res.all).toFixed(1) + "%" : "-");
for (const [k, ts] of Object.entries(groups)) console.log(`  ${ts[0].toFixed(2)}-${ts[ts.length - 1].toFixed(2)} (${ts.length}) ${k}`);
