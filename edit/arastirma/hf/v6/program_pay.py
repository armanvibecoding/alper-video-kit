"""v9c program anı payı: teslim süresinde program/telefon kamerasının (vgen P sahnesi ya da camShow) görünür olduğu pay.
Görünürlük = birlestir istif sırası (sonra başlayan blok üstte). Hedef %25-35 (team-lead 2026-12-08). çıkış 1 = <%25"""
import io, re, sys, contextlib
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
with contextlib.redirect_stdout(io.StringIO()):
    import vgen, gorsel_uyum as g
B = g.blocks(); order = {b[0]: i for i, b in enumerate(sorted(B, key=lambda b: b[1]))}
def top(F):
    c = [b for b in B if b[1] / 30 <= F < b[2] / 30]
    return max(c, key=lambda b: order[b[0]])[0] if c else None
win = []
for sc in vgen.S:
    if sc["k"] == "P": win.append((sc["t"][0], sc["t"][1], None))
for b in B:
    js = H / f"{b[0]}.js"
    if js.exists() and not b[0].startswith("p") and b[0] != "y90":
        for m in re.finditer(r"^\s*camShow\(([\d.]+), ([\d.]+),", js.read_text(), re.M): win.append((float(m.group(1)), float(m.group(2)), b[0]))
step, on, tot = 0.1, 0.0, 0.0
F, END = 6.2, 700.2
while F < END:
    t = top(F); d = g.deliv(F + step) - g.deliv(F); tot += d
    if any(a <= F < e and (blk is None and (t and (t.startswith("p") or t == "y90")) or blk == t) for a, e, blk in win): on += d
    F += step
print(f"program anı payı: {on:.1f} / {tot:.1f} sn = %{100 * on / tot:.1f}  (hedef %25-35)")
sys.exit(0 if on / tot >= 0.25 else 1)
