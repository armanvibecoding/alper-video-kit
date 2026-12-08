// v7 shared builders (run before sceneIn so textsOf() sees the generated text)
function phoneShell(el) {
  // v8: a screen already written in the markup (<div class="scr"> with real reel <video>) is kept
  el.classList.add("ph3");
  const keep = el.querySelector(":scope > .scr");
  el.insertAdjacentHTML("afterbegin", '<div class="btn" style="left:-5px; top:170px; height:60px"></div><div class="btn" style="left:-5px; top:250px; height:96px"></div><div class="btn" style="right:-5px; top:220px; height:120px"></div>' + (keep ? "" : '<div class="scr"></div>'));
  el.insertAdjacentHTML("beforeend", '<div class="isl"></div><div class="gls"></div>');
  return el.querySelector(".scr");
}
// empty Instagram profile, dark theme; numbers get ids <id>n0..2 for the counter pops
function igPhone(sel, user) {
  const el = document.querySelector(sel); const s = phoneShell(el); const id = el.id;
  s.innerHTML = `<div class="ig">
    <div class="sb"><span>9:41</span><span style="letter-spacing:2px">▮▮▮</span></div>
    <div class="tb">${ikon("lock", 20, "#f5f5f4", 2.2)}<span>${user}</span><span class="sp"></span>${ikon("user-plus", 28, "#f5f5f4", 2)}</div>
    <div class="av">${ikon("user", 68, "#6a6a6e", 1.8)}</div>
    <div class="st3"><div><b id="${id}n0">0</b><i>gönderi</i></div><div><b id="${id}n1">0</b><i>takipçi</i></div><div><b id="${id}n2">0</b><i>takip</i></div></div>
    <div class="nm">Yeni hesap</div>
    <div class="eb" style="left:22px; width:150px">Profili düzenle</div><div class="eb" style="left:180px; width:150px">Profili paylaş</div>
    <div class="tabs"><div class="on">${ikon("grid-3x3", 26, "#f5f5f4", 2)}</div><div>${ikon("film", 26, "#8a8a8e", 2)}</div><div>${ikon("user", 26, "#8a8a8e", 2)}</div></div>
    <div class="emp"><div class="rc">${ikon("camera", 46, "#f5f5f4", 1.8)}</div><b>Henüz gönderi yok</b></div>
    <div class="nav">${["play", "scan-eye", "film", "heart", "user"].map((n) => ikon(n, 30, "#f5f5f4", 2)).join("")}</div>
  </div>`;
  return el;
}
// a reel-like phone screen with a soft gradient picture (no fake content)
function reelPhone(sel, hue) {
  const el = document.querySelector(sel); const s = phoneShell(el);
  s.innerHTML = `<div style="position:absolute; inset:0; background: radial-gradient(ellipse 80% 60% at 50% 42%, hsl(${hue},45%,42%), hsl(${hue},40%,12%) 70%, #050505)"></div>
    <div style="position:absolute; right:16px; bottom:150px; display:flex; flex-direction:column; gap:26px; align-items:center">${["heart", "message-circle", "link"].map((n) => ikon(n, 34, "#f5f5f4", 2)).join("")}</div>
    <div style="position:absolute; left:20px; bottom:96px; width:200px; height:14px; border-radius:7px; background:rgba(255,255,255,0.35)"></div>
    <div style="position:absolute; left:20px; bottom:70px; width:140px; height:12px; border-radius:6px; background:rgba(255,255,255,0.2)"></div>`;
  return el;
}
// program camera: a floating window with a live zoomed copy of the screen recording.
// cam(win, t, [cx, cy, z], d) moves the virtual camera so source point (cx, cy) sits in the window centre at zoom z
function camSet(win, cx, cy, z) {
  const w = win.offsetWidth, h = win.offsetHeight, v = win.querySelector("video");
  gsap.set(v, { x: w / 2 - cx * z, y: h / 2 - cy * z, scale: z });
}
function camTo(win, t, cx, cy, z, d, ease) {
  const w = win.offsetWidth || parseFloat(win.style.width), h = win.offsetHeight || parseFloat(win.style.height), v = win.querySelector("video");
  tl.to(v, { x: w / 2 - cx * z, y: h / 2 - cy * z, scale: z, duration: d, ease: ease || "sine.inOut" }, t);
}
