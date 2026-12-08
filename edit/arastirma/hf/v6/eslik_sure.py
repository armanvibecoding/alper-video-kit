"""v6.3 check: every e-block card stays readable >= 2.0 s after its last word (mirrors ESDONE in eslik.js)."""
import re, json
from pathlib import Path
H = Path(__file__).resolve().parent
B = {l.split()[0]: (int(l.split()[1]) / 30, int(l.split()[2]) / 30) for l in (H / "bloklar.tsv").read_text().split("\n") if l.strip()}
rows, bad = [], []
for n in range(1, 13):
    nm = f"e{n}"; js = (H / f"{nm}.js").read_text(); F0, F1 = B[nm]
    ev = []
    for m in re.finditer(r'^(Q|LIST|MAP|STAT|CH|CARD|LOCK)\(([0-9.]+),\s*([0-9.]+)(.*)$', js, re.M):
        k, t0, t1, rest = m.group(1), float(m.group(2)), float(m.group(3)), m.group(4)
        nums = [float(x) for x in re.findall(r'(?<![0-9.])([0-9]{2,3}\.[0-9]+)', rest)]
        last = max([t0] + [x for x in nums if t0 - 1 < x < t1 + 30])
        ev.append((t0, t1, k, last))
    starts = sorted(e[0] for e in ev)
    for t0, t1, k, last in ev:
        if k in ("CH", "CARD", "LOCK"): continue
        nxt = next((s for s in starts if s > t0 + 0.01), None)
        cap = min(nxt - 0.05 if nxt else F1 - 0.1, F1 - 0.1)
        te = min(max(t1, last + 2.0, t0 + 2.4), cap)
        r = (nm, k, t0, round(last, 2), round(te, 2), round(te - last, 2), round(te - t0, 2))
        rows.append(r)
        # Q/STAT/MAP: the full sentence must stand >= 2.0 s after its last word; LIST: the strip shows every item from the
        # first frame, so the card must stand >= 2.0 s in total and the last spotlight item >= 0.8 s
        if (k != "LIST" and te - last < 2.0) or (k == "LIST" and (te - t0 < 2.0 or te - last < 0.8)): bad.append(r)
print("cards", len(rows), "short", len(bad))
for b in bad: print(" ", b)
(H / "eslik_sure.json").write_text(json.dumps({"cards": len(rows), "short": bad, "rows": rows}, indent=0))
