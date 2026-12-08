"""v8: e-block (eslik.js) word-timed events vs whisper word starts: Q wt[] (each spoken word), LIST item t (first word of the item).
usage: e_olcum.py WHISPER_DIR [--fix]  (uses wb_eN.json per block)"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; D = Path(sys.argv[1]); fix = "--fix" in sys.argv
norm = lambda w: re.sub(r"[^a-zçğıöşü0-9%]", "", w.replace("İ", "i").replace("I", "ı").lower())
tot = bad = 0; mx = 0
for n in range(1, 13):
    b = f"e{n}"; js = (H / f"{b}.js").read_text(); W = [(norm(a), t) for a, t, e in json.load(open(D / f"wb_{b}.json"))]
    def near(w, t):
        c = [(abs(x - t), x) for a, x in W if a == norm(w) and abs(x - t) < 1.2]
        if not c: c = [(abs(x - t), x) for a, x in W if len(norm(w)) >= 3 and (a.startswith(norm(w)[:4]) or norm(w).startswith(a[:4])) and abs(x - t) < 1.2]
        return min(c)[1] if c else None
    out = js; rows = []
    for m in re.finditer(r'lines: (\[\[.*?\]\]), wt: \[([0-9., ]+)\]', js):
        words = [w.lstrip("*") for line in json.loads(m.group(1)) for w in line]; ts = [float(x) for x in m.group(2).split(",")]
        new = []
        for w, t in zip(words, ts):
            x = near(w, t); rows.append((b, w, t, x)); new.append(x if x is not None else t)
        if fix: out = out.replace(m.group(0), m.group(0).replace(m.group(2), ", ".join(f"{x:.2f}" for x in new)), 1)
    for m in re.finditer(r'\{ s: "([^"]+)", t: ([0-9.]+) \}', js):
        w = m.group(1).split()[0]; t = float(m.group(2)); x = near(w, t); rows.append((b, w, t, x))
        if fix and x is not None: out = out.replace(m.group(0), f'{{ s: "{m.group(1)}", t: {x:.2f} }}', 1)
    if fix: (H / f"{b}.js").write_text(out)
    for r in rows:
        tot += 1
        if r[3] is None or abs(r[2] - r[3]) > 0.1: bad += 1; print("  ", r[0], r[1], r[2], r[3])
        if r[3] is not None: mx = max(mx, abs(r[2] - r[3]))
print("e-blocks words", tot, "dev>0.1 or unmatched", bad, "max", round(mx, 2))
