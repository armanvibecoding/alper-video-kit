"""Teslim videosundaki saniyeyi (1.1x hızlandırılmış son dosya) kaynak zaman eksenine ve bloğa çevirir.
Eksenler:
  T  = teslim dosyasındaki saniye (AlperBoraCom3-v9-hf.mp4)
  X  = 1x birleşik videodaki saniye (hizlandir.py girdisi). X = T + o ana kadar 1.1x ile kısaltılan süre
  F  = taban kurgunun (AlperBoraCom3-final-sansurlu.mp4) saniyesi. X = F + 7.5 (a1 teaser 411 kare, taban 186. kareden başlar)
  kare = F * 30  (bloklar.tsv bu kare numaralarını kullanır)
usage: python3 zaman.py T [T ...]      ya da   python3 zaman.py --F 604.44  (F -> T)
Bu dosya arastirma/hf/v6/ içinde durur. Gereken: aynı klasörde hizlandir.json (aynı tam render'ın) ve bloklar.tsv."""
import json, sys
from pathlib import Path
import os; V6 = Path(os.environ.get("V6DIR", Path(__file__).resolve().parent))
G = json.loads((V6 / "hizlandir.json").read_text())["gaps_out1x"]
R = 1.1
BL = [(n, int(a), int(b)) for n, a, b in (l.split() for l in (V6 / "bloklar.tsv").read_text().split("\n") if l.strip())]


def x2t(x):
    t = x
    for a, b, _k in G:
        if x > a:
            t -= (min(x, b) - a) * (1 - 1 / R)
    return t


def t2x(t):
    lo, hi = 0.0, t * 1.2 + 10
    for _ in range(60):
        m = (lo + hi) / 2
        if x2t(m) < t: lo = m
        else: hi = m
    return (lo + hi) / 2


def blok(F):
    k = F * 30
    hit = [x for x in sorted(BL, key=lambda x: x[1]) if x[1] <= k < x[2]]
    return hit  # birlestir_video.py bunları başlangıç sırasıyla üst üste koyar: listedeki SON blok ekranda en üsttedir


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--F":
        for f in a[1:]:
            F = float(f); print(f"F {F:.2f} -> X {F + 7.5:.2f} -> T {x2t(F + 7.5):.2f}  ({int(x2t(F + 7.5) // 60)}:{x2t(F + 7.5) % 60:05.2f})")
        sys.exit()
    for s in a:
        if ":" in s: m, sec = s.split(":"); T = int(m) * 60 + float(sec)
        else: T = float(s)
        X = t2x(T); F = X - 7.5
        if X < 13.7: print(f"T {T:.2f}: teaser/satış sahnesi (a1.html, ilk 13.7 sn) -> blok a1"); continue
        h = blok(F)
        print(f"T {T:.2f} -> X {X:.2f} -> F {F:.2f} (kare {F * 30:.0f}) -> bloklar: " + (", ".join(f"{n}[{a}-{b}] yerel {F - a / 30:.2f}s" for n, a, b in h) if h else "blok yok (taban kurgu görünüyor)"))
