"""Ham kayıt saati kapısı (v9c, V9B-DENETIM #19: 07:46, 08:05, 08:32-08:36 sağ üstte "31:07", "36:22"...).
Teslim videosunun sağ üst köşesi (x1450-1920, y0-250, balon dışı) 2 fps örneklenir, gama açılıp Vision OCR ile okunur;
"dd:dd" biçimli metin = BULGU. usage: saat_kodu.py VIDEO [--from S --to S]   çıkış 1 = bulgu var"""
import re, subprocess, sys, tempfile
from pathlib import Path
E = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
a = sys.argv[1:]; V = a[0]
T0 = float(a[a.index("--from") + 1]) if "--from" in a else 0.0
T1 = float(a[a.index("--to") + 1]) if "--to" in a else 1e9
with tempfile.TemporaryDirectory() as d:
    rng = ["-ss", str(T0)] + (["-t", str(T1 - T0)] if T1 < 1e8 else [])
    subprocess.run([FF, "-v", "error", *rng, "-i", V, "-vf", "fps=2,crop=470:250:1450:0,eq=gamma=2.2:brightness=0.1,scale=940:-1", f"{d}/t%05d.png"], check=True)
    fs = sorted(Path(d).glob("t*.png")); hits = []
    for i in range(0, len(fs), 200):
        out = subprocess.run([str(E / "ocrbin"), *map(str, fs[i:i + 200])], capture_output=True, text=True).stdout
        for l in out.splitlines():
            m = re.match(r".*t(\d+)\.png\s*\|?\s*(.*)", l)
            if m and re.search(r"\d{1,2}[:.]\d{2}", m.group(2)): hits.append((T0 + (int(m.group(1)) - 1) / 2, m.group(2).strip()[:20]))
runs = []
for t, x in hits:
    if runs and t - runs[-1][1] <= 1.0: runs[-1][1] = t; runs[-1][2].append(x)
    else: runs.append([t, t, [x]])
for s, e, xs in runs: print(f"  BULGU {int(s // 60)}:{s % 60:04.1f}-{int(e // 60)}:{e % 60:04.1f}  {' '.join(sorted(set(xs))[:4])}")
print(f"saat_kodu: {len(runs)} aralık")
sys.exit(1 if runs else 0)
