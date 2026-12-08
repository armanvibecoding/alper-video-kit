scene("c5");
sceneIn("c5", L(435.35), "fly");
drift("c5", L(435.35), L(437.7), { rotationY: -10 }, { rotationY: 8 });
wordsIn("#c5a", [435.14, 435.80, 435.84, 436.24, 436.38, 436.58], 0.3);
wordsIn("#c5b", [436.72, 436.94, 437.10, 437.58], 0.32);
gsap.set(".c5wl, .c5wr", { opacity: 0 });
tl.fromTo("#c5bell", { rotation: 0, transformOrigin: "50% 9%" }, { rotation: 22, duration: 0.11, ease: "sine.inOut", yoyo: true, repeat: 7, immediateRender: false }, L(436.68));
tl.fromTo("#c5bell", { rotation: -22, transformOrigin: "50% 9%" }, { rotation: 0, duration: 0.5, ease: "elastic.out(1.4, 0.3)", immediateRender: false }, L(437.56));
[0, 0.22, 0.44].forEach((d) => {
  tl.fromTo(".c5wl", { opacity: 1, x: 0 }, { opacity: 0, x: -50, duration: 0.3, ease: "power2.out", stagger: 0.06 }, L(436.72 + d));
  tl.fromTo(".c5wr", { opacity: 1, x: 0 }, { opacity: 0, x: 50, duration: 0.3, ease: "power2.out", stagger: 0.06 }, L(436.72 + d));
});
sceneOut("c5", L(437.5), "fly");
sfx(435.35, "whoosh", -30); sfx(436.68, "notification", -29);
