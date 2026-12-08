"""Bozukluk olaylarını sınıflandır (team-lead 2026-12-08): bozukluk.py çıktısındaki her olay (empty/dip) teslim saatinden
F'ye çevrilir; en yakın sahne/blok sınırı (data-f başı/sonu, bloklar.tsv sınırı) <= 0,20 sn ise GEÇİŞ (sahne değişiminin ara karesi),
değilse GERÇEK (sahne ortasında boşalma/kararma) sayılır. Çıktı: tablo (markdown) stdout'a.
usage: boz_sinif.py k_boz.txt"""
import re, sys, io, contextlib, bisect
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
with contextlib.redirect_stdout(io.StringIO()):
    import gorsel_uyum as g


def inv(d):  # delivered s -> F (deliv is monotonic)
    lo, hi = -10.0, 720.0
    for _ in range(60):
        m = (lo + hi) / 2
        if g.deliv(m) < d: lo = m
        else: hi = m
    return (lo + hi) / 2


bl = [l.split() for l in (H / "bloklar.tsv").read_text().split("\n") if l.strip()]
edges = set()
order = sorted(bl, key=lambda b: int(b[1]))
for n, a, b in bl:
    edges.update((int(a) / 30, int(b) / 30))
    j = H / f"{n}.js"
    if j.exists():  # text-group swaps (offAt old group, wordsIn new group) and sceneIn/Out
        for m in re.finditer(r'(?:offAt\([^)]*?|wordsIn\("[^"]+", \[|scene(?:In|Out)\("[^"]+", L\()([\d.]+)', j.read_text()):
            edges.add(float(m.group(1)))
    for f in (H / f"{n}.html",):
        if f.exists():
            for m in re.finditer(r'data-f="([\d.]+),([\d.]+)"', f.read_text()):
                edges.update((float(m.group(1)), float(m.group(2)) - 0.1))
edges = sorted(edges)


def top(F):
    t = [b for b in order if int(b[1]) / 30 <= F < int(b[2]) / 30]
    return t[-1][0] if t else "kaynak"


rows, n_g, n_r = [], 0, 0
for l in Path(sys.argv[1]).read_text().split("\n"):
    p = l.split("\t")
    if len(p) < 5 or p[0] not in ("empty", "dip"): continue
    d = float(p[1]); F = inv(d)
    i = bisect.bisect_left(edges, F)
    near = min(abs(F - e) for e in edges[max(0, i - 2):i + 2])
    kind = "GEÇİŞ" if near <= 0.20 else "GERÇEK"
    n_g += kind == "GEÇİŞ"; n_r += kind == "GERÇEK"
    rows.append(f"| {g.mmss(d)} | {p[0]} | F{F:.2f} | {top(F)} | {near:.2f} | {kind} | {p[4]} |")
print(f"olay {len(rows)} · geçiş ara karesi {n_g} · gerçek {n_r}\n")
print("| teslim | tür | F | üst blok | en yakın sınır (sn) | sınıf | kare |\n|---|---|---|---|---|---|---|")
print("\n".join(rows))
