"""Ham UI oranı kapısı: tam videoda 0.5 sn adımla merkez bölgede (x480-1440, y250-860; balon kutusu hariç)
program kaydı karartılmadan / itilmeden aynen görünüyor mu ölçer.
Yöntem: 1x birleşik video ile kaynak kayıt (AlperBoraCom3-final-sansurlu.mp4) aynı karede
karşılaştırılır. Kaynakta içerik taşıyan pikseller (luma>55) içinde çıktı pikseli kaynağa
|fark|<20 ile eşitse "ham" sayılır. Eşleşen pay >= RAW_FRAC ise o örnek ham.
Kesintisiz ham > 4 sn = BULGU. Zamanlar teslim (1.1x sonrası) eksenine çevrilir.
v9 (V9-YON, team-lead 2026-12-08): BULGU yalnız "sabit kamera + vurgu yok" ham görüntüdür. Ham örnekte kaynağa ait olmayan
turuncu vurgu (halka/çizgi/spot, #f4845d) varsa o örnek "program anı (sabit+vurgu)" sayılır, bulgu değildir. Kamera
hareketli program anı (kaynak 1.15-2.2x büyütülüp kaydırılmış) aynı koordinatta eşleşmediği için zaten ham sayılmaz;
ölçekli şablon eşlemesi (--ncc) yalnız bilgi içindir: grafik sahnedeki gerçek reel kartları da eşleştiği için oran ölçüsü
DEĞİLDİR (örnekte G 23/104 yanlış pozitif ölçüldü). Program anı oranı bbox.mjs'te DOM'dan (.vwin görünür) ölçülür.
usage: ham_ui.py [video_1x.mp4] [--from S --to S] [--off K]   (S = 1x saniye)"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; E5 = HERE.parents[2]
FF = __import__("os").environ.get("FF", "ffmpeg")
args = [a for a in sys.argv[1:]]
def opt(k, d):
    if k in args: i = args.index(k); v = float(args[i + 1]); del args[i:i + 2]; return v
    return d
T0 = opt("--from", 411 / 30); T1 = opt("--to", 1e9); OFF = opt("--off", 7.5)  # source time = t - OFF (örnek dosya için: --from 0 --off -F0)
V1X = args[0] if args else str(E5 / "v6-parca/AlperBoraCom3-v8-1x.mp4")
SRC = str(E5 / "AlperBoraCom3-final-sansurlu.mp4")
W, H, STEP, RAW_FRAC, LIMIT = 480, 270, 0.5, 0.45, 4.0
G = json.loads((HERE / "hizlandir.json").read_text())["gaps_out1x"]
def o(x):  # 1x saniye -> teslim saniyesi
    r = x
    for a, b, k in G:
        if k == "tts" and x > a: r -= (min(x, b) - a) * (1 - 1 / 1.1)
    return r
def pipe(path, ss):
    return subprocess.Popen([FF, "-nostdin", "-v", "error", "-ss", f"{ss:.4f}", "-i", path, "-vf",
                             f"fps={1/STEP},scale={W}:{H},format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
pa = pipe(V1X, T0); pb = pipe(SRC, T0 - OFF)
from scipy.ndimage import zoom as _zoom
from scipy.signal import fftconvolve
def gray(x): return (x[..., 0] * 0.299 + x[..., 1] * 0.587 + x[..., 2] * 0.114)
def orange(x): return (x[..., 0] > 190) & (x[..., 1] > 95) & (x[..., 1] < 175) & (x[..., 2] < 140)
def prog_ncc(Ag, Bg, om=None):
    """best NCC of the output's stage centre patch inside the source scaled 1.15-2.2x (any position)"""
    a = Ag[150:215, 150:330].astype(np.float32)
    if om is not None:  # our own highlight (orange ring/box) is not in the source: neutralise it and its glow
        from scipy.ndimage import binary_dilation
        m = binary_dilation(om[150:215, 150:330], iterations=3); a[m] = a[~m].mean() if (~m).any() else a.mean()
    a = a - a.mean(); na = np.sqrt((a * a).sum())
    if na < 1e-3 or a.std() < 6: return 0.0
    best = 0.0
    for z in np.arange(1.10, 2.31, 0.05):
        S = _zoom(Bg.astype(np.float32), z, order=1)
        if S.shape[0] < a.shape[0] or S.shape[1] < a.shape[1]: continue
        k = np.ones_like(a); num = fftconvolve(S, a[::-1, ::-1], mode="valid")
        s1 = fftconvolve(S, k, mode="valid"); s2 = fftconvolve(S * S, k, mode="valid")
        var = s2 - s1 * s1 / a.size
        ok = var > a.size * 36.0  # flat (dark) windows have no structure: float cancellation would blow the NCC up
        if ok.any(): best = max(best, float((num[ok] / (np.sqrt(var[ok]) * na)).max()))
    return best
ys, ye, xs, xe = 62, 215, 120, 360
rows = []; i = 0
while True:
    a = pa.stdout.read(W * H * 3); b = pb.stdout.read(W * H * 3)
    if len(a) < W * H * 3 or len(b) < W * H * 3: break
    t = T0 + i * STEP; i += 1
    if t > T1: break
    Af = np.frombuffer(a, np.uint8).reshape(H, W, 3); Bf = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    Ag, Bg = gray(Af), gray(Bf)
    A = Ag[ys:ye, xs:xe].astype(np.int16); B = Bg[ys:ye, xs:xe].astype(np.int16)
    hl = int((orange(Af[ys:ye, xs:xe]) & ~orange(Bf[ys:ye, xs:xe])).sum())
    cm = B > 55; cm[0:74 - ys, 286 - xs:] = False  # balon kutusu (x1150-1450, y<290) hariç
    n = int(cm.sum())
    frac = float((np.abs(A - B)[cm] < 20).mean()) if n > 300 else 0.0
    pg = prog_ncc(Ag, Bg, orange(Af)) if (frac < RAW_FRAC and "--ncc" in sys.argv) else 0.0  # informative only (reels in graphic scenes also match: not a ratio measure)
    rows.append((t, frac, n, hl, pg))
pa.kill(); pb.kill()
runs = []; cur = None
for t, f, n, hl, pg in rows:
    if f >= RAW_FRAC and hl < 60:
        cur = [t, t] if cur is None else [cur[0], t]
    elif cur: runs.append(cur); cur = None
if cur: runs.append(cur)
bul = [(s, e + STEP) for s, e in runs if e + STEP - s > LIMIT]
tot = sum(1 for r in rows if r[1] >= RAW_FRAC and r[3] < 60) * STEP
pst = sum(1 for r in rows if r[1] >= RAW_FRAC and r[3] >= 60) * STEP
pmv = sum(1 for r in rows if r[1] < RAW_FRAC and r[4] >= 0.80) * STEP
D = max(1, len(rows) * STEP)
print(f"örnek {len(rows)}  ham (sabit, vurgusuz) {tot:.1f} sn ({100*tot/D:.1f}%)  sabit+vurgu (program anı, bulgu değil) {pst:.1f} sn  bulgu {len(bul)}   [program anı oranı: bbox.mjs DOM ölçümü]")
def mmss(s): return f"{int(s//60)}:{s%60:04.1f}"
for s, e in bul:
    print(f"BULGU ham-ui  teslim {mmss(o(s))}–{mmss(o(e))}  ({e-s:.1f} sn)  1x {s:.1f}–{e:.1f}  F {s-7.5:.1f}–{e-7.5:.1f}")
if "-v" in sys.argv:
    for t, f, n, hl, pg in rows: print(f"{t:.1f}\t{f:.2f}\t{n}\thl{hl}\tncc{pg:.2f}")
sys.exit(1 if bul else 0)
