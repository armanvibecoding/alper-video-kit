scene("c12");
sceneIn("c12", L(571.05), "fly");
drift("c12", L(571.05), L(573.5), { rotationY: -16, rotationX: 6 }, { rotationY: 6, rotationX: 0 });
tl.fromTo(["#c12r1", "#c12r2"], { rotation: 0, transformOrigin: "50% 50%" }, { rotation: 360, duration: 2.4, ease: "none" }, L(571.1));
tl.fromTo("#c12rec", { opacity: 1 }, { opacity: 0.15, duration: 0.25, yoyo: true, repeat: 7, ease: "steps(1)" }, L(571.2));
wordsIn("#c12a", [570.50, 570.70, 570.84, 571.02, 571.52, 571.78, 571.96], 0.26);
wordsIn("#c12b", [572.40, 573.04, 573.22], 0.34);
sceneOut("c12", L(573.45), "fly");
sfx(571.05, "whoosh", -30); sfx(572.26, "click", -30);
