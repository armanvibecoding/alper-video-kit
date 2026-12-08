scene("c11");
const belt = document.getElementById("c11belt");
gsap.set(belt, { rotationY: -38, rotationX: 10, scale: 1.4 });
for (let i = 0; i < 7; i++) {
  const d = document.createElement("div");
  d.className = "card3 c11c"; d.style.cssText = "left:60px; top:120px; width:300px; height:120px; border-radius:18px";
  d.innerHTML = '<div style="position:absolute; left:18px; top:18px; width:84px; height:84px; border-radius:12px; background:rgba(255,255,255,0.10)"></div><div style="position:absolute; left:120px; top:28px; width:150px; height:14px; border-radius:7px; background:rgba(255,255,255,0.18)"></div><div style="position:absolute; left:120px; top:62px; width:' + (60 + (i * 37) % 90) + 'px; height:12px; border-radius:6px; background:#f4845d"></div>';
  belt.appendChild(d);
  gsap.set(d, { opacity: 0 });
  const t0 = L(553.5) + i * 0.42;
  tl.fromTo(d, { opacity: 0, y: -260, z: -500 }, { opacity: 1, y: -60, z: 0, duration: 0.5, ease: "power2.out" }, t0);
  tl.to(d, { y: 330, z: 200, opacity: 0, duration: 1.4, ease: "power1.in" }, t0 + 0.5);
}
sceneIn("c11", L(553.45), "rise");
drift("c11", L(553.45), L(556.4), { rotationY: 8 }, { rotationY: -6 });
wordsIn("#c11a", [554.78, 554.80, 554.90, 555.26], 0.3);
tl.to("#c11a", { opacity: 0, y: -20, duration: 0.15, ease: "power2.in" }, L(555.5));
gsap.set("#c11b", { y: -50 });
wordsIn("#c11b", [555.70, 555.84], 0.34);
sceneOut("c11", L(556.3), "sink");
sfx(553.45, "whoosh", -30); sfx(555.68, "sparkle", -32);
