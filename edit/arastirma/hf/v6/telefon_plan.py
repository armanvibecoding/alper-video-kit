"""Telefon geniş planı kapısı (V9-YON §7, V9-DENETIM 2026-12-08: hiçbir boşluk 45 sn'yi geçmez).
Geniş plan = vgen P sahnesi (bloklar.tsv'de üstte), >=3 sn, telefonun tamamı kadrajda (sol kenar x0 < 90) ve kaynakta telefon var
(sesli asistan bölümleri F33-47 ve F>=576.5 telefonsuz: orada yalnız program geniş planı sayılır, ayrı sütun).
Boşluk teslim saniyesiyle ölçülür. usage: telefon_plan.py  -> çıkış 1 = 45 sn'yi aşan telefon boşluğu var"""
import sys, io, contextlib
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
with contextlib.redirect_stdout(io.StringIO()):
    import vgen, gorsel_uyum as g
NO_PHONE = [(33.0, 47.0), (576.5, 1e9)]
END_F = 700.2
tsv = {l.split()[0] for l in (H / "bloklar.tsv").read_text().split("\n") if l.strip()}
pb = {n: v for n, v in vgen.PBLK.items()}
rows, seen = [], set()
for sc in vgen.S:
    if sc["k"] != "P": continue
    a, b = sc["t"]
    name = next((n for n, (fa, fb) in pb.items() if abs(fa / 30 - a) < 0.05), "y90")
    if name != "y90" and name not in tsv: continue
    if round(a, 1) in seen: continue
    seen.add(round(a, 1))
    x0 = min(c[0] - 960 / c[2] for c in (sc["a"], sc["b"]))
    sa = vgen.PLATE_SRC[name] + (a - pb[name][0] / 30) if name in getattr(vgen, "PLATE_SRC", {}) else a  # v9c b-roll plate
    nophone = any(s <= sa < e for s, e in NO_PHONE)
    # v9c: visible only if no later-starting block covers it (birlestir stacking)
    me = next((bb for bb in g.blocks() if bb[0] == name), None)
    if me and any(o[1] > me[1] and o[1] / 30 <= a + 0.05 and o[2] / 30 >= b - 0.05 for o in g.blocks()): continue
    rows.append((a, b, x0 < 90 and not nophone, x0 < 90 and nophone, (sc.get("lab") or ("",))[0], name))
rows.sort()
bad, prev, prevw, n_tel, out = 0, g.deliv(0), g.deliv(0), 0, []
for a, b, tel, prog, lab, name in rows:
    d0, d1 = g.deliv(a), g.deliv(b)
    if d1 - d0 < 2.9: tel = prog = False
    gap = d0 - prev
    if tel:
        n_tel += 1
        flag = gap > 45
        bad += flag
        out.append(f"{g.mmss(d0)} {d1 - d0:4.1f}sn {name:4} TEL boşluk {gap:5.1f}{'  BULGU >45' if flag else ''}  {lab}")
        prev = d1
    elif prog:
        out.append(f"{g.mmss(d0)} {d1 - d0:4.1f}sn {name:4} PROGRAM (telefon kaynakta yok)  {lab}")
end = g.deliv(END_F)
tail = end - prev
print("\n".join(out))
print(f"telefon geniş planı {n_tel} · son telefon planından sona {tail:.1f} sn (kaynakta F576.5'ten sonra telefon yok; sesli asistan program planları yukarıda)")
if tail > 45: bad += 1; print(f"  BULGU: son telefon planından video sonuna {tail:.1f} sn > 45")  # v9c: kuyruk da sayılır (V9B-DENETIM Y1)
print(f"telefon boşluğu >45 sn: {bad}")
sys.exit(1 if bad else 0)
