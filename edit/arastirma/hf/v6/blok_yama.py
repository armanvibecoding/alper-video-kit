#!/usr/bin/env python3
"""Son videoda (T ekseni, hizlandirilmis teslim) TEK bir blogu yeniden render edilmis haliyle degistirir.
Tam yeniden birlestirme (birlestir_video.py + ses_miks + hizlandir) gerekmez; ses dokunulmaz (-c:a copy).

Mantik:
- Blok render'lari opaktir (alfa yok). birlestir_video.py bloklari baslangic karesine gore siralar ve ust uste koyar;
  bu yuzden blogun ekranda GORUNDUGU yer = kendisinden sonra baslayan bloklarin ortmedigi araliklar ("en ustte" araliklari).
- Her en-ustte araligi X eksenine cevrilir (X = F + 7.5), hizlandir.json'daki 1.1x bosluk sinirlarinda bolunur
  ve her parca T eksenine (zaman.py x2t) ayni hiz oraniyla yerlestirilir. Parcalar son videonun uzerine overlay edilir.
- Hizlanan parcalarda fps=30:round=near: hizlandir.py de hizlanan akisi en yakin kareye yuvarlar (yoksa +-1 kare kayar).

usage: blok_yama.py SON.mp4 BLOK YENI_BLOK.mp4 CIKIS.mp4 [--pencere]
  --pencere : yalniz [T0-2, T1+2] araligini yazar (hizli kontrol icin)
Gerekenler: zaman.py ile ayni klasor ya da V6DIR = bloklar.tsv + hizlandir.json klasoru (son videoyu ureten render'in kendisi).
FF ortam degiskeni = ffmpeg yolu.
Ornek: V6DIR=edit/arastirma/hf/v6 python3 blok_yama.py edit/AlperBoraCom3-v9b-hf.mp4 b05 edit/v6-parca/b05.mp4 edit/AlperBoraCom3-v9b-yama.mp4
"""
import os, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from zaman import G, BL, R, x2t  # noqa: E402

FF = os.environ.get("FF", "ffmpeg")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
SON, BLOK, YENI, OUT = args
PENCERE = "--pencere" in sys.argv

order = sorted(BL, key=lambda x: x[1])            # birlestir_video.py ile ayni (kararli) siralama
idx = [i for i, b in enumerate(order) if b[0] == BLOK]
if not idx: sys.exit(f"{BLOK} bloklar.tsv'de yok")
i = idx[0]; _, fs, fe = order[i]
# en ustte araliklari (kare): sonra baslayan bloklarin kapladigi yerler cikarilir
vis = [(fs, fe)]
for n, a, b in order[i + 1:]:
    nv = []
    for p, q in vis:
        if b <= p or a >= q: nv.append((p, q)); continue
        if a > p: nv.append((p, a))
        if b < q: nv.append((b, q))
    vis = nv
vis = [(p, q) for p, q in vis if q > p]
if not vis: sys.exit(f"{BLOK} hic gorunmuyor (tamamen ortulu)")
# X ekseninde parcalar, 1.1x bosluk sinirlarinda bol
cuts = sorted({x for a, b, _k in G for x in (a, b)})
pieces = []
for p, q in vis:
    xa, xb = p / 30 + 7.5, q / 30 + 7.5
    pts = [xa] + [c for c in cuts if xa < c < xb] + [xb]
    for u, v in zip(pts, pts[1:]):
        mid = (u + v) / 2
        r = R if any(a <= mid < b for a, b, _k in G) else 1.0
        pieces.append((u, v, r))
X0 = fs / 30 + 7.5
T0, T1 = x2t(pieces[0][0]), x2t(pieces[-1][1])
print(f"{BLOK}: kare {fs}-{fe}, gorunen {vis}, T {T0:.3f}-{T1:.3f}, parca {len(pieces)}")
for u, v, r in pieces:
    print(f"  X {u:.3f}-{v:.3f} hiz {r} -> T {x2t(u):.3f}-{x2t(v):.3f}")

ss = max(0.0, round((T0 - 2) * 30) / 30) if PENCERE else 0.0
fc, last = [], "0:v"
for k, (u, v, r) in enumerate(pieces):
    off = x2t(u) - ss
    rnd = ",fps=30:round=near" if r != 1 else ""
    fc.append(f"[1:v]trim=start={u - X0:.6f}:end={v - X0:.6f},setpts=(PTS-STARTPTS)/{r}+{off:.6f}/TB{rnd},format=yuv420p[p{k}]")
    fc.append(f"[{last}][p{k}]overlay=0:0:eof_action=pass:eval=init[o{k}]")
    last = f"o{k}"
fc.append(f"[{last}]fps=30[v]")
inp = (["-ss", f"{ss:.6f}", "-t", f"{T1 - T0 + 4:.6f}"] if PENCERE else []) + ["-i", SON, "-i", YENI]
cmd = [FF, "-nostdin", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "0:a",
       "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", OUT]
subprocess.run(cmd, check=True)
print("yazildi:", OUT, f"(pencere basi T {ss:.3f})" if PENCERE else "")
